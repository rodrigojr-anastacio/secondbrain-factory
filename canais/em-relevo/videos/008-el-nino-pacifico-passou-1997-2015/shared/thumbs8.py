"""Em Relevo 008: as 3 thumbs finais (código, US$ 0, sem IA), uma por conceito do EMBALAGEM.md, com o OISST de 27/11/2026 (os mesmos rasters do vídeo).
A = mapa-lugar (costa do Peru/Andes + brasa + "ENCOSTOU"); B = conflito-xvy (mancha ≥3 °C × Brasil na mesma escala + "E NO BRASIL?"); C = cena-acao (foto IAT/AEN CC0 + "PARANÁ").
Uso (raiz do repo): tools/.venv/bin/python <este arquivo>  -> entrega/thumb-A/B/C.jpg (1280×720, < 500 KB cada)"""
import os, sys, json
from PIL import Image, ImageEnhance
R = os.path.expanduser("~/workspace/fabrica-youtube"); sys.path.insert(0, f"{R}/canais/em-relevo/temporada-el-nino/thumbs/kit")
import texto
V = f"{R}/canais/em-relevo/videos/008-el-nino-pacifico-passou-1997-2015"; M = f"{V}/remotion/public/m8"; OUT = f"{V}/entrega"; os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080; AM = (255, 214, 64); BR = (251, 248, 241); TI = (14, 20, 38)
def salva(im, nome):
    im = im.convert("RGB").resize((1280, 720), Image.LANCZOS)
    for q in (90, 84, 78): im.save(f"{OUT}/{nome}.jpg", quality=q, optimize=True)
    print(nome, os.path.getsize(f"{OUT}/{nome}.jpg") // 1024, "KB")
# A
a = Image.open(f"{M}/costa.jpg").convert("RGBA").resize((W, H), Image.LANCZOS)
texto.palavra(a, "ENCOSTOU", (W - 60, 1040), tam=290, cor=AM, ancora="rs", esp=18); salva(a, "thumb-A")
# B: recorte do mapa de áreas iguais (mancha ≥ 3 °C 27/11 + Brasil de satélite, mesma escala)
esc = json.load(open(f"{M}/esc.json")); bg = Image.open(f"{M}/esc_bg.jpg").convert("RGBA"); bg.alpha_composite(Image.open(f"{M}/esc_m3.png").convert("RGBA"))
br = Image.open(f"{M}/esc_br.png").convert("RGBA"); cx, cy = esc["br_centro"]
bg.alpha_composite(br, (int(cx - esc["BW"] / 2 - 380), int(cy - esc["BH"] / 2 - 120)))     # Brasil encostado na ponta da mancha (mesma escala)
x0, y0 = 3250, 180; cw = 2650; ch = int(cw * 9 / 16)
b = bg.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.LANCZOS)
texto.palavra(b, "E NO BRASIL?", (W * 0.50, H * 0.88), tam=190, cor=AM, contorno=TI, ancora="mm", esp=16); salva(b, "thumb-B")
# C
c = Image.open(f"{V}/dl/fotos-candidatas/01-pitanga-aereo-cheia-2.jpg").convert("RGB")
w, h = c.size; nh = int(w * 9 / 16); y = int((h - nh) * 0.30); c = c.crop((0, y, w, y + nh)).resize((W, H), Image.LANCZOS)
c = ImageEnhance.Contrast(ImageEnhance.Color(c).enhance(1.15)).enhance(1.08).convert("RGBA")
texto.palavra(c, "PARANÁ", (70, H - 70), tam=200, cor=BR, contorno=TI, ancora="ls", esp=16); salva(c, "thumb-C")
