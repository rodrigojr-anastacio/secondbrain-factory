"""Banco de imagens e vídeos reais (Pexels), US$ 0. Criado em 09/12/2026 (canal de psicologia en: mistura real + IA).

Chave: ~/.segredos/pexels.env (PEXELS_API_KEY). Nunca é impressa nem gravada.

Uso (da raiz do repo):
  tools/.venv/bin/python tools/stock_pexels.py buscar "<query>" --tipo foto|video [--n 10]
        [--orientacao landscape] [--min-largura 1920] [--min-dur 4] [--max-dur 20]      → JSON na saída
  tools/.venv/bin/python tools/stock_pexels.py baixar <id> --tipo foto|video --saida <pasta_do_video>
        → <pasta>/stock/<tipo>-<id>.<ext> + linha em <pasta>/stock/CREDITOS.json
  tools/.venv/bin/python tools/stock_pexels.py cenas <cenas.json> --saida <pasta_do_video> [--canal <slug>]
        planos com "fonte": "stock_foto"|"stock_video" e "busca": "..." (opcional "dur": segundos do plano);
        escolhe o melhor resultado (16:9, resolução, duração ≥ dur) e baixa. Não repete id já usado em outro vídeo
        do canal (canais/<slug>/stock-usados.json; o canal vem de --canal ou da pasta canais/<slug>/videos/...).
  tools/.venv/bin/python tools/stock_pexels.py creditos <pasta_do_video>
        → bloco de crédito para a descrição ("Stock footage/photos: Pexels — autores"), para a skill pacote-youtube.
"""
import argparse
import json
import os
import re
import sys
import time
from pathlib import Path

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import FABRICA  # noqa: E402

API = "https://api.pexels.com"
ENV = os.path.expanduser("~/.segredos/pexels.env")


def _chave():
    k = os.environ.get("PEXELS_API_KEY")
    if not k and os.path.exists(ENV):
        for linha in open(ENV):
            m = re.match(r"\s*(?:export\s+)?PEXELS_API_KEY\s*=\s*(.+?)\s*$", linha)
            if m:
                k = m.group(1).strip("'\"")
    if not k:
        sys.exit("PEXELS_API_KEY não encontrada em ~/.segredos/pexels.env")
    return k


def _get(url, params=None, tentativas=5):
    h = {"Authorization": _chave()}
    for i in range(tentativas):
        try:
            r = requests.get(url, params=params, headers=h, timeout=60)
        except requests.RequestException:
            time.sleep(2 ** i)
            continue
        rest = r.headers.get("X-Ratelimit-Remaining")
        if r.status_code == 429 or (rest is not None and rest.isdigit() and int(rest) <= 1):
            espera = 5 * 2 ** i
            reset = r.headers.get("X-Ratelimit-Reset")
            if reset and reset.isdigit():
                espera = min(max(int(reset) - time.time(), 1), 120)
            if r.status_code == 429:
                time.sleep(espera)
                continue
            time.sleep(1)
        if r.status_code >= 500:
            time.sleep(2 ** i)
            continue
        r.raise_for_status()
        return r
    sys.exit("Pexels: falhou após retentativas")


def _norm_foto(p):
    return {"id": p["id"], "tipo": "foto", "url": p["url"], "autor": p.get("photographer"),
            "autor_url": p.get("photographer_url"), "largura": p["width"], "altura": p["height"],
            "duracao": None, "pagina": p["url"], "_src": p.get("src", {})}


def _norm_video(v):
    return {"id": v["id"], "tipo": "video", "url": v["url"], "autor": v.get("user", {}).get("name"),
            "autor_url": v.get("user", {}).get("url"), "largura": v["width"], "altura": v["height"],
            "duracao": v.get("duration"), "pagina": v["url"], "_files": v.get("video_files", [])}


