"""Navegador YouTube sem login (Camoufox, WARP). busca: nav.py busca OUT.json | assistir OUT.json ids.json seg | home OUT.json rolagens"""
import sys, time, json, random, os, urllib.parse
sys.path.insert(0, "/home/hermes/workspace/_infra/navegador"); sys.path.insert(0, "/home/hermes/workspace/fabrica-youtube/tools/coleta_ca")
from comum import Camoufox, PROXY, perfil
JS_LIST = r"""() => {
 const out=[];
 const sel='ytd-video-renderer, ytd-compact-video-renderer, ytd-rich-item-renderer, yt-lockup-view-model, ytd-reel-item-renderer';
 document.querySelectorAll(sel).forEach(e=>{
  const a=e.querySelector('a[href*="/watch?v="], a[href*="/shorts/"]'); if(!a) return;
  const href=a.getAttribute('href'); const m=href.match(/(?:v=|shorts\/)([\w-]{11})/); if(!m) return;
  const t=(e.querySelector('#video-title, h3, .yt-lockup-metadata-view-model-wiz__title, yt-formatted-string#video-title')||{}).innerText||a.getAttribute('title')||a.getAttribute('aria-label')||'';
  const lines=e.innerText.split('\n').map(s=>s.trim()).filter(Boolean);
  out.push({id:m[1], short:href.includes('/shorts/'), title:t.trim(), lines:lines.slice(0,12), aria:(a.getAttribute('aria-label')||'').slice(0,300)});
 });
 return out;}"""

def _ctx_old():
    return Camoufox(headless=True, persistent_context=True, user_data_dir=str(perfil("youtube-comeagain")), proxy=PROXY, geoip=False,
        locale="en-US", humanize=True, os="windows", window=(1366,768), i_know_what_im_doing=True, config={"timezone":"America/New_York"})

def consent(p):
    for b in ["button:has-text('Accept all')", "button:has-text('Reject all')"]:
        try:
            if p.locator(b).count():
                p.locator(b).first.click(); time.sleep(3); return
        except Exception: pass

def scroll(p, n):
    for _ in range(n):
        p.mouse.wheel(0, random.randint(900, 1500)); time.sleep(random.uniform(1.5, 3))

def load(path):
    return json.load(open(path)) if os.path.exists(path) else {}

def save(path, d):
    json.dump(d, open(path, "w"), ensure_ascii=False, indent=1)


GL = {"en":"US","es":"MX","pt":"BR","fr":"FR","de":"DE","ru":"RU","ar":"SA"}
def ctx():
    return Camoufox(headless=True, persistent_context=True, user_data_dir=str(perfil("youtube-psico")), proxy=PROXY, geoip=False,
        locale="en-US", humanize=True, os="windows", window=(1366,768), i_know_what_im_doing=True, config={"timezone":"America/New_York"})
def main():
    mode, out = sys.argv[1], sys.argv[2]; d = load(out); t0 = time.time(); lim = float(os.environ.get("LIMITE_S", 560))
    with ctx() as c:
        p = c.pages[0] if c.pages else c.new_page()
        if mode == "busca":
            S = json.load(open("bruto/termos.json"))
            for sub, L in S.items():
                for lg, q in L.items():
                    k = sub+"|"+lg
                    if k in d: continue
                    if time.time()-t0 > lim: print("limite"); return
                    try:
                        p.goto("https://www.youtube.com/results?search_query=%s&hl=%s&gl=%s&sp=EgQIBRAB" % (urllib.parse.quote_plus(q), lg, GL[lg]), wait_until="domcontentloaded", timeout=60000)
                        time.sleep(random.uniform(4,6)); consent(p); scroll(p, 3)
                        d[k] = {"q":q, "items":p.evaluate(JS_LIST)}; print(k, len(d[k]["items"]), flush=True); save(out, d)
                    except Exception as e: print("ERRO", k, e, flush=True)
                    time.sleep(random.uniform(1,3))
        elif mode == "assistir":
            ids = json.load(open(sys.argv[3])); seg = int(sys.argv[4])
            for vid in ids:
                if vid in d: continue
                if time.time()-t0 > lim: print("limite"); return
                try:
                    p.goto("https://www.youtube.com/watch?v=%s&hl=en&gl=US" % vid, wait_until="domcontentloaded", timeout=60000)
                    time.sleep(5); consent(p)
                    try: p.evaluate("()=>{const v=document.querySelector('video'); if(v){v.muted=true; v.play();}}")
                    except Exception: pass
                    time.sleep(seg); scroll(p, 2)
                    t = p.evaluate("()=>{const v=document.querySelector('video'); return v?v.currentTime:-1}")
                    d[vid] = {"tocou_s": t, "titulo": p.title(), "related": p.evaluate(JS_LIST)}; print(vid, round(t), len(d[vid]["related"]), flush=True); save(out, d)
                except Exception as e: print("ERRO", vid, e, flush=True)
        elif mode == "home":
            rod = d.setdefault("rodadas", [])
            p.goto("https://www.youtube.com/?hl=en&gl=US", wait_until="domcontentloaded", timeout=60000)
            time.sleep(6); consent(p); scroll(p, int(sys.argv[3]))
            rod.append({"ts": time.strftime("%H:%M:%S"), "items": p.evaluate(JS_LIST), "texto": p.inner_text("body")[:400]}); print("home", len(rod[-1]["items"])); save(out, d)
main()
