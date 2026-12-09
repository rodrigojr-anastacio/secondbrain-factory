"""Prévias r3 (Em Relevo 011, US$ 0). A = r2 (aprovada, mesmo código). B numero-estatistica: o mesmo El Niño em duas contas
(2,73 riscado → 2,15 gigante, RONI da NOAA) com a lacuna "E 1983?" (não entrega a comparação). C mapa-lugar/documento: chuva medida
NASA IMERG 1 out–30 nov 2026 no RS (diferença da média, marrom = abaixo), estado contornado, "E A CHEIA?"."""
import os, sys, numpy as np
K = os.path.dirname(os.path.abspath(__file__))
src = open(f"{K}/previas_r2.py").read().split("\nims = ")[0]
exec(compile(src, f"{K}/previas_r2.py", "exec"))          # define W, H, OUT, V, thumb_a, palavra, etiqueta, ANTON...
from PIL import Image, ImageDraw, ImageFont, ImageFilter
TIT = {"a": "Super El Niño: pelo termômetro antigo é o maior; pela NOAA, ainda não",
       "b": "Super El Niño: a régua nova da NOAA que muda o tamanho dele",
       "c": "O maior El Niño do termômetro antigo, e o RS com menos chuva que o normal na primavera"}
NAVY = (14, 20, 38); PAPEL = (251, 248, 241)
def thumb_b():
    # fundo quente chapado (laranja → vermelho), sem mapa e sem foto (≠ 010-C "2×" sobre céu)
    yy, xx = np.mgrid[0:H, 0:W]; t = (xx / W * 0.6 + yy / H * 0.4)[..., None]
    arr = np.array([255, 120, 20]) * (1 - t) + np.array([200, 30, 25]) * t
    im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im)
    # 2,73 pequeno e riscado (a conta antiga), no alto à esquerda
    b = palavra(im, "2,73", (110, 70), tam=230, cor=PAPEL, contorno=NAVY, esp=12, sombra=False)
    d.line((b[0] - 10, (b[1] + b[3]) // 2 + 20, b[2] + 10, (b[1] + b[3]) // 2 - 10), fill=NAVY, width=30)
    # 2,15 gigante (a conta oficial da NOAA)
    palavra(im, "2,15", (90, 1040), tam=640, ancora="ls", esp=22)
    # lacuna: E 1983?
    etiqueta(im, "NOAA · RONI", (1350, 150), tam=64, fundo=NAVY)
    palavra(im, "E 1983?", (1830, 1000), tam=230, ancora="rs", cor=PAPEL, esp=16)
    return im.convert("RGB")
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
    marrom = (rgb[..., 0] > rgb[..., 2] + 10)[..., None]
    k = np.clip(al * 1.7, 0, 1)
    alvo = np.where(marrom, np.array([150, 62, 18], np.float32), np.array([30, 140, 135], np.float32))
    rgb = base * (1 - k) + alvo * k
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
ims = {"a": thumb_a(), "b": thumb_b(), "c": thumb_c()}
grade = Image.new("RGB", (3 * 340 + 20, 270), (255, 255, 255)); g = ImageDraw.Draw(grade)
fs = ImageFont.truetype(ANTON, 17)
for k, (n, im) in enumerate(ims.items()):
    im.resize((1280, 720), Image.LANCZOS).save(f"{OUT}/previa-{n}-r3-1280.jpg", quality=88)
    p = im.resize((320, 180), Image.LANCZOS); p.save(f"{OUT}/previa-{n}-r3-320.jpg", quality=90); grade.paste(p, (10 + k * 340, 10))
    txt = TIT[n]; cut = txt.rfind(" ", 0, 42); linhas = [txt[:cut], txt[cut:]] if len(txt) > 42 else [txt]
    for li, l in enumerate(linhas): g.text((10 + k * 340, 198 + li * 22), l.strip(), font=fs, fill=(20, 20, 20))
grade.save(f"{OUT}/previas-r3-320-com-titulo.jpg", quality=90); print("ok")
