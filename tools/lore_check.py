"""Portão de lore (fidelidade ao texto de Tolkien ou a outro cânone) para os prompts e as imagens de um vídeo.
Criado em 04/12/2026 para o lotr-fr ("os fãs de LOTR são muito criteriosos", Rodrigo). Genérico: qualquer canal que
tenha `canais/<slug>/biblia/canon/` (fichas canônicas) pode usar; os outros canais não são afetados.

Uso (da raiz do repo):
  tools/.venv/bin/python tools/lore_check.py prompts <cenas.json> --canal lotr-fr [--video <id>] [--saida <pasta>]
        [--modelo opus] [--gravar-corrigido <cenas.lore.json>] [--so 1,3]
  tools/.venv/bin/python tools/lore_check.py imagens <cenas.json> <pasta_imagens> --canal lotr-fr [--video <id>]
        [--saida <pasta>] [--modelo opus] [--so 3,4] [--rodada N]
  tools/.venv/bin/python tools/lore_check.py fichas --canal lotr-fr      # lista as fichas e os apelidos (sem API)

Fichas: `canais/<slug>/biblia/canon/<id>.md`, com frontmatter YAML (id, tipo, nomes: [apelidos para detectar a
entidade no prompt], certeza) e as seções Texto (citação + obra/capítulo), Obrigatório, Proibido, Livre, Fontes.
`INDICE.md` é ignorado na leitura.

prompts: para cada cena (`{"id","prompt"[, "texto"/"narracao"]}`), detecta as entidades pelos apelidos (sem acento,
sem caixa) e manda ao juiz (Claude pela API, chave `qa`, custo em financas.consumo como 'preqa-lore', teto do grupo qa)
o prompt + as fichas detectadas + o índice das fichas. O juiz devolve: entidades (ids), entidades nomeadas SEM ficha,
nota 0–10, veredito passa/corrigir/bloqueio, o que falta do obrigatório, o que induz ao proibido e o prompt corrigido.
Entidade sem ficha → veredito "bloqueio" (crie a ficha em biblia/canon/ com fonte e rode de novo). O juiz é um modelo
pela API, separado da sessão que escreveu o prompt.
Saída: LORE-PROMPTS.md + LORE-PROMPTS.json (na --saida ou ao lado do cenas.json). Com --gravar-corrigido, grava um
cenas.json com o prompt corrigido nas cenas reprovadas (as aprovadas ficam iguais).
Código: 0 todas passam · 2 alguma corrigir/bloqueio · 1 erro.

imagens: cada imagem (`<pasta>/<id>.jpg|png` ou `img-<id>.jpg`) contra o checklist das fichas da cena (entidades do
LORE-PROMPTS.json, se houver, senão detectadas pelos apelidos), com visão. Veredito passa/refaz + motivo + o que
mudar no prompt. Histórico de rodadas em LORE-IMAGENS.json: regra do canal = refaz até 2×; na 3ª reprovação a saída
recomenda REENQUADRAR (plano mais aberto/silhueta, que esconde o detalhe) ou BLOQUEIO.
Saída: LORE-IMAGENS.md + LORE-IMAGENS.json. Código: 0 todas passam · 2 alguma refaz · 1 erro.

Custo típico (Opus 5.5): ~US$ 0,03–0,05 por cena no modo prompts e ~US$ 0,04–0,06 por imagem.
"""
import argparse
import datetime as dt
import glob
import json
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anthropic_api as A  # noqa: E402

FAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SERVICO = "preqa-lore"  # prefixo 'preqa' = grupo de teto qa

