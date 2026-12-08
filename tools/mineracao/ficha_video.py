#!/usr/bin/env python3
"""Ficha de 1 vídeo para a mineração navegada (08/12/2026): contact sheets (a cada 2 s nos 60 s iniciais; a cada 15 s no trecho) 480p + transcrição Whisper small (CPU).
Uso: ficha_video.py ID rotulo SAIDA [--max-min 12] [--so-transcrever]   (YouTube só via WARP; arquivos pesados em $TMPDIR)"""
import sys, os, subprocess, glob, shutil, wave, json, argparse
ap = argparse.ArgumentParser(); ap.add_argument("id"); ap.add_argument("rotulo"); ap.add_argument("saida"); ap.add_argument("--max-min", type=int, default=12); ap.add_argument("--so-transcrever", action="store_true"); ap.add_argument("--sem-transcrever", action="store_true")
a = ap.parse_args(); T = os.environ.get("TMPDIR", os.path.expanduser("~/cache/tmp")); W = f"{T}/ficha-{a.id}"; os.makedirs(W, exist_ok=True); os.makedirs(a.saida, exist_ok=True)
NODE = os.path.expanduser("~/.hermes/tools/node-26.12.1-linux-x64/bin/node"); YT = os.path.expanduser("~/workspace/fabrica-youtube/tools/.venv/bin/yt-dlp")
base = [YT, "-q", "--no-warnings", "--proxy", "socks5://127.0.0.1:40000", "--js-runtimes", f"node:{NODE}"]   # download inteiro pelo yt-dlp (o ffmpeg interno não usa o proxy: 403); o corte é feito depois
url = f"https://www.youtube.com/watch?v={a.id}"
if not a.so_transcrever:
    subprocess.run(base + ["-f", "bv*[height<=480]+ba/b[height<=480]/b", "--merge-output-format", "mp4", "-o", f"{W}/v.%(ext)s", url], check=True)
    v = glob.glob(f"{W}/v.*")[0]
    from PIL import Image
    def sheet(fps, ini, dur, cols, nome, w=240):
        os.makedirs(f"{W}/f", exist_ok=True)
        for f in glob.glob(f"{W}/f/*"): os.remove(f)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ini), "-t", str(dur), "-i", v, "-vf", f"fps={fps},scale={w}:-1", f"{W}/f/%04d.jpg"], check=True)
        fs = sorted(glob.glob(f"{W}/f/*.jpg")); ims = [Image.open(f) for f in fs]; h = ims[0].height; rows = (len(ims) + cols - 1) // cols
        c = Image.new("RGB", (cols * w, rows * h), "white")
        for i, im in enumerate(ims): c.paste(im, ((i % cols) * w, (i // cols) * h))
        q = 80
        while True:
            c.save(f"{a.saida}/{a.rotulo}-{nome}.jpg", quality=q)
            if os.path.getsize(f"{a.saida}/{a.rotulo}-{nome}.jpg") <= 1_000_000 or q <= 30: break
            q -= 10
        print(nome, len(ims), "quadros", os.path.getsize(f"{a.saida}/{a.rotulo}-{nome}.jpg") // 1024, "KB")
    sheet(0.5, 0, 60, 6, "abertura-2s")            # 30 quadros, 1 a cada 2 s, 60 s
    sheet(1 / 15, 0, a.max_min * 60, 8, "trecho-15s", 200)   # 1 a cada 15 s no trecho baixado
if not a.sem_transcrever:
    subprocess.run(base + ["-f", "ba[abr<=64]/ba/b", "-x", "--audio-format", "mp3", "-o", f"{W}/a.%(ext)s", url], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", str(a.max_min * 60), "-i", f"{W}/a.mp3", "-ac", "1", "-ar", "16000", f"{W}/a.wav"], check=True)
    import numpy as np
    from faster_whisper import WhisperModel
    w = wave.open(f"{W}/a.wav"); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    segs, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(x, language="en", vad_filter=True)
    L = [f"[{int(s.start)//60}:{int(s.start)%60:02d}] {s.text.strip()}" for s in segs]
    open(f"{a.saida}/{a.rotulo}-transcricao.txt", "w").write("\n".join(L) + "\n"); print("transcrição", len(L), "segmentos", sum(len(l.split()) for l in L), "palavras")
shutil.rmtree(W, ignore_errors=True)
