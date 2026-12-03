"""Busca cenas Sentinel-2 L2A (Earth Search/AWS, COG público) e mede nuvem+sombra no recorte pelo SCL.
Uso: venv-s2/bin/python s2_busca.py <lon0,lat0,lon1,lat1> <inicio> <fim>"""
import sys, json, urllib.request, numpy as np, rasterio
from rasterio.warp import transform_bounds
from rasterio.windows import from_bounds
bb = [float(x) for x in sys.argv[1].split(",")]
q = {"collections": ["sentinel-2-l2a"], "bbox": bb, "datetime": f"{sys.argv[2]}T00:00:00Z/{sys.argv[3]}T23:59:59Z", "limit": 100}
r = urllib.request.Request("https://earth-search.aws.element84.com/v1/search", json.dumps(q).encode(), {"Content-Type": "application/json"})
fs = json.load(urllib.request.urlopen(r, timeout=60))["features"]
for f in sorted(fs, key=lambda f: f["properties"]["datetime"]):
    scl = f["assets"]["scl"]["href"]
    with rasterio.open(scl) as ds:
        b = transform_bounds("EPSG:4326", ds.crs, *bb)
        a = ds.read(1, window=from_bounds(*b, ds.transform))
    n = a.size or 1
    nuv = np.isin(a, [8, 9, 10]).sum() / n; som = (a == 3).sum() / n; sem = (a == 0).sum() / n; agua = (a == 6).sum() / n
    print(f'{f["id"]}  {f["properties"]["datetime"][:10]}  nuvem {nuv:6.1%}  sombra {som:6.1%}  sem_dado {sem:6.1%}  agua {agua:6.1%}', flush=True)
