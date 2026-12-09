"""Em Relevo 011: rasters e vetores do vídeo (US$ 0, sem IA) -> remotion/public/m11/ + fonts/ + fotos/.
Dados: NASA GIBS Blue Marble (domínio público), IBGE (malha UF), NASA GPM IMERG (dados/nasa), NOAA OISST (~/cache/tmp/el011/glob_340.ascii, 07/12/2026).
Uso: tools/.venv/bin/python shared/assets11.py"""
import os, re, json, shutil, urllib.request, subprocess
import numpy as np
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS = None
V = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = os.path.expanduser("~/workspace/fabrica-youtube")
P = f"{V}/remotion/public"; M = f"{P}/m11"; os.makedirs(M, exist_ok=True); os.makedirs(f"{P}/fonts", exist_ok=True); os.makedirs(f"{P}/fotos", exist_ok=True)
D = os.path.expanduser("~/cache/tmp/el011"); UF = os.path.expanduser("~/cache/nasa/ibge-ufs.geojson")
UA = {"User-Agent": "Mozilla/5.0"}
# fontes e logo
for f in os.listdir(f"{R}/pesquisa/canal-clima-2026-11/identidade/fontes"): shutil.copy(f"{R}/pesquisa/canal-clima-2026-11/identidade/fontes/{f}", f"{P}/fonts/{f}")
shutil.copy(f"{R}/pesquisa/canal-clima-2026-11/identidade/logo-1.png", f"{P}/fotos/logo.png")
for n, v in (("card008", "008-el-nino-pacifico-passou-1997-2015"), ("card010", "010-el-nino-calor-sudeste")):
    Image.open(f"{R}/canais/em-relevo/videos/{v}/entrega/thumb-A.jpg").convert("RGB").resize((960, 540)).save(f"{P}/fotos/{n}.jpg", quality=88)
# 1) mapa-base do Brasil (120 px/grau; lon -76..-32, lat 6..-35)
if not os.path.exists(f"{M}/br.jpg"):
    c = f"{D}/br_bmsr.jpg"
    if not os.path.exists(c):
        u = ("https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi?SERVICE=WMS&REQUEST=GetMap&VERSION=1.1.1&SRS=EPSG:4326&FORMAT=image/jpeg&STYLES="
             "&LAYERS=BlueMarble_ShadedRelief_Bathymetry&BBOX=-76,-35,-32,6&WIDTH=5280&HEIGHT=4920")
        open(c, "wb").write(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=300).read())
    Image.open(c).convert("RGB").save(f"{M}/br.jpg", quality=84)
# 2) malha das UFs
ufs = {}; allr = []
for f in json.load(open(UF))["features"]:
    g = f["geometry"]; polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    rs = [[[round(x, 3), round(y, 3)] for x, y in p[0]][::2 if len(p[0]) > 400 else 1] for p in polys]
    ufs[f["properties"]["codarea"]] = rs
json.dump({"ufs": ufs}, open(f"{M}/geo.json", "w"))
# 3) camadas IMERG (anomalia % ; gradiente real e simétrico) + geometria do pgw
meta = {}
for n in ("RS-2026", "RS-2023", "SUL-2015", "SUL-2023", "SUL-2026", "AM-2026"):
    src = f"{V}/dados/nasa/imerg-{n}-anomalia-camada.png"; shutil.copy(src, f"{M}/imerg-{n}.png"); im = Image.open(src)
    a, _, _, e, x0, y0 = [float(x) for x in open(src.replace(".png", ".pgw")).read().split()]
    meta[n] = {"x0": x0, "y0": y0, "px": a, "e": -e, "w": im.width, "h": im.height}
json.dump(meta, open(f"{M}/imerg.json", "w"))
# 4) Pacífico de 07/12/2026: como é × menos o piso dos trópicos (1,53), recorte 160°E–80°W, 17°S–17°N (código da prévia r2 da embalagem)
def anom():
    t = open(f"{D}/glob_340.ascii").read()
    nt, nla, nlo = map(int, re.search(r"anom\[time = (\d+)\]\[lat = (\d+)\]\[lon = (\d+)\]", t).groups())
    vals = []
    for ln in t.split("anom.anom")[1].splitlines()[1:]:
        m = re.match(r"^\[(\d+)\]\[(\d+)\], (.*)$", ln)
        if m: vals.append([float(x) for x in m.group(3).split(",")])
        elif vals and not ln.strip(): break
    a = np.array(vals).reshape(nla, nlo); a[np.abs(a) > 100] = np.nan; return a
