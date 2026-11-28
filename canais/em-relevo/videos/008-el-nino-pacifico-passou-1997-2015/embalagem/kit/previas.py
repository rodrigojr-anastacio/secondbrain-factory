"""Prévias das thumbs B e C do Em Relevo 008 (US$ 0, sem IA). A = temporada-el-nino/thumbs/e1-A-costa-encostou.jpg (aprovada r3).
Dados: NOAA OISST v2.1 (dados/oisst-008.json; anomalia 27/11/2026 em ~/cache/tmp/elnino/anom_f.npy de 26/11), Blue Marble NG, Natural Earth.
Uso (raiz do repo): tools/.venv/bin/python canais/em-relevo/videos/008-el-nino-pacifico-passou-1997-2015/embalagem/kit/previas.py"""
import os, sys, json, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.expanduser("~/workspace/fabrica-youtube")
KIT = f"{R}/canais/em-relevo/temporada-el-nino/thumbs/kit"; sys.path.insert(0, KIT)
import gera_thumbs as G, contorno, texto
V = f"{R}/canais/em-relevo/videos/008-el-nino-pacifico-passou-1997-2015"
OUT = f"{V}/embalagem"; W, H = 1920, 1080
def salva(im, nome):
    im = im.convert("RGB").resize((1280, 720), Image.LANCZOS); im.save(f"{OUT}/{nome}-1280.jpg", quality=90)
    im.resize((320, 180), Image.LANCZOS).save(f"{OUT}/{nome}-320.jpg", quality=92); print(nome)

def b_escala():
    G.OUT = OUT; G.salva = lambda im, nome: None
    # reaproveita a função da temporada e acrescenta: costa da América do Sul na posição real da mancha + "E SOBRA?"
    A = np.load(f"{G.D}/anom_f.npy"); OC = np.load(f"{G.D}/oceano.npy")
    lat = -89.875 + 0.5 * np.arange(A.shape[0]); lon = 0.125 + 0.5 * np.arange(A.shape[1])
    LA, LO = np.meshgrid(lat, lon, indexing="ij"); box = (LA > -20) & (LA < 20) & (LO > 150) & (LO < 285)
    m = box & (A >= 3.0) & (OC > 0); s = 15.0
    cx_lon = float(np.average(LO[m])); cy_lat = float(np.average(LA[m]))
    g = np.linspace(0, 1, H)[:, None, None]; bg = (np.array([214, 234, 252]) * (1 - g) + np.array([246, 251, 255]) * g) * np.ones((1, W, 1))
    im = Image.fromarray(bg.astype("uint8")).convert("RGBA")
    ox, oy = W * 0.44, H * 0.40
    def P(lo, la): return ox + (lo - cx_lon) * np.cos(np.radians(la)) * s, oy - (la - cy_lat) * s
    # América do Sul real (ao lado da mancha), em cinza-terra claro: mostra que a mancha é MAR e encosta na costa
    sa = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dsa = ImageDraw.Draw(sa)
    import json as _j
    gj = _j.load(open(os.path.expanduser("~/cache/nasa/ne_50m_admin_0_countries.geojson")))
    for f in gj["features"]:
        if f["properties"].get("CONTINENT") not in ("South America", "North America"): continue
        geo = f["geometry"]; polys = geo["coordinates"] if geo["type"] == "MultiPolygon" else [geo["coordinates"]]
        for p in polys:
            ring = p[0]; pts = [P(x + 360 if x < 0 else x, y) for x, y in ring]
            dsa.polygon(pts, fill=(203, 196, 178, 255), outline=(150, 140, 120, 255))
    im.alpha_composite(sa)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, j in zip(*np.where(m)):
        x, y = P(lon[j], lat[i]); r = 0.5 * s * np.cos(np.radians(lat[i])) / 2 + 1.5; v = A[i, j]
        d.rectangle([x - r, y - s / 4 - 1, x + r, y + s / 4 + 1], fill=(255, int(max(40, 200 - (v - 3) * 120)), 20, 255))
    lay = lay.filter(ImageFilter.GaussianBlur(2.2)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(18))); im.alpha_composite(lay)
    tex = Image.open(f"{G.D}/BlueMarble_NextGeneration.jpg").convert("RGB"); tw, th = tex.size
    br = contorno.pais("Brazil"); blon, blat = -53.0, -14.0; bx, by = W * 0.30, H * 0.40
    def Q(lo, la): return bx + (lo - blon) * np.cos(np.radians(la)) * s, by - (la - blat) * s
    mask = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(mask)
    for r in br: dm.polygon([Q(x, y) for x, y in r], fill=255)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); la = blat - (yy - by) / s; lo = blon + (xx - bx) / (s * np.cos(np.radians(la)))
    u = ((lo + 180) / 360 * tw).astype(int) % tw; vv = np.clip(((90 - la) / 180 * th).astype(int), 0, th - 1)
    T = np.asarray(tex, np.float32)[vv, u] / 255; gm = T.mean(-1, keepdims=True); T = np.clip((gm + (T - gm) * 1.4) * 1.25, 0, 1)
    tim = Image.fromarray((T * 255).astype(np.uint8)).convert("RGBA"); tim.putalpha(mask)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(mask.filter(ImageFilter.GaussianBlur(14)).point(lambda p: p * 0.55))
    im.alpha_composite(sh, (10, 16)); im.alpha_composite(tim)
    ol = Image.new("RGBA", (W, H), (0, 0, 0, 0)); do = ImageDraw.Draw(ol)
    for r in br: pts = [Q(x, y) for x, y in r]; do.line(pts + [pts[0]], fill=(255, 255, 255, 255), width=7, joint="curve")
    im.alpha_composite(ol)
    texto.palavra(im, "E NO BRASIL?", (W * 0.50, H * 0.83), tam=190, cor=G.AMARELO, contorno=G.TINTA, ancora="mm", esp=16)
    salva(im, "previa-b")

