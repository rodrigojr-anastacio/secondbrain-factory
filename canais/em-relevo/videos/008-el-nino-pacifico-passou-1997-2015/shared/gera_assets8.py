"""Em Relevo 008: gera os rasters e vetores do vídeo (US$ 0, sem IA). Saída: remotion/public/m8/.
Dados: NOAA OISST v2.1 (anomalia 27/11 de 2026/2015/1997, ~/cache/tmp/el008/*.ascii), NASA GIBS (Blue Marble, domínio público), Natural Earth, IBGE.
Uso (raiz do repo): tools/.venv/bin/python <este arquivo>"""
import os, re, sys, json, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
Image.MAX_IMAGE_PIXELS = None
R = os.path.expanduser("~/workspace/fabrica-youtube")
V = f"{R}/canais/em-relevo/videos/008-el-nino-pacifico-passou-1997-2015"
KIT = f"{R}/canais/em-relevo/temporada-el-nino/thumbs/kit"; sys.path.insert(0, KIT)
from gera_thumbs import cm_brasa
T = os.path.expanduser("~/cache/tmp/el008"); G = f"{T}/gibs"; E = os.path.expanduser("~/cache/tmp/elnino")
OUT = f"{V}/remotion/public/m8"; os.makedirs(OUT, exist_ok=True)
NE = os.path.expanduser("~/cache/nasa/ne_50m_admin_0_countries.geojson"); UF = os.path.expanduser("~/cache/nasa/ibge-ufs.geojson")

def gibs(nome, layer, bbox, w, h):
    f = f"{G}/{nome}"
    if not os.path.exists(f):
        u = ("https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi?SERVICE=WMS&REQUEST=GetMap&VERSION=1.1.1&SRS=EPSG:4326&FORMAT=image/jpeg&STYLES="
             f"&LAYERS={layer}&BBOX={bbox}&WIDTH={w}&HEIGHT={h}")
        open(f, "wb").write(urllib.request.urlopen(u, timeout=300).read())
    return Image.open(f).convert("RGB")

def le(nome):
    t = open(f"{T}/{nome}").read()
    nt, nla, nlo = map(int, re.search(r"anom\[time = (\d+)\]\[lat = (\d+)\]\[lon = (\d+)\]", t).groups())
    vals = []
    for ln in t.split("anom.anom")[1].splitlines()[1:]:
        m = re.match(r"^\[(\d+)\]\[(\d+)\], (.*)$", ln)
        if m: vals.append([float(x) for x in m.group(3).split(",")])
        elif vals and not ln.strip(): break
    a = np.array(vals, dtype=np.float64).reshape(nt, nla, nlo); a[np.abs(a) > 100] = np.nan
    return a[0]
NLA, NLO = 261, 721; LA0, LO0 = -34.875, 150.125
LAT = LA0 + 0.25 * np.arange(NLA); LON = LO0 + 0.25 * np.arange(NLO)   # grade das anomalias (lon em graus E): 35S–30N, 150E–30W
A = {y: le(f"x{y}.ascii") for y in (2026, 2015, 1997)}
OC = np.load(f"{E}/oceano.npy")   # 0,5°, lat -89.875.., lon 0.125.. (1 = oceano)

def bil(M, fi, fj):
    i0 = np.clip(np.floor(fi).astype(int), 0, M.shape[0] - 2); j0 = np.floor(fj).astype(int) % M.shape[1]; j1 = (j0 + 1) % M.shape[1]
    ti = np.clip(fi - i0, 0, 1); tj = fj - np.floor(fj)
    return M[i0, j0] * (1 - ti) * (1 - tj) + M[i0 + 1, j0] * ti * (1 - tj) + M[i0, j1] * (1 - ti) * tj + M[i0 + 1, j1] * ti * tj
def anom_em(a, LA, LO360):
    fi = (LA - LA0) / 0.25; fj = (LO360 - LO0) / 0.25
    dentro = (fi >= 0) & (fi <= NLA - 1) & (fj >= 0) & (fj <= NLO - 1)
    v = np.full(LA.shape, np.nan, np.float32); fi2 = np.clip(fi, 0, NLA - 1.001); fj2 = np.clip(fj, 0, NLO - 1.001)
    ai = np.nan_to_num(a, nan=-9)
    v = bil(ai, fi2, fj2); v[~dentro] = np.nan; return v
