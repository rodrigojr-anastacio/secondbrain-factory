"""Mix da amostra PFS: voz (blocos com respiro de 0,35 s, tempos do storyboard.json) + SFX sintetizados (numpy, sem licença) nos ganchos do
sfx.json + trilha leve sintetizada, com ducking; -15 LUFS. Saída: remotion/public/audio/mix-{A,B}.wav (SFX/trilha iguais; só os ganchos mudam)
Uso: python mix.py A|B   (rode antes: python3 roteiro.py; node remotion/tools/sfx_hooks.mjs src/timeline-X.json sfx-X.json)"""
import json, os, subprocess, sys
import numpy as np
AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 44100
var = sys.argv[1]
rng = np.random.default_rng(7)
def env(n, a=0.002, d=0.1):
    t = np.arange(n) / SR; return np.minimum(t / a, 1) * np.exp(-t / d)
def lp(x, k):  # média móvel simples (passa-baixa grosseiro)
    c = np.cumsum(np.insert(x, 0, 0)); return (c[k:] - c[:-k]) / k
def pop():
    n = int(0.12 * SR); t = np.arange(n) / SR; f = 900 * np.exp(-t * 18) + 280
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.03) * 0.8
def whoosh():
    n = int(0.45 * SR); x = rng.standard_normal(n + 64); y = lp(x, 6) - lp(x, 40)[:n + 59 - 0][:n + 59] if False else x[:n]
    t = np.arange(n) / SR; sweep = np.sin(np.pi * t / 0.45) ** 2
    hp = y - lp(np.concatenate([y, np.zeros(31)]), 32)[:n]            # tira graves
    return hp * sweep * 0.55
def ding():
    n = int(0.9 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1318 * t) + 0.5 * np.sin(2 * np.pi * 1760 * t) + 0.2 * np.sin(2 * np.pi * 2637 * t)) * env(n, 0.002, 0.22) * 0.45
def stamp():
    n = int(0.35 * SR); t = np.arange(n) / SR; f = 120 * np.exp(-t * 14) + 45
    thump = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.09)
    noise = lp(rng.standard_normal(n + 8), 8)[:n] * env(n, 0.001, 0.025)
    return (thump * 0.95 + noise * 1.3)
SFX = dict(pop=pop(), whoosh=whoosh(), ding=ding(), stamp=stamp())
GAIN = dict(pop=0.0, whoosh=0.45, ding=0.0, stamp=0.45)  # pop/ding zerados: texto na tela sem SFX (Rodrigo 09/12/2026)

sb = json.load(open(f"{AQ}/storyboard.json"))
blocos = json.load(open(f"{AQ}/blocos.json"))
total = max(p["ini"] + p["dur"] for p in sb[var])
N = int((total + 0.5) * SR)
def ler(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32)
voz = np.zeros(N, dtype=np.float32)
for b in blocos:
    x = ler(f"{AQ}/audio/{b['id']}.mp3"); i = int(b["inicio_est"] * SR); voz[i:i + len(x)] += x[: max(0, N - i)]
# SFX nos ganchos
sfx = np.zeros(N, dtype=np.float32)
for g in json.load(open(f"{AQ}/remotion/sfx-{var}.json")):
    s = SFX[g["tipo"]] * GAIN[g["tipo"]]; i = int(g["t"] * SR)
    if i < N: sfx[i:i + len(s)] += s[: N - i]
# trilha leve: groove 96 bpm em Dó menor pentatônico (pad + baixo + pluck), sintetizada
bpm = 96; beat = 60 / bpm; t = np.arange(N) / SR
mus = np.zeros(N, dtype=np.float32)
acordes = [(130.81, 155.56, 196.0), (103.83, 130.81, 155.56), (116.54, 146.83, 174.61), (98.0, 123.47, 146.83)]
for k in range(int(total / (beat * 4)) + 2):
    a, b2 = int(k * beat * 4 * SR), int((k + 1) * beat * 4 * SR)
    if a >= N: break
    ch = acordes[k % 4]; tt = t[a:min(b2, N)] - k * beat * 4
    pad = sum(np.sin(2 * np.pi * f * tt) for f in ch) * 0.06 * np.minimum(tt / 0.3, 1) * np.minimum((beat * 4 - tt) / 0.3, 1)
    bass = np.sin(2 * np.pi * ch[0] / 2 * tt) * 0.16 * (0.6 + 0.4 * np.exp(-((tt % beat)) * 5))
    mus[a:a + len(tt)] += (pad + bass).astype(np.float32)
    for q in range(8):
        s0 = int((q * beat / 2) * SR)
        if s0 >= len(tt): break
        f = ch[(q * 2 + k) % 3] * 4; n = min(int(0.25 * SR), len(tt) - s0)
        tp = np.arange(n) / SR; mus[a + s0:a + s0 + n] += (np.sin(2 * np.pi * f * tp) * np.exp(-tp * 14) * 0.05).astype(np.float32)
mus = mus[:N]
def salva(x, p):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "pipe:0", p], input=np.clip(x, -1, 1).astype(np.float32).tobytes(), check=True)
tmp = os.environ.get("TMPDIR", "/tmp") + f"/pfs-mix-{var}"; os.makedirs(tmp, exist_ok=True)
salva(voz, f"{tmp}/voz.wav"); salva(sfx, f"{tmp}/sfx.wav"); salva(mus, f"{tmp}/mus.wav")
os.makedirs(f"{AQ}/audio-mix", exist_ok=True)
saida = f"{AQ}/audio-mix/mix-{var}.wav"
fc = ("[0:a]asplit=2[v1][v2];[2:a]volume=0.55[m];[m][v2]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[md];"
      "[v1][1:a][md]amix=inputs=3:normalize=0:weights=1 0.9 1,loudnorm=I=-15:TP=-1.5:LRA=7[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{tmp}/voz.wav", "-i", f"{tmp}/sfx.wav", "-i", f"{tmp}/mus.wav", "-filter_complex", fc, "-map", "[o]", "-ar", "48000", "-ac", "2", saida], check=True)
print(saida, round(total, 2), "s")
