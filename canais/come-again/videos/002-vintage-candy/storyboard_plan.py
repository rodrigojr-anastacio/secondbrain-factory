"""Storyboard de come-again/002-vintage-candy (padrão B2 + REGRAS-002 §6). Chamado pelo roteiro.py (gerar(AQUI, blocos)).

Gera: storyboard.json, cenas.json (Codex cartoon, estilo do canal.yaml), cenas-foto.json (Codex foto vintage, --visual
canais/come-again/biblia/visual-foto.yaml), STORYBOARD.md, src/timeline-est.json (contrato de canais/come-again/remotion/README.md;
tempos ESTIMADOS pelas palavras: a etapa 2 ancora no Whisper) e midia/medicao-prevista.json (% de terceiros previsto).
Regras (biblia/visual.md + fair-use.md + REGRAS-002 §6): minuto 0 ≥ 28 trocas, depois ~22/min; ≥ 4 planos nos 10 s iniciais de
cada item; CartaoItem e selo SEM "No. N" (num=None); ponte com NextUp ≤ 2 s (objeto do próximo + 1 palavra de dano); fecho com o
cartão do 001; nenhum plano > 4 s; vídeo real em moldura (TVRetro/Polaroid) com crédito; terceiro ≤ 5 s e total ≤ 15–20%;
sem clipe de IA; still gerado nunca finge ser arquivo (ILLUSTRATION).
Mídia real: midia/clips.json + licencas.md (levantamento de 30/11/2026); docs em public/img/doc_*.png + midia/docs_pos.json (DOCS.md).
Stills reaproveitados do 001 (copiar na etapa 2 de ../001-80s-toys/public/img/): S06 jornais, S07 sala de audiência, S08 Capitólio,
S10 relatório do governo, S17 corredor de pronto-socorro, S20 mesa de comissão, S26 tribunal federal, S28 armazém de caixas.
"""
import json
from pathlib import Path

FPS = 30
META = (22, 25)
B2_IMGS = {"S06", "S07", "S08", "S10", "S17", "S20", "S26", "S28"}      # reuso do 001 (nome mantido p/ o gerar)

CENAS, FOTOS = {}, {}


def c(cid, prompt, obj=False):
    """Still cartoon do Codex (estilo do canal.yaml). obj=True: objeto isolado em fundo liso (recorte p/ ObjetoAnimado)."""
    if cid not in B2_IMGS and cid not in CENAS:
        extra = (", single isolated object centered on a plain flat light-grey background, nothing else in frame" if obj else
                 ", full-bleed illustration filling the entire frame edge to edge, no border, no frame, no people unless stated")
        CENAS[cid] = prompt + ", no brand names, no logos, no lettering anywhere, every label blank" + extra
    return cid + ".png"


def f(fid, prompt):
    """Still 'foto vintage' do Codex (visual-foto.yaml) → StillParallax com rótulo ILLUSTRATION."""
    FOTOS.setdefault(fid, prompt + ", no brand names, no logos, no lettering anywhere, no identifiable faces, full-bleed photo, no border")
    return fid + ".png"


# ───────────── stills ─────────────
JORNAIS, AUDIENCIA, CAPITOLIO, RELATORIO, PRONTO, MESA, TRIBUNAL, ARMAZEM = (x + ".png" for x in
                                                                             ("S06", "S07", "S08", "S10", "S17", "S20", "S26", "S28"))
# objetos (recorte)
BALA = c("O40", "a small pile of bright chrome-yellow round hard candy drops, glossy", obj=True)
POTE = c("O41", "an old glass candy-store jar with a metal lid full of bright chrome-yellow round hard candies", obj=True)
PORCO = c("O42", "a small solid milk-chocolate candy shaped like a little pig, glossy", obj=True)
PORCO_M = c("O43", "a small milk-chocolate candy shaped like a little pig, bitten open, half of a shiny copper one-cent coin embedded in the chocolate at the bite", obj=True)
MOEDA = c("O44", "a single shiny old copper one-cent coin seen at an angle, no readable text", obj=True)
OCA = c("O45", "a small hollow penny candy broken open with a tiny dull grey metal trinket inside", obj=True)
ABOBORA = c("O46", "a few bright orange pumpkin-shaped Halloween candies, glossy", obj=True)
MAQUINA = c("O47", "a vintage glass-globe gumball machine with a red metal base, the globe full of colorful gumballs mixed with many small shiny metal trinkets", obj=True)
BUGIG = c("O48", "a handful of tiny shiny metal trinkets: a little ring, a tiny boot, a small toy watch, a brooch", obj=True)
BOMBOM = c("O49", "a dark chocolate liquor-filled bonbon cut in half showing amber liquid inside, next to a small shot glass", obj=True)
CIGARRO = c("O50", "an open small white box of candy cigarettes, white sugar sticks with red painted tips, box completely blank", obj=True)
TONKA = c("O51", "a small pile of black wrinkled tonka beans", obj=True)
BARRA = c("O52", "a plain unwrapped milk chocolate bar broken into squares", obj=True)
PIPOCA = c("O53", "a bright red popcorn ball, sticky and glossy", obj=True)
CONFEITO = c("O54", "a small pile of round red candy-coated chocolate pieces, completely unmarked", obj=True)
SEM_VERM = c("O55", "a glass bowl of round candy-coated chocolates in brown, yellow, green, orange and tan, no red ones at all, unmarked", obj=True)
ROSA = c("O56", "a cupcake with bright cherry-pink frosting next to a few cherry-red candies", obj=True)
PIRULITO = c("O57", "a round swirl lollipop on a white stick", obj=True)
CORANTE = c("O58", "a small old glass laboratory bottle of bright orange dye powder with a cork", obj=True)
RATO = c("O59", "a white lab rat sitting in a small wire cage", obj=True)
TINTA = c("O60", "an open can of bright chrome-yellow paint with a brush resting on top", obj=True)
LARANJA = c("O61", "a whole orange with an unnaturally bright red-orange painted skin", obj=True)
# cenários
BALCAO = c("S40", "a 1900s candy store counter with rows of glass candy jars full of colorful penny candy, wooden shelves, warm light")
BOSTON = c("S41", "a cobblestone Boston street in the 1870s with brick shops and a small confectionery shop window, gas lamps")
LAB1877 = c("S42", "a 19th-century chemistry laboratory with glass flasks, a balance scale, test tubes and a microscope on a wooden bench")
CIDADES = c("S43", "a map-like illustration of several small 1880s American towns connected by railroad lines, each town drawn as a cluster of houses")
LOJA31 = c("S44", "a 1930s corner candy store shelf with small boxes of penny candy and a glass display case")
ESCOLA = c("S45", "a 1930s brick schoolhouse with a small candy store on the street corner across from it, afternoon")
VARANDA = c("S46", "a 1950 Halloween night front porch with glowing jack-o-lanterns and a bowl of orange candy, no people")
HOTEL = c("S47", "a 1950s hotel conference room with rows of empty chairs and a lectern with a microphone, Chicago skyline through the window")
NORFOLK = c("S48", "a 1950s small-town corner store front with two glass-globe gumball machines by the door, harbor cranes far behind")
FABRICA = c("S54", "a 1950s candy factory floor with big copper kettles and conveyor belts of colorful candies, nobody around")
LABFDA = c("S55", "a 1950s government food laboratory with test tubes, colored dye samples in flasks and rows of small animal cages, nobody around")
CHICAGO = c("S50", "a 1935 Chicago street at night with a small candy shop under an elevated train track, glowing window")
BAR = c("S51", "a 1930s wooden bar counter with a box of chocolates and a small shot glass, dim warm light, nobody around")
PRADARIA = c("S52", "the North Dakota prairie in 1953 with a tall art deco state capitol tower on the horizon under a big sky")
DROGARIA = c("S53", "a 1950s drugstore candy counter with small blank candy boxes and a soda fountain, nobody around")
SALA_NATAL = c("S56", "a 1955 living room in December with a decorated tree and a bowl of bright red popcorn balls on a coffee table, no people")
POMAR = c("S57", "an orange grove with trees full of oranges under a blue sky")
CORREDOR76 = c("S58", "a 1976 supermarket candy aisle with shelves of colorful candy bags, all packaging blank")
CAMPUS = c("S59", "a 1980s university campus lawn with brick buildings and a small table with a blank hand-painted banner, nobody around")
VITRINE = c("S60", "a modern bakery display case with pink frosted cupcakes, cookies and bright cherry-red candies")
AGENCIA = c("S61", "a modern government office campus with glass buildings and a flag pole, daytime")
COZINHA = c("S62", "a 1950s kitchen table with a plain chocolate bar, a few tonka beans and a cookbook, warm light, no people")
TUDO = c("S63", "an old candy store counter covered with vintage candies: yellow drops, a chocolate pig, orange pumpkin candies, a gumball machine, liquor chocolates, candy cigarettes, a red popcorn ball, red candy-coated chocolates")
# foto vintage (StillParallax, rótulo ILLUSTRATION)
F_POTE = f("F20", "a glass candy jar full of bright chrome-yellow hard candy drops on a worn wooden store counter, 1900s, soft window light")
F_PORCO = f("F21", "1930s American corner store candy counter, glass jars softly blurred behind, in sharp focus a milk-chocolate candy shaped like a little pig, bitten open, half of a shiny copper one-cent coin embedded at the bite, crumpled gold foil and a paper candy cup under it, crumbs on the counter, no people, no hands")
F_ABOBORA = f("F22", "a bowl of bright orange Halloween candies on a porch step at night next to a carved jack-o-lantern, 1950")
F_MAQUINA = f("F23", "a vintage glass-globe gumball machine full of gumballs and small metal trinkets outside a 1950s store, no people")
F_BOMBOM = f("F24", "an open 1930s box of liquor-filled chocolates next to a small shot glass on a bar counter, dim light, no people")
F_CIGARRO = f("F25", "a small blank box of candy cigarettes with red-tipped sugar sticks on a 1950s drugstore counter, no people")
F_BARRA = f("F26", "a plain chocolate bar and a few black tonka beans on a 1950s kitchen table, warm light, no people")
F_PIPOCA = f("F27", "a bowl of bright red popcorn balls on a coffee table next to a Christmas tree, 1955, no people")
F_SEMVERM = f("F28", "a glass bowl of candy-coated chocolates with no red ones on a 1970s kitchen counter, no people")
F_ROSA = f("F29", "pink-frosted cupcakes and cherry-red candies in a bakery case, present day, no people")