ESQ_PROMPT = {
    "type": "object",
    "properties": {
        "entidades": {"type": "array", "items": {"type": "string"}, "description": "ids das fichas que a cena envolve"},
        "sem_ficha": {"type": "array", "items": {
            "type": "object",
            "properties": {"nome": {"type": "string"},
                           "central": {"type": "boolean", "description": "true se é sujeito/elemento principal da cena; false se é só fundo/horizonte genérico"}},
            "required": ["nome", "central"], "additionalProperties": False},
            "description": "lugares/personagens/objetos/criaturas de Tolkien que a cena nomeia ou mostra e que NÃO têm ficha no índice"},
        "nota": {"type": "integer", "description": "0–10: fidelidade do prompt ao cânone"},
        "veredito": {"type": "string", "enum": ["passa", "corrigir", "bloqueio"]},
        "falta_obrigatorio": {"type": "array", "items": {"type": "string"}},
        "induz_proibido": {"type": "array", "items": {"type": "string"}},
        "comentario": {"type": "string", "description": "1–3 frases: o que está certo e o que está errado, citando a ficha"},
        "prompt_corrigido": {"type": "string", "description": "prompt completo reescrito (mesmo idioma e estilo); igual ao original se passa"},
    },
    "required": ["entidades", "sem_ficha", "nota", "veredito", "falta_obrigatorio", "induz_proibido", "comentario",
                 "prompt_corrigido"],
    "additionalProperties": False,
}

ESQ_IMAGEM = {
    "type": "object",
    "properties": {
        "veredito": {"type": "string", "enum": ["passa", "refaz"]},
        "nota": {"type": "integer", "description": "0–10: fidelidade da imagem ao cânone"},
        "checklist": {"type": "array", "items": {
            "type": "object",
            "properties": {"item": {"type": "string"}, "ok": {"type": "boolean"}, "obs": {"type": "string"}},
            "required": ["item", "ok", "obs"], "additionalProperties": False}},
        "proibido_visto": {"type": "array", "items": {"type": "string"}},
        "motivo": {"type": "string", "description": "1–2 frases"},
        "ajuste_prompt": {"type": "string", "description": "o que mudar no prompt para a próxima tentativa (vazio se passa)"},
    },
    "required": ["veredito", "nota", "checklist", "proibido_visto", "motivo", "ajuste_prompt"],
    "additionalProperties": False,
}

SIS_PROMPT = """Você é o guardião do cânone de um canal de lore de Tolkien. O canal segue os LIVROS (O Hobbit, O Senhor dos Anéis,
O Silmarillion, Contos Inacabados, Cartas, HoME), NÃO os filmes de Peter Jackson nem séries. Os fãs são muito criteriosos.
Você julga o PROMPT de imagem de uma cena ANTES de gerar, usando as fichas canônicas fornecidas (elas prevalecem sobre a sua memória;
use a sua memória do livro só para o que a ficha não cobre, e diga quando fizer isso).

Para cada cena:
- Identifique as entidades (ids do índice) que a cena mostra ou nomeia, inclusive por perífrase ("the brown wizard" = radagast).
- Liste em sem_ficha as entidades de Tolkien que a cena MOSTRA ou NOMEIA (no prompt original ou no seu prompt_corrigido) e que não têm
  ficha no índice nem estão descritas dentro de outra ficha (ex.: montanhas em volta de um porto descritas na ficha do porto não
  precisam de ficha). Não liste coisas genéricas ("pássaros", "floresta") nem o que você só cita como contexto.
- O prompt precisa DESCREVER o obrigatório visível de cada entidade (o gerador de imagens não conhece o livro: nomes próprios não bastam;
  "Orthanc" sozinho vira a torre do filme ou uma torre qualquer) e NÃO pode induzir ao proibido (inclusive elementos só de filme).
- Coerência de cena com o texto: quem estava presente, quando, de dia/noite, a estação, se o livro diz. Se a cena contradiz o livro
  (ex.: personagens juntos que o livro diz que chegaram separados), aponte em induz_proibido e corrija a cena para algo fiel.
- O que o livro não descreve é "livre": não reprove por isso, mas evite que o prompt crave um detalhe de filme.
- Respeite o estilo do canal (pintura a óleo romântica do séc. XIX, sem texto, sem moldura, sem sangue, rostos genéricos que não lembrem atores).
Veredito: passa (nota ≥ 8, nada proibido, obrigatório visível descrito); corrigir (dá para consertar no prompt); bloqueio (falta ficha
de entidade CENTRAL da cena; entidade só de fundo vai em sem_ficha com central=false e não bloqueia). prompt_corrigido: o prompt inteiro reescrito em inglês, concreto e visual (formas, cores, materiais,
geografia, luz), mantendo o estilo e as negativas do original; não cite nomes de filmes ou atores.
Responda em português do Brasil (exceto o prompt_corrigido, em inglês), só com o JSON do esquema."""

