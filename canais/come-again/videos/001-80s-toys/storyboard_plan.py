"""Storyboard de come-again/001-80s-toys (padrão B2). Chamado pelo roteiro.py (gerar(AQUI, blocos)).

Gera: storyboard.json, cenas.json (Codex cartoon, estilo do canal.yaml), cenas-foto.json (Codex foto vintage, --visual
canais/come-again/biblia/visual-foto.yaml), STORYBOARD.md, src/timeline-est.json (contrato de canais/come-again/remotion/README.md;
tempos ESTIMADOS pelas palavras: a etapa 2 ancora no Whisper) e midia/medicao-prevista.json (% de terceiros previsto).
Regras (biblia/visual.md + fair-use.md): 22–25 trocas/min; nenhum plano > 4 s; vídeo real em moldura (TVRetro/Polaroid) com
crédito; terceiro ≤ 5 s e total ≤ 15–20%; sem clipe de IA; still gerado nunca finge ser arquivo (ILLUSTRATION).
Mídia real: midia/clips.json + licencas.md (levantamento de 29/11/2026); docs em public/img/doc_*.png (domínio público).
Stills da amostra B2 reaproveitados (copiar na etapa 2 de pesquisa/novo-canal-2026-11-28-produtos-vs-golpes/amostra-2min/remotion/public/img/):
C01 quintal, C02 parquinho, C04 caixa de lawn darts, C07 caixa de clackers, C08 gramado com dardos, C09 corredor de loja,
O01 dardo, O02 clackers.
"""
import json
from pathlib import Path

FPS = 30
META = (22, 25)
B2_IMGS = {"C01", "C02", "C04", "C07", "C08", "C09", "O01", "O02"}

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
QUINTAL, PATIO, CAIXA_D, CAIXA_C, GRAMA, LOJA_D, DARDO, CLACK = (x + ".png" for x in
                                                                   ("C01", "C02", "C04", "C07", "C08", "C09", "O01", "O02"))
QUARTO = c("S01", "a 1980s kid's bedroom with posters shapes on the wall (blank), a bed with a striped blanket, toys on a shelf, warm afternoon light")
CORREDOR = c("S02", "a 1980s toy store aisle with tall shelves of colorful generic toy boxes, all boxes blank, fluorescent lights")
SUBURBIO = c("S03", "a quiet 1980s suburban street, ranch houses, station wagon parked, maple trees, late afternoon")
ESTAC = c("S04", "an empty 1980s supermarket parking lot at dusk, sodium street lamps, a few parked cars far away")
ARMA = c("O10", "a generic black realistic plastic toy pistol seen from the side, no orange tip, toy-like seams visible", obj=True)
ARMA_L = c("O11", "the same generic black plastic toy pistol seen from the side with a bright blaze-orange plug at the end of the barrel", obj=True)
VIATURA = c("S05", "a 1980s police patrol car parked on an empty city street at night, lights off, nobody around")
JORNAIS = c("S06", "a stack of folded 1980s newspapers on a desk with a coffee mug, all headlines and text blank grey bars")
AUDIENCIA = c("S07", "an empty state senate committee hearing room, wooden desks with microphones, flags, 1980s")
CAPITOLIO = c("S08", "the United States Capitol building at golden hour, wide view, flat cartoon")
ENERGIA = c("S09", "a 1980s federal office building corridor with fluorescent lights, a big electric meter and a thermostat on the wall")
ESTUDO = c("S10", "a 1990 government report binder on a desk next to a typewriter and a desk lamp, cover blank")
LEAO = c("O12", "a generic chunky toy robot lion made of painted metal and plastic, blue and silver, no markings", obj=True)
LEOES = c("S11", "five generic toy robot lions in a row in five colors (black, red, green, blue, yellow) on a carpet, no markings")
FABRICA = c("S12", "a 1980s toy factory assembly line with small metal toy parts being spray painted, workers seen from behind only")
TINTA = c("O13", "an open can of glossy red paint with a brush resting on top", obj=True)
CAVALO = c("O14", "a generic small wooden pull-along toy horse painted red and white", obj=True)
TELEFONE = c("S13", "a 1980s beige push-button telephone on a kitchen counter next to a mailing box")
TRAMP = c("O15", "a round backyard trampoline with exposed steel springs and a black mat, no net, no padding", obj=True)
QUINTAL_T = c("S14", "a 1980s backyard with a round trampoline with exposed springs and no net next to a wooden fence and a swing set")
JANELA = c("S15", "view from inside a 1980s kitchen through the window over the sink toward a backyard trampoline, curtains")
GINASIO = c("S16", "a 1960s school gym with a rectangular gymnastics trampoline and folded mats, empty, wooden floor")
PRONTO = c("S17", "an empty hospital emergency room corridor at night, gurneys along the wall, nobody around")
JORNAL_MED = c("S18", "a medical journal lying open on a doctor's desk with a stethoscope, pages blank grey lines")
TRAMP_N = c("O16", "a modern round trampoline with blue safety padding over the springs and a tall black safety net enclosure", obj=True)
BAU = c("O17", "a generic wooden toy chest with a heavy hinged lid wide open, painted in primary colors, full of toys", obj=True)
QUARTO_B = c("S19", "a 1980s child's bedroom with a wooden toy chest with a closed lid at the foot of the bed, soft evening light")
DOBRA = c("O18", "a metal spring-loaded lid support hinge for a wooden chest, close-up", obj=True)
MESA5 = c("S20", "an empty federal commission hearing table with five chairs and five blank nameplates, microphones, 1983")
BAU_VELHO = c("S21", "an old wooden chest in a dusty attic under a small window, light beam")
BALAO = c("O19", "a single red latex party balloon tied with a curly ribbon", obj=True)
GUDES = c("O20", "a handful of colorful glass marbles and two small rubber balls", obj=True)
CILINDRO = c("O21", "a small clear plastic test cylinder with a slanted bottom, laboratory style, next to a tiny toy wheel", obj=True)
FESTA = c("S22", "a 1980s birthday party table with balloons, paper cups, a cake and goody bags, nobody around")
SACOLA = c("S23", "a paper goody bag spilling out balloons, marbles, small bouncy balls and candy on a table")
TRIC = c("O22", "a generic 1980s three-wheeled all-terrain vehicle with fat balloon tires, red, no rider, side view", obj=True)
TRILHA = c("S24", "a rural dirt trail at sunset with a red three-wheeled all-terrain vehicle parked by a fence, nobody around")
LOJA_A = c("S25", "a 1980s powersports dealership showroom with rows of red and yellow three-wheeled all-terrain vehicles, nobody around")
TRIBUNAL = c("S26", "an empty federal courtroom with a judge's bench, flags and wooden benches, 1980s")
GARAGEM = c("S27", "a 1980s suburban garage with an open door, a three-wheeled all-terrain vehicle parked next to bicycles")
ARMAZEM = c("S28", "a federal warehouse with stacks of cardboard boxes on pallets under bright lights, nobody around")
CLACK_S = c("O23", "a modern safe clacker toy: two plastic balls on rigid plastic arms joined at a pivot on a handle", obj=True)
CAIXA_TUDO = c("S29", "an open wooden toy box overflowing with 1980s toys: a toy pistol with an orange tip, a lawn dart, a red balloon, marbles, clacker balls, a toy robot lion")

