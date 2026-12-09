"""Compõe o texto da thumb sobre a base (sem texto) do Codex: design system do canal (biblia/visual.md §Thumb).
Uso: python thumb_texto.py <base.jpg> <saida.jpg> --texto "NOBODY ELSE|NOTICED" --zona esq|dir|topo [--estilo caps|fala] [--ocre 2]
- "|" quebra linha; --ocre N = linha N (1-based) em ocre. Zona do texto nunca sobre o rosto (escolha a zona oposta à Mira).
- caps: Liberation Sans Narrow Bold, caixa alta; fala: Cormorant Garamond itálico pesado entre aspas.
- anton (09/12/2026, padrão dos vencedores): Anton caixa alta, branco + amarelo; --largura N encaixa o bloco em N px (tamanho máximo).
Saída 1280x720 + prévia 320x180 (<saida>-320.jpg)."""
import argparse, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQUI = os.path.dirname(os.path.abspath(__file__))
CREME, OCRE, TINTA = (237, 230, 216), (201, 150, 46), (20, 26, 38)
BRANCO, AMARELO = (246, 243, 236), (244, 184, 64)
def fonte(estilo, tam):
    if estilo == "fala":
        f = ImageFont.truetype(os.path.join(AQUI, "../public/fonts/CormorantGaramond-Italic-VF.ttf"), tam)
        try: f.set_variation_by_name("Bold Italic")
        except Exception:
            try: f.set_variation_by_axes([700])
            except Exception: pass
        return f
    if estilo == "anton":
        return ImageFont.truetype(os.path.join(AQUI, "../public/fonts/Anton-Regular.ttf"), tam)
    return ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf", tam)
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("base"); ap.add_argument("saida")
    ap.add_argument("--texto", required=True); ap.add_argument("--zona", default="esq"); ap.add_argument("--estilo", default="caps")
    ap.add_argument("--ocre", type=int, default=0); ap.add_argument("--tam", type=int, default=0)
    ap.add_argument("--largura", type=int, default=0); ap.add_argument("--y", type=int, default=-1); ap.add_argument("--x", type=int, default=70)
    a = ap.parse_args()
    im = Image.open(a.base).convert("RGB").resize((1280, 720), Image.LANCZOS)
    linhas = a.texto.split("|"); tam = a.tam or (150 if a.estilo == "caps" else 140)
    f = fonte(a.estilo, tam); d = ImageDraw.Draw(im)
    if a.largura:
        while max(d.textbbox((0, 0), l, font=f)[2] - d.textbbox((0, 0), l, font=f)[0] for l in linhas) > a.largura and tam > 40:
            tam -= 4; f = fonte(a.estilo, tam)
    alts = [d.textbbox((0, 0), l, font=f) for l in linhas]
    ws = [b[2] - b[0] for b in alts]; hs = [b[3] - b[1] for b in alts]; gap = int(tam * 0.12)
    H = sum(hs) + gap * (len(linhas) - 1)
    if a.zona == "esq": x0, cx, y = a.x, None, (720 - H) // 2
    elif a.zona == "dir": x0, cx, y = None, None, (720 - H) // 2
    else: x0, cx, y = None, (a.x if a.x != 70 else 640), 60
    if a.y >= 0: y = a.y
    camada = Image.new("RGBA", im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(camada)
    pos = []
    for i, l in enumerate(linhas):
        x = x0 if x0 is not None else (1280 - 70 - ws[i] if cx is None else cx - ws[i] // 2)
        pos.append((x - alts[i][0], y - alts[i][1])); y += hs[i] + gap
    for (x, yy), l in zip(pos, linhas):
        ds.text((x + 6, yy + 8), l, font=f, fill=(0, 0, 0, 170))
    im = Image.alpha_composite(im.convert("RGBA"), camada.filter(ImageFilter.GaussianBlur(10))).convert("RGB")
    d = ImageDraw.Draw(im)
    for i, ((x, yy), l) in enumerate(zip(pos, linhas)):
        d.text((x, yy), l, font=f, fill=(AMARELO if a.estilo == "anton" else OCRE) if a.ocre == i + 1 else (BRANCO if a.estilo == "anton" else CREME), stroke_width=6, stroke_fill=TINTA)
    im.save(a.saida, quality=90)
    im.resize((320, 180), Image.LANCZOS).save(a.saida.replace(".jpg", "-320.jpg"), quality=90)
if __name__ == "__main__": main()
