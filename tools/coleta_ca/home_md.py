import sys, json, csv, re, collections
sys.path.insert(0, "/home/hermes/workspace/fabrica-youtube/tools/coleta_ca")
from parse import parse
P = sys.argv[1]
NICHO = re.compile(r"(?i)banned|discontinu|danger|deadl|recall|pulled|shelves|toys?\b|candy|candies|snack|cereal|soda|80s|90s|childhood|illegal|dolls?\b|ever sold|never eat|disappear|nostalg|retro|vintage|mascot|fast food|food")
V = json.load(open(P+"/bruto/api-videos.json")); h = json.load(open(P+"/bruto/home.json"))["rodadas"]
asst = json.load(open(P+"/bruto/assistidos.json"))
L = ["# Home do YouTube (perfil novo, sem login, en-US via WARP): rodadas\n",
     "Rodada 1 = home fria (perfil sem histórico). Rodadas 2 e 3 vieram depois de 6 e 11 vídeos do nicho assistidos (mute, ~70 s cada, relacionados coletados). Anúncios ('Sponsored') e cartões vazios (lazy-load) foram descartados.\n"]
rows = []
for i, r in enumerate(h, 1):
    its = []
    for it in r["items"]:
        if any("Sponsored" in l for l in it["lines"]) or not it["title"]: continue
        p = parse(it); a = V.get(it["id"], {})
        its.append(dict(rodada=i, id=it["id"], titulo=it["title"], canal=a.get("canal") or p["canal"], views=a.get("views", p["views"]), idade=p["idade_h"], short=p["short"], nicho=bool(NICHO.search(it["title"]))))
    rows += its
    nn = [x for x in its if x["nicho"]]
    L.append("## Rodada %d (%s): %d itens válidos, %d com termos do nicho (%.0f%%), %d shorts\n" % (i, r["ts"], len(its), len(nn), 100*len(nn)/max(len(its), 1), sum(x["short"] for x in its)))
    if not its: L.append("Home vazia: texto da página: `%s`\n" % r["texto"][:200].replace("\n", " "))
    cc = collections.Counter(x["canal"] for x in its if x["canal"])
    L.append("Canais mais recorrentes: " + ", ".join("%s (%d)" % kv for kv in cc.most_common(10)) + "\n")
    L.append("Itens de nicho (título · canal · views):\n")
    for x in nn[:40]: L.append("- %s · %s · %s" % (x["titulo"], x["canal"], "{:,.0f}".format(x["views"]) if x["views"] else "?"))
    L.append("")
with open(P+"/home-rodadas.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["rodada", "id", "titulo", "canal", "views", "idade", "short", "nicho"]); w.writeheader(); w.writerows(rows)
L.append("## Vídeos assistidos (tocou_s = segundos de reprodução confirmados; 0 = anúncio/pré-roll ou autoplay bloqueado)\n")
for vid, x in asst.items(): L.append("- %s · %s · tocou %ds · %d relacionados" % (vid, x["titulo"].replace(" - YouTube", ""), max(x["tocou_s"], 0), len(x["related"])))
open(P+"/home-rodadas.md", "w").write("\n".join(L)+"\n")
print(len(rows), [sum(1 for x in rows if x["rodada"]==i) for i in (1,2,3)])
