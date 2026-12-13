import json, glob, os, csv, statistics as st, urllib.parse
R="raw"; out=[]; rel=[]; resumo=[]
def pj(t):
    return json.loads(t[t.index("\n")+1:] if t.startswith(")]}'") else t)
for f in sorted(glob.glob(R+"/*.json")):
    d=json.load(open(f)); jid=d["id"]
    q=urllib.parse.parse_qs(urllib.parse.urlparse(d["url"]).query)
    terms=q["q"][0].split(","); geo=q.get("geo",[""])[0]; gp=q.get("gprop",[""])[0] or "web"
    n=len(terms)
    for r in d["respostas"]:
        if r["status"]!=200 or not r["texto"]: continue
        try: j=pj(r["texto"])
        except Exception: continue
        if r["url"]=="multiline":
            tl=j["default"]["timelineData"]
            for p in tl:
                for i,v in enumerate(p["value"]): out.append([jid,terms[i],geo or "WW",gp,p["formattedAxisTime"],v])
        elif r["url"]=="relatedsearches":
            for ri,rl in enumerate(j["default"]["rankedList"]):
                for k in rl["rankedKeyword"]:
                    if "query" in k:
                        rel.append([jid,terms[0],geo or "WW",gp,["principais","em_ascensao"][ri],k["query"],k["formattedValue"]])
                    elif "topic" in k:
                        rel.append([jid,terms[0],geo or "WW",gp,["assuntos_principais","assuntos_em_ascensao"][ri],k["topic"]["title"]+" ("+k["topic"].get("type","")+")",k["formattedValue"]])
with open("series.csv","w",newline="") as fh:
    w=csv.writer(fh); w.writerow(["job","termo","regiao","busca","periodo_semana","valor"]); w.writerows(out)
with open("relacionadas-bruto.csv","w",newline="") as fh:
    w=csv.writer(fh); w.writerow(["job","termo","regiao","busca","tipo","consulta_ou_assunto","valor_ou_aumento"]); w.writerows(rel)
print(len(out),len(rel))