def oceano_em(LA, LO360):
    return np.clip((bil(OC, (LA + 89.875) / 0.5, (LO360 - 0.125) / 0.5) - 0.35) / 0.4, 0, 1)

def realce(img):
    g = img.mean(-1, keepdims=True); return np.clip((g + (img - g) * 1.35) * 1.25, 0, 1)

# ------------------------------------------------------------------ 1) Pacífico equirretangular (lon 140E..335E = 25W; lat 30..-35), 20 px/grau
PPD = 20; LON0, LON1, LAT1, LAT0 = 140.0, 330.0, 30.0, -35.0
PW, PH = int((LON1 - LON0) * PPD), int((LAT1 - LAT0) * PPD)
def pac_base():
    f = f"{OUT}/../m8_pac_sr.jpg"
    a = gibs("pacW.jpg", "BlueMarble_ShadedRelief_Bathymetry", f"{LON0},{LAT0},180,{LAT1}", 40 * PPD, PH)
    b = gibs("pacE.jpg", "BlueMarble_ShadedRelief_Bathymetry", f"-180,{LAT0},{LON1 - 360},{LAT1}", int((LON1 - 360 + 180) * PPD), PH)
    im = Image.new("RGB", (PW, PH)); im.paste(a, (0, 0)); im.paste(b, (40 * PPD, 0)); return im
def pac_render(im, modo):
    sr = np.asarray(im, np.float32) / 255
    lo = LON0 + (np.arange(PW) + 0.5) / PPD; la = LAT1 - (np.arange(PH) + 0.5) / PPD; LO, LA = np.meshgrid(lo, la)
    oce = oceano_em(LA, LO)[..., None]
    terra = realce(sr); mar = np.ones_like(terra) * np.array([40, 120, 200]) / 255 * (0.85 + 0.3 * sr.mean(-1, keepdims=True))
    img = terra * (1 - oce) + mar * oce
    if modo != "base":
        a = anom_em(A[2026], LA, LO)
        if modo == "relativo":     # anomalia menos a média do oceano tropical (20S–20N, 150E–75W): régua relativa em imagem
            box = ~np.isnan(a) & (oce[..., 0] > 0.5) & (np.abs(LA) <= 20) & (LO >= 150) & (LO <= 285); a = a - np.nanmean(a[box]) + 0.0
        rgb, al = cm_brasa(a); al = (al * oce[..., 0])[..., None]
        img = img * (1 - al) + rgb * al
    return Image.fromarray((img * 255).astype(np.uint8))

# ------------------------------------------------------------------ contornos (marching de células) -> polilinhas
def contorno_celulas(mask, proj, passo=1):
    """mask: bool (nlat,nlon) nas grades LAT/LON; proj(lon,lat)->(x,y). Devolve lista de polilinhas fechadas."""
    seg = {}
    nl, nc = mask.shape
    def v(i, j): return (i, j)
    def add(p, q): seg.setdefault(p, []).append(q); seg.setdefault(q, []).append(p)
    P = np.pad(mask, 1)
    for i in range(nl):
        for j in range(nc):
            if not mask[i, j]: continue
            if not P[i, j + 1]: add((i, j), (i, j + 1))              # topo (lat acima = i-1 -> índice i no pad); usamos vértices (i,j)
            if not P[i + 2, j + 1]: add((i + 1, j), (i + 1, j + 1))
            if not P[i + 1, j]: add((i, j), (i + 1, j))
            if not P[i + 1, j + 2]: add((i, j + 1), (i + 1, j + 1))
    vis = set(); lin = []
    for s in list(seg):
        for n in seg[s]:
            e = frozenset((s, n))
            if e in vis: continue
            ch = [s, n]; vis.add(e)
            while True:
                cur = ch[-1]; prev = ch[-2]; nxt = [q for q in seg[cur] if frozenset((cur, q)) not in vis]
                if not nxt: break
                q = nxt[0]; vis.add(frozenset((cur, q))); ch.append(q)
                if q == ch[0]: break
            if len(ch) > 12: lin.append(ch)
    out = []
    for ch in lin:
        pts = []
        for (i, j) in ch:
            lon = LO0 - 0.125 + 0.25 * j; lat = LAT[-1] + 0.125 - 0.25 * i      # vértice no canto superior-esquerdo da célula (i,j) da máscara (lat decrescente)
            pts.append(proj(lon, lat))
        k = 3; sm = [(float(np.mean([p[0] for p in pts[max(0, n - k): n + k + 1]])), float(np.mean([p[1] for p in pts[max(0, n - k): n + k + 1]]))) for n in range(len(pts))]
        out.append([[round(x, 1), round(y, 1)] for x, y in sm[::2]])
    return out
