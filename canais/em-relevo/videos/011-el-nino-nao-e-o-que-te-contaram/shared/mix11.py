# Em Relevo 011: mix = narração + trilha Kevin MacLeod (ducking) + SFX (whoosh nos cortes, tum nas fichas/contadores, papel nas fotos/cartões, boom no carimbo). Saída: audio/mix.wav (48 kHz).
import json, subprocess, numpy as np
from pathlib import Path
A = Path(__file__).parent; R = A.parent; SR = 48000
def carrega(p, ss=0, dur=None, filtro=None):
    cmd = ["ffmpeg", "-v", "quiet", "-ss", str(ss), "-i", str(p)] + (["-t", str(dur)] if dur else []) + (["-af", filtro] if filtro else []) + ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).copy()
db = lambda x: 10 ** (x / 20)
voz = carrega(R / "audio/narracao.wav"); c = json.load(open(A / "cues11.json"))
N = int(c["duracao"] * SR) + SR; voz = np.pad(voz, (0, max(0, N - len(voz))))[:N]
sfx = np.zeros(N, np.float32); S = R / "dl/sfx"
def norm(x): return x / (np.abs(x).max() + 1e-9)
TUM = norm(carrega(S / "tum-abafado-1.wav", filtro="lowpass=f=900")); PAPEL = norm(carrega(S / "papel-colocando.wav"))
WH = {k: norm(carrega(S / f"{k}.wav")) for k in ("whoosh-curto-1", "whoosh-medio", "impacto-boom-1")}
def put(sig, t, g):
    i = int(t * SR)
    if 0 <= i < N: s = sig[: N - i]; sfx[i:i + len(s)] += db(g) * s
n = {"whoosh": 0, "tum": 0, "papel": 0, "boom": 0}
for k, cn in enumerate(c["cenas"]):
    if k == 0: continue
    if cn["kind"] in ("foto", "doc", "boletim", "barras", "escada", "empilhada", "linhas", "cartoes", "final"): put(PAPEL, cn["t0"], -25); n["papel"] += 1
    else: put(WH["whoosh-curto-1"], cn["t0"] - 0.1, -24); n["whoosh"] += 1
for h in c["hud"]:
    if h["k"] in ("ficha", "contador"): put(TUM, h["t0"], -28); n["tum"] += 1
    if h["k"] == "carimbo": put(WH["impacto-boom-1"], h["t0"], -20); n["boom"] += 1
t = {b["id"]: b for b in json.load(open(A / "tempos.json"))["blocos"]}
mus = np.zeros(N, np.float32)
for arq, t0, t1 in (("Echoes_of_Time.mp3", 0, t["b16"]["s"] - 0.8), ("Ossuary_6_Air.mp3", t["b16"]["s"] - 0.8, t["b33"]["s"] - 1.0), ("Frozen_Star.mp3", t["b33"]["s"] - 1.0, c["duracao"])):
    dur = t1 - t0 + 3; x = carrega(R / "dl/musica" / arq)
    if len(x) < dur * SR: x = np.tile(x, int(dur * SR / len(x)) + 1)
    x = x[: int(dur * SR)]; m = len(x); f = np.ones(m, np.float32); fi = int(2.5 * SR); f[:fi] = np.linspace(0, 1, fi); f[-int(3 * SR):] = np.linspace(1, 0, int(3 * SR))
    x = x / (np.sqrt((x ** 2).mean()) + 1e-9) * 0.1 * f; i0 = int(t0 * SR); s = x[: N - i0]; mus[i0:i0 + len(s)] += s
env = np.sqrt(np.convolve(voz ** 2, np.ones(int(0.08 * SR)) / int(0.08 * SR), "same")); ativo = (env > 0.01).astype(np.float32)
sol = np.zeros_like(ativo); k = np.exp(-1 / (0.6 * SR)); acc = 0.0
for i in range(0, N, 480): acc = max(ativo[i], acc * k ** 480); sol[i:i + 480] = acc
g = db(-21) * (1 - 0.55 * sol); fim = int(c["fim_fala"] * SR); g[fim:] = np.linspace(g[fim], db(-14), N - fim)
mix = voz + sfx + mus * g; mix /= max(1.0, np.abs(mix).max() / 0.95)
(R / "remotion/public/audio").mkdir(parents=True, exist_ok=True)
subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s16le", str(R / "audio/mix.wav")], input=mix.astype(np.float32).tobytes(), check=True)
subprocess.run(["cp", "-l", str(R / "audio/mix.wav"), str(R / "remotion/public/audio/mix.wav")]) if not (R / "remotion/public/audio/mix.wav").exists() else None
print("mix", round(N / SR, 2), "s;", n)