SIS_IMAGEM = """Você é o guardião do cânone de um canal de lore de Tolkien que segue os LIVROS, não os filmes. Recebe UMA imagem gerada para uma cena,
o prompt usado e as fichas canônicas das entidades da cena. Confira a imagem contra o checklist das fichas:
- cada item "Obrigatório" das fichas que seja VISÍVEL nesta cena (ignore os que não cabem no enquadramento ou não fazem sentido no momento);
- nada do "Proibido" (inclusive desenho/figurino de filme);
- coerência com a cena descrita (quem aparece, quantos, dia/noite).
"Livre" não reprova. Estilo (pintura a óleo romântica) é intencional. Seja concreto (onde na imagem). Não invente: só o que dá para ver.
Item atendido só em parte ou "discutível" = ok false (explique na obs). Veredito refaz se o traço que DEFINE a entidade principal
(ex.: a forma da torre, a cor da veste, quem está presente) não estiver claro, se houver proibido claro, ou se a cena contradiz o livro;
detalhe pequeno de entidade secundária, que a escala não deixa ver → passa com obs. ajuste_prompt: frase objetiva do que reescrever no prompt.
Responda em português do Brasil, só com o JSON do esquema."""


# ---------------------------------------------------------------- fichas

def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c)).lower()


def ler_fichas(canal):
    pasta = os.path.join(FAB, "canais", canal, "biblia", "canon")
    fichas = {}
    for f in sorted(glob.glob(os.path.join(pasta, "*.md"))):
        if os.path.basename(f).upper().startswith(("INDICE", "README", "_")):
            continue
        txt = open(f, encoding="utf-8").read()
        meta, corpo = {}, txt
        m = re.match(r"---\n(.*?)\n---\n(.*)", txt, re.S)
        if m:
            import yaml
            meta = yaml.safe_load(m.group(1)) or {}
            corpo = m.group(2)
        fid = str(meta.get("id") or os.path.splitext(os.path.basename(f))[0])
        nomes = [str(n) for n in (meta.get("nomes") or [])] or [fid]
        fichas[fid] = {"id": fid, "tipo": meta.get("tipo", "?"), "nomes": nomes, "certeza": meta.get("certeza", "?"),
                       "arquivo": os.path.relpath(f, FAB), "texto": corpo.strip()}
    return fichas


def detectar(texto, fichas):
    t = " " + re.sub(r"[^a-z0-9]+", " ", sem_acento(texto)) + " "
    achou = []
    for fid, fi in fichas.items():
        for n in fi["nomes"]:
            nn = " " + re.sub(r"[^a-z0-9]+", " ", sem_acento(n)).strip() + " "
            if nn.strip() and nn in t:
                achou.append(fid)
                break
    return achou


def indice(fichas):
    return "\n".join(f"- {fid} ({fi['tipo']}): {', '.join(fi['nomes'][:8])}" for fid, fi in fichas.items())


def bloco_fichas(ids, fichas):
    return "\n\n".join(f"=== FICHA {fid} (certeza: {fichas[fid]['certeza']}) ===\n{fichas[fid]['texto']}" for fid in ids if fid in fichas)


def ler_cenas(caminho):
    d = json.load(open(caminho, encoding="utf-8"))
    cenas = d.get("cenas", d) if isinstance(d, dict) else d
    return [c for c in cenas if c.get("prompt")]


def contexto_canal(canal):
    v = os.path.join(FAB, "canais", canal, "biblia", "visual.md")
    return open(v, encoding="utf-8").read()[:3000] if os.path.exists(v) else ""


# ---------------------------------------------------------------- API