# ───────────── tipos de plano ─────────────
def P(tipo, peso=1.0, rots=None, **props):
    return dict(tipo=tipo, peso=peso, rotulos=rots or [], props=props)


def R(txt, x=0.62, y=0.30, cor="amarelo", t=0.25, rot=-4):
    return dict(txt=txt, x=x, y=y, cor=cor, t=t, rot=rot)


CLIPS = {}


def tv(clip, peso=1.0, rots=None, legenda=None, moldura="TVRetro"):
    """Vídeo real em moldura (TVRetro ou Polaroid). Duração travada em ≤ dur do recorte (e ≤ 5 s se terceiro)."""
    p = P(moldura, peso, rots, clip=clip, legenda=legenda)
    p["clip"] = clip
    return p


def kb(img, peso=1.0, rots=None, de=(0.5, 0.5, 1.05), para=(0.55, 0.48, 1.18), cred="Illustration"):
    return P("KenBurns", peso, rots, img=img, de=list(de), para=list(para), cred=cred)


def sp(img, peso=1.0, rots=None):
    return P("StillParallax", peso, rots, img=img, rotulo_ia="ILLUSTRATION")


_ASP = json.loads((Path(__file__).resolve().parent / "midia" / "aspectos.json").read_text()) if (Path(__file__).resolve().parent / "midia" / "aspectos.json").exists() else {}


def obj(objeto, fundo, anim="pulsar", peso=1.0, rots=None):
    extra = {}
    a = _ASP.get(objeto)
    if a and anim != "cair-cravar":          # objeto largo: caixa com a proporção real e tamanho que caiba (ObjetoAnimado assumia 0,36)
        extra = dict(aspecto=a, escala=round(min(0.95, 1250 / (700 * a)), 3))
    return P("ObjetoAnimado", peso, rots, objeto=objeto, fundo=fundo, anim=anim, **extra)


def doc(img, carimbo, peso=1.2, rots=None, cred=None, palavra=None):
    return P("DocGrifo", peso, rots, img=img, carimbo=carimbo, grifo=palavra, cred=cred or "Source: Federal Register (public domain)",
             docs_pos_ref=img)


def num(ate, rotulo, sub, peso=1.0, rots=None, prefixo="", sufixo=""):
    return P("Numero", peso, rots, de=0, ate=ate, rotulo=rotulo, sub=sub, prefixo=prefixo, sufixo=sufixo)


def dat(linhas, fundo="#15121C", peso=1.0, rots=None):
    return P("Datilo", peso, rots, linhas=linhas, fundo=fundo)


def lt(marcos, peso=1.1, rots=None, titulo=None):
    return P("LinhaTempo", peso, rots, marcos=marcos, titulo=titulo)


def cx(itens, peso=1.0, rots=None, titulo=None):
    return P("CheckX", peso, rots, itens=itens, titulo=titulo)


def pol(img, legenda, peso=0.9, rots=None, rot=4):
    return P("Polaroid", peso, rots, img=img, legenda=legenda, rot=rot, cred="Illustration")


def bp(modo, cotas, peso=1.0, rots=None, fase=None):
    return P("Blueprint", peso, rots, modo=modo, cotas=cotas, fase=fase)


def grade(total, marcados, peso=1.0, rots=None, icone="crianca"):
    return P("Grade", peso, rots, total=total, marcados=marcados, icone=icone)


def cartao(n, nome, anos, selo, fundo, img=None):
    return P("CartaoItem", 1.1, [], num=n, nome=nome, anos=anos, selo=selo, fundo=fundo, img=img)




def nextup(img, palavra, peso=0.6):
    """Ponte (REGRAS-002 §20): NextUp ≤ 2 s com o objeto do próximo item + 1 palavra de dano."""
    return P("NextUp", peso, [], texto="NEXT UP", img=img, palavra=palavra, fita=True)


def card(nome, anos, selo, fundo, img):
    """CartaoItem SEM número (REGRAS-002 §19): num=None; a etapa 2 esconde o 'No.' no componente e no selo."""
    return cartao(None, nome, anos, selo, fundo, img=img)


FR = "Source: Federal Register, {} (public domain)"
NJ = "Source: FDA Notices of Judgment, {} (public domain)"
ST = "Source: U.S. Statutes at Large, {} (public domain)"

