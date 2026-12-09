"""Medianas (últimas 30 longas) e uploads recentes dos canais do tema que não estão em canais.csv."""
import sys, os, json, csv, re, statistics as st, datetime as dt
sys.path.insert(0, "/home/hermes/workspace/fabrica-youtube/tools/mineracao"); sys.path.insert(0, "/home/hermes/workspace/fabrica-youtube/tools")
import common
from dados import dur_s, horas
from report import creds_for
from googleapiclient.discovery import build
P = os.path.dirname(os.path.abspath(__file__))
RX = re.compile(r'sensitiv|empath|feel(s|ing)? (too|deeply|everything|so)|overthink|quiet|deep think|cry|aware|introvert|overwhelm|hypervigil|highly|emotional', re.I)
rows = {}
for f in ['videos.csv', 'videos-canais-12m.csv']:
    for x in csv.DictReader(open(f"{P}/{f}")): rows[x['id']] = x
can = {x['canal'] for x in csv.DictReader(open(f"{P}/canais.csv"))}
alvo = sorted({x['canal'] for x in rows.values() if RX.search(x['titulo']) and int(x['dur_s']) >= 480 and x['canal'] not in can})
V = common.load(P + "/bruto/api-videos.json"); nome2id = {}
for v in V.values(): nome2id[v['canal']] = v['canal_id']
yt = build("youtube", "v3", credentials=creds_for("lugares-guerra-en"))
ids = [nome2id[c] for c in alvo if c in nome2id]; print(len(alvo), "canais alvo,", len(ids), "com id")
out_path = P + "/bruto/extras-canais.json"; out = common.load(out_path, {})
def vids(idl):
    o = {}
    for i in range(0, len(idl), 50):
        for v in yt.videos().list(part="snippet,statistics,contentDetails", id=",".join(idl[i:i+50])).execute()["items"]:
            s = v["snippet"]; o[v["id"]] = dict(id=v["id"], titulo=s["title"], canal=s["channelTitle"], publicado=s["publishedAt"], views=int(v["statistics"].get("viewCount", 0)), dur_s=dur_s(v["contentDetails"].get("duration")))
    return o
for i in range(0, len(ids), 50):
    info = yt.channels().list(part="snippet,statistics,contentDetails", id=",".join(ids[i:i+50])).execute()["items"]
    for ch in info:
        if ch['id'] in out: continue
        up = ch["contentDetails"]["relatedPlaylists"]["uploads"]; ids_c = []; tok = None
        for _ in range(2):
            try: r = yt.playlistItems().list(part="contentDetails", playlistId=up, maxResults=50, pageToken=tok).execute()
            except Exception as e: print("erro", ch['snippet']['title'], str(e)[:80]); break
            ids_c += [x["contentDetails"]["videoId"] for x in r["items"]]; tok = r.get("nextPageToken")
            if not tok: break
        vv = vids(ids_c)
        lf = sorted([v for v in vv.values() if v["dur_s"] > 180], key=lambda v: v["publicado"], reverse=True)
        med = st.median(v["views"] for v in lf[:30]) if lf else 0
        out[ch['id']] = dict(canal=ch['snippet']['title'], inscritos=int(ch["statistics"].get("subscriberCount", 0)), mediana_ult30=med, videos=vv)
        print(ch['snippet']['title'], len(vv), med, flush=True)
common.save(out_path, out)