class Juiz:
    def __init__(self, modelo, video, previsto):
        self.modelo, self.video, self.custo, self.tokens, self.modelo_real = modelo, video, 0.0, 0, None
        A.checar_teto("qa", previsto=previsto)
        self.cli = A.cliente("qa")

    def pedir(self, sistema, conteudo, esquema):
        m = self.cli.messages.create(model=A.modelo_id(self.modelo), max_tokens=6000,
                                     system=[{"type": "text", "text": sistema, "cache_control": {"type": "ephemeral"}}],
                                     output_config={"effort": "medium", "format": {"type": "json_schema", "schema": esquema}},
                                     messages=[{"role": "user", "content": conteudo}])
        self.custo += A.custo_usd(m.model, m.usage)
        self.tokens += A.tokens_total(m.usage)
        self.modelo_real = m.model
        return json.loads("".join(c.text for c in m.content if c.type == "text"))

    def registrar(self, notas):
        if self.custo or self.tokens:
            try:
                A.registrar_consumo(self.custo, SERVICO, self.tokens, "tokens", video=self.video, notas=notas)
            except Exception as e:  # noqa: BLE001
                print(f"[lore_check] aviso: custo não registrado ({type(e).__name__})", file=sys.stderr)


def rel(p):
    p = os.path.abspath(p)
    return os.path.relpath(p, FAB) if p.startswith(FAB) else p


# ---------------------------------------------------------------- modo prompts

