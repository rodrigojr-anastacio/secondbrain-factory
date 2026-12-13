import csv, collections, statistics as st, json
rows=list(csv.DictReader(open("series.csv")))
S=collections.defaultdict(list)
for r in rows: S[(r["job"],r["termo"])].append(int(r["valor"]) if r["valor"] else 0)
def jobinfo(j):
    p=j.split("_"); return p
res=[]
for (job,termo),v in S.items():
    if job.startswith("s_"): continue
    parts=job.split("_"); forma=parts[1]; reg=parts[2]; busca=parts[3]; per=parts[4]
    anchor=termo.lower().endswith("photoshop") or termo.lower().startswith("tutorial photoshop") or "photoshop" in termo.lower()
    n=len(v); k=8 if per=="12m" else 26
    a=st.mean(v[:k]); b=st.mean(v[-k:]); m=st.mean(v)
    res.append(dict(job=job,termo=termo,forma=forma,reg=reg,busca=busca,per=per,media=m,ini=a,fim=b,var=(b/a-1)*100 if a>0.5 else None,ancora=anchor,pico=max(v),idxpico=v.index(max(v)),n=n))
json.dump(res,open("/home/hermes/cache/tmp/res.json","w"))
# normalizar por ancora dentro do job: media/media_ancora
by=collections.defaultdict(dict)
for r in res: by[r["job"]][r["termo"]]=r
out=[]
for job,d in by.items():
    anc=[t for t in d if "photoshop" in t.lower()][0]; am=d[anc]["media"]
    for t,r in d.items():
        r["rel_ancora"]=r["media"]/am if am else None
        out.append(r)
with open("tendencias-ferramentas.csv","w",newline="") as fh:
    w=csv.writer(fh); w.writerow(["job","termo","forma","regiao","busca","periodo","media_indice","rel_ancora_photoshop","ini_indice","fim_indice","var_pct","pico_indice","ancora"])
    for r in sorted(out,key=lambda r:(r["job"],r["termo"])):
        w.writerow([r["job"],r["termo"],r["forma"],r["reg"],r["busca"],r["per"],round(r["media"],1),round(r["rel_ancora"],2) if r["rel_ancora"] is not None else "",round(r["ini"],1),round(r["fim"],1),round(r["var"],0) if r["var"] is not None else "",r["pico"],r["ancora"]])
