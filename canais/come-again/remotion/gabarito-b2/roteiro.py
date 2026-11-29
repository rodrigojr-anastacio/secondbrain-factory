#!/usr/bin/env python3
"""Fonte única da amostra de ~2 min do canal novo "Pulled From Shelves" (en) — itens Lawn Darts + Clackers (28/11/2026).
Uso: cd <esta pasta> && python3 roteiro.py   (python3 puro)
Gera: SCRIPT.md, blocos.json, storyboard.json, cenas.json, STORYBOARD.md, remotion/src/timeline-A.json e timeline-B.json (tempos ESTIMADOS;
a etapa 2 recalcula com o Whisper da voz real e copia a variante escolhida para remotion/src/timeline.json).

A bíblia do canal ainda não existe: fazem o papel dela RELATORIO.md §8 (blueprint/esqueleto/voz/regras) e §12 (hook decidido) +
visual/ANALISE-VISUAL.md §3–§5. Fatos: SOURCES.md (número sem fonte não entra). Filme real: licencas.md.
Variantes: A = 4 clipes image-to-video de 5 s (rótulo "AI RECREATION"); B = idêntica, mas cada clipe vira o still do Codex com
Ken Burns + parallax (componente StillParallax). Todo o resto é igual nas duas.
"""
import json
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
_qa = AQUI / "audio" / "qa_whisper.json"
DUR_REAL = {k: v["dur"] for k, v in json.loads(_qa.read_text()).items()} if _qa.exists() else {}   # voz real (etapa 2, 29/11/2026)
WPS = 2.65            # Hipótese: voz Fish en masculina americana casual ~159 ppm (calibrar com a amostra de voz na etapa 2)
FPS = 30
META_MIN, META_MAX = 22, 25   # trocas de plano por minuto (brief; ToyAutopsy 24,4/min medido)

# ───────────────────────── fontes dos planos ─────────────────────────
F_CODEX, F_REMO, F_FILME, F_BANCO, F_IA, F_DOC = "Codex", "Remotion", "filme público", "banco", "clipe IA", "doc PD"

CENAS = []          # stills para o Codex (prompt só de conteúdo; estilo entra pelo --visual)
CENAS_FOTO = []     # stills FOTOGRÁFICOS (1º quadro dos clipes IA; na variante B viram StillParallax): visual-pfs-foto.yaml
CLIPES_IA = []      # image-to-video (variante A)


def cena(cid, prompt, alfa=False):
    """Registra um still do Codex. alfa=True: objeto isolado em fundo liso (recorte na etapa 2 para animar no Remotion)."""
    if not any(c["id"] == cid for c in CENAS):
        extra = (", single isolated object centered on a plain flat light-grey background, nothing else in frame" if alfa else
                 ", full-bleed illustration filling the entire frame edge to edge, no border, no frame")
        CENAS.append(dict(id=cid, prompt=prompt + ", no brand names, no logos, no lettering anywhere, every label blank" + extra))
    return cid + ".png"


def P(tipo, fonte, peso=1.0, rots=None, **props):
    return dict(tipo=tipo, fonte=fonte, peso=peso, rotulos=rots or [], props=props)


def R(txt, x=0.62, y=0.30, cor="amarelo", t=0.25, inc=-4):
    """Rótulo que pula (2–4 palavras). t = fração do plano em que entra. Cada rótulo = 1 'algo novo' + gancho de SFX 'pop'."""
    return dict(txt=txt, x=x, y=y, cor=cor, t=t, rot=inc)


def ia(cid, prompt_still, prompt_mov, peso=1.6, rots=None, cred=None):
    """Plano com clipe IA (A) ou still com parallax (B). Mesmo still do Codex é o 1º quadro do image-to-video."""
    CENAS_FOTO.append(dict(id=cid, prompt=prompt_still + ", no brand names, no logos, no lettering anywhere, every label blank, "
                                                         "full-bleed photo filling the entire frame, no border"))
    img = cid + ".png"
    CLIPES_IA.append(dict(id=cid, still=img, prompt=prompt_mov, dur_s=5))
    return dict(tipo="__IA__", fonte=F_IA, peso=peso, rotulos=rots or [], props=dict(img=img, clip=cid + ".mp4"))


