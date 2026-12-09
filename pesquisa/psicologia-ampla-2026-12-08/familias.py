"""Família de subnicho por regex no título (primeira que casa); tabela família × origem e home por rodada."""
import csv, json, re, statistics as st, collections, sys
FAM=[("jung/sombra/filosofia",r"jung|shadow|archetype|nietzsche|dostoevsk|marcus aurelius|stoic|epictet|seneca|schopenhauer|carl "),
("desapego/paz/solitude",r"let go|letting go|detach|inner peace|solitude|being alone|alone|peace|move on|lonel|isolation|silence"),
("sensível/empata/introvertido",r"highly sensitive|\bhsp\b|empath|introvert|sensitive"),
("narcisista/sociopata/trauma",r"narciss|sociopath|psychopath|toxic|trauma|abus|borderline|gaslight|cluster b|machiavel"),
("dark psychology/manipulação",r"dark psych|manipulat|mind game|persuas|influence|control you|charisma|power|dark"),
("linguagem corporal/atração",r"body language|attract|dating|flirt|\blove\b|relationship|crush|ex\b|breakup|men |women |boyfriend|girlfriend"),
("viés/experimentos/fatos",r"bias|experiment|psychology fact|facts|study|studies|stanford|milgram|illusion|heuristic|science of"),
("apego/infância/família",r"attachment|childhood|parent|mother|father|inner child|family|kid"),
("ansiedade/overthinking/mente",r"anxiety|overthink|ruminat|nervous system|stress|burnout|depress|panic|adhd|mental health|therapy|therapist|emotion"),
("hábitos/dopamina/cérebro/confiança",r"dopamine|habit|brain|memory|focus|procrastin|self.?sabotage|confidence|self.?esteem|discipline|motivation|mindset|productiv|sleep"),
("criminologia/mentira",r"criminal|serial|fbi|\blie\b|\blies\b|lying|liar|detective|interrogat|murder|profiler"),
("tipos/'every X explained'",r"explained|personality|mbti|enneagram|zodiac|types|signs")]
def fam(t):
    t=t.lower()
    for n,r in FAM:
        if re.search(r,t): return n
    return "outros/fora do nicho"
V=list(csv.DictReader(open("videos.csv")))
for v in V:
    v["fam"]=fam(v["titulo"]); v["views"]=int(float(v["views"] or 0))
nomes=[n for n,_ in FAM]+["outros/fora do nicho"]
L=["# Famílias de subnicho (regex no título; classificação grosseira, não OCR nem leitura)\n","Vídeos únicos por família: na busca (origem contém `busca`), nos relacionados (`relacionado`), na home R2–R4, mediana de views (todos os vídeos longos da família) e % outlier (≥ 3× a mediana do canal; só onde há mediana).\n",
"| família | busca | relacionados | home R2–R4 | longos | mediana views | % outlier |","|---|---|---|---|---|---|---|"]
for n in nomes:
    g=[v for v in V if v["fam"]==n]; lg=[v for v in g if v["formato"]=="longo"]
    b=sum("busca" in v["origem"] for v in g); r=sum("relacionado" in v["origem"] for v in g); h=sum("home" in v["origem"] for v in g)
    com=[v for v in lg if v["mediana_canal"]]; o=sum(v["outlier"]=="1" for v in com)
    L.append(f"| {n} | {b} | {r} | {h} | {len(lg)} | {int(st.median([v['views'] for v in lg])) if lg else 0:,} | {100*o/len(com):.0f}% ({o}/{len(com)}) |" if com else f"| {n} | {b} | {r} | {h} | {len(lg)} | {int(st.median([v['views'] for v in lg])) if lg else 0:,} | n/d |")
L.append("\n## Home por rodada: famílias empurradas (vídeos únicos por rodada) e canais mais frequentes\n")
H=json.load(open("bruto/home.json"))["rodadas"]
for i,rd in enumerate(H,1):
    its=rd["items"]; seen={}
    for it in its: seen.setdefault(it.get("id"),it)
    its=list(seen.values())
    c=collections.Counter(fam(it.get("title") or it.get("titulo") or "") for it in its)
    ch=collections.Counter((it["lines"][2] if len(it.get("lines",[]))>2 else "?") for it in its)
    L.append(f"**R{i}** ({rd['assistidos_ate_aqui']} assistidos; {len(its)} vídeos únicos): "+"; ".join(f"{k} {v}" for k,v in c.most_common())+"\n")
    L.append("Canais: "+", ".join(f"{k} ({v})" for k,v in ch.most_common(12))+"\n")
open("familias.md","w").write("\n".join(L)); print("\n".join(L))
