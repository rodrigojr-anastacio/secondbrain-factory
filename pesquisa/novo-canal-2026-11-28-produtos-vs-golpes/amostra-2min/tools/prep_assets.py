"""Prepara a mídia da amostra PFS: jpg do Codex -> png em remotion/public/img, recorte (alfa) de O01/O02 e recortes dos documentos PD (govinfo).
Rodar com PYTHONPATH=~/cache/tmp/pymupdf (pymupdf) e PDFs em ~/cache/tmp/pfs-docs. Gera docs_pos.json."""
import json, os, glob, shutil
import numpy as np
from PIL import Image, ImageFilter
import pymupdf
AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{AQ}/remotion/public/img"
for src in glob.glob(f"{AQ}/fonte-img/cartoon/C*.jpg") + glob.glob(f"{AQ}/fonte-img/foto/V*.jpg"):
    Image.open(src).convert("RGB").save(f"{IMG}/{os.path.basename(src)[:-4]}.png")
# recorte dos objetos: fundo cinza liso -> alfa
for o in ("O01", "O02"):
    im = Image.open(f"{AQ}/fonte-img/cartoon/{o}.jpg").convert("RGB"); a = np.asarray(im).astype(float)
    bg = np.median(np.concatenate([a[:20, :20].reshape(-1, 3), a[-20:, :20].reshape(-1, 3), a[:20, -20:].reshape(-1, 3), a[-20:, -20:].reshape(-1, 3)]), axis=0)
    d = np.sqrt(((a - bg) ** 2).sum(axis=2))
    sat = a.max(axis=2) - a.min(axis=2)            # sombra do chão é cinza (pouca saturação); o objeto tem cor ou contorno escuro
    alfa = np.clip((d - 28) / 24, 0, 1) * np.where((sat < 25) & (a.mean(axis=2) > 60), 0.0, 1.0)
    m = Image.fromarray((alfa * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(0.8))
    rgba = im.copy(); rgba.putalpha(m)
    rgba = rgba.crop(rgba.getbbox()); rgba.save(f"{IMG}/{o}.png"); print(o, rgba.size)
    L = max(rgba.size); q = Image.new("RGBA", (L, L), (0, 0, 0, 0)); q.paste(rgba, ((L - rgba.width) // 2, (L - rgba.height) // 2)); q.save(f"{IMG}/{o}-q.png")  # quadrado: ícones do CheckX/CartaoItem
# documentos: (arquivo, página, crop pt [x0,y0,x1,y1], nome, linhas a grifar [x0,y0,x1,y1] em pt)
PDF = os.path.expanduser("~/cache/tmp/pfs-docs")
DOCS = [
 ("FR-1970-12-19.pdf", 40, [365, 270, 560, 400], "doc_fr_1970-12-19_p19267.png", [[377, 293, 543, 301], [377, 301, 544, 310], [377, 309, 543, 318], [377, 318, 509, 326]]),
 ("CREC.pdf", 2, [365, 98, 545, 175], "doc_congrec_1988-05-18.png", [[371, 117, 536, 127], [371, 124, 536, 135]]),
 ("FR-1988-11-18.pdf", 246, [200, 495, 390, 640], "doc_fr_1988-11-18_1306.png", [[218, 530, 369, 540], [210, 539, 241, 549]]),
 ("FR-1971-11-19.pdf", 15, [195, 440, 390, 640], "doc_fr_1971-11-19_clackers.png", [[211, 543, 377, 552]]),
]
pos = {}
for f, pg, c, nome, gr in DOCS:
    p = pymupdf.open(f"{PDF}/{f}")[pg]
    w, h = c[2] - c[0], c[3] - c[1]
    pad = 0.0
    if w / h > 1.6:                      # recorte muito largo: acrescenta margem de papel em cima e embaixo (aspecto <= 1,6)
        pad = (w / 1.6 - h) / 2
    pix = p.get_pixmap(dpi=260, clip=pymupdf.Rect(*c)); pix.save(f"{IMG}/{nome}")
    if pad:
        im = Image.open(f"{IMG}/{nome}").convert("RGB"); papel = im.getpixel((2, 2)); py = round(pad * 260 / 72)
        nv = Image.new("RGB", (im.width, im.height + 2 * py), papel); nv.paste(im, (0, py)); nv.save(f"{IMG}/{nome}")
    h2 = h + 2 * pad
    pos[nome] = dict(aspecto=round(w / h2, 4), grifo=[[round((r[0] - c[0]) / w, 4), round((r[1] - c[1] + pad) / h2, 4), round((r[2] - c[0]) / w, 4), round((r[3] - c[1] + pad) / h2, 4)] for r in gr])
json.dump(pos, open(f"{AQ}/docs_pos.json", "w"), indent=1)
print(json.dumps(pos)[:300])
