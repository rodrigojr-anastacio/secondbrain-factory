"""Anomalia de Tmax (NOAA CPC Global Unified, 0,5°) num período × climatologia diária 1991-2020 (PSL THREDDS/OPeNDAP)."""
import subprocess, sys, json, re, numpy as np
ini, fim, nome = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; ANO = sys.argv[4] if len(sys.argv) > 4 else "2026"   # dia do ano 0-index (2026: 1/set=243, 30/nov=333)
LA, LB, OA, OB = 196, 234, 594, 646    # ~-8,25..-27,25 ; 297..322,75 (lon 0-360)
def get(url):
    t = subprocess.run(["curl", "-sg", "--max-time", "300", url], capture_output=True, text=True).stdout
    body = t.split("tmax.tmax", 1)[1] if "tmax.tmax" in t else t.split("---------------------------------------------",1)[1]
    rows = [l for l in body.splitlines() if l.startswith("[")]
    vals = [[float(x) for x in l.split(",")[1:]] for l in rows]
    vals = [v for v in vals if len(v) == OB-OA+1]
    return t, np.array(vals)
base = "https://psl.noaa.gov/thredds/dodsC/Datasets/cpc_global_temp/"
sl = f"[{LA}:1:{LB}][{OA}:1:{OB}]"
t1, a = get(base + f"tmax.{ANO}.nc.ascii?tmax[{ini}:1:{fim}]{sl}")
t2, c = get(base + f"tmax.day.ltm.1991-2020.nc.ascii?tmax[{ini}:1:{fim}]{sl}")
ny, nx = LB-LA+1, OB-OA+1
a = a.reshape(-1, ny, nx); c = c.reshape(-1, ny, nx)
a[a < -900] = np.nan; c[c < -900] = np.nan
an = np.nanmean(a, 0) - np.nanmean(c, 0)
lat = 89.75 - 0.5*np.arange(LA, LB+1); lon = 0.25 + 0.5*np.arange(OA, OB+1) - 360
np.savez(f"cpc/{nome}.npz", anom=an, lat=lat, lon=lon)
def pt(la, lo):
    i = int(round((89.75-la)/0.5)) - LA; j = int(round((lo+360-0.25)/0.5)) - OA
    return round(float(an[i, j]), 2)
cid = {"São Paulo": (-23.5, -46.6), "Cuiabá": (-15.6, -56.1), "Goiânia": (-16.7, -49.25), "Brasília": (-15.8, -47.9), "Campo Grande": (-20.5, -54.6), "Belo Horizonte": (-19.9, -43.9), "Rio": (-22.9, -43.2), "Palmas": (-10.2, -48.3)}
r = {k: pt(*v) for k, v in cid.items()}
print(nome, a.shape, json.dumps(r, ensure_ascii=False))
json.dump({"periodo_doy": [ini, fim], "fonte": "NOAA CPC Global Unified Temperature (PSL), Tmax, anomalia x 1991-2020", "cidades": r}, open(f"cpc/{nome}.json", "w"), ensure_ascii=False)