# ───────────────────────── roteiro (blocos de áudio) + planos ─────────────────────────
# Cada bloco = 1 arquivo de voz (2–4 frases). IDEIA = abre ideia nova. Texto para a fala (4–14 palavras por frase).
B = []


def bloco(bid, texto, planos, ideia=False, item=None):
    B.append(dict(id=bid, texto=" ".join(texto.split()), planos=planos, ideia=ideia, item=item))


SALA80 = cena("C01", "a 1980s suburban backyard at golden hour, green lawn, wooden fence, a plastic lawn chair, a garden hose, "
                     "a ranch house in the background, flat cartoon background scene for motion graphics, no people")
DARDO = cena("O01", "a generic vintage lawn dart: long metal spike tip, weighted nose, red plastic tail fins, no markings, "
                    "flat vector-style cartoon illustration", alfa=True)
CLACK = cena("O02", "a generic pair of hard red plastic balls the size of golf balls joined by a short cord with a plastic finger "
                    "ring in the middle, flat vector-style cartoon illustration", alfa=True)
PATIO = cena("C02", "a 1970s school playground at recess, asphalt, chain-link fence, monkey bars, flat cartoon background scene for "
                    "motion graphics, no people")
FAMILIA = cena("C03", "a 1980s family playing a lawn game in a backyard, seen from far away, faces not visible, warm faded colors")
CAIXA_D = cena("C04", "a generic vintage 1980s boxed lawn game set on a store shelf, cheerful painted illustration of a family on the box, "
                      "all text areas blank")
RUA = cena("C05", "an empty quiet suburban street in California at dusk, palm trees, houses with lit windows, no people, calm mood")
PAI = cena("C06", "a man seen from behind at a kitchen table at night writing letters, stacks of envelopes and a typewriter, 1980s "
                  "interior, warm lamp light, face not visible")
CAIXA_C = cena("C07", "a generic 1970s toy box for a pair of plastic clacker balls on a cardboard display card, bold starburst shape "
                      "on the box, all text areas blank")
GRAMA = cena("C08", "a 1980s backyard lawn with a lawn game ring lying on the grass and two darts stuck in the ground nearby, "
                    "afternoon, no people")

# Fatos: SOURCES.md (checado em 28/11/2026). Números que entram: 1970 (FDA, brecha adulto), ~1 mi/ano, ¼–½ lb, 6.100 (1978–1986,
# ≥ 80% < 15), abril/1987 Riverside 7 anos (morreu 3 dias depois), pai em campanha, Congresso 1988 (PL 100-613), 19/12/1988;
# clackers: FDA 1971 (36 FR 22059: proibição condicionada ao teste), 10 quedas de 5 lb de 48 pol, 1985 Phoenix ~4.600 "SHATTERPROOF".

# HOOK (~10 s): "From X that… to Y that… these are the most dangerous 80s toys ever sold. But first…" (RELATORIO §12)
bloco("H1", """From a lawn game that rained metal tips, to plastic balls that could shatter at eye level…
these are the most dangerous eighties toys ever sold. But first…""", [
    P("ObjetoAnimado", F_CODEX + "+" + F_REMO, 1.2, [R("METAL TIPS", 0.64, 0.26)], fundo=SALA80, objeto=DARDO, anim="cair-cravar"),
    P("ObjetoAnimado", F_CODEX + "+" + F_REMO, 0.9, [R("AT EYE LEVEL", 0.30, 0.24, "magenta")], fundo=PATIO, objeto=CLACK, anim="balancar"),
    P("Blueprint", F_REMO, 0.6, [], modo="estilhaco", fase="estilhaco", cotas=["SHATTERS"]),
    P("TituloVideo", F_REMO, 1.4, [], texto="THE MOST DANGEROUS 80s TOYS EVER SOLD", fita=True),
    P("Polaroid", F_CODEX + "+" + F_REMO, 0.6, [], img=GRAMA, legenda="BUT FIRST…", rot=-5),
], ideia=True)