def buscar(query, tipo, n=10, orientacao=None, min_largura=None, min_dur=None, max_dur=None):
    ep = "/v1/search" if tipo == "foto" else "/videos/search"
    out, pagina = [], 1
    while len(out) < n and pagina <= 4:
        p = {"query": query, "per_page": 80 if (min_largura or min_dur or max_dur) else min(n, 80), "page": pagina}
        if orientacao:
            p["orientation"] = orientacao
        d = _get(API + ep, p).json()
        itens = d.get("photos" if tipo == "foto" else "videos", [])
        if not itens:
            break
        for it in itens:
            r = _norm_foto(it) if tipo == "foto" else _norm_video(it)
            if min_largura and r["largura"] < min_largura:
                continue
            if tipo == "video":
                if min_dur and (r["duracao"] or 0) < min_dur:
                    continue
                if max_dur and (r["duracao"] or 0) > max_dur:
                    continue
            out.append(r)
        pagina += 1
    return out[:n]


def _escolher_arquivo_video(files):
    """mp4 1920x1080 (ou o menor ≥ 1080p de altura), sem 4K desnecessário."""
    mp4 = [f for f in files if f.get("file_type") == "video/mp4" and f.get("width") and f.get("height")]
    exato = [f for f in mp4 if f["width"] == 1920 and f["height"] == 1080]
    if exato:
        return exato[0]
    ok = [f for f in mp4 if min(f["width"], f["height"]) >= 1080]
    if ok:
        return min(ok, key=lambda f: f["width"] * f["height"])
    return None


def _baixar_arquivo(url, destino):
    destino.parent.mkdir(parents=True, exist_ok=True)
    tmp = destino.with_suffix(destino.suffix + ".part")
    for i in range(4):
        try:
            with requests.get(url, stream=True, timeout=120) as r:  # CDN pública: sem chave
                r.raise_for_status()
                with open(tmp, "wb") as f:
                    for c in r.iter_content(1 << 20):
                        f.write(c)
            tmp.rename(destino)
            return
        except requests.RequestException:
            time.sleep(2 ** i)
    sys.exit(f"download falhou: {destino.name}")


def _creditar(pasta, reg):
    p = pasta / "stock" / "CREDITOS.json"
    lista = json.loads(p.read_text()) if p.exists() else []
    lista = [x for x in lista if not (x["id"] == reg["id"] and x["tipo"] == reg["tipo"])]
    lista.append(reg)
    p.write_text(json.dumps(lista, ensure_ascii=False, indent=2))


def baixar(id_, tipo, saida, info=None):
    pasta = Path(saida)
    if tipo == "foto":
        d = info if info and "_src" in info else _norm_foto(_get(f"{API}/v1/photos/{id_}").json())
        src = d["_src"]
        d = {**d, "width": d["largura"]}
        if d["width"] >= 1920:
            # "original" é o maior; large2x tem 1880 px de largura, então só serve se o original for < 1920
            url = src["original"]
        else:
            url = src.get("large2x") or src["original"]
        ext = "jpg"
        reg = {k: v for k, v in d.items() if k not in ("_src", "width")}
        reg["largura_baixada"] = d["width"]
    else:
        d = info if info and "_files" in info else _norm_video(_get(f"{API}/videos/videos/{id_}").json())
        f = _escolher_arquivo_video(d["_files"])
        if not f:
            sys.exit(f"vídeo {id_}: sem mp4 ≥ 1080p")
        url, ext = f["link"], "mp4"
        reg = {k: v for k, v in d.items() if k != "_files"}
        reg["resolucao_baixada"] = f"{f['width']}x{f['height']}"
    dest = pasta / "stock" / f"{tipo}-{id_}.{ext}"
    if not dest.exists():
        _baixar_arquivo(url, dest)
    reg.update({"arquivo": dest.name, "licenca": "Pexels License (https://www.pexels.com/license/)"})
    reg.pop("url", None)
    _creditar(pasta, reg)
    return dest, reg


def _canal_de(saida, canal):
    if canal:
        return canal
    m = re.search(r"canais/([^/]+)/videos/", str(Path(saida).resolve()))
    return m.group(1) if m else None


def _pontuar(r, dur):
    razao = r["largura"] / r["altura"]
    s = -abs(razao - 16 / 9) * 5
    s += min(r["largura"], 3840) / 1920
    if r["tipo"] == "video":
        s += 0 if (r["duracao"] or 0) >= dur else -100
        s -= max((r["duracao"] or 0) - dur - 15, 0) / 10  # clipes longos demais: levemente piores
    return s


