"""Storyboard de come-again/003-christmas-toys. Chamado pelo roteiro.py (gerar(AQUI, blocos)).

Regras: biblia/visual.md §"Ajustes de 08/12/2026" (PREVALECEM) + REGRAS-002 §6 + fair-use.md.
- Mídia grande: vídeo real em VideoCheio (terceiro = moldura:true, 86% da tela), stills em KenBurns/StillParallax cheios,
  ObjetoAnimado sempre com fundo em imagem e escala ≥ 1,2; grafismo (Datilo/Numero/CheckX/LinhaTempo) com foto de fundo
  quando há still próprio para isso, senão em cor (cota: mídia ≥ 75% do tempo).
- NADA repetido: cada still, objeto, documento e clipe aparece em um plano só (assert no gerar). Exceção: 1 callback
  ("callback": true): o manual 'Prospecting for Uranium' (rv_gilbert_6) volta no item 10 (L7), como o roteiro pede.
- Sem borrão: KenBurns zoom ≤ 1,25; ObjetoAnimado sem 'girar'; whip só na abertura de item.
- Ritmo: minuto 0 ≥ 28 trocas (planos ≤ 2,2 s até 60 s); ≥ 4 planos nos 10 s iniciais de cada item; nenhum plano > 4 s.
- CartaoItem e selo SEM "No. N"; ponte com NextUp ≤ 2 s (objeto do próximo + 1 palavra de dano); fecho com o cartão do 002.
- Still gerado nunca finge ser arquivo (StillParallax com ILLUSTRATION; KenBurns cred "Illustration"). Sem clipe de IA.
- Documentos marcados PENDENTE (doc_*_cap.png) são capturas a fazer na etapa 2 (fonte primária em SOURCES.md); se a captura
  falhar, o plano vira KenBurns de um still reserva (RESERVA) — nunca repetir outro asset.
Gera: storyboard.json, cenas.json, cenas-foto.json, STORYBOARD.md, src/timeline-est.json e midia/medicao-prevista.json.
"""
import json
import math
from pathlib import Path

FPS = 30
CENAS, FOTOS = {}, {}
PEND = {}          # documentos a capturar na etapa 2 → fonte
_n = {"C": 0, "O": 0, "F": 0}


def c(prompt, obj=False):
    """Still cartoon do Codex (estilo do canal.yaml). obj=True: objeto isolado em fundo liso (recorte p/ ObjetoAnimado/NextUp)."""
    k = "O" if obj else "C"
    _n[k] += 1
    cid = f"{k}{_n[k]:02d}"
    extra = (", single isolated object centered on a plain flat light-grey background, nothing else in frame" if obj else
             ", full-bleed illustration filling the entire frame edge to edge, no border, no frame, no people unless stated")
    CENAS[cid] = prompt + ", no brand names, no logos, no lettering anywhere, every label blank, no children's faces" + extra
    return cid + ".png"


def f(prompt):
    """Still 'foto vintage' do Codex (visual-foto.yaml) → StillParallax com rótulo ILLUSTRATION."""
    _n["F"] += 1
    fid = f"F{_n['F']:02d}"
    FOTOS[fid] = prompt + ", no brand names, no logos, no lettering anywhere, no identifiable faces, full-bleed photo, no border"
    return fid + ".png"


def P(tipo, peso=1.0, rots=None, **props):
    return dict(tipo=tipo, peso=peso, rotulos=rots or [], props={k: v for k, v in props.items() if v is not None})


def R(txt, x=0.62, y=0.30, cor="amarelo", t=0.25, rot=-4):
    return dict(txt=txt, x=x, y=y, cor=cor, t=t, rot=rot)


def v(clip, peso=1.0, rots=None, inicio=None, callback=None):
    """Vídeo real em tela cheia; moldura:true se terceiro (decidido no gerar pelo clips.json)."""
    p = P("VideoCheio", peso, rots, clip=clip, inicio=inicio, callback=callback)
    p["clip"] = clip
    return p


def tv(clip, peso=1.0, rots=None, legenda=None):
    """TV de época: exceção pontual (máx. 1 por item), para comercial de TV."""
    p = P("TVRetro", peso, rots, clip=clip, legenda=legenda)
    p["clip"] = clip
    return p


def kb(img, peso=1.0, rots=None, de=(0.5, 0.5, 1.02), para=(0.56, 0.47, 1.15), cred="Illustration"):
    return P("KenBurns", peso, rots, img=img, de=list(de), para=list(para), cred=cred)


def sp(img, peso=1.0, rots=None):
    return P("StillParallax", peso, rots, img=img, rotulo_ia="ILLUSTRATION", de=[0.5, 0.5, 1.0], para=[0.53, 0.48, 1.12])


def foto(img, cred, peso=1.0, rots=None):
    """Foto real de arquivo (public/img/foto_*.png) em Ken Burns cheio."""
    return kb(img, peso, rots, cred=cred)


def obj(objeto, fundo, anim="flutuar", peso=1.0, rots=None):
    return P("ObjetoAnimado", peso, rots, objeto=objeto, fundo=fundo, anim=anim, escala=1.25)


def doc(img, carimbo, peso=1.2, rots=None, cred=None, grifo=None):
    return P("DocGrifo", peso, rots, img=img, carimbo=carimbo, grifo=grifo, cred=cred or "Source: U.S. CPSC (public domain)", docs_pos_ref=img)


def pend(nome, fonte, carimbo, cred, peso=1.2, rots=None, grifo=None):
    """Documento a capturar na etapa 2 (fonte primária); o arquivo ainda não existe."""
    PEND[nome] = fonte
    return doc(nome, carimbo, peso, rots, cred=cred, grifo=grifo)


def dockb(img, cred, peso=1.0, rots=None):
    """Documento em tela cheia (Ken Burns lento sobre a página)."""
    return kb(img, peso, rots, de=(0.5, 0.45, 1.0), para=(0.5, 0.52, 1.1), cred=cred)


def num(ate, rotulo, sub, fundo="#15121C", peso=1.0, rots=None, prefixo="", sufixo=""):
    return P("Numero", peso, rots, de=0, ate=ate, rotulo=rotulo, sub=sub, prefixo=prefixo, sufixo=sufixo, fundo=fundo)


def dat(linhas, fundo="#15121C", peso=1.0, rots=None):
    return P("Datilo", peso, rots, linhas=linhas, fundo=fundo)


def lt(marcos, fundo="#15121C", peso=1.0, rots=None, titulo=None):
    return P("LinhaTempo", peso, rots, marcos=marcos, titulo=titulo, fundo=fundo)


def cx(itens, fundo="#15121C", peso=1.0, rots=None, titulo=None):
    return P("CheckX", peso, rots, itens=itens, titulo=titulo, fundo=fundo)


def bp(modo, cotas, peso=1.0, rots=None, fase=None):
    return P("Blueprint", peso, rots, modo=modo, cotas=cotas, fase=fase)


def grade(total, marcados, fundo="#15121C", peso=1.0, rots=None, icone="pessoa"):
    return P("Grade", peso, rots, total=total, marcados=marcados, icone=icone, fundo=fundo)


def card(nome, anos, selo, fundo, img):
    """CartaoItem SEM número (REGRAS-002 §19)."""
    return P("CartaoItem", 1.1, [], num=None, nome=nome, anos=anos, selo=selo, fundo=fundo, img=img)


def nextup(img, palavra, peso=0.55):
    return P("NextUp", peso, [], texto="NEXT UP", img=img, palavra=palavra, fita=True)


AM, AZ = "#FFD23F", "#15121C"     # fundos em cor (amarelo / carvão) dos grafismos sem still próprio
FR = "Source: Federal Register, {} (public domain)"
HR = "Source: U.S. Congress hearing record, 2007 (public domain)"
ST = "Source: Pub. L. 110-314, 2008 (public domain)"

