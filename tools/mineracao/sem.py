"""Modo 'sementes de canal' (08/12/2026): começa pelos canais (home, Vídeos por populares e recentes), assiste os mais vistos/recentes,
grava relacionados, home em 3 rodadas, segue relacionados do nicho; a busca vem depois (fase busca) com termos tirados dos títulos.
Config: c["sementes"] = [urls], c["n_por_semente"] (pop, rec). Retomável. Uso: sem.py PASTA [orcamento] [fase=sementes|busca]"""
import sys, time, os, re, random
sys.path.insert(0, os.path.dirname(__file__))
import common, nav, player
from parse import parse

JS_HEAD = "()=>{const h=document.querySelector('ytd-c4-tabbed-header-renderer, yt-page-header-renderer, #page-header');return h?h.innerText.slice(0,600):document.body.innerText.slice(0,400)}"

def lista(p, c, base, sort):
    """sort=p: a URL ?sort=p é ignorada pelo YouTube (08/12/2026); o chip 'Popular' precisa ser clicado."""
    p.goto(nav.url(c, base.rstrip("/") + "/videos"), wait_until="domcontentloaded", timeout=60000)
    time.sleep(random.uniform(4, 6)); nav.consent(p)
    if sort == "p":
        ok = p.evaluate("()=>{const e=[...document.querySelectorAll('chip-view-model, button, yt-chip-cloud-chip-renderer')].find(x=>/^\\s*Popular\\s*$/.test(x.innerText)); if(e){e.click(); return true} return false}")
        if not ok: raise RuntimeError("chip Popular não achado")
        time.sleep(4)
    nav.scroll(p, 4)
    out, vistos = [], set()
    for it in p.evaluate(nav.JS_LIST):
        if it["id"] not in vistos: vistos.add(it["id"]); out.append(it)
    return out

def canais(p, c, P, t0, orc):
    f = P + "/bruto/sementes.json"; d = common.load(f)
    for u in c["sementes"]:
        if u in d: continue
        if time.time() - t0 > orc: return False
        base = re.sub(r"/videos/?$", "", re.sub(r"^https?://(www\.)?youtube\.com/", "", u))
        try:
            p.goto(nav.url(c, base), wait_until="domcontentloaded", timeout=60000); time.sleep(5); nav.consent(p)
            head = p.evaluate(JS_HEAD); resolved = p.url
            pop = lista(p, c, base, "p"); rec = lista(p, c, base, "dd")
            d[u] = dict(head=head, url_final=resolved, populares=pop, recentes=rec); common.save(f, d)
            print("semente", u, len(pop), len(rec), flush=True)
        except Exception as e: print("ERRO semente", u, e, flush=True)
    return True

def ids_sementes(c, P):
    f = P + "/bruto/watch-ids-sem.json"; ids = common.load(f, [])
    if ids: return ids
    npop, nrec = c.get("n_pop", 3), c.get("n_rec", 2)
    for u, s in common.load(P + "/bruto/sementes.json").items():
        sel = []
        for key, n in (("populares", npop), ("recentes", nrec)):
            for it in s[key]:
                if it["short"] or not it["title"] or it["id"] in sel: continue
                if re.search(r"\b[0-5]:\d{2}\b", " ".join(it["lines"])) and not re.search(r"\d{1,2}:\d{2}:\d{2}|\b([6-9]|\d{2}):\d{2}\b", " ".join(it["lines"])): continue  # < 6 min: provável curto
                sel.append(it["id"])
                if len([x for x in sel]) >= (npop if key == "populares" else npop + nrec): break
        ids += sel
    common.save(f, ids); return ids

def relacionados(c, P, n):
    f = P + "/bruto/watch-ids-rel.json"; ids = common.load(f, [])
    if ids: return ids
    A = common.load(P + "/bruto/assistidos.json"); vistos = set(A); R = common.nicho_re(c); cont = {}
    for a in A.values():
        for it in a["related"]:
            if it["short"] or not it["title"] or it["id"] in vistos: continue
            x = parse(it); cont.setdefault(it["id"], [0, x["canal"], bool(R.search(it["title"]))]); cont[it["id"]][0] += 1
    rank = sorted(cont.items(), key=lambda kv: (-kv[1][2], -kv[1][0])); canais = set(); 
    for i, (vid, (k, ch, nn)) in enumerate(rank):
        if ch in canais: continue
        canais.add(ch); ids.append(vid)
        if len(ids) >= n: break
    common.save(f, ids); return ids

