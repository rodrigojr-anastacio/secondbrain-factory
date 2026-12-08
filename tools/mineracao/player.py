"""Reprodução confiável no YouTube headless (Camoufox): play explícito, anúncios, verificação por currentTime.

Causa da falha original (08/12/2026): em headless o autoplay fica barrado (`paused` + `unstarted-mode`,
currentTime 0) e, às vezes, um pré-roll fica parado (`.ad-showing`). Correção: clicar no player / `video.play()`
mudo, pular anúncio (`.ytp-skip-ad-button`, `.ytp-ad-skip-button*`) ou esperar o não pulável, e só contar
como "tocou" quando `video.currentTime` do conteúdo (fora de anúncio) chega ao alvo.
"""
import time

JS_ESTADO = """()=>{const v=document.querySelector('video.html5-main-video')||document.querySelector('video');
 const pl=document.querySelector('#movie_player');
 return {t:v?v.currentTime:-1, paused:v?v.paused:null, dur:v?v.duration:null,
  ad:!!(pl&&pl.classList.contains('ad-showing')), unstarted:!!(pl&&pl.classList.contains('unstarted-mode')),
  skip:!!document.querySelector('.ytp-skip-ad-button, .ytp-ad-skip-button, .ytp-ad-skip-button-modern, .ytp-ad-skip-button-container button'),
  err:(document.querySelector('.ytp-error-content-wrap-reason')||{}).innerText||null}}"""
JS_PLAY = """()=>{const v=document.querySelector('video.html5-main-video')||document.querySelector('video');
 if(!v) return false; v.muted=true; const r=v.play(); if(r&&r.catch) r.catch(()=>{}); return true}"""
SKIP_SEL = ".ytp-skip-ad-button, .ytp-ad-skip-button, .ytp-ad-skip-button-modern, .ytp-ad-skip-button-container button"


def estado(p):
    try: return p.evaluate(JS_ESTADO)
    except Exception: return {"t": -1, "paused": None, "dur": None, "ad": False, "unstarted": False, "skip": False, "err": None}


def assistir(p, alvo_s=75, teto_s=240, log=None):
    """Assume que a página /watch já carregou. Devolve dict com tocou (s de conteúdo), status e contadores de anúncio.
    status: tocou | tocou_apos_anuncio | anuncio_pulado | falhou_anuncio | falhou_autoplay | erro_player"""
    ini = time.time(); anuncio_vistos = 0; pulou = 0; esperou_ad = 0; cliques = 0; ultimo_t = 0.0; t_ad_ini = None
    while time.time() - ini < teto_s:
        e = estado(p)
        if e["err"]: return dict(tocou=max(ultimo_t, 0), status="erro_player", detalhe=e["err"], anuncios=anuncio_vistos, pulados=pulou, espera_ad_s=esperou_ad)
        if e["ad"]:
            if t_ad_ini is None: t_ad_ini = time.time(); anuncio_vistos += 1
            try:
                if p.locator(SKIP_SEL).count():
                    p.locator(SKIP_SEL).first.click(timeout=3000); pulou += 1; time.sleep(1.5); continue
            except Exception: pass
            if e["paused"] or e["unstarted"]: p.evaluate(JS_PLAY)
            time.sleep(1.5); esperou_ad = round(time.time() - t_ad_ini); continue
        t_ad_ini = None
        if e["t"] >= 0: ultimo_t = e["t"] if e["t"] >= ultimo_t else ultimo_t
        if e["t"] >= alvo_s:
            st = "tocou" if not anuncio_vistos else ("anuncio_pulado" if pulou else "tocou_apos_anuncio")
            return dict(tocou=round(e["t"], 1), status=st, anuncios=anuncio_vistos, pulados=pulou, espera_ad_s=esperou_ad)
        if e["paused"] or e["unstarted"]:
            p.evaluate(JS_PLAY)
            if cliques % 3 == 1:  # play pelo JS não pegou: clique no player (gesto real)
                try: p.locator("#movie_player").click(timeout=3000, position={"x": 400, "y": 200})
                except Exception: pass
            cliques += 1
        time.sleep(2)
    e = estado(p)
    return dict(tocou=round(max(e["t"], 0), 1), status="falhou_anuncio" if e["ad"] else "falhou_autoplay", anuncios=anuncio_vistos, pulados=pulou, espera_ad_s=esperou_ad)
