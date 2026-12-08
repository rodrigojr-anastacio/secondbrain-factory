"""Áudio da amostra: voz (Fish) acelerada e aparada, trilha sintética original (sem samples), SFX, ducking, mix e tempos.
Uso: python -I audio.py <lang> <saida_dir_public>   (lê voz/<lang>/B*.mp3)"""
import sys, json, subprocess, numpy as np, wave
from pathlib import Path
SR = 48000
lang, pub = sys.argv[1], Path(sys.argv[2]); pub.mkdir(parents=True, exist_ok=True)
TEMPO = 1.07
GAPS = [0.35, 0.30, 0.45, 0.45, 0.45]; TAIL = 1.1

def ler(mp3):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp3), "-af", f"atempo={TEMPO}", "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).copy()
    env = np.convolve(np.abs(x), np.ones(480) / 480, "same"); on = np.where(env > 0.01)[0]
    return x[max(0, on[0] - 1200): on[-1] + 2400]

blocos = sorted(Path(f"voz/{lang}").glob("B*.mp3"))
partes, tempos, t = [], [], 0.0
for g, b in zip(GAPS, blocos):
    x = ler(b); partes += [np.zeros(int(g * SR), np.float32), x]; t += g
    tempos.append({"id": b.stem, "ini": round(t, 3), "fim": round(t + len(x) / SR, 3)}); t += len(x) / SR
partes.append(np.zeros(int(TAIL * SR), np.float32))
voz = np.concatenate(partes); dur = len(voz) / SR
voz *= 0.5 / np.percentile(np.abs(voz), 99.5)

# palavras (faster-whisper) para sincronizar contador/olhos
from faster_whisper import WhisperModel
wav16 = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ar", "16000",
                        "-f", "f32le", "-"], input=voz.tobytes(), capture_output=True, check=True).stdout
m = WhisperModel("small", device="cpu", compute_type="int8")
segs, _ = m.transcribe(np.frombuffer(wav16, np.float32), language=lang, word_timestamps=True)
palavras = [{"w": w.word.strip(), "ini": round(w.start, 2), "fim": round(w.end, 2)} for s in segs for w in s.words]

tt = np.arange(len(voz)) / SR
def tom(f, amp, t0=0, t1=None, ataque=1.5, soltura=1.5):
    t1 = dur if t1 is None else t1; e = np.clip((tt - t0) / ataque, 0, 1) * np.clip((t1 - tt) / soltura, 0, 1)
    return amp * e * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 2.003 * tt + 1))
def nota(n): return 440 * 2 ** ((n - 69) / 12)
rng = np.random.default_rng(7)
mus = tom(nota(38), 0.10) + tom(nota(38) * 1.004, 0.08) + tom(nota(45), 0.05)            # drone Ré/Lá
acordes = [[62, 65, 69], [58, 62, 65], [53, 57, 60], [60, 64, 67], [62, 65, 69]]           # Dm Bb F C Dm
seg = dur / len(acordes)
for i, ac in enumerate(acordes):
    for n in ac: mus += tom(nota(n), 0.025, i * seg, (i + 1) * seg + 1.2, 1.8, 1.8)
ruido = rng.standard_normal(len(voz)).astype(np.float32)
k = np.ones(400) / 400; vento = np.convolve(ruido, k, "same") * (0.5 + 0.5 * np.sin(2 * np.pi * tt / 7)) * 0.6
mus += vento
pulso = np.zeros_like(voz)
for tp in np.arange(0.5, dur, 1.25):   # pulso grave de "relógio"
    i0 = int(tp * SR); L = int(0.25 * SR); e = np.exp(-np.arange(L) / (0.06 * SR))
    pulso[i0:i0 + L] += (0.12 * e * np.sin(2 * np.pi * 55 * np.arange(L) / SR))[: len(pulso) - i0]
mus += pulso * np.clip((tt - 6) / 3, 0, 1)
mus *= 0.9 / np.max(np.abs(mus))

def ducking(v, mu, base=-17, sob=-29):
    w = int(0.02 * SR); n = len(v) // w
    rms = np.sqrt(np.mean(v[: n * w].reshape(n, w) ** 2, 1)); g = np.where(rms > 0.02, sob, base).astype(float)
    for i in range(1, n): g[i] = g[i - 1] + (g[i] - g[i - 1]) * (0.5 if g[i] < g[i - 1] else 0.05)
    gl = np.repeat(10 ** (g / 20), w); gl = np.pad(gl, (0, len(mu) - len(gl)), mode="edge"); return mu * gl

sfx = np.zeros_like(voz)
def add(t0, x):
    i0 = int(t0 * SR); x = x[: len(sfx) - i0]; sfx[i0:i0 + len(x)] += x
def tique(f=1800, a=0.35):
    L = int(0.05 * SR); return a * np.exp(-np.arange(L) / (0.008 * SR)) * np.sin(2 * np.pi * f * np.arange(L) / SR)
def whoosh(d=0.6, a=0.25):
    L = int(d * SR); r = rng.standard_normal(L); r = np.convolve(r, np.ones(60) / 60, "same")
    return a * r * np.sin(np.pi * np.arange(L) / L) ** 2
def impacto(a=0.6):
    L = int(1.2 * SR); x = np.arange(L) / SR; return a * np.exp(-x / 0.35) * np.sin(2 * np.pi * (48 - 10 * x) * x)
def hiss(d=1.6, a=0.22):
    L = int(d * SR); r = rng.standard_normal(L); r = r - np.convolve(r, np.ones(8) / 8, "same")
    return a * r * np.clip(np.arange(L) / (0.1 * SR), 0, 1) * np.exp(-np.arange(L) / (0.9 * SR))
json.dump({"dur": round(dur, 3), "blocos": tempos, "palavras": palavras}, open(pub / f"tempos-{lang}.json", "w"), indent=1, ensure_ascii=False)
T = {b["id"]: b for b in tempos}
# SFX nos mesmos tempos do Video.jsx (cortes = início dos blocos B2..B5)
for b in ("B2", "B3", "B4", "B5"): add(T[b]["ini"] - 0.35, whoosh())
add(T["B2"]["ini"] + 0.25, tique())                               # contador AGE 6 entra
w117 = [p for p in palavras if p["ini"] >= T["B5"]["ini"] and p["w"].strip(".,").lower() in ("one", "uno", "1")]
t117 = w117[0]["ini"] if w117 else T["B5"]["fim"] - 1.4
for i in range(6): add(t117 - 0.5 + i * 0.08, tique(2200, 0.18))  # contador rolando
add(t117, impacto(0.5)); add(t117 + 0.05, hiss())                # porta abre
wr = [p for p in palavras if p["ini"] >= T["B4"]["ini"] and p["w"].strip(".,").lower() in ("remember", "recuerda")]
add((wr[0]["ini"] if wr else T["B4"]["fim"] - 1.5), impacto(0.35))  # olhos abrem
mix = voz + ducking(voz, mus) + sfx * 0.8
mix *= 0.89 / np.max(np.abs(mix))
def salvar(p, x):
    with wave.open(str(p), "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
salvar(pub / f"mix-{lang}.wav", mix)
print(lang, "dur", round(dur, 2), tempos, "t117", t117)
print(" ".join(p["w"] for p in palavras))
