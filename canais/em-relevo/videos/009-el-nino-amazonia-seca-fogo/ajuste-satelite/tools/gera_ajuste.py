"""Em Relevo 009 · ajuste satélite (03/12/2026): regera os rasters reprovados na auditoria (ajuste-satelite/AUDITORIA.md).
Pré-requisito: recortes grandes Sentinel-2 L2A em ~/cache/tmp/s2009/p-AAAAMMDD.jpg, gerados por
  s2_recorte.py -- <item> -60.85,2.70,-60.50,2.95 ~/cache/tmp/s2009/p-<data>.jpg   (10 m, ganho 3,0, gama 0,9, sat 1,15; mesmo estiramento nas duas datas)
Uso: ~/cache/tmp/venv-s2/bin/python ajuste-satelite/tools/gera_ajuste.py   (venv isolado com rasterio/numpy/scipy/pillow)"""
import os, urllib.request, numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import gaussian_filter
Image.MAX_IMAGE_PIXELS = None
V = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
M9 = f"{V}/remotion/public/m9"; S2 = os.path.expanduser("~/cache/tmp/s2009"); C = os.path.expanduser("~/cache/tmp/aj009"); os.makedirs(C, exist_ok=True)
GIBS = "https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi?SERVICE=WMS&REQUEST=GetMap&VERSION=1.1.1&SRS=EPSG:4326&FORMAT=image/jpeg&STYLES="
def gibs(nome, layer, bbox, w, h, time=None):
    f = f"{C}/{nome}"
    if not os.path.exists(f):
        u = f"{GIBS}&LAYERS={layer}&BBOX={bbox}&WIDTH={w}&HEIGHT={h}" + (f"&TIME={time}" if time else "")
        open(f, "wb").write(urllib.request.urlopen(u, timeout=600).read())
    return Image.open(f).convert("RGB")

# 1) rio Branco em Boa Vista: Sentinel-2 10 m, 18/06 (cheia) × 25/11 (seca), mesmo recorte e estiramento. 2000×1125 px nativos -> 1920 na tela (0,96×)
CROP = (1750, 200, 3750, 1325)
for d, out in (("20261125", "rio-nov.jpg"), ("20260618", "rio-jun.jpg")):
    Image.open(f"{S2}/p-{d}.jpg").crop(CROP).save(f"{M9}/{out}", quality=92)
# inserto do b39 (520 px na tela): 1080×730 nativos -> 1040×703 (0,5×)
Image.open(f"{S2}/p-20261125.jpg").crop((2380, 440, 3460, 1170)).resize((1040, 703), Image.LANCZOS).save(f"{M9}/s2-nov-inset.jpg", quality=92)

# 2) MODIS Aqua 24/11/2026 na resolução nativa (250 m ≈ 444 px/grau), foz do Amazonas e Marajó, sem cunha de faixa
gibs("modis-a.jpg", "MODIS_Aqua_CorrectedReflectance_TrueColor", "-54,-3.2,-47.5,0.46", 2888, 1626, "2026-11-24").save(f"{M9}/modis-pa.jpg", quality=92)

# 3) Sentinel-2 de 22/02/2024 (P. Markuse): 7600 px em vez de 5200 (escala no fim do zoom 3,4×: 0,90× do arquivo, 1,17× da fonte)
src = Image.open(f"{V}/dl/fotos-candidatas/sentinel2-roraima-20240222-markuse.jpg")
src.resize((7600, round(7600 * src.height / src.width)), Image.LANCZOS).save(f"{M9}/s2-wide.jpg", quality=90)

# 4) lavrado (1600×719): fundo desfocado pronto (sem filtro em tempo de render); a foto entra a 1600 px, sem ampliar
lv = Image.open(f"{M9}/lavrado.jpg")
bg = lv.resize((480, 270), Image.BILINEAR, box=(0, 0, 1600, 719)).filter(ImageFilter.GaussianBlur(10)).resize((1920, 1080), Image.BICUBIC)
bg = Image.eval(bg, lambda v: int(v * 0.45)); bg.save(f"{M9}/lavrado-bg.jpg", quality=85)

# 5) detalhe do mapa-base no Norte: mesma camada do br.jpg (GIBS BlueMarble_ShadedRelief_Bathymetry) a 240 px/grau (nativo ~500 m),
#    lon -67..-45, lat 6..-4,5; cor ajustada ao br.jpg pela média de cada canal na área comum para não haver emenda
L0, L1, T0, T1, PPD = -67.0, -45.0, 6.0, -4.5, 240
det = gibs("br-n-raw.jpg", "BlueMarble_ShadedRelief_Bathymetry", f"{L0},{T1},{L1},{T0}", int((L1 - L0) * PPD), int((T0 - T1) * PPD))
br = Image.open(f"{M9}/br.jpg").convert("RGB")
ref = np.asarray(br.crop((int((L0 + 76) * 120), int((6 - T0) * 120), int((L1 + 76) * 120), int((6 - T1) * 120))), np.float32)
small = np.asarray(det.resize((ref.shape[1], ref.shape[0]), Image.BOX), np.float32)
D = np.asarray(det, np.float32)
for k in range(3):   # mesma camada: só desloca a média (diferença medida em 03/12: ~0,4/255 por canal, 2,4/255 por pixel)
    b = ref[..., k].mean() - small[..., k].mean(); D[..., k] += b; print("canal", k, "desvio", round(float(b), 2))
Image.fromarray(np.clip(D + 0.5, 0, 255).astype(np.uint8)).save(f"{M9}/br-n.jpg", quality=88)

# 6) IMERG: as células de 0,1° viravam escada serrilhada no zoom. Suavização gaussiana em alfa pré-multiplicado (σ ≈ 0,45 célula), como uma interpolação
for k, cel in (("NORTE", 0.1 / 0.0140625), ("AM", 0.1 / 0.0087890625)):
    orig = f"{V}/dados/nasa/imerg-{k}-orig.png"
    if not os.path.exists(orig): Image.open(f"{M9}/imerg-{k}.png").save(orig)
    a = np.asarray(Image.open(orig).convert("RGBA"), np.float32) / 255
    al = a[..., 3:4]; pm = a[..., :3] * al; s = 0.45 * cel
    pm = np.stack([gaussian_filter(pm[..., i], s) for i in range(3)], -1); al2 = gaussian_filter(al[..., 0], s)[..., None]
    rgb = np.where(al2 > 1e-4, pm / np.maximum(al2, 1e-4), 0)
    Image.fromarray((np.clip(np.concatenate([rgb, al2], -1), 0, 1) * 255 + 0.5).astype(np.uint8), "RGBA").save(f"{M9}/imerg-{k}.png", optimize=True)
print("ok")
