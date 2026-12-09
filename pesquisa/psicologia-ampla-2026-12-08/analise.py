import csv,json,re,statistics as st,collections,datetime as dt
from familias import fam, FAM
D=dt.date(2026,12,8)
V=list(csv.DictReader(open("videos.csv")))
C={c["canal"]:c for c in csv.DictReader(open("canais.csv"))}
W=list(csv.DictReader(open("videos-canais-12m.csv")))
def f(x):
    try: return float(x)
    except: return None
for v in V+W:
    v["fam"]=fam(v["titulo"]); v["views"]=int(float(v["views"] or 0)); v["d"]=(D-dt.date.fromisoformat(v["publicado"])).days if v["publicado"] else 9999
nomes=[n for n,_ in FAM]+["outros/fora do nicho"]
print("## A) videos.csv: longos <=400d por família")
print("fam | n | canais | med views | VPH>500 | outl(c/med) | top")
for n in nomes:
    g=[v for v in V if v["fam"]==n and v["formato"]=="longo" and v["d"]<=400]
    if not g: continue
    com=[v for v in g if v["mediana_canal"]]; o=sum(v["outlier"]=="1" for v in com)
    print(f"{n} | {len(g)} | {len(set(v['canal'] for v in g))} | {int(st.median([v['views'] for v in g])):,} | {sum(v['vph_gt_500']=='1' for v in g)} | {o}/{len(com)}")
print("\n## B) canais 12m (40 canais selecionados), longos: % >=3x mediana por família")
for n in nomes:
    g=[v for v in W if v["fam"]==n and v["formato"]=="longo" and v["x_mediana"]]
    if len(g)<5: continue
    xs=[f(v["x_mediana"]) for v in g]
    print(f"{n} | n={len(g)} | canais={len(set(v['canal'] for v in g))} | med x={st.median(xs):.2f} | %>=3x={100*sum(x>=3 for x in xs)/len(xs):.0f}% | VPH>500 {sum(v['vph_gt_500']=='1' for v in g)}")
print("\n## C) top 12 por família (videos.csv, longo, <=400d, por VPH)")
for n in nomes:
    g=sorted([v for v in V if v["fam"]==n and v["formato"]=="longo" and v["d"]<=400],key=lambda v:-f(v["vph"]))[:12]
    print(f"\n### {n}")
    for v in g: print(f"{v['id']} | {v['titulo'][:80]} | {v['canal']} | {v['views']:,} | {v['d']}d | {int(v['dur_s'])//60}min | x{v['x_mediana']} | {v['origem']}")
print("\n## D) canais 12m: pequenos/novos (criado>=2024-06 ou <300k) — outliers")
for c,r in C.items():
    if r["criado"]>="2024-06" or int(r["inscritos"])<300000:
        print(c,r["inscritos"],r["criado"],"med",r["mediana_ult30"],"pct3x",r["pct_acima3x"],"max",r["max_12m"])
        g=sorted([v for v in W if v["canal"]==c and v["formato"]=="longo" and f(v["x_mediana"] or 0)>=3],key=lambda v:-v["views"])[:4]
        for v in g: print("   ",v["id"],v["titulo"][:75],f"{v['views']:,}",v["d"],"d x"+v["x_mediana"],v["fam"])
print("\n## E) autocomplete por família")
A=json.load(open("autocomplete.json")); s=set()
for k,vs in A.items():
    for x in (vs if isinstance(vs,list) else vs.get("sugestoes",[])): s.add(x if isinstance(x,str) else str(x))
print(collections.Counter(fam(x) for x in s).most_common())
print("\n## F) lift (titulos_de_nicho, n_out>=8, lift>=1.4)")
P=[p for p in csv.DictReader(open("palavras.csv")) if p["corpus"]=="titulos_de_nicho" and int(p["n_outliers"])>=8 and float(p["lift"])>=1.4]
for p in sorted(P,key=lambda p:-float(p["lift"]))[:45]: print(p["termo"],p["n_outliers"],p["pct_outliers"],p["pct_comuns"],p["lift"])
