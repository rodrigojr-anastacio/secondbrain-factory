#!/usr/bin/env python3
"""Piano calmo sintetizado em numpy (sem amostras nem licença de terceiros), para a trilha do sensitive-en.

Síntese aditiva: cada nota = 2 cordas levemente desafinadas × até 14 harmônicos com inarmonicidade de corda
(f_n = n·f·sqrt(1+B·n²)), amplitude ~ 1/n^1.4 (mais escuro em notas suaves), decaimento em 2 estágios (rápido +
lento, harmônicos agudos morrem antes), ataque suave (raised-cosine ~12 ms) e pedal de sustentação (as notas
soam até o fim natural). Arpejos espaçados numa progressão lenta + uma voz aguda esparsa; humanização de tempo
e intensidade pela seed. Reverb por convolução com IR sintética (ruído estéreo com decaimento exponencial
que escurece com o tempo, pré-delay 22 ms). Fade in/out e normalização de loudness medida com ffmpeg ebur128.

Uso (python da fábrica):
  tools/.venv/bin/python tools/piano.py --saida public/audio/piano.wav --duracao 25 [--seed 3]
      [--tonalidade A --modo menor] [--bpm 64] [--lufs -19] [--reverb 0.38]
Progressões: menor = i–VI–III–VII (Am–F–C–G em A); maior = I–V–vi–IV.
Criado em 09/12/2026 (amostra de movimento do sensitive-en).
"""
import argparse
import json
import re
import subprocess
import wave

import numpy as np

SR = 48000
NOTAS = {"C": 0, "C#": 1, "DB": 1, "D": 2, "D#": 3, "EB": 3, "E": 4, "F": 5, "F#": 6, "GB": 6, "G": 7,
         "G#": 8, "AB": 8, "A": 9, "A#": 10, "BB": 10, "B": 11}


def midi_hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def nota(m, vel, dur, rng):
    """Uma nota de piano (mono), m = MIDI, vel 0..1, dur = segundos de som (até o decaimento)."""
    f0 = midi_hz(m)
    n = int(dur * SR)
    t = np.arange(n) / SR
    B = 0.00035 * (1 + max(0, m - 60) / 30)
    brilho = 0.6 + 0.8 * vel
    tau_lento = np.interp(m, [36, 60, 84], [7.0, 4.2, 1.8])
    tau_rapido = np.interp(m, [36, 60, 84], [0.9, 0.55, 0.3])
    sinal = np.zeros(n, np.float64)
    fases = rng.random(15) * 2 * np.pi  # mesma fase nas 2 cordas (fase aleatória por corda cancelava a nota)
    for corda, cents in enumerate((-0.6, 0.7)):
        fc = f0 * 2 ** (cents / 1200)
        for h in range(1, 15):
            fh = h * fc * np.sqrt(1 + B * h * h)
            if fh > 9000:
                break
            amp = (1 / h ** (1.4 + (1 - brilho) * 0.8)) * (1 if h == 1 else 0.85)
            if h in (7, 14):
                amp *= 0.3  # ponto de martelo ~1/7 da corda abafa esses harmônicos
            k = 1 + 0.55 * (h - 1)
            env = 0.55 * np.exp(-t * k / tau_rapido) + 0.45 * np.exp(-t * k / tau_lento)
            fase = fases[h]
            sinal += amp * env * np.sin(2 * np.pi * fh * t + fase)
    ataque = int(0.012 * SR)
    sinal[:ataque] *= 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, ataque))
    fim = int(0.25 * SR)
    sinal[-fim:] *= np.linspace(1, 0, fim) ** 2
    return sinal * vel * 0.25 * np.interp(m, [36, 48, 62], [0.5, 0.7, 1.0])  # graves contidos (sem embolar)


def acordes(tonica, modo):
    """Graus da progressão em semitons a partir da tônica + qualidade."""
    if modo == "menor":  # i – VI – III – VII
        return [(0, "m"), (8, "M"), (3, "M"), (10, "M")]
    return [(0, "M"), (7, "M"), (9, "m"), (5, "M")]  # I – V – vi – IV


def compor(dur, tonica_pc, modo, bpm, rng):
    beat = 60 / bpm
    compasso = 4 * beat
    eventos = []  # (tempo, midi, vel)
    prog = acordes(tonica_pc, modo)
    nc = int(np.ceil(dur / compasso)) + 1
    for c in range(nc):
        t0 = c * compasso
        grau, q = prog[c % len(prog)]
        raiz = 45 + ((tonica_pc - 9 + grau) % 12)  # baixo em torno de A2
        if raiz > 50:
            raiz -= 12
        terca = 3 if q == "m" else 4
        # arpejo espaçado: baixo, quinta, terça (oitava acima), quinta aguda; colcheia extra às vezes
        padrao = [(0, raiz, 0.55), (1, raiz + 7, 0.36), (2, raiz + 12 + terca, 0.40), (3, raiz + 19, 0.32)]
        if rng.random() < 0.5:
            padrao.append((3.5, raiz + 12 + terca, 0.24))
        for b, m, v in padrao:
            eventos.append((t0 + b * beat, m, v))
        # voz aguda esparsa (1 nota a cada 2 compassos), nota do acorde na região de C5–A5
        if c % 2 == 1:
            esc = [raiz + 24, raiz + 24 + terca, raiz + 31]
            m = int(rng.choice([x for x in esc if 70 <= x <= 84] or esc))
            eventos.append((t0 + rng.choice([0.5, 1.5, 2]) * beat, m, 0.30))
    out = []
    for t, m, v in eventos:
        if t >= dur - 1.5:
            continue
        out.append((max(0, t + rng.normal(0, 0.012)), m, float(np.clip(v * rng.normal(1, 0.08), 0.1, 1))))
    return out


