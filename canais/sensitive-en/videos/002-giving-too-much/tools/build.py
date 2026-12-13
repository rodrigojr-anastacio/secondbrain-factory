#!/usr/bin/env python3
"""build.py (sensitive-en/002, 09/12/2026): blocos + áudio real + storyboard -> timeline.json, voz, piano, mix, legendas, capítulos.

Roda de dentro da pasta do vídeo, com o python da fábrica:  ../../../../tools/.venv/bin/python tools/build.py [--sem-audio]
Regras (biblia/voz.md, biblia/visual.md):
- cada bloco é aparado de silêncio; pausas: 0,35 s (normal), 0,9 s (bloco `ideia`), cartela = 3,0 s só com piano (+0,5 s antes, +0,4 s depois);
- plano visual de um bloco = [início da fala, início da fala seguinte); os planos do storyboard são redimensionados ao tempo real do bloco;
- piano contínuo (tools/piano.py) com ducking sob a voz, nenhum SFX; mix a -16 LUFS integrado.
"""
import json, os, re, subprocess, sys, wave
import numpy as np

V = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REM = os.path.abspath(os.path.join(V, "..", "..", "remotion"))
PY = sys.executable
SR = 44100
FPS = 30
PAUSA, PAUSA_IDEIA, ANTES_CARTELA, DEPOIS_CARTELA, DUR_CARTELA = 0.35, 0.9, 0.5, 0.4, 3.0
LEAD, OUTRO = 0.5, 4.0
SEM_AUDIO = "--sem-audio" in sys.argv

blocos = json.load(open(f"{V}/blocos.json"))
sb = json.load(open(f"{V}/storyboard.json"))["planos"]
mapa = json.load(open(f"{V}/audio/frases/mapa.json"))
TAG = re.compile(r"\[[a-z][a-z -]*\]\s*")


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def dur_mp3(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True, check=True).stdout.strip())


def apara(x, limiar=0.004, pad=0.04):
    idx = np.where(np.abs(x) > limiar)[0]
    if len(idx) == 0:
        return x, 0.0
    a = max(0, idx[0] - int(pad * SR)); b = min(len(x), idx[-1] + int(pad * SR))
    return x[a:b], a / SR


# ---------- 1. voz: blocos aparados + pausas ----------
itens = []  # sequência: ("bloco", b) | ("cartela", plano)
sb_ordem = []
for p in sb:
    if p["tipo"] == "cartela":
        itens.append(("cartela", p))
    elif p.get("bloco") and (not itens or itens[-1][0] == "cartela" or itens[-1][1]["id"] != p["bloco"]):
        b = next(x for x in blocos if x["id"] == p["bloco"])
        itens.append(("bloco", b))
ids = [i[1]["id"] for i in itens if i[0] == "bloco"]
assert ids == [b["id"] for b in blocos], "ordem do storyboard ≠ ordem dos blocos"

voz_partes = []   # (t_ini, array)
tempo = {}        # bloco -> dict(t_ini voz, t_fim voz, aparo, vis_ini, vis_fim)
cart_t = []       # (t_ini, plano)
cur = LEAD        # início da próxima fala (ou da cartela)
prev = None
for tipo, x in itens:
    if tipo == "cartela":
        cart_t.append([tempo[prev]["t_fim"] + ANTES_CARTELA, x])
        tempo[prev]["vis_fim"] = cart_t[-1][0]
        cur = cart_t[-1][0] + DUR_CARTELA + DEPOIS_CARTELA
        cart_t[-1].append(cart_t[-1][0] + DUR_CARTELA)
        prev_cartela = True
        continue
    b = x
    a, aparo = apara(decode(f"{V}/audio/{b['id']}.mp3"))
    if prev is not None and not (itens[itens.index((tipo, x)) - 1][0] == "cartela"):
        cur = tempo[prev]["t_fim"] + (PAUSA_IDEIA if b.get("ideia") else PAUSA)
        tempo[prev]["vis_fim"] = cur
    t0 = cur
    tempo[b["id"]] = dict(t_ini=t0, t_fim=t0 + len(a) / SR, aparo=aparo, vis_ini=(0.0 if prev is None else None))
    # início visual: logo após a cartela ela mesma começa no fim da cartela
    ii = itens.index((tipo, x))
    if ii > 0 and itens[ii - 1][0] == "cartela":
        tempo[b["id"]]["vis_ini"] = cart_t[-1][2]
    elif prev is not None:
        tempo[b["id"]]["vis_ini"] = t0
    voz_partes.append((t0, a))
    prev = b["id"]
FIM_VOZ = tempo[prev]["t_fim"]
TOTAL = FIM_VOZ + OUTRO
tempo[prev]["vis_fim"] = TOTAL
print(f"voz termina em {FIM_VOZ:.1f}s; total {TOTAL:.1f}s ({TOTAL/60:.2f} min)")

# ---------- 2. planos ----------
planos = []
por_bloco = {}
for p in sb:
    if p["tipo"] != "cartela":
        por_bloco.setdefault(p["bloco"], []).append(p)
