"""3 thumbs A/B/C (1280x720) do EMBALAGEM.md r3: bases do Codex + texto composto aqui (nunca pelo gerador). Saída: thumbs/thumb-{A,B,C}.jpg"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = f"{AQ}/public/fonts"
W, H = 1280, 720
CARV, AMA, CIA, MAG, VERM, VERDE, PAPEL, LAR = "#15121C", "#FFD23F", "#22D3EE", "#FF3D8B", "#E63946", "#2BC46B", "#F4EBDD", "#FF8C1A"
def font(n, s): return ImageFont.truetype(f"{F}/{n}", s)
ANTON = "Anton-Regular.ttf"
def cover(im, w=W, h=H, crop=0.02):
    im = im.convert("RGB"); a, b = im.size; dx, dy = int(a * crop), int(b * crop); im = im.crop((dx, dy, a - dx, b - dy))
    r = max(w / im.width, h / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2; return im.crop((x, y, x + w, y + h))
def txt(base, xy, s, f, fill, stroke=8, sc=CARV, rot=0, shadow=True, anchor="mm"):
    pad = 80; d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1))); bb = d0.textbbox((0, 0), s, font=f, stroke_width=stroke, anchor="lt")
    L = Image.new("RGBA", (bb[2] + 2 * pad, bb[3] + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if shadow: d.text((pad + 7, pad + 9), s, font=f, fill=sc, stroke_width=stroke, stroke_fill=sc)
    d.text((pad, pad), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc)
    L = L.rotate(rot, expand=True, resample=Image.BICUBIC); base.paste(L, (int(xy[0] - L.width / 2), int(xy[1] - L.height / 2)), L)
def etiqueta(base, xy, s, cor, rot, size=40):
    f = font(ANTON, size); d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1))); bb = d0.textbbox((0, 0), s, font=f)
    w, h = bb[2] + 36, bb[3] + 26; L = Image.new("RGBA", (w + 24, h + 24), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle((14, 14, w + 12, h + 12), fill=CARV); d.rectangle((6, 6, w, h), fill=cor, outline=CARV, width=5); d.text((6 + 18, 6 + 8), s, font=f, fill=CARV)
    L = L.rotate(rot, expand=True, resample=Image.BICUBIC); base.paste(L, (int(xy[0] - L.width / 2), int(xy[1] - L.height / 2)), L)
# ---------- A: still life + palavra
A = cover(Image.open(f"{AQ}/thumbs/base/TA.jpg"))
A = A.convert("RGBA")
txt(A, (1020, 150), "too late.", font(ANTON, 125), "white", stroke=8)
etiqueta(A, (860, 470), "BANNED 1988", AMA, -7); etiqueta(A, (215, 640), "WARNING 1994", CIA, 6); etiqueta(A, (1050, 650), "SEIZED 1985", MAG, -5)
A.convert("RGB").save(f"{AQ}/thumbs/thumb-A.jpg", quality=90)
# ---------- B: grade de produtos em papel claro
B = Image.new("RGB", (W, H), PAPEL); d = ImageDraw.Draw(B)
for x in range(0, W, 40): d.line((x, 0, x, H), fill="#EADFCB", width=1)
itens = [("O10", "'85", "'89"), ("O01", "'70", "'88"), ("O15", "'77", "'99"), ("O22", "'82", "'88"), ("O17", "'83", "'09"), ("O19", "'80", "'94")]
cw, ch = 400, 345
for i, (o, a, b) in enumerate(itens):
    cx, cy = 40 + (i % 3) * (cw + 20) + cw // 2, 25 + (i // 3) * (ch + 20)
    im = Image.open(f"{AQ}/public/img/{o}.png").convert("RGBA"); r = min((cw - 40) / im.width, 175 / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel("A").point(lambda v: 150 if v > 40 else 0))
    ox, oy = cx - im.width // 2, cy + 5 + (175 - im.height) // 2
    cont = im.getchannel("A").filter(ImageFilter.MaxFilter(9)); bk = Image.new("RGBA", im.size, (21, 18, 28, 255)); bk.putalpha(cont)
    B.paste(sh, (ox + 9, oy + 11), sh); B.paste(bk, (ox, oy), bk); B.paste(im, (ox, oy), im)
    f = font(ANTON, 88); y = cy + 190
    s1, s2 = a, b; w1 = d.textlength(s1, f); wa = d.textlength("→", f); w2 = d.textlength(s2, f); x0 = cx - (w1 + wa + w2 + 28) / 2
    for s, xx, c in ((s1, x0, VERM), ("→", x0 + w1 + 14, CARV), (s2, x0 + w1 + wa + 28, VERDE)):
        d.text((xx + 4, y + 5), s, font=f, fill=CARV, stroke_width=3, stroke_fill=CARV); d.text((xx, y), s, font=f, fill=c, stroke_width=3, stroke_fill=CARV)
    if o == "O17": d.ellipse((cx - 195, cy + 180, cx + 195, cy + 300), outline=AMA, width=10)
B.save(f"{AQ}/thumbs/thumb-B.jpg", quality=90)
# ---------- C: antes × hoje
def fit(im, crop):
    bg = cover(im, 640, 720, crop).filter(ImageFilter.GaussianBlur(25)); im = im.convert("RGB"); a, b = im.size; dx, dy = int(a * crop), int(b * crop); im = im.crop((dx, dy, a - dx, b - dy))
    im = im.resize((640, round(640 * im.height / im.width)), Image.LANCZOS); bg.paste(im, (0, (720 - im.height) // 2)); return bg
L_ = fit(Image.open(f"{AQ}/imagens/F01.jpg"), 0.0); R_ = fit(Image.open(f"{AQ}/thumbs/base/TC.jpg"), 0.02)
C = Image.new("RGB", (W, H)); C.paste(L_, (0, 0)); C.paste(R_, (640, 0)); d = ImageDraw.Draw(C); d.rectangle((634, 0, 646, H), fill=AMA)
d.rectangle((0, 0, W, 175), fill=CARV); d.rectangle((0, 175, W, 185), fill=AMA)
f = font(ANTON, 150); w1 = d.textlength("WHY ", f); w2 = d.textlength("ORANGE?", f); x0 = (W - w1 - w2) / 2
d.text((x0, 6), "WHY ", font=f, fill="white"); d.text((x0 + w1, 6), "ORANGE?", font=f, fill=LAR)
etiqueta(C, (150, 640), "1987", PAPEL, -4, 54); etiqueta(C, (1120, 640), "TODAY", "white", 4, 54)
C.save(f"{AQ}/thumbs/thumb-C.jpg", quality=90)
for n in "ABC": print(n, os.path.getsize(f"{AQ}/thumbs/thumb-{n}.jpg") // 1024, "KB")
