# Converte os PNG do Remotion em thumb-A/B/C.jpg (1280×720) e monta mosaico-tema.jpg e PRANCHA.jpg. Uso: python -I finaliza.py <tmp>
import sys
from PIL import Image, ImageDraw, ImageFont
tmp = sys.argv[1]; R = '/home/hermes/workspace/fabrica-youtube/canais/em-relevo/videos/001-tornados-sul/repost-2026-12-12/'
FA = '/home/hermes/workspace/fabrica-youtube/pesquisa/canal-clima-2026-11/identidade/fontes/'
for v in 'ABC':
    Image.open(f'{tmp}/r{v}.png').convert('RGB').resize((1280, 720), Image.LANCZOS).save(R + f'thumb-{v}.jpg', quality=90, optimize=True)
conc = ['SPgZ50YwQXk', '5722RsZKu40', 'h04CSUPoKX0', '0IsV6I7cI00', 'iiXXJfwb5Nk', 'x_xE2HyxQE0', 'GAqJernzbyM', 'bcLEB33i_zE', 'yFS5GCrApNc', 'TfTiDfsKK04', 'a9It79RtDxw']
def ref(i):
    im = Image.open(R + f'busca/refs/{i}.jpg').convert('RGB'); w, h = im.size
    return im.crop((0, int(h * .125), w, int(h * .875)))
def grade(nossa, W=168, H=94, g=6):
    m = Image.new('RGB', (4 * W + 5 * g, 3 * H + 4 * g), (15, 15, 15)); k = 0
    for r in range(3):
        for c in range(4):
            im = nossa if (r, c) == (1, 1) else ref(conc[k]); k += (r, c) != (1, 1)
            m.paste(im.resize((W, H), Image.LANCZOS), (g + c * (W + g), g + r * (H + g)))
    return m
ths = {v: Image.open(R + f'thumb-{v}.jpg') for v in 'ABC'}
# mosaico só dos concorrentes (11) + grades com cada nossa
grade(Image.new('RGB', (168, 94), (60, 60, 60))).save(R + 'busca/mosaico-tema.jpg', quality=90)
tit = {'A': 'Tornado de 250 km/h em MARINGÁ: onde o PRÓXIMO pode cair?', 'B': 'O Brasil bateu RECORDE de tornados. Culpa de quem?', 'C': 'Por que a Amazônia e os Andes fabricam TORNADOS no Sul?'}
f1 = ImageFont.truetype(FA + 'Anton-Regular.ttf', 44); f2 = ImageFont.truetype(FA + 'IBMPlexMono-Bold.ttf', 18)
TW = 640; P = Image.new('RGB', (3 * TW + 4 * 20, 360 + 120 + 320 + 40), 'white'); d = ImageDraw.Draw(P)
for i, v in enumerate('ABC'):
    x = 20 + i * (TW + 20)
    P.paste(ths[v].resize((TW, 360), Image.LANCZOS), (x, 20))
    d.text((x, 385), v, font=f1, fill=(232, 48, 47))
    import textwrap
    for j, ln in enumerate(textwrap.wrap(tit[v], 50)): d.text((x + 40, 392 + j * 24), ln, font=f2, fill='black')
    gm = grade(ths[v], 150, 84, 5); P.paste(gm, (x + (TW - gm.width) // 2, 470))
P.save(R + 'PRANCHA.jpg', quality=88)
print('ok')
