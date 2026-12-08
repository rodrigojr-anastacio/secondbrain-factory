import sys, json, csv, re, collections
sys.path.insert(0, "/home/hermes/workspace/fabrica-youtube/tools/coleta_ca"); sys.path.insert(0, "/home/hermes/workspace/fabrica-youtube/tools")
from parse import parse
exec(open("scripts/api.py").read().split("busca = json.load")[0])
H = json.load(open("bruto/home.json"))["rodadas"]; A = json.load(open("bruto/assistidos.json"))
PSI = re.compile(r"(?i)psych|psicol|psiqu|narciss|empath|empát|trauma|anxi|ansi|depress|stoic|estoic|toxic|manipul|attach|apego|introvert|brain|cérebro|cerebro|mind|mente|personality|personalidad|mental|therap|terap|jung|ADHD|TDAH|emotion|emoç|emoci|self|autoestima|relationship|sociopath|psychopath|dark|habit|hábito|lonel|solid|soledad")
ids = {it["id"] for r in H for it in r["items"] if it["title"]} | {it["id"] for a in A.values() for it in a["related"] if it["title"]}
V = json.load(open("bruto/api-videos.json")); V.update(vids([i for i in ids if i not in V])); json.dump(V, open("bruto/api-videos.json","w"), ensure_ascii=False)
rows = []; L = ["# Home do YouTube (perfil novo `youtube-psico`, sem login, en-US via WARP) e relacionados\n", "Rodada 1 = home fria (veio vazia: só menu). As rodadas 2 e 3 vieram depois dos 10 vídeos assistidos (rodada 3 logo após a 2, com mais rolagem) (mute, ~75 s cada). 'Sponsored' e cartões vazios descartados. Psicologia = regex de termos no título (`PSI` em scripts/home.py).\n"]
def add(src, its):
    for it in its:
        if any("Sponsored" in l for l in it["lines"]) or not it["title"]: continue
        if any(r["origem"]==src and r["id"]==it["id"] for r in rows): continue
        p = parse(it); a = V.get(it["id"], {})
        rows.append(dict(origem=src, id=it["id"], titulo=it["title"], canal=a.get("canal") or p["canal"], views=a.get("views", p["views"]), dur_s=a.get("dur_s",""), short=int(it["short"]), psicologia=int(bool(PSI.search(it["title"])))))
for i, r in enumerate(H, 1):
    n0 = len(rows); add("home-r%d" % i, r["items"]); its = rows[n0:]
    L.append("## Rodada %d (%s): %d itens, %d de psicologia (%.0f%%), %d shorts" % (i, r["ts"], len(its), sum(x["psicologia"] for x in its), 100*sum(x["psicologia"] for x in its)/max(len(its),1), sum(x["short"] for x in its)))
    if not its: L.append("Home vazia (texto: `%s`)" % r["texto"][:150].replace("\n"," "))
    cc = collections.Counter(x["canal"] for x in its if x["canal"] and x["psicologia"]); L.append("Canais de psicologia recorrentes: " + ", ".join("%s (%d)" % kv for kv in cc.most_common(10)) + "\n")
    for x in [x for x in its if x["psicologia"]][:25]: L.append("- %s · %s · %s" % (x["titulo"], x["canal"], "{:,.0f}".format(x["views"]) if x["views"] else "?"))
    L.append("")
for vid, a in A.items(): add("rel:"+vid, a["related"])
rel = [r for r in rows if r["origem"].startswith("rel")]
L.append("## Relacionados dos %d vídeos assistidos: %d itens únicos, %d de psicologia" % (len(A), len({r["id"] for r in rel}), len({r["id"] for r in rel if r["psicologia"]})))
cc = collections.Counter(r["canal"] for r in rel if r["canal"]); L.append("Canais mais recorrentes nos relacionados: " + ", ".join("%s (%d)" % kv for kv in cc.most_common(15)) + "\n")
L.append("## Assistidos (tocou_s = segundos de reprodução confirmados)\n")
for v, a in A.items(): L.append("- %s · %s · tocou %ds · %d relacionados" % (v, a["titulo"].replace(" - YouTube",""), max(a["tocou_s"],0), len(a["related"])))
open("home-rodadas.md","w").write("\n".join(L)+"\n")
with open("home-rodadas.csv","w",newline="") as f: w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows)); print("\n".join(L[:16])[:1800])
