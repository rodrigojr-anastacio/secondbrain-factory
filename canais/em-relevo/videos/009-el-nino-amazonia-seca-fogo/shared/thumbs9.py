"""Em Relevo 009: as 3 thumbs finais (código, US$ 0, sem IA), uma por conceito do EMBALAGEM.md.
A = mapa-lugar (focos INPE de nov/2026 + Equador + "EM NOVEMBRO?"); B = antes-depois (rio Branco junho × novembro, água NASA/JPL OPERA em ciano,
recorte escolhido pela maior queda de ciano); C = documento-evidência (Sentinel-2, frente de fogo em Roraima, 22/02/2024).
Uso (raiz do repo): tools/.venv/bin/python <este arquivo> -> entrega/thumb-A/B/C.jpg (1280×720, < 500 KB) + entrega/thumbnail.jpg (= A)"""
import os, sys, json, numpy as np
from PIL import Image, ImageDraw, ImageEnhance
R = os.path.expanduser("~/workspace/fabrica-youtube"); V = f"{R}/canais/em-relevo/videos/009-el-nino-amazonia-seca-fogo"
sys.path.insert(0, f"{V}/embalagem/kit"); sys.path.insert(0, f"{R}/canais/em-relevo/temporada-el-nino/thumbs/kit")
import previas, texto
OUT = f"{V}/entrega"; os.makedirs(OUT, exist_ok=True); W, H = 1920, 1080
def salva(im, nome):
    im = im.convert("RGB").resize((1280, 720), Image.LANCZOS)
    for q in (90, 84, 78, 72): 
        im.save(f"{OUT}/{nome}.jpg", quality=q, optimize=True)
        if os.path.getsize(f"{OUT}/{nome}.jpg") < 500 * 1024: break
    print(nome, os.path.getsize(f"{OUT}/{nome}.jpg") // 1024, "KB")
def agua(mp):
    m = np.array(Image.open(mp).convert("RGBA")); return ((m[:, :, 0] == 0) & (m[:, :, 1] == 0) & (m[:, :, 2] == 255)) | ((m[:, :, 0] == 180) & (m[:, :, 1] == 213))
def nuvem(hls):
    a = np.array(Image.open(hls).convert("RGB")).astype(int); return a.min(2) > 200
D = f"{V}/dl/fotos-candidatas/"
aj, an = agua(D + "dswx-hi-2026-06-18.png"), agua(D + "dswx-hi-2026-11-25.png"); cj = nuvem(D + "hls-rio-branco-20260618.jpg"); cn = nuvem(D + "hls-rio-branco-20261125.jpg")
melhor = None
for h in (1422, 1280, 1140, 1000):
    w = int(h * 960 / 1080)
    for x in range(0, 2560 - w + 1, 40):
        for y in range(0, 1422 - h + 1, 40):
            sj, sn = aj[y:y + h, x:x + w].mean(), an[y:y + h, x:x + w].mean(); nuv = max(cj[y:y + h, x:x + w].mean(), cn[y:y + h, x:x + w].mean())
            if sn < 0.045 or nuv > 0.06 or sj < 0.2: continue
            r = sj / sn; sc = min(r, 6.0) * 10 - 40 * nuv + 200 * min(sn, 0.1)
            if melhor is None or sc > melhor[0]: melhor = (sc, r, x, y, w, h, sj, sn, nuv)
print("recorte B:", melhor)
def recorte(hls, mask, box):
    x, y, w, h = box; base = Image.open(D + hls).convert("RGB"); arr = np.array(ImageEnhance.Color(base).enhance(1.2)).astype(float); ag = agua(D + mask)
    arr[ag] = arr[ag] * 0.15 + np.array([63, 216, 255]) * 0.85
    return Image.fromarray(arr.astype("uint8")).crop((x, y, x + w, y + h)).resize((960, 1080), Image.LANCZOS)
def thumb_b():
    _, r, x, y, w, h, *_ = melhor; box = (x, y, w, h)
    im = Image.new("RGBA", (W, H), (251, 248, 241, 255)); im.paste(recorte("hls-rio-branco-20260618.jpg", "dswx-hi-2026-06-18.png", box), (0, 0)); im.paste(recorte("hls-rio-branco-20261125.jpg", "dswx-hi-2026-11-25.png", box), (960, 0))
    ImageDraw.Draw(im).rectangle((953, 0, 967, H), fill=(251, 248, 241))
    texto.etiqueta(im, "JUNHO", (60, 60), tam=70, fundo=(31, 42, 68)); texto.etiqueta(im, "NOVEMBRO", (1020, 60), tam=70, fundo=(232, 80, 91)); return im
a = previas.thumb_a(); salva(a, "thumb-A"); salva(thumb_b(), "thumb-B"); salva(previas.thumb_c(), "thumb-C")
Image.open(f"{OUT}/thumb-A.jpg").save(f"{OUT}/thumbnail.jpg", quality=90)