def ir_sintetica(rt60, rng, pre=0.022):
    n = int((rt60 * 1.2 + pre) * SR)
    t = np.arange(n) / SR
    ir = np.zeros((n, 2))
    p = int(pre * SR)
    decai = np.exp(-6.91 * t / rt60)
    for ch in range(2):
        ruido = rng.normal(0, 1, n) * decai
        # escurece com o tempo: média móvel exponencial com coeficiente crescente
        X = np.fft.rfft(ruido)
        fr = np.fft.rfftfreq(n, 1 / SR)
        X *= 1 / (1 + (fr / 5000) ** 2)
        ruido = np.fft.irfft(X, n)
        escuro = np.convolve(ruido, np.ones(9) / 9, mode="same")
        mix = np.clip(t / (rt60 * 0.6), 0, 1)
        ir[:, ch] = ruido * (1 - mix) + escuro * mix
    ir[:p] = 0
    ir /= np.sqrt((ir ** 2).sum(0, keepdims=True))
    return ir


def convolver(x, ir):
    n = len(x) + len(ir) - 1
    nfft = 1 << (n - 1).bit_length()
    out = np.zeros((n, 2))
    for ch in range(2):
        out[:, ch] = np.fft.irfft(np.fft.rfft(x[:, ch], nfft) * np.fft.rfft(ir[:, ch], nfft), nfft)[:n]
    return out


def gravar(caminho, x):
    pcm = (np.clip(x, -1, 1) * 32767).astype("<i2")
    with wave.open(caminho, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def medir(caminho):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", caminho, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    txt = r.stderr
    i = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", txt)[-1])
    pk = re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", txt)
    return i, (float(pk[-1]) if pk else None)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--duracao", type=float, default=25)
    ap.add_argument("--seed", type=int, default=3)
    ap.add_argument("--tonalidade", default="A")
    ap.add_argument("--modo", default="menor", choices=["menor", "maior"])
    ap.add_argument("--bpm", type=float, default=64)
    ap.add_argument("--lufs", type=float, default=-19)
    ap.add_argument("--reverb", type=float, default=0.38, help="proporção wet (0..1)")
    ap.add_argument("--rt60", type=float, default=2.8)
    ap.add_argument("--fade-in", type=float, default=1.5)
    ap.add_argument("--fade-out", type=float, default=2.5)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    tonica = NOTAS[a.tonalidade.upper()]
    n = int(a.duracao * SR)
    seco = np.zeros((n + 8 * SR, 2))
    evs = compor(a.duracao, tonica, a.modo, a.bpm, rng)
    for t, m, v in evs:
        s = nota(m, v, np.interp(m, [36, 84], [7.5, 3.5]), rng)
        i0 = int(t * SR)
        pan = np.clip((m - 60) / 40, -0.5, 0.5)  # graves um pouco à esquerda, agudos à direita
        gl, gr = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
        seco[i0:i0 + len(s), 0] += s * gl
        seco[i0:i0 + len(s), 1] += s * gr
    seco = seco[:n]
    molhado = convolver(seco, ir_sintetica(a.rt60, rng))[:n]
    x = seco * (1 - a.reverb) + molhado * a.reverb * 2.2
    fi, fo = int(a.fade_in * SR), int(a.fade_out * SR)
    x[:fi] *= (np.linspace(0, 1, fi) ** 2)[:, None]
    x[-fo:] *= (np.linspace(1, 0, fo) ** 1.5)[:, None]
    x /= np.abs(x).max() + 1e-9
    x *= 0.5
    gravar(a.saida, x)
    i, _ = medir(a.saida)
    ganho = 10 ** ((a.lufs - i) / 20)
    x *= ganho
    pico = np.abs(x).max()
    if pico > 0.89:  # teto ~ -1 dBFS
        x *= 0.89 / pico
    gravar(a.saida, x)
    i2, pk2 = medir(a.saida)
    print(json.dumps({"saida": a.saida, "notas": len(evs), "lufs": i2, "pico_dbfs": pk2, "duracao": a.duracao,
                      "tonalidade": a.tonalidade, "modo": a.modo, "bpm": a.bpm, "seed": a.seed}))


if __name__ == "__main__":
    main()