# ───────────── planos por bloco ─────────────
PL = {
 # HOOK (≥ 8 planos em ~10 s; o kit da Thumb A no plano 0:00)
 "H1": [v("rv_gilbert_1.mp4", 0.9, [R("REAL URANIUM", 0.66, 0.24, "amarelo")]), v("rv_gilbert_15.mp4", 0.6), v("rv_aqua_3.mp4", 0.8, [R("KNOCKOUT DRUG", 0.62, 0.26, "vermelho")]),
        v("rv_cpk83_3.mp4", 0.6), v("rv_pw_2.mp4", 0.5), v("rv_mag_2.mp4", 0.5), v("rv_natal_1.mp4", 0.7, [R("NAUGHTY LIST", 0.64, 0.74, "magenta")]),
        P("TituloVideo", 1.0, [], texto="THE MOST CONTROVERSIAL CHRISTMAS TOYS EVER MADE", fita=True)],
 # 1 · Gilbert U-238 Atomic Energy Lab (1950)
 "G1": [card("U-238 ATOMIC ENERGY LAB", "1950–1951", "REAL URANIUM", c("a cozy 1950 American living room at Christmas, decorated tree, wrapped presents, warm lamp light, snow outside the window"),
             c("a 1950s boxed home science laboratory kit with a red lid, open, showing small glass jars, a little meter and instruments, generic, no text", obj=True)),
        v("rv_natal_11.mp4"), v("rv_natal_13.mp4"), sp(f("a boxed 1950 science kit wrapped in ribbon under a decorated Christmas tree, tinsel, warm living room light, no people")),
        dat(["CHRISTMAS, 1950."], c("a snowy 1950 American suburban street at night, houses with Christmas lights, a few parked rounded cars")),
        v("rv_gilbert_27.mp4", 1.0, [R("GEIGER COUNTER", 0.62, 0.26, "ciano")]), v("rv_gilbert_5.mp4", 1.0, [R("4 JARS OF ORE", 0.62, 0.74, "amarelo")]),
        obj(c("a small vintage 1950 handheld geiger counter with a dial and a probe on a cord", obj=True), c("a 1950 boy's bedroom desk with a lamp, a few books and a model airplane, no people"), "pulsar")],
 "G2": [foto("foto_gilbert_kit_pd.png", "Photo: Tiia Monto (public domain)", 1.0, [R("U-238 ATOMIC ENERGY LAB", 0.55, 0.22, "amarelo")]), v("rv_gilbert_2.mp4"),
        dat(["ALFRED CARLTON GILBERT", "NEW HAVEN, CONN."], c("a brick 1950s toy factory in New Haven, Connecticut, with tall windows and a water tower, winter afternoon")),
        obj(c("a red metal toy construction set: girders, bolts, small wheels and a little motor, assembled into a small crane", obj=True), c("a 1950 toy store shelf with boxed toys and model trains, warm light, no people"), "balancar",
            1.0, [R("THE ERECTOR SET GUY", 0.6, 0.74, "magenta")]),
        v("rv_gilbert_3.mp4")],
 "G3": [v("rv_gilbert_4.mp4"), foto("foto_gilbert_kit_open.png", "Photo: Brstein, CC BY-SA 4.0", 1.0, [R("RADIOACTIVE SOURCES", 0.6, 0.24, "vermelho")]),
        kb(c("inside a small glass cloud chamber, thin white vapor trails streaking like tiny shooting stars against a dark background"), 1.0, [R("CLOUD CHAMBER", 0.62, 0.74, "ciano")]),
        v("rv_gilbert_7.mp4"), v("rv_gilbert_20.mp4"), kb(c("a view through a small brass eyepiece into darkness, tiny green sparkles of light flashing")), v("rv_gilbert_17.mp4"),
        dat(["“THE CLOSEST MAN", "HAS COME TO", "WATCHING THE ATOM”"], AM, 1.1), v("rv_gilbert_8.mp4")],
 "G4": [v("rv_gilbert_6.mp4", 1.0, [R("PROSPECTING FOR URANIUM", 0.55, 0.24, "amarelo")], inicio=0), foto("foto_gilbert_kit_wwii.png", "Photo: Daniel Hartwig, CC BY 2.0"),
        v("rv_gilbert_21.mp4"), kb(c("a 1950 prospector with a geiger counter walking in a red rock desert canyon in Utah, seen from behind, big sky"), 1.0, [R("STANDARD EQUIPMENT", 0.6, 0.26, "ciano")]),
        v("rv_gilbert_22.mp4")],
 "G5": [dat(["“DON'T OPEN", "THE ORE JARS.”"], c("an open vintage instruction manual on a wooden desk next to small glass jars of dark rock, lamp light")),
        obj(c("a small open glass jar of dark crumbly uranium ore, little flakes of rock spilling out", obj=True), c("a 1950 child's bedroom with a science kit open on the floor by the bed, pennants on the wall, no people"), "pulsar",
            1.0, [R("FLAKES & CRUMBLES", 0.6, 0.26, "vermelho")]),
        v("rv_gilbert_28.mp4"), v("rv_gilbert_18.mp4"), v("rv_gilbert_24.mp4", 1.0, [R("IN A KID'S BEDROOM", 0.6, 0.74, "magenta")])],
 "G6": [dat(["$49.50", "IN 1950."], c("a 1950 toy catalog page lying open on a kitchen table, illustrations of toys, all text blank"), 1.0, [R("A LOT OF CHRISTMAS", 0.6, 0.74, "magenta")]),
        foto("foto_gilbert_kit_bysa.png", "Photo: Atomicdragon136, CC BY-SA 4.0", 1.0, [R("FEWER THAN 5,000 SOLD", 0.6, 0.24, "amarelo")]), v("rv_gilbert_9.mp4"),
        kb(c("a 1950 couple seen from behind at a department store toy counter, looking at a big science kit box on the counter"), 1.0, [R("“HIGH PRICE”", 0.62, 0.26, "magenta")])],
 "G7": [cx([["LAW", False], ["RECALL", False]], c("a stack of old 1951 mail-order catalogs tied with string on a wooden floor"), 1.0, titulo="AFTER 1950"),
        v("rv_gilbert_19.mp4"), lt([["1950", "IN THE CATALOG"], ["1951", "GONE"]], AZ)],
 "G8": [v("rv_gilbert_25.mp4"), obj(c("a thin vintage government booklet with a plain cover and a small eagle seal, no text", obj=True), c("the U.S. Capitol dome on a gray winter day in the 1950s"), "flutuar",
                                    1.0, [R("REMEMBER THIS", 0.62, 0.74, "amarelo")]), v("rv_cpsc_4.mp4", 1.0, [R("RULES", 0.64, 0.26, "ciano")])],
 "P1": [v("rv_gilbert_26.mp4"), v("rv_gilbert_31.mp4"), v("rv_gilbert_30.mp4"),
        nextup(c("a soft cloth doll with yarn hair in a little dress, chubby round face, sitting", obj=True), "CRUSHED.")],
 # 2 · Cabbage Patch Kids, a corrida de 1983
 "K1": [card("CABBAGE PATCH KIDS", "1983", "SOLD OUT", c("a crowded 1983 department store toy section at Christmas, garlands, shelves nearly empty"),
             c("a folded adoption paper and a birth certificate with a ribbon seal, completely blank, next to a green cabbage leaf", obj=True)),
        tv("rv_cpk83_7.mp4", 1.0, legenda="TV AD, 1983"), v("rv_cpk83_5.mp4"),
        sp(f("a soft yarn-haired cloth doll in a plain window box on a 1983 department store shelf, other boxes around it, no people")),
        dat(["NOVEMBER 1983."], c("a 1983 suburban shopping mall exterior on a cold November night, parking lot full of boxy cars"))],
 "K2": [v("rv_cpk83_8.mp4"), kb(c("a 1983 wood-paneled living room, a boxy TV set glowing with a toy commercial (screen shows only colored light), no people")),
        dat(["ARNOLD GREENBERG · COLECO:", "“WE CREATE", "THE DEMAND ITSELF.”"], AM, 1.3),
        kb(c("an empty metal store shelf in 1983 with only price tags left, fluorescent light"), 1.0, [R("NO DOLLS", 0.62, 0.26, "vermelho")])],
 "K3": [dat(["WILKES-BARRE, PA."], c("a 1983 discount department store exterior at dawn in Pennsylvania, a long line of people in winter coats seen from far away")),
        v("rv_cpk83_4.mp4"), num(1000, "PEOPLE", "250 DOLLS · 8 HOURS", f("a long line of shoppers in winter coats outside a store at dawn, 1983, seen from behind, breath fogging")),
        v("rv_cpk83_3.mp4", 1.0, [R("THE CRUSH", 0.62, 0.74, "vermelho")], inicio=1.5)],
 "K4": [v("rv_cpk83_6.mp4"), obj(c("a wooden baseball bat", obj=True), c("a 1983 store stockroom doorway with boxes stacked, harsh light"), "balancar", 1.0, [R("WILLIAM SHIGO", 0.6, 0.24, "amarelo")]),
        dat(["“GET BACK,", "YOU'RE BREAKING", "MY LEGS.”"], AZ, 1.1)],
 "K5": [kb(c("a 1983 hospital emergency room corridor with an empty wheelchair and crutches against the wall, night"), 1.0, [R("BROKEN LEG", 0.62, 0.26, "vermelho")]), v("rv_cpk83_1.mp4"),
        dat(["CHARLESTON, W.VA."], f("a 1983 department store toy department in disarray, boxes knocked onto the floor, no people")),
        dat(["“IT GOT UGLY.”"], AM)],
 "K6": [kb(c("a 1983 Milwaukee baseball stadium in winter, snow on the empty seats and field, gray sky")),
        sp(f("a leather baseball glove and a credit card lying on a snowy stadium bleacher, 1983")),
        kb(c("a vintage four-engine bomber airplane flying low over a snowy baseball stadium, cartoon"), 1.0, [R("A RADIO JOKE", 0.62, 0.26, "magenta")]),
        kb(c("a 1983 radio studio with a big microphone, an ON AIR lamp glowing red (no text), headphones on the desk"))],
 "K7": [kb(c("a 1980s county government building with columns and a flag, Long Island, winter")),
        dat(["JAMES PICKEN", "NASSAU COUNTY", "CONSUMER AFFAIRS"], AZ), v("rv_cpk83_2.mp4"),
        obj(c("a boxy 1980s television set with a blank glowing screen", obj=True), c("a 1983 den with plaid couch and shag carpet, no people"), "pulsar", 1.0, [R("ADS: SUSPENDED", 0.6, 0.74, "vermelho")]),
        cx([["FALSE ADVERTISING?", True]], AM)],
 "K8": [cx([["NEW LAW", False]], c("empty courthouse steps on a gray day in 1983, a few pigeons")), v("rv_natal_12.mp4")],
 "P2": [kb(c("crutches leaning against a decorated Christmas tree in a 1983 living room, no people")), v("rv_natal_14.mp4"),
        nextup(c("a small red plastic toy missile, about an inch long", obj=True), "SWALLOWED.")],
 # 3 · Battlestar Galactica, os mísseis (1978–79)
 "B1": [card("BATTLESTAR GALACTICA TOYS", "1978–1979", "FIRES MISSILES", c("a 1978 living room at Christmas with a wood-cabinet TV, shag carpet and a decorated tree"),
             c("a generic white toy space fighter with red missile launchers on the wings, 1970s plastic toy, no markings", obj=True)),
        kb(c("a 1978 TV screen showing a generic cartoon starfield with tiny spaceships, in a wood TV cabinet")), v("rv_natal_5.mp4"),
        obj(c("a cutaway diagram-style drawing of a spring-loaded toy missile launcher, spring visible, no text", obj=True), c("a 1978 workbench in a garage with tools on a pegboard"), "pulsar"),
        sp(f("boxed 1970s space toys on a toy store shelf, 1978, plain boxes, no people"))],
 "B2": [bp("teste", ["1¼ INCH"], 1.0),
        obj(c("a tiny red plastic toy missile lying next to a wooden ruler", obj=True), f("a 1978 kitchen table with a plastic tablecloth, a cereal bowl, morning light"), "pulsar", 1.0, [R("1¼ INCH", 0.62, 0.26, "amarelo")]),
        kb(c("a 1970s toy box side panel with a small blank sticker label area, close-up")),
        dat(["“DO NOT POINT OR FIRE", "RED MISSILES INTO MOUTH", "OR TOWARD FACE.”"], AM, 1.3), v("rv_cpsc_7.mp4", 1.0, [R("ACCIDENTS", 0.62, 0.26, "vermelho")])],
 "B3": [pend("doc_cpsc_1979_battlestar_cap.png", "CPSC release #79-001 (11/01/1979)", "RECALL · JAN 1979", "Source: U.S. CPSC, 1979 (public domain)"),
        v("rv_cpsc_1.mp4"), kb(c("a quiet 1979 hospital pediatric corridor at night, a single lamp, empty")), v("rv_cpsc_2.mp4")],
 "B4": [obj(c("a padded mailing envelope with a few small red plastic missiles spilling out", obj=True), c("a 1979 post office counter with a brass scale and mail slots"), "balancar"),
        obj(c("a small die-cast toy race car, shiny blue", obj=True), f("a 1979 kitchen table with an opened padded envelope, morning light"), "pulsar", 1.0, [R("FREE CAR", 0.62, 0.26, "verde")]),
        cx([["FIRES MISSILES", False]], c("a 1979 toy factory assembly line with white plastic spaceship toys, no people"), 1.0, titulo="1979 MODEL"),
        v("rv_cpsc_3.mp4")],
 "B5": [dat(["IT'S A GOOD STORY."], c("a stack of yellowed old newspapers on a wooden chair")), v("rv_cpsc_9.mp4"),
        kb(c("a government archive room with tall metal filing cabinets, one drawer open"), 1.0, [R("THE PAPERWORK", 0.62, 0.26, "ciano")])],
 "B6": [pend("doc_fr_1979_smallparts_cap.png", "44 FR 34892 (13/06/1979), regra de peças pequenas (16 CFR 1501)", "SMALL PARTS RULE · 1979", FR.format(1979)),
        lt([["1973", "PROPOSED"], ["1979", "FINAL"]], f("long shelves of bound government documents in an archive, soft light")), v("rv_cpsc_8.mp4"),
        obj(c("a small clear plastic test cylinder with a tiny toy part inside it", obj=True), c("a 1970s safety laboratory bench with instruments"), "pulsar", 1.0, [R("UNDER 3 ONLY", 0.62, 0.26, "vermelho")]),
        v("rv_cpsc_5.mp4")],
 "B7": [cx([["RECALL", True], ["REDESIGN", True], ["NEW RULE", False]], AZ), v("rv_cpsc_6.mp4"),
        sp(f("a 1979 baby crib with soft wooden blocks inside, nursery, warm light, no people"), 1.0, [R("AIMED AT BABIES", 0.62, 0.26, "magenta")])],
 "P3": [kb(c("a 1996 toy store parking lot at night with Christmas lights, boxy minivans")), v("rv_natal_7.mp4"), v("rv_natal_6.mp4"),
        nextup(c("a fuzzy red generic plush monster toy laughing, round eyes, orange nose", obj=True), "TRAMPLED.")],
 # 4 · Tickle Me Elmo (1996)
 "E1": [card("TICKLE ME ELMO", "1996", "SOLD OUT", c("a 1996 toy store aisle decorated for Christmas, shelves of plush toys"),
             c("a plain window toy box with a red plush toy inside, blank packaging", obj=True)),
        tv("rv_elmo_1.mp4", 1.0, legenda="TV AD, 1996"), v("rv_elmo_2.mp4"), dat(["DECEMBER 1996."], f("a 1996 shopping mall at night with Christmas lights and a big tree, no people")),
        v("rv_elmo_3.mp4")],
 "E2": [num(100000, "THE FORECAST", "TYCO · FALL 1996", c("a 1996 toy company office with a sales chart on the wall and plush toys on a shelf")),
        kb(c("an empty 1996 TV talk show studio stage with a couch, a desk and a pile of gift boxes, studio lights")),
        num(1000000, "NEW FORECAST", "WITHIN A WEEK", f("a tall stack of cardboard shipping cartons in a warehouse, 1996")), v("rv_elmo_8.mp4")],
 "E2b": [obj(c("a brown plush toy chimpanzee with long arms", obj=True), c("a 1990s toy fair booth with tables and display shelves, no people"), "balancar", 1.0, [R("A TICKLING CHIMP", 0.6, 0.24, "amarelo")]),
         grade(12, 12, c("a 1990s conference room with a long table and empty chairs"), 1.0, [R("12 COMPANIES: NO", 0.6, 0.18, "vermelho")]),
         kb(c("a toy designer's workbench with plush prototypes, fabric swatches and sketches (blank), 1990s")), v("rv_elmo_9.mp4")],
 "E3": [dat(["FREDERICTON, N.B."], c("a big-box discount store exterior in a snowy Canadian town, 1996, no signs")), v("rv_elmo_4.mp4"),
        num(48, "ELMOS", "ONE STORE · ONE SATURDAY", f("a store back room with a few cardboard boxes stacked on a cart, 1996"))],
 "E4": [v("rv_elmo_5.mp4"), kb(c("a store stockroom with a rolling ladder against tall shelves of boxes"), 1.0, [R("ROBERT WALLER, CLERK", 0.58, 0.24, "amarelo")]),
        dat(["“THEY", "RUSHED US.”"], AM)],
 "E5": [v("rv_elmo_6.mp4"), kb(c("an ambulance with flashing lights parked outside a big store at night in the snow"))],
 "E6": [sp(f("a 1996 newspaper classified ads page on a table, prices circled in red marker, text unreadable"), 1.0, [R("UP TO ~30×", 0.62, 0.26, "vermelho")]),
        num(30, "THE STORE PRICE", "CLASSIFIED ADS · 1996", c("a 1996 kitchen table with a newspaper and a cordless phone"), sufixo="×")],
 "E7": [cx([["RECALL", False], ["FINE", False], ["LAW", False]], c("a completely empty toy store shelf after a sale, 1996")), v("rv_natal_8.mp4"), v("rv_natal_9.mp4"), v("rv_elmo_7.mp4")],
 "E7b": [kb(c("a cargo airplane on a runway at night being loaded with cardboard boxes")), sp(f("the cargo hold of a plane full of cardboard boxes, 1996")),
         kb(c("a container port in Asia at dusk with cranes and stacked shipping containers")),
         dat(["NEIL FRIEDMAN · TYCO:", "“NO ONE PLANS", "A SHORTAGE.”"], AM, 1.2)],
 "P4": [kb(c("a 1996 living room on Christmas morning, torn wrapping paper and open boxes, no people")), v("rv_natal_4.mp4"),
        nextup(c("a doll's open mouth with a plastic french fry going in, close-up, no face beyond the mouth", obj=True), "HAIR.")],
 # 5 · Snacktime Cabbage Patch Kids (1996)
 "S1": [card("SNACKTIME KIDS", "1996", "IT EATS", c("a 1996 kids' playroom with a toy kitchen and a beanbag, no people"),
             c("plastic toy snacks: an orange carrot, yellow french fries and a cookie", obj=True)),
        v("rv_snack_3.mp4"), tv("rv_snack_1.mp4", 1.0, legenda="TV AD, 1996"),
        sp(f("a doll in a plain window box on a 1996 toy store shelf, other boxes behind, no people"), 1.0, [R("THE DOLL THAT ATE", 0.6, 0.26, "magenta")])],
 "S2": [v("rv_snack_2.mp4"), obj(c("a tiny pastel toy backpack for a doll", obj=True), c("a child's bedroom carpet with scattered toy snacks, no people"), "balancar", 1.0, [R("THE OFF SWITCH", 0.6, 0.24, "amarelo")]),
        bp("teste", ["MOTORIZED JAWS", "NO STOP"]),
        kb(c("a long strand of brown hair caught between two plastic doll jaws, extreme close-up, cartoon"), 1.0, [R("CHOMP.", 0.62, 0.26, "vermelho")])],
 "S3": [kb(c("a 1996 government office with phones and stacks of paper on desks, no people")),
        sp(f("a stack of handwritten complaint letters on an office desk, 1996")),
        num(35, "REPORTS", "HAIR OR FINGERS · BY END OF DEC.", c("a desk with an open file folder and a coffee mug, office at night")),
        lt([["AUG", "SHIPPING"], ["DEC", "REPORTS"]], AZ)],
 "S4": [pend("doc_cpsc_1996_snacktime_cap.png", "Aviso conjunto CPSC + Mattel de 31/12/1996 (etiquetas de alerta)", "WARNING LABELS · DEC 31, 1996", "Source: U.S. CPSC, 1996 (public domain)"),
        doc("doc_cpsc_1997_snacktime.png", "PULLED · JAN 6, 1997"), dockb("doc_cpsc_1997_snacktime_refund.png", "Source: U.S. CPSC, 1997 (public domain)", 1.0, [R("$40 BACK", 0.62, 0.26, "verde")]),
        kb(c("a toy store shelf with a big empty gap where one product used to be"))],
 "S4a": [num(500000, "ALREADY SOLD", "ABOUT", f("a pile of wrapped Christmas presents under a tree, 1996")),
         dat(["“JUST MAKING", "IT OFFICIAL.”"], AZ)],
 "S4b": [num(80000000, "ADOPTED", "SINCE 1983", c("a huge mountain of generic soft cloth dolls with yarn hair, cartoon")),
         obj(c("a framed fancy certificate with a ribbon seal, completely blank", obj=True), f("a 1996 kitchen counter with a doll box and wrapping paper"), "flutuar")],
 "S5": [v("rv_snack_4.mp4"), dat(["ANN BROWN", "CPSC CHAIRMAN"], c("an agency press room with a podium, flags and rows of empty chairs")),
        dat(["“UPSETTING TO", "CHILDREN AND ADULTS.”"], AM)],
 "S6": [cx([["NEW RULE", False]], c("a government hallway with closed office doors, 1997")), v("rv_cpsc_12.mp4"),
        dat(["“NO SERIOUS", "SAFETY HAZARD.”"], f("a test laboratory bench with a doll seen from behind and measuring instruments, 1997")),
        lt([["DEC 31", "LABELS"], ["JAN 6", "GONE"]], AZ)],
 "P5": [v("rv_furby_3.mp4"), kb(c("a 1998 kid's bedroom at night, a fuzzy toy with glowing eyes on a shelf, no people")),
        nextup(c("a generic fuzzy robot owl toy with big eyes and a small beak", obj=True), "SPY?")],
 # 6 · Furby e a NSA (1998–99)
 "F1": [card("FURBY", "1998–1999", "TOP SECRET?", c("a 1998 toy store holiday display with fuzzy toys on pedestals"),
             c("a plain window toy box with a fuzzy owl-like robot toy inside, blank packaging", obj=True)),
        tv("rv_furby_1.mp4", 1.0, legenda="TV AD, 1998"), v("rv_furby_2.mp4"),
        sp(f("a fuzzy owl-like robot toy sitting on a bookshelf in a 1998 living room, lamp light")),
        dat(["DECEMBER 1998."], c("a snowy suburban street at night in 1998 with Christmas lights"))],
 "F2": [foto("foto_nsa_hq.png", "Photo: National Security Agency (public domain)", 1.0, [R("NSA", 0.62, 0.26, "ciano")]), v("rv_furby_4.mp4"),
        obj(c("a tiny cassette recorder and a small microphone", obj=True), c("an office desk in 1998 with a typed memo (text unreadable) and a coffee cup"), "pulsar", 1.0, [R("RECORDERS: BANNED", 0.6, 0.74, "vermelho")]),
        dat(["“TOYS LIKE", "FURBIES”"], f("a long secure government corridor with a security checkpoint, 1998, no people"))],
 "F3": [dat(["ROGER SHIFFMAN", "TIGER ELECTRONICS"], c("a 1999 press conference room with microphones on a table")),
        dat(["“ABSOLUTELY NO ABILITY", "TO DO ANY RECORDING", "WHATSOEVER.”"], AM, 1.2), v("rv_furby_5.mp4")],
 "F4": [foto("foto_furbies_2006.png", "Photo: danieljordahl, CC BY 2.0", 1.0, [R("NO MICROPHONE MEMORY", 0.58, 0.24, "amarelo")]), bp("teste", ["WORDS PRE-LOADED", "UNLOCKED ON A TIMER"]),
        obj(c("a small green circuit board with a tiny speaker and wires", obj=True), c("a toy repair workbench with tiny screwdrivers"), "pulsar"),
        kb(c("an old wind-up alarm clock next to a fuzzy owl toy on a nightstand"), 1.0, [R("ON A SCHEDULE", 0.62, 0.26, "ciano")])],
 "F5": [cx([["FURBY RULE", False]], c("a guard desk at a secure building entrance, 1999, no people")),
        sp(f("a fuzzy owl toy left alone on a security guard's desk, 1999")), dat(["SAME OLD", "RECORDER BAN."], AZ)],
 "P6": [kb(c("a 1998 suburban garage at night, door half open, a faint orange glow inside")), v("rv_pw_8.mp4"),
        nextup(c("a red kids' battery-powered ride-on jeep toy, no markings", obj=True), "FIRE.")],
 # 7 · Power Wheels (1998–2001)
 "W1": [card("POWER WHEELS", "1998–2001", "HIDDEN FIRES", c("a 1990s suburban driveway on a sunny day, a garage and a basketball hoop"),
             c("a 12-volt toy car battery with a wall charger and cord", obj=True)),
        tv("rv_pw_1.mp4", 1.0, legenda="TV AD, 1992"), v("rv_pw_4.mp4"), v("rv_pw_5.mp4"),
        sp(f("a huge wrapped present box under a Christmas tree, 1990s living room, no people"))],
 "W2": [doc("doc_cpsc_1998_powerwheels.png", "RECALL · OCT 22, 1998"),
        num(10000000, "VEHICLES", "UP TO · RECALLED", c("rows of red and pink toy ride-on cars in a warehouse")), v("rv_pw_3.mp4"),
        obj(c("a melted, scorched plastic electrical connector with wires", obj=True), f("a garage workbench with tools, 1998"), "pulsar", 1.0, [R("OVERHEAT", 0.62, 0.26, "vermelho")])],
 "W3": [doc("doc_cpsc_1998_powerwheels_fires.png", "~150 FIRES"), kb(c("a dark garage with an orange fire glow coming from a small toy car, no people")),
        v("rv_pw_6.mp4"), sp(f("a charred plastic toy car in a garage corner, smoke stains on the wall"))],
 "W4": [num(116, "FIRES IT HEARD ABOUT", "STARTING IN 1995", c("a corporate file room with boxes of folders")),
        sp(f("a row of metal office file cabinets, mid-1990s")), v("rv_pw_7.mp4"),
        lt([["1995", "FIRST FIRES"], ["1998", "RECALL"]], c("a 1990s corporate headquarters building with glass windows"))],
 "W4b": [kb(c("a single envelope going through a mail slot at a government office")), dat(["ONLY AFTER", "THE AGENCY ASKED."], AZ)],
 "W5": [dat(["ANN BROWN", "CPSC CHAIRMAN"], f("a federal agency hallway in 1998 with flags")),
        dat(["“KNEW ABOUT HUNDREDS", "OF PROBLEMS… YET DID", "NOTHING FOR YEARS.”"], AM, 1.2),
        kb(c("a red toy ride-on jeep parked in a dark garage, a phone charger cord running to the wall"))],
 "W6": [pend("doc_fr_2001_powerwheels_cap.png", "66 FR 32328 (14/06/2001), acordo da multa de US$ 1,1 mi", "$1.1M · 2001", FR.format(2001)),
        num(1100000, "CIVIL PENALTY", "RECORD FOR A TOY COMPANY", f("stacks of dollar bills on a wooden desk"), prefixo="$"),
        dat(["“DENYING THE", "ALLEGATIONS.”"], AZ),
        grade(3, 3, c("a checkbook and a fountain pen on a desk"), 1.0, [R("3 INSTALLMENTS", 0.6, 0.2, "amarelo")]),
        obj(c("a wooden judge's gavel", obj=True), c("an empty courtroom with wooden benches"), "balancar")],
 "P7": [kb(c("a 2007 kids' craft table with bead trays and a spray bottle")), sp(f("a frosty window with a Christmas wreath, early November")),
        nextup(c("a small clear jar of tiny colorful beads", obj=True), "COMA.")],
 # 8 · Aqua Dots (2007)
 "A1": [card("AQUA DOTS", "2007", "AGES 4+", c("a bright 2007 kids' craft corner with a table and art supplies"),
             c("a plastic tray with tiny colorful beads fused into a little flower picture", obj=True)),
        tv("rv_aqua_4.mp4", 1.0, legenda="TV AD, 2007"), v("rv_aqua_5.mp4"), v("rv_aqua_6.mp4"), v("rv_aqua_2.mp4", 1.0, [R("“ARTS & CRAFTS”", 0.6, 0.26, "magenta")])],
 "A2": [obj(c("a laboratory bottle of clear liquid chemical, blank label", obj=True), c("a chemistry laboratory with glassware"), "pulsar", 1.0, [R("1,5-PENTANEDIOL", 0.6, 0.24, "verde")]),
        kb(c("a big factory building in southern China in 2007, trucks in the yard")),
        obj(c("a blue plastic chemical drum, unmarked", obj=True), f("a factory floor with conveyor belts, 2007"), "balancar", 1.0, [R("1,4-BUTANEDIOL", 0.6, 0.24, "vermelho")]),
        v("rv_aqua_1.mp4")],
 "A3": [bp("teste", ["1,4-BUTANEDIOL", "→ GHB IN THE BODY"]), doc("doc_cpsc_2007_aquadots_coma.png", "COMA · 2007"),
        kb(c("a ball-and-stick molecule model floating, cartoon")), sp(f("an empty hospital pediatric bed with a monitor, 2007, no people")),
        dat(["GHB:", "THE “KNOCKOUT DRUG”"], AM)],
 "A4": [kb(c("an ambulance at night in the rain, 2007")), num(5, "DAYS IN HOSPITAL", "ANOTHER CHILD", f("a hospital window at night")), v("rv_cpsc_11.mp4")],
 "A4b": [kb(c("a recall notice taped to a toy store shelf next to small craft kit boxes, text unreadable"), 1.0, [R("RECALL · NOV 7, 2007", 0.6, 0.24, "vermelho")]), num(4200000, "KITS RECALLED", "NOV 7, 2007", c("warehouse pallets stacked with small craft kit boxes")),
         sp(f("stacks of small craft kit boxes on a store shelf, 2007"))],
 "A5": [lt([["NOV 7", "RECALL"], ["DEC 25", "CHRISTMAS"]], f("a half-decorated Christmas tree in a living room, 2007")),
        kb(c("a wrapped present next to a small jar of colorful beads under a Christmas tree"))],
 "A6": [dat(["RICHARD O'BRIEN", "CPSC"], c("the Shenzhen skyline in 2007 at dusk")), kb(c("a factory production line with trays of tiny colorful beads, workers seen from behind")),
        sp(f("a typed diplomatic telegram on a desk, text unreadable, a pen beside it")), dat(["“BEADS THAT", "STUCK BETTER”"], AZ),
        kb(c("a cheap generic chemical sack next to an expensive one on a factory shelf"))],
 "A7": [pend("doc_fr_2011_spinmaster_cap.png", "76 FR 68167 (03/11/2011), multa de US$ 1,3 mi da Spin Master", "$1.3M · 2011", FR.format(2011)),
        num(1300000, "CIVIL PENALTY", "SPIN MASTER · 2011", f("a desk with a legal settlement folder and a pen"), prefixo="$"),
        cx([["REPORTED IN TIME", False]], c("an office with a wall clock and an inbox overflowing")),
        kb(c("the U.S. Capitol at dusk, 2008"), 1.0, [R("A BIGGER CHANGE", 0.62, 0.26, "ciano")]), sp(f("a thick law book open on a wooden table"))],
 "P8": [kb(c("hospital surgery doors with a red light above, empty corridor")), v("rv_mag_5.mp4"), v("rv_natal_10.mp4"),
        nextup(c("colorful plastic magnetic building rods and shiny steel balls", obj=True), "SURGERY.")],
 # 9 · Magnetix (2005–07)
 "M1": [card("MAGNETIX", "2005–2007", "SWALLOWED", c("a 2005 family playroom with a rug and a toy shelf, no people"),
             c("a tower built from colorful magnetic rods and steel balls", obj=True)),
        tv("rv_mag_1.mp4", 1.0, legenda="TV AD, 2005"), v("rv_mag_2.mp4", 1.0, inicio=1.5), v("rv_mag_3.mp4"),
        obj(c("a tiny shiny cylinder magnet falling out of a cracked plastic rod", obj=True), f("a carpet with scattered building pieces"), "pulsar", 1.0, [R("IT FALLS OUT", 0.6, 0.26, "vermelho")])],
 "M2": [bp("teste", ["2+ MAGNETS", "PINCH THROUGH THE WALLS"]), kb(c("a simple cartoon diagram of loops of intestine with two small magnets attracting through the walls, no text")),
        v("rv_mag_4.mp4", 1.0, [R("SMALL MAGNETS", 0.62, 0.26, "amarelo")]),
        obj(c("two small round magnets snapping together", obj=True), c("a dark plain background with soft spotlight"), "pulsar")],
 "M3": [kb(c("a rainy suburban street near Seattle at dusk, 2005, wet pavement")), dat(["THANKSGIVING", "2005."], f("an empty Thanksgiving dinner table in dim light"))],
 "M4": [doc("doc_cpsc_2006_magnetix.png", "RECALL · MARCH 2006"), num(3800000, "SETS", "OFFERED REPLACEMENT", c("a warehouse of toy building set boxes")),
        dat(["“UNUSUALLY", "ABUSIVE PLAY”"], f("broken plastic building rods on a playroom floor")), v("rv_mag_6.mp4")],
 "M4b": [num(1000, "COMPLAINTS", "BEFORE FIRST REPORT", c("a big pile of letters and printed emails on a desk"), sufixo="+"),
         sp(f("an office phone and an inbox of mail, 2006")), v("rv_cpsc_10.mp4")],
 "M5": [doc("doc_cpsc_2007_magnetix_expanded.png", "APRIL 2007 · 4M+"), num(27, "CHILDREN HURT", "INTESTINAL INJURIES", c("a hospital children's ward hallway, empty")),
        dat(["NANCY NORD", "ACTING CPSC CHAIRMAN"], f("a federal agency building in Maryland, 2007")),
        dat(["“DEEPLY CONCERNED”"], AM)],
 "M5b": [doc("doc_hearing_2007_magnetix.png", "SENATE · 2007", cred=HR), dat(["SEN. DICK DURBIN:", "“A GUNSHOT WOUND", "TO THE STOMACH”"], AZ, 1.1)],
 "M6": [kb(c("a standards committee meeting table with toy samples and binders, no faces")), dat(["ASTM F963-07", "FIRST MAGNET LIMIT"], f("a shelf of thick standards binders")),
        cx([["VOLUNTARY", True], ["LAW", False]], c("an open binder of guidelines on a desk")), dat(["A GUIDELINE,", "NOT A LAW."], AM)],
 "M7": [kb(c("a large crack running through a brick wall")), dat(["THE HOLE."], AZ)],
 "P9": [v("rv_chumbo_1.mp4"), v("rv_natal_3.mp4", 1.0, [R("LEAD SOLDIER", 0.62, 0.26, "amarelo")]), nextup(c("a small painted wooden preschool toy figure with chipped yellow paint", obj=True), "LEAD.")],
 # 10 · tinta com chumbo → CPSIA 2008
 "L1": [card("LEAD-PAINT TOYS", "2007–2008", "RECALLED", c("a 2007 preschool playroom with colorful toys on low shelves"),
             c("an open can of bright yellow paint with a brush on top", obj=True)),
        kb(c("toddler toys scattered on a playroom rug: a toy phone, blocks and a pull toy, no people")),
        sp(f("close-up of a painted plastic toy with chipped paint, 2007")), v("rv_chumbo_12.mp4"),
        dat(["SUMMER 2007."], c("a sunny 2007 suburban backyard with a kiddie pool, no people"))],
 "L2": [doc("doc_cpsc_2007_fisherprice.png", "RECALL · AUG 2, 2007"), num(967000, "TOYS", "FISHER-PRICE · AUG 2007", c("a factory paint line with toy parts on hooks")),
        doc("doc_cpsc_2007_sarge.png", "SARGE · AUG 2007"), v("rv_chumbo_2.mp4")],
 "L3": [v("rv_chumbo_3.mp4"), kb(c("hands sorting toys on a kitchen table into a trash bag, only hands visible")), v("rv_chumbo_4.mp4"),
        sp(f("a toy box overflowing next to a fireplace with stockings, 2007"))],
 "L4": [doc("doc_hearing_2007_senado.png", "SENATE · SEPT 2007", cred=HR), dat(["BOB ECKERT", "MATTEL CEO"], c("a Senate hearing room witness table with microphones and name plates (blank)")),
        dat(["“AS A DAD.”"], AM)],
 "L4b": [dat(["< ½ OF 1%"], f("a long conveyor belt of painted toys in a factory")), dat(["“THAT NUMBER", "SHOULD BE ZERO.”"], AZ), doc("doc_hearing_2007_sarge.png", "HEARING · 2007", cred=HR)],
 "L5": [doc("doc_hearing_2007_camara.png", "HOUSE · SEPT 2007", cred=HR),
        kb(c("a busy import dock with shipping containers and cranes, 2007"), 1.0, [R("NO REQUIREMENT", 0.62, 0.26, "vermelho")]), v("rv_chumbo_5.mp4"), v("rv_chumbo_6.mp4")],
 "L6": [doc("doc_cpsia_2008_titulo.png", "LAW · AUG 14, 2008", cred=ST), v("rv_cpsia_1.mp4"), doc("doc_cpsia_2008_600ppm.png", "LEAD LIMITS", cred=ST),
        num(90, "PPM IN TOY PAINT", "CPSIA · 2008", c("a laboratory with a lead analyzer and painted toy samples")), doc("doc_cpsia_2008_100ppm.png", "THIRD-PARTY TESTING", cred=ST),
        v("rv_chumbo_7.mp4"), dockb("doc_fr_1977_leadpaint_ban.png", FR.format(1977), 1.0, [R("1977: 600 PPM", 0.62, 0.26, "amarelo")])],
 "L7": [P("VideoCheio", 1.0, [R("REMEMBER?", 0.62, 0.26, "amarelo")], clip="rv_gilbert_6.mp4", inicio=0, callback=True), v("rv_chumbo_8.mp4"), v("rv_chumbo_10.mp4"),
        kb(c("an accredited toy testing laboratory with a technician's gloved hands holding a toy under a lamp"))],
 "L8": [v("rv_chumbo_11.mp4"), v("rv_cpsia_2.mp4"), v("rv_chumbo_9.mp4")],
 # fecho (≤ 20 s): lição + "naughty list" + cartão do 002
 "FC1": [v("rv_cpsia_3.mp4"), v("rv_natal_2.mp4"), kb(c("a wrapped Christmas gift with a small blank paper tag tied on, under a tree")), v("rv_cpsia_4.mp4"),
         dat(["NAUGHTIEST NAME", "ON THE LIST:", "THE RULEBOOK."], f("an old leather rulebook on a snowy windowsill, Christmas lights"), 1.2)],
 "FC2": [v("rv_cpsia_5.mp4", 0.6), obj(c("a single shiny old copper one-cent coin seen at an angle, no readable text", obj=True), c("an old candy store counter with glass jars of penny candy"), "pulsar", 0.8),
         P("CartaoVideo", 1.8, [], titulo="THE MOST DANGEROUS VINTAGE CANDY EVER SOLD", img="thumb_002_A.jpg", texto="WATCH NEXT", fita=True)],
}

