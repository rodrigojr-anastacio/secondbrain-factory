#!/usr/bin/env python3
"""Recorte por chroma key (fundo verde #00B140) com despill -> PNG com alfa.

Uso (python da fábrica: tools/.venv/bin/python):
  chroma.py entrada.jpg saida.png [--chave 00B140] [--limiar 0.10 --suave 0.12] [--erosao 1] [--pena 1.2]

Como funciona:
  1. "verdice" de cada pixel = G - max(R, B) (normalizada), comparada com a do verde-chave;
     alfa = 1 - smoothstep(limiar, limiar+suave, verdice relativa).
  2. erosão do alfa (minfilter) para tirar o halo de 1-2 px e pena (blur gaussiano) leve na borda.
  3. despill: G limitado a max(R, B) * k nos pixels de borda/semitransparentes (e um pouco no corpo),
     para não ficar franja verde.
  4. borda: RGB dos pixels semitransparentes puxado para a cor média do próprio objeto (sem verde).
Criado em 09/12/2026 (sensitive-en, amostra de movimento).
"""
import argparse

import numpy as np
from PIL import Image, ImageFilter


def smoothstep(a, b, x):
    t = np.clip((x - a) / max(b - a, 1e-6), 0, 1)
    return t * t * (3 - 2 * t)


def recortar(img, chave=(0x00, 0xB1, 0x40), limiar=0.10, suave=0.12, erosao=1, pena=1.2, k_despill=1.0):
    rgb = np.asarray(img.convert("RGB")).astype(np.float32) / 255.0
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    verd = g - np.maximum(r, b)
    kr, kg, kb = [c / 255.0 for c in chave]
    verd_chave = kg - max(kr, kb)
    rel = verd / max(verd_chave, 1e-6)  # 1 = verde-chave puro, <=0 = sem verde
    alfa = 1.0 - smoothstep(limiar, limiar + suave, rel)

    a_img = Image.fromarray((alfa * 255).astype(np.uint8))
    if erosao > 0:
        a_img = a_img.filter(ImageFilter.MinFilter(2 * erosao + 1))
    if pena > 0:
        a_img = a_img.filter(ImageFilter.GaussianBlur(pena))
    alfa = np.asarray(a_img).astype(np.float32) / 255.0

    # despill: verde nunca acima de max(R,B)*k (em todo lugar; no corpo quase não muda nada)
    lim = np.maximum(r, b) * k_despill
    g2 = np.where(g > lim, lim + (g - lim) * 0.15, g)
    out = np.stack([r, g2, b], -1)

    # borda semitransparente: mistura com a cor média do objeto opaco (evita contorno escuro/verde)
    opaco = alfa > 0.98
    if opaco.any():
        media = out[opaco].mean(0)
        borda = (alfa > 0.02) & (alfa < 0.98)
        w = (1 - alfa[borda])[:, None] * 0.6
        out[borda] = out[borda] * (1 - w) + media * w
    out = np.clip(out, 0, 1)
    rgba = np.dstack([out, alfa])
    return Image.fromarray((rgba * 255).astype(np.uint8), "RGBA")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada")
    ap.add_argument("saida")
    ap.add_argument("--chave", default="00B140", help="cor do fundo em hex (padrão 00B140)")
    ap.add_argument("--limiar", type=float, default=0.10)
    ap.add_argument("--suave", type=float, default=0.12)
    ap.add_argument("--erosao", type=int, default=1, help="px de erosão do alfa (tira halo)")
    ap.add_argument("--pena", type=float, default=1.2, help="raio do blur da borda do alfa")
    ap.add_argument("--despill", type=float, default=1.0, help="G máximo = max(R,B)*k")
    a = ap.parse_args()
    ch = tuple(int(a.chave[i:i + 2], 16) for i in (0, 2, 4))
    im = recortar(Image.open(a.entrada), ch, a.limiar, a.suave, a.erosao, a.pena, a.despill)
    bbox = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    im.save(a.saida, optimize=True)
    print(f"ok {a.saida} {im.size} bbox_objeto={bbox}")


if __name__ == "__main__":
    main()
