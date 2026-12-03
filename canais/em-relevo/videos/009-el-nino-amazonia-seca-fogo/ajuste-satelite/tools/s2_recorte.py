"""Recorte Sentinel-2 L2A em cor natural (B04/B03/B02 a 10 m, Earth Search COG) numa caixa lon/lat; salva PNG 16-bit-free JPG.
Uso: s2_recorte.py <item_id> <lon0,lat0,lon1,lat1> <saida.jpg> [--ganho 3.2] [--gamma 0.85] [--sat 1.15] [--scl saida_scl.png]"""
import sys, json, urllib.request, numpy as np, rasterio, argparse
from rasterio.warp import transform_bounds
from rasterio.windows import from_bounds
from rasterio.enums import Resampling
from PIL import Image, ImageEnhance
ap = argparse.ArgumentParser(); ap.add_argument("item"); ap.add_argument("bbox"); ap.add_argument("out")
ap.add_argument("--ganho", type=float, default=3.0); ap.add_argument("--gamma", type=float, default=0.9); ap.add_argument("--sat", type=float, default=1.15)
ap.add_argument("--ref", default=None, help="normaliza pelos percentis de outro recorte (json) para antes/depois com estiramento comum")
ap.add_argument("--salva_ref", default=None)
a = ap.parse_args()
bb = [float(x) for x in a.bbox.split(",")]
it = json.load(urllib.request.urlopen(f"https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/{a.item}", timeout=60))
bands = []
for k in ("red", "green", "blue"):
    with rasterio.open(it["assets"][k]["href"]) as ds:
        b = transform_bounds("EPSG:4326", ds.crs, *bb, densify_pts=21)
        w = from_bounds(*b, ds.transform)
        arr = ds.read(1, window=w).astype(np.float32)
        off = float(it["properties"].get("earthsearch:boa_offset_applied", False) and 0 or 0)
        bands.append(arr)
x = np.stack(bands, -1)
# L2A processing baseline >= 04.00: DN = refl*10000 + 1000 (Earth Search pode já ter aplicado o offset)
if not it["properties"].get("earthsearch:boa_offset_applied", False): x = x - 1000
x = np.clip(x / 10000.0, 0, 1)
x = np.clip(x * a.ganho, 0, 1) ** a.gamma
im = Image.fromarray((x * 255 + 0.5).astype(np.uint8))
im = ImageEnhance.Color(im).enhance(a.sat); im = ImageEnhance.Contrast(im).enhance(1.06)
im.save(a.out, quality=93)
print(a.out, im.size, it["properties"]["datetime"])