F_ARMA = f("F01", "a black realistic plastic toy pistol lying on a 1980s yellow formica kitchen table, no hands, no people")
F_LEOES = f("F02", "a painted metal toy robot lion standing on a shag carpet in a 1980s living room, toy-size, no people")
F_TRAMP = f("F03", "a round backyard trampoline with exposed springs on bare grass next to a wooden fence, 1980s suburban yard, no people")
F_BAU = f("F04", "a wooden toy chest with an open lid at the foot of a child's bed in a 1980s bedroom, no people")
F_DARDO = f("F05", "a vintage lawn dart stuck point-first in green grass next to a plastic target ring, 1980s backyard, no people")
F_BALAO = f("F06", "red and yellow balloons tied to a kitchen chair at a 1980s birthday party, paper plates on the table, no people")
F_TRIC = f("F07", "a red three-wheeled all-terrain vehicle parked in a rural barn in the 1980s, dusty light, no people")
F_CLACK = f("F08", "a pair of hard plastic clacker balls on a cord lying on a 1970s school desk, no people")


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


# ───────────── planos por bloco ─────────────
PL = {
 "H1": [obj(ARMA, ESTAC, "girar", 0.8, [R("ENERGY BILL?", 0.66, 0.26)]), tv("rv_atv_c.mp4", 0.9, [R("“NOT A TOY”", 0.34, 0.24, "vermelho")]),
        obj(ARMA_L, "papel", "pulsar", 0.6), P("TituloVideo", 1.2, [], texto="THE MOST DANGEROUS 80s TOYS EVER SOLD", fita=True),
        P("CheckX", 0.7, [R("8 RULES", 0.5, 0.86, "ciano")], itens=[["ORANGE TIP", True], ["CHOKING LABEL", True], ["LID HINGE", True]]),
        pol(CAIXA_TUDO, "BUT FIRST…", 0.6, rot=-5)],
 # 1 · arma
 "G1": [tv("rv_toystore_80s.mp4", 0.8, legenda="TOY SHOP, 1970s"), cartao(1, "REALISTIC TOY GUNS", "1980s–1989", "LOOKS REAL", CORREDOR, img=ARMA), kb(QUARTO, 0.8, [R("YOU HAD ONE", 0.64, 0.26)]),
        obj(ARMA, "papel", "girar", 0.9, [R("REAL-GUN SIZE", 0.64, 0.72, "magenta")]), kb(ESTAC, 0.9, [R("REAL OR TOY?", 0.35, 0.24, "vermelho")]),
        sp(F_ARMA, 1.0)],
 "G2": [P("Numero", 1.0, [], de=0, ate=1, rotulo="SECOND", sub="TO DECIDE"), kb(VIATURA, 1.0, [R("REAL?", 0.66, 0.3, "vermelho")]),
        tv("rv_backyard_80s.mp4", 0.9, legenda="1974")],
 "G3": [dat(["NEW YORK CITY.", "1982–1986."], SUBURBIO), num(1902, "FELONY ARRESTS", "TOY OR IMITATION GUN · NYC 1982–86"),
        kb(AUDIENCIA, 1.0, [R("STATE SENATE TESTIMONY", 0.6, 0.24, "ciano")]), tv("rv_courthouse.mp4", 0.9),
        grade(10, 10, 0.8, [R("1,902", 0.62, 0.2, "magenta")], icone="arma")],
 "G4": [tv("b2_cpsc_investigador_porto_2018.mp4", 0.8, legenda="FEDERAL REVIEW"), kb(JORNAIS, 1.0, [R("NEWS SAMPLE", 0.62, 0.26)]), num(41, "INCIDENTS", "DEC 1985 – NOV 1988 · NIJ REVIEW"), num(20, "DEATHS", "SAME SAMPLE"),
        dat(["“BIASED”", "— THE REPORT ITSELF"], "#15121C", 0.9)],
 "G5": [lt([["1982", "NYC ARRESTS"], ["1985", "NEWS SAMPLE"], ["1988", "LAW"]], 1.1, [R("TOO LATE", 0.7, 0.22, "vermelho")]),
        tv("rv_capitol.mp4", 1.0)],
 "G5b": [doc("doc_usc_5001.png", "PUB. L. 100-615 · NOV 5, 1988", 1.2, cred="Source: U.S. Code (public domain)"), kb(CAPITOLIO, 0.8)],
 "G5c": [dat(["SECTION 4.", "FEDERAL ENERGY MANAGEMENT", "IMPROVEMENT ACT OF 1988"], ENERGIA, 1.3), tv("rv_capitol_b.mp4", 0.9),
         kb(ENERGIA, 0.9, [R("A TOY RULE?", 0.62, 0.26, "magenta")]), obj(ARMA, ENERGIA, "pulsar", 0.9, [R("ENERGY ACT", 0.64, 0.72)])],
 "G6": [tv("rv_cpsc_lab_b.mp4", 0.7, legenda="TESTING"), doc("doc_fr_1989-05-05_toyguns.png", "IN FORCE · MAY 5, 1989", 1.2), obj(ARMA_L, "memphis", "girar", 1.0, [R("≤ 6 MM", 0.7, 0.4, "amarelo")]),
        cx([["ORANGE PLUG", True], ["ORANGE BAND", True], ["SEE-THROUGH", True], ["ALL BRIGHT", True]], 1.2),
        bp("arco", ["BLAZE ORANGE", "RECESSED ≤ 6 MM"], 0.9)],
 "G6b": [cx([["PRE-1898 REPLICAS", False], ["BB & PELLET GUNS", False]], 1.0, titulo="NOT COVERED"), tv("rv_cpsc_lab.mp4", 0.9),
         kb(ESTUDO, 1.0, [R("STUDY · JUNE 1990", 0.62, 0.26, "ciano")]), tv("rv_courthouse_b.mp4", 0.8)],
 "G7": [tv("rv_cpsc_ports.mp4", 0.9, legenda="CPSC TODAY"), obj(ARMA_L, "#15121C", "pulsar", 1.0, [R("ENERGY POLICY", 0.62, 0.24, "amarelo")]),
        sp(F_ARMA, 0.9, [R("TECHNICALLY.", 0.66, 0.74, "magenta")])],
 "P1": [obj(ARMA, "memphis-roxo", "girar", 0.9), kb(LEOES, 1.0, [R("THE PAINT?", 0.64, 0.26, "vermelho")])],
 # 2 · robô-leão
 "V1": [cartao(2, "ROBOT LION TOYS", "1985–1986", "SNAP TOGETHER", QUARTO, img=LEAO), tv("rv_lion_ad.mp4", 0.9, legenda="ON TV, 1985", moldura="Polaroid"),
        kb(LEOES, 1.0, [R("×5 = 1 ROBOT", 0.62, 0.26)]), sp(F_LEOES, 1.0), obj(LEAO, "memphis", "girar", 0.9, [R("PART METAL", 0.64, 0.72, "ciano")])],
 "V2": [kb(FABRICA, 1.0, [R("MADE IN TAIWAN", 0.64, 0.26, "vermelho")]), obj(TINTA, "#2A2138", "pulsar", 0.9, [R("LEAD", 0.64, 0.3, "vermelho")]),
        tv("rv_cpsc_leadtest_b.mp4", 0.8)],
 "V3": [dat(["NOVEMBER 12, 1986.", "RECALL."], "#15121C", 1.0), num(203000, "DELUXE SETS", "CPSC RELEASE 86-070"), num(866000, "MINIATURES", "ON SALE SINCE JULY 1985"),
        tv("rv_cpsc_ports_b.mp4", 0.9)],
 "V3b": [P("Numero", 0.9, [], de=0, ate=90, rotulo="DELUXE SET", sub="$60–$90", prefixo="$"), P("Numero", 0.9, [], de=0, ate=15, rotulo="MINIATURE", sub="$12–$15", prefixo="$"),
         num(424000, "LOOSE PIECES", "SAME RECALL", 0.9)],
 "V4": [cx([["POISONING REPORTS", False]], 1.0, [R("NONE", 0.66, 0.3, "verde")]), obj(LEAO, QUARTO, "pulsar", 1.0, [R("DON'T CHEW", 0.64, 0.72, "magenta")]),
        cx([["MADE IN JAPAN", True], ["MADE IN TAIWAN", False]], 1.0), tv("rv_cpsc_leadtest.mp4", 1.0), kb(QUARTO, 0.8, [R("STOP PLAYING", 0.62, 0.26, "vermelho")])],
 "V5": [doc("doc_fr_1977-09-01_lead.png", "BANNED · 1977", 1.2), P("Numero", 1.0, [], de=0.5, ate=0.06, rotulo="LEAD ALLOWED", sub="0.5% → 0.06% · EARLY 1978", sufixo="%", decimais=2)],
 "V5a": [lt([["1978", "LIMIT"], ["JUL 1985", "ON SALE"], ["NOV 1986", "RECALL"]], 1.1), kb(CORREDOR, 1.0, [R("16 MONTHS", 0.64, 0.26, "vermelho")]),
         tv("rv_toystore_80s.mp4", 0.9, legenda="FDA, 1970s")],
 "V5b": [obj(CAVALO, "papel", "girar", 1.0, [R("CONNECTICUT TEST", 0.6, 0.22, "ciano")]), P("Numero", 1.0, [], de=0, ate=6.8, rotulo="LEAD IN PAINT", sub="WOODEN TOY HORSE · 1986", sufixo="%", decimais=1),
         P("Numero", 1.0, [], de=0, ate=113, rotulo="× THE LIMIT", sub="6.8 ÷ 0.06", sufixo="×")],
 "V6": [kb(TELEFONE, 1.0, [R("1-800 SWAP", 0.62, 0.26)]), tv("rv_cpsc_lab_b.mp4", 0.8), obj(LEAO, "memphis-magenta", "girar", 1.0, [R("PAINT TEST: FAIL", 0.62, 0.74, "vermelho")])],
 "P2": [sp(F_LEOES, 0.9), kb(PRONTO, 1.0, [R("TENS OF THOUSANDS", 0.62, 0.26, "vermelho")])],
 # 3 · cama elástica
 "T1": [cartao(3, "BACKYARD TRAMPOLINES", "1970s–1999", "JUMP!", QUINTAL_T, img=TRAMP), kb(GINASIO, 0.9, [R("GYM CLASS", 0.62, 0.26)]),
        kb(CORREDOR, 0.8, [R("CHEAPER MODELS", 0.62, 0.26, "magenta")]), sp(F_TRAMP, 1.0), kb(QUINTAL_T, 0.9)],
 "T2": [tv("filme_criancas-parquinho_1979.mp4", 0.9, legenda="1979"), obj(TRAMP, "memphis", "pulsar", 1.0, [R("STEEL SPRINGS", 0.64, 0.72)]), cx([["NET", False], ["PADDING", False]], 1.0),
        bp("arco", ["MORE THAN ONE KID", "LAUNCH"], 1.0)],
 "T3": [kb(JORNAL_MED, 1.0, [R("PEDIATRICIANS", 0.62, 0.26, "ciano")]), lt([["1977", "WARNING"], ["1981", "WARNING II"]], 1.1),
        dat(["PEDIATRICS,", "VOL. 67, NO. 3, 1981"], "#15121C", 1.0), tv("b2_cpsc_enfermeira_pronto-socorro_1974.mp4", 0.9)],
 "T3b": [tv("rv_backyard_80s.mp4", 0.8, legenda="SUBURBS, 1974"), sp(F_TRAMP, 1.0, [R("SPRINGS OUT", 0.64, 0.74, "vermelho")]), kb(JANELA, 1.0, [R("“SUPERVISION”", 0.62, 0.26, "magenta")]), kb(QUINTAL_T, 0.9)],
 "T4": [tv("b2_cpsc_enfermeira_pronto-socorro_1974.mp4", 0.9, legenda="ER"), num(37500, "ER INJURIES", "1991 · CPSC ESTIMATE"), num(100000, "ER INJURIES", "1999 · “ALMOST”"), kb(PRONTO, 0.9)],
 "T4b": [num(640000, "SOLD IN 1998", "BACKYARD TRAMPOLINES · CPSC"), P("Numero", 0.9, [], de=0, ate=50, rotulo="SECONDS", sub="ONE SOLD EVERY…"),
         dat(["“SHARP RISE”", "— CPSC, 2000"], "#15121C", 1.0), tv("rv_cpsc_lab.mp4", 0.8)],
 "T5": [tv("rv_cpsc_lab.mp4", 0.8, legenda="STANDARDS"), dat(["1999.", "INDUSTRY STANDARD."], "#15121C", 0.9), obj(TRAMP_N, "memphis", "pulsar", 1.0, [R("PADDING", 0.66, 0.4, "verde")]),
        cx([["PADDING", True], ["NO LADDER", True], ["WARNING LABELS", True]], 1.1), kb(JORNAL_MED, 0.9, [R("NOT AT HOME", 0.62, 0.26, "vermelho")])],
 "T6": [lt([["1977", "1ST WARNING"], ["1981", "2ND"], ["1999", "PADDING"]], 1.1, [R("22 YEARS", 0.7, 0.22, "vermelho")]), kb(PRONTO, 0.8, [R("TOO LATE", 0.62, 0.26, "vermelho")]),
        obj(TRAMP, "#15121C", "pulsar", 0.9, [R("GRAVITY: PATIENT", 0.62, 0.74)])],
 "P3": [sp(F_TRAMP, 0.8), obj(BAU, "memphis", "pulsar", 1.0, [R("JUST A BOX?", 0.64, 0.26, "magenta")])],
 # 4 · baú
 "K1": [tv("rv_toystore_80s.mp4", 0.8, legenda="TOYS, 1970s"), cartao(4, "TOY CHESTS", "1982–2009", "LID FIRST", QUARTO_B, img=BAU), kb(QUARTO_B, 0.9), sp(F_BAU, 1.0, [R("EVERY ACTION FIGURE", 0.6, 0.26)])],
 "K2": [bp("arco", ["LEAN IN", "NO LID SUPPORT"], 1.1), obj(BAU, "#2A2138", "pulsar", 0.9, [R("NOTHING HOLDS IT", 0.62, 0.74, "vermelho")])],
 "K3": [tv("b2_cpsc_enfermeira_pronto-socorro_1974.mp4", 0.8, legenda="CASE REPORTS"), dat(["BY 1983:", "21 CHILDREN."], "#15121C", 1.1), grade(21, 21, 1.0, [R("KNOWN CASES", 0.62, 0.2, "vermelho")])],
 "K4": [lt([["APR 1982", "RULE STARTED"], ["MAR 1983", "PROPOSED"], ["AUG 1983", "DROPPED"]], 1.2), kb(MESA5, 1.0, [R("3 – 2", 0.64, 0.26, "vermelho")]),
        tv("rv_courthouse_b.mp4", 0.8), cx([["MANDATORY RULE", False], ["VOLUNTARY STANDARD", True]], 1.0)],
 "K4a": [P("Numero", 1.0, [], de=0, ate=3, rotulo="TO 2", sub="AUGUST 1983 VOTE"), kb(MESA5, 0.9, [R("ONE VOTE", 0.62, 0.26, "magenta")])],
 "K4b": [kb(MESA5, 0.8, [R("ASTM + TOY MAKERS", 0.6, 0.26, "ciano")]), num(98, "ALREADY COMPLIANT", "INDUSTRY CLAIM, 1983", sufixo="%"), tv("rv_cpsc_lab_b.mp4", 0.8)],
 "K5": [obj(DOBRA, "papel", "girar", 1.0, [R("LID SUPPORT", 0.64, 0.26, "verde")]), bp("arco", ["LIFT PARTWAY", "DROP ≤ ½ INCH"], 1.0),
        kb(BAU_VELHO, 0.9, [R("OLD CHEST?", 0.62, 0.26)]), cx([["REMOVE THE LID", True], ["ASK FOR A SUPPORT", True]], 1.0)],
 "K6": [tv("rv_capitol_b.mp4", 0.8), lt([["1983", "VOLUNTARY"], ["2009", "FEDERAL LAW"]], 1.1, [R("26 YEARS", 0.7, 0.22, "vermelho")]), dat(["CPSIA §106.", "16 CFR 1250."], "#15121C", 0.9),
        kb(BAU_VELHO, 0.9, [R("2014: STILL WARNING", 0.6, 0.26, "vermelho")])],
 "K6b": [num(34, "DEATHS SINCE 1996", "ALL STORAGE CHESTS · CPSC 2014"), cx([["TOY CHESTS", True], ["CEDAR CHESTS", True], ["HOPE CHESTS", True]], 1.0)],
 "K7": [tv("rv_cpsc_ports.mp4", 0.8), obj(DOBRA, "memphis", "pulsar", 1.0, [R("< TOYS INSIDE", 0.62, 0.74)]), P("Numero", 1.0, [], de=0, ate=26, rotulo="YEARS", sub="FAR TOO LATE")],
 "P4": [obj(BAU, "memphis-roxo", "pulsar", 0.8), obj(DARDO, QUINTAL, "cair-cravar", 1.1, [R("TIP FIRST", 0.64, 0.26, "vermelho")])],
 # 5 · lawn darts
 "L1": [cartao(5, "LAWN DARTS", "1950s–1988", "DON'T THROW UP", QUINTAL, img=DARDO), tv("b2_cpsc_recall_lawndarts_caixa.mp4", 0.6),
        num(1000000, "SOLD EVERY YEAR", "CPSC ESTIMATE · 1–1.5 MILLION"), kb(LOJA_D, 0.9, [R("1 FT · ½ LB", 0.66, 0.7, "vermelho")])],
 "L2": [bp("arco", ["LOBBED HIGH", "FALLS TIP-FIRST"], 1.1), tv("b2_wfaa_dardo_crava_1970.mp4", 0.8, [R("NOT A FLAW", 0.34, 0.24)]), sp(F_DARDO, 0.9)],
 "L3": [tv("b2_cpsc_recall_lawndarts_caixa.mp4", 0.6), doc("doc_fr_1970-12-19_p19267.png", "FDA · DEC 1970", 1.2, palavra="adult"), cx([["ADULTS ONLY", True], ["NO TOY STORES", True], ["WARNING ON BOX", True]], 1.1),
        kb(CAIXA_D, 0.9, [R("LOOPHOLE", 0.66, 0.28, "magenta")])],
 "L4": [tv("rv_cpsc_ports_b.mp4", 0.8, legenda="INSPECTORS"), dat(["JUNE 1987.", "14 COMPANIES CHECKED."], "#15121C", 1.0), doc("doc_fr_1988-11-18_p46829.png", "53 FR 46829", 1.2),
        grade(14, 14, 1.0, [R("14 OF 14 BROKE THE RULES", 0.6, 0.2, "vermelho")], icone="caixa"), num(8, "NO FRONT WARNING", "OF THE 14"),
        kb(CAIXA_D, 0.8, [R("WARNING?", 0.66, 0.3, "vermelho")])],
 "L5": [num(6700, "ER VISITS", "1978–1987 · CPSC ESTIMATE"), grade(4, 3, 1.0, [R("3 IN 4: UNDER 15", 0.62, 0.2, "magenta")]),
        tv("b2_cpsc_enfermeira_pronto-socorro_1974.mp4", 0.9), obj(DARDO, GRAMA, "pulsar", 0.9, [R("AT LEAST 3 CHILDREN", 0.62, 0.74, "vermelho")])],
 "L5b": [dat(["MARCH 1988.", "COURT ORDER."], LOJA_D, 1.0), tv("rv_courthouse.mp4", 0.9), P("Numero", 0.9, [], de=0, ate=2, rotulo="TO 1", sub="MAY 1988 · START A BAN")],
 "L6": [tv("rv_capitol.mp4", 0.9, legenda="FALL 1988"), dat(["PUB. L. 100-613."], "#15121C", 0.8), tv("b2_cpsc_teste_queda_2022.mp4", 0.9, [R("SOFT TIPS TOO", 0.62, 0.26, "vermelho")]),
        cx([["METAL TIP", False], ["SOFT TIP", False]], 1.0)],
 "L7": [doc("doc_fr_1988-11-18_1306.png", "BANNED · DEC 19, 1988", 1.3), tv("b2_cpsc_recall_lawndarts_banned.mp4", 1.0)],
 "L8": [tv("b2_wfaa_dardo_crava_1970.mp4", 0.7), lt([["1970", "LOOPHOLE"], ["1987", "14 OF 14"], ["1988", "BANNED"]], 1.1, [R("18 YEARS", 0.7, 0.22, "vermelho")]),
        obj(DARDO, QUINTAL, "cair-cravar", 1.0, [R("GRAVITY 1 · LABEL 0", 0.62, 0.26)]), kb(CAIXA_D, 0.8)],
 "P5": [sp(F_DARDO, 0.8), kb(FESTA, 1.0, [R("BY THE DOZEN", 0.64, 0.26, "magenta")])],
 # 6 · balões e bolinhas
 "B1": [tv("rv_backyard_80s.mp4", 0.7), cartao(6, "BALLOONS & MARBLES", "1980–1994", "CHEAPEST TOY", FESTA, img=BALAO), kb(SACOLA, 0.9, [R("GOODY BAG", 0.62, 0.26)]),
        obj(GUDES, "memphis", "girar", 0.9), sp(F_BALAO, 1.0)],
 "B2": [dat(["JANUARY 1, 1980."], "#15121C", 0.8), doc("doc_fr_1979-06-15_smallparts.png", "IN FORCE · JAN 1, 1980", 1.2),
        tv("rv_smallparts.mp4", 0.9, moldura="Polaroid", legenda="CPSC LAB"), obj(CILINDRO, "papel", "pulsar", 1.0, [R("1¼ INCH", 0.66, 0.3, "amarelo")])],
 "B2b": [bp("teste", ["1¼ IN WIDE", "1–2¼ IN DEEP"], 1.1), kb(JORNAL_MED, 0.9, [R("PEDIATRICIANS", 0.62, 0.26, "ciano")]), tv("rv_cpsc_lab.mp4", 0.8)],
 "B3": [tv("rv_smallparts.mp4", 0.8, moldura="Polaroid", legenda="THE TEST"), cx([["BALLOONS", False]], 1.0, titulo="COVERED BY THE TEST?"), obj(BALAO, "#15121C", "balancar", 1.0, [R("LEFT OUT", 0.64, 0.26, "vermelho")]),
        cx([["UNDER 3", True], ["OVER 3", False]], 1.0)],
 "B4": [tv("b2_cpsc_enfermeira_pronto-socorro_1974.mp4", 0.8), dat(["1980–1989."], "#15121C", 0.8), num(146, "CHILDREN", "CHOKING ON TOYS · CPSC 1990"), grade(10, 7, 1.1, [R("~70%: BALLOONS · BALLS · MARBLES", 0.5, 0.9, "vermelho")]),
        kb(SACOLA, 0.9)],
 "B5": [tv("rv_cpsc_lab.mp4", 0.7), grade(2, 1, 1.0, [R("UNDER 3 | OVER 3", 0.6, 0.2, "magenta")]), obj(BALAO, FESTA, "balancar", 1.0), dat(["HALF OF THEM:", "TOO OLD FOR THE RULE."], "#15121C", 1.0)],
 "B5b": [num(1, "CHOKING RISK", "BALLOONS · CPSC 1990", prefixo="#"), lt([["1990", "RULES STARTED"], ["1992", "WITHDRAWN"]], 1.1), kb(ESTUDO, 0.8)],
 "B6": [tv("rv_capitol_b.mp4", 0.9), doc("doc_plaw_103-267.png", "SIGNED · JUNE 16, 1994", 1.2, cred="Source: U.S. Congress (public domain)"),
        dat(["⚠ CHOKING HAZARD"], "#FFD23F", 1.0), obj(BALAO, "memphis", "balancar", 0.9, [R("UNDER 8", 0.66, 0.3, "vermelho")])],
 "B6b": [obj(GUDES, "papel", "pulsar", 1.0, [R("≤ 1¾ IN: BANNED <3", 0.6, 0.26, "vermelho")]), tv("rv_cpsc_ports_b.mp4", 0.8), kb(ESTUDO, 0.8, [R("REPORT CHOKINGS", 0.62, 0.26, "ciano")])],
 "B7": [lt([["1980", "TEST"], ["1994", "WARNING"]], 1.1, [R("14 YEARS", 0.7, 0.22, "vermelho")]), dat(["TOO LATE", "FOR MOST OF THE 146."], "#15121C", 1.0),
        kb(CORREDOR, 0.9, [R("SINCE 1994", 0.62, 0.26)])],
 "P6": [sp(F_BALAO, 0.8), kb(GARAGEM, 1.0, [R("KIDS DROVE IT", 0.64, 0.26, "vermelho")])],
 # 7 · triciclo
 "A1": [cartao(7, "THREE-WHEELERS", "1980–1988", "NOT A TOY", TRILHA, img=TRIC), tv("rv_atv_a.mp4", 0.7), kb(GARAGEM, 0.9, [R("TECHNICALLY…", 0.62, 0.26)]),
        sp(F_TRIC, 1.0, [R("“NOT A TOY”", 0.64, 0.74, "vermelho")])],
 "A2": [tv("rv_atv_b.mp4", 0.8), obj(TRIC, "memphis", "girar", 1.0, [R("3 FAT TIRES", 0.64, 0.72)]), P("Numero", 1.0, [], de=1, ate=3, rotulo="× SALES", sub="1980 → 1985 · ATVs", sufixo="×"),
        kb(LOJA_A, 1.0, [R("MOSTLY 3 WHEELS", 0.62, 0.26)]), dat(["“FAMILY FUN”", "— THE ADS, PER THE GOVERNMENT"], "#15121C", 1.0)],
 "A3": [tv("rv_atv_c.mp4", 0.9, [R("ADULT-SIZE", 0.62, 0.26, "vermelho")]), obj(TRIC, "#2A2138", "pulsar", 0.8)],
 "A4": [tv("rv_atv_a.mp4", 0.6), num(644, "ATV DEATHS", "1982 – NOV 1986 · CPSC"), grade(100, 47, 1.0, [R("47%: UNDER 16", 0.62, 0.2, "vermelho")]), num(268000, "ER INJURIES", "SAME PERIOD · ESTIMATE"),
        kb(TRILHA, 0.9)],
 "A5": [dat(["DECEMBER 1987.", "U.S. v. THE 5 BIGGEST MAKERS"], "#15121C", 1.1), tv("rv_courthouse.mp4", 0.8, [R("“IMMINENT HAZARD”", 0.6, 0.26, "vermelho")])],
 "A6": [kb(TRIBUNAL, 0.9, [R("APRIL 1988", 0.62, 0.26)]), cx([["NEW THREE-WHEELERS", False]], 1.0), cx([["70–90 CC: 12+", True], ["90+ CC: 16+", True]], 1.0),
        dat(["AN ATV IS", "NOT A TOY"], "#FFD23F", 1.1), tv("rv_atv_b.mp4", 0.8)],
 "A6b": [tv("rv_atv_c.mp4", 0.8, legenda="2018"), cx([["FREE TRAINING", True]], 0.9), P("Numero", 0.9, [], de=0, ate=8.5, rotulo="MILLION A YEAR", sub="SAFETY CAMPAIGN", prefixo="$", decimais=1), kb(LOJA_A, 0.9, [R("UNDERCOVER, 1989", 0.62, 0.26)]),
        num(56, "WRONG AGE ADVICE", "DEALERS · CPSC 1989", sufixo="%")],
 "A7": [doc("doc_fr_1998-09-09_atv.png", "63 FR 48199", 1.2), P("Numero", 1.0, [], de=80, ate=20, rotulo="OF ATV DEATHS", sub="THREE-WHEELERS · 1985 → 1996", sufixo="%")],
 "A7b": [lt([["1988", "STOP SALE"], ["1998", "PROMISE"], ["2008", "LAW"]], 1.1), doc("doc_cfr_1420.png", "16 CFR 1420.4", 1.1, cred="Source: Code of Federal Regulations (public domain)"),
         tv("rv_capitol.mp4", 0.8), sp(F_TRIC, 0.9, [R("LOST THE ARGUMENT", 0.62, 0.74, "magenta")])],
 "P7": [kb(TRILHA, 0.8, [R("GONE", 0.64, 0.26)]), obj(CLACK, PATIO, "balancar", 1.0, [R("FIXED.", 0.64, 0.26, "verde")])],
 # 8 · clackers
 "C1": [cartao(8, "CLACKERS", "1970s–1994", "CLACK CLACK", PATIO, img=CLACK), tv("b2_kerbangers_balanco_1977.mp4", 1.0, [R("CLACK CLACK CLACK", 0.6, 0.24)]),
        bp("estilhaco", ["TOP", "BOTTOM"], 0.9, fase="batida")],
 "C2": [tv("filme_criancas-parquinho_1979.mp4", 1.0, legenda="EARLY 70s"), sp(F_CLACK, 0.9), lt([["1971", "RULE"], ["1985", "STILL HERE"], ["1994", "FIXED"]], 1.1)],
 "C3": [tv("b2_klackers_bolas_c1970.mp4", 0.8, moldura="Polaroid", legenda="ON TV, c. 1970"), bp("estilhaco", ["SHATTERED"], 0.9), obj(CLACK, PATIO, "girar", 0.9, [R("LIKE MISSILES", 0.62, 0.26, "vermelho")])],
 "C3b": [doc("doc_fr_1971-11-19_clackers.png", "FDA · NOV 1971", 1.1), bp("teste", ["5 LB · 10 DROPS · 4 FT"], 1.1), tv("filme_teste-laboratorio-impacto_1974.mp4", 0.9, legenda="CPSC LAB, 1974", moldura="Polaroid"),
         cx([["CORD > 100 LB", True], ["BALL < 50 G", True]], 1.0)],
 "C3b2": [kb(CAIXA_C, 0.9, [R("WARNING ON BOX", 0.62, 0.26)]), bp("estilhaco", ["CUT OPEN", "BUBBLES?"], 0.9)],
 "C3c": [dat(["1973.", "NEW AGENCY: CPSC."], "#15121C", 1.0), tv("rv_cpsc_lab_b.mp4", 0.8)],
 "C4": [kb(ARMAZEM, 0.9, [R("WISCONSIN, 1974", 0.62, 0.26)]), num(50000, "BOXES SEIZED", "MARCH 1974"), doc("doc_case_50000boxes.png", "413 F. SUPP. 1281", 1.3, cred="Source: U.S. District Court, 1976 (public domain)"),
        tv("rv_courthouse_b.mp4", 0.8, [R("BANNED · 1976", 0.62, 0.26, "vermelho")])],
 "C4b": [tv("b2_cpsc_investigador_porto_2018.mp4", 0.9, legenda="PHOENIX, 1985"), num(4600, "SEIZED", "DECEMBER 1985 · ALMOST"), kb(CAIXA_C, 0.9, [R("“SHATTERPROOF”", 0.64, 0.26, "magenta")]),
         dat(["1988.", "CHICAGO RECALL."], "#15121C", 0.9)],
 "C5": [tv("rv_cpsc_lab_b.mp4", 0.7), kb(ESTUDO, 0.9, [R("PETITION · 1989", 0.62, 0.26, "ciano")]), obj(CLACK_S, "papel", "pulsar", 1.0, [R("A TOY COMPANY", 0.62, 0.74)])],
 "C6": [doc("doc_fr_1994-02-25_clackers.png", "RULE REWRITTEN · 1994", 1.2), obj(CLACK_S, "memphis", "balancar", 1.0, [R("RIGID ARMS", 0.64, 0.26, "verde")]),
        cx([["RIGID ARMS ON A PIVOT", True], ["BALLS ON A CORD", False]], 1.0), tv("b2_kerbangers_bolas_1977.mp4", 0.6), obj(CLACK_S, "memphis-roxo", "girar", 0.9, [R("NO SHRAPNEL", 0.62, 0.74, "verde")])],
 # fecho
 "F1": [tv("b2_kerbangers_bolas_1977.mp4", 0.5), kb(CAIXA_TUDO, 1.0, [R("8 TOYS · 8 RULES", 0.62, 0.24)]), obj(ARMA_L, "papel", "pulsar", 0.8, [R("ORANGE TIP", 0.64, 0.72)]),
        obj(LEAO, "memphis-roxo", "girar", 0.8, [R("LEAD LIMIT", 0.64, 0.72)]), obj(TRAMP_N, "memphis", "pulsar", 0.8, [R("PADDING", 0.64, 0.72, "verde")])],
 "F1a": [obj(DOBRA, "papel", "pulsar", 0.7, [R("HINGE", 0.64, 0.72)]), obj(DARDO, "memphis-magenta", "cair-cravar", 0.7, [R("BAN", 0.64, 0.3, "vermelho")]),
         obj(BALAO, "memphis", "balancar", 0.7, [R("WARNING", 0.64, 0.3)]), dat(["AN ATV IS NOT A TOY"], "#FFD23F", 0.7), bp("teste", ["5 LB"], 0.7)],
 "F1b": [tv("rv_smallparts.mp4", 0.7, moldura="Polaroid", legenda="STILL USED"), lt([["1977", "LEAD"], ["1980", "TEST TUBE"], ["1988", "BANS"], ["1994", "LABELS"], ["2009", "HINGES"]], 1.2), kb(CORREDOR, 0.9)],
 "F2": [P("Numero", 1.0, [], de=0, ate=26, rotulo="YEARS", sub="THE SLOWEST FIX"), kb(CAIXA_TUDO, 1.0, [R("SOMEBODY EARNED IT", 0.6, 0.26, "magenta")]),
        tv("rv_backyard_80s.mp4", 0.9, legenda="1974"), P("NextUp", 1.2, [], texto="NEXT UP", fita=True)],
}

