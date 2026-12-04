"""Coleta métricas de canais via YouTube Data API (só leitura; custo ~1 un/chamada)."""
import json, os, sys, glob, statistics, datetime as dt, collections
sys.path.insert(0, os.path.expanduser("~/workspace/fabrica-youtube/tools"))
from trends import yt_client
yt = yt_client()
ids = collections.Counter(); nomes = {}
for f in glob.glob(os.path.expanduser("~/cache/tmp/busca/*.json")):
    try: d = json.load(open(f))
    except Exception: continue
    for e in d["entries"]:
        if e.get("channel_id"): ids[e["channel_id"]] += 1; nomes[e["channel_id"]] = e.get("channel")
extra = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else []
sel = [c for c, n in ids.items() if n >= 2] + extra
sel = list(dict.fromkeys(sel))
out = {}
def chunks(x, n=50):
    for i in range(0, len(x), n): yield x[i:i+n]
for ch in chunks(sel):
    r = yt.channels().list(part="snippet,statistics,contentDetails", id=",".join(ch), maxResults=50).execute()
    for it in r.get("items", []):
        out[it["id"]] = dict(nome=it["snippet"]["title"], pais=it["snippet"].get("country"), lingua=it["snippet"].get("defaultLanguage"),
            criado=it["snippet"]["publishedAt"][:10], inscritos=int(it["statistics"].get("subscriberCount", 0)) if not it["statistics"].get("hiddenSubscriberCount") else None,
            videos=int(it["statistics"].get("videoCount", 0)), views=int(it["statistics"].get("viewCount", 0)),
            uploads=it["contentDetails"]["relatedPlaylists"]["uploads"], hits_busca=ids.get(it["id"], 0))
def iso_s(s):
    import re
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s); h, mi, se = [int(x or 0) for x in (m.groups() if m else (0,0,0))]; return h*3600+mi*60+se
for cid, c in out.items():
    vids = []; tok = None
    for _ in range(2):  # até 100 vídeos mais recentes
        try: r = yt.playlistItems().list(part="contentDetails", playlistId=c["uploads"], maxResults=50, pageToken=tok).execute()
        except Exception as e: break
        vids += [i["contentDetails"]["videoId"] for i in r["items"]]; tok = r.get("nextPageToken")
        if not tok: break
    lst = []
    for ch in chunks(vids):
        r = yt.videos().list(part="snippet,statistics,contentDetails", id=",".join(ch)).execute()
        for v in r["items"]:
            lst.append(dict(id=v["id"], titulo=v["snippet"]["title"], data=v["snippet"]["publishedAt"][:10], views=int(v["statistics"].get("viewCount", 0)), dur=iso_s(v["contentDetails"]["duration"])))
    c["recentes"] = lst
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=0)
print(len(out), "canais")
