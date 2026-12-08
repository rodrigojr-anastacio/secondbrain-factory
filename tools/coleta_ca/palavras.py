import sys, csv, re, json, collections
P = sys.argv[1]
NICHO = re.compile(r"(?i)banned|discontinu|danger|deadl|recall|pulled|shelves|toys?\b|candy|candies|snack|cereal|soda|80s|90s|childhood|illegal|dolls?\b|ever sold|never eat|disappear|nostalg|retro|vintage|mascot|fast food|food")
STOP = set("the a an of to in and is for on you with that this it are was be as at by from or your we i my how what why who not they their its have has but all can will do does did into than then so if just out up one more most about there when which were been had".split())
rows = {}
for f in ["videos.csv", "videos-canais-12m.csv"]:
    for r in csv.DictReader(open(P + "/" + f)):
        if r["formato"] == "longo" and r["mediana_canal"] != "": rows[r["id"]] = r
def toks(t):
    w = re.findall(r"[a-z0-9$']+", t.lower().replace("’", "'")); return w
def feats(t):
    w = toks(t); u = {x for x in w if x not in STOP and len(x) > 1 and not x.isdigit() or re.fullmatch(r"\d0s", x)}
    b = {w[i] + " " + w[i+1] for i in range(len(w)-1) if not (w[i] in STOP and w[i+1] in STOP)}
    return u | b
out = []
for corpus, flt in [("todos", lambda r: True), ("titulos_de_nicho", lambda r: NICHO.search(r["titulo"]))]:
    O = [r for r in rows.values() if r["outlier"] == "1" and flt(r)]; C = [r for r in rows.values() if r["outlier"] == "0" and flt(r)]
    fo = collections.Counter(); fc = collections.Counter()
    for r in O: fo.update(feats(r["titulo"]))
    for r in C: fc.update(feats(r["titulo"]))
    for k, n in fo.items():
        if n < 4: continue
        po = n / len(O); pc = (fc[k] + 0.5) / (len(C) + 1)
        out.append(dict(corpus=corpus, termo=k, tipo="bigrama" if " " in k else "palavra", n_outliers=n, pct_outliers=round(po*100, 1), n_comuns=fc[k], pct_comuns=round(fc[k]/len(C)*100, 2), lift=round(po/pc, 2), N_outliers=len(O), N_comuns=len(C)))
out.sort(key=lambda r: (r["corpus"], -r["n_outliers"]))
with open(P + "/palavras.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print(len(out), out[0]["N_outliers"])
for c in ["todos", "titulos_de_nicho"]:
    print(c); [print(" ", r["termo"], r["n_outliers"], r["n_comuns"], r["lift"]) for r in sorted([r for r in out if r["corpus"] == c], key=lambda r: -r["n_outliers"])[:25]]
