"""Navegação no YouTube (Camoufox, perfil novo sem login, WARP): busca, assistir (com player.py), home. Retomável."""
import sys, time, json, random, os, urllib.parse, re
sys.path.insert(0, "/home/hermes/workspace/_infra/navegador"); sys.path.insert(0, os.path.dirname(__file__))
from comum import Camoufox, PROXY, perfil
import common, player
from parse import parse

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

def abrir(c):
    tz = {"US": "America/New_York", "BR": "America/Sao_Paulo", "FR": "Europe/Paris", "DE": "Europe/Berlin"}.get(c["gl"], "America/New_York")
    return Camoufox(headless=True, persistent_context=True, user_data_dir=str(perfil(c["perfil"])), proxy=PROXY, geoip=False,
        locale=c["hl"] + "-" + c["gl"], humanize=True, os="windows", window=(1366, 768), i_know_what_im_doing=True, config={"timezone": tz})

def consent(p):
    for b in ["button:has-text('Accept all')", "button:has-text('Reject all')", "button:has-text('Aceitar tudo')", "button:has-text('Tout accepter')", "button:has-text('Alle akzeptieren')"]:
        try:
            if p.locator(b).count():
                p.locator(b).first.click(); time.sleep(3); return
        except Exception: pass

def scroll(p, n):
    for _ in range(n):
        p.mouse.wheel(0, random.randint(900, 1500)); time.sleep(random.uniform(1.5, 3))

def url(c, path): return "https://www.youtube.com/%s%shl=%s&gl=%s" % (path, "&" if "?" in path else "?", c["hl"], c["gl"])

def busca(p, c, P, t0, orc):
    f = P + "/bruto/busca.json"; d = common.load(f)
    for q in c["termos"]:
        if q in d: continue
        if time.time() - t0 > orc: return False
        try:
            p.goto(url(c, "results?search_query=" + urllib.parse.quote_plus(q)), wait_until="domcontentloaded", timeout=60000)
            time.sleep(random.uniform(4, 6)); consent(p); scroll(p, c.get("rolagens", 3))
            d[q] = p.evaluate(JS_LIST); print("busca", q, len(d[q]), flush=True); common.save(f, d)
        except Exception as e: print("ERRO busca", q, e, flush=True)
        time.sleep(random.uniform(2, 5))
    return True

def home(p, c, P, rodada):
    f = P + "/bruto/home.json"; d = common.load(f); rod = d.setdefault("rodadas", [])
    if len(rod) >= rodada: return
    p.goto(url(c, ""), wait_until="domcontentloaded", timeout=60000); time.sleep(6); consent(p); scroll(p, c.get("rolagens_home", 8))
    rod.append({"ts": time.strftime("%H:%M:%S"), "items": p.evaluate(JS_LIST), "texto": p.inner_text("body")[:400], "assistidos_ate_aqui": len(common.load(P + "/bruto/assistidos.json"))})
    print("home rodada", len(rod), len(rod[-1]["items"]), flush=True); common.save(f, d)

def escolher(c, P):
    """n vídeos para assistir: longos do nicho nos resultados de busca, 1 por termo em rodízio, sem repetir canal quando dá."""
    d = common.load(P + "/bruto/busca.json"); R = common.nicho_re(c); filas = []
    for q, its in d.items():
        fila = []
        for it in its:
            x = parse(it)
            if it["short"] or not it["title"] or not R.search(it["title"]): continue
            fila.append((x["id"], x["canal"]))
        filas.append(fila)
    esc, canais = [], set()
    for rnd in range(6):
        for fila in filas:
            if rnd < len(fila) and len(esc) < c["n_assistir"]:
                i, ch = fila[rnd]
                if i not in [e for e in esc] and (ch not in canais or rnd >= 3): esc.append(i); canais.add(ch)
    return esc

def assistir(p, c, P, t0, orc, ate):
    f = P + "/bruto/assistidos.json"; d = common.load(f)
    ids = common.load(P + "/bruto/watch-ids.json", [])
    if not ids: ids = escolher(c, P); common.save(P + "/bruto/watch-ids.json", ids)
    for vid in ids[:ate]:
        if vid in d: continue
        if time.time() - t0 > orc: return False
        try:
            p.goto(url(c, "watch?v=" + vid), wait_until="domcontentloaded", timeout=60000); time.sleep(4); consent(p)
            r = player.assistir(p, c["seg_assistir"])
            scroll(p, 2)
            d[vid] = dict(r, titulo=p.title(), related=p.evaluate(JS_LIST), tocou_s=r["tocou"])
            print("assistiu", vid, r["status"], r["tocou"], len(d[vid]["related"]), flush=True); common.save(f, d)
        except Exception as e: print("ERRO assistir", vid, e, flush=True)
    return True

def rodar(P, orc=540):
    """Sequência: busca → home R1 → assistir 1/3 → home R2 → assistir 2/3 → home R3 → assistir resto → home final. Retomável: sai com 3 se estourar o orçamento."""
    c = common.cfg(P); t0 = time.time(); n = c["n_assistir"]; H = c["rodadas_home"]
    with abrir(c) as ctx:
        p = ctx.pages[0] if ctx.pages else ctx.new_page()
        if not busca(p, c, P, t0, orc): return 3
        home(p, c, P, 1)
        for k in range(1, H + 1):
            ate = n if k == H else round(n * k / H)
            if not assistir(p, c, P, t0, orc, ate): return 3
            if k < H: home(p, c, P, k + 1)
        # rodada final depois de tudo assistido (se H rodadas ainda não completas)
        home(p, c, P, H)
    return 0

if __name__ == "__main__":
    sys.exit(rodar(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 540))
