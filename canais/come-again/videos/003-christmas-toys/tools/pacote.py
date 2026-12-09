"""Pacote de entrega do 003 (só pares A e C): entrega/ (video.mp4, legendas.srt, capitulos.json, thumbs, comparativo, youtube.txt, descricao.txt, comentario-fijado.txt)."""
import json, os, re, shutil
from collections import OrderedDict
AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); E = f"{AQ}/entrega"; os.makedirs(E, exist_ok=True)
for n in "AC":
    shutil.copy(f"{AQ}/thumbs/thumb-{n}.jpg", f"{E}/thumbnail-{n}.jpg")
shutil.copy(f"{E}/thumbnail-A.jpg", f"{AQ}/out/thumbnail.jpg"); shutil.copy(f"{AQ}/thumbs/thumbs-comparativo.jpg", f"{E}/thumbs-comparativo.jpg")
shutil.copy(f"{AQ}/out/legendas.srt", f"{E}/legendas.srt")
if not os.path.exists(f"{E}/video.mp4") or os.path.getsize(f"{E}/video.mp4") != os.path.getsize(f"{AQ}/out/video.mp4"):
    shutil.copy(f"{AQ}/out/video.mp4", f"{E}/video.mp4")
# ---- capítulos
cap = json.load(open(f"{AQ}/qa/capitulos.json")); out = []
def mmss(t): t = int(t); return f"{t // 60}:{t % 60:02d}"
for c in cap:
    t = re.sub(r"^No\.\s*\d+\s*", "", c["titulo"]).strip()
    out.append({"t": c["t"], "titulo": "Intro: ten toys under the tree" if t == "Intro" else t.title().replace("U-238", "U-238")})
json.dump(out, open(f"{E}/capitulos.json", "w"), indent=1, ensure_ascii=False)
CH = "\n".join(f"{mmss(c['t'])} {c['titulo']}" for c in out)
# ---- créditos de vídeo (só clipes usados na timeline)
tl = json.load(open(f"{AQ}/src/timeline.json")); cl = {c["arquivo"]: c for c in json.load(open(f"{AQ}/midia/clips.json"))}
usados = sorted({p["clip"] for p in tl["planos"] if p.get("clip")}); grupos = OrderedDict()
for a in usados:
    c = cl[a]; grupos.setdefault(c["link"], (c["origem"], c["tipo"], c["licenca"]))
TR = [("Telejornal local de dezembro de 1983 sobre a corrida às Cabbage Patch Kids (Wilkes-Barre, PA e Clifton, NJ), upload Retropond", "Local TV news report, December 1983, on the Cabbage Patch Kids rush (Wilkes-Barre, PA and Clifton, NJ), uploaded by Retropolis"),
      ("Telejornal local de dezembro de 1983 sobre a corrida às Cabbage Patch Kids (Wilkes-Barre, PA e Clifton, NJ), upload Retropolis", "Local TV news report, December 1983, on the Cabbage Patch Kids rush (Wilkes-Barre, PA and Clifton, NJ), uploaded by Retropolis"),
      (", comercial de TV ", ", TV commercial "), (", comercial ", ", TV commercial "), ("upload ", "uploaded by "), ("Nova York", "New York"), ("reportagem de", "report of"),
      ("espelho no Internet Archive do canal CBS 8 San Diego", "Internet Archive mirror of the CBS 8 San Diego channel"), ("(vídeo do museu)", "(museum video)"), ("filme de c. fim dos anos 1970", "film, c. late 1970s"),
      ("postado 2023", "posted 2023"), ("início dos anos 1970", "early 1970s"), ("anos 1970", "1970s"), ("Exército e Marinha", "Army and Navy"), ("obra federal", "U.S. government work"), ("p/ ", "for "), ("hot toys 1999", "hot toys report, 1999")]
F_PD, F_FU = [], []
for link, (orig, tipo, lic) in grupos.items():
    for a, b in TR: orig = orig.replace(a, b)
    if tipo == "terceiro": F_FU.append(f"- {orig}: {link}")
    elif "CC BY" in lic: F_PD.append(f"- {orig}: {link} (CC BY 3.0)")
    else: F_PD.append(f"- {orig}: {link} (public domain)")
# ---- fotos (Commons)
fotos = []
for l in open(f"{AQ}/licencas.md").read().splitlines():
    if l.startswith("| `foto_"):
        c = [x.strip() for x in l.strip("|").split("|")]; fotos.append(f"- {c[5]}: {c[6]}")  # crédito em tela + link