def painel(a, desconto, w, h):
    bw = Image.open(f"{D}/bm_w.jpg").convert("RGB"); be = Image.open(f"{D}/bm_e.jpg").convert("RGB")
    bm = Image.new("RGB", (bw.width + be.width, bw.height)); bm.paste(bw, (0, 0)); bm.paste(be, (bw.width, 0)); bm = bm.resize((w, h), Image.LANCZOS)
    arr = np.asarray(bm).astype(np.float32) / 255
    lum = arr.mean(-1, keepdims=True); mar = (arr[..., 2:3] >= arr[..., 0:1]) & (lum < 0.25)
    arr = np.where(mar, np.clip(arr * 0.6 + np.array([0.10, 0.42, 0.78]) * 0.75, 0, 1), np.clip(arr * 1.3, 0, 1))
    if desconto is None: return Image.fromarray((arr * 255).astype(np.uint8))
    yy, xx = np.mgrid[0:h, 0:w]; lon = 160 + xx / w * 120; lat = 17 - yy / h * 34
    i = np.clip(((lat + 89.875) / 0.5).round().astype(int), 0, a.shape[0] - 1); j = np.clip(((lon % 360 - 0.125) / 0.5).round().astype(int), 0, a.shape[1] - 1)
    v = np.nan_to_num(a[i, j], nan=-9) - desconto
    al = np.clip((v - 2.0) / 0.6, 0, 1) * 0.95; t = np.clip((v - 2.0) / 2.5, 0, 1)[..., None]
    cor = np.array([1.0, 0.55, 0.05]) * (1 - t) + np.array([0.92, 0.07, 0.04]) * t
    n = np.clip((v - 4.0) / 1.5, 0, 1)[..., None]; cor = cor * (1 - n) + np.array([1.0, 0.86, 0.3]) * n
    out = arr * (1 - al[..., None]) + cor * al[..., None]
    return Image.fromarray((out * 255).astype(np.uint8)).filter(ImageFilter.SMOOTH)
a = anom(); W, H = 2400, 680
painel(a, None, W, H).save(f"{M}/pac_base.jpg", quality=88)
painel(a, 0.0, W, H).save(f"{M}/pac_como.jpg", quality=88)
painel(a, 1.53, W, H).save(f"{M}/pac_menos.jpg", quality=88)
# 5) Sentinel-2 (20/11/2023) em 3 recortes + dobras
S2 = Image.open(f"{V}/dl/commons/copernicus-2023-11-20.jpg").convert("RGB"); print("S2", S2.size)
S2.resize((2400, int(2400 * S2.height / S2.width)), Image.LANCZOS).save(f"{M}/s2.jpg", quality=86)
for k, nm in ((("pit1", "08-el-nino-pacifico-passou-1997-2015", "01-pitanga-aereo-cheia-2.jpg")), (("pit2", "08-el-nino-pacifico-passou-1997-2015", "06-pitanga-rio-cheio-ceu-cinza.jpg"))) if False else []: pass
for k, f in (("pit1", "01-pitanga-aereo-cheia-2.jpg"), ("pit2", "06-pitanga-rio-cheio-ceu-cinza.jpg")):
    Image.open(f"{R}/canais/em-relevo/videos/008-el-nino-pacifico-passou-1997-2015/dl/fotos-candidatas/{f}").convert("RGB").save(f"{P}/fotos/{k}.jpg", quality=88)
for k, f in (("boia2", "c2.jpg"), ("boia6", "c6.jpg"), ("boia1", "c1.jpg")):
    Image.open(f"{V}/dl/boias/{f}").convert("RGB").save(f"{P}/fotos/{k}.jpg", quality=88)
# 6) documentos: PNS 26-05 (página 1 em imagem)
Image.open(f"{V}/dl/docs/pns-p1.png").convert("RGB").save(f"{P}/fotos/pns1.jpg", quality=88)
print("ok", os.listdir(M))