# ITEM 1 · LAWN DARTS (~60 s): objeto familiar → mecanismo → regra/brecha → números → caso → o que mudou (data). Comentário seco no fim.
bloco("L1", """Number one. Lawn darts. Americans bought about a million a year.
A foot long, metal-tipped, up to half a pound.""", [
    P("CartaoItem", F_REMO, 1.0, [], num=1, nome="LAWN DARTS", anos="1950s–1988", selo="DON'T THROW UP", fundo=SALA80),
    P("KenBurns", F_CODEX, 0.7, [], img=cena("C09", "a 1980s department store sporting goods aisle with boxed lawn game sets stacked "
      "on the shelves, no people, all labels blank"), de=[0.4, 0.5, 1.15], para=[0.6, 0.5, 1.15]),
    P("Numero", F_REMO, 0.9, [], de=0, ate=1000000, rotulo="SOLD EVERY YEAR", sub="CPSC ESTIMATE · 1–1.5 MILLION"),
    ia("V01", "close-up of an adult man's hands holding a generic vintage lawn dart with a metal spike tip and red plastic fins, "
              "backyard lawn behind, warm late-afternoon light",
       "the hands slowly turn the lawn dart to show the metal tip, shallow depth of field, gentle handheld motion, nothing else moves",
       1.3, [R("1 FT · ½ LB", 0.66, 0.70, "vermelho")]),
], ideia=True, item=1)

bloco("L2", """You lobbed them high, and they came down tip first. That wasn't a flaw. That was the game.""", [
    P("Blueprint", F_REMO, 1.3, [], modo="arco", cotas=["LOBBED HIGH", "FALLS TIP-FIRST"]),
    ia("V02", "a generic vintage lawn dart stuck point-first in green suburban grass, low angle close-up, late-afternoon light",
       "a lawn dart drops from above into the frame and sticks into the grass point first, slight wobble, grass blades move, slow motion",
       1.0, [R("NOT A FLAW", 0.34, 0.24)]),
    P("Polaroid", F_CODEX + "+" + F_REMO, 0.8, [], img=FAMILIA, legenda="THE GAME", rot=4),
])

bloco("L3", """In 1970, the FDA banned lawn darts as toys… with a loophole.
Adults only, no toy stores, and a warning on the box.""", [
    P("DocGrifo", F_DOC + "+" + F_REMO, 1.3, [], img="doc_fr_1970-12-19_p19267.png", grifo="adult", carimbo="FDA · DEC 1970",
      nota="Federal Register 35 FR 19266–19267 (19/12/1970), govinfo, domínio público: recorte do trecho da exceção (SOURCES.md)"),
    P("CheckX", F_REMO, 1.2, [], itens=[["ADULTS ONLY", True], ["NO TOY STORES", True], ["WARNING ON BOX", True]]),
    P("Datilo", F_REMO, 1.1, [], fundo="#15121C", linhas=["WARNING:", "NOT A TOY FOR USE BY CHILDREN."]),
    P("KenBurns", F_CODEX, 0.9, [R("KIDS READ IT?", 0.66, 0.28, "magenta")], img=CAIXA_D, de=[0.5, 0.5, 1.04], para=[0.5, 0.45, 1.18]),
], ideia=True)

bloco("L4", """From 1978 to 1986, emergency rooms treated an estimated six thousand, one hundred lawn dart injuries.
At least eight in ten were kids under fifteen.""", [
    P("Numero", F_REMO, 1.1, [], de=0, ate=6100, rotulo="ER VISITS", sub="1978–1986 · CPSC ESTIMATE"),
    P("ObjetoAnimado", F_CODEX + "+" + F_REMO, 1.0, [R("HEAD · FACE · EYES", 0.62, 0.72, "vermelho")], fundo=GRAMA, objeto=DARDO,
      anim="pulsar"),
    P("Grade", F_REMO, 1.0, [R("8 IN 10: UNDER 15", 0.62, 0.20, "magenta")], total=5, marcados=4, icone="crianca"),
])

