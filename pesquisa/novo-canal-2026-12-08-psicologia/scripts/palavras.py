import csv, re, collections
R = [r for r in csv.DictReader(open("videos.csv")) if r["formato"]=="longo" and r["mediana_canal_12m"]!="" and int(r["idade_d"])<=365]
STOP = {"en":"the a an of to in and is for on you with that this it are was be as at by from or your we i my how what why who not they their its have has but all can will do does did into than then so if just out up one more most about there when which were been had these those them he she his her our us no".split(),
"es":"el la los las un una unos unas de del y en que es por para con se su sus al lo como más pero no si te tu mi me le les este esta esto estos estas ese esa o a ya muy sin sobre cuando qué cómo por qué quien entre hay son ser".split(),
"pt":"o a os as um uma uns umas de do da dos das e em que é por para com se seu sua seus suas ao como mais mas não te você teu meu me este esta isso esse essa ou já muito sem sobre quando qual quem entre há são ser no na nos nas".split(),
"fr":"le la les un une des de du et en que est pour par avec se son sa ses au aux comme plus mais ne pas te tu ton ma me ce cette ces ou déjà très sans sur quand qui quoi entre il elle ils elles nous vous je dans qu".split(),
"de":"der die das ein eine einen einem einer und in ist für auf mit zu den dem des von sie er es wir ihr ich du nicht wie was warum wer als auch aber oder wenn nur noch sich zum zur im am an bei nach so dass sind wird".split()}
def feats(t, lg):
    w = re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)?", t.lower()); s = set(STOP.get(lg, []))
    u = {x for x in w if x not in s and len(x) > 2}
    b = {w[i]+" "+w[i+1] for i in range(len(w)-1) if not (w[i] in s and w[i+1] in s)}
    return u | b
out = []
for lg in ["todos","en","es","pt","fr","de","ru","ar"]:
    rs = [r for r in R if lg=="todos" or r["idioma"]==lg]
    O = [r for r in rs if r["outlier"]=="1"]; Cc = [r for r in rs if r["outlier"]=="0"]
    if len(O) < 8: continue
    fo = collections.Counter(); fc = collections.Counter()
    for r in O: fo.update(feats(r["titulo"], "en" if lg in ("todos","ru","ar") else lg))
    for r in Cc: fc.update(feats(r["titulo"], "en" if lg in ("todos","ru","ar") else lg))
    mn = 4 if lg=="todos" else 3
    for k, n in fo.items():
        if n < mn: continue
        po = n/len(O); pc = (fc[k]+0.5)/(len(Cc)+1)
        out.append(dict(idioma=lg, termo=k, tipo="bigrama" if " " in k else "palavra", n_outliers=n, pct_outliers=round(po*100,1), n_comuns=fc[k], pct_comuns=round(fc[k]/len(Cc)*100,2), lift=round(po/pc,2), N_outliers=len(O), N_comuns=len(Cc)))
out.sort(key=lambda r: (r["idioma"], -r["n_outliers"]))
with open("palavras.csv","w",newline="") as f: w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print(collections.Counter(r["idioma"] for r in out), {r["idioma"]:(r["N_outliers"],r["N_comuns"]) for r in out})
