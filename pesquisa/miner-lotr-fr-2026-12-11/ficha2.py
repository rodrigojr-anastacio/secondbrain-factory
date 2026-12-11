#!/usr/bin/env python3
"""Ficha completa (09/12/2026): fases  media (download 480p + sheets + scene detect)  |  trans (Whisper small em blocos de 5 min, retomável)  |  fim (grava .txt/.json e apaga mp4).
Uso: ficha2.py FASE ID rotulo [--max-min 35]. Arquivos pesados em $TMPDIR/ficha2-ID."""
import sys, os, subprocess, glob, shutil, json, re, argparse, time
ap = argparse.ArgumentParser(); ap.add_argument("fase"); ap.add_argument("id"); ap.add_argument("rotulo"); ap.add_argument("--max-min", type=int, default=35); ap.add_argument("--orcamento", type=int, default=480); ap.add_argument("--lang", default="en")
a = ap.parse_args(); T = os.environ.get("TMPDIR", os.path.expanduser("~/cache/tmp")); W = f"{T}/ficha2-{a.id}"; os.makedirs(W, exist_ok=True)
OUT = os.path.dirname(os.path.abspath(__file__)) + "/fichas"; os.makedirs(OUT, exist_ok=True)
NODE = os.path.expanduser("~/.hermes/tools/node-26.12.1-linux-x64/bin/node"); YT = os.path.expanduser("~/workspace/fabrica-youtube/tools/.venv/bin/yt-dlp")
base = [YT, "-q", "--no-warnings", "--proxy", "socks5://127.0.0.1:40000", "--js-runtimes", f"node:{NODE}"]
url = f"https://www.youtube.com/watch?v={a.id}"; MAX = a.max_min * 60
if a.fase == "media":
    if not glob.glob(f"{W}/v.mp4"):
        subprocess.run(base + ["-f", "bv*[height<=480]+ba/b[height<=480]/b", "--merge-output-format", "mp4", "-o", f"{W}/v.%(ext)s", url], check=True)
    v = f"{W}/v.mp4"
    from PIL import Image
    def sheet(fps, dur, cols, nome, w=240):
        os.makedirs(f"{W}/f", exist_ok=True)
        for f in glob.glob(f"{W}/f/*"): os.remove(f)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", str(dur), "-i", v, "-vf", f"fps={fps},scale={w}:-1", f"{W}/f/%04d.jpg"], check=True)
        fs = sorted(glob.glob(f"{W}/f/*.jpg")); ims = [Image.open(f) for f in fs]; h = ims[0].height; rows = (len(ims) + cols - 1) // cols
        c = Image.new("RGB", (cols * w, rows * h), "white")
        for i, im in enumerate(ims): c.paste(im, ((i % cols) * w, (i // cols) * h))
        q = 70
        while True:
            c.save(f"{OUT}/{a.rotulo}-{nome}.jpg", quality=q)
            if os.path.getsize(f"{OUT}/{a.rotulo}-{nome}.jpg") <= 600_000 or q <= 30: break
            q -= 10
    sheet(0.5, 60, 6, "abertura-2s"); sheet(1 / 15, MAX, 8, "trecho-15s", 200)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-t", str(MAX), "-i", v, "-vf", "select='gt(scene,0.3)',showinfo", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    ts = [float(m) for m in re.findall(r"pts_time:([\d.]+)", r)]
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v], capture_output=True, text=True).stdout.strip()); d = min(dur, MAX)
    c60 = [t for t in ts if t < 60]
    res = dict(id=a.id, rotulo=a.rotulo, duracao_analisada_s=round(d), cortes_total=len(ts), cortes_por_min=round(len(ts) / (d / 60), 1), plano_medio_s=round(d / (len(ts) + 1), 1), cortes_60s=len(c60), plano_medio_60s=round(60 / (len(c60) + 1), 1), limiar=0.3)
    json.dump(res, open(f"{OUT}/{a.rotulo}-cortes.json", "w")); print(res)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", str(MAX), "-i", v, "-vn", "-ac", "1", "-ar", "16000", f"{W}/a.wav"], check=True)
elif a.fase == "trans":
    import wave, numpy as np
    from faster_whisper import WhisperModel
    w = wave.open(f"{W}/a.wav"); sr = w.getframerate(); n = w.getnframes(); x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
    pf = f"{W}/parcial.json"; P = json.load(open(pf)) if os.path.exists(pf) else dict(prox=0, linhas=[])
    m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2); t0 = time.time(); B = 300 * sr
    while P["prox"] * B < len(x) and time.time() - t0 < a.orcamento:
        i = P["prox"]; off = i * 300
        segs, _ = m.transcribe(x[i * B:(i + 1) * B], language=a.lang, vad_filter=True)
        for s in segs: t = off + int(s.start); P["linhas"].append(f"[{t//60}:{t%60:02d}] {s.text.strip()}")
        P["prox"] += 1; json.dump(P, open(pf, "w")); print("bloco", i, "ok", int(time.time() - t0), "s", flush=True)
    sys.exit(0 if P["prox"] * B >= len(x) else 3)
elif a.fase == "fim":
    P = json.load(open(f"{W}/parcial.json")); open(f"{OUT}/{a.rotulo}.txt", "w").write("\n".join(P["linhas"]) + "\n")
    print("transcrição", len(P["linhas"]), "segmentos", sum(len(l.split()) for l in P["linhas"]), "palavras"); shutil.rmtree(W, ignore_errors=True)
