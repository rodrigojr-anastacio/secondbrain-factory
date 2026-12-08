"""Enriquece vídeos (ids do navegador) e canais via YouTube Data API (créditos mínimos). Uso: api_enriquecer.py PASTA"""
import sys, json, re, os, collections, datetime as dt, statistics as st
sys.path.insert(0, "/home/hermes/workspace/fabrica-youtube/tools")
from report import creds_for
from googleapiclient.discovery import build
P = sys.argv[1]
yt = build("youtube", "v3", credentials=creds_for("lugares-guerra-en"))
NICHO = re.compile(r"(?i)banned|discontinu|danger|deadl|recall|pulled|shelves|toys?\b|candy|candies|snack|food|cereal|soda|80s|90s|1980|1990|childhood|forbidden|illegal|dolls?\b|ever sold|never eat|disappear|nostalg|retro|vintage|lost\b|mascot|fast food")
def dur(iso):
    m_ = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    if not m_: return 0
    d_, h, m, s = (int(x) if x else 0 for x in m_.groups()); return d_*86400+h*3600+m*60+s
def vids(ids):
    out = {}
    ids = list(ids)
    for i in range(0, len(ids), 50):
        r = yt.videos().list(part="snippet,statistics,contentDetails", id=",".join(ids[i:i+50])).execute()
        for v in r["items"]:
            s = v["snippet"]; out[v["id"]] = dict(id=v["id"], titulo=s["title"], canal=s["channelTitle"], canal_id=s["channelId"], publicado=s["publishedAt"],
                views=int(v["statistics"].get("viewCount", 0)), dur_s=dur(v["contentDetails"].get("duration")), thumb=(s["thumbnails"].get("maxres") or s["thumbnails"].get("high") or s["thumbnails"].get("default") or {}).get("url"),
                live=s.get("liveBroadcastContent"))
    return out
now = dt.datetime.now(dt.timezone.utc)
def horas(pub): return max((now - dt.datetime.fromisoformat(pub.replace("Z", "+00:00"))).total_seconds() / 3600, 1)
raw = json.load(open(P + "/bruto/videos-raw.json"))
ids = sorted({r["id"] for r in raw if r["title"]})
cache = P + "/bruto/api-videos.json"
V = json.load(open(cache)) if os.path.exists(cache) else {}
falta = [i for i in ids if i not in V]
V.update(vids(falta)); json.dump(V, open(cache, "w"), ensure_ascii=False)
print("videos api", len(V), "de", len(ids))
# canais mais frequentes (long-form, de nicho)
cont = collections.Counter(); nich = collections.Counter()
for r in raw:
    v = V.get(r["id"])
    if not v or v["dur_s"] <= 180: continue
    cont[v["canal_id"]] += 1
    if NICHO.search(v["titulo"]): nich[v["canal_id"]] += 1
nome = {v["canal_id"]: v["canal"] for v in V.values()}
cand = [c for c, n in nich.most_common() if n >= 2][:40]
print("candidatos", len(cand))
# canais: uploads
cinfo = {}
for i in range(0, len(cand), 50):
    for c in yt.channels().list(part="snippet,statistics,contentDetails", id=",".join(cand[i:i+50])).execute()["items"]:
        cinfo[c["id"]] = c
canais = []; todos = {}
for c in cand:
    if c not in cinfo: continue
    up = cinfo[c]["contentDetails"]["relatedPlaylists"]["uploads"]; ids_c = []; tok = None
    while len(ids_c) < 400:
        r = yt.playlistItems().list(part="contentDetails", playlistId=up, maxResults=50, pageToken=tok).execute()
        ids_c += [x["contentDetails"]["videoId"] for x in r["items"]]
        last = r["items"][-1]["contentDetails"].get("videoPublishedAt") if r["items"] else None
        tok = r.get("nextPageToken")
        if not tok or (last and (now - dt.datetime.fromisoformat(last.replace("Z", "+00:00"))).days > 400 and len(ids_c) >= 60): break
    vv = vids(ids_c); todos[c] = vv
    lf = sorted([v for v in vv.values() if v["dur_s"] > 180], key=lambda v: v["publicado"], reverse=True)
    ult30 = lf[:30]; med = st.median(v["views"] for v in ult30) if ult30 else 0
    ano = [v for v in lf if horas(v["publicado"]) <= 8760]
    s = cinfo[c]["statistics"]
    canais.append(dict(canal=nome.get(c) or cinfo[c]["snippet"]["title"], canal_id=c, inscritos=int(s.get("subscriberCount", 0)), videos_total=int(s.get("videoCount", 0)),
        criado=cinfo[c]["snippet"]["publishedAt"][:10], aparicoes_longos=cont[c], aparicoes_nicho=nich[c], mediana_ult30=med, longos_12m=len(ano),
        mediana_12m=st.median(v["views"] for v in ano) if ano else 0, max_12m=max((v["views"] for v in ano), default=0), pct_acima3x=round(sum(v["views"] >= 3*med for v in ano)/len(ano), 2) if ano and med else 0))
    print(canais[-1]["canal"], len(vv), med, flush=True)
json.dump(canais, open(P + "/bruto/canais.json", "w"), ensure_ascii=False, indent=1)
json.dump(todos, open(P + "/bruto/api-canais-videos.json", "w"), ensure_ascii=False)
