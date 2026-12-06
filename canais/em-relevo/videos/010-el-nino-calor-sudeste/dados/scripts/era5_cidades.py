"""Anomalias de Tmax (ERA5 via Open-Meteo) por cidade: verões (DJF) de El Niño forte × climatologia 1991-2020; primavera (SON) 2026."""
import json, sys, statistics as st
from collections import defaultdict
NOMES=["São Paulo","Goiânia","Brasília","Belo Horizonte","Cuiabá","Campo Grande","Rio de Janeiro"]
d=json.load(open(sys.argv[1] if len(sys.argv)>1 else "cidades.json"))
FORTES=[1983,1998,2016,2024]          # DJF terminado no ano (dez do ano anterior)
MODER=[1987,1988,1992,2003,2010]
out={}
for nome,c in zip(NOMES,d):
    t=c["daily"]["time"]; x=c["daily"]["temperature_2m_max"]
    seas=defaultdict(list); mon=defaultdict(list)
    for di,v in zip(t,x):
        if v is None: continue
        y,m=int(di[:4]),int(di[5:7])
        mon[(y,m)].append(v)
        if m in (12,1,2): seas[("DJF",y+1 if m==12 else y)].append(v)
        if m in (9,10,11): seas[("SON",y)].append(v)
    def clim(s): return st.mean([st.mean(seas[(s,y)]) for y in range(1991,2021)])
    def hot(s,y,th): return sum(1 for v in seas[(s,y)] if v>=th)
    cdjf,cson=clim("DJF"),clim("SON")
    # limiar = p90 de Tmax DJF 1991-2020
    allv=sorted(v for y in range(1991,2021) for v in seas[("DJF",y)]); p90=allv[int(.9*len(allv))]
    hot_clim=st.mean([hot("DJF",y,p90) for y in range(1991,2021)])
    r={"clim_djf":round(cdjf,2),"clim_son":round(cson,2),"p90_djf":p90,"dias_p90_clim":round(hot_clim,1)}
    r["djf"]={y:{"anom":round(st.mean(seas[("DJF",y)])-cdjf,2),"dias_p90":hot("DJF",y,p90)} for y in range(1982,2026) if seas[("DJF",y)]}
    r["son"]={y:round(st.mean(seas[("SON",y)])-cson,2) for y in range(1981,2027) if seas[("SON",y)]}
    r["djf_fortes_media"]=round(st.mean(r["djf"][y]["anom"] for y in FORTES),2)
    r["djf_fortes_dias"]=round(st.mean(r["djf"][y]["dias_p90"] for y in FORTES),1)
    outros=[y for y in r["djf"] if y not in FORTES+MODER]
    r["djf_outros_media"]=round(st.mean(r["djf"][y]["anom"] for y in outros),2)
    r["djf_outros_dias"]=round(st.mean(r["djf"][y]["dias_p90"] for y in outros),1)
    # meses 2026
    r["mes2026"]={m:round(st.mean(mon[(2026,m)])-st.mean([st.mean(mon[(y,m)]) for y in range(1991,2021)]),2) for m in range(1,13) if mon[(2026,m)]}
    rank=sorted(r["son"].items(),key=lambda kv:-kv[1]); r["son_rank_2026"]=[i+1 for i,(y,_) in enumerate(rank) if y==2026][0]
    r["son_top5"]=rank[:5]
    out[nome]=r
    print(f"{nome:15s} DJF fortes {r['djf_fortes_media']:+.2f} ({r['djf_fortes_dias']} dias≥p90 {p90:.1f}) | outros {r['djf_outros_media']:+.2f} ({r['djf_outros_dias']}) | DJF " + " ".join(f"{y}:{r['djf'][y]['anom']:+.1f}/{r['djf'][y]['dias_p90']}" for y in FORTES)+f" | SON2026 {r['son'][2026]:+.2f} rank {r['son_rank_2026']} top {r['son_top5'][:3]} | 2026 meses {r['mes2026']}")
json.dump(out,open("era5-cidades.json","w"),ensure_ascii=False,indent=1)