def cenas(arq, saida, canal=None):
    dados = json.loads(Path(arq).read_text())
    lista = dados["cenas"] if isinstance(dados, dict) else dados
    slug = _canal_de(saida, canal)
    usados_p = Path(os.environ.get("STOCK_USADOS") or (Path(FABRICA) / "canais" / slug / "stock-usados.json")) if (slug or os.environ.get("STOCK_USADOS")) else None
    usados = json.loads(usados_p.read_text()) if usados_p and usados_p.exists() else {}
    video = Path(saida).resolve().name
    meus = {k for k, v in usados.items() if v == video}
    ocupados = {k for k, v in usados.items() if v != video}
    res = []
    for c in lista:
        fonte = c.get("fonte")
        if fonte not in ("stock_foto", "stock_video"):
            continue
        tipo = "foto" if fonte == "stock_foto" else "video"
        dur = float(c.get("dur") or c.get("duracao") or 4)
        existente = next((k for k in meus if k.startswith(f"{tipo}-") and c.get("stock_id") == k), None)
        if existente:
            res.append({"id": c["id"], "stock": existente, "retomado": True})
            continue
        cand = buscar(c["busca"], tipo, n=40, orientacao="landscape", min_largura=1920,
                      min_dur=dur if tipo == "video" else None)
        cand = [r for r in cand if f"{tipo}-{r['id']}" not in ocupados and f"{tipo}-{r['id']}" not in meus]
        if not cand:
            res.append({"id": c["id"], "erro": f"sem resultado para '{c['busca']}'"})
            continue
        melhor = max(cand, key=lambda r: _pontuar(r, dur))
        dest, reg = baixar(melhor["id"], tipo, saida, info=melhor)
        chave = f"{tipo}-{melhor['id']}"
        meus.add(chave)
        usados[chave] = video
        if usados_p:
            usados_p.parent.mkdir(parents=True, exist_ok=True)
            usados_p.write_text(json.dumps(usados, ensure_ascii=False, indent=1))
        c["stock_id"] = chave
        res.append({"id": c["id"], "arquivo": str(dest), "autor": reg["autor"], "pagina": reg["pagina"]})
    Path(arq).write_text(json.dumps(dados, ensure_ascii=False, indent=2))
    return res


def creditos(pasta):
    p = Path(pasta) / "stock" / "CREDITOS.json"
    if not p.exists():
        return ""
    autores = sorted({x["autor"] for x in json.loads(p.read_text()) if x.get("autor")}, key=str.lower)
    return "Stock footage/photos: Pexels — " + ", ".join(autores)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    b = sp.add_parser("buscar")
    b.add_argument("query")
    b.add_argument("--tipo", choices=["foto", "video"], required=True)
    b.add_argument("--n", type=int, default=10)
    b.add_argument("--orientacao", choices=["landscape", "portrait", "square"])
    b.add_argument("--min-largura", type=int)
    b.add_argument("--min-dur", type=float)
    b.add_argument("--max-dur", type=float)
    d = sp.add_parser("baixar")
    d.add_argument("id")
    d.add_argument("--tipo", choices=["foto", "video"], required=True)
    d.add_argument("--saida", required=True)
    c = sp.add_parser("cenas")
    c.add_argument("cenas_json")
    c.add_argument("--saida", required=True)
    c.add_argument("--canal")
    k = sp.add_parser("creditos")
    k.add_argument("pasta")
    a = ap.parse_args()
    if a.cmd == "buscar":
        r = buscar(a.query, a.tipo, a.n, a.orientacao, a.min_largura, a.min_dur, a.max_dur)
        for x in r:
            x.pop("_files", None)
            x.pop("_src", None)
        print(json.dumps(r, ensure_ascii=False, indent=2))
    elif a.cmd == "baixar":
        dest, _ = baixar(a.id, a.tipo, a.saida)
        print(dest)
    elif a.cmd == "cenas":
        r = cenas(a.cenas_json, a.saida, a.canal)
        print(json.dumps(r, ensure_ascii=False, indent=2))
        if any("erro" in x for x in r):
            sys.exit(1)
    else:
        print(creditos(a.pasta))


if __name__ == "__main__":
    main()