# ───────────── planos por bloco ─────────────
PL = {
 # HOOK (≥ 8 planos em 12 s; a bala amarela da Thumb A nos 3 primeiros segundos; o porquinho da Thumb C num plano, sem ser nomeado)
 "H1": [tv("rv_candyfactory_c.mp4", 0.4), obj(POTE, "carvao", "pulsar", 0.5, [R("lead.", 0.30, 0.30, "amarelo")]), obj(MAQUINA, "memphis", "balancar", 0.6, [R("SWALLOW?", 0.66, 0.26, "vermelho")]),
        obj(BUGIG, "papel", "girar", 0.4), sp(F_PORCO, 0.5), tv("rv_popcorn_b.mp4", 0.5), obj(PIPOCA, "memphis-magenta", "pulsar", 0.5, [R("196 SICK", 0.64, 0.26, "vermelho")]),
        P("TituloVideo", 0.9, [], texto="THE MOST DANGEROUS VINTAGE CANDY EVER SOLD", fita=True),
        cx([["LEAD", False], ["WHISKEY", False], ["DYE", False]], 0.5, [R("EACH ONE → A RULE", 0.5, 0.86, "ciano")])],
 # 1 · bala amarela com cromato de chumbo
 "Y1": [card("LEAD-YELLOW PENNY CANDY", "1870s–1906", "1¢ A HANDFUL", BALCAO, BALA), sp(F_POTE, 0.7, [R("1¢", 0.66, 0.26)]), tv("rv_candystore.mp4", 0.7),
        obj(POTE, "papel", "pulsar", 0.7, [R("WHY SO YELLOW?", 0.62, 0.74, "magenta")]), obj(TINTA, "memphis", "girar", 0.8, [R("PAINT.", 0.64, 0.26, "amarelo")])],
 "Y2": [obj(BALA, "memphis", "girar", 0.5), dat(["BOSTON.", "1877."], BOSTON, 0.9), kb(BOSTON, 0.9, [R("BOARD OF HEALTH", 0.62, 0.26, "ciano")]), kb(BALCAO, 0.8, [R("BAG AFTER BAG", 0.62, 0.74)]),
        kb(LAB1877, 1.0, [R("EDWARD S. WOOD · HARVARD CHEMIST", 0.55, 0.24)]), tv("rv_lab_b.mp4", 0.7, legenda="FOOD LAB, 1946")],
 "Y3": [tv("rv_lab.mp4", 0.6, legenda="CHEMIST AT WORK"), obj(TINTA, "carvao", "pulsar", 0.8, [R("CHROMATE OF LEAD", 0.6, 0.26, "amarelo")]), grade(3, 1, 0.9, [R("1 IN 3 MAKERS", 0.62, 0.2, "magenta")], icone="pessoa"),
        doc("doc_boston_1877.png", "BOSTON · MAY 1877", 1.3, cred="Source: Boston Board of Health, 1877 (public domain)"), obj(BALA, "memphis-roxo", "girar", 0.8, [R("POISON", 0.64, 0.26, "vermelho")])],
 "Y4": [kb(CIDADES, 0.8, [R("NOT JUST BOSTON", 0.62, 0.26)]), grade(40, 36, 1.0, [R("36 OF 40", 0.62, 0.16, "amarelo")], icone="pessoa"),
        doc("doc_battershall_1887.png", "U.S. SURVEY · 1887", 1.1, cred="Source: J. P. Battershall, 1887 (public domain)"), tv("rv_candystore_b.mp4", 0.6)],
 "Y5": [obj(BALA, "papel", "balancar", 0.8, [R("PEPPERMINTS", 0.62, 0.26)]), num(10, "PLASTER", "BY WEIGHT · BOSTON 1877", sufixo="%"), sp(F_POTE, 0.7, [R("CRUNCH.", 0.66, 0.74, "magenta")])],
 "Y6": [kb(CIDADES, 0.9, [R("NO FEDERAL LAW", 0.6, 0.26, "vermelho")]), cx([["CITY RULES", True], ["FEDERAL RULE", False]], 1.0), tv("rv_newspaper_b.mp4", 0.7)],
 "Y7": [tv("rv_capitol.mp4", 0.8), doc("doc_stat_1906_sec7.png", "LAW · JUNE 30, 1906", 1.4, cred=ST.format(1906)),
        lt([["1877", "BOSTON"], ["1906", "THE LAW"]], 1.0, [R("TOO LATE", 0.7, 0.22, "vermelho")]), obj(TINTA, "memphis", "pulsar", 0.7, [R("NAMED IN THE LAW", 0.62, 0.74)])],
 "Y8": [doc("doc_fid76_1907.png", "FID 76 · JULY 1907", 1.3, cred="Source: USDA Food Inspection Decisions, 1907 (public domain)"), tv("rv_typewriter.mp4", 0.7),
        P("Grade", 1.0, [R("7 'SAFE' COLORS", 0.6, 0.2, "ciano")], total=7, marcados=3, icone="pessoa"),
        dat(["REMEMBER THIS LIST."], "#15121C", 0.8)],
 "P1": [obj(BALA, "memphis-roxo", "girar", 0.7), nextup(OCA, "LEAD.")],
 # 2 · caixas de prêmio
 "K1": [card("PENNY PRIZE BOXES", "1931–1934", "SURPRISE INSIDE", LOJA31, OCA), tv("rv_candyfactory_c.mp4", 0.7), obj(OCA, "papel", "girar", 0.8, [R("1¢ + A PRIZE", 0.62, 0.26)]),
        kb(LOJA31, 0.8, [R("GREAT DEAL?", 0.62, 0.74, "magenta")]), obj(BUGIG, "memphis", "balancar", 0.6)],
 "K2": [dat(["CHARLESTON, S.C.", "1931."], LOJA31, 0.9), kb(LOJA31, 0.8, [R("SHIPPED TO FLORIDA", 0.62, 0.26)]), obj(OCA, "carvao", "pulsar", 1.0, [R("TRINKETS OF LEAD", 0.6, 0.74, "vermelho")]),
        tv("rv_inspector.mp4", 0.7, legenda="FEDERAL INSPECTORS")],
 "K3": [doc("doc_nj19528_lead.png", "GUILTY · JAN 1932", 1.3, cred=NJ.format(1932)), num(10, "FINE", "PUCKHABER BROS. · 1932", prefixo="$"),
        obj(OCA, "memphis-magenta", "girar", 0.7, [R("CHEAP.", 0.64, 0.26, "amarelo")]), tv("rv_courthouse.mp4", 0.6)],
 "K4": [dat(["LANCASTER, PA.", "R. F. KEPPEL & BRO."], LOJA31, 1.0), obj(PORCO, "papel", "balancar", 0.8, [R("PENNY CHOCOLATE PIGS", 0.6, 0.26)]),
        sp(F_PORCO, 1.0), obj(MOEDA, "carvao", "girar", 0.8, [R("A REAL CENT", 0.64, 0.74, "amarelo")])],
 "K5": [doc("doc_nj19339_cent.png", "SEIZED · DEC 1931", 1.3, cred=NJ.format(1932)), obj(PORCO_M, "memphis", "pulsar", 0.8, [R("DELETERIOUS", 0.62, 0.26, "vermelho")]),
        kb(ARMAZEM, 0.7, [R("DESTROYED", 0.62, 0.74, "vermelho")])],
 "K6": [tv("rv_inspector_b.mp4", 0.5), kb(ESCOLA, 0.9, [R("NEAR SCHOOLS", 0.62, 0.26)]), obj(OCA, "papel", "girar", 0.7, [R("BREAK & TAKE", 0.62, 0.74)]),
        num(234000, "A YEAR", "KEPPEL BREAK & TAKE SALES", prefixo="$"), tv("rv_candyfactory.mp4", 0.7), cx([["PRIZE", True], ["FREE CENT", True], ["NOTHING", True]], 0.9, titulo="LUCK OF THE DRAW")],
 "K7": [tv("rv_supremecourt.mp4", 0.8, legenda="SUPREME COURT"), doc("doc_scotus_1934_keppel.png", "SUPREME COURT · FEB 5, 1934", 1.4, cred="Source: U.S. Reports, 1934 (public domain)"),
        dat(["JUSTICE HARLAN STONE:", "“UNABLE TO PROTECT THEMSELVES.”"], "#15121C", 1.0), tv("rv_capitol_b.mp4", 0.6)],
 "K8": [cx([["COIN IN THE PIG", False], ["THE GAMBLE", False], ["THE CHOCOLATE", True]], 1.2), obj(PORCO, "memphis-roxo", "balancar", 0.8, [R("ONLY LEGAL PART", 0.6, 0.26, "verde")]),
        tv("rv_chocolate_b.mp4", 0.6)],
 "P2": [obj(MOEDA, "papel", "girar", 0.6), nextup(ABOBORA, "SICK.")],
 # 3 · doce laranja de Halloween (Orange No. 1)
 "O1": [card("HALLOWEEN ORANGE CANDY", "1950–1955", "TOO ORANGE", VARANDA, ABOBORA), tv("rv_halloween.mp4", 0.7), sp(F_ABOBORA, 0.8),
        dat(["CERTIFIED.", "BATCH BY BATCH."], "#15121C", 0.8), obj(CORANTE, "memphis", "pulsar", 0.8, [R("NO LIMIT", 0.64, 0.26, "vermelho")])],
 "O2": [dat(["FALL, 1950."], VARANDA, 0.8), kb(VARANDA, 0.9, [R("KIDS GOT SICK", 0.6, 0.26, "vermelho")]), num(2, "OF THE CANDY WAS DYE", "UP TO · FDA", sufixo="%"),
        obj(ABOBORA, "papel", "girar", 0.8), tv("rv_halloween_b.mp4", 0.6)],
 "O3": [doc("doc_fid76_1907.png", "ORANGE I · 1907", 1.2, cred="Source: USDA Food Inspection Decisions, 1907 (public domain)"), obj(CORANTE, "carvao", "pulsar", 0.8, [R("ORANGE No. 1", 0.62, 0.26, "amarelo")]),
        cx([["ON THE 'SAFE' LIST", True]], 0.7)],
 "O4": [kb(HOTEL, 0.9, [R("CHICAGO · 1954", 0.62, 0.26)]), dat(["WALTON WHEELER JR.", "ELI LILLY"], HOTEL, 1.0),
        dat(["“A MERE HALLOWEEN", "STOMACH ACHE”"], "#FFD23F", 1.1), tv("rv_typewriter_b.mp4", 0.6), obj(ABOBORA, "memphis-magenta", "balancar", 0.7)],
 "O5": [tv("rv_lab.mp4", 0.8, legenda="GOVERNMENT LAB"), tv("rv_ratlab.mp4", 0.8), obj(RATO, "papel", "pulsar", 0.8, [R("ALL DIED EARLY", 0.62, 0.74, "vermelho")]),
        dat(["“POLITE VERSION.”"], "#15121C", 0.7)],
 "O5b": [doc("doc_fr_1955_orange_illness.png", "FINDING 9 · 1955", 1.4, cred=FR.format(1955)), kb(LABFDA, 0.9, [R("THE ONLY KNOWN CASE", 0.6, 0.26)]),
         obj(ABOBORA, "carvao", "pulsar", 0.7, [R("EVIDENCE", 0.64, 0.74, "amarelo")])],
 "O6": [doc("doc_fr_1955_colors.png", "REMOVED · NOV 1955", 1.4, cred=FR.format(1955)), dat(["MARION FOLSOM", "HEALTH SECRETARY"], "#15121C", 0.8),
        dat(["TOXIC ≠ HARMLESS"], "#FFD23F", 0.8)],
 "O7": [tv("rv_halloween_b.mp4", 0.5), cx([["ORANGE No. 1", False], ["ORANGE No. 2", False], ["RED No. 32", False]], 1.1, titulo="OUT OF FOOD"), obj(PIPOCA, "memphis", "girar", 0.8, [R("HOLD THAT NAME", 0.6, 0.26, "magenta")]),
        tv("rv_popcorn.mp4", 0.6)],
 "P3": [obj(ABOBORA, "memphis-roxo", "girar", 0.7), tv("rv_candyfactory_b.mp4", 0.5), nextup(MAQUINA, "SWALLOWED.")],
 # 4 · bugigangas na máquina de chiclete (extremo A)
 "T1": [card("GUMBALL MACHINE TRINKETS", "1950–1966", "PRIZE INSIDE?", NORFOLK, MAQUINA), sp(F_MAQUINA, 0.8), obj(MAQUINA, "papel", "balancar", 0.8, [R("TURN THE CRANK", 0.62, 0.26)]),
        obj(BUGIG, "memphis", "girar", 0.8, [R("FREE BONUS?", 0.62, 0.74, "magenta")]), kb(NORFOLK, 0.8, [R("SAME CHUTE", 0.62, 0.26, "vermelho")])],
 "T2": [dat(["NORFOLK, VIRGINIA.", "1950."], NORFOLK, 0.9), tv("rv_inspector_b.mp4", 0.6), num(225, "PIECES OF GUM", "ONE MACHINE · 1950"),
        num(65, "TRINKETS", "MIXED IN"), obj(MAQUINA, "carvao", "pulsar", 0.7)],
 "T2b": [obj(BUGIG, "papel", "girar", 0.9, [R("RINGS · WATCHES · BOOTS", 0.58, 0.74)]), bp("teste", ["SAME CHUTE AS THE GUM"], 1.0), sp(F_MAQUINA, 0.7)],
 "T3": [tv("rv_courthouse_b.mp4", 0.7), doc("doc_nj17804_trinkets.png", "JUDGE BRYAN · FEB 1951", 1.4, cred=NJ.format(1951)),
        dat(["“EASILY ASPIRATED AND", "READILY SWALLOWED.”"], "#FFD23F", 1.0)],
 "T4": [tv("rv_typewriter_b.mp4", 0.5), kb(TRIBUNAL, 0.9, [R("APPEALS COURT", 0.62, 0.26)]), cx([["TOY INSIDE THE GUM", False], ["TOY NEXT TO THE GUM", True]], 1.1, titulo="ADULTERATED?"),
        dat(["“A LOCAL MATTER.”"], "#15121C", 0.8)],
 "T5": [tv("rv_candystore.mp4", 0.5), obj(MAQUINA, "memphis-magenta", "balancar", 0.8, [R("FEDERAL CASE", 0.3, 0.26, "vermelho")]), obj(BUGIG, "papel", "girar", 0.7, [R("TOWN'S PROBLEM", 0.62, 0.74)])],
 "T6": [doc("doc_hearing_1964.png", "FDA TO CONGRESS · 1964", 1.3, cred="Source: U.S. House hearing, 1964 (public domain)"), kb(AUDIENCIA, 0.8),
        obj(BUGIG, "carvao", "pulsar", 0.7, [R("SWALLOWED", 0.62, 0.26, "vermelho")])],
 "T7": [tv("rv_courthouse.mp4", 0.4), tv("rv_capitol_b.mp4", 0.6), doc("doc_stat_1966_embedded.png", "LAW · JUNE 29, 1966", 1.4, cred=ST.format(1966)),
        cx([["OBJECT EMBEDDED", False], ["LOLLIPOP STICK", True]], 1.0), obj(PIRULITO, "memphis", "girar", 0.6)],
 "T8": [obj(PORCO_M, "papel", "pulsar", 0.8, [R("1931 → 1966", 0.62, 0.26)]), lt([["1931", "COIN SEIZED"], ["1966", "THE RULE"]], 1.0, [R("35 YEARS TOO LATE", 0.66, 0.2, "vermelho")]),
        obj(PIRULITO, "memphis-roxo", "balancar", 0.7, [R("STICK: OK", 0.62, 0.74, "verde")])],
 "P4": [obj(MAQUINA, "memphis", "girar", 0.6), nextup(BOMBOM, "WHISKEY.")],
 # 5 · bombons de uísque (ninguém ferido)
 "W1": [tv("rv_candyfactory_b.mp4", 0.5), card("WHISKEY CHOCOLATES", "1935–1938", "5¢ A SHOT", BAR, BOMBOM), obj(BOMBOM, "papel", "girar", 0.7, [R("BY THE SHOT", 0.62, 0.26, "magenta")]), sp(F_BOMBOM, 0.7)],
 "W2": [dat(["CHICAGO.", "1935."], CHICAGO, 0.8), dat(["WILLARD CASTERLINE"], CHICAGO, 0.7), doc("doc_nj25271_whiskey.png", "LABEL · 1935", 1.4, cred="Source: FDA Notices of Judgment, 1936 (public domain; text reset)"),
        dat(["5¢ A SHOT", "NOT A CONFECTION", "NOT TO BE SOLD TO MINORS"], "#FFD23F", 1.1)],
 "W3": [doc("doc_stat_1906_sec7.png", "SPIRITUOUS LIQUOR · 1906", 1.2, cred=ST.format(1906)), obj(BOMBOM, "carvao", "pulsar", 0.8, [R("“A DRINK”", 0.62, 0.26)]),
        cx([["CANDY", False], ["DRINK?", True]], 0.8)],
 "W4": [tv("rv_supermarket.mp4", 0.5), kb(BAR, 0.9, [R("A FINGER FOR A NICKEL", 0.6, 0.26)]), obj(BOMBOM, "memphis-roxo", "balancar", 0.8, [R("CLASSY LOOPHOLE", 0.62, 0.74, "amarelo")]),
        tv("rv_chocolate.mp4", 0.6)],
 "W5": [tv("rv_courthouse.mp4", 0.6), num(15, "FINE", "PLUS COSTS · OCT 1935", prefixo="$"), dat(["GUILTY."], "#15121C", 0.6)],
 "W5b": [kb(CHICAGO, 0.8, [R("FOREST PARK, ILL.", 0.62, 0.26)]), dat(["“BOURBON CORDIALS”", "(NOT A CONFECTION)"], "#FFD23F", 1.0),
         num(25, "FINE", "NEW DEAL WHOLESALE LIQUOR CO.", prefixo="$"), sp(F_BOMBOM, 0.7), obj(BOMBOM, "papel", "girar", 0.6, [R("GOING RATE", 0.62, 0.74)])],
 "W6": [doc("doc_stat_1938_402d.png", "FOOD LAW · JUNE 25, 1938", 1.4, cred=ST.format(1938)), P("Numero", 1.0, [], de=0, ate=0.5, rotulo="ALCOHOL MAX", sub="FLAVORING EXTRACTS ONLY", sufixo="%", decimais=1),
        obj(BOMBOM, "memphis", "pulsar", 0.6)],
 "P5": [obj(BOMBOM, "memphis-magenta", "girar", 0.6), nextup(CIGARRO, "SMOKE.")],
 # 6 · cigarro de doce (ninguém ferido)
 "C1": [card("CANDY CIGARETTES", "1953–1967", "PRACTICE PACK", DROGARIA, CIGARRO), sp(F_CIGARRO, 0.8), tv("rv_cigarette_b.mp4", 0.6),
        obj(CIGARRO, "papel", "girar", 0.8, [R("HARMLESS?", 0.62, 0.26, "magenta")])],
 "C2": [tv("rv_newspaper_b.mp4", 0.5), kb(PRADARIA, 0.9, [R("NORTH DAKOTA · 1953", 0.6, 0.26)]), doc("doc_nd_1953_candycig.png", "BANNED · MARCH 14, 1953", 1.3, cred="Source: Laws of North Dakota, 1953 (public domain)"),
        dat(["SEN. E. C. STUCKE", "RETIRED DOCTOR"], PRADARIA, 0.8)],
 "C3": [dat(["“…A DESIRE TO PURCHASE", "GENUINE CIGARETTES.”"], "#FFD23F", 1.0), doc("doc_nd_1953_penalty.png", "$1,000 OR 90 DAYS", 1.2, cred="Source: Laws of North Dakota, 1953 (public domain)"),
        num(90, "DAYS IN JAIL", "MAXIMUM · ND 1953"), tv("rv_cigarette.mp4", 0.6)],
 "C4": [obj(CIGARRO, "memphis-magenta", "balancar", 0.8, [R("NOT KIDDING", 0.62, 0.26, "vermelho")]), kb(PRADARIA, 0.7)],
 "C5": [tv("rv_newspaper.mp4", 0.8, legenda="WIRE STORY"), kb(JORNAIS, 0.8, [R("LAUGHED AT", 0.62, 0.26, "magenta")])],
 "C5a": [doc("doc_nj17606_slackfill.png", "FDA · 1951", 1.3, cred=NJ.format(1951)), num(8, "IN A BOX FOR 12", "THE ONLY FEDERAL CASE"), obj(CIGARRO, "papel", "girar", 0.6, [R("NOT ENOUGH", 0.62, 0.74)])],
 "C5b": [tv("rv_lab_b.mp4", 0.5), kb(RELATORIO, 0.8, [R("26,000 ADULTS", 0.62, 0.26, "ciano")]), num(2, "AS LIKELY TO HAVE SMOKED", "PREV MED 2007 · ODDS RATIO 1.98", sufixo="×"),
         dat(["A LINK.", "NOT PROOF."], "#15121C", 0.8), tv("rv_supermarket.mp4", 0.6)],
 "C6": [lt([["1953", "BANNED"], ["1967", "VANISHED"]], 1.1), cx([["FEDERAL RULE", False]], 0.8), sp(F_CIGARRO, 0.7, [R("STILL SOLD", 0.62, 0.74)])],
 "P6": [obj(CIGARRO, "memphis", "girar", 0.6), nextup(TONKA, "LIVER.")],
 # 7 · chocolate com cumarina
 "V1": [tv("rv_candyfactory.mp4", 0.5), card("TONKA-FLAVORED CHOCOLATE", "1940–1954", "FAKE VANILLA", COZINHA, BARRA), sp(F_BARRA, 0.8), obj(TONKA, "papel", "girar", 0.8, [R("SMELLS LIKE VANILLA", 0.6, 0.26)]),
        tv("rv_chocolate_b.mp4", 0.6)],
 "V2": [obj(TONKA, "carvao", "pulsar", 0.8, [R("COUMARIN", 0.62, 0.26, "amarelo")]), kb(AUDIENCIA, 0.8, [R("HEARING · 1940", 0.62, 0.26, "ciano")]),
        cx([["OPTIONAL INGREDIENT", True]], 0.9, titulo="CHOCOLATE STANDARD"), tv("rv_candyfactory.mp4", 0.6)],
 "V3": [obj(BARRA, "papel", "balancar", 0.8, [R("MILK CHOCOLATE", 0.62, 0.26)]), cx([["MILK CHOCOLATE", True], ["SWEET CHOCOLATE", True], ["COCOA", True]], 1.0, titulo="COUMARIN ALLOWED"),
        kb(FABRICA, 0.8, [R("ON THE LIST", 0.62, 0.74, "magenta")]), tv("rv_chocolate.mp4", 0.6)],
 "V4": [tv("rv_lab.mp4", 0.7), kb(LABFDA, 0.8, [R("MAKERS' OWN TESTS", 0.62, 0.26)]), obj(RATO, "papel", "pulsar", 0.8, [R("LIVERS", 0.62, 0.74, "vermelho")]),
        dat(["COUMARIN:", "TOXIC IN LAB ANIMALS"], "#15121C", 0.9)],
 "V5": [dat(["“IT WILL NO LONGER BE", "SOLD FOR FOOD USE.”"], "#FFD23F", 1.1), obj(TONKA, "memphis-magenta", "girar", 0.7, [R("SELLERS QUIT", 0.62, 0.26)]),
        kb(MESA, 0.7, [R("NO 2ND OPINION", 0.62, 0.74)])],
 "V6": [doc("doc_fr_1954_coumarin.png", "MARCH 5, 1954", 1.4, cred=FR.format(1954)), dat(["OVETA CULP HOBBY", "HEALTH SECRETARY"], "#15121C", 0.8),
        obj(BARRA, "memphis", "pulsar", 0.6, [R("REMOVED", 0.62, 0.74, "verde")])],
 "V8": [lt([["1940", "ALLOWED"], ["1954", "OUT"]], 1.0, [R("14 YEARS", 0.68, 0.22, "vermelho")]), obj(TONKA, "papel", "girar", 0.6)],
 "P7": [obj(RATO, "memphis-roxo", "pulsar", 0.6), nextup(PIPOCA, "196 SICK.")],
 # 8 · pipoca com Red No. 32 (extremo B)
 "Q1": [tv("rv_popcorn.mp4", 0.5), card("RED-DYED POPCORN", "DEC 1955", "HOLIDAY RED", SALA_NATAL, PIPOCA), sp(F_PIPOCA, 0.8), tv("rv_popcorn_b.mp4", 0.6),
        cx([["RED No. 32 BANNED", True], ["BAN IN EFFECT", False]], 0.9)],
 "Q2": [doc("doc_fr_1955_colors.png", "SIGNED · NOV 1955", 1.1, cred=FR.format(1955)), num(90, "DAYS TO STOP", "THE CLOCK"),
        kb(SALA_NATAL, 0.8, [R("DECEMBER", 0.62, 0.26, "vermelho")]), num(196, "ACUTELY ILL", "ADULTS AND CHILDREN · DEC 1955"), obj(PIPOCA, "carvao", "pulsar", 0.7)],
 "Q3": [doc("doc_court_1956_popcorn.png", "2nd CIRCUIT · 1956", 1.3, cred="Source: U.S. Court of Appeals, 1956 (public domain; text reset)"), tv("rv_courthouse_b.mp4", 0.6),
        dat(["REOPEN THE HEARING?", "NO."], "#15121C", 0.9)],
 "Q3b": [lt([["NOV 10", "ORDER SIGNED"], ["DEC", "POPCORN"], ["FEB 1956", "IN EFFECT"]], 1.2), obj(PIPOCA, "papel", "girar", 0.7, [R("PROVED THE POINT", 0.6, 0.74)]),
         kb(SALA_NATAL, 0.7)],
 "Q3c": [tv("rv_inspector.mp4", 0.5), dat(["GEORGE LARRICK", "FDA COMMISSIONER"], "#15121C", 0.8), dat(["“HARMLESS IN THE AMOUNTS", "ORDINARILY CONSUMED”"], "#FFD23F", 1.1),
         cx([["NORMAL AMOUNTS", True], ["LARGE AMOUNTS", False]], 0.9), tv("rv_candyfactory_c.mp4", 0.6), obj(CORANTE, "memphis", "pulsar", 0.6)],
 "Q4": [obj(PIPOCA, "memphis-magenta", "balancar", 0.8, [R("STILL SICK", 0.62, 0.26, "vermelho")]), kb(PRONTO, 0.7)],
 "Q5": [tv("rv_ratlab.mp4", 0.7), num(2, "OF THE DIET", "RED No. 32 · RATS", sufixo="%"), obj(RATO, "papel", "pulsar", 0.8, [R("ABOUT A WEEK", 0.62, 0.74, "vermelho")]),
        sp(F_PIPOCA, 0.6)],
 "Q6": [tv("rv_courthouse.mp4", 0.6), dat(["AUGUST 1956.", "BAN UPHELD."], TRIBUNAL, 0.9), kb(POMAR, 0.8, [R("ORANGE SKINS ONLY", 0.6, 0.26)]),
        lt([["1956", "UPHELD"], ["1959", "GONE"]], 1.0)],
 "Q7": [obj(LARANJA, "papel", "girar", 0.8, [R("STILL ON YOUR ORANGE", 0.6, 0.26)]), tv("rv_supermarket_b.mp4", 0.6), num(196, "PEOPLE", "90 DAYS TOO LATE"),
        obj(PIPOCA, "carvao", "pulsar", 0.7, [R("TOO LATE", 0.62, 0.74, "vermelho")])],
 "P8": [obj(LARANJA, "memphis", "girar", 0.6), kb(LABFDA, 0.6), nextup(CONFEITO, "VANISHED.")],
 # 9 · Red No. 2 e o M&M vermelho
 "M1": [card("RED DYE No. 2", "1907–1976", "AMARANTH", CORREDOR76, CONFEITO), doc("doc_fid76_1907.png", "AMARANTH · 1907", 1.0, cred="Source: USDA Food Inspection Decisions, 1907 (public domain)"),
        tv("rv_mm_red.mp4", 0.6), obj(RATO, "papel", "pulsar", 0.7, [R("SOVIET STUDY", 0.62, 0.26, "ciano")]), dat(["BELIEVE IT?"], "#15121C", 0.6)],
 "M2": [dat(["JANUARY 1976.", "ALEXANDER SCHMIDT, FDA"], "#15121C", 1.0), doc("doc_fr_1976_red2.png", "RED No. 2 · FEB 1976", 1.3, cred=FR.format(1976)),
        tv("rv_ratlab.mp4", 0.6), obj(CONFEITO, "memphis", "girar", 0.7)],
 "M2b": [num(16, "YEARS", "TEMPORARY APPROVAL · 1960–1976"), num(15, "RENEWALS", "PER THE COURT"), dat(["“WE CAN'T SAY IT IS.”"], "#15121C", 0.8),
         kb(RELATORIO, 0.7)],
 "M3": [doc("doc_fr_1976_norecall.png", "NO RECALL", 1.3, cred=FR.format(1976)), kb(CORREDOR76, 0.8, [R("STILL ON SHELVES", 0.62, 0.26)])],
 "M3b": [doc("doc_fr_1976_red2.png", "41 FR 5823", 1.2, cred=FR.format(1976)), dat(["DATA DO NOT PERMIT", "A DETERMINATION OF SAFETY"], "#FFD23F", 1.0)],
 "M4": [tv("rv_typewriter.mp4", 0.5), dat(["ANITA JOHNSON", "PUBLIC CITIZEN"], "#15121C", 0.7), dat(["“IT IS A CHARADE.”"], "#FFD23F", 0.9)],
 "M5": [tv("rv_mm_red.mp4", 0.5), obj(SEM_VERM, "papel", "balancar", 0.9, [R("NO RED", 0.62, 0.26, "vermelho")]), sp(F_SEMVERM, 0.8), cx([["RED No. 2 INSIDE", False]], 0.8), tv("rv_supermarket.mp4", 0.5)],
 "M6": [kb(CAMPUS, 0.9, [R("PAUL HETHMON · 1982", 0.6, 0.26)]), dat(["SOCIETY FOR THE RESTORATION", "OF RED"], CAMPUS, 0.9),
        lt([["1976", "GONE"], ["1987", "BACK"]], 1.0), obj(CONFEITO, "memphis-magenta", "pulsar", 0.7, [R("BANNED BY NOBODY", 0.6, 0.74)])],
 "P9": [obj(CONFEITO, "memphis", "girar", 0.6), kb(VITRINE, 0.6), nextup(ROSA, "STILL IN.")],
 # 10 · Red No. 3 (o "consertado", em 2027)
 "E1": [tv("rv_candyfactory_c.mp4", 0.5), card("RED DYE No. 3", "1907–2027", "STILL HERE", VITRINE, ROSA), doc("doc_fid76_1907.png", "ERYTHROSIN · 1907", 1.0, cred="Source: USDA Food Inspection Decisions, 1907 (public domain)"),
        sp(F_ROSA, 0.7), obj(ROSA, "papel", "girar", 0.7, [R("CHERRY PINK", 0.62, 0.26, "magenta")])],
 "E2": [cx([["LIPSTICK", False], ["CANDY", True]], 1.0, titulo="RED No. 3 ALLOWED IN…"), tv("rv_ratlab.mp4", 0.6), obj(ROSA, "memphis", "pulsar", 0.6)],
 "E2b": [tv("rv_capitol.mp4", 0.5), kb(AGENCIA, 0.8, [R("1990s: “WE'LL BAN IT”", 0.6, 0.26)]), dat(["NEVER", "FOLLOWED THROUGH."], "#15121C", 0.7)],
 "E2c": [kb(RELATORIO, 0.8, [R("CONSUMER PETITION", 0.62, 0.26, "ciano")]), dat(["CENTER FOR SCIENCE", "IN THE PUBLIC INTEREST"], "#15121C", 0.9),
         cx([["DELANEY CLAUSE", True]], 0.8), kb(AGENCIA, 0.6)],
 "E3": [doc("doc_fr_2025_red3.png", "REVOKED · JAN 15, 2025", 1.3, cred=FR.format(2025)), lt([["2025", "REVOKED"], ["2027", "DEADLINE"]], 1.0)],
 "E3b": [doc("doc_fda_red3_list.png", "FDA · JAN 2025", 1.2, cred="Source: U.S. FDA, 2025 (public domain; text reset)"), kb(VITRINE, 0.8, [R("CHECK THE LABEL", 0.62, 0.26)]),
         dat(["RED 3 = ERYTHROSINE"], "#FFD23F", 0.8)],
 "E4": [dat(["FDA: MALE RATS ONLY.", "NOT HUMANS."], "#15121C", 1.0), cx([["CANCER IN RATS", True], ["LAW: ZERO TOLERANCE", True]], 1.0), obj(RATO, "papel", "pulsar", 0.6)],
 "E5": [lt([["1907", "IN"], ["2027", "OUT"]], 1.0, [R("120 YEARS", 0.68, 0.22, "vermelho")]), obj(ROSA, "memphis-magenta", "balancar", 0.6, [R("FINALLY.", 0.62, 0.74, "verde")])],
 # fecho (≤ 20 s): lição + cartão do 001
 "F1": [kb(TUDO, 0.9, [R("10 CANDIES · 10 FIXES", 0.6, 0.24)]), lt([["1906", "LEAD"], ["1934", "GAMBLE"], ["1955", "DYES"], ["1966", "TOYS"], ["2027", "RED 3"]], 1.1)],
 "F2": [obj(BALA, "memphis", "pulsar", 0.5), P("CartaoVideo", 1.6, [], titulo="THE MOST DANGEROUS 80s TOYS EVER SOLD", img="../001-80s-toys/thumbs/thumb-A.jpg",
                                                texto="WATCH NEXT", fita=True)],
}

