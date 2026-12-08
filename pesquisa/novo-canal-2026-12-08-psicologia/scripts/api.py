import sys, json, re, os, collections, datetime as dt, statistics as st, csv
sys.path.insert(0, "/home/hermes/workspace/fabrica-youtube/tools")
from report import creds_for
from googleapiclient.discovery import build
yt = build("youtube", "v3", credentials=creds_for("lugares-guerra-en"))
now = dt.datetime.now(dt.timezone.utc)
def dur(iso):
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "P"); d, h, mi, s = (int(x) if x else 0 for x in m.groups()); return d*86400+h*3600+mi*60+s
def hrs(p): return max((now - dt.datetime.fromisoformat(p.replace("Z","+00:00"))).total_seconds()/3600, 1)
def vids(ids):
    out = {}; ids = list(ids)
    for i in range(0, len(ids), 50):
        for v in yt.videos().list(part="snippet,statistics,contentDetails", id=",".join(ids[i:i+50])).execute()["items"]:
            s = v["snippet"]; out[v["id"]] = dict(id=v["id"], titulo=s["title"], canal=s["channelTitle"], canal_id=s["channelId"], publicado=s["publishedAt"], views=int(v["statistics"].get("viewCount",0)), dur_s=dur(v["contentDetails"].get("duration")), lang=s.get("defaultAudioLanguage") or s.get("defaultLanguage") or "")
    return out
busca = json.load(open("bruto/busca.json")); L = {}; origem = collections.defaultdict(set)
for k, x in busca.items():
    sub, lg = k.split("|")
    for it in x["items"]:
        if it["short"] or not it["title"]: continue
        L.setdefault(it["id"], {}).setdefault("pares", set()).add((sub, lg))
cache = "bruto/api-videos.json"; V = json.load(open(cache)) if os.path.exists(cache) else {}
V.update(vids([i for i in L if i not in V])); json.dump(V, open(cache, "w"), ensure_ascii=False)
# idioma e subnicho do canal por frequência de aparição
cl = collections.defaultdict(collections.Counter); cs = collections.defaultdict(collections.Counter); capar = collections.Counter()
for i, x in L.items():
    v = V.get(i)
    if not v or v["dur_s"] <= 180: continue
    capar[v["canal_id"]] += 1
    for sub, lg in x["pares"]: cl[v["canal_id"]][lg] += 1; cs[v["canal_id"]][sub] += 1
cand = [c for c, n in capar.most_common(140)]
cinfo = {}
for i in range(0, len(cand), 50):
    for c in yt.channels().list(part="snippet,statistics,contentDetails", id=",".join(cand[i:i+50])).execute()["items"]: cinfo[c["id"]] = c
todos = {}; canais = []
for c in cand:
    if c not in cinfo: continue
    up = cinfo[c]["contentDetails"]["relatedPlaylists"]["uploads"]; ids = []; tok = None
    while len(ids) < 300:
        r = yt.playlistItems().list(part="contentDetails", playlistId=up, maxResults=50, pageToken=tok).execute()
        ids += [(x["contentDetails"]["videoId"]) for x in r["items"]]
        last = r["items"][-1]["contentDetails"].get("videoPublishedAt") if r["items"] else None; tok = r.get("nextPageToken")
        if not tok or (last and hrs(last) > 8760*1.05): break
    vv = vids(ids); todos[c] = vv
    lf = sorted([v for v in vv.values() if v["dur_s"] > 180], key=lambda v: v["publicado"], reverse=True)
    ano = [v for v in lf if hrs(v["publicado"]) <= 8760]; med = st.median(v["views"] for v in ano) if ano else 0
    s = cinfo[c]["statistics"]; primeiro = min((v["publicado"] for v in vv.values()), default=cinfo[c]["snippet"]["publishedAt"])
    ult90 = [v for v in lf if hrs(v["publicado"]) <= 2160]
    canais.append(dict(canal=cinfo[c]["snippet"]["title"], canal_id=c, idioma_busca=cl[c].most_common(1)[0][0], subnichos="|".join(k for k, _ in cs[c].most_common(3)), pais=cinfo[c]["snippet"].get("country",""),
        inscritos=int(s.get("subscriberCount",0)), videos_total=int(s.get("videoCount",0)), criado=cinfo[c]["snippet"]["publishedAt"][:10], primeiro_video=primeiro[:10], idade_meses=round(hrs(primeiro)/730,1),
        aparicoes_busca=capar[c], longos_12m=len(ano), longos_90d=len(ult90), posts_por_semana_90d=round(len(ult90)/12.9,2), mediana_12m=med, max_12m=max((v["views"] for v in ano), default=0),
        views_12m_soma=sum(v["views"] for v in ano), pct_outliers=round(sum(v["views"]>=3*med for v in ano)/len(ano),2) if ano and med else 0, n_outliers=sum(v["views"]>=3*med for v in ano) if med else 0))
    print(canais[-1]["canal"], len(vv), med, flush=True)
json.dump(todos, open("bruto/api-canais-videos.json", "w"), ensure_ascii=False)
json.dump(canais, open("bruto/canais.json", "w"), ensure_ascii=False, indent=1)