FUNDO_ITEM = {1: ESTAC, 2: QUARTO, 3: QUINTAL_T, 4: QUARTO_B, 5: QUINTAL, 6: FESTA, 7: TRILHA, 8: PATIO}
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
                    final.append((kb(FUNDO_ITEM.get(b["item"], CORREDOR), 1.0, de=(0.42, 0.5, 1.1), para=(0.58, 0.46, 1.2)), d_fill / n_fill))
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
    fim_hook = next(p["ini"] for p in sb if p["bloco"] == "G1")
    tl = dict(fps=FPS, durationInFrames=round(total * FPS), planos=planos_tl,
              overlays=dict(letreiro=dict(texto="80s TOYS · PULLED FROM SHELVES · ", de=round(fim_hook * FPS), ate=round(total * FPS)), selo=selo))
    (AQUI / "src").mkdir(exist_ok=True)
    (AQUI / "src" / "timeline-est.json").write_text(json.dumps(tl, ensure_ascii=False) + "\n")
    # STORYBOARD.md
    L = ["# STORYBOARD · come-again/001-80s-toys (padrão B2)", "",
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
    L += ["", f"Reaproveitados da amostra B2 (copiar na etapa 2): {', '.join(sorted(B2_IMGS))}."]
    (AQUI / "STORYBOARD.md").write_text("\n".join(L) + "\n")
    print(json.dumps(stats, ensure_ascii=False))
