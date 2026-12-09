"""Em Relevo 011: as 2 thumbs finais (código, US$ 0, sem IA), uma por par aprovado no crivo r3 (A e C; B reprovado, fora do vídeo).
A conflito-xvy (Pacífico de 07/12/2026 em duas faixas, "QUAL RÉGUA?"); C mapa-lugar (RS com a chuva IMERG out–nov/2026 no gradiente real e simétrico, "E A CHEIA?").
Uso: tools/.venv/bin/python shared/thumbs11.py -> entrega/thumb-A.jpg, thumb-C.jpg (1280×720, < 500 KB) + entrega/thumbnail.jpg (= A)"""
import os, sys, numpy as np
K = os.path.expanduser("~/workspace/fabrica-youtube/canais/em-relevo/videos/011-el-nino-nao-e-o-que-te-contaram/embalagem/kit")
src = open(f"{K}/previas_r2.py").read().split("\nims = ")[0]
exec(compile(src, f"{K}/previas_r2.py", "exec"))          # define W, H, OUT, V, thumb_a, palavra, etiqueta, ANTON...
from PIL import Image, ImageDraw, ImageFont, ImageFilter
V = os.path.dirname(K.rstrip('/')[:-len('/embalagem/kit')] + '/x'); OUT = f"{V}/embalagem"
NAVY = (14, 20, 38); PAPEL = (251, 248, 241)
def thumb_c():
    import json
    cam = Image.open(f"{V}/dados/nasa/imerg-RS-2026-anomalia-camada.png").convert("RGBA")
    px, _, _, py, lon0, lat0 = [float(x) for x in open(f"{V}/dados/nasa/imerg-RS-2026-anomalia-camada.pgw").read().split()]
    g = json.load(open(os.path.expanduser("~/cache/nasa/ibge-ufs.geojson")))
    rs = [f for f in g["features"] if str(f["properties"].get("codarea")) == "43"][0]["geometry"]
    polys = rs["coordinates"] if rs["type"] == "MultiPolygon" else [rs["coordinates"]]
    aneis = [p[0] for p in polys]
    lons = [x for r in aneis for x, _ in r]; lats = [y for r in aneis for _, y in r]
    bx0, bx1, by0, by1 = min(lons), max(lons), min(lats), max(lats)
    esc = (H - 110) / (by1 - by0)                    # px por grau na thumb
    x0, y0 = 60, 55
    def tp(lo, la): return (x0 + (lo - bx0) * esc, y0 + (by1 - la) * esc)
    cw, ch = int((bx1 - bx0) * esc) + 1, int((by1 - by0) * esc) + 1
    # recorte da camada no bbox do RS, suavizado (célula 0,1°)
    c0 = (int((bx0 - lon0) / px), int((by1 - lat0) / py)); c1 = (int((bx1 - lon0) / px), int((by0 - lat0) / py))
    sub = cam.crop((*c0, *c1)).resize((cw, ch), Image.BICUBIC)
    a = np.asarray(sub).astype(np.float32); rgb = a[..., :3]; al = a[..., 3:4] / 255
    base = np.array([240, 230, 205], np.float32)       # perto de zero = areia clara
    rgb = base * (1 - al) + rgb * al          # gradiente REAL e simétrico da tools/nasa_chuva.py --anomalia (sem realce; condição do crivo r3)
    sub = Image.fromarray(rgb.astype(np.uint8)).filter(ImageFilter.GaussianBlur(6)).convert("RGBA")
    m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
    for r in aneis: dm.polygon([tp(*q) for q in r], fill=255)
    im = Image.new("RGBA", (W, H), PAPEL + (255,))
    borda = m.filter(ImageFilter.MaxFilter(15)); sombra = borda.filter(ImageFilter.GaussianBlur(14))
    im.paste((0, 0, 0, 90), (12, 16), sombra); im.paste(NAVY + (255,), (0, 0), borda)
    camada = Image.new("RGBA", (W, H), (0, 0, 0, 0)); camada.paste(sub, (x0, y0)); im.paste(camada, (0, 0), m)
    palavra(im, "RS", (x0 + int(cw * 0.50), y0 + int(ch * 0.48)), tam=240, ancora="mm", cor=PAPEL, esp=16)
    etiqueta(im, "CHUVA · OUT–NOV 2026", (1880, 70), tam=56, fundo=NAVY, ancora="ra")
    palavra(im, "E A", (1870, 560), tam=250, ancora="rs"); palavra(im, "CHEIA?", (1870, 860), tam=270, ancora="rs")
    return im.convert("RGB")
def salva(im, nome):
    os.makedirs(f"{V}/entrega", exist_ok=True); p = f"{V}/entrega/{nome}.jpg"; im = im.convert("RGB").resize((1280, 720), Image.LANCZOS)
    for q in (90, 84, 78, 72):
        im.save(p, quality=q, optimize=True)
        if os.path.getsize(p) < 500 * 1024: break
    print(nome, os.path.getsize(p) // 1024, "KB")
if __name__ == "__main__":
    salva(thumb_a(), "thumb-A"); salva(thumb_c(), "thumb-C")
    Image.open(f"{V}/entrega/thumb-A.jpg").save(f"{V}/entrega/thumbnail.jpg", quality=90)
