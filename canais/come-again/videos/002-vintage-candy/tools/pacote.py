"""Pacote de entrega do 002: entrega/ (video.mp4, legendas.srt, capitulos.json, thumbs, comparativo, youtube.txt, descricao.txt, comentario-fijado.txt)."""
import json, os, re, shutil, subprocess
from collections import OrderedDict
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); E = f"{AQ}/entrega"; os.makedirs(E, exist_ok=True)
# ---- arquivos
for n in "ABC":
    shutil.copy(f"{AQ}/thumbs/thumb-{n}.jpg", f"{E}/thumbnail-{n}.jpg"); shutil.copy(f"{AQ}/thumbs/thumb-{n}-vibrante.jpg", f"{E}/thumbnail-{n}-vibrante.jpg")
shutil.copy(f"{E}/thumbnail-A.jpg", f"{AQ}/out/thumbnail.jpg"); shutil.copy(f"{AQ}/out/legendas.srt", f"{E}/legendas.srt")
if not os.path.exists(f"{E}/video.mp4") or os.path.getsize(f"{E}/video.mp4") != os.path.getsize(f"{AQ}/out/video.mp4"):
    shutil.copy(f"{AQ}/out/video.mp4", f"{E}/video.mp4")
# ---- comparativo
g = Image.new("RGB", (3 * 640 + 40, 2 * 360 + 3 * 20 + 40), "#15121C"); d = ImageDraw.Draw(g); f = ImageFont.truetype(f"{AQ}/public/fonts/Anton-Regular.ttf", 28)
for i, n in enumerate("ABC"):
    for j, suf in enumerate(("", "-vibrante")):
        x, y = 10 + i * 650, 40 + j * 380; g.paste(Image.open(f"{E}/thumbnail-{n}{suf}.jpg").resize((640, 360)), (x, y))
    d.text((10 + i * 650, 6), f"{n}", font=f, fill="#FFD23F")
d.text((60, 6), "original (cima) × vibrante (baixo)", font=f, fill="white")
g.save(f"{E}/thumbs-comparativo.jpg", quality=88)
# ---- capítulos
cap = json.load(open(f"{AQ}/qa/capitulos.json")); out = []
def mmss(t): t = int(t); return f"{t // 60}:{t % 60:02d}"
for c in cap:
    t = re.sub(r"^No\.\s*\d+\s*", "", c["titulo"]).strip()
    out.append({"t": c["t"], "titulo": "Intro: a rule behind every candy" if t == "Intro" else t})
json.dump(out, open(f"{E}/capitulos.json", "w"), indent=1, ensure_ascii=False)
CH = "\n".join(f"{mmss(c['t'])} {c['titulo']}" for c in out)
# ---- créditos de vídeo (licencas.md)
linhas = [l for l in open(f"{AQ}/licencas.md").read().splitlines() if l.startswith("| `rv_")]
grupos = OrderedDict()
for l in linhas:
    c = [x.strip() for x in l.strip("|").split("|")]
    link, dono, tipo = c[3], c[4], re.sub(r"\*", "", c[5]); grupos.setdefault(link, (dono, tipo))
F_PD, F_FU = [], []
for link, (dono, tipo) in grupos.items():
    dono = re.sub(r"\s*\(vídeo.*$", "", dono); dono = re.sub(r";\s*acervo.*$", "", dono); dono = re.sub(r"\s*\(material moderno.*$", "", dono)
    for a, b in (("vídeo ", "video "), ("Filme ", "Film "), ("filme ", "film "), ("; arquivo no Commons 2013", ""), ("(produtora não identificada)", "(producer unidentified)"), ("(patrocinador Hershey)", "(sponsored by Hershey)"), ("c. anos 1930", "c. 1930s"), ("c. anos 1970", "c. 1970s"), ("c. anos 1960–70", "c. 1960s–70s"),
                 (" (estimado)", ""), ("Comercial de TV da", "TV commercial,"), ("; produção Handy (Jam) Organization", ""), ("Kenneth A. Meyer Productions para a Confectionary Division da Beatrice Foods", "Kenneth A. Meyer Productions for the Confectionery Division of Beatrice Foods"),
                 ("abril de 1935", "April 1935"), (", s.d. (década de 1940, estimado)", ", 1940s"), ("(home movie ", "(home movie, "), ("Philip Medicus (home movie, \"Little Journey to Washington, D.C.\"), April 1935", "Philip Medicus, home movie \"Little Journey to Washington, D.C.\", April 1935")):
        dono = dono.replace(a, b)
    (F_FU if tipo == "terceiro" else F_PD).append(f"- {dono}: {link}" + (" (short excerpt, fair use)" if tipo == "terceiro" else " (public domain)"))
