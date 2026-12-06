"""Mediana real (últimos 30 uploads > 3 min) de canais do refs.csv sem mediana. Data API: playlistItems + videos.list (1 un. cada)."""
import csv, json, sys, statistics, re, os
sys.path.insert(0, os.path.expanduser("~/workspace/fabrica-youtube/tools"))
from trends import yt_client
E = os.path.dirname(os.path.abspath(__file__))
yt = yt_client()
alvo = sys.argv[1:]
rows = list(csv.DictReader(open(f"{E}/refs.csv")))
chans = {r["channel_id"]: r["canal"] for r in rows if r["canal"] in alvo or r["channel_id"] in alvo}
def dur(s):
    m = re.match(r"P(?:\d+D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s or "PT0S"); h, mi, se = (int(x or 0) for x in m.groups()); return h*3600+mi*60+se
out = {}
for cid, nome in chans.items():
    up = "UU" + cid[2:]; ids = []; tok = None
    while len(ids) < 120:
        r = yt.playlistItems().list(part="contentDetails", playlistId=up, maxResults=50, pageToken=tok).execute()
        ids += [i["contentDetails"]["videoId"] for i in r["items"]]; tok = r.get("nextPageToken")
        if not tok: break
    vs = []
    for k in range(0, len(ids), 50):
        for v in yt.videos().list(part="statistics,contentDetails", id=",".join(ids[k:k+50])).execute()["items"]:
            if dur(v["contentDetails"].get("duration")) > 180: vs.append(int(v["statistics"].get("viewCount", 0)))
    vs = vs[:30]
    out[cid] = {"canal": nome, "mediana": statistics.median(vs) if vs else None, "n": len(vs)}
    print(nome, out[cid])
json.dump(out, open(f"{E}/medianas-extra.json", "w"), ensure_ascii=False, indent=1)