bloco("L5", """Then, in April 1987, a seven-year-old girl in Riverside, California, was struck by a lawn dart.
She died three days later. Her father started a crusade to get them banned.""", [
    P("Mapa2D", F_REMO, 1.1, [], estado="CA", pino="RIVERSIDE · 1987"),
    P("Datilo", F_CODEX + "+" + F_REMO, 1.3, [], fundo=RUA, linhas=["APRIL 1987.", "SHE WAS SEVEN."]),
    P("KenBurns", F_CODEX, 1.0, [R("ONE FATHER", 0.30, 0.26, "ciano")], img=PAI, de=[0.5, 0.5, 1.04], para=[0.56, 0.48, 1.16]),
    P("DocGrifo", F_DOC + "+" + F_REMO, 1.0, [], img="doc_congrec_1988-05-18.png", grifo="ban", carimbo="CONGRESSIONAL RECORD · 1988",
      nota="Congressional Record 18/05/1988 (Will, lido pelo dep. Florio), govinfo: recorte SEM o nome da criança (SOURCES.md)"),
], ideia=True)

bloco("L6", """In 1988, Congress stepped in. And on December nineteenth, every lawn dart in America became a banned hazardous product.
Turns out a warning label can't argue with gravity.""", [
    P("DocGrifo", F_DOC + "+" + F_REMO, 1.3, [], img="doc_fr_1988-11-18_1306.png", grifo="banned hazardous product",
      carimbo="BANNED · DEC 19, 1988", nota="53 FR 46828/46839 (16 CFR 1306), govinfo, domínio público"),
    P("LinhaTempo", F_REMO, 1.2, [], marcos=[["1970", "ADULTS ONLY"], ["1987", "RIVERSIDE"], ["1988", "CONGRESS"], ["DEC 19", "BANNED"]]),
    P("CheckX", F_CODEX + "+" + F_REMO, 0.9, [], itens=[[DARDO, False], [DARDO, False], [DARDO, False]]),
    P("ObjetoAnimado", F_CODEX + "+" + F_REMO, 1.0, [R("GRAVITY 1 · LABEL 0", 0.50, 0.20)], fundo=SALA80, objeto=DARDO,
      anim="cair-cravar"),
], item=1)

# PONTE (planta o "shatterproof" que o fim do item 2 paga)
bloco("P1", """But while lawn darts at least looked dangerous, this next one came in a box that said shatterproof.""", [
    P("ObjetoAnimado", F_CODEX + "+" + F_REMO, 1.0, [], fundo=PATIO, objeto=CLACK, anim="girar", trans="whip"),
    P("KenBurns", F_CODEX, 1.0, [R("SHATTERPROOF!", 0.62, 0.30, "magenta")], img=CAIXA_C, de=[0.5, 0.52, 1.05], para=[0.5, 0.48, 1.2]),
])

# ITEM 2 · CLACKERS (~50 s)
bloco("C1", """Number two. Clackers. Two hard plastic balls on a cord.
Pump your hand, and they smash together, top and bottom, faster and faster.
In the early seventies, every playground sounded like a typewriter.""", [
    P("CartaoItem", F_REMO, 1.0, [], num=2, nome="CLACKERS", anos="1970s–1985", selo="KEEP AWAY FROM FACE", fundo=PATIO),
    ia("V03", "close-up of a person's hand holding the ring of a generic pair of red plastic balls on a cord, the balls clacking "
              "together above the hand, 1970s playground background softly blurred, face not visible",
       "the hand pumps up and down and the two plastic balls swing and strike together above and below the hand, fast rhythmic motion",
       1.3, [R("CLACK CLACK CLACK", 0.64, 0.24, "amarelo")]),
    P("Blueprint", F_REMO, 1.1, [], modo="estilhaco", fase="batida", cotas=["TOP", "BOTTOM"]),
    P("Polaroid", F_CODEX + "+" + F_REMO, 0.7, [], img=PATIO, legenda="RECESS", rot=-4),
    P("TVRetro", F_FILME, 1.1, [R("EARLY 70s", 0.70, 0.22, "ciano")], clip="filme_criancas-parquinho_1979.mp4",
      cred="Source: U.S. Consumer Product Safety Commission, 1979"),
], ideia=True, item=2)

