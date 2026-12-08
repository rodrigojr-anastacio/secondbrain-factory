"""Pós-navegação: montar vídeos vistos, API (canais/medianas), CSVs, palavras (lift), home, thumbs, COLETA.md."""
import sys, os, json, csv, re, collections, datetime as dt, statistics as st, subprocess, time
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, "/home/hermes/workspace/fabrica-youtube/tools")
import common
from parse import parse
NOW = dt.datetime.now(dt.timezone.utc)

def horas(pub): return max((NOW - dt.datetime.fromisoformat(pub.replace("Z", "+00:00"))).total_seconds() / 3600, 1)
def idade(p):
    d = horas(p) / 24
    return "%dd" % d if d < 60 else ("%.1fm" % (d / 30.4) if d < 730 else "%.1fa" % (d / 365))
def dur_s(iso):
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    d, h, mi, s = (int(x) if x else 0 for x in m.groups()) if m else (0, 0, 0, 0)
    return d * 86400 + h * 3600 + mi * 60 + s

# ---------- 1. autocomplete ----------
def autocomplete(P):
    c = common.cfg(P); out = common.load(P + "/autocomplete.json"); n = 0
    consultas = list(c["termos"]) + [r + " " + s for r in c.get("raizes", []) for s in c.get("sufixos", [])]
    for q in consultas:
        if q in out: continue
        r = common.autocomplete_um(q, c["hl"], c["gl"])
        if r is not None: out[q] = r; n += 1
        time.sleep(0.5)
    common.save(P + "/autocomplete.json", out); print("autocomplete", len(out), "consultas;", len({s for v in out.values() for s in v}), "sugestões distintas")

# ---------- 2. vídeos vistos (busca + relacionados + home) ----------
def montar(P):
    busca = common.load(P + "/bruto/busca.json"); ass = common.load(P + "/bruto/assistidos.json"); home = common.load(P + "/bruto/home.json").get("rodadas", [])
    raw = {}
    def add(it, origem, termo):
        if not it["title"]: return
        x = parse(it); r = raw.setdefault(x["id"], dict(x, origem=origem, termo=termo, outras=[]))
        if origem not in r["outras"]: r["outras"].append(origem)
    for q, its in busca.items():
        for it in its: add(it, "busca", q)
    for vid, a in ass.items():
        for it in a["related"]: add(it, "relacionado", vid)
    for u, sm in common.load(P + "/bruto/sementes.json").items():   # modo sementes de canal (sem.py)
        for k in ("populares", "recentes"):
            for it in sm[k]: add(it, "semente", u)
    for i, r in enumerate(home, 1):
        for it in r["items"]:
            if not any("Sponsored" in l for l in it["lines"]): add(it, "home-r%d" % i, "home")
    common.save(P + "/bruto/videos-raw.json", list(raw.values())); print("vídeos vistos", len(raw))

