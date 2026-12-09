#!/usr/bin/env python3
"""Texturas geradas em código para o projeto Remotion do sensitive-en (sem banco de imagens, US$ 0).

Gera em public/ (fora do git):
  tex/papel.png          grão de papel aquarela 1920x1080, cinza centrado em 128 (blend overlay/soft-light)
  tex/nevoa-a.png, -b    névoa branca com alfa, 3840x1080 (larga para deslizar), duas camadas de escala diferente
  mask/tempo.png         mapa da transição "aquarela que pinta" (cinza = hora em que a tinta chega a cada pixel),
                         960x540; o limiar animado e a borda de pigmento são feitos no componente PintaAquarela

Uso: tools/.venv/bin/python tools/texturas.py [--public public] [--seed 7] [--origem 0.15,0.55]
Criado em 09/12/2026 (amostra de movimento).
"""
import argparse
import os

import numpy as np
from PIL import Image, ImageFilter


def ruido_fractal(w, h, rng, oitavas=6, base=4, persist=0.55):
    """Value noise fractal (soma de grades aleatórias ampliadas bicúbicas), 0..1."""
    acc = np.zeros((h, w), np.float32)
    amp, tot = 1.0, 0.0
    for o in range(oitavas):
        gw, gh = max(2, int(base * 2 ** o * w / h)), max(2, int(base * 2 ** o))
        grade = (rng.random((gh, gw)) * 255).astype(np.uint8)
        im = Image.fromarray(grade).resize((w, h), Image.BICUBIC)
        acc += amp * (np.asarray(im).astype(np.float32) / 255.0)
        tot += amp
        amp *= persist
    acc /= tot
    acc = (acc - acc.min()) / (acc.max() - acc.min() + 1e-6)
    return acc


def smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def papel(pub, rng):
    w, h = 1920, 1080
    fino = rng.normal(0, 1, (h, w)).astype(np.float32)
    fino = np.asarray(Image.fromarray(((fino * 0.5 + 0.5).clip(0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) / 255 - 0.5
    manchas = ruido_fractal(w, h, rng, oitavas=5, base=3) - 0.5
    fibras = ruido_fractal(w, h, rng, oitavas=3, base=40) - 0.5
    v = 128 + fino * 70 + manchas * 26 + fibras * 18
    Image.fromarray(v.clip(0, 255).astype(np.uint8), "L").save(os.path.join(pub, "tex/papel.png"), optimize=True)


def nevoa(pub, rng, nome, base, densidade):
    w, h = 3840, 1080
    n = ruido_fractal(w, h, rng, oitavas=5, base=base, persist=0.5)
    # emenda horizontal: mistura com o próprio espelho nas pontas para poder repetir
    x = np.linspace(0, 1, w)[None, :]
    n = n * (1 - smooth(0.85, 1.0, x)) + n[:, ::-1] * smooth(0.85, 1.0, x)
    y = np.linspace(0, 1, h)[:, None]
    faixa = smooth(0.25, 0.65, y) * (1 - 0.35 * smooth(0.85, 1.0, y))  # mais névoa da metade para baixo
    a = smooth(0.35, 0.85, n) * faixa * densidade
    rgba = np.dstack([np.full((h, w), 236), np.full((h, w), 232), np.full((h, w), 224), (a * 255)]).astype(np.uint8)
    Image.fromarray(rgba, "RGBA").filter(ImageFilter.GaussianBlur(6)).save(os.path.join(pub, f"tex/{nome}.png"), optimize=True)


def pinta(pub, rng, origem):
    w, h = 960, 540
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    ox, oy = origem[0] * w, origem[1] * h
    dist = np.sqrt(((xx - ox) / w * 1.0) ** 2 + ((yy - oy) / w) ** 2)
    dist /= dist.max()
    baixo = ruido_fractal(w, h, rng, oitavas=4, base=2)
    medio = ruido_fractal(w, h, rng, oitavas=5, base=8)
    alto = ruido_fractal(w, h, rng, oitavas=3, base=60)
    T = dist * 0.62 + baixo * 0.25 + medio * 0.11 + alto * 0.02  # "hora de chegada" da tinta em cada pixel
    T = (T - T.min()) / (T.max() - T.min())
    # Grava só o mapa de "hora de chegada" (0 = primeiro, 255 = último). O componente PintaAquarela lê esse mapa num
    # canvas e faz o limiar + borda de pigmento por quadro em JS (síncrono: nada de mask-image assíncrona piscando).
    mdir = os.path.join(pub, "mask")
    for f in sorted(os.listdir(mdir)):
        if f.endswith(".png"):
            os.remove(os.path.join(mdir, f))
    Image.fromarray((T * 255).round().astype(np.uint8), "L").save(os.path.join(mdir, "tempo.png"), optimize=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--public", default=os.path.join(os.path.dirname(__file__), "..", "public"))
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--origem", default="0.15,0.55", help="ponto (x,y 0..1) onde a tinta começa a se espalhar")
    ap.add_argument("--so", default="papel,nevoa,pinta")
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    for d in ("tex", "mask"):
        os.makedirs(os.path.join(a.public, d), exist_ok=True)
    so = a.so.split(",")
    if "papel" in so:
        papel(a.public, rng)
    if "nevoa" in so:
        nevoa(a.public, rng, "nevoa-a", 2, 0.55)
        nevoa(a.public, rng, "nevoa-b", 4, 0.40)
    if "pinta" in so:
        pinta(a.public, rng, [float(v) for v in a.origem.split(",")])
    print("ok texturas:", ",".join(so))


if __name__ == "__main__":
    main()
