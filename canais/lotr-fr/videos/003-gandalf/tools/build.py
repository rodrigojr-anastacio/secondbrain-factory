"""lotr-fr/003-gandalf · montagem: blocos de voz Fish → tempos reais, mix (voz + trilha com ducking), legendas.srt,
capítulos e src/timeline.json (planos do storyboard.json re-temporizados com a duração real de cada bloco).
Rode com ~/tts/venv-kokoro/bin/python (numpy + soundfile) a partir da pasta do vídeo."""
import json, os, re, subprocess, sys
import numpy as np, soundfile as sf

V = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(V)
FPS, SR = 30, 48000
GAP, GAP_IDEIA, GAP_CAP, HEAD, TAIL = 0.35, 0.9, 1.5, 0.25, 4.5
PPM_NOM = 156  # base de tempo com que o storyboard.json foi gerado

blocos = json.load(open('blocos.json', encoding='utf-8'))
planos = json.load(open('storyboard.json', encoding='utf-8'))['planos']
CAPS = {"0": "Envoyé faible", "1": "L'ordre", "2": "Première victoire", "3": "Deuxième victoire", "4": "Troisième victoire",
        "5": "Les erreurs d'autrefois", "6": "Dol Guldur", "7": "Le piège", "8": "Celui qui a désobéi", "9": "L'intendant", "10": "Après l'Anneau"}


def limpo(t): return re.sub(r"\[[^]]*\]", "", t).strip()


def carregar(bid):
    cache = f'qa/voz_{bid}.npy'
    if os.path.exists(cache) and os.path.getmtime(cache) > os.path.getmtime(f'audio/{bid}.mp3'):
        return np.load(cache)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'audio/{bid}.mp3', '-af',
                          'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,'
                          'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse',
                          '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, dtype=np.float32).copy()
    np.save(cache, a)
    return a


vox = {b['id']: carregar(b['id']) for b in blocos}
dur = {k: len(v) / SR for k, v in vox.items()}
ids = [b['id'] for b in blocos]
cap_ini = {}
for b in blocos:
    cap_ini.setdefault(b['capitulo'], b['id'])
cap_ini_ids = set(cap_ini.values()) - {ids[0]}
gap_antes = lambda b: GAP_CAP if b['id'] in cap_ini_ids else GAP_IDEIA if b.get('ideia') else GAP

ini, t = {}, HEAD
for b in blocos:
    if b['id'] != ids[0]:
        t += gap_antes(b)
    ini[b['id']] = t
    t += dur[b['id']]
fim_voz = t
total = fim_voz + TAIL
frames = int(round(total * FPS))

# ---------- voz
N = int(total * SR)
voice = np.zeros(N, np.float32)
act = np.zeros(N, np.float32)
for b in blocos:
    i = int(ini[b['id']] * SR); a = vox[b['id']]
    voice[i:i + len(a)] += a[:N - i]
    act[i:i + len(a)] = 1
k = int(0.45 * SR); act = np.convolve(act, np.ones(k, np.float32) / k, 'same')

# ---------- trilha original (make_music.py da bíblia v1, sem amostras) + ducking
mus_path = 'audio/music.wav'
if not os.path.exists(mus_path) or abs(sf.info(mus_path).duration - total) > 0.5:
    subprocess.run([sys.executable, 'tools/make_music.py', mus_path, str(total)], check=True)
mus, sr = sf.read(mus_path, dtype='float32')
mus = np.repeat(mus, SR // sr, axis=0) if SR % sr == 0 else mus
mus = mus[:N]
if len(mus) < N: mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
gain = 0.30 - (0.30 - 0.075) * np.clip(act, 0, 1)
mix = mus * gain[:, None] + voice[:, None] * 0.92
pk = np.abs(mix).max()
if pk > 0.97: mix *= 0.97 / pk
os.makedirs('public/audio', exist_ok=True)
sf.write('audio/mix_raw.wav', mix, SR)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'audio/mix_raw.wav', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11',
                '-ar', '48000', 'public/audio/mix.wav'], check=True)

# ---------- planos re-temporizados
nom, acc = {}, 0
for b in blocos:
    nom[b['id']] = (acc * 60 / PPM_NOM, len(limpo(b['texto']).split()) * 60 / PPM_NOM)
    acc += len(limpo(b['texto']).split())