def c_curva():
    o = json.load(open(f"{V}/dados/oisst-008.json"))
    def suave(s, k=7):
        s = np.array(s, float); p = np.pad(s, (k // 2, k // 2), mode="edge"); return list(np.convolve(p, np.ones(k) / k, mode="valid"))
    s26 = suave(list(o["nino34_diario_2026"].values()))
    hist = {k: suave(o[f"nino34_diario_{k}_01out_30nov"][:len(s26)]) for k in ("1982", "1997", "2015")}
    g = np.linspace(0, 1, H)[:, None, None]; arr = (np.array([226, 239, 252]) * (1 - g) + np.array([250, 252, 255]) * g) * np.ones((1, W, 1))
    im = Image.fromarray(arr.astype("uint8")).convert("RGBA"); d = ImageDraw.Draw(im)
    x0, x1, y0, y1 = 90, 1430, 1020, 250
    vmin, vmax = 1.0, 3.9
    def Y(v): return y0 - ((v - vmin) / (vmax - vmin)) * (y0 - y1)
    def X(i): return x0 + i * (x1 - x0) / (len(s26) - 1)
    cores = {"1982": (165, 172, 186), "1997": (128, 140, 160), "2015": (80, 96, 122)}
    f = ImageFont.truetype(texto.ANTON, 104)
    for k, s in hist.items():
        pts = [(X(i), Y(v)) for i, v in enumerate(s)]
        d.line(pts, fill=cores[k], width=26, joint="curve")
        dy = {"1982": 55, "1997": -40, "2015": 0}[k]
        d.text((x1 + 22, pts[-1][1] + dy), k, font=f, fill=cores[k], anchor="lm", stroke_width=6, stroke_fill=(250, 252, 255))
    pts = [(X(i), Y(v)) for i, v in enumerate(s26)]
    glow = Image.new("RGBA", im.size, (0, 0, 0, 0)); dg = ImageDraw.Draw(glow)
    dg.line(pts, fill=(255, 90, 30, 255), width=80, joint="curve"); glow = glow.filter(ImageFilter.GaussianBlur(26))
    im.alpha_composite(glow); d = ImageDraw.Draw(im)
    d.line(pts, fill=(228, 34, 24), width=44, joint="curve")
    d.ellipse([pts[-1][0] - 38, pts[-1][1] - 38, pts[-1][0] + 38, pts[-1][1] + 38], fill=(228, 34, 24))
    texto.palavra(im, "2026", (x1 + 22, pts[-1][1] - 10), tam=180, cor=(228, 34, 24), contorno=(255, 255, 255), esp=12, ancora="lm")
    salva(im, "previa-c")

def c_foto():
    """r2: cena-acao — foto AEN (CC0) da cheia em Pitanga (PR), 05/11/2026, IAT; recorte 16:9, sem texto."""
    im = Image.open(f"{V}/dl/fotos-candidatas/01-pitanga-aereo-cheia-2.jpg").convert("RGB")
    w, h = im.size; nh = int(w * 9 / 16); y0 = int((h - nh) * 0.30)
    im = im.crop((0, y0, w, y0 + nh)).resize((W, H), Image.LANCZOS)
    from PIL import ImageEnhance
    im = ImageEnhance.Color(im).enhance(1.15); im = ImageEnhance.Contrast(im).enhance(1.08)
    im = im.convert("RGBA")
    # r3: rótulo de lugar (identifica o estado em < 1 s; tipo de texto diferente de A e B)
    texto.palavra(im, "PARANÁ", (70, H - 70), tam=200, cor=G.BRANCO, contorno=G.TINTA, ancora="ls", esp=16)
    salva(im, "previa-c")

def a_copia():
    src = f"{R}/canais/em-relevo/temporada-el-nino/thumbs/e1-A-costa-encostou.jpg"
    im = Image.open(src).convert("RGB"); im.save(f"{OUT}/previa-a-1280.jpg", quality=90)
    im.resize((320, 180), Image.LANCZOS).save(f"{OUT}/previa-a-320.jpg", quality=92); print("previa-a")

if __name__ == "__main__":
    for q in (sys.argv[1:] or ["a_copia", "b_escala", "c_foto"]): globals()[q]()
