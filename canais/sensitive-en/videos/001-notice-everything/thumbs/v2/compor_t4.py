"""Thumb T4 "duas mentes" (10/12/2026, modelada no Pursuit of Wonder): base Codex sem texto +
'"i'm fine"' sussurrado perto da boca da figura da esquerda + marca no canto inferior esquerdo.
Uso: python compor_t4.py <base.jpg> <saida.jpg> [tam_fala] [x_esq] [y_topo] [--fio-fino]
Reaproveita marca()/cormorant() de compor.py (T1–T3) sem alterá-lo."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from compor import W, H, PAPEL, cormorant, marca

def escurece_canto(im, raio=360, forca=170):
    """Sombra suave no canto inferior esquerdo para a marca ler sobre o ombro laranja."""
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    d.ellipse((-raio, H - raio, raio, H + raio), fill=forca)
    m = m.filter(ImageFilter.GaussianBlur(raio // 3))
    return Image.composite(Image.new("RGB", (W, H), (12, 9, 8)), im, m)

def engrossa_fio(im, x0=270, x1=800, faixa=(150, 350), larg=8):
    """Redesenha o fio azul da base mais grosso (crivo r1: some a 168 px): acha o centro do fio por coluna e traça por cima."""
    a = np.asarray(im).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (b > r + 25) & (b > 70)
    pts = []
    for x in range(x0, x1, 4):
        ys = np.where(m[faixa[0]:faixa[1], x])[0]
        if len(ys) and ys.max() - ys.min() < 14: pts.append((x, faixa[0] + float(np.median(ys))))
    xs = np.array([p[0] for p in pts]); ys = np.convolve(np.array([p[1] for p in pts]), np.ones(5) / 5, mode="same")
    ys[:2] = [p[1] for p in pts[:2]]; ys[-2:] = [p[1] for p in pts[-2:]]
    linha = list(zip(xs.tolist(), ys.tolist()))
    c = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.line(linha, fill=(28, 58, 104, 255), width=larg, joint="curve")
    d.line([(x, y - 1) for x, y in linha], fill=(191, 212, 240, 150), width=2, joint="curve")
    return Image.alpha_composite(im.convert("RGBA"), c.filter(ImageFilter.GaussianBlur(0.6))).convert("RGB")

def fala(im, txt, tam, cx, y):
    f = cormorant(tam, 600, italico=True)
    d = ImageDraw.Draw(im); b = d.textbbox((0, 0), txt, font=f)
    x = cx - b[0]; yy = y - b[1]  # cx = borda esquerda (logo à frente dos lábios)
    sombra = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sombra).text((x + 2, yy + 3), txt, font=f, fill=(0, 0, 0, 220))
    im = Image.alpha_composite(im.convert("RGBA"), sombra.filter(ImageFilter.GaussianBlur(3))).convert("RGB")
    ImageDraw.Draw(im).text((x, yy), txt, font=f, fill=PAPEL)
    return im

def main():
    base, saida = sys.argv[1:3]
    tam = int(sys.argv[3]) if len(sys.argv) > 3 else 64
    cx = int(sys.argv[4]) if len(sys.argv) > 4 else 405
    y = int(sys.argv[5]) if len(sys.argv) > 5 else 484
    im = Image.open(base).convert("RGB").resize((W, H), Image.LANCZOS)
    im = escurece_canto(im)
    if "--fio-fino" not in sys.argv: im = engrossa_fio(im)
    im = fala(im, "“i'm fine”", tam, cx, y)
    im = marca(im)
    im.save(saida, quality=92, optimize=True)
    im.resize((168, 94), Image.LANCZOS).save(saida.replace(".jpg", "-168.jpg"), quality=92)

if __name__ == "__main__":
    main()
