import csv, subprocess, os, collections
from PIL import Image, ImageDraw
R = [r for r in csv.DictReader(open("videos.csv")) if r["outlier"]=="1" and int(r["idade_d"])<=365]
sel = []
for lg, n in [("en",16),("es",9),("pt",9),("fr",7),("de",7)]:
    seen = collections.Counter()
    for r in sorted([r for r in R if r["idioma"]==lg], key=lambda r:-int(r["views"])):
        if seen[r["canal_id"]] >= 2: continue
        seen[r["canal_id"]] += 1; sel.append(r)
        if sum(1 for s in sel if s["idioma"]==lg) >= n: break
os.makedirs("thumbs/raw", exist_ok=True)
for r in sel:
    f = f"thumbs/raw/{r['id']}.jpg"
    if not os.path.exists(f) or os.path.getsize(f) < 3000:
        for q in ("maxresdefault","hqdefault"):
            subprocess.run(["curl","-s","--max-time","20","--socks5-hostname","127.0.0.1:40000","-o",f,f"https://i.ytimg.com/vi/{r['id']}/{q}.jpg"])
            if os.path.getsize(f) > 5000: break
rows = []
for m in range(0, len(sel), 12):
    part = sel[m:m+12]; M = Image.new("RGB", (4*400, 3*225), "white")
    for i, r in enumerate(part):
        im = Image.open(f"thumbs/raw/{r['id']}.jpg").convert("RGB").resize((400,225)); d = ImageDraw.Draw(im); d.rectangle([0,0,60,18], fill="black"); d.text((3,3), str(m+i+1), fill="yellow"); M.paste(im, ((i%4)*400, (i//4)*225))
    M.save(f"thumbs/mosaico-{m//12+1}.jpg", quality=72, optimize=True)
    for i, r in enumerate(part): rows.append(dict(n=m+i+1, mosaico=m//12+1, id=r["id"], idioma=r["idioma"], canal=r["canal"], views=r["views"], x_mediana=r["x_mediana"], titulo=r["titulo"], texto_thumb="", palavras_thumb=""))
with open("thumbs.csv","w",newline="") as f: w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows), [os.path.getsize(f"thumbs/mosaico-{i}.jpg")//1024 for i in range(1,len(rows)//12+2) if os.path.exists(f"thumbs/mosaico-{i}.jpg")])