# ---------- 3. API ----------
def api(P):
    from report import creds_for
    from googleapiclient.discovery import build
    c = common.cfg(P); yt = build("youtube", "v3", credentials=creds_for(c["canal_api"])); R = common.nicho_re(c)
    def vids(ids):
        out = {}; ids = list(ids)
        for i in range(0, len(ids), 50):
            for v in yt.videos().list(part="snippet,statistics,contentDetails", id=",".join(ids[i:i + 50])).execute()["items"]:
                s = v["snippet"]; out[v["id"]] = dict(id=v["id"], titulo=s["title"], canal=s["channelTitle"], canal_id=s["channelId"], publicado=s["publishedAt"],
                    views=int(v["statistics"].get("viewCount", 0)), dur_s=dur_s(v["contentDetails"].get("duration")),
                    thumb=(s["thumbnails"].get("maxres") or s["thumbnails"].get("high") or s["thumbnails"].get("default") or {}).get("url"))
        return out
    raw = common.load(P + "/bruto/videos-raw.json", []); ids = sorted({r["id"] for r in raw if r["title"]})
    cache = P + "/bruto/api-videos.json"; V = common.load(cache); V.update(vids([i for i in ids if i not in V])); common.save(cache, V)
    cont = collections.Counter(); nich = collections.Counter()
    for r in raw:
        v = V.get(r["id"])
        if not v or v["dur_s"] <= 180: continue
        cont[v["canal_id"]] += 1
        if R.search(v["titulo"]): nich[v["canal_id"]] += 1
    nome = {v["canal_id"]: v["canal"] for v in V.values()}
    forc = []   # canais-semente entram sempre (modo sementes de canal)
    for r in raw:
        v = V.get(r["id"])
        if v and "semente" in r["outras"] + [r["origem"]] and v["canal_id"] not in forc: forc.append(v["canal_id"])
    cand = forc + [x for x, n in nich.most_common() if n >= c.get("min_aparicoes", 2) and x not in forc][:max(c.get("n_canais", 40) - len(forc), 0)]
    common.save(P + "/bruto/canais-semente.json", forc)
    cinfo = {}
    for i in range(0, len(cand), 50):
        for ch in yt.channels().list(part="snippet,statistics,contentDetails", id=",".join(cand[i:i + 50])).execute()["items"]: cinfo[ch["id"]] = ch
    canais, todos = [], {}
    for ch in cand:
        if ch not in cinfo: continue
        up = cinfo[ch]["contentDetails"]["relatedPlaylists"]["uploads"]; ids_c = []; tok = None
        while len(ids_c) < 400:
            r = yt.playlistItems().list(part="contentDetails", playlistId=up, maxResults=50, pageToken=tok).execute()
            ids_c += [x["contentDetails"]["videoId"] for x in r["items"]]
            last = r["items"][-1]["contentDetails"].get("videoPublishedAt") if r["items"] else None
            tok = r.get("nextPageToken")
            if not tok or (last and (NOW - dt.datetime.fromisoformat(last.replace("Z", "+00:00"))).days > 400 and len(ids_c) >= 60): break
        vv = vids(ids_c); todos[ch] = vv
        lf = sorted([v for v in vv.values() if v["dur_s"] > 180], key=lambda v: v["publicado"], reverse=True)
        med = st.median(v["views"] for v in lf[:30]) if lf else 0
        ano = [v for v in lf if horas(v["publicado"]) <= 8760]; s = cinfo[ch]["statistics"]
        canais.append(dict(canal=nome.get(ch) or cinfo[ch]["snippet"]["title"], canal_id=ch, inscritos=int(s.get("subscriberCount", 0)), videos_total=int(s.get("videoCount", 0)),
            criado=cinfo[ch]["snippet"]["publishedAt"][:10], aparicoes_longos=cont[ch], aparicoes_nicho=nich[ch], mediana_ult30=med, longos_12m=len(ano),
            mediana_12m=st.median(v["views"] for v in ano) if ano else 0, max_12m=max((v["views"] for v in ano), default=0),
            pct_acima3x=round(sum(v["views"] >= 3 * med for v in ano) / len(ano), 2) if ano and med else 0))
        print("canal", canais[-1]["canal"], len(vv), med, flush=True)
    common.save(P + "/bruto/canais.json", canais); common.save(P + "/bruto/api-canais-videos.json", todos)