bloco("C2", """The FDA got reports of balls that shattered mid-swing, and balls that snapped off the cord and flew like missiles.""", [
    ia("V04", "macro close-up of a red plastic toy ball on a cord with a fine crack running across it, workbench, dramatic side light, "
              "no people",
       "the crack slowly spreads across the plastic ball, tiny chips fall off, camera pushes in slowly, no people",
       1.2, [R("SHATTERED", 0.30, 0.26, "vermelho")]),
    P("Blueprint", F_REMO, 1.1, [R("SHARP PIECES", 0.66, 0.70, "vermelho")], modo="estilhaco", fase="estilhaco", cotas=["CRACK"]),
    P("ObjetoAnimado", F_CODEX + "+" + F_REMO, 0.9, [R("LIKE MISSILES", 0.62, 0.28, "magenta")], fundo=PATIO, objeto=CLACK, anim="girar"),
])

bloco("C3", """So in 1971, the FDA didn't ban the toy. It banned the bad ones.
Each ball had to survive ten hits from a five-pound steel weight, dropped from four feet. One chip, and it failed.""", [
    P("Datilo", F_REMO, 0.9, [], fundo="#15121C", linhas=["1971.", "NOT A BAN. A TEST."]),
    P("DocGrifo", F_DOC + "+" + F_REMO, 1.1, [], img="doc_fr_1971-11-19_clackers.png", grifo="10 drops", carimbo="FDA · NOV 1971",
      nota="36 FR 22059–22061 (19/11/1971), govinfo, domínio público: trecho do teste de impacto"),
    P("Blueprint", F_REMO, 1.3, [], modo="teste", cotas=["5 LB · 48 IN · 10 DROPS"]),
    P("TVRetro", F_FILME, 1.0, [R("ONE CHIP = FAIL", 0.68, 0.22, "vermelho")], clip="filme_teste-laboratorio-impacto_1974.mp4",
      cred="Source: U.S. Consumer Product Safety Commission"),
    P("CheckX", F_CODEX + "+" + F_REMO, 0.9, [], itens=[[CLACK, True], [CLACK, False], [CLACK, False]]),
], ideia=True)

bloco("C4", """Here's why it's on an eighties list. In December 1985, federal marshals in Phoenix seized almost four thousand, six hundred of them.
The box said shatterproof. In the government's test, they shattered.""", [
    P("Datilo", F_CODEX + "+" + F_REMO, 0.9, [], fundo=PATIO, linhas=["DECEMBER 1985.", "PHOENIX, ARIZONA."]),
    P("Numero", F_REMO, 1.0, [], de=0, ate=4600, rotulo="SEIZED", sub="U.S. MARSHALS · CPSC RELEASE 85-065"),
    P("LinhaTempo", F_REMO, 1.0, [], marcos=[["1971", "TEST OR BANNED"], ["1973", "CPSC TAKES OVER"], ["1985", "STILL ON SALE"]]),
    P("KenBurns", F_CODEX, 1.0, [R("SHATTERPROOF", 0.60, 0.30, "amarelo")], img=CAIXA_C, de=[0.45, 0.45, 1.2], para=[0.55, 0.5, 1.06]),
    P("Blueprint", F_REMO, 1.0, [R("SHATTERED.", 0.62, 0.72, "vermelho")], modo="estilhaco", fase="estilhaco", cotas=["CPSC TEST"]),
], item=2)

bloco("N1", """Next up… the one parents thought was the safe choice.""", [
    P("NextUp", F_REMO, 1.0, [], texto="NEXT UP"),
])

# Fatos que entram depois da checagem (SOURCES.md). Valores aqui = texto final aprovado.
FATOS = {}


def aplica_fatos():
    for b in B:
        for k, v in FATOS.items():
            b["texto"] = b["texto"].replace(f"[[{k}]]", v)
        s = json.dumps(b["planos"], ensure_ascii=False)
        for k, v in FATOS.items():
            s = s.replace(f"[[{k}]]", v.replace('"', '\\"'))
        b["planos"] = json.loads(s)


# ───────────────────────── geração ─────────────────────────
def palavras(t):
    return len(re.sub(r"\[[^]]*\]", "", t).split())


