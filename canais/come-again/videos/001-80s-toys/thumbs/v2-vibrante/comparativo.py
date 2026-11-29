"""comparativo.jpg (v1 x v2 por conceito) e feed.jpg (home do YouTube simulada, modo escuro, v2 entre concorrentes reais) + feed-160.jpg (teste a 160 px)."""
import os, random
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.abspath(__file__)); V = os.path.abspath(f"{AQ}/../.."); F = f"{V}/public/fonts"
def f(n, s): return ImageFont.truetype(f"{F}/{n}", s)
# --- comparativo
cw, chh, top, lab = 426, 240, 70, 200
G = Image.new("RGB", (lab + 3 * cw + 40, top + 3 * (chh + 20) + 10), "#15121C"); d = ImageDraw.Draw(G)
for j, t in enumerate(["v1 (atual)", "v2 · 1", "v2 · 2"]): d.text((lab + j * (cw + 20) + 10, 18), t, font=f("Anton-Regular.ttf", 36), fill="#FFD23F")
for i, c in enumerate("ABC"):
    y = top + i * (chh + 20); d.text((20, y + 90), f"Thumb {c}", font=f("Anton-Regular.ttf", 34), fill="white")
    for j, p in enumerate([f"{V}/thumbs/thumb-{c}.jpg", f"{AQ}/{c}1.jpg", f"{AQ}/{c}2.jpg"]):
        G.paste(Image.open(p).convert("RGB").resize((cw, chh), Image.LANCZOS), (lab + j * (cw + 20), y))
G.save(f"{AQ}/comparativo.jpg", quality=88)
# --- feed simulado
conc = ["PZxGZWeoNXE", "bEzHN6CNrIo", "z0_wrQ0_ZDA", "O1kWMovWsdI", "C5dIl0scnY0", "gMxF_r8i0Ig"]
nossos = ["A1", "B1", "C1", "A2", "B2", "C2"]
ordem = [("n", nossos[0]), ("c", conc[0]), ("c", conc[1]), ("n", nossos[1]), ("c", conc[2]), ("n", nossos[2]),
         ("n", nossos[3]), ("c", conc[3]), ("c", conc[4]), ("n", nossos[4]), ("c", conc[5]), ("n", nossos[5])]
def feed(tw, nome, cols=4):
    th = tw * 9 // 16; gap = max(8, tw // 20); txt_h = max(30, tw // 4)
    rows = (len(ordem) + cols - 1) // cols; Wd = cols * tw + (cols + 1) * gap; Hd = rows * (th + txt_h) + (rows + 1) * gap
    I = Image.new("RGB", (Wd, Hd), "#0F0F0F"); d = ImageDraw.Draw(I)
    for k, (t, n) in enumerate(ordem):
        x = gap + (k % cols) * (tw + gap); y = gap + (k // cols) * (th + txt_h + gap)
        p = f"{AQ}/{n}.jpg" if t == "n" else f"{V}/embalagem/thumbs/{n}.jpg"
        im = Image.open(p).convert("RGB"); r = max(tw / im.width, th / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
        ox, oy = (im.width - tw) // 2, (im.height - th) // 2; I.paste(im.crop((ox, oy, ox + tw, oy + th)), (x, y))
        lh = max(4, tw // 28); d.rounded_rectangle((x, y + th + lh, x + tw * 0.9, y + th + 2 * lh), 3, fill="#3F3F3F")
        d.rounded_rectangle((x, y + th + 3 * lh, x + tw * 0.6, y + th + 4 * lh), 3, fill="#3F3F3F")
        if t == "n": d.text((x, y + th + 5 * lh - 2), n, font=f("Anton-Regular.ttf", max(12, tw // 14)), fill="#FFD23F")
    I.save(f"{AQ}/{nome}", quality=88)
feed(320, "feed.jpg"); feed(160, "feed-160.jpg")
print("ok")
