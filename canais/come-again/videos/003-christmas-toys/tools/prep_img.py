"""jpg do Codex -> png em public/img; objetos O1x/O2x com recorte (fundo cinza liso -> alfa), + versão quadrada -q."""
import glob, os
import numpy as np
from PIL import Image, ImageFilter
AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); IMG = f"{AQ}/public/img"
for src in sorted(glob.glob(f"{AQ}/imagens/*.jpg")):
    n = os.path.basename(src)[:-4]
    im = Image.open(src).convert("RGB")
    if not n.startswith("O"):
        im.save(f"{IMG}/{n}.png"); continue
    a = np.asarray(im).astype(float)
    bg = np.median(np.concatenate([a[:20, :20].reshape(-1, 3), a[-20:, :20].reshape(-1, 3), a[:20, -20:].reshape(-1, 3), a[-20:, -20:].reshape(-1, 3)]), axis=0)
    d = np.sqrt(((a - bg) ** 2).sum(axis=2)); sat = a.max(axis=2) - a.min(axis=2)
    alfa = np.clip((d - 28) / 24, 0, 1) * np.where((sat < 25) & (a.mean(axis=2) > 60), 0.0, 1.0)
    m = Image.fromarray((alfa * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(0.8))
    r = im.copy(); r.putalpha(m); bb = r.getbbox()
    if not bb: print("VAZIO", n); continue
    r = r.crop(bb); r.save(f"{IMG}/{n}.png")
    L = max(r.size); q = Image.new("RGBA", (L, L), (0, 0, 0, 0)); q.paste(r, ((L - r.width) // 2, (L - r.height) // 2)); q.save(f"{IMG}/{n}-q.png")
    print(n, r.size)

import json
asp = {}
for f in sorted(glob.glob(f"{IMG}/O[0-9][0-9].png")):
    w, h = Image.open(f).size; asp[os.path.basename(f)] = round(w / h, 3)
json.dump(asp, open(f"{AQ}/midia/aspectos.json", "w"), indent=1); print(asp)
