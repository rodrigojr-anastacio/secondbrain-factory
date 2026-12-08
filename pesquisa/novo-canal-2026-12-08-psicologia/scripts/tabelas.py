import json, csv, re, collections, datetime as dt, statistics as st
now = dt.datetime.now(dt.timezone.utc)
def hrs(p): return max((now - dt.datetime.fromisoformat(p.replace("Z","+00:00"))).total_seconds()/3600, 1)
busca = json.load(open("bruto/busca.json")); V = json.load(open("bruto/api-videos.json")); CV = json.load(open("bruto/api-canais-videos.json")); C = json.load(open("bruto/canais.json"))
cmap = {c["canal_id"]: c for c in C}
pares = collections.defaultdict(set); pos = {}
for k, x in busca.items():
    sub, lg = k.split("|")
    for n, it in enumerate(x["items"]): pares[it["id"]].add((sub, lg)); pos[(it["id"], sub, lg)] = n+1
allv = dict(V)
for vv in CV.values(): allv.update(vv)
rows = []
for i, v in allv.items():
    if i not in pares and not (v["canal_id"] in cmap and hrs(v["publicado"]) <= 8760): continue
    c = cmap.get(v["canal_id"]); h = hrs(v["publicado"]); vph = v["views"]/h; lf = v["dur_s"] > 180
    med = c["mediana_12m"] if c else ""
    pr = sorted(pares.get(i, [])); 
    rows.append(dict(id=i, titulo=v["titulo"], canal=v["canal"], canal_id=v["canal_id"], idioma=(c["idioma_busca"] if c else (pr[0][1] if pr else "")), subnichos="|".join(sorted({s for s,_ in pr})), views=v["views"], publicado=v["publicado"][:10], idade_d=int(h/24), dur_s=v["dur_s"], formato="longo" if lf else "curto",
        vph=round(vph,1), vph_gt_500=int(vph>500), mediana_canal_12m=med, x_mediana=round(v["views"]/med,2) if med and lf else "", outlier=int(bool(med and lf and v["views"]>=3*med)), na_busca=int(i in pares), inscritos_canal=c["inscritos"] if c else "", idade_canal_meses=c["idade_meses"] if c else "", palavras_titulo=len(re.findall(r"\w+", v["titulo"])), termos_busca="|".join("%s/%s#%d"%(s,l,pos[(i,s,l)]) for s,l in pr)))
rows.sort(key=lambda r: -r["views"])
def w(n, rs):
    with open(n, "w", newline="") as f: x = csv.DictWriter(f, fieldnames=list(rs[0])); x.writeheader(); x.writerows(rs)
w("videos.csv", rows)
# canais com flags
for c in C:
    c["pequeno_novo_com_outlier"] = int(c["inscritos"] < 50000 and c["idade_meses"] <= 18 and c["n_outliers"] >= 1)
w("canais.csv", sorted(C, key=lambda c: -c["mediana_12m"]))
# subnichos: oferta x demanda por idioma (só vídeos longos achados na busca, últimos 12m)
sn = []
for k, x in busca.items():
    sub, lg = k.split("|"); L = [allv[it["id"]] for it in x["items"] if it["id"] in allv and not it["short"] and allv[it["id"]]["dur_s"] > 180]
    if not L: sn.append(dict(subnicho=sub, idioma=lg, termo=x["q"], n_longos=0)); continue
    vs = [v["views"] for v in L]; vp = [v["views"]/hrs(v["publicado"]) for v in L]
    ch = collections.Counter(v["canal_id"] for v in L)
    ids = {v["id"] for v in L}; rr = [r for r in rows if r["id"] in ids]
    sn.append(dict(subnicho=sub, idioma=lg, termo=x["q"], n_longos=len(L), mediana_views_top=int(st.median(vs)), media_views=int(sum(vs)/len(vs)), max_views=max(vs), n_gt_100k=sum(v>100000 for v in vs), n_vph_gt_500=sum(p>500 for p in vp), mediana_vph=round(st.median(vp),1),
        canais_distintos=len(ch), canal_dominante_pct=round(max(ch.values())/len(L),2), n_outliers=sum(r["outlier"] for r in rr), canais_pequenos_novos=len({r["canal_id"] for r in rr if r["canal_id"] in cmap and cmap[r["canal_id"]]["pequeno_novo_com_outlier"]}),
        mediana_idade_canal_meses=st.median([cmap[v["canal_id"]]["idade_meses"] for v in L if v["canal_id"] in cmap] or [0])))
w("subnichos.csv", sn)
json.dump(sorted({r["id"] for r in rows if r["outlier"]}), open("bruto/outlier-ids.json","w"))
print(len(rows), sum(r["outlier"] for r in rows), sum(r["vph_gt_500"] for r in rows), len(C), sum(c["pequeno_novo_com_outlier"] for c in C))
