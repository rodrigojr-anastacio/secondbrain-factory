import sys, os, json, time, random, urllib.parse, pathlib
sys.path.insert(0, os.path.expanduser("~/workspace/_infra/navegador"))
from comum import Camoufox, PROXY, perfil
OUT = pathlib.Path(os.path.expanduser("~/workspace/fabrica-youtube/pesquisa/tutoriais-software-2026-12-13/trends/raw"))
jobs = json.load(open(sys.argv[1]))   # lista de {id,q:[...],geo,date,gprop}
budget = float(sys.argv[2]) if len(sys.argv) > 2 else 1500
t0 = time.time()
with Camoufox(headless=True, persistent_context=True, user_data_dir=str(perfil("trends-tutoriais")), proxy=PROXY, geoip=False,
              locale="en-US", os="windows", window=(1366,768), i_know_what_im_doing=True,
              config={"timezone": "America/New_York"}) as ctx:
    p = ctx.new_page() if hasattr(ctx, "new_page") else ctx
    caps = []
    def on(r):
        u = r.url
        if "widgetdata" in u:
            try: caps.append((u, r.status, r.text()))
            except Exception: caps.append((u, r.status, ""))
    p.on("response", on)
    for j in jobs:
        f = OUT / (j["id"] + ".json")
        if f.exists(): continue
        if time.time() - t0 > budget: print("orcamento"); sys.exit(3)
        caps.clear()
        url = "https://trends.google.com/trends/explore?" + urllib.parse.urlencode(
            {"q": ",".join(j["q"]), **({"geo": j["geo"]} if j["geo"] else {}), "date": j["date"], **({"gprop": j["gprop"]} if j["gprop"] else {}), "hl": "en-US"})
        try: p.goto(url, timeout=60000)
        except Exception as e: print("goto", j["id"], e)
        p.wait_for_timeout(int(random.uniform(10, 14)*1000))
        st = [c[1] for c in caps]
        rec = {"id": j["id"], "url": url, "data": time.strftime("%Y-%m-%d %H:%M"), "status": st,
               "respostas": [{"url": c[0].split("?")[0].rsplit("/",1)[-1], "status": c[1], "texto": c[2]} for c in caps]}
        ok = any(c[1] == 200 and "multiline" in c[0] for c in caps)
        print(j["id"], st, "OK" if ok else "FALHA", flush=True)
        if ok: f.write_text(json.dumps(rec, ensure_ascii=False))
        else:
            if any(s == 429 for s in st) or not st: p.wait_for_timeout(int(random.uniform(40, 70)*1000))
        p.wait_for_timeout(int(random.uniform(5, 9)*1000))