def main():
    aplica_fatos()
    pend = [m for b in B for m in re.findall(r"\[\[[A-Z0-9_]+\]\]", json.dumps(b))]
    t = 0.0
    blocos, sb_A, sb_B = [], [], []
    for b in B:
        dur = palavras(b["texto"]) / WPS + 0.35          # + respiro entre blocos
        if b["id"] in DUR_REAL:                          # etapa 2: duração real da voz (audio/qa_whisper.json) + respiro
            dur = DUR_REAL[b["id"]] + 0.35
        blocos.append(dict(id=b["id"], texto=b["texto"], ideia=b["ideia"], inicio_est=round(t, 2), dur_est=round(dur, 2)))
        tot = sum(p["peso"] for p in b["planos"])
        tp = t
        for i, p in enumerate(b["planos"]):
            d = dur * p["peso"] / tot
            base = dict(id=f"{b['id']}-{i + 1}", bloco=b["id"], item=b["item"], ini=round(tp, 2), dur=round(d, 2), fonte=p["fonte"],
                        rotulos=p["rotulos"], **p["props"])
            for var, sb in (("A", sb_A), ("B", sb_B)):
                q = dict(base)
                if p["tipo"] == "__IA__":
                    if var == "A":
                        q.update(tipo="ClipeIA", fonte=F_IA, rotulo_ia="AI RECREATION")
                        q.pop("img", None)
                    else:
                        q.update(tipo="StillParallax", fonte=F_CODEX + "+" + F_REMO, rotulo_ia="ILLUSTRATION")
                        q.pop("clip", None)
                else:
                    q["tipo"] = p["tipo"]
                sb.append(q)
            tp += d
        t += dur
    total = t
    n = len(sb_A)
    n_rot = sum(len(p["rotulos"]) for p in sb_A)
    trocas_min = n / (total / 60)
    novo_s = total / (n + n_rot)
    longos = [p["id"] for p in sb_A if p["dur"] > 4.0]
    # composição por fonte (variante A)
    comp = {}
    for p in sb_A:
        for f in p["fonte"].split("+"):
            comp[f] = comp.get(f, 0) + p["dur"]
    stats = dict(palavras=sum(palavras(b["texto"]) for b in blocos), duracao_est_s=round(total, 1), planos=n, rotulos=n_rot,
                 trocas_por_min=round(trocas_min, 1), algo_novo_a_cada_s=round(novo_s, 2), planos_acima_4s=longos,
                 stills_codex=len(CENAS), stills_foto_codex=len(CENAS_FOTO), clipes_ia_A=len(CLIPES_IA), pendencias=pend,
                 tempo_por_fonte_s={k: round(v, 1) for k, v in sorted(comp.items())})

    (AQUI / "blocos.json").write_text(json.dumps(blocos, ensure_ascii=False, indent=1) + "\n")
    (AQUI / "cenas.json").write_text(json.dumps(CENAS, ensure_ascii=False, indent=1) + "\n")
    (AQUI / "cenas-foto.json").write_text(json.dumps(CENAS_FOTO, ensure_ascii=False, indent=1) + "\n")
    (AQUI / "clipes-ia.json").write_text(json.dumps(CLIPES_IA, ensure_ascii=False, indent=1) + "\n")
    (AQUI / "storyboard.json").write_text(json.dumps(dict(stats=stats, A=sb_A, B=sb_B), ensure_ascii=False, indent=1) + "\n")

    # timelines (tempos estimados) no contrato do remotion/README.md
    for var, sb in (("A", sb_A), ("B", sb_B)):
        planos = []
        for p in sb:
            q = {k: v for k, v in p.items() if k not in ("ini", "dur", "fonte", "bloco", "item", "nota", "reserva")}
            q.update(from_=round(p["ini"] * FPS), dur=max(1, round(p["dur"] * FPS)))
            q["rotulos"] = [dict(r, t=round(r["t"] * q["dur"])) for r in p["rotulos"]]
            planos.append(q)
        for a, b2 in zip(planos, planos[1:]):          # sem buracos por arredondamento
            a["dur"] = b2["from_"] - a["from_"]
        N = round(total * FPS)
        planos[-1]["dur"] = N - planos[-1]["from_"]
        selo = []
        for it, nome in ((1, "LAWN DARTS"), (2, "CLACKERS")):
            ps = [p for p in sb if p["bloco"] in ITENS_BLOCOS[it]]
            if ps:
                de = round((ps[0]["ini"] + ps[0]["dur"]) * FPS)        # selo entra depois do cartão do item
                ate = round((ps[-1]["ini"] + ps[-1]["dur"]) * FPS)
                selo.append(dict(de=de, ate=ate, num=it, nome=nome))
        tl = dict(fps=FPS, durationInFrames=N, variante=var, estimado=not DUR_REAL, planos=planos,
                  overlays=dict(letreiro=dict(texto="80s TOYS · PULLED FROM SHELVES · ", de=round(sb[3]["ini"] * FPS), ate=N), selo=selo))
        d = AQUI / "remotion" / "src"
        d.mkdir(parents=True, exist_ok=True)
        (d / f"timeline-{var}.json").write_text(json.dumps(tl, ensure_ascii=False, indent=1) + "\n")

    # SCRIPT.md
    L = ["# SCRIPT — amostra ~2 min · Pulled From Shelves (en) · \"The Most Dangerous 80s Toys Ever Sold\" (itens 1–2)", "",
         "Gerado por `roteiro.py` (não edite à mão). Fatos e fontes: `SOURCES.md`. Hook = padrão dos modelos (RELATORIO §12).", "",
         f"**{stats['palavras']} palavras · ~{int(total // 60)}:{int(total % 60):02d} estimado a {WPS * 60:.0f} ppm** (Hipótese; calibrar com a voz).", ""]
    for b in blocos:
        L += [f"**{b['id']}**{' · IDEIA' if b['ideia'] else ''} · {b['inicio_est']:.1f}s", "", b["texto"], ""]
    (AQUI / "SCRIPT.md").write_text("\n".join(L))

    # STORYBOARD.md
    L = ["# STORYBOARD — amostra ~2 min · Pulled From Shelves (en)", "",
         "Gerado por `roteiro.py`. Tempos **estimados** pelas palavras (a etapa 2 ancora no Whisper). Variante **A** = clipes IA "
         "(`ClipeIA`, rótulo \"AI RECREATION\"); **B** = mesmo plano como still do Codex com Ken Burns + parallax (`StillParallax`). "
         "Rótulos que pulam contam como \"algo novo\" e geram gancho de SFX (`remotion/tools/sfx_hooks`).", "",
         "## Números", "", "| | valor |", "|---|---|"]
    for k, v in stats.items():
        L.append(f"| {k} | {v} |")
    L += ["", "## Planos (variante A; na B os `ClipeIA` viram `StillParallax`)", "",
          "| # | tempo | bloco | tipo | conteúdo | rótulos | fonte |", "|---|---|---|---|---|---|---|"]
    for p in sb_A:
        cont = descr(p)
        rots = " · ".join(r["txt"] for r in p["rotulos"])
        L.append(f"| {p['id']} | {p['ini']:.1f}–{p['ini'] + p['dur']:.1f} | {p['bloco']} | {p['tipo']} | {cont} | {rots} | {p['fonte']} |")
    L += ["", "## Clipes IA (só variante A) — image-to-video de 5 s a partir do still do Codex", "", "| id | still | movimento |", "|---|---|---|"]
    for c in CLIPES_IA:
        L.append(f"| {c['id']} | {c['still']} | {c['prompt']} |")
    L += ["", "## Stills do Codex (`cenas.json`)", "", "| id | prompt |", "|---|---|"]
    for c in CENAS:
        L.append(f"| {c['id']} | {c['prompt'][:160]}… |")
    (AQUI / "STORYBOARD.md").write_text("\n".join(L) + "\n")
    print(json.dumps(stats, ensure_ascii=False, indent=1))


ITENS_BLOCOS = {1: ("L1", "L2", "L3", "L4", "L5", "L6"), 2: ("C1", "C2", "C3", "C4")}


def descr(p):
    t = p["tipo"]
    if t in ("ClipeIA", "StillParallax"):
        c = next(c for c in CLIPES_IA if c["id"] + ".mp4" == p.get("clip") or c["still"] == p.get("img"))
        return f"{c['id']}: {c['prompt'][:90]}"
    keys = [k for k in ("nome", "texto", "legenda", "linhas", "modo", "estado", "pino", "ate", "rotulo", "marcos", "itens", "img",
                        "objeto", "anim", "clip", "carimbo", "fundo") if k in p]
    s = "; ".join(f"{k}={p[k]}" for k in keys[:4])
    return s.replace("|", "/")[:150]


if __name__ == "__main__":
    main()
