"""Thumbs 002 (12/12/2026): compõe texto/marcadores sobre as bases Codex (sem texto). Reusa funções do 001 v2.
Uso: python compor.py A|B|C <saida.jpg> [bases...]  → gera também <saida>-168.jpg e -320.jpg."""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../001-notice-everything/thumbs/v2"))
from compor import W, H, F, cormorant, caber, faixa, marca, base_reduz_borrada  # noqa
AMARELO, BRANCO, VERM = (246, 206, 40), (246, 243, 236), (214, 32, 32)
anton = lambda t: ImageFont.truetype(F + "Anton-Regular.ttf", t)

def anton_bloco(im, linhas, x, ycentro, larg, cores, tam_max=200):
    d = ImageDraw.Draw(im)
    tam = tam_max
    while tam > 60:
        if all(d.textbbox((0, 0), l, font=anton(tam))[2] <= larg for l in linhas): break
        tam -= 4
    f = anton(tam); lh = int(tam * 1.08); y = ycentro - lh * len(linhas) // 2
    for l, c in zip(linhas, cores):
        b = d.textbbox((0, 0), l, font=f)
        d.text((x - b[0], y - b[1]), l, font=f, fill=c, stroke_width=6, stroke_fill=(10, 10, 12)); y += lh
    return im

def circulo(im, caixa, larg=9):
    c = Image.new("RGBA", im.size, (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
    dc.ellipse(caixa, outline=VERM + (255,), width=larg)
    return Image.alpha_composite(im.convert("RGBA"), c).convert("RGB")

def main():
    qual, saida, *bases = sys.argv[1:]
    if qual == "A":
        im = Image.open(bases[0]).convert("RGB").resize((W, H), Image.LANCZOS)
        im = circulo(im, (850, 440, 1110, 720 + 40), 10)
        im = anton_bloco(im, ["NOT", "HEALED.", "NUMB."], 60, 330, 470, [BRANCO, BRANCO, AMARELO], 200)
    elif qual == "B":
        im = Image.open(bases[0]).convert("RGB").resize((W, H), Image.LANCZOS)
        im = anton_bloco(im, ["UNTIL", "YOU", "BREAK."], 60, 320, 470, [BRANCO, BRANCO, AMARELO], 200)
    elif qual == "C":
        im = Image.new("RGB", (W, H), (14, 14, 18))
        for i, bp in enumerate(bases[:2]):
            b = Image.open(bp).convert("RGB").resize((960, 540), Image.LANCZOS).crop((250, 0, 890, 540))
            if i == 1:  # r2: o traço do "depois" sumia a 160 px → mais contraste, ainda sem cor
                from PIL import ImageOps, ImageEnhance
                b = ImageEnhance.Contrast(ImageOps.autocontrast(b, cutoff=1)).enhance(1.08)
            im.paste(b, (i * (W // 2), H - 540))
        d = ImageDraw.Draw(im); d.rectangle((W // 2 - 4, 0, W // 2 + 4, H), fill=(12, 12, 14))
        # r3: frase de perda grande no topo + rótulos de tempo pequenos no pé de cada metade
        f = anton(150); txt = "YOU'RE FADING."; b = d.textbbox((0, 0), txt, font=f)
        d.text(((W - (b[2] - b[0])) // 2 - b[0], 14 - b[1]), txt, font=f, fill=AMARELO, stroke_width=6, stroke_fill=(10, 10, 12))
        f = anton(64)
        for txt, xd, cor in (("YEAR 1", W // 2 - 24, BRANCO), ("YEAR 10", W - 24, BRANCO)):
            b = d.textbbox((0, 0), txt, font=f)
            d.text((xd - (b[2] - b[0]) - b[0], H - 24 - (b[3] - b[1]) - b[1]), txt, font=f, fill=cor, stroke_width=5, stroke_fill=(10, 10, 12))
    im = marca(im)
    im.save(saida, quality=92, optimize=True)
    for w in (168, 320):
        im.resize((w, int(w * 9 / 16)), Image.LANCZOS).save(saida.replace(".jpg", f"-{w}.jpg"), quality=92)

if __name__ == "__main__":
    main()