CAIXA = (np.abs(np.repeat(LAT[:, None], NLO, 1)) <= 20) & (np.repeat(LON[None], NLA, 0) <= 285)   # a caixa dos números do roteiro (20S–20N, 150E–75W)
def mask_area(a, t):
    m = np.nan_to_num(a, nan=-9) >= t
    m = m[::-1]                                  # LAT cresce de -19.875 a +19.875; a máscara em linhas de cima (20N) para baixo
    oc = oceano_em(np.repeat(LAT[::-1, None], NLO, 1), np.repeat(LON[None], NLA, 0)) > 0.5
    return m & oc & CAIXA[::-1]

# ------------------------------------------------------------------ 2) escala: projeção sinusoidal de áreas iguais (px/grau 26), meridiano central 215E
S = 26.0; LC = 215.0; EW, EH = 6000, 1700
def esc_xy(lon, lat):
    lon = lon + 360 if lon < 0 else lon
    return EW / 2 + (lon - LC) * np.cos(np.radians(lat)) * S, EH / 2 - lat * S
def escala():
    im = Image.new("RGB", (EW, EH)); g = np.linspace(0, 1, EH)[:, None, None]
    bg = (np.array([214, 234, 252]) * (1 - g) + np.array([246, 251, 255]) * g) * np.ones((1, EW, 1)); im = Image.fromarray(bg.astype("uint8")); d = ImageDraw.Draw(im)
    for f in json.load(open(NE))["features"]:
        geo = f["geometry"]; polys = geo["coordinates"] if geo["type"] == "MultiPolygon" else [geo["coordinates"]]
        for p in polys:
            pts = [esc_xy(x, y) for x, y in p[0]]
            if max(q[0] for q in pts) - min(q[0] for q in pts) > EW * 0.7: continue   # cruza a data
            if max(q[0] for q in pts) < 0 or min(q[0] for q in pts) > EW: continue
            d.polygon(pts, fill=(203, 196, 178), outline=(150, 140, 120))
    im.save(f"{OUT}/esc_bg.jpg", quality=88)
    # camadas de mancha (células da grade 0,25° como polígonos sinusoidais)
    for nome, t in (("esc_m3", 3.0), ("esc_m2", 2.0)):
        lay = Image.new("RGBA", (EW, EH), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        a = A[2026]; ocm = oceano_em(np.repeat(LAT[:, None], NLO, 1), np.repeat(LON[None], NLA, 0)) > 0.5
        for i in range(NLA):
            for j in range(NLO):
                v = a[i, j]
                if not (v >= t) or not ocm[i, j] or not CAIXA[i, j]: continue
                x0, y0 = esc_xy(LON[j] - 0.125, LAT[i] + 0.125); x1, y1 = esc_xy(LON[j] + 0.125, LAT[i] - 0.125)
                xl, xr = sorted((x0, x1)); yt, yb = sorted((y0, y1))
                c = (255, int(max(40, 200 - (v - 3) * 120)), 20, 255) if v >= 3 else (255, 150, 30, 255)
                dl.rectangle([xl - 0.8, yt - 0.8, xr + 0.8, yb + 0.8], fill=c)
        glow = lay.filter(ImageFilter.GaussianBlur(14)); out = Image.new("RGBA", (EW, EH), (0, 0, 0, 0)); out.alpha_composite(glow); out.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.6)))
        out.save(f"{OUT}/{nome}.png", optimize=True)
    # Brasil recortado com textura (mesma escala; meridiano central -53, lat -14 no centro da imagem)
    br = [r for f in json.load(open(NE))["features"] if f["properties"]["NAME"] == "Brazil" for r in ([p[0] for p in (f["geometry"]["coordinates"] if f["geometry"]["type"] == "MultiPolygon" else [f["geometry"]["coordinates"]])])]
    blon, blat = -53.0, -14.0; BW, BH = int(46 * S), int(42 * S)
    def Q(lo, la): return BW / 2 + (lo - blon) * np.cos(np.radians(la)) * S, BH / 2 - (la - blat) * S
    mask = Image.new("L", (BW, BH), 0); dm = ImageDraw.Draw(mask)
    for r in br: dm.polygon([Q(x, y) for x, y in r], fill=255)
    tex = gibs("br_bmsr.jpg", "BlueMarble_ShadedRelief_Bathymetry", "-76,-35,-32,6", 5280, 4920); tw, th = tex.size; texa = np.asarray(tex, np.float32) / 255
    yy, xx = np.mgrid[0:BH, 0:BW].astype(np.float32); la = blat - (yy - BH / 2) / S; lo = blon + (xx - BW / 2) / (S * np.cos(np.radians(la)))
    u = np.clip(((lo + 76) / 44 * tw).astype(int), 0, tw - 1); v = np.clip(((6 - la) / 41 * th).astype(int), 0, th - 1)
    Tx = realce(texa[v, u]); tim = Image.fromarray((Tx * 255).astype(np.uint8)).convert("RGBA"); tim.putalpha(mask)
    ol = Image.new("RGBA", (BW, BH), (0, 0, 0, 0)); do = ImageDraw.Draw(ol)
    for r in br: pts = [Q(x, y) for x, y in r]; do.line(pts + [pts[0]], fill=(255, 255, 255, 255), width=6, joint="curve")
    tim.alpha_composite(ol); tim.save(f"{OUT}/esc_br.png", optimize=True)
    area = int(np.asarray(mask).astype(bool).sum())
    # posição real do Brasil no mapa: centro da imagem recortada em (blon, blat) no sinusoidal principal
    cx, cy = esc_xy(blon, blat)
    cont = {str(y): contorno_celulas(mask_area(A[y], 2.0), esc_xy) for y in (2015, 1997, 2026)}
    cont3 = {"2026_3": contorno_celulas(mask_area(A[2026], 3.0), esc_xy)}
    json.dump({"EW": EW, "EH": EH, "BW": BW, "BH": BH, "br_centro": [round(cx, 1), round(cy, 1)], "S": S, "cont2": cont, "cont3": cont3,
               "area_px_brasil": area, "px2_por_mkm2": (S * 111.32 / 1000) ** 2}, open(f"{OUT}/esc.json", "w"))
    print("esc ok; Brasil px² =", area, "→ Mkm² ≈", round(area / ((S / 111.32) ** 2) / 1e6, 2) if False else round(area * (111.32 / S) ** 2 / 1e6, 2))

