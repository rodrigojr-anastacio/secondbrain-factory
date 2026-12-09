"""Em Relevo 011: as duas réguas, por dia, com o NOAA OISST v2.1 (anomalia diária 0,25°, base 1991-2020, PSL THREDDS).
Tradicional = média da caixa Niño 3.4 (5S-5N, 170W-120W). Trópicos = média 20S-20N, todas as longitudes (passo 1°, peso cos(lat)).
Relativa (nossa) = tradicional − trópicos (a ideia do RONI da NOAA/CPC, sem o reescalonamento oficial).
Uso: python3 reguas_011.py ~/cache/tmp/el011 > dados/reguas-011.json"""
import re, sys, json, datetime as dt
import numpy as np
D = sys.argv[1]
def le(nome):
    t = open(f"{D}/{nome}").read()
    nt, nla, nlo = map(int, re.search(r"anom\[time = (\d+)\]\[lat = (\d+)\]\[lon = (\d+)\]", t).groups())
    vals = []
    for ln in t.split("anom.anom")[1].splitlines()[1:]:
        m = re.match(r"^\[(\d+)\]\[(\d+)\], (.*)$", ln)
        if m: vals.append([float(x) for x in m.group(3).split(",")])
        elif vals and not ln.strip(): break
    a = np.array(vals, dtype=np.float64).reshape(nt, nla, nlo); a[np.abs(a) > 100] = np.nan
    return a
lat_tr = -19.875 + 1.0 * np.arange(40)   # índices 280..439 passo 4 -> -19.875 .. 19.125
w = np.cos(np.radians(lat_tr))[:, None] * np.ones((1, 360))
def serie(n34f, trf, ano, idx0):
    n, tr = le(n34f), le(trf)
    out = {}
    for i in range(n.shape[0]):
        a = tr[i]; m = ~np.isnan(a)
        trop = float(np.nansum(a[m] * w[m]) / np.sum(w[m]))
        tra = float(np.nanmean(n[i]))
        day = (dt.date(ano, 1, 1) + dt.timedelta(days=idx0 + i)).isoformat()
        out[day] = {"trad": round(tra, 2), "tropicos": round(trop, 2), "rel": round(tra - trop, 2)}
    return out
R = {"fonte": __doc__.strip().splitlines()[0], "calculado": dt.date.today().isoformat(), "eventos": {}}
R["eventos"]["2026"] = serie("n34_2026.ascii", "tr_2026.ascii", 2026, 273)
for y in (1982, 1997, 2015, 2023):
    s = serie(f"n34_{y}.ascii", f"tr_{y}.ascii", y, 273); s.update(serie(f"n34_{y+1}jf.ascii", f"tr_{y+1}jf.ascii", y + 1, 0))
    R["eventos"][str(y)] = s
res = {}
for k, s in R["eventos"].items():
    dt_ = max(s, key=lambda d: s[d]["trad"]); dr = max(s, key=lambda d: s[d]["rel"])
    res[k] = {"pico_trad": [dt_, s[dt_]["trad"]], "pico_rel": [dr, s[dr]["rel"]], "tropicos_no_pico_trad": s[dt_]["tropicos"],
              "tropicos_media_janela": round(float(np.mean([v["tropicos"] for v in s.values()])), 2), "ultimo": [list(s)[-1], s[list(s)[-1]]]}
R["resumo"] = res
print(json.dumps(R, ensure_ascii=False, indent=1))
