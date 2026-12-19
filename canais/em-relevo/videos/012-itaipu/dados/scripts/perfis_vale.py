"""Perfis transversais do vale do rio Paraná a jusante de Itaipu (AWS Terrain Tiles / Terrarium, z12 ~ 30 m).
Dado próprio (relevo real), sem simular água. Saída: dados/perfis_vale.json + dados/perfis_vale.md
uso: python perfis_vale.py"""
import math, json, io, os, urllib.request
import numpy as np
from PIL import Image
Z = 12
CACHE = os.path.expanduser("~/cache/itaipu012/tiles")
def tile_xy(lat, lon, z=Z):
    n = 2 ** z
    x = (lon + 180) / 360 * n
    y = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
    return x, y
_mem = {}
def tile(x, y, z=Z):
    k = (z, x, y)
    if k in _mem: return _mem[k]
    f = f"{CACHE}/{z}_{x}_{y}.png"
    if not os.path.exists(f):
        url = f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"
        open(f, "wb").write(urllib.request.urlopen(url, timeout=60).read())
    a = np.asarray(Image.open(f).convert("RGB")).astype(np.float64)
    h = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
    _mem[k] = h
    return h
def elev(lat, lon):
    x, y = tile_xy(lat, lon)
    tx, ty = int(x), int(y)
    px, py = int((x - tx) * 256), int((y - ty) * 256)
    return float(tile(tx, ty)[py, px])
def perfil(lat0, lon0, az_deg, meia_km=8.0, passo_m=60):
    """perfil centrado em (lat0,lon0) na direção az (graus, 0 = norte, 90 = leste)."""
    pts = []
    n = int(meia_km * 1000 / passo_m)
    for i in range(-n, n + 1):
        d = i * passo_m
        dlat = d * math.cos(math.radians(az_deg)) / 111320
        dlon = d * math.sin(math.radians(az_deg)) / (111320 * math.cos(math.radians(lat0)))
        pts.append((d / 1000, elev(lat0 + dlat, lon0 + dlon)))
    return pts
# (nome, lat, lon, azimute do corte, km de rio a jusante de Itaipu aprox. só para ordenar)
CORTES = [
    ("Logo abaixo da barragem", -25.4300, -54.5920, 90),
    ("Ponte da Amizade", -25.5095, -54.6010, 90),
    ("Marco das Três Fronteiras (foz do Iguaçu)", -25.5935, -54.5960, 90),
    ("Ponte da Integração / Presidente Franco", -25.6580, -54.6010, 90),
    ("Altura de Puerto Iguazú-sul (~26,0°S)", -26.0000, -54.6400, 90),
    ("Eldorado (AR) / Mayor Otaño (PY)", -26.4000, -54.7000, 90),
    ("Puerto Rico (AR)", -26.8000, -55.0300, 60),
    ("Jardín América (AR) / Capitán Meza (PY)", -27.0500, -55.2600, 135),
    ("Corpus (AR) / Bella Vista (PY)", -27.1200, -55.5000, 135),
    ("Santa Ana (AR) / Trinidad (PY)", -27.3600, -55.6000, 150),
    ("Candelaria (AR)", -27.4500, -55.7400, 150),
    ("Encarnación / Posadas", -27.3500, -55.8800, 0),
    ("Ituzaingó / Yacyretá (jusante)", -27.5300, -56.7500, 0),
    ("Corrientes", -27.4800, -58.8500, 90),
]
out = []
for nome, la, lo, az in CORTES:
    # recentra no ponto mais baixo (o rio) num corte largo de ±15 km
    larg = perfil(la, lo, az, meia_km=15, passo_m=90)
    dmin = min(larg, key=lambda t: t[1])[0]
    la = la + dmin * 1000 * math.cos(math.radians(az)) / 111320
    lo = lo + dmin * 1000 * math.sin(math.radians(az)) / (111320 * math.cos(math.radians(la)))
    p = perfil(la, lo, az, meia_km=10 if "Corrientes" in nome or "Yacyret" in nome else 7)
    hs = np.array([h for _, h in p]); ds = np.array([d for d, _ in p])
    agua = float(np.percentile(hs[np.abs(ds) < 1.5], 5))
    esq = float(hs[ds < 0].max()); dir_ = float(hs[ds > 0].max())
    borda = min(esq, dir_)
    # largura do vale na cota agua+20 m (faixa contínua em torno do centro)
    def largura(cota):
        dentro = hs <= cota
        c = len(hs) // 2
        # acha o ponto mais baixo perto do centro
        c = int(np.argmin(np.where(np.abs(ds) < 1.5, hs, 1e9)))
        i = c
        while i > 0 and dentro[i - 1]: i -= 1
        j = c
        while j < len(hs) - 1 and dentro[j + 1]: j += 1
        return float(ds[j] - ds[i]), (i == 0 or j == len(hs) - 1)
    l20, a20 = largura(agua + 20); l40, a40 = largura(agua + 40)
    out.append(dict(nome=nome, lat=la, lon=lo, az=az, agua_m=round(agua), borda_esq_m=round(esq), borda_dir_m=round(dir_),
                    profundidade_vale_m=round(borda - agua), largura_mais20_km=round(l20, 2), passou_do_corte_20=a20,
                    largura_mais40_km=round(l40, 2), passou_do_corte_40=a40,
                    perfil=[(round(d, 3), round(h, 1)) for d, h in p]))
    print(f"{nome:45s} água~{agua:5.0f} m  bordas {esq:4.0f}/{dir_:4.0f}  vale {borda-agua:4.0f} m  larg(+20) {l20:5.2f} km{'+' if a20 else ''}  larg(+40) {l40:5.2f} km{'+' if a40 else ''}")
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
json.dump(dict(fonte="AWS Terrain Tiles (Terrarium) z12 ~30-40 m; SRTM/outros; elevation-tiles-prod", cortes=out), open(f"{base}/perfis_vale.json", "w"), ensure_ascii=False)