starts = []
for p in planos:
    n0, nd = nom[p['bloco']]
    rel = max(0.0, min(0.999, (p['inicio_s'] - n0) / nd)) if nd else 0
    starts.append(ini[p['bloco']] + rel * dur[p['bloco']])
starts[0] = 0.0
out_planos = []
for i, p in enumerate(planos):
    s0 = starts[i]; s1 = starts[i + 1] if i + 1 < len(planos) else total
    q = dict(p); q['from'] = int(round(s0 * FPS)); q['dur'] = int(round(s1 * FPS)) - q['from']
    out_planos.append(q)

# ---------- legendas (cues ≤ 84 caracteres, tempo proporcional aos caracteres dentro do bloco)
def pedacos(texto, maxc=84):
    if len(texto) <= maxc: return [texto]
    partes = re.split(r'(?<=[,:;.!?»])\s+', texto)
    out, cur = [], ''
    for x in partes:
        if cur and len(cur) + 1 + len(x) > maxc: out.append(cur); cur = x
        else: cur = (cur + ' ' + x).strip()
    out.append(cur)
    fin = []
    for c in out:
        if len(c) <= maxc: fin.append(c); continue
        w, cur = c.split(), ''
        for x in w:
            if cur and len(cur) + 1 + len(x) > maxc: fin.append(cur); cur = x
            else: cur = (cur + ' ' + x).strip()
        fin.append(cur)
    return fin


caps = []
for b in blocos:
    a, z = ini[b['id']], ini[b['id']] + dur[b['id']]
    cs = pedacos(limpo(b['texto'])); tot = sum(len(c) for c in cs); x = a
    for c in cs:
        d = (z - a) * len(c) / tot
        caps.append({'text': c, 'start': round(x, 3), 'end': round(x + d, 3), 'bloco': b['id']}); x += d
for i, c in enumerate(caps):
    nx = caps[i + 1]['start'] if i + 1 < len(caps) else c['end'] + 1
    c['end'] = round(min(c['end'] + 0.2, nx - 0.03), 3)


def ts(x):
    ms = int(round(x * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'


def wrap2(t, n=44):
    if len(t) <= n: return t
    best = min((abs(i - len(t) / 2), i) for i, ch in enumerate(t) if ch == ' ')[1]
    return t[:best] + '\n' + t[best + 1:]


os.makedirs('out', exist_ok=True)
with open('out/legendas.srt', 'w', encoding='utf-8') as f:
    for i, c in enumerate(caps, 1):
        f.write(f"{i}\n{ts(c['start'])} --> {ts(c['end'])}\n{wrap2(c['text'])}\n\n")

# ---------- capítulos
capitulos = []
for cid, bid in sorted(cap_ini.items(), key=lambda kv: ini[kv[1]]):
    capitulos.append({'t': 0 if cid == '0' else round(ini[bid], 1), 'capitulo': cid, 'titulo': CAPS[cid], 'bloco': bid})
json.dump(capitulos, open('qa/capitulos.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'ini': {k: round(v, 3) for k, v in ini.items()}, 'dur': {k: round(v, 3) for k, v in dur.items()}, 'total': round(total, 2)},
          open('qa/blocos_tempos.json', 'w'), indent=0)

json.dump({'fps': FPS, 'frames': frames, 'planos': out_planos,
           'captions': [{'from': int(round(c['start'] * FPS)), 'to': int(round(c['end'] * FPS)), 'text': c['text']} for c in caps]},
          open('src/timeline.json', 'w', encoding='utf-8'), ensure_ascii=False)
mm = lambda s: f'{int(s // 60)}:{s % 60:04.1f}'
print(f'total {mm(total)} ({frames} quadros) · voz até {mm(fim_voz)} · {len(out_planos)} planos · {len(caps)} legendas')
print('plano mínimo (s):', min(p['dur'] for p in out_planos) / FPS, '· capítulos:', [(c['t'], c['titulo']) for c in capitulos])
print('ppm real:', round(sum(len(limpo(b['texto']).split()) for b in blocos) / (sum(dur.values()) / 60), 1))
