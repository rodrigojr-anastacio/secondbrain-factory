"""2 thumbs A e C (1280x720) do EMBALAGEM.md r3 do 003 (B reprovado no crivo): bases do Codex + texto composto aqui (nunca pelo gerador). Saída: thumbs/thumb-{A,B,C}.jpg"""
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
# ---------- A: still life + palavra (par de T1)
A = cover(Image.open(f"{AQ}/thumbs/base-A/TA.jpg")).convert("RGBA")
txt(A, (470, 150), "naughty list.", font(ANTON, 150), "white", stroke=9)
etiqueta(A, (860, 470), "RECALLED 2007", AMA, -7, size=38)
A.convert("RGB").save(f"{AQ}/thumbs/thumb-A.jpg", quality=90)
# ---------- C: rosto-emocao (par de T3)
C = cover(Image.open(f"{AQ}/thumbs/base-C/TC.jpg"), crop=0.0).convert("RGBA")
txt(C, (1010, 105), "WHO WRAPPED", font(ANTON, 98), AMA, stroke=9)
txt(C, (1010, 215), "THIS?", font(ANTON, 130), AMA, stroke=9)
C.convert("RGB").save(f"{AQ}/thumbs/thumb-C.jpg", quality=90)
# comparativo a 320x180
g = Image.new("RGB", (660, 190), "#15121C")
for i, n in enumerate("AC"):
    g.paste(Image.open(f"{AQ}/thumbs/thumb-{n}.jpg").resize((320, 180)), (10 + i * 330, 5))
g.save(f"{AQ}/thumbs/thumbs-comparativo.jpg", quality=88)