def watch(p, c, P, t0, orc, ids):
    f = P + "/bruto/assistidos.json"; d = common.load(f)
    for vid in ids:
        if vid in d: continue
        if time.time() - t0 > orc: return False
        try:
            p.goto(nav.url(c, "watch?v=" + vid), wait_until="domcontentloaded", timeout=60000); time.sleep(4); nav.consent(p)
            r = player.assistir(p, c["seg_assistir"]); nav.scroll(p, 2)
            d[vid] = dict(r, titulo=p.title(), related=p.evaluate(nav.JS_LIST), tocou_s=r["tocou"])
            print("assistiu", vid, r["status"], r["tocou"], len(d[vid]["related"]), flush=True); common.save(f, d)
        except Exception as e: print("ERRO assistir", vid, e, flush=True)
    return True

def rodar(P, orc=540, fase="sementes"):
    if fase == "top": return top_api(P, orc)
    if fase == "populares": return refazer_populares(P, orc)
    c = common.cfg(P); t0 = time.time()
    with nav.abrir(c) as ctx:
        p = ctx.pages[0] if ctx.pages else ctx.new_page()
        if fase == "busca":
            if not nav.busca(p, c, P, t0, orc): return 3
            nav.home(p, c, P, c["rodadas_home"] + 1); return 0   # rodada extra pós-busca (opcional)
        nav.home(p, c, P, 1)                                   # R1 fria
        if not canais(p, c, P, t0, orc): return 3
        if not watch(p, c, P, t0, orc, ids_sementes(c, P)): return 3
        nav.home(p, c, P, 2)                                   # R2 depois dos canais
        if not watch(p, c, P, t0, orc, relacionados(c, P, c.get("n_rel", 8))): return 3
        nav.home(p, c, P, 3)                                   # R3 depois de seguir relacionados
    return 0

if __name__ == "__main__":
    sys.exit(rodar(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 540, sys.argv[3] if len(sys.argv) > 3 else "sementes"))


def refazer_populares(P, orc=500):
    """Refaz a lista 'populares' de cada semente (chip Popular) e assiste os 3 mais vistos ainda não assistidos."""
    c = common.cfg(P); t0 = time.time(); f = P + "/bruto/sementes.json"; d = common.load(f)
    with nav.abrir(c) as ctx:
        p = ctx.pages[0] if ctx.pages else ctx.new_page()
        for u, s in d.items():
            if s.get("pop_ok"): continue
            base = re.sub(r"/videos/?$", "", re.sub(r"^https?://(www\.)?youtube\.com/", "", u))
            try: s["populares"] = lista(p, c, base, "p"); s["pop_ok"] = True; common.save(f, d); print("populares", u, len(s["populares"]), flush=True)
            except Exception as e: print("ERRO pop", u, e, flush=True)
        ids = []
        for s in d.values():
            n = 0
            for it in s["populares"]:
                if it["short"] or not it["title"]: continue
                ids.append(it["id"]); n += 1
                if n >= 3: break
        common.save(P + "/bruto/watch-ids-pop.json", ids)
        return 0 if watch(p, c, P, t0, orc, ids) else 3


def top_api(P, orc=500, n=3):
    """Depois de `dados`: assiste os n vídeos mais vistos (views da API, lista completa do canal) de cada canal-semente. Substitui o chip 'Popular' (não confiável em headless)."""
    c = common.cfg(P); t0 = time.time(); CV = common.load(P + "/bruto/api-canais-videos.json"); ids = []
    for ch in common.load(P + "/bruto/canais-semente.json", [])[:len(c["sementes"])]:
        ids += [v["id"] for v in sorted((v for v in CV.get(ch, {}).values() if v["dur_s"] > 180), key=lambda v: -v["views"])[:n]]
    common.save(P + "/bruto/watch-ids-top.json", ids)
    with nav.abrir(c) as ctx:
        p = ctx.pages[0] if ctx.pages else ctx.new_page()
        return 0 if watch(p, c, P, t0, orc, ids) else 3