# reserva: se uma captura PENDENTE falhar na etapa 2, o plano vira KenBurns de um destes (um por pendência; nunca repetir)
RESERVA = {k: c(p) for k, p in [
    ("doc_cpsc_1979_battlestar_cap.png", "a 1979 newspaper on a breakfast table next to a small white toy spaceship, headline area blank"),
    ("doc_fr_1979_smallparts_cap.png", "a government typewriter on a desk with a stack of blank typed pages, 1979"),
    ("doc_cpsc_1996_snacktime_cap.png", "a fax machine printing a page in a 1996 office, page text unreadable"),
    ("doc_fr_2001_powerwheels_cap.png", "a signed legal settlement on a desk with a pen and a small toy car, text unreadable"),
    ("doc_fr_2011_spinmaster_cap.png", "a government notice pinned on a corkboard next to a small jar of beads, text unreadable"),
]}

MAX_MIN0 = 2.3       # minuto 0: planos curtos (≥ 28 trocas)
MAX_PLANO = 4.0
PRIMEIRO_ITEM = {"G1", "K1", "B1", "E1", "S1", "F1", "W1", "A1", "M1", "L1"}


def gerar(AQUI, blocos):
    clips = {x["arquivo"]: x for x in json.loads((AQUI / "midia" / "clips.json").read_text())}
    docs_pos = json.loads((AQUI / "midia" / "docs_pos.json").read_text()) if (AQUI / "midia" / "docs_pos.json").exists() else {}
    falta = [b["id"] for b in blocos if b["id"] not in PL]
    sobra = [k for k in PL if k not in {b["id"] for b in blocos}]
    if falta or sobra:
        raise SystemExit(f"blocos sem planos: {falta} · planos sem bloco: {sobra}")
    sb, t, avisos = [], 0.0, []
    for b in blocos:
        planos = [dict(p, props=dict(p["props"])) for p in PL[b["id"]]]
        planos.sort(key=lambda p: 0 if p["tipo"] == "CartaoItem" else 1)
        dur_b = b["dur_est"]
        lim = []
        for p in planos:
            if "clip" in p:
                cl = clips.get(p["clip"])
                d = (cl["dur"] if cl else 3.0) - 0.05 - (p["props"].get("inicio") or 0)
                lim.append(max(0.6, min(d, 5.0)))
            elif p["tipo"] == "NextUp":
                lim.append(2.0)
            else:
                lim.append(MAX_PLANO)
        # distribui pelo peso, respeitando os limites (água que transborda vai para os outros)
        durs = [0.0] * len(planos)
        livres = set(range(len(planos)))
        resto = dur_b
        while livres:
            pw = sum(planos[i]["peso"] for i in livres)
            cand = {i: resto * planos[i]["peso"] / pw for i in livres}
            estour = [i for i in livres if cand[i] > lim[i]]
            if not estour:
                for i in livres:
                    durs[i] = cand[i]
                break
            for i in estour:
                durs[i] = lim[i]
                resto -= lim[i]
                livres.discard(i)
        if sum(durs) < dur_b - 0.05:
            avisos.append(f"{b['id']}: faltam {dur_b - sum(durs):.1f} s de planos (todos no limite)")
        for n, (p, d) in enumerate(zip(planos, durs)):
            props = dict(p["props"])
            ref = props.pop("docs_pos_ref", None)
            if ref and ref in docs_pos and docs_pos[ref].get("box"):
                props["docs_pos"] = [docs_pos[ref]["box"]]
            fonte = "Remotion"
            if "clip" in p:
                cl = clips.get(p["clip"])
                props["cred"] = cl["cred"] if cl else "Source: [PENDENTE]"
                fonte = cl["tipo"] if cl else "PENDENTE"
                if p["tipo"] == "VideoCheio" and fonte == "terceiro":
                    props["moldura"] = True
                props["clip_dur"] = round(d, 2)
            elif p["tipo"] in ("DocGrifo",) or str(props.get("img", "")).startswith("doc_"):
                fonte = "documento"
            elif str(props.get("img", "")).startswith("foto_"):
                fonte = "foto-arquivo"
            elif any(str(x).endswith(".png") for x in props.values()):
                fonte = "Codex+Remotion"
            sb.append(dict(id=f"{b['id']}-{n + 1}", bloco=b["id"], item=b["item"], tipo=p["tipo"], ini=round(t, 2), dur=round(d, 2),
                           fonte=fonte, rotulos=p["rotulos"], props=props))
            t += d
    total = t
    # ── checagens: repetição, tamanho, ritmo ──
    uso = {}
    for p in sb:
        for k in ("img", "clip", "objeto", "fundo"):
            a = p["props"].get(k)
            if isinstance(a, str) and a.lower().endswith((".png", ".jpg", ".mp4")):
                uso.setdefault(a, []).append((p["id"], p["props"].get("callback")))
    seg_clip = {}
    for p in sb:
        cp = p["props"].get("clip")
        if cp and not p["props"].get("callback"):
            i0 = p["props"].get("inicio") or 0
            seg_clip.setdefault(cp, []).append((i0, i0 + p["dur"]))
    def sobrepoe(segs):
        segs = sorted(segs)
        return any(segs[i + 1][0] < segs[i][1] - 0.01 for i in range(len(segs) - 1))
    rep = {a: u for a, u in uso.items() if len(u) > 1 and not (len(u) == 2 and u[1][1])
           and not (a.endswith(".mp4") and not sobrepoe(seg_clip.get(a, [])) and not any(cb for _, cb in u))}
    if rep:
        raise SystemExit(f"asset repetido: {rep}")
    callbacks = sum(1 for a, u in uso.items() if any(cb for _, cb in u))
    W, H = 1920, 1080

    def area(p):
        tp, pr = p["tipo"], p["props"]
        if tp == "VideoCheio":
            return 0.86 if pr.get("moldura") else 1.0
        if tp in ("KenBurns", "StillParallax", "ObjetoAnimado"):
            return 1.0
        if tp in ("Datilo", "Numero", "CheckX", "LinhaTempo", "Grade"):
            return 1.0 if str(pr.get("fundo", "")).endswith(".png") else 0
        return {"TVRetro": 0.27, "DocGrifo": 0.33, "CartaoItem": 0.12, "NextUp": 0.06, "CartaoVideo": 0.34}.get(tp, 0)
    midia = [p for p in sb if area(p) > 0]
    cheios = [p for p in midia if area(p) >= 0.85]
    t_midia = sum(p["dur"] for p in midia)
    min0 = sum(1 for p in sb if p["ini"] < 60)
    itens_ini = {}
    for p in sb:
        if p["item"] and p["item"] not in itens_ini:
            itens_ini[p["item"]] = p["ini"]
    p10 = {k: sum(1 for p in sb if p["item"] == k and p["ini"] < v0 + 10) for k, v0 in itens_ini.items()}
    seg = {}
    for p in sb:
        seg[p["fonte"]] = seg.get(p["fonte"], 0) + p["dur"]
    terc = [p for p in sb if p["fonte"] == "terceiro"]
    usados = {p["props"]["clip"] for p in sb if "clip" in p["props"]}
    nao_usados = sorted(set(clips) - usados)
    longos = [p["id"] for p in sb if p["dur"] > 4.05]
    curtos = [p["id"] for p in sb if p["dur"] < 0.9 and p["tipo"] not in ("NextUp",)]
    molduras_item = {}
    for p in sb:
        if p["tipo"] in ("TVRetro", "Polaroid") or (p["tipo"] == "StillParallax" and p["props"].get("cheio") is False):
            molduras_item[p["item"]] = molduras_item.get(p["item"], 0) + 1
    stats = dict(duracao_est_s=round(total, 1), planos=len(sb), trocas_por_min=round(len(sb) / (total / 60), 1),
                 trocas_minuto_0=min0, planos_10s_iniciais_item=p10,
                 assets_distintos=len(uso), assets_distintos_min=round(len(uso) / (total / 60), 1), callbacks=callbacks,
                 pct_planos_midia_cheia=round(100 * len(cheios) / max(1, len(midia)), 1), pct_tempo_com_midia=round(100 * t_midia / total, 1),
                 molduras_por_item=molduras_item,
                 stills_codex_cartoon=sum(1 for k in CENAS if k.startswith("C")) , objetos_codex=sum(1 for k in CENAS if k.startswith("O")),
                 stills_codex_foto=len(FOTOS), reserva_codex=len(RESERVA), docs_pendentes=PEND,
                 segundos_por_fonte={k: round(x, 1) for k, x in seg.items()},
                 terceiros_s=round(sum(p["dur"] for p in terc), 1), terceiros_pct=round(100 * sum(p["dur"] for p in terc) / total, 1),
                 maior_terceiro_s=round(max([p["dur"] for p in terc] or [0]), 2),
                 clipes_usados=len(usados), clipes_nao_usados=nao_usados, planos_acima_4s=longos, planos_abaixo_0_9s=curtos, avisos=avisos)
    (AQUI / "storyboard.json").write_text(json.dumps(dict(stats=stats, planos=sb), ensure_ascii=False, indent=1) + "\n")
    (AQUI / "cenas.json").write_text(json.dumps([dict(id=k, prompt=x) for k, x in CENAS.items()], ensure_ascii=False, indent=1) + "\n")
    (AQUI / "cenas-foto.json").write_text(json.dumps([dict(id=k, prompt=x) for k, x in FOTOS.items()], ensure_ascii=False, indent=1) + "\n")
    (AQUI / "midia" / "medicao-prevista.json").write_text(json.dumps(stats, ensure_ascii=False, indent=1) + "\n")
    # timeline (contrato do remotion/README.md), tempos estimados
    planos_tl = []
    for p in sb:
        d = dict(id=p["id"], tipo=p["tipo"], from_=round(p["ini"] * FPS), dur=max(1, round(p["dur"] * FPS)),
                 rotulos=[dict(r, t=round(r["t"] * p["dur"] * FPS)) for r in p["rotulos"]], **p["props"])
        if p["tipo"] == "CartaoItem":
            d["trans"] = "whip"
        if d.get("inicio") is not None:
            d["inicio"] = round(d["inicio"] * FPS)          # contrato: inicio em quadros
        planos_tl.append({k: x for k, x in d.items() if x is not None})
    itens = {}
    for p in sb:
        if p["item"]:
            itens.setdefault(p["item"], [p["ini"], p["ini"] + p["dur"]])
            itens[p["item"]][1] = p["ini"] + p["dur"]
    nomes = {b["item"]: b["nome"] for b in blocos if b["nome"]}
    selo = [dict(de=round(a * FPS), ate=round(z * FPS), num=None, nome=nomes.get(k, "")) for k, (a, z) in itens.items()]
    fim_hook = next(p["ini"] for p in sb if p["bloco"] == "G1")
    tl = dict(fps=FPS, durationInFrames=round(total * FPS), planos=planos_tl,
              overlays=dict(letreiro=dict(texto="CHRISTMAS TOYS · PULLED FROM SHELVES · ", de=round(fim_hook * FPS), ate=round(total * FPS)), selo=selo))
    (AQUI / "src").mkdir(exist_ok=True)
    (AQUI / "src" / "timeline-est.json").write_text(json.dumps(tl, ensure_ascii=False) + "\n")
    # STORYBOARD.md
    L = ["# STORYBOARD · come-again/003-christmas-toys (ajustes de 08/12/2026 + REGRAS-002)", "",
         "Gerado por `roteiro.py` + `storyboard_plan.py` (não edite à mão). Tempos **estimados** pelas palavras (a etapa 2 ancora no Whisper e recalcula). "
         "Fonte: `liberado` = CPSC CC BY / domínio público (VideoCheio sem moldura); `terceiro` = fair use (≤ 5 s, sem áudio, VideoCheio com moldura ou TVRetro, narração por cima); "
         "`documento` = release CPSC / Federal Register / audiência / lei (domínio público); `foto-arquivo` = foto real (crédito no plano); "
         "`Codex+Remotion` = still gerado (cartoon ou foto vintage com ILLUSTRATION); `Remotion` = grafismo em código. "
         "**Nenhum asset se repete** (assert no gerador); único callback: rv_gilbert_6 em L7. Licenças: `licencas.md`.", "", "## Números", "", "| | valor |", "|---|---|"]
    for k, x in stats.items():
        L.append(f"| {k} | {x} |")
    L += ["", "## Planos", "", "| # | tempo | tipo | conteúdo | rótulos | fonte |", "|---|---|---|---|---|---|"]
    for p in sb:
        pr = p["props"]
        keys = [k for k in ("nome", "texto", "titulo", "linhas", "clip", "img", "objeto", "fundo", "ate", "rotulo", "marcos", "itens", "carimbo", "cotas", "palavra", "cred") if k in pr and pr[k] not in (None, "")]
        cont = "; ".join(f"{k}={pr[k]}" for k in keys[:5]).replace("|", "/")[:170]
        rot = " · ".join(r["txt"] for r in p["rotulos"])
        L.append(f"| {p['id']} | {p['ini']:.1f}–{p['ini'] + p['dur']:.1f} | {p['tipo']} | {cont} | {rot} | {p['fonte']} |")
    L += ["", "## Documentos a capturar na etapa 2 (fonte primária; reserva Codex se falhar)", "", "| arquivo | fonte | reserva |", "|---|---|---|"]
    L += [f"| {k} | {x} | {RESERVA.get(k, '')} |" for k, x in PEND.items()]
    L += ["", "## Stills do Codex, cartoon e objetos (`cenas.json`, estilo do `canal.yaml`; O* = objeto para recorte)", "", "| id | prompt |", "|---|---|"]
    L += [f"| {k} | {x[:160]} |" for k, x in CENAS.items()]
    L += ["", "## Stills foto vintage (`cenas-foto.json`, `--visual canais/come-again/biblia/visual-foto.yaml`, StillParallax com ILLUSTRATION)", "", "| id | prompt |", "|---|---|"]
    L += [f"| {k} | {x[:160]} |" for k, x in FOTOS.items()]
    L += ["", "Cartão final: `public/img/thumb_002_A.jpg` = cópia de `../002-vintage-candy/thumbs/thumb-A.jpg` (etapa 2)."]
    (AQUI / "STORYBOARD.md").write_text("\n".join(L) + "\n")
    print(json.dumps({k: x for k, x in stats.items() if k not in ("docs_pendentes",)}, ensure_ascii=False))
