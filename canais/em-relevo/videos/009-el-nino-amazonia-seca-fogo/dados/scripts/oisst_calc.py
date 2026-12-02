"""Em Relevo 008: números próprios a partir do NOAA OISST v2.1 (anomalia diária, base 1991-2020, PSL THREDDS).
Uso: python3 oisst_calc.py <dir com os .ascii baixados> -> imprime JSON."""
import re, sys, json, datetime as dt
import numpy as np
D = sys.argv[1]
def le(nome):
    t = open(f"{D}/{nome}").read()
    hdr = re.search(r"anom\[time = (\d+)\]\[lat = (\d+)\]\[lon = (\d+)\]", t)
    nt, nla, nlo = map(int, hdr.groups())
    vals = []
    for ln in t.split("anom.anom")[1].splitlines()[1:]:
        m = re.match(r"^\[(\d+)\]\[(\d+)\], (.*)$", ln)
        if m: vals.append([float(x) for x in m.group(3).split(",")])
        elif vals and not ln.strip(): break
    a = np.array(vals, dtype=np.float64).reshape(nt, nla, nlo)
    a[np.abs(a) > 100] = np.nan
    return a
def d(ano, idx): return (dt.date(ano, 1, 1) + dt.timedelta(days=idx)).isoformat()
out = {"fonte": "NOAA OISST v2.1 (NCEI) anomalia diária 0,25°, climatologia 1991-2020, via NOAA PSL THREDDS; cálculo próprio Em Relevo 28/11/2026"}
n34 = le("n34.ascii")  # idx 273..330, 5S-5N, 170W-120W
s = [round(float(np.nanmean(n34[i])), 2) for i in range(n34.shape[0])]
out["nino34_diario_2026"] = {d(2026, 273 + i): v for i, v in enumerate(s)}
n12 = le("n12.ascii")  # idx 300..330, 10S-0, 90W-80W
out["nino12_diario_2026"] = {d(2026, 300 + i): round(float(np.nanmean(n12[i])), 2) for i in range(n12.shape[0])}
lat = -19.875 + 0.25 * np.arange(160)
cel = (0.25 * 111.32) ** 2 * np.cos(np.radians(lat))[:, None] * np.ones((1, 540))
areas = {}
for ano in (2026, 2015, 1997):
    a = le(f"a{ano}.ascii")[0]
    areas[f"{ano}-11-27"] = {f">={t}": round(float(np.nansum(cel[a >= t])) / 1e6, 1) for t in (1.0, 1.5, 2.0, 3.0, 4.0)}
    areas[f"{ano}-11-27"]["max"] = round(float(np.nanmax(a)), 2)
out["areas_mi_km2_pacifico_20S_20N_150E_75W"] = areas
out["brasil_mi_km2"] = 8.51
print(json.dumps(out, ensure_ascii=False, indent=1))
