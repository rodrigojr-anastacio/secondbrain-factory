import os, glob
from PIL import Image, ImageDraw, ImageFont
H = os.path.expanduser('~')
P = f'{H}/workspace/fabrica-youtube/canais/em-relevo/videos/005-enchente-porto-alegre-2024/repost-2026-12-12'
FT = f'{H}/workspace/fabrica-youtube/pesquisa/canal-clima-2026-11/identidade/fontes/IBMPlexMono-Bold.ttf'
f28 = ImageFont.truetype(FT, 26); f40 = ImageFont.truetype(FT, 40)
def crop169(im):
    w, h = im.size; nh = int(w * 9 / 16); t = (h - nh) // 2
    return im.crop((0, t, w, t + nh))
conc = sorted(glob.glob(f'{P}/busca/thumbs/*.jpg'))[:11]
nossas = [f'{P}/thumb-{v}.jpg' for v in 'ABC']
# mosaico do tema (só concorrentes), 168x94
def grade(fs, cols, w=168, h=94, gap=8, bg='white'):
    rows = (len(fs) + cols - 1) // cols
    S = Image.new('RGB', (cols * (w + gap) + gap, rows * (h + gap) + gap), bg)
    for i, f in enumerate(fs):
        im = crop169(Image.open(f).convert('RGB')).resize((w, h), Image.LANCZOS)
        S.paste(im, (gap + (i % cols) * (w + gap), gap + (i // cols) * (h + gap)))
    return S
grade(conc, 4, 320, 180).save(f'{P}/busca/mosaico-tema.jpg', quality=88)
# grade de teste: 11 concorrentes + nossas 3 no meio (posições 5, 7, 9 de 14)
ordem = conc[:4] + [nossas[0]] + conc[4:5] + [nossas[1]] + conc[5:6] + [nossas[2]] + conc[6:11]
g = grade(ordem, 7, 168, 94, 10, (15, 15, 15))
titulos = {'A': 'PORTO ALEGRE Afundou com uma Chuva Que Caiu Longe Dali',
           'B': 'PORTO ALEGRE Superou 1941: O Que Aconteceu Com o Guaíba?',
           'C': 'PORTO ALEGRE Vive Numa ARMADILHA de Água (e Ela Continua Lá)'}
W = 3 * 900 + 4 * 30
S = Image.new('RGB', (W, 30 + 506 + 120 + g.height + 120), 'white'); d = ImageDraw.Draw(S)
for i, v in enumerate('ABC'):
    x = 30 + i * 930
    S.paste(Image.open(nossas[i]).resize((900, 506), Image.LANCZOS), (x, 30))
    d.text((x, 545), v, font=f40, fill='black')
    t = titulos[v]; linhas = [t[:52], t[52:]] if len(t) > 52 else [t]
    cut = t.rfind(' ', 0, 52) if len(t) > 52 else len(t)
    linhas = [t[:cut], t[cut + 1:]] if len(t) > 52 else [t]
    for j, l in enumerate(linhas): d.text((x + 50, 548 + j * 32), l, font=f28, fill='black')
y = 30 + 506 + 120
d.text((30, y - 40), 'A 168 px no meio de 11 concorrentes do tema (A = 5ª, B = 7ª, C = 9ª)', font=f28, fill='black')
S.paste(g, ((W - g.width) // 2, y))
S.save(f'{P}/PRANCHA.jpg', quality=88)
# para olhar a 168 px de verdade
g.save(f'{H}/cache/tmp/repost-relevo/005/r2/grade168.png')