def modo_prompts(a):
    fichas = ler_fichas(a.canal)
    if not fichas:
        sys.exit(f"sem fichas em canais/{a.canal}/biblia/canon/")
    cenas = ler_cenas(a.cenas)
    if a.so:
        so = set(a.so.split(","))
        cenas = [c for c in cenas if str(c["id"]) in so]
    juiz = Juiz(a.modelo, a.video, previsto=0.06 * len(cenas))
    ctx = contexto_canal(a.canal)
    sistema = SIS_PROMPT + "\n\n# Índice das fichas canônicas do canal\n" + indice(fichas) + (
        "\n\n# Bíblia visual do canal (estilo)\n" + ctx if ctx else "")
    res = []
    for c in cenas:
        cid = str(c["id"])
        narr = c.get("texto") or c.get("narracao") or c.get("frase") or ""
        ids = detectar(c["prompt"] + " " + narr, fichas)
        # 1ª passada: o juiz pode apontar entidades por perífrase; se apontar ids novos, entram na 2ª
        conteudo = (f"CENA {cid}\nPROMPT:\n{c['prompt']}\n" + (f"\nNARRAÇÃO DA CENA:\n{narr}\n" if narr else "")
                    + f"\nEntidades detectadas pelos nomes: {', '.join(ids) or '(nenhuma)'}\n\n# Fichas\n"
                    + (bloco_fichas(ids, fichas) or "(nenhuma ficha detectada; use o índice)"))
        try:
            r = juiz.pedir(sistema, conteudo, ESQ_PROMPT)
            novos = [e for e in r.get("entidades", []) if e in fichas and e not in ids]
            if novos:
                ids += novos
                conteudo = conteudo.split("\n# Fichas\n")[0].replace(
                    "Entidades detectadas pelos nomes:", "Entidades (nomes + perífrase):") + "\n# Fichas\n" + bloco_fichas(ids, fichas)
                r = juiz.pedir(sistema, conteudo, ESQ_PROMPT)
        except Exception as e:  # noqa: BLE001
            print(f"[lore_check] cena {cid}: {type(e).__name__}: {str(e)[:200]}", file=sys.stderr)
            res.append({"id": cid, "erro": f"{type(e).__name__}: {str(e)[:200]}", "veredito": "erro", "prompt": c["prompt"]})
            continue
        r["entidades"] = sorted(set(ids) | {e for e in r.get("entidades", []) if e in fichas})
        r["sem_ficha"] = [x["nome"] + ("" if x.get("central") else " (fundo)") for x in r.get("sem_ficha", [])]
        if any(not x.endswith(" (fundo)") for x in r["sem_ficha"]):
            r["veredito"] = "bloqueio"  # entidade central sem ficha: crie a ficha (com fonte) e rode de novo
        r.update({"id": cid, "prompt": c["prompt"]})
        res.append(r)
        print(f"[lore_check] cena {cid}: {r['veredito']} nota {r['nota']} · {', '.join(r['entidades'])}"
              + (f" · SEM FICHA: {', '.join(r['sem_ficha'])}" if r["sem_ficha"] else ""), file=sys.stderr)
    juiz.registrar(f"lore_check prompts {juiz.modelo_real}: {len(cenas)} cenas de {rel(a.cenas)}")

    saida = a.saida or os.path.dirname(os.path.abspath(a.cenas))
    os.makedirs(saida, exist_ok=True)
    n = {v: sum(1 for r in res if r["veredito"] == v) for v in ("passa", "corrigir", "bloqueio", "erro")}
    faltam = sorted({s for r in res for s in r.get("sem_ficha", []) if not s.endswith(" (fundo)")})
    recomendadas = sorted({s[:-8] for r in res for s in r.get("sem_ficha", []) if s.endswith(" (fundo)")})
    md = ["# Portão de lore: prompts", "",
          f"- Cenas: `{rel(a.cenas)}` · canal `{a.canal}` · {len(fichas)} fichas em `canais/{a.canal}/biblia/canon/` · "
          f"juiz `{juiz.modelo_real or A.modelo_id(a.modelo)}` (API) · custo US$ {juiz.custo:.3f} · {dt.datetime.now():%d/%m/%Y %H:%M} · `tools/lore_check.py prompts`",
          f"- Resultado: passa {n['passa']} · corrigir {n['corrigir']} · bloqueio {n['bloqueio']}" + (f" · erro {n['erro']}" if n["erro"] else ""),
          ]
    if faltam:
        md.append(f"- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** {', '.join(faltam)}")
    if recomendadas:
        md.append(f"- Fichas recomendadas (entidade só de fundo, não bloqueia): {', '.join(recomendadas)}")
    md += ["", "| Cena | Nota | Veredito | Entidades | Problema |", "|---|---|---|---|---|"]
    for r in res:
        prob = "; ".join(r.get("falta_obrigatorio", []) + r.get("induz_proibido", [])) or r.get("erro", "") or "—"
        md.append(f"| {r['id']} | {r.get('nota', '—')} | {r['veredito']} | {', '.join(r.get('entidades', []))} | {prob.replace('|', '/')} |")
    md.append("")
    for r in res:
        if "erro" in r:
            continue
        md += [f"## Cena {r['id']} · {r['veredito']} ({r['nota']}/10)", "", r["comentario"], ""]
        if r.get("falta_obrigatorio"):
            md += ["**Falta do obrigatório:**"] + [f"- {x}" for x in r["falta_obrigatorio"]] + [""]
        if r.get("induz_proibido"):
            md += ["**Induz ao proibido / contradiz o livro:**"] + [f"- {x}" for x in r["induz_proibido"]] + [""]
        if r.get("sem_ficha"):
            md += [f"**Sem ficha:** {', '.join(r['sem_ficha'])}", ""]
        if r["veredito"] != "passa":
            md += ["Prompt original:", "```", r["prompt"], "```", "Prompt corrigido sugerido:", "```", r["prompt_corrigido"], "```", ""]
    open(os.path.join(saida, "LORE-PROMPTS.md"), "w", encoding="utf-8").write("\n".join(md))
    json.dump({"cenas": rel(a.cenas), "canal": a.canal, "modelo": juiz.modelo_real, "custo_usd": round(juiz.custo, 4),
               "contagem": n, "sem_ficha": faltam, "fichas_recomendadas": recomendadas, "resultado": res},
              open(os.path.join(saida, "LORE-PROMPTS.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if a.gravar_corrigido:
        orig = json.load(open(a.cenas, encoding="utf-8"))
        lista = orig.get("cenas", orig) if isinstance(orig, dict) else orig
        por = {r["id"]: r for r in res if r["veredito"] == "corrigir" and r.get("prompt_corrigido")}
        for c in lista:
            r = por.get(str(c.get("id")))
            if r:
                c["prompt_original"] = c["prompt"]
                c["prompt"] = r["prompt_corrigido"]
        json.dump(orig, open(a.gravar_corrigido, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"[lore_check] {len(por)} prompt(s) corrigido(s) → {a.gravar_corrigido}", file=sys.stderr)
    print(f"[lore_check] prompts: passa {n['passa']} · corrigir {n['corrigir']} · bloqueio {n['bloqueio']} · "
          f"US$ {juiz.custo:.3f} → {os.path.join(saida, 'LORE-PROMPTS.md')}", file=sys.stderr)
    sys.exit(1 if n["erro"] == len(res) else (0 if n["passa"] == len(res) else 2))


# ---------------------------------------------------------------- modo imagens

def achar_imagem(pasta, cid):
    for nome in (cid, f"img-{cid}"):
        for ext in (".jpg", ".png", ".jpeg", ".webp"):
            p = os.path.join(pasta, nome + ext)
            if os.path.exists(p):
                return p
    return None


def modo_imagens(a):
    from preqa_visual import img_b64  # reaproveita o redimensionamento/encode do pré-QA visual
    fichas = ler_fichas(a.canal)
    if not fichas:
        sys.exit(f"sem fichas em canais/{a.canal}/biblia/canon/")
    cenas = ler_cenas(a.cenas)
    if a.so:
        so = set(a.so.split(","))
        cenas = [c for c in cenas if str(c["id"]) in so]
    saida = a.saida or os.path.abspath(a.pasta)
    os.makedirs(saida, exist_ok=True)
    ent_prompt = {}
    lp = os.path.join(os.path.dirname(os.path.abspath(a.cenas)), "LORE-PROMPTS.json")
    if os.path.exists(lp):
        ent_prompt = {r["id"]: r.get("entidades", []) for r in json.load(open(lp, encoding="utf-8")).get("resultado", [])}
    hist_arq = os.path.join(saida, "LORE-IMAGENS.json")
    antigo = json.load(open(hist_arq, encoding="utf-8")) if os.path.exists(hist_arq) else {}
    hist = antigo.get("historico", {})
    juiz = Juiz(a.modelo, a.video, previsto=0.08 * len(cenas))
    res = []
    for c in cenas:
        cid = str(c["id"])
        img = achar_imagem(a.pasta, cid)
        if not img:
            res.append({"id": cid, "veredito": "faltando", "motivo": "imagem não encontrada"})
            continue
        narr = c.get("texto") or c.get("narracao") or ""
        ids = sorted(set(detectar(c["prompt"] + " " + narr, fichas)) | set(i for i in ent_prompt.get(cid, []) if i in fichas))
        conteudo = [{"type": "text", "text": f"CENA {cid}\nPROMPT USADO:\n{c['prompt']}\n" + (f"\nNARRAÇÃO:\n{narr}\n" if narr else "")
                     + "\n# Fichas das entidades da cena\n" + (bloco_fichas(ids, fichas) or "(nenhuma ficha: julgue só coerência com o livro)")},
                    {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": img_b64(img)}},
                    {"type": "text", "text": "Confira a imagem acima contra o checklist das fichas e responda com o JSON."}]
        try:
            r = juiz.pedir(SIS_IMAGEM, conteudo, ESQ_IMAGEM)
        except Exception as e:  # noqa: BLE001
            print(f"[lore_check] imagem {cid}: {type(e).__name__}: {str(e)[:200]}", file=sys.stderr)
            res.append({"id": cid, "veredito": "erro", "motivo": f"{type(e).__name__}: {str(e)[:200]}"})
            continue
        h = hist.setdefault(cid, [])
        h.append({"rodada": a.rodada or len(h) + 1, "arquivo": os.path.basename(img), "veredito": r["veredito"],
                  "nota": r["nota"], "motivo": r["motivo"], "quando": dt.datetime.now().isoformat(timespec="seconds")})
        reprovacoes = sum(1 for x in h if x["veredito"] == "refaz")
        if r["veredito"] == "refaz":
            r["proximo"] = "refazer com o ajuste" if reprovacoes <= 2 else "REENQUADRAR (plano aberto/silhueta) ou BLOQUEIO"
        else:
            r["proximo"] = "ok"
        r.update({"id": cid, "arquivo": rel(img), "entidades": ids, "reprovacoes": reprovacoes})
        res.append(r)
        print(f"[lore_check] imagem {cid}: {r['veredito']} nota {r['nota']} · {r['motivo'][:120]}", file=sys.stderr)
    juiz.registrar(f"lore_check imagens {juiz.modelo_real}: {len(cenas)} imagens de {rel(a.pasta)}")
    if a.so:  # rodada parcial: mantém o último resultado das outras cenas no relatório
        novos = {r["id"] for r in res}
        res = sorted([r for r in antigo.get("resultado", []) if r["id"] not in novos] + res,
                     key=lambda r: (len(r["id"]), r["id"]))

    n = {v: sum(1 for r in res if r["veredito"] == v) for v in ("passa", "refaz", "faltando", "erro")}
    md = ["# Portão de lore: imagens", "",
          f"- Imagens: `{rel(a.pasta)}` · cenas `{rel(a.cenas)}` · juiz `{juiz.modelo_real or A.modelo_id(a.modelo)}` (API, visão) · "
          f"custo US$ {juiz.custo:.3f} · {dt.datetime.now():%d/%m/%Y %H:%M} · `tools/lore_check.py imagens`",
          f"- Resultado: passa {n['passa']} · refaz {n['refaz']}" + (f" · faltando {n['faltando']}" if n["faltando"] else "")
          + (f" · erro {n['erro']}" if n["erro"] else ""),
          "- Regra (bíblia visual do canal): refaz até 2×; na 3ª reprovação, reenquadra (plano aberto/silhueta) ou BLOQUEIO.",
          "", "| Cena | Nota | Veredito | Próximo | Motivo |", "|---|---|---|---|---|"]
    for r in res:
        md.append(f"| {r['id']} | {r.get('nota', '—')} | {r['veredito']} | {r.get('proximo', '—')} | {r.get('motivo', '').replace('|', '/')} |")
    md.append("")
    for r in res:
        if "checklist" not in r:
            continue
        md += [f"## Cena {r['id']} · {r['veredito']} ({r['nota']}/10) · `{r['arquivo']}`", "",
               f"Fichas: {', '.join(r['entidades']) or '—'} · reprovações acumuladas: {r['reprovacoes']}", ""]
        md += [f"- {'✅' if x['ok'] else '❌'} {x['item']}" + (f": {x['obs']}" if x["obs"] else "") for x in r["checklist"]]
        if r["proibido_visto"]:
            md += ["", "**Proibido visto:** " + "; ".join(r["proibido_visto"])]
        if r["ajuste_prompt"]:
            md += ["", f"**Ajuste no prompt:** {r['ajuste_prompt']}"]
        md.append("")
    open(os.path.join(saida, "LORE-IMAGENS.md"), "w", encoding="utf-8").write("\n".join(md))
    json.dump({"pasta": rel(a.pasta), "modelo": juiz.modelo_real, "custo_usd": round(juiz.custo, 4), "contagem": n,
               "resultado": res, "historico": hist}, open(hist_arq, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"[lore_check] imagens: passa {n['passa']} · refaz {n['refaz']} · US$ {juiz.custo:.3f} → "
          f"{os.path.join(saida, 'LORE-IMAGENS.md')}", file=sys.stderr)
    sys.exit(0 if n["passa"] == len(res) else 2)


def modo_fichas(a):
    fichas = ler_fichas(a.canal)
    for fid, fi in fichas.items():
        print(f"{fid:24s} {fi['tipo']:10s} {fi['certeza']:8s} {', '.join(fi['nomes'])}")
    print(f"{len(fichas)} fichas", file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="modo", required=True)
    p = sub.add_parser("prompts")
    p.add_argument("cenas")
    i = sub.add_parser("imagens")
    i.add_argument("cenas")
    i.add_argument("pasta")
    i.add_argument("--rodada", type=int)
    f = sub.add_parser("fichas")
    for s in (p, i, f):
        s.add_argument("--canal", required=True)
    for s in (p, i):
        s.add_argument("--video", type=int)
        s.add_argument("--saida")
        s.add_argument("--modelo", default="opus")
        s.add_argument("--so")
    p.add_argument("--gravar-corrigido")
    a = ap.parse_args()
    try:
        {"prompts": modo_prompts, "imagens": modo_imagens, "fichas": modo_fichas}[a.modo](a)
    except A.TetoExcedido as e:
        print(f"[lore_check] {e}", file=sys.stderr)
        sys.exit(4)


if __name__ == "__main__":
    main()
