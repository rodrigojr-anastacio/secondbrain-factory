import sys, json, csv, re, datetime as dt, collections
P = sys.argv[1]
now = dt.datetime.now(dt.timezone.utc)
V = json.load(open(P+"/bruto/api-videos.json")); CV = json.load(open(P+"/bruto/api-canais-videos.json")); C = json.load(open(P+"/bruto/canais.json"))
raw = json.load(open(P+"/bruto/videos-raw.json"))
med = {c["canal_id"]: c["mediana_ult30"] for c in C}
def h(p): return max((now - dt.datetime.fromisoformat(p.replace("Z","+00:00"))).total_seconds()/3600, 1)
def idade(p):
    d = h(p)/24
    return "%dd" % d if d < 60 else ("%.1fm" % (d/30.4) if d < 730 else "%.1fa" % (d/365))
orig = {}; termos = {}
for r in raw:
    orig.setdefault(r["id"], set()).add(r["origem"]); termos.setdefault(r["id"], r["termo"])
for c, vv in CV.items():
    for i in vv: orig.setdefault(i, set()).add("aba-canal"); termos.setdefault(i, "aba do canal")
allv = dict(V)
for vv in CV.values(): allv.update(vv)
def linha(v):
    vph = v["views"]/h(v["publicado"]); m = med.get(v["canal_id"]); lf = v["dur_s"] > 180
    return dict(id=v["id"], titulo=v["titulo"], canal=v["canal"], views=v["views"], idade=idade(v["publicado"]), publicado=v["publicado"][:10], dur_s=v["dur_s"], formato="longo" if lf else "short/curto",
        vph=round(vph, 1), vph_gt_500=int(vph > 500), mediana_canal=m if m is not None else "", x_mediana=round(v["views"]/m, 2) if m and lf else "",
        outlier=int(bool(m and lf and v["views"] >= 3*m)), origem="+".join(sorted(orig[v["id"]])), termo=termos[v["id"]], palavras_titulo=len(re.findall(r"\w+", v["titulo"])))
def grava(nome, ids):
    rows = [linha(allv[i]) for i in ids if i in allv]
    rows.sort(key=lambda r: -r["views"])
    with open(P+"/"+nome, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    return rows
r1 = grava("videos.csv", [i for i in V if i in orig])
# 12 meses por canal
ids12 = [i for vv in CV.values() for i, v in vv.items() if h(v["publicado"]) <= 8760]
r2 = grava("videos-canais-12m.csv", ids12)
print(len(r1), len(r2), sum(r["outlier"] for r in r1), sum(r["outlier"] for r in r2), sum(r["vph_gt_500"] for r in r1))
with open(P+"/canais.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(C[0])); w.writeheader(); w.writerows(sorted(C, key=lambda c: -c["aparicoes_nicho"]))
json.dump(sorted({r["id"] for r in r1+r2 if r["outlier"]}), open(P+"/bruto/outlier-ids.json", "w"))
