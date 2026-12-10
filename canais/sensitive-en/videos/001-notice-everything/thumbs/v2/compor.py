"""Thumbs v2 (10/12/2026, refs do Rodrigo): compõe faixa/texto + marca sobre as bases Codex (sem texto).
Uso: python compor.py T1|T2|T3 <base.jpg> <saida.jpg> [--ondas]
- T1/T3: faixa branca no topo, texto preto minúsculo em Cormorant Garamond 700 (estilo Surreal Mind).
- T2: "I'M FINE." em Anton amarelo, caixa-alta, sobre preto (base reduzida para abrir o topo).
- Todas: "feels too / deeply" pequeno no canto inferior esquerdo, Cormorant 700 papel.
Gera também <saida>-168.jpg (168×94, largura do feed no celular)."""
import sys, os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../remotion/public/fonts/")
W, H = 1280, 720
PAPEL, PRETO, AMARELO = (237, 230, 216), (14, 14, 16), (246, 206, 40)

def cormorant(tam, peso=700, italico=False):
    f = ImageFont.truetype(F + ("CormorantGaramond-Italic-VF.ttf" if italico else "CormorantGaramond-VF.ttf"), tam)
    try: f.set_variation_by_axes([peso])
    except Exception: pass
    return f

def caber(d, txt, mk, larg, tam_max):
    tam = tam_max
    while tam > 30:
        f = mk(tam); b = d.textbbox((0, 0), txt, font=f)
        if b[2] - b[0] <= larg: return f, b
        tam -= 2
    return f, b

def base_desce(im, dy):
    """Desce a base dy px e preenche o topo com as primeiras linhas esticadas e desfocadas (fundo liso)."""
    out = Image.new("RGB", (W, H))
    out.paste(im, (0, dy))
    topo = im.crop((0, 0, W, 8)).resize((W, dy + 8)).filter(ImageFilter.GaussianBlur(6))
    out.paste(topo.crop((0, 0, W, dy)), (0, 0))
    return out

def base_reduz(im, esc, fundo=(0, 0, 0)):
    w, h = int(W * esc), int(H * esc)
    out = Image.new("RGB", (W, H), fundo)
    out.paste(im.resize((w, h), Image.LANCZOS), ((W - w) // 2, H - h - 4))
    return out

def base_reduz_borrada(im, esc, ax=0.5):
    """Reduz a base (ancorada embaixo) e preenche o resto com a própria base ampliada e desfocada, com borda suave."""
    fundo = im.crop((0, 0, W, 8)).resize((W, H)).filter(ImageFilter.GaussianBlur(20))  # topo liso esticado (sem puxar o branco da máscara)
    w, h = int(W * esc), int(H * esc); x, y = int((W - w) * ax), H - h
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rectangle((30, 30, w - 1, h - 1), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(18))
    fundo.paste(im.resize((w, h), Image.LANCZOS), (x, y), m)
    return fundo

def faixa(im, txt, tam_max=128):
    d = ImageDraw.Draw(im)
    f, b = caber(d, txt, lambda t: cormorant(t, 700), 1160, tam_max)
    tw, th = b[2] - b[0], b[3] - b[1]
    padx, pady = 30, 22
    x0 = (W - tw) // 2 - padx; y0 = 22
    sombra = Image.new("RGBA", im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sombra)
    ds.rectangle((x0 + 6, y0 + 8, x0 + tw + 2 * padx + 6, y0 + th + 2 * pady + 8), fill=(0, 0, 0, 150))
    im = Image.alpha_composite(im.convert("RGBA"), sombra.filter(ImageFilter.GaussianBlur(8))).convert("RGB")
    d = ImageDraw.Draw(im)
    d.rectangle((x0, y0, x0 + tw + 2 * padx, y0 + th + 2 * pady), fill=(250, 248, 243))
    d.text((x0 + padx - b[0], y0 + pady - b[1]), txt, font=f, fill=PRETO)
    return im

def titulo_anton(im, txt):
    d = ImageDraw.Draw(im)
    mk = lambda t: ImageFont.truetype(F + "Anton-Regular.ttf", t)
    f, b = caber(d, txt, mk, 1100, 168)
    tw = b[2] - b[0]
    x, y = (W - tw) // 2 - b[0], 18 - b[1]
    d.text((x, y), txt, font=f, fill=AMARELO, stroke_width=4, stroke_fill=(0, 0, 0))
    return im

def marca(im):
    d = ImageDraw.Draw(im)
    f = cormorant(44, 700)
    linhas = ["feels too", "deeply"]
    y = H - 24 - 2 * 40
    camada = Image.new("RGBA", im.size, (0, 0, 0, 0)); dc = ImageDraw.Draw(camada)
    for i, l in enumerate(linhas):
        b = d.textbbox((0, 0), l, font=f)
        dc.text((30 - b[0] + 3, y + i * 40 - b[1] + 4), l, font=f, fill=(0, 0, 0, 200))
    im = Image.alpha_composite(im.convert("RGBA"), camada.filter(ImageFilter.GaussianBlur(4))).convert("RGB")
    d = ImageDraw.Draw(im)
    for i, l in enumerate(linhas):
        b = d.textbbox((0, 0), l, font=f)
        d.text((30 - b[0], y + i * 40 - b[1]), l, font=f, fill=PAPEL)
    return im

def ondas(im, alvo, fontes, n=4, abre=32, cor=(255, 225, 205, 110)):
    """Arcos finos (som) saindo de cada fonte na direção do alvo: ')))' apontado para ela, nunca halo em volta dela."""
    camada = Image.new("RGBA", im.size, (0, 0, 0, 0)); dc = ImageDraw.Draw(camada)
    for (fx, fy) in fontes:
        ang = math.degrees(math.atan2(alvo[1] - fy, alvo[0] - fx))
        dist = math.hypot(alvo[0] - fx, alvo[1] - fy)
        for k in range(n):
            r = 40 + k * (dist * 0.55 - 40) / max(n - 1, 1)
            dc.arc((fx - r, fy - r, fx + r, fy + r), ang - abre, ang + abre, fill=cor, width=3)
    return Image.alpha_composite(im.convert("RGBA"), camada).convert("RGB")

def main():
    qual, base, saida = sys.argv[1:4]
    im = Image.open(base).convert("RGB").resize((W, H), Image.LANCZOS)
    if qual == "T1":
        im = base_reduz_borrada(im, 0.86, 0.75); im = faixa(im, "you can tell", 100)  # r2: base T1-4 (silhueta maior) reduzida
    elif qual == "T2":
        im = base_reduz(im, 0.76); im = titulo_anton(im, "I'M FINE.")
    elif qual == "T3":
        if "--ondas" in sys.argv:
            im = ondas(im, (775, 300), [(250, 140), (130, 420), (330, 380), (1180, 170), (1170, 520), (1020, 380)])
        im = faixa(im, "you feel too much", 106)  # r2: faixa menor, respiro sobre o cabelo da Mira
    im = marca(im)
    im.save(saida, quality=92, optimize=True)
    im.resize((168, 94), Image.LANCZOS).save(saida.replace(".jpg", "-168.jpg"), quality=92)

if __name__ == "__main__":
    main()
