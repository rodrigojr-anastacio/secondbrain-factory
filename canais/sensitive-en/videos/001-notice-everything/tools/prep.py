#!/usr/bin/env python3
"""Prepara public/img: ilustrações (jpg), fotos reais reduzidas a 1920 px, vídeos reais; calcula brilho da grade por plano real -> src/reais.json"""
import json, os, subprocess, shutil, re
V = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.makedirs(f"{V}/public/img", exist_ok=True)
for f in os.listdir(f"{V}/imagens"):
    if f.endswith(".jpg") and not f.startswith("M"):
        d = f"{V}/public/img/{f}"
        if not os.path.exists(d): os.link(f"{V}/imagens/{f}", d)
tl = json.load(open(f"{V}/src/timeline.json"))
reais = {}
for p in tl["planos"]:
    if p["tipo"] not in ("foto", "video"): continue
    a = p["arquivo"]; nome = os.path.basename(a); src = f"{V}/{a}"; dst = f"{V}/public/img/{nome}"
    if p["tipo"] == "foto":
        if not os.path.exists(dst):
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", "scale=1920:-2", "-q:v", "3", dst], check=True)
    elif not os.path.exists(dst):
        os.link(src, dst)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip() or 0) if p["tipo"] == "video" else 0
    r = subprocess.run(["ffmpeg", "-nostats", "-loglevel", "info", "-ss", str(dur / 2 if dur else 0), "-i", src, "-frames:v", "1", "-vf", "scale=320:-2,signalstats,metadata=print:key=lavfi.signalstats.YAVG", "-f", "null", "-"], capture_output=True, text=True)
    m = re.findall(r"YAVG=([\d.]+)", r.stderr); y = float(m[-1]) if m else 100
    br = 1.2 if y < 55 else (1.0 if y < 100 else (0.8 if y < 140 else 0.66))
    reais[nome] = dict(dur=dur, yavg=y, brilho=br)
json.dump(reais, open(f"{V}/src/reais.json", "w"), indent=0)
print(len(reais), "reais;", len(os.listdir(f"{V}/public/img")), "arquivos em public/img")