for b in blocos:
    t = tempo[b["id"]]
    span = t["vis_fim"] - t["vis_ini"]
    ps = por_bloco[b["id"]]
    soma = sum(p["dur"] for p in ps)
    cur_t = t["vis_ini"]
    for p in ps:
        d = span * p["dur"] / soma
        planos.append(dict(p, t=cur_t, d=d))
        cur_t += d
# cartelas
for ini, p, fim in cart_t:
    planos.append(dict(tipo="cartela", rotulo=p["rotulo"], frase=p["frase"], t=ini, d=DUR_CARTELA, id="CARTELA"))
planos.sort(key=lambda p: p["t"])

# ---------- 3. legendas (proporcional por frase) ----------
def pedacos(frase):
    """quebra a frase em pedaços de 2–5 palavras, de preferência na pontuação."""
    palavras = frase.split()
    grupos, atual = [], []
    for w in palavras:
        atual.append(w)
        if re.search(r"[,.;:?!—–”\"]$", w) and len(atual) >= 2:
            grupos.append(atual); atual = []
    if atual:
        grupos.append(atual) if (len(atual) >= 2 or not grupos) else grupos[-1].extend(atual)
    out = []
    for g in grupos:
        while len(g) > 5:
            k = (len(g) + 1) // 2 if len(g) <= 8 else 4
            out.append(g[:k]); g = g[k:]
        out.append(g)
    return [" ".join(g) for g in out]


falas = []
for b in blocos:
    t = tempo[b["id"]]
    frases = mapa[b["id"]]
    durs = [dur_mp3(f"{V}/audio/frases/{f['mp3']}") for f in frases]
    tot_b = t["t_fim"] - t["t_ini"]
    nominal = sum(durs) + 0.32 * (len(durs) - 1)
    esc = tot_b / nominal  # o mp3 do bloco é mais curto que frases+0,32: reescala
    off = 0.0
    for f, d in zip(frases, durs):
        txt = TAG.sub("", f["frase"]).strip()
        ps = pedacos(txt)
        pesos = [max(1, len(re.sub(r"\W", "", s))) + (6 if re.search(r"[,.;:?!]$", s) else 0) for s in ps]
        tot = sum(pesos); acc = 0
        base = t["t_ini"] + off * esc
        for s, w in zip(ps, pesos):
            de = base + d * esc * acc / tot; acc += w; ate = base + d * esc * acc / tot
            falas.append(dict(de=round(de, 2), ate=round(ate - 0.02, 2), texto=s))
        off += d + 0.32
# garante ordem, sem sobreposição, e fim de cada fala não depois do início da próxima
falas.sort(key=lambda x: x["de"])
for i, f in enumerate(falas[:-1]):
    f["ate"] = round(min(f["ate"], falas[i + 1]["de"] - 0.03), 2)
falas = [f for f in falas if f["ate"] - f["de"] > 0.25]

# ---------- 4. fontes (nome do estudo, canto inferior esquerdo; só depois do 1º minuto) ----------
FONTES = {"N08": "Aron & Aron, 1997 · Journal of Personality and Social Psychology",
          "N10": "Helgeson & Fritz, 1998 · Personality and Social Psychology Review",
          "N23": "Impett et al., 2012 · Personality and Social Psychology Bulletin",
          "N25": "Hochschild, 1983 · The Managed Heart",
          "N34": "Maslach & Leiter, 2016 · World Psychiatry",
          "N37": "Singer & Klimecki, 2014 · Current Biology",
          "N49": "Klimecki et al., 2014 · Social Cognitive and Affective Neuroscience",
          "N52": "Grant, 2013 · Give and Take"}
fontes = [dict(de=round(tempo[k]["t_ini"] + 1.0, 2), ate=round(tempo[k]["t_ini"] + 5.0, 2), texto=v) for k, v in FONTES.items()]

