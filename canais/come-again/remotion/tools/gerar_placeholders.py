"""Gera as mídias placeholder de teste em public/img e public/clips (US$ 0, PIL + ffmpeg).
Uso: tools/.venv/bin/python tools/gerar_placeholders.py <dir do projeto remotion>
Nada aqui é mídia final: são formas genéricas para ver molduras com conteúdo."""
import math, random, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

R = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
IMG = R / 'public/img'; CL = R / 'public/clips'; FT = R / 'public/fonts'
IMG.mkdir(parents=True, exist_ok=True); CL.mkdir(parents=True, exist_ok=True)
random.seed(7)

def grad(w, h, c0, c1):
    im = Image.new('RGB', (w, h)); d = ImageDraw.Draw(im)
    for y in range(h):
        k = y / (h - 1); d.line([(0, y), (w, y)], fill=tuple(int(a + (b - a) * k) for a, b in zip(c0, c1)))
    return im

# 1) quintal suburbano (cenário chapado): céu, cerca, gramado
w, h = 1920, 1080
im = grad(w, h, (110, 200, 245), (190, 230, 250)); d = ImageDraw.Draw(im)
d.ellipse([1500, 90, 1700, 290], fill=(255, 214, 80))
for cx, cy, r in [(300, 200, 70), (390, 180, 90), (480, 210, 60), (1100, 150, 60), (1180, 130, 80)]:
    d.ellipse([cx - r, cy - r * .6, cx + r, cy + r * .6], fill=(250, 250, 255))
d.rectangle([0, 520, w, 560], fill=(240, 236, 226))
for x in range(0, w, 70):
    d.polygon([(x + 6, 400), (x + 34, 370), (x + 62, 400), (x + 62, 640), (x + 6, 640)], fill=(244, 240, 230), outline=(200, 190, 175))
d.rectangle([1250, 300, 1700, 640], fill=(214, 120, 90)); d.polygon([(1220, 300), (1475, 160), (1730, 300)], fill=(124, 77, 255))
d.rectangle([1320, 380, 1430, 480], fill=(255, 240, 200)); d.rectangle([1530, 470, 1620, 640], fill=(90, 60, 50))
d.rectangle([0, 620, w, h], fill=(76, 175, 80))
for _ in range(900):
    x, y = random.randint(0, w), random.randint(630, h); d.line([(x, y), (x + random.randint(-4, 4), y - random.randint(8, 22))], fill=(46, 140, 60), width=3)
im.save(IMG / 'quintal.jpg', quality=88)
# camadas de parallax: céu (fundo) e gramado/cerca com alfa (frente)
grad(w, h, (110, 200, 245), (255, 214, 170)).save(IMG / 'camada-ceu.jpg', quality=88)
fr = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(fr)
d.rectangle([0, 760, w, h], fill=(76, 175, 80, 255))
for _ in range(700):
    x, y = random.randint(0, w), random.randint(770, h); d.line([(x, y), (x + random.randint(-4, 4), y - random.randint(10, 26))], fill=(46, 140, 60, 255), width=3)
for x in range(-40, w, 260):
    d.ellipse([x, 700, x + 220, 820], fill=(56, 150, 70, 255))
fr.save(IMG / 'camada-gramado.png')
mid = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(mid)
for x in range(0, w, 70):
    d.polygon([(x + 6, 560), (x + 34, 530), (x + 62, 560), (x + 62, 800), (x + 6, 800)], fill=(244, 240, 230, 255), outline=(200, 190, 175, 255))
d.rectangle([0, 640, w, 670], fill=(232, 226, 214, 255))
mid.save(IMG / 'camada-cerca.png')

# 2) sala retrô anos 80 (papel de parede listrado, piso, estante)
im = Image.new('RGB', (w, h), (124, 77, 255)); d = ImageDraw.Draw(im)
for x in range(0, w, 120):
    d.rectangle([x, 0, x + 60, 760], fill=(144, 100, 255))
for x in range(0, w, 240):
    d.polygon([(x + 30, 120), (x + 60, 90), (x + 90, 120), (x + 60, 150)], fill=(255, 210, 63))
d.rectangle([0, 760, w, h], fill=(150, 90, 60))
for x in range(0, w, 160):
    d.line([(x, 760), (x - 200, h)], fill=(120, 70, 45), width=4)
d.rectangle([80, 380, 420, 760], fill=(110, 60, 40)); d.rectangle([100, 400, 400, 560], fill=(80, 45, 30)); d.rectangle([100, 580, 400, 740], fill=(80, 45, 30))
for i, c in enumerate([(255, 61, 139), (34, 211, 238), (255, 210, 63), (230, 57, 70)]):
    d.rectangle([120 + i * 68, 470, 170 + i * 68, 560], fill=c)
d.rectangle([1500, 520, 1840, 760], fill=(255, 61, 139)); d.rectangle([1520, 460, 1820, 540], fill=(255, 100, 165))
im.save(IMG / 'sala-retro.jpg', quality=88)

# 3) cidade à noite (fundo do Datilo)
im = grad(w, h, (20, 18, 50), (60, 30, 90)); d = ImageDraw.Draw(im)
for _ in range(120):
    x, y = random.randint(0, w), random.randint(0, 500); d.point((x, y), fill=(255, 255, 220))
x = 0
while x < w:
    bw = random.randint(80, 200); bh = random.randint(250, 650)
    d.rectangle([x, h - bh, x + bw, h], fill=(25, 22, 40))
    for wy in range(h - bh + 20, h - 20, 40):
        for wx in range(x + 12, x + bw - 20, 30):
            if random.random() < .35: d.rectangle([wx, wy, wx + 14, wy + 20], fill=(255, 210, 63))
    x += bw + 6