# ---------- 4. CSVs ----------
def tabelas(P):
    V = common.load(P + "/bruto/api-videos.json"); CV = common.load(P + "/bruto/api-canais-videos.json"); C = common.load(P + "/bruto/canais.json", [])
    raw = common.load(P + "/bruto/videos-raw.json", []); med = {x["canal_id"]: x["mediana_ult30"] for x in C}
    orig, termos = {}, {}
    for r in raw:
        orig.setdefault(r["id"], set()).update(r["outras"]); termos.setdefault(r["id"], r["termo"])
    for ch, vv in CV.items():
        for i in vv: orig.setdefault(i, set()).add("aba-canal"); termos.setdefault(i, "aba do canal")
    allv = dict(V)
    for vv in CV.values(): allv.update(vv)
    def linha(v):
        vph = v["views"] / horas(v["publicado"]); m = med.get(v["canal_id"]); lf = v["dur_s"] > 180
        return dict(id=v["id"], titulo=v["titulo"], canal=v["canal"], views=v["views"], idade=idade(v["publicado"]), publicado=v["publicado"][:10], dur_s=v["dur_s"], formato="longo" if lf else "short/curto",
            vph=round(vph, 1), vph_gt_500=int(vph > 500), mediana_canal=m if m is not None else "", x_mediana=round(v["views"] / m, 2) if m and lf else "",
            outlier=int(bool(m and lf and v["views"] >= 3 * m)), origem="+".join(sorted(orig[v["id"]])), termo=termos[v["id"]], palavras_titulo=len(re.findall(r"\w+", v["titulo"])))
    def grava(nome, ids):
        rows = sorted([linha(allv[i]) for i in ids if i in allv], key=lambda r: -r["views"])
        if rows:
            with open(P + "/" + nome, "w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
        return rows
    r1 = grava("videos.csv", [i for i in V if i in orig])
    r2 = grava("videos-canais-12m.csv", [i for vv in CV.values() for i, v in vv.items() if horas(v["publicado"]) <= 8760])
    if C:
        with open(P + "/canais.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(C[0])); w.writeheader(); w.writerows(sorted(C, key=lambda x: -x["aparicoes_nicho"]))
    common.save(P + "/bruto/outlier-ids.json", sorted({r["id"] for r in r1 + r2 if r["outlier"]}))
    print("videos.csv", len(r1), "| 12m", len(r2), "| outliers", sum(r["outlier"] for r in r1 + r2), "| vph>500", sum(r["vph_gt_500"] for r in r1))

# ---------- 5. palavras (lift) ----------
def palavras(P):
    c = common.cfg(P); R = common.nicho_re(c); rows = {}
    for f in ["videos.csv", "videos-canais-12m.csv"]:
        if os.path.exists(P + "/" + f):
            for r in csv.DictReader(open(P + "/" + f)):
                if r["formato"] == "longo" and r["mediana_canal"] != "": rows[r["id"]] = r
    def feats(t):
        w = re.findall(r"[\w$']+", t.lower().replace("’", "'"))
        u = {x for x in w if x not in common.STOP and len(x) > 1 and not x.isdigit() or re.fullmatch(r"\d0s", x)}
        return u | {w[i] + " " + w[i + 1] for i in range(len(w) - 1) if not (w[i] in common.STOP and w[i + 1] in common.STOP)}
    out = []
    for corpus, flt in [("todos", lambda r: True), ("titulos_de_nicho", lambda r: R.search(r["titulo"]))]:
        O = [r for r in rows.values() if r["outlier"] == "1" and flt(r)]; Cm = [r for r in rows.values() if r["outlier"] == "0" and flt(r)]
        fo, fc = collections.Counter(), collections.Counter()
        for r in O: fo.update(feats(r["titulo"]))
        for r in Cm: fc.update(feats(r["titulo"]))
        for k, n in fo.items():
            if n < c.get("min_outliers_palavra", 4): continue
            po = n / len(O); pc = (fc[k] + 0.5) / (len(Cm) + 1)
            out.append(dict(corpus=corpus, termo=k, tipo="bigrama" if " " in k else "palavra", n_outliers=n, pct_outliers=round(po * 100, 1), n_comuns=fc[k], pct_comuns=round(fc[k] / len(Cm) * 100, 2), lift=round(po / pc, 2), N_outliers=len(O), N_comuns=len(Cm)))
    out.sort(key=lambda r: (r["corpus"], -r["n_outliers"]))
    if out:
        with open(P + "/palavras.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    print("palavras.csv", len(out), "linhas")

# ---------- 6. home ----------
def home_md(P):
    c = common.cfg(P); R = common.nicho_re(c)
    V = common.load(P + "/bruto/api-videos.json"); h = common.load(P + "/bruto/home.json").get("rodadas", []); asst = common.load(P + "/bruto/assistidos.json")
    L = ["# Home do YouTube (perfil novo, sem login, %s-%s via WARP): rodadas\n" % (c["hl"], c["gl"]),
         "Rodada 1 = home fria. As seguintes vieram depois de vídeos do nicho assistidos (mute, ≥ %ds de reprodução confirmada, relacionados coletados). Anúncios ('Sponsored') e cartões vazios (lazy-load) descartados.\n" % c["seg_assistir"]]
    rows = []
    for i, r in enumerate(h, 1):
        its = []
        for it in r["items"]:
            if any("Sponsored" in l for l in it["lines"]) or not it["title"]: continue
            p = parse(it); a = V.get(it["id"], {})
            its.append(dict(rodada=i, id=it["id"], titulo=it["title"], canal=a.get("canal") or p["canal"], views=a.get("views", p["views"]), idade=p["idade_h"], short=p["short"], nicho=bool(R.search(it["title"]))))
        rows += its; nn = [x for x in its if x["nicho"]]
        L.append("## Rodada %d (%s, após %s assistidos): %d itens válidos, %d de nicho (%.0f%%), %d shorts\n" % (i, r["ts"], r.get("assistidos_ate_aqui", "?"), len(its), len(nn), 100 * len(nn) / max(len(its), 1), sum(x["short"] for x in its)))
        if not its: L.append("Home vazia: texto da página: `%s`\n" % r["texto"][:200].replace("\n", " "))
        cc = collections.Counter(x["canal"] for x in its if x["canal"])
        L.append("Canais mais recorrentes: " + ", ".join("%s (%d)" % kv for kv in cc.most_common(10)) + "\n"); L.append("Itens de nicho (título · canal · views):\n")
        for x in nn[:40]: L.append("- %s · %s · %s" % (x["titulo"], x["canal"], "{:,.0f}".format(x["views"]) if x["views"] else "?"))
        L.append("")
    if rows:
        with open(P + "/home-rodadas.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["rodada", "id", "titulo", "canal", "views", "idade", "short", "nicho"]); w.writeheader(); w.writerows(rows)
    L.append("## Vídeos assistidos (status da reprodução: tocou | tocou_apos_anuncio | anuncio_pulado | falhou_*)\n")
    for vid, x in asst.items():
        L.append("- %s · %s · %s · %ds · anúncios %d (pulados %d) · %d relacionados" % (vid, x["titulo"].replace(" - YouTube", ""), x.get("status", "?"), max(x["tocou_s"], 0), x.get("anuncios", 0), x.get("pulados", 0), len(x["related"])))
    open(P + "/home-rodadas.md", "w").write("\n".join(L) + "\n"); print("home-rodadas", [sum(1 for x in rows if x["rodada"] == i) for i in range(1, len(h) + 1)])

# ---------- 7. thumbs ----------
def thumbs(P, n=48, por_mosaico=12):
    from PIL import Image, ImageDraw
    import requests
    V = common.load(P + "/bruto/api-videos.json"); CV = common.load(P + "/bruto/api-canais-videos.json"); allv = dict(V)
    for vv in CV.values(): allv.update(vv)
    c = common.cfg(P); R = common.nicho_re(c); rows = []
    for f in ["videos.csv", "videos-canais-12m.csv"]:
        if os.path.exists(P + "/" + f): rows += [r for r in csv.DictReader(open(P + "/" + f)) if r["outlier"] == "1" and R.search(r["titulo"])]
    seen, pick = set(), []
    for r in sorted(rows, key=lambda r: -int(r["views"])):
        if r["id"] not in seen: seen.add(r["id"]); pick.append(r)
    pick = pick[:n]; os.makedirs(P + "/thumbs", exist_ok=True); imgs = []
    for r in pick:
        try:
            u = "https://i.ytimg.com/vi/%s/hqdefault.jpg" % r["id"]; b = requests.get(u, timeout=20).content
            open(os.path.join(os.environ.get("TMPDIR", "/home/hermes/cache/tmp"), "t.jpg"), "wb").write(b)
            imgs.append(Image.open(os.path.join(os.environ.get("TMPDIR", "/home/hermes/cache/tmp"), "t.jpg")).convert("RGB").copy())
        except Exception as e: imgs.append(None); print("thumb falhou", r["id"], e)
    with open(P + "/thumbs.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["n", "mosaico", "id", "canal", "titulo", "views", "x_mediana", "texto_thumb", "palavras_thumb", "palavras_le_3"])
        for i, r in enumerate(pick): w.writerow([i + 1, i // por_mosaico + 1, r["id"], r["canal"], r["titulo"], r["views"], r["x_mediana"], "", "", ""])
    W, H = 320, 240; cols = 4
    for m in range(0, len(imgs), por_mosaico):
        lote = imgs[m:m + por_mosaico]; rws = (len(lote) + cols - 1) // cols; canvas = Image.new("RGB", (cols * W, rws * H), "white")
        for j, im in enumerate(lote):
            if im is None: continue
            im = im.resize((W, H)); d = ImageDraw.Draw(im); d.rectangle([0, 0, 34, 24], fill="black"); d.text((6, 6), str(m + j + 1), fill="white")
            canvas.paste(im, ((j % cols) * W, (j // cols) * H))
        q = 85
        while True:
            canvas.save("%s/thumbs/mosaico-%d.jpg" % (P, m // por_mosaico + 1), quality=q)
            if os.path.getsize("%s/thumbs/mosaico-%d.jpg" % (P, m // por_mosaico + 1)) <= 1_000_000 or q <= 40: break
            q -= 10
    print("thumbs", len(pick), "mosaicos", (len(imgs) + por_mosaico - 1) // por_mosaico, "(texto_thumb em thumbs.csv fica para a análise: ler os mosaicos)")

# ---------- 8. COLETA.md ----------
def coleta_md(P):
    c = common.cfg(P); ass = common.load(P + "/bruto/assistidos.json"); home = common.load(P + "/bruto/home.json").get("rodadas", []); ac = common.load(P + "/autocomplete.json")
    busca = common.load(P + "/bruto/busca.json"); raw = common.load(P + "/bruto/videos-raw.json", [])
    def n(f): return sum(1 for _ in open(P + "/" + f)) - 1 if os.path.exists(P + "/" + f) else 0
    stt = collections.Counter(x.get("status", "?") for x in ass.values()); ok = sum(1 for x in ass.values() if x["tocou_s"] >= 60)
    sug = {s for v in ac.values() for s in v}; pal = collections.Counter(w for s in sug for w in set(re.findall(r"\w+", s.lower())) if w not in common.STOP and len(w) > 2)
    L = ["# %s · COLETA (%s)\n" % (c["nicho"], time.strftime("%d/%m/%Y")),
         "Só coleta, sem conclusão (a análise é outro job). Ferramenta: `tools/mineracao/` (`minerar.py`); método em `playbooks/mineracao-navegada.md`.\n",
         "## Parâmetros\n", "- nicho `%s` · idioma/país `%s-%s` · perfil de navegador novo `%s`, sem login, WARP proxy · %d termos de busca · %d vídeos a assistir (≥ %ds) · %d rodadas de home\n" % (c["nicho"], c["hl"], c["gl"], c["perfil"], len(c["termos"]), c["n_assistir"], c["seg_assistir"], c["rodadas_home"]),
         "## Arquivos\n", "| Arquivo | Conteúdo |", "|---|---|",
         "| `videos.csv` | %d vídeos vistos (busca, relacionados, home) com dados da API: views, data, duração, VPH, mediana do canal, × mediana, outlier, origem, termo |" % n("videos.csv"),
         "| `videos-canais-12m.csv` | %d vídeos dos últimos 12 meses dos canais selecionados |" % n("videos-canais-12m.csv"),
         "| `canais.csv` | %d canais: inscritos, mediana, longos 12 m, máximo, %% ≥ 3× a mediana, aparições |" % n("canais.csv"),
         "| `autocomplete.json` | %d consultas, %d sugestões distintas |" % (len(ac), len(sug)), "| `home-rodadas.md/.csv` | o que a home recomendou em cada rodada + vídeos assistidos |",
         "| `palavras.csv` | palavras/bigramas (≥ %d ocorrências em outliers): frequência em outliers × comuns e lift (corpora `todos` e `titulos_de_nicho`) |" % c.get("min_outliers_palavra", 4),
         "| `thumbs.csv` + `thumbs/mosaico-N.jpg` | outliers de nicho em mosaicos numerados; **texto_thumb a preencher na análise** (ler os mosaicos) |", "| `bruto/` | busca, assistidos, home, API |\n",
         "## Números brutos\n", "- **Busca:** %d termos, %d resultados únicos." % (len(busca), len({i["id"] for v in busca.values() for i in v})),
         "- **Reprodução:** %d vídeos abertos, %d com ≥ 60 s de reprodução confirmada (%.0f%%). Status: %s." % (len(ass), ok, 100 * ok / max(len(ass), 1), ", ".join("%s %d" % kv for kv in stt.most_common())),
         "- **Relacionados coletados:** %d itens únicos (total de vídeos vistos: %d)." % (len({i["id"] for a in ass.values() for i in a["related"]}), len(raw)),
         "- **Home:** " + "; ".join("R%d: %d itens" % (i, len([x for x in r["items"] if x["title"]])) for i, r in enumerate(home, 1)) + " (detalhe em `home-rodadas.md`).",
         "- **Autocomplete, palavras mais frequentes** (nº de sugestões que contêm): " + ", ".join("%s %d" % kv for kv in pal.most_common(15)) + ".\n",
         "## Limitações\n", "- VPH = views ÷ horas desde a publicação (média de vida inteira). Mediana do canal = últimos 30 vídeos longos (> 180 s), só para os canais selecionados.",
         "- Canais grandes fora do nicho entram pela regra de frequência: usar o corpus `titulos_de_nicho` de `palavras.csv`.", "- Home sem login depende do histórico: R1 pode vir vazia; R2+ refletem os vídeos assistidos (viés proposital).",
         "- Texto das thumbs sem OCR (ler os mosaicos). Cota da API: poucas centenas de unidades, sem `search.list`. Custo pago: US$ 0.\n"]
    open(P + "/COLETA.md", "w").write("\n".join(L)); print("COLETA.md gravado")