# ---- créditos de documentos (DOCS.md)
docs = open(f"{AQ}/midia/DOCS.md").read(); D = OrderedDict()
for m in re.finditer(r"^- `(doc_[^`]+)`: (?:(.*?): )?(https?://\S+)", docs, re.M): D.setdefault(m.group(3), m.group(1))
DOCL = [f"- {u}" for u in D]
NEXT = "[LINK DO 001: colar depois de publicar]"
DESC = f"""From a yellow penny candy in 1877 to red popcorn in 1955 and the candy corn still on shelves: ten sweets Americans really bought, what went wrong, and the exact rule each one forced, with the government documents on screen.
📺 Watch next: {NEXT}

CHAPTERS
{CH}

SOURCES & FOOTAGE CREDITS
Dates, quotes and numbers come from primary documents: the Pure Food and Drug Act (1906), Food Inspection Decision 76 (1907), FDA Notices of Judgment, the Federal Register, Statutes at Large, federal court opinions, the Boston Board of Health report (1877) and a 1964 House hearing. The full source list is available on request in the comments.
Documents shown (U.S. government works, court records and period books, public domain; some text re-typeset for legibility, marked on screen):
""" + "\n".join(DOCL) + """
Footage (credited on screen at every appearance, shown without its original audio):
""" + "Public domain / CC: " + "; ".join(re.sub(r"^- (.*?): https?://\S+.*$", r"\1", x) for x in F_PD) + ".\nExcerpts used under fair use (links):\n" + "\n".join(re.sub(r" \(short excerpt, fair use\)", "", x) for x in F_FU) + """
Illustrations are original artwork made for this video. Short archival excerpts are used for commentary and criticism."""
open(f"{E}/descricao.txt", "w").write(DESC + "\n")
COM = "Which one of these was in your candy jar? Tell me in the comments.\n📺 Watch next: " + NEXT + "\n"
open(f"{E}/comentario-fijado.txt", "w").write(COM)
YT = f"""# youtube.txt · come-again/002-vintage-candy · TESTAR E COMPARAR (A/B/C)

## TESTAR E COMPARAR: 3 pares (subir os 3; cada thumb tem 2 arquivos possíveis, original ou vibrante: escolha 1 por par)
| par | título | padrão do título | thumb (original) | thumb (vibrante) | padrão da thumb |
|---|---|---|---|---|---|
| A | The Most Dangerous Vintage Candy Ever Sold | fórmula 1 + recorte "Vintage" (controle) | thumbnail-A.jpg | thumbnail-A-vibrante.jpg | still-life-palavra ("lead.") |
| B | 10 Vintage Candies Regulators Caught Too Late | N + recorte + consequência | thumbnail-B.jpg | thumbnail-B-vibrante.jpg | grade-produtos |
| C | Vintage Candy and the Rules That Finally Stopped It | origem das regras (desvio declarado) | thumbnail-C.jpg | thumbnail-C-vibrante.jpg | cena-acao ("1¢") |
Comparativo lado a lado: `thumbs-comparativo.jpg`. Mesmo conceito e texto nas duas versões; só muda o tratamento (vibrante = fundo chapado vivo, objeto-adesivo, contorno grosso; REGRAS em `001-80s-toys/thumbs/v2-vibrante/REGRAS.md`).

## Título (padrão, par A)
The Most Dangerous Vintage Candy Ever Sold

## Descrição
{DESC}

## Comentário fixado
{COM}
## Tags
vintage candy, dangerous candy, candy history, food safety history, banned food dyes, FDA history, red dye no. 3, red dye no. 2, candy corn, penny candy, pulled from shelves, Pure Food and Drug Act, 1950s candy, old candy, food regulation

## Categoria
Education (27) · Idioma: English · Público: não é conteúdo para crianças ("not made for kids")

## Lembrete para o Rodrigo
1. Subir **PRIVADO** e conferir **"Verificações"** (Content ID/direitos) antes de publicar. Reivindicação num trecho → trocar o trecho e re-renderizar. Há 14 trechos de terceiros (filmes Prelinger/patrocinados: Hershey, Beatrice, Lucky Strike), todos ≤ 3 s, sem áudio, com crédito em tela.
2. Marcar o conteúdo alterado/sintético conforme o formulário do YouTube; o texto acima não menciona IA.
3. Anexar `legendas.srt`, as 3 thumbs (Testar e comparar; escolher original ou vibrante) e confirmar os capítulos (0:00 em ordem).
4. Trocar `{NEXT}` pelo link do 001 na descrição e no comentário fixado (o 001 ainda não foi publicado).
5. Registrar no banco o youtube_id e a data ao publicar.
"""
open(f"{E}/youtube.txt", "w").write(YT)
print(CH); print(len(DESC), "chars descrição"); print(F_FU)
