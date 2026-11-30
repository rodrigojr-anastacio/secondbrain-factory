"""Compõe as thumbs da reembalagem Yakuza/GRU (30/11/2026): base Codex + texto em PIL."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = Path(__file__).resolve().parents[1]
V = R.parents[1] / 'videos'
F = R.parents[1] / 'identidade' / 'fontes'
BEBAS, ELITE = str(F / 'BebasNeue-Regular.ttf'), str(F / 'SpecialElite-Regular.ttf')
PAPEL, ROJO, TINTA, ARD = (233, 223, 201), (179, 38, 30), (26, 26, 26), (46, 58, 70)
W, H = 1280, 720

def base(p):
    im = Image.open(p).convert('RGB')
    r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))

def texto(im, xy, s, size, fill=PAPEL, stroke=8, anchor='la'):
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(BEBAS, size)
    # sombra
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((xy[0] + 6, xy[1] + 8), s, font=f, fill=(0, 0, 0, 170), anchor=anchor)
    im.paste(sh.filter(ImageFilter.GaussianBlur(6)), (0, 0), sh.filter(ImageFilter.GaussianBlur(6)))
    d.text(xy, s, font=f, fill=fill, stroke_width=stroke, stroke_fill=TINTA, anchor=anchor)

def sello(im, cx, cy, s, size, ang=-6):
    f = ImageFont.truetype(BEBAS, size)
    tw, th = f.getbbox(s)[2], f.getbbox(s)[3]
    pad = int(size * .22)
    st = Image.new('RGBA', (tw + 2 * pad + 20, th + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(st)
    d.rectangle([0, 0, st.width - 1, st.height - 1], fill=ROJO + (255,))
    d.rectangle([7, 7, st.width - 8, st.height - 8], outline=PAPEL + (255,), width=4)
    d.text((st.width / 2, st.height / 2 + size * .04), s, font=f, fill=PAPEL, anchor='mm')
    st = st.rotate(ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    a = st.split()[3].point(lambda v: v * .6)
    sh.paste((0, 0, 0, 255), (cx - st.width // 2 + 8, cy - st.height // 2 + 10), a)
    im.paste(sh.filter(ImageFilter.GaussianBlur(5)), (0, 0), sh.filter(ImageFilter.GaussianBlur(5)))
    im.paste(st, (cx - st.width // 2, cy - st.height // 2), st)

def aba(im, n):
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(ELITE, 22)
    s = f'EXPEDIENTE Nº {n}'
    tw = f.getbbox(s)[2]
    x0 = W - tw - 70
    d.rounded_rectangle([x0, -12, W - 24, 46], radius=8, fill=(214, 186, 126))
    d.text(((x0 + W - 24) / 2, 18), s, font=f, fill=TINTA, anchor='mm')

def vinheta(im, lado, forca=.55):
    """escurece o lado do texto para dar contraste"""
    g = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(g)
    for i in range(W):
        if lado == 'esq': v = max(0, 1 - i / (W * .55))
        elif lado == 'dir': v = max(0, (i - W * .45) / (W * .55))
        else: v = 0
        d.line([(i, 0), (i, H)], fill=int(255 * forca * v))
    sombra = Image.new('RGB', (W, H), (18, 22, 28))
    return Image.composite(sombra, im, g)

def topo(im, forca=.6, ate=.42):
    g = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(g)
    for j in range(H):
        d.line([(0, j), (W, j)], fill=int(255 * forca * max(0, 1 - j / (H * ate))))
    return Image.composite(Image.new('RGB', (W, H), (18, 22, 28)), im, g)

def salvar(im, p):
    im.save(p, quality=90, optimize=True)
    print(p, Path(p).stat().st_size // 1024, 'KB')

B = R / 'base'
Y, G = R / 'yakuza', R / 'gru'

# Y1: rosto-emocao (base JC já existente, sem texto)
im = vinheta(base(V / '014-yakuza/thumbs-japao-base/out/JC.jpg'), 'dir', .5)
texto(im, (1235, 150), 'MAFIA', 250, anchor='ra')
sello(im, 1010, 530, 'JAPONESA', 150, -5)
aba(im, '014'); salvar(im, Y / 'Y1.jpg')

# Y2: conflito-xvy (aperto de mão ministro x irezumi, Dieta ao fundo)
im = topo(base(B / 'Y2.jpg'), .75, .5)
texto(im, (60, 30), 'YAKUZA', 270)
sello(im, 250, 620, 'EL MINISTRO', 110, 5)
aba(im, '014'); salvar(im, Y / 'Y2.jpg')

# Y3: cena-acao (demolição da sede, Kitakyushu 2019)
im = vinheta(base(B / 'Y3.jpg'), 'esq', .35)
texto(im, (40, 70), 'YAKUZA', 240)
sello(im, 290, 395, '¿EL FIN?', 140, -6)
aba(im, '014'); salvar(im, Y / 'Y3.jpg')

# G1: documento-evidencia (3 passaportes + carteira soviética)
im = vinheta(base(B / 'G1.jpg'), 'dir', .45)
texto(im, (1045, 110), 'NUNCA', 200, anchor='ma')
sello(im, 1030, 450, 'NACIERON', 150, -6)
aba(im, '015'); salvar(im, G / 'G1.jpg')

# G2: cena documentada com rosto famoso (base da Thumb B aprovada no crivo de 22/11)
im = base(V / '015-gru/imagens/thumb-B.jpg')
sello(im, 975, 590, '¿BRASILEÑO?', 140, -5)
aba(im, '015'); salvar(im, G / 'G2.jpg')

# G3: mapa-lugar (mapa da América Latina com estrelas vermelhas)
im = vinheta(base(B / 'G3.jpg'), 'dir', .45)
texto(im, (1065, 110), 'ESPÍAS', 185, anchor='ma')
sello(im, 1060, 470, 'RUSOS', 190, -6)
aba(im, '015'); salvar(im, G / 'G3.jpg')