# ---- documentos
docs = open(f"{AQ}/midia/DOCS.md").read(); D = OrderedDict()
for m in re.finditer(r"^- `(doc_[^`]+)`: (?:(.*?): )?(https?://\S+)", docs, re.M): D.setdefault(m.group(3), m.group(1))
DOCL = [f"- {u}" for u in D]
NEXT = "[LINK DO 002: colar depois de publicar]"
PDN = "; ".join(re.sub(r"^- (.*?): https?://\S+.*$", r"\1", x) for x in F_PD)
CPSC_DOCS = [u for u in D if "cpsc.gov" in u or "archive.org" in u]
DOCS_GOV = [u for u in D if "govinfo.gov" in u]
FULL = "DOCUMENTS (U.S. government works, public domain)\n" + "\n".join(DOCL) + "\n\nPHOTOS (Wikimedia Commons)\n" + "\n".join(fotos) + "\n\nFOOTAGE: public domain / CC BY\n" + "\n".join(F_PD) + "\n\nFOOTAGE: fair use excerpts\n" + "\n".join(F_FU) + "\n"
open(f"{E}/creditos-completos.txt", "w").write(FULL)
DESC = f"""From a 1950 science kit with real uranium ore to craft beads pulled seven weeks before Christmas 2007: ten toys Americans really bought, what went wrong with each, and what changed afterward (sometimes nothing), with the government documents on screen.
📺 Watch next: {NEXT}

CHAPTERS
{CH}

SOURCES & CREDITS
Dates, quotes and numbers come from primary documents: CPSC press releases and warnings (cpsc.gov, via the Wayback Machine for the 1979-2008 releases), the Federal Register (govinfo.gov), U.S. Congress hearings (2007) and Public Law 110-314 (2008). Documents shown are U.S. government works (public domain).
Photos (Wikimedia Commons, credited on screen): Tiia Monto (public domain), National Security Agency (public domain), danieljordahl and Daniel Hartwig (CC BY 2.0, https://creativecommons.org/licenses/by/2.0/), Brstein and Atomicdragon136 (CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/).
Footage, credited on screen at every appearance and shown without its original audio. Public domain / CC BY 3.0 (U.S. Consumer Product Safety Commission videos): {PDN}.
Excerpts used under fair use, for commentary and criticism (links):
""" + "\n".join(F_FU) + """
Full list of document links, photo pages and footage sources: first comment.
Illustrations are original artwork made for this video."""
open(f"{E}/descricao.txt", "w").write(DESC + "\n")
COM = "Which of these was under your tree? Tell me in the comments.\n📺 Watch next: " + NEXT + "\n"
open(f"{E}/comentario-fijado.txt", "w").write(COM)
YT = f"""# youtube.txt · come-again/003-christmas-toys · TESTAR E COMPARAR (A/C)

## TESTAR E COMPARAR: 2 pares (subir os 2; o crivo r3 reprovou o par B, então o teste é A × C)
| par | título | padrão do título | thumb | padrão da thumb |
|---|---|---|---|---|
| A | The Most Controversial Christmas Toys Ever Made | fórmula "Most Controversial … Ever Made" (controle; o "Ever Sold" que você fixou existe idêntico no canal Recalled, 168 views) | thumbnail-A.jpg ("naughty list.") | still-life-palavra |
| C | 10 Christmas Toys That Went Horribly Wrong | N + desfecho | thumbnail-C.jpg ("WHO WRAPPED THIS?") | rosto-emocao (desvio declarado da bíblia; Papai Noel cartoon, sem criança) |
Comparativo a 320×180: `thumbs-comparativo.jpg`. Sinal contra o par A: "Deadliest Christmas Gifts" do ToyAutopsy teve 0,4× a mediana do canal.

## Título (padrão, par A)
The Most Controversial Christmas Toys Ever Made

## Descrição
{DESC}

## Comentário fixado
{COM}
(Postar também, em outro comentário, o conteúdo de `creditos-completos.txt`: lista completa de links de documentos, fotos e trechos.)

## Tags
christmas toys, controversial toys, toy recalls, toy safety history, pulled from shelves, cabbage patch kids, tickle me elmo, furby, power wheels, aqua dots, magnetix, gilbert atomic energy lab, CPSC, CPSIA, vintage toys, 1980s toys, 1990s toys, christmas history

## Categoria
Education (27) · Idioma: English · Público: não é conteúdo para crianças ("not made for kids")

## Lembrete para o Rodrigo
1. Subir **PRIVADO** e conferir **"Verificações"** (Content ID/direitos) antes de publicar. Reivindicação num trecho → trocar o trecho e re-renderizar. Há 45 trechos de terceiros (comerciais de marca e telejornais: WTOL, KFMB, telejornal de 1983 têm Content ID provável), todos ≤ 3 s, sem áudio, com crédito em tela.
2. Marcar o conteúdo alterado/sintético conforme o formulário do YouTube (voz sintética); o texto acima não menciona IA.
3. Anexar `legendas.srt`, as 2 thumbs (Testar e comparar) e confirmar os capítulos (0:00 em ordem).
4. Trocar `{NEXT}` pelo link do 002 na descrição e no comentário fixado (o 002 ainda não foi publicado).
5. Registrar no banco o youtube_id e a data ao publicar.
"""
open(f"{E}/youtube.txt", "w").write(YT)
print(CH); print(len(DESC), "chars descrição"); print(len(F_FU), "fontes de terceiros;", len(F_PD), "liberados;", len(fotos), "fotos")