im.save(IMG / 'cidade-noite.jpg', quality=88)

# 4) dardo genérico (PNG alfa, sem marca): ponta de metal, haste, 3 aletas
dw, dh = 360, 1200
im = Image.new('RGBA', (dw, dh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
cx = dw // 2
d.polygon([(cx - 30, 260), (cx + 30, 260), (cx, 0)], fill=(200, 205, 215, 255), outline=(90, 95, 110, 255))
d.line([(cx - 8, 30), (cx - 8, 250)], fill=(250, 250, 255, 255), width=5)
d.rectangle([cx - 42, 250, cx + 42, 330], fill=(120, 125, 135, 255))
d.rectangle([cx - 26, 330, cx + 26, 900], fill=(255, 210, 63, 255), outline=(150, 110, 20, 255))
for y in range(380, 880, 90):
    d.rectangle([cx - 26, y, cx + 26, y + 30], fill=(230, 57, 70, 255))
d.polygon([(cx - 26, 820), (cx - 175, 1170), (cx - 26, 1080)], fill=(34, 211, 238, 255), outline=(20, 120, 140, 255))
d.polygon([(cx + 26, 820), (cx + 175, 1170), (cx + 26, 1080)], fill=(34, 211, 238, 255), outline=(20, 120, 140, 255))
d.polygon([(cx - 14, 800), (cx + 14, 800), (cx + 10, 1195), (cx - 10, 1195)], fill=(25, 170, 200, 255))
im.save(IMG / 'dardo.png')

# 5) "foto de época" para a polaroid: família em silhueta no gramado (sem rosto), tom desbotado
im = Image.open(IMG / 'quintal.jpg').resize((1200, 900)).convert('RGB'); d = ImageDraw.Draw(im)
for (x, s) in [(320, 1.0), (520, .7), (860, .95)]:
    hh = int(300 * s); d.ellipse([x - 22 * s, 560 - hh, x + 22 * s, 560 - hh + 44 * s], fill=(40, 40, 50))
    d.rectangle([x - 26 * s, 560 - hh + 46 * s, x + 26 * s, 560], fill=(40, 40, 50))
d.ellipse([600, 640, 720, 680], outline=(250, 250, 250), width=6)
im = Image.blend(im, Image.new('RGB', im.size, (230, 200, 150)), .28).filter(ImageFilter.GaussianBlur(1.2))
im.save(IMG / 'foto-quintal-1970s.jpg', quality=85)
im2 = Image.open(IMG / 'dardo.png').convert('RGBA').rotate(-35, expand=True).resize((500, 640))
bg = Image.new('RGB', (1000, 1000), (225, 220, 205)); bg.paste(im2, (250, 180), im2)
bg = Image.blend(bg, Image.new('RGB', bg.size, (235, 210, 160)), .2); bg.save(IMG / 'foto-dardo.jpg', quality=85)

# 6) página de documento (para o DocGrifo): papel com "linhas" de texto genérico
pw, ph = 1700, 2200
im = Image.new('RGB', (pw, ph), (246, 243, 234)); d = ImageDraw.Draw(im)
try:
    fm = ImageFont.truetype(str(FT / 'IBMPlexMono-Medium.ttf'), 34); fb = ImageFont.truetype(str(FT / 'IBMPlexMono-Bold.ttf'), 52)
except Exception:
    fm = fb = ImageFont.load_default()
d.text((140, 140), 'PLACEHOLDER DOCUMENT', font=fb, fill=(20, 20, 20))
d.text((140, 220), 'Sample page for layout tests - not a real record', font=fm, fill=(60, 60, 60))
d.line([(140, 300), (pw - 140, 300)], fill=(40, 40, 40), width=3)
txt = ('Lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt ut labore et dolore magna aliqua '
       'ut enim ad minim veniam quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat ').split()
y = 360
for par in range(9):
    linha = ''
    for _ in range(random.randint(40, 70)):
        wd = random.choice(txt)
        if len(linha) + len(wd) > 66:
            d.text((140, y), linha, font=fm, fill=(35, 35, 35)); y += 52; linha = ''
        linha += wd + ' '
    d.text((140, y), linha, font=fm, fill=(35, 35, 35)); y += 90
# linha de teste em posição fixa (y 0,47–0,50 da página = caixa genérica do DocGrifo)
d.rectangle([120, 1020, pw - 120, 1115], fill=(246, 243, 234))
d.text((140, 1035), 'THE SALE OF THIS PRODUCT IS BANNED (TEST LINE)', font=fb, fill=(20, 20, 20))
im.save(IMG / 'documento.jpg', quality=85)

# 7) clipes de teste (neutros): TV 4:3 3 s e "clipe IA" 16:9 5 s
def ff(args):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + args, check=True)
ff(['-f', 'lavfi', '-i', 'testsrc2=size=640x480:rate=30:duration=3', '-pix_fmt', 'yuv420p', '-c:v', 'libx264', '-crf', '28', str(CL / 'teste-tv.mp4')])
ff(['-f', 'lavfi', '-i', 'mandelbrot=size=1280x720:rate=30', '-t', '5', '-pix_fmt', 'yuv420p', '-c:v', 'libx264', '-crf', '28', str(CL / 'teste-clipe-ia.mp4')])
print('ok', sorted(p.name for p in IMG.iterdir()), sorted(p.name for p in CL.iterdir()))