# ---------- 5. áudio ----------
dur_total = TOTAL
if not SEM_AUDIO:
    n = int(dur_total * SR) + SR
    voz = np.zeros(n, dtype=np.float32)
    for t0, a in voz_partes:
        i = int(t0 * SR); voz[i:i + len(a)] = a
    os.makedirs(f"{V}/public/audio", exist_ok=True)

    def wav(path, x, sr=SR):
        y = (np.clip(x, -1, 1) * 32767).astype("<i2")
        with wave.open(path, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.tobytes())

    # voz alvo: normaliza para ~-17 LUFS (medida depois)
    wav(f"{V}/qa/voz_bruta.wav", voz)
    piano_p = f"{V}/qa/piano.wav"
    if not os.path.exists(piano_p) or "--piano" in sys.argv:
        # piano em pedaços de 100 s (o reverb por convolução de 23 min estoura a RAM: OOM 09/12) com crossfade de 4 s
        npec = int(np.ceil((dur_total + 2) / 96.0)); pecs = []
        for k in range(npec):
            pp = f"{V}/qa/piano_{k}.wav"
            subprocess.run([PY, f"{REM}/tools/piano.py", "--saida", pp, "--duracao", "100", "--seed", str(3 + k), "--tonalidade", "A",
                            "--modo", "menor", "--bpm", "64", "--lufs", "-19"], check=True)
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", pp, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
            pecs.append(np.frombuffer(raw, dtype=np.float32).copy())
        X = int(4 * SR); full = pecs[0]
        for q in pecs[1:]:
            rampa = np.linspace(0, 1, X, dtype=np.float32)
            full = np.concatenate([full[:-X], full[-X:] * (1 - rampa) + q[:X] * rampa, q[X:]])
        wav(piano_p, full)
    def le_wav(p):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
        return np.frombuffer(raw, dtype=np.float32).copy()
    piano = le_wav(piano_p)
    if len(piano) < n:
        piano = np.pad(piano, (0, n - len(piano)))
    piano = piano[:n]
    # ducking: envelope da voz (janela 50 ms) -> ganho do piano
    jan = int(0.05 * SR)
    env = np.sqrt(np.convolve(voz ** 2, np.ones(jan) / jan, mode="same"))
    ativo = (env > 0.01).astype(np.float32)
    # segura 0,25 s (fecha buracos entre palavras) e suaviza (ataque ~0,3 s, release ~0,9 s)
    seg = np.convolve(ativo, np.ones(int(0.25 * SR)) / int(0.25 * SR), mode="same")
    seg = (seg > 0.01).astype(np.float32)
    DUCK = 10 ** (-9 / 20)  # piano -9 dB sob a fala (relativo ao piano a -19 LUFS) ; nas pausas e cartelas volta a 0 dB (+9 dB)
    alvo = np.where(seg > 0, DUCK, 1.0)
    # filtro de 1 polo em passos de 10 ms (441 amostras)
    passo = 441
    alvo_b = alvo[: (n // passo) * passo].reshape(-1, passo).mean(axis=1)
    gb = np.empty_like(alvo_b); g = 1.0
    ca, cr = 1 - np.exp(-1 / 30), 1 - np.exp(-1 / 90)  # 10 ms por passo: ataque 0,3 s, release 0,9 s
    for k, v in enumerate(alvo_b):
        g += (v - g) * (ca if v < g else cr); gb[k] = g
    ganho = np.interp(np.arange(n), (np.arange(len(gb)) + 0.5) * passo, gb).astype(np.float32)
    # fade in 2 s / out 4 s do piano
    fi = np.clip(np.arange(n) / (2 * SR), 0, 1); fo = np.clip((int(dur_total * SR) - np.arange(n)) / (4 * SR), 0, 1)
    piano_d = piano * ganho * fi * fo
    mix = voz * 1.0 + piano_d
    wav(f"{V}/qa/mix_pre.wav", mix[: int(dur_total * SR)])
    # loudness: mede e aplica ganho para -16 LUFS; limitador para pico <= -1,5 dBTP
    r = subprocess.run(["ffmpeg", "-nostats", "-i", f"{V}/qa/mix_pre.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)[-1]
    gdb = -16.0 - float(m)
    print(f"mix pré: {m} LUFS -> ganho {gdb:+.2f} dB")
    os.makedirs(f"{V}/public/audio", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{V}/qa/mix_pre.wav", "-af",
                    f"volume={gdb}dB,alimiter=limit=0.84:attack=5:release=60", "-ar", "48000", "-ac", "2", f"{V}/qa/mix.wav"], check=True)
    wav(f"{V}/qa/voz.wav", voz[: int(dur_total * SR)])

# ---------- 6. saídas ----------
def srt_t(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}"

os.makedirs(f"{V}/out", exist_ok=True)
with open(f"{V}/out/legendas.srt", "w") as fh:
    for i, f in enumerate(falas, 1):
        fh.write(f"{i}\n{srt_t(f['de'])} --> {srt_t(f['ate'])}\n{f['texto']}\n\n")

cap = [dict(t=0.0, titulo="Intro")]
for ini, p, fim in cart_t:
    cap.append(dict(t=round(ini, 1), titulo=f"{p['rotulo'].title()}: {p['frase']}"))
json.dump(cap, open(f"{V}/qa/capitulos.json", "w"), ensure_ascii=False, indent=1)

N = int(round(TOTAL * FPS))
tl = dict(fps=FPS, durationInFrames=N, duracao_s=round(TOTAL, 2), falas=falas, fontes=fontes, planos=[
    {k: (round(v, 3) if isinstance(v, float) else v) for k, v in p.items() if k != "prompt"} for p in planos])
json.dump(tl, open(f"{V}/src/timeline.json", "w"), ensure_ascii=False)
json.dump({b: {k: (round(v, 2) if isinstance(v, float) else v) for k, v in t.items()} for b, t in tempo.items()}, open(f"{V}/qa/tempos_blocos.json", "w"), indent=0)
ds = [p["d"] for p in planos if p["tipo"] != "cartela"]
print(json.dumps(dict(duracao_s=round(TOTAL, 1), planos=len(planos), plano_min_s=round(min(ds), 2), plano_max_s=round(max(ds), 2), falas=len(falas), frames=N)))