# ------------------------------------------------------------------ 3) costa oblíqua (bloco do Peru/Andes, com a água em brasa); sem texto
def hom(dst, src):
    Am = []; B = []
    for (x, y), (u, v) in zip(dst, src):
        Am.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u); Am.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    return np.linalg.solve(np.array(Am, float), np.array(B, float))
def costa():
    W, H = 2400, 1350
    lon0, lon1, lat0, lat1, ppd = -105.0, -34.0, -32.0, 8.0, 40
    w, h = int((lon1 - lon0) * ppd), int((lat1 - lat0) * ppd)
    tex = gibs("costa_sr.jpg", "BlueMarble_ShadedRelief_Bathymetry", f"{lon0},{lat0},{lon1},{lat1}", w, h); sr = np.asarray(tex, np.float32) / 255
    lo = lon0 + (np.arange(w) + 0.5) / ppd; la = lat1 - (np.arange(h) + 0.5) / ppd; LO, LA = np.meshgrid(lo, la); LO360 = LO % 360
    oce = oceano_em(LA, LO360)[..., None]
    a = anom_em(A[2026], LA, LO360)
    terra = realce(sr); mar = np.ones_like(terra) * np.array([40, 120, 200]) / 255 * (0.85 + 0.3 * sr.mean(-1, keepdims=True))
    img = terra * (1 - oce) + mar * oce
    rgb, al = cm_brasa(a); al = (al * oce[..., 0])[..., None]; img = img * (1 - al) + rgb * al
    flat = Image.fromarray((img * 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(flat)
    for f in json.load(open(NE))["features"]:
        if f["properties"]["NAME"] != "Brazil": continue
        geo = f["geometry"]; polys = geo["coordinates"] if geo["type"] == "MultiPolygon" else [geo["coordinates"]]
        for p in polys:
            pts = [((x - lon0) * ppd, (lat1 - y) * ppd) for x, y in p[0]]; d.line(pts + [pts[0]], fill=(255, 255, 255, 255), width=10, joint="curve")
    quad = [(-620, -40), (W + 620, -40), (W + 40, H + 30), (-40, H + 30)]
    coef = hom(quad, [(0, 0), (w, 0), (w, h), (0, h)])
    chao = flat.transform((W, H), Image.PERSPECTIVE, tuple(coef), Image.BICUBIC, fillcolor=(0, 0, 0, 0))
    ceu = np.linspace(0, 1, H)[:, None, None] * np.ones((1, W, 1)); ceu = np.array([150, 200, 245]) * (1 - ceu) + np.array([230, 242, 252]) * ceu
    im = Image.fromarray(ceu.astype(np.uint8)).convert("RGBA"); im.alpha_composite(chao)
    hz = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dh = ImageDraw.Draw(hz)
    for k in range(130): dh.line([(0, k), (W, k)], fill=(225, 238, 252, int(120 * (1 - k / 130))))
    im.alpha_composite(hz); im.convert("RGB").save(f"{OUT}/costa.jpg", quality=88)

# ------------------------------------------------------------------ 4) Brasil base (120 px/grau; -76..-32, 6..-35) + versão azul-marinho editorial + GOES + satélites reais
def brasil():
    tex = gibs("br_bmsr.jpg", "BlueMarble_ShadedRelief_Bathymetry", "-76,-35,-32,6", 5280, 4920)
    tex.save(f"{OUT}/br.jpg", quality=84)
    a = np.asarray(tex, np.float32) / 255; g = a.mean(-1, keepdims=True)
    navy = np.array([31, 42, 68]) / 255; papel = np.array([233, 220, 195]) / 255
    ed = np.clip(g * 2.0, 0, 1) * papel * 0.85 + navy * 0.30
    Image.fromarray((np.clip(ed, 0, 1) * 255).astype(np.uint8)).save(f"{OUT}/br_ed.jpg", quality=84)
    # camadas IMERG: reduz para 1/2 só se grandes; copia os PNGs
    import shutil
    for n in ("imerg-PR-anomalia-camada", "imerg-AM-anomalia-camada", "imerg-RS-anomalia-camada"):
        shutil.copy(f"{V}/dados/nasa/{n}.png", f"{OUT}/{n}.png")
    shutil.copy(f"{E}/imerg/br-out-nov-anomalia-camada.png", f"{OUT}/br-anom.png")
    # GOES-18 (sem o rodapé), Peru (MODIS), Manaus (MODIS), RS (MODIS)
    gz = Image.open(f"{G}/goes.jpg").convert("RGB"); gz.crop((0, 0, 1808, 1740)).save(f"{OUT}/goes.jpg", quality=88)
    for n in ("peru_tc", "manaus", "rs"): Image.open(f"{G}/{n}.jpg").convert("RGB").save(f"{OUT}/{n}.jpg", quality=88)

def geo():
    ufs = {}
    for f in json.load(open(UF))["features"]:
        geo_ = f["geometry"]; polys = geo_["coordinates"] if geo_["type"] == "MultiPolygon" else [geo_["coordinates"]]
        ufs[f["properties"]["codarea"]] = [[[round(x, 3), round(y, 3)] for x, y in p[0]][::2] for p in polys]
    br = []
    for f in json.load(open(NE))["features"]:
        if f["properties"]["NAME"] == "Brazil":
            geo_ = f["geometry"]; polys = geo_["coordinates"] if geo_["type"] == "MultiPolygon" else [geo_["coordinates"]]
            br = [[[round(x, 3), round(y, 3)] for x, y in p[0]] for p in polys]
    # contornos no Pacífico equirretangular (px da imagem pac)
    def pproj(lon, lat): return ((lon % 360 - LON0) * PPD, (LAT1 - lat) * PPD)
    c2015 = contorno_celulas(mask_area(A[2015], 2.0), pproj); c1997 = contorno_celulas(mask_area(A[1997], 2.0), pproj)
    json.dump({"ufs": ufs, "brasil": br, "pac": {"PW": PW, "PH": PH, "PPD": PPD, "LON0": LON0, "LAT1": LAT1}, "c2015": c2015, "c1997": c1997}, open(f"{OUT}/geo.json", "w"))

if __name__ == "__main__":
    for q in (sys.argv[1:] or ["pac", "escala", "costa", "brasil", "geo"]):
        if q == "pac":
            base = pac_base()
            for modo in ("anom", "base", "relativo"): pac_render(base, modo).save(f"{OUT}/pac_{modo}.jpg", quality=86); print("pac", modo, flush=True)
        else: globals()[q](); print(q, flush=True)