FUNDO_ITEM = {1: BALCAO, 2: LOJA31, 3: VARANDA, 4: NORFOLK, 5: BAR, 6: DROGARIA, 7: COZINHA, 8: SALA_NATAL, 9: CORREDOR76, 10: VITRINE}
DIVIDIVEIS = {"KenBurns", "StillParallax", "Datilo", "ObjetoAnimado", "Blueprint"}

def gerar(AQUI, blocos):
    clips = {c["arquivo"]: c for c in json.loads((AQUI / "midia" / "clips.json").read_text())} if (AQUI / "midia" / "clips.json").exists() else {}
    docs_pos = json.loads((AQUI / "midia" / "docs_pos.json").read_text()) if (AQUI / "midia" / "docs_pos.json").exists() else {}
    falta = [b["id"] for b in blocos if b["id"] not in PL]
    if falta:
        raise SystemExit(f"blocos sem planos: {falta}")
    sb, t = [], 0.0
    for b in blocos:
        planos = [dict(p, props=dict(p["props"])) for p in PL[b["id"]]]
        planos.sort(key=lambda p: 0 if p["tipo"] == "CartaoItem" else 1)   # o cartão sempre abre o item
        dur_b = b["dur_est"]
        fixos = {}
        for i, p in enumerate(planos):
            if "clip" in p:
                cl = clips.get(p["clip"])
                lim = (cl["dur"] if cl else 3.0) - 0.05
                if cl and cl["tipo"] == "terceiro":
                    lim = min(lim, 5.0)
                fixos[i] = lim
        # distribui: clipe nunca passa da duração do recorte
        for _ in range(3):
            livres = [i for i in range(len(planos)) if i not in fixos or None]
            peso_tot = sum(planos[i]["peso"] for i in range(len(planos)))
            durs = [dur_b * p["peso"] / peso_tot for p in planos]
            excesso = [(i, durs[i] - fixos[i]) for i in fixos if durs[i] > fixos[i]]
            if not excesso:
                break
            resto = sum(e for _, e in excesso)
            for i, _ in excesso:
                durs[i] = fixos[i]
            outros = [i for i in range(len(planos)) if i not in dict(excesso)]
            pw = sum(planos[i]["peso"] for i in outros) or 1
            for i in outros:
                durs[i] += resto * planos[i]["peso"] / pw
            for i, _ in excesso:
                planos[i]["peso"] = durs[i] / dur_b * peso_tot
        # divide planos longos (> 4 s) em partes com enquadramento diferente
        final = []
        for p, d in zip(planos, durs):
            k = 1
            while d / k > 3.6:
                k += 1
            if k > 1 and p["tipo"] not in DIVIDIVEIS and d <= 3.95:
                final.append((p, d))
                continue
            if k > 1 and p["tipo"] not in DIVIDIVEIS:
                # componente que não se divide: o excedente vira KenBurns do mesmo bloco (fundo do item) ou cartão Datilo
                import math
                n_fill = math.ceil((d - 3.6) / 3.5)
                d_fill = max(d - 3.6, 1.3 * n_fill)
                final.append((p, d - d_fill))
                for _ in range(n_fill):
                    final.append((kb(FUNDO_ITEM.get(b["item"], BALCAO), 1.0, de=(0.42, 0.5, 1.1), para=(0.58, 0.46, 1.2)), d_fill / n_fill))
                continue
            for j in range(k):
                q = dict(p, props=dict(p["props"]), rotulos=p["rotulos"] if j == 0 else [])
                if q["tipo"] == "KenBurns" and j:
                    q["props"]["de"], q["props"]["para"] = [0.4 + 0.1 * j, 0.5, 1.12], [0.5, 0.45, 1.22]
                final.append((q, d / k))
        for n, (p, d) in enumerate(final):
            props = dict(p["props"])
            ref = props.pop("docs_pos_ref", None)
            if ref and ref in docs_pos:
                bx = docs_pos[ref].get("box")
                if bx:
                    props["docs_pos"] = [bx]
            fonte = "Remotion"
            if "clip" in p:
                cl = clips.get(p["clip"])
                props["cred"] = cl["cred"] if cl else "Source: [PENDENTE]"
                fonte = ("terceiro" if cl and cl["tipo"] == "terceiro" else "liberado") if cl else "PENDENTE"
            elif p["tipo"] == "DocGrifo":
                fonte = "documento"
            elif any(str(v).endswith(".png") and not str(v).startswith("doc_") for v in props.values()):
                fonte = "Codex+Remotion"
            sb.append(dict(id=f"{b['id']}-{n + 1}", bloco=b["id"], item=b["item"], tipo=p["tipo"], ini=round(t, 2), dur=round(d, 2),
                           fonte=fonte, rotulos=p["rotulos"], props=props))
            t += d
    total = t
    n = len(sb)
    n_rot = sum(len(p["rotulos"]) for p in sb)
    longos = [p["id"] for p in sb if p["dur"] > 4.0]
    seg = {}
    for p in sb:
        seg[p["fonte"]] = seg.get(p["fonte"], 0) + p["dur"]
    reais = [p for p in sb if p["fonte"] in ("liberado", "terceiro")]
    gaps, ult = [], 0.0
    for p in reais:
        gaps.append(round(p["ini"] - ult, 1))
        ult = p["ini"] + p["dur"]
    gaps.append(round(total - ult, 1))
    terc = [p for p in sb if p["fonte"] == "terceiro"]
    usados = {p["props"].get("clip") for p in sb if "clip" in p["props"]}
    stats = dict(duracao_est_s=round(total, 1), planos=n, rotulos=n_rot, trocas_por_min=round(n / (total / 60), 1),
                 algo_novo_a_cada_s=round(total / (n + n_rot), 2), planos_acima_4s=longos,
                 stills_codex_novos=len(CENAS), stills_foto=len(FOTOS), stills_b2_reuso=sorted(B2_IMGS),
                 segundos_por_fonte={k: round(v, 1) for k, v in seg.items()},
                 terceiros_s=round(sum(p["dur"] for p in terc), 1), terceiros_pct=round(100 * sum(p["dur"] for p in terc) / total, 1),
                 maior_terceiro_s=round(max([p["dur"] for p in terc] or [0]), 2),
                 liberado_pct=round(100 * seg.get("liberado", 0) / total, 1), documento_pct=round(100 * seg.get("documento", 0) / total, 1),
                 trechos_video_real=len(reais), intervalo_medio_video_real_s=round(total / max(1, len(reais)), 1),
                 maiores_buracos_s=sorted(gaps, reverse=True)[:5], clipes_unicos_usados=len(usados),
                 clipes_faltando=sorted(c for c in usados if c not in clips))
    (AQUI / "storyboard.json").write_text(json.dumps(dict(stats=stats, planos=sb), ensure_ascii=False, indent=1) + "\n")
    (AQUI / "cenas.json").write_text(json.dumps([dict(id=k, prompt=v) for k, v in CENAS.items()], ensure_ascii=False, indent=1) + "\n")
    (AQUI / "cenas-foto.json").write_text(json.dumps([dict(id=k, prompt=v) for k, v in FOTOS.items()], ensure_ascii=False, indent=1) + "\n")
    (AQUI / "midia" / "medicao-prevista.json").write_text(json.dumps(stats, ensure_ascii=False, indent=1) + "\n")
    # timeline (contrato do remotion/README.md), tempos estimados
    planos_tl, selo = [], []
    for p in sb:
        d = dict(id=p["id"], tipo=p["tipo"], from_=round(p["ini"] * FPS), dur=max(1, round(p["dur"] * FPS)),
                 rotulos=[dict(r, t=round(r["t"] * p["dur"] * FPS)) for r in p["rotulos"]], **p["props"])
        if p["tipo"] == "CartaoItem" or p["bloco"] in ("H1",):
            d["trans"] = "whip"
        planos_tl.append({k: v for k, v in d.items() if v is not None})
    itens = {}
    for p in sb:
        if p["item"]:
            itens.setdefault(p["item"], [p["ini"], p["ini"] + p["dur"]])
            itens[p["item"]][1] = p["ini"] + p["dur"]
    nomes = {b["item"]: b["nome"] for b in blocos if b["nome"]}
    for k, (a, z) in itens.items():
        selo.append(dict(de=round(a * FPS), ate=round(z * FPS), num=k, nome=nomes.get(k, "")))
    fim_hook = next(p["ini"] for p in sb if p["bloco"] == "Y1")
    tl = dict(fps=FPS, durationInFrames=round(total * FPS), planos=planos_tl,
              overlays=dict(letreiro=dict(texto="VINTAGE CANDY · PULLED FROM SHELVES · ", de=round(fim_hook * FPS), ate=round(total * FPS)), selo=selo))
    (AQUI / "src").mkdir(exist_ok=True)
    (AQUI / "src" / "timeline-est.json").write_text(json.dumps(tl, ensure_ascii=False) + "\n")
    # STORYBOARD.md
    L = ["# STORYBOARD · come-again/002-vintage-candy (padrão B2 + REGRAS-002)", "",
         "Gerado por `roteiro.py` + `storyboard_plan.py` (não edite à mão). Tempos **estimados** pelas palavras (a etapa 2 ancora no Whisper e recalcula). "
         "Fonte: `liberado` = CPSC CC BY / domínio público; `terceiro` = fair use (≤ 5 s, sem áudio, em moldura, narração por cima); "
         "`documento` = Federal Register/CFR/lei/decisão (domínio público); `Codex+Remotion` = still gerado (cartoon/foto vintage com rótulo ILLUSTRATION) animado; "
         "`Remotion` = componente desenhado em código. Licenças: `licencas.md`. Sem clipe de IA.", "", "## Números", "", "| | valor |", "|---|---|"]
    for k, v in stats.items():
        L.append(f"| {k} | {v} |")
    L += ["", "## Planos", "", "| # | tempo | tipo | conteúdo | rótulos | fonte |", "|---|---|---|---|---|---|"]
    for p in sb:
        pr = p["props"]
        keys = [k for k in ("nome", "texto", "legenda", "linhas", "img", "clip", "objeto", "fundo", "ate", "rotulo", "marcos", "itens", "carimbo", "modo", "cotas", "cred") if k in pr and pr[k] not in (None, "")]
        cont = "; ".join(f"{k}={pr[k]}" for k in keys[:5]).replace("|", "/")[:160]
        rot = " · ".join(r["txt"] for r in p["rotulos"])
        L.append(f"| {p['id']} | {p['ini']:.1f}–{p['ini'] + p['dur']:.1f} | {p['tipo']} | {cont} | {rot} | {p['fonte']} |")
    L += ["", "## Stills novos do Codex, cartoon (`cenas.json`, estilo do `canal.yaml`)", "", "| id | prompt |", "|---|---|"]
    L += [f"| {k} | {v[:150]} |" for k, v in CENAS.items()]
    L += ["", "## Stills foto vintage (`cenas-foto.json`, `--visual canais/come-again/biblia/visual-foto.yaml`, viram StillParallax com ILLUSTRATION)", "", "| id | prompt |", "|---|---|"]
    L += [f"| {k} | {v[:150]} |" for k, v in FOTOS.items()]
    L += ["", f"Reaproveitados do 001 (copiar na etapa 2 de ../001-80s-toys/public/img/): {', '.join(sorted(B2_IMGS))}."]
    (AQUI / "STORYBOARD.md").write_text("\n".join(L) + "\n")
    print(json.dumps(stats, ensure_ascii=False))
