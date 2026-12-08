#!/usr/bin/env python3
"""relatorios_midia.py: gera licencas.md e midia/DOCS.md a partir de midia/clips.json, midia/docs_pos.json e
midia/docs_src/commons/commons.json (fonte única: rode de novo se os recortes mudarem)."""
import json, os, collections
V = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(f"{V}/midia/clips.json")); D = json.load(open(f"{V}/midia/docs_pos.json"))
F = json.load(open(f"{V}/midia/docs_src/commons/commons.json"))
FOTO_ITEM = {"gilbert_kit_pd": "1-gilbert", "gilbert_kit_bysa": "1-gilbert", "gilbert_kit_wwii": "1-gilbert", "gilbert_kit_open": "1-gilbert", "furbies_2006": "5-furby", "nsa_hq": "5-furby"}
ter = sum(x["dur"] for x in C if x["tipo"] == "terceiro"); lib = sum(x["dur"] for x in C if x["tipo"] == "liberado")
L = ["# Licenças: come-again/003-christmas-toys (material de vídeo real, documentos e fotos)", "",
 "Rascunho gerado por `tools/relatorios_midia.py` em 08/12/2026 (licenças conferidas em 08/12/2026: campo `license` do `.info.json` do yt-dlp para o YouTube, `archive.org/metadata` para o Internet Archive, API do Wikimedia Commons para as fotos). Custo pago: US$ 0. Brutos fora do git em `midia/brutos/` (liberado), `midia/terceiros/` e `midia/docs_src/`, com `.info.json`/`.meta.json` junto. Política: `canais/come-again/biblia/fair-use.md`. Recortes sem áudio (`-an`), H.264, tarja preta removida por `cropdetect`, largura nativa (máx. 1920; mín. 640). Recorte dos vídeos da CPSC com cartela lateral (Aqua Dots, ímãs): só a área do produto, 4:3.",
 "", f"**Totais:** {len(C)} recortes ({sum(1 for x in C if x['tipo']=='liberado')} liberados = {lib:.1f} s; {sum(1 for x in C if x['tipo']=='terceiro')} de terceiros = **{ter:.1f} s de terceiro disponíveis**; teto do vídeo de 15 min: 150 s, meta ≤ 90 s, então o storyboard escolhe). {len(D)} documentos + {len(F)} fotos de arquivo.", "",
 "**Critério de tipo:** liberado = CPSC no YouTube com CC BY (crédito obrigatório + aviso da CPSC na descrição), obra federal (AEC, Signal Corps/NARA, Universal Newsreel doado ao governo), filme com marca PD no item do Internet Archive; terceiro = comerciais de marca, telejornal local, vídeo de museu (≤ 5 s cada, sem áudio, `VideoCheio` com `moldura: true`, narração comentando).", "",
 "## Vídeo", "", "| arquivo | item | o que mostra | in–out do original | dur | resolução | link | dono, ano | tipo | licença | crédito em tela | consulta |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for x in C:
    L.append(f"| `{x['arquivo']}` | {x['item']} | {x['mostra']} | {x['inout']} | {x['dur']} s | {x['largura']}×{x['altura']} | {x['link']} | {x['origem']} | **{x['tipo']}** | {x['licenca']} | {x['cred']} | {x['licenca_conferida']} |")
L += ["", "## Documentos (domínio público, obra do governo dos EUA, 17 U.S.C. §105)", "", "| arquivo | item | documento | frase grifada | link |", "|---|---|---|---|---|"]
for k, v in D.items():
    L.append(f"| `{k}` | {v['item']} | {v['fonte'].split('. ')[0]} | \"{v['frase']}\" | {v['fonte'].split(' ')[-1]} |")
L += ["", "## Fotos de arquivo (Wikimedia Commons)", "", "| arquivo | item | foto | autor | licença | crédito em tela | link |", "|---|---|---|---|---|---|---|"]
for k, v in F.items():
    cred = f"Photo: {v['autor'].split(chr(10))[0][:40]}, {v['licenca']}" if v["licenca"] != "Public domain" else f"Photo: {v['autor'][:40]} (public domain)"
    L.append(f"| `{v['png']}` | {FOTO_ITEM[k]} | {v['titulo'][5:]} ({v['png_wh'][0]}×{v['png_wh'][1]}) | {v['autor'][:60]} | {v['licenca']} | {cred} | {v['pagina']} |")
L += ["", "Fotos CC BY-SA 4.0 exigem crédito + link da licença na descrição (share-alike vale para a foto, não para o vídeo inteiro; uso como está, sem obra derivada além do recorte/zoom). A foto `foto_nsa_hq.png` é obra da NSA (PD)."]
open(f"{V}/licencas.md", "w").write("\n".join(L) + "\n")
M = ["# DOCS: imagens de documentos reais do 003-christmas-toys", "",
 "Imagens em `public/img/`, caixa do grifo (normalizada 0–1: x0, y0, x1, y1) em `midia/docs_pos.json`, originais em `midia/docs_src/`. Gerado por `tools/docs.py` (PDF govinfo com PyMuPDF; comunicados da CPSC renderizados do Wayback Machine, snapshot 2008, com o Chromium do Hermes em escala 2×). Todos são cópias de páginas reais (nenhum composto/retipografado). Largura ≥ 1600 px. Domínio público (obras do governo dos EUA). Custo: 0.", "",
 "| arquivo | item | documento | frase grifada | largura×altura |", "|---|---|---|---|---|"]
for k, v in D.items():
    M.append(f"| {k} | {v['item']} | {v['fonte'].split('. ')[0]} | \"{v['frase']}\" | {v['w']}×{v['h']} |")
M += ["", "## Fontes", ""] + [f"- `{k}`: {v['fonte']}" for k, v in D.items()]
M += ["", "## Fotos de arquivo (não são documentos; mesma pasta)", ""] + [f"- `{v['png']}`: {v['titulo'][5:]}, {v['autor'][:60]}, {v['licenca']}, {v['pagina']}" for v in F.values()]
M += ["", "## Observações",
 "- cpsc.gov bloqueia a VPS: os comunicados vieram do Wayback (`web.archive.org/web/2008id_/http://www.cpsc.gov:80/cpscpub/prerel/prhtmlNN/NNNNN.html`); o texto e o número do release foram conferidos com a API SaferProducts (`saferproducts.gov/RestWebServices/Recall`).",
 "- O release 97-055 no Wayback é a versão revisada de 09/05/2005 (o topo diz 'Originally issued January 6, 1997'); o texto do anúncio é o de 1997.",
 "- `doc_cpsc_2007_aquadots.png` mostra, no pé, parte da foto do produto da página original.",
 "- O Federal Register de 1977 é digitalização (fundo amarelado, fímbria da coluna vizinha).",
 "- PyMuPDF e Playwright instalados fora do repo em `~/cache/tmp/pylib003` (nada no sistema)."]
open(f"{V}/midia/DOCS.md", "w").write("\n".join(M) + "\n")
by = collections.defaultdict(lambda: collections.Counter())
for x in C: by[x["item"]][x["tipo"]] += 1; by[x["item"]]["s_" + x["tipo"]] += x["dur"]
for k, v in D.items(): by[v["item"]]["docs"] += 1
for k in F: by[FOTO_ITEM[k]]["fotos"] += 1
for k in sorted(by): print(k, dict(by[k]))
print("terceiro s", round(ter, 1), "liberado s", round(lib, 1))
