"""Prancha das thumbs v2: as 4 grandes lado a lado + as 3 a 168 px (tamanho real e ampliadas 2×)."""
import os
from PIL import Image, ImageDraw, ImageFont
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../remotion/public/fonts/CormorantGaramond-VF.ttf")
f = ImageFont.truetype(F, 34); f.set_variation_by_axes([600])
ks = ["T1", "T2", "T3", "T4"]; P = Image.new("RGB", (len(ks) * 820 + 40, 40 + 60 + 461 + 60 + 94 + 30 + 188 + 40), (26, 26, 30)); d = ImageDraw.Draw(P)
d.text((20, 20), "Feels Too Deeply · 001 · thumbs v2 (refs do Rodrigo, 10/12/2026)", font=f, fill=(237, 230, 216))
for i, k in enumerate(ks):
    x = 20 + i * 820; im = Image.open(f"{k}.jpg")
    d.text((x, 80), k, font=f, fill=(244, 184, 64)); P.paste(im.resize((800, 450)), (x, 125))
    y = 125 + 450 + 50; d.text((x, y - 45), "168 px (real) e 2×", font=f, fill=(154, 166, 178))
    s = im.resize((168, 94), Image.LANCZOS); P.paste(s, (x, y)); P.paste(s.resize((336, 188), Image.NEAREST), (x + 190, y))
P.save("PRANCHA.jpg", quality=90)
