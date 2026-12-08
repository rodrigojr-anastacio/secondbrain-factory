"""Coleta YouTube via Camoufox (perfil youtube-comeagain, sem login, WARP). Uso: yt_nav.py busca|assistir|home OUT.json [args]"""
import sys, time, json, random, os, urllib.parse
sys.path.insert(0, "/home/hermes/workspace/_infra/navegador")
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

def ctx():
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

def main():
    mode, out = sys.argv[1], sys.argv[2]
    d = load(out)
    with ctx() as c:
        p = c.pages[0] if c.pages else c.new_page()
        if mode == "busca":
            for q in json.load(open(sys.argv[3])):
                if q in d: continue
                try:
                    p.goto("https://www.youtube.com/results?search_query=%s&hl=en&gl=US" % urllib.parse.quote_plus(q), wait_until="domcontentloaded", timeout=60000)
                    time.sleep(random.uniform(4, 6)); consent(p); scroll(p, 3)
                    d[q] = p.evaluate(JS_LIST); print(q, len(d[q]), flush=True); save(out, d)
                except Exception as e: print("ERRO", q, e, flush=True)
                time.sleep(random.uniform(2, 5))
        elif mode == "assistir":
            ids = json.load(open(sys.argv[3])); seg = int(sys.argv[4]) if len(sys.argv) > 4 else 75
            for vid in ids:
                if vid in d: continue
                try:
                    p.goto("https://www.youtube.com/watch?v=%s&hl=en&gl=US" % vid, wait_until="domcontentloaded", timeout=60000)
                    time.sleep(5); consent(p)
                    try: p.evaluate("()=>{const v=document.querySelector('video'); if(v){v.muted=true; v.play();}}")
                    except Exception: pass
                    time.sleep(seg); scroll(p, 2)
                    t = p.evaluate("()=>{const v=document.querySelector('video'); return v?v.currentTime:-1}")
                    d[vid] = {"tocou_s": t, "titulo": p.title(), "related": p.evaluate(JS_LIST)}
                    print(vid, round(t), len(d[vid]["related"]), flush=True); save(out, d)
                except Exception as e: print("ERRO", vid, e, flush=True)
        elif mode == "home":
            rod = d.setdefault("rodadas", [])
            p.goto("https://www.youtube.com/?hl=en&gl=US", wait_until="domcontentloaded", timeout=60000)
            time.sleep(6); consent(p); scroll(p, int(sys.argv[3]) if len(sys.argv) > 3 else 8)
            rod.append({"ts": time.strftime("%H:%M:%S"), "items": p.evaluate(JS_LIST), "texto": p.inner_text("body")[:400]})
            print("home", len(rod[-1]["items"]), flush=True); save(out, d)
main()
