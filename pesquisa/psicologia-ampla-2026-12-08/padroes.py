import csv,re,statistics as st,datetime as dt
D=dt.date(2026,12,8)
V=list(csv.DictReader(open("videos.csv"))); W=list(csv.DictReader(open("videos-canais-12m.csv")))
P=[("psychology of (people who)?",r"^(the )?psychology of|psychology of people who"),("people who",r"people who"),
("why you/why some people/why your",r"^why (you|some|your|sensitive|smart|people)"),("signs (you|of|someone)",r"\bsigns\b"),
("every/all X explained",r"\b(every|all \d+)\b.*explained|explained.*\bevery\b"),("– carl jung (sufixo)",r"[-–—|] ?carl jung"),
("fall asleep/sleep",r"fall asleep|while you sleep|sleep to"),("N número na frente",r"^\d+ "),("dark",r"\bdark\b"),("the only N minutes",r"only \d+ minutes")]
def f(x):
    try: return float(x)
    except: return None
for nome,r in P:
    g=[v for v in V if v["formato"]=="longo" and re.search(r,v["titulo"].lower()) and v["publicado"] and (D-dt.date.fromisoformat(v["publicado"])).days<=400]
    w=[v for v in W if v["formato"]=="longo" and re.search(r,v["titulo"].lower()) and v["x_mediana"]]
    xs=[f(v["x_mediana"]) for v in w]
    print(f"{nome} | coleta<=400d n={len(g)} canais={len(set(v['canal'] for v in g))} med={int(st.median([int(v['views']) for v in g])) if g else 0:,} vph500={sum(v['vph_gt_500']=='1' for v in g)} | 12m n={len(w)} canais={len(set(v['canal'] for v in w))} medx={st.median(xs) if xs else 0:.2f} %3x={100*sum(x>=3 for x in xs)/len(xs) if xs else 0:.0f}%")
print("\n## 'psychology of / people who / why' top (coleta + 12m, <=400d)")
seen=set();rows=[]
for v in V+W:
    t=v["titulo"].lower()
    if v["formato"]=="longo" and re.search(r"psychology of|people who|^why (you|some|your|sensitive|smart|people)",t) and v["id"] not in seen and v["publicado"] and (D-dt.date.fromisoformat(v["publicado"])).days<=400:
        seen.add(v["id"]); rows.append(v)
for v in sorted(rows,key=lambda v:-int(v["views"]))[:45]:
    print(v["id"],"|",v["titulo"][:85],"|",v["canal"],"|",f"{int(v['views']):,}","|",v["publicado"],"|",int(v["dur_s"])//60,"min | x",v["x_mediana"],"|",v["origem"])
