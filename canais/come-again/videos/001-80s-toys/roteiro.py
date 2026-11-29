#!/usr/bin/env python3
"""Fonte única do roteiro de come-again/001-80s-toys ("The Most Dangerous 80s Toys Ever Sold"), 29/11/2026.

Uso: cd <esta pasta> && python3 roteiro.py        (python3 puro)
Gera: SCRIPT.md, blocos.json e, quando o storyboard (storyboard_plan.py) existir, storyboard.json, cenas.json,
cenas-foto.json, STORYBOARD.md e src/timeline-est.json (tempos ESTIMADOS; a etapa 2 ancora no Whisper da voz real).

Bíblia: canais/come-again/biblia/ (roteiro.md: hook dos modelos, item de ~1,7 min, ordem curioso → mais grave no penúltimo →
consertado, fecho com lição + CTA curto). Embalagem aprovada: EMBALAGEM.md (crivo r3). Ângulo: ANGULO.md ("a regra que cada um
deixou"). Fatos: SOURCES.md (todo número tem fonte primária; nada vem de transcrição da manada).
Blocos: H1 hook · G arma de brinquedo · V robô-leão · T cama elástica · K baú · L lawn darts · B balões e bolinhas ·
A triciclo (ATV) · C clackers · P1–P7 pontes · F1 fecho. IDEIA = abre ideia nova (o storyboard troca de componente ali).
Escrita para a fala: números por extenso; "…" só na virada; blocos ≤ ~45 palavras.
"""
import json
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PPM = 158                 # Verity, medido na amostra B2 (Hipótese até este vídeo)
PAUSA_FRASE = 0.32        # s entre frases (voz por frase, canal.yaml)
PAUSA_IDEIA = 0.35        # s extra antes de bloco IDEIA (build.py)

TITULOS = {"A": "The Most Dangerous 80s Toys Ever Sold", "B": "8 Popular 80s Toys Regulators Caught Too Late",
           "C": "The 80s Toys Behind Today's Safety Rules"}
PROMESSA = ("Eight things kids really had in the 1980s that really hurt people, and the exact rule each one left behind "
            "(the orange tip on a toy gun, the choking warning on the box, the hinge on the toy-box lid), with the real "
            "government documents on screen.")

B = []


def bloco(bid, texto, ideia=False, item=None, nome=None):
    B.append(dict(id=bid, texto=" ".join(texto.split()), ideia=ideia, item=item, nome=nome))


# ───────────── HOOK (≈12 s): 2 extremos concretos → título falado → frase do ângulo → "But first…" ─────────────
bloco("H1", """From a toy gun law inside an energy bill, to a machine legally labeled "not a toy"… these are the most dangerous eighties toys ever sold. Each one left a rule behind. But first…""", ideia=True)

# ───────────── 1 · ARMA DE BRINQUEDO REALISTA (curioso; paga a Thumb C e a promessa no 1º minuto e meio) ─────────────
bloco("G1", """Number one. The realistic toy gun. If you were a kid in the eighties, you probably had one. Dark plastic, the weight and outline of the real thing. From across a parking lot, nobody could tell the difference.""", ideia=True, item=1, nome="REALISTIC TOY GUNS")
bloco("G2", """And that was the danger. Not the toy itself. The one second someone had to decide whether it was real.""", item=1)
bloco("G3", """Between 1982 and 1986, New York City alone recorded one thousand, nine hundred and two felony arrests involving a toy
or imitation gun. That's from a police inspector's testimony to the state senate.""", ideia=True, item=1)
bloco("G4", """A federal review of news reports from late 1985 to late 1988 found forty-one toy gun incidents, and twenty deaths.
The report itself warned that a sample from newspapers is biased.""", item=1)
bloco("G5", """Those are the cases somebody wrote down. The rule came too late for all of them. It took years before Congress acted.""", ideia=True, item=1)
bloco("G5b", """On November fifth, 1988, a new law said toy guns had to be marked, so an officer could tell.""", item=1)
bloco("G5c", """And here's the strange part. It wasn't a toy law. It was Section Four of the Federal Energy Management Improvement Act. A toy rule, tucked inside a bill about how
the federal government manages its energy.""", item=1)
bloco("G6", """From May fifth, 1989, every new toy gun needed a blaze-orange plug in the barrel, set no deeper than six millimeters.
Or an orange band. Or a see-through body. Or bright colors all over.""", item=1)
bloco("G6b", """Replicas of guns designed before 1898 were left out, and so were traditional BB and pellet guns. The same law also
ordered a federal study of toy guns and crime. It came out in June 1990.""", item=1)
bloco("G7", """Today the rule is enforced by the Consumer Product Safety Commission. So that little orange tip you've seen your whole
life? Technically, it's energy policy.""", item=1)

bloco("P1", """But while toy guns looked dangerous on purpose, this next one looked like a cartoon. The problem was the paint.""")

# ───────────── 2 · ROBÔ-LEÃO COM TINTA DE CHUMBO ─────────────
bloco("V1", """Number two. The robot lions. In 1985, a lot of kids wanted the Voltron lions: five of them, snapping together into one
giant robot from a hit cartoon. The big set felt serious in your hands. Heavy, painted, part metal.""", ideia=True, item=2, nome="ROBOT LION TOYS")
bloco("V2", """Here's the catch. On the sets made in Taiwan, the paint on those metal parts carried more lead than federal law allowed.""", item=2)
bloco("V3", """On November twelfth, 1986, the government announced the recall. About two hundred and three thousand deluxe sets,
and eight hundred and sixty-six thousand miniatures, on sale since July 1985.""", ideia=True, item=2)
bloco("V3b", """The deluxe set cost sixty to ninety dollars. The miniature, twelve to fifteen. Plus four hundred and twenty-four
thousand loose pieces.""", item=2)
bloco("V4", """The good news: the agency had no reports of anyone being poisoned. The risk was a kid chewing or swallowing the paint.
And the lions made in Japan were fine. Owners of the others were told to stop letting kids play with them.""", item=2)
bloco("V5", """The limit wasn't new, either. Since early 1978, toy paint could hold just six hundredths of one percent lead, down from
half a percent.""", ideia=True, item=2)
bloco("V5a", """ That was the 1977 ban on lead paint for toys and children's furniture. These lions sat on store shelves for more than a
year before the recall.""", item=2)
bloco("V5b", """And the lions weren't alone. That same year, a state test in Connecticut found a wooden toy horse with six point eight
percent lead in its paint. More than a hundred times the limit.""", item=2)
bloco("V6", """The fix was a swap. Call a toll-free number, send it back, get a replacement.
The robot could defend the universe. It just couldn't pass a paint test.""", item=2)

bloco("P2", """But while nobody we know of was poisoned by a lion, this next one sent people to the emergency room by the tens of
thousands.""")

# ───────────── 3 · CAMA ELÁSTICA DE QUINTAL ─────────────
bloco("T1", """Number three. The backyard trampoline. The best afternoon of your childhood, or the worst. It started as gym equipment. Then cheaper models were sold for home use, and
it moved out next to the swing set.""", ideia=True, item=3, nome="BACKYARD TRAMPOLINES")
bloco("T2", """One mat, a ring of steel springs, a bare metal frame. No net, no padding. And very often, more than one kid on it at a
time, trying to launch each other.""", item=3)
bloco("T3", """Doctors saw it coming. The American Academy of Pediatrics put out trampoline warnings in 1977, and again in 1981,
discouraging recreational use. That second one was printed right in the journal Pediatrics.""", ideia=True, item=3)
bloco("T3b", """If you had one back then, it probably sat on bare grass, near a fence, springs out in the open. Somebody's mom watched from the kitchen window, and that counted as supervision.""",
      item=3)
bloco("T4", """The trampolines kept selling. In 1991, emergency rooms treated an estimated thirty-seven thousand, five hundred
trampoline injuries. By 1999, it was almost one hundred thousand.""", item=3)
bloco("T4b", """In 1998 alone, about six hundred and forty thousand
backyard trampolines were sold. That's about one every fifty seconds, all year long. In 2000, the agency's own headline called it a sharp
rise.""", item=3)
bloco("T5", """Then, in 1999, a new industry standard finally arrived. Not a law, a standard. Padding over the frame and the springs. No ladder in the box.
And warning labels. That same year, the pediatricians said it plainly: no trampolines at home.""", ideia=True, item=3)
bloco("T6", """So the first warning came in 1977. The padding came in 1999. Two warnings, one standard, twenty-two years. Too late for a lot of emergency rooms. Gravity is patient. Paperwork is slower.""", item=3)

bloco("P3", """But while a trampoline at least looks like it could hurt you, this next one was just the box you kept the toys in.""")

# ───────────── 4 · BAÚ DE BRINQUEDO ─────────────
bloco("K1", """Number four. The toy chest. A wooden box at the foot of the bed, with a heavy hinged lid. Every action figure you
owned ended up in there eventually.""", ideia=True, item=4,
      nome="TOY CHESTS")
bloco("K2", """A kid leans in to reach the bottom. Nothing holds the lid up. It comes down.""", item=4)
bloco("K3", """By 1983, the Consumer Product Safety Commission knew of twenty-one children who had died when a toy chest lid fell on
them.""", ideia=True, item=4)
bloco("K4", """The agency started a rule in 1982 and proposed it in March 1983. Then, that August, it voted three to two to drop it,
and rely on the industry's own voluntary standard instead.""", item=4)
bloco("K4a", """Three to two. One vote the other way, and the mandatory rule stays on the table.""", item=4)
bloco("K4b", """The standard was written through a standards group, together with the toy makers' own trade association. The
industry said ninety-eight percent of the chests made that year already complied.""", item=4)
bloco("K5", """The fix was a lid support. Lift the lid partway and let go: it can't drop more than half an inch. Owners of
old chests were told to take the lid off, or get a support from the maker.""", ideia=True, item=4)
bloco("K6", """But that voluntary standard didn't become federal law until 2009. Twenty-six years later. And as late as 2014, the agency was
still warning that supports on older chests can fail.""", item=4)
bloco("K6b", """It counted thirty-four deaths since 1996, across every kind of chest: toy chests, cedar chests, hope chests.""", item=4)
bloco("K7", """A hinge costs less than the toys inside. It still took a quarter of a century, far too late, to require one.""", item=4)

bloco("P4", """But while a toy chest only hurt you when the lid fell, this next one was designed to fall. Tip first.""")

# ───────────── 5 · LAWN DARTS ─────────────
bloco("L1", """Number five. Lawn darts. A foot long, up to half a pound, with a metal tip. Americans bought one to one and a half million of them a year.""", ideia=True, item=5, nome="LAWN DARTS")
bloco("L2", """You lobbed them high, and they came down tip first. That wasn't a flaw. That was the game.""", item=5)
bloco("L3", """In 1970, the FDA banned them as toys, with a loophole. Sell them as an adult game, keep them out of toy departments, and
print a warning on the box.""", ideia=True, item=5)
bloco("L4", """So, did the loophole work? In June 1987, federal inspectors checked lawn darts from fourteen companies. All fourteen
broke the labeling rules. Eight didn't have the required warning on the front of the box at all.""", ideia=True, item=5)
bloco("L5", """From 1978 to 1987, emergency rooms treated about six thousand, seven hundred lawn dart injuries. More than three in four were kids under fifteen. Over the years, at least three children died.""", item=5)
bloco("L5b", """In March 1988, one of the biggest retailers in America agreed to a court order over how it sold them. That May, the
commission voted two to one to start writing a ban.""", ideia=True, item=5)
bloco("L6", """That fall, Congress passed its own lawn dart law, and the commission banned them outright. Even the soft-tipped ones:
in the agency's tests, they still punched through.""", ideia=True, item=5)
bloco("L7", """On December nineteenth, 1988, eighteen years after the loophole, any lawn dart became a banned hazardous product.""",
      item=5)
bloco("L8", """So the loophole lasted eighteen years. The ban took one fall. Fourteen companies, fourteen bad labels, and one warning that never stood a chance.""", item=5)

bloco("P5", """But while lawn darts were at least a game for grown-ups, this next one came in party bags by the dozen.""")

# ───────────── 6 · BALÕES E BOLINHAS (o buraco da regra de 1980) ─────────────
bloco("B1", """Number six. Balloons and marbles. The cheapest toys in the house. Goody bags, birthday parties, the bottom of every
toy box.""", ideia=True, item=6, nome="BALLOONS & MARBLES")
bloco("B2", """On New Year's Day, 1980, a new federal test took effect. A cylinder one and a quarter inches wide. If a toy for kids
under three fit inside, it was banned.""", ideia=True, item=6)
bloco("B2b", """Where does one and a quarter inches come from? Pediatricians. An object that wide is unlikely to block a small
child's airway completely. The depth came from injury data.""", item=6)
bloco("B3", """But the rule left balloons out. A balloon can't do its job and pass that test. And the rule only covered toys for kids
under three.""", item=6)
bloco("B4", """In 1990, the Consumer Product Safety Commission looked back at the decade. From 1980 to 1989, one hundred and forty-six
children choked to death on toys and other children's products. About seventy percent involved balloons, small balls or
marbles.""", ideia=True, item=6)
bloco("B5", """And here's the detail that sank the old rule. The agency said balloon choking deaths were split about evenly between kids under three and kids over three. So even if the old rule had covered balloons, half of those kids were too old for it.""", item=6)
bloco("B5b", """The agency said balloons caused more choking deaths than any other children's product. It started writing warning
rules in 1990… and withdrew them in 1992.""", item=6)
bloco("B6", """So Congress did it. The Child Safety Protection Act, signed June sixteenth, 1994. From January 1995, balloons, marbles
and small balls had to carry a choking hazard warning. For balloons, the warning covers kids under eight.""", ideia=True,
      item=6)
bloco("B6b", """Small balls, one and three quarter inches or less, were banned outright for kids under three. And companies now had
to report choking incidents to the government.""", item=6)
bloco("B7", """Fourteen years after the test left balloons out. Too late for most of those hundred and forty-six. That choking warning you've ignored on a hundred toy boxes? It's from 1994.""",
      item=6)

bloco("P6", """But while balloons hid in goody bags, this next one was parked in the garage. And kids drove it.""")

# ───────────── 7 · TRICICLO MOTORIZADO (o mais grave) ─────────────
bloco("A1", """Number seven. The three-wheeler. Technically, not a toy. Here's why it's on this list anyway: kids rode them like one,
and the government ended up making that sentence official.""", ideia=True, item=7, nome="THREE-WHEELERS")
bloco("A2", """Three fat tires, handlebars, a small engine. Between 1980 and 1985, sales of all-terrain vehicles more than tripled.
Most of them had three wheels. According to the government, the ads pictured them as family fun.""", item=7)
bloco("A3", """The core problem was simple. Kids on adult-size machines.""", item=7)
bloco("A4", """By late 1986, the Consumer Product Safety Commission had counted six hundred and forty-four ATV deaths since 1982.
Forty-seven percent of the victims were under sixteen. And an estimated two hundred and sixty-eight thousand injuries
were treated in emergency rooms.""", ideia=True, item=7)
bloco("A5", """In December 1987, the Justice Department sued the five biggest makers, calling the vehicles an imminent hazard.""",
      item=7)
bloco("A6", """In April 1988, a federal court approved the consent decrees. No more new three-wheelers. Seventy to ninety cc machines
for riders twelve and up, bigger ones for sixteen and up. And a label on every ATV: an ATV is not a toy.""", ideia=True,
      item=7)
bloco("A6b", """The makers also had to offer free training and run a safety campaign worth about eight and a half million dollars.
A year later, undercover shoppers found fifty-six percent of dealers still gave the wrong age advice.""", item=7)
bloco("A7", """It worked. Three-wheelers went from eighty percent of ATV deaths in 1985 to under twenty percent in 1996.""",
      item=7)
bloco("A7b", """When the decrees ran out in 1998, the makers promised to keep three-wheelers off the market anyway. And in 2008, Congress banned new ones by law. When you have to print "not a toy" on something, you've already lost the argument.""",
      item=7)

bloco("P7", """But while the three-wheeler disappeared, this last one came back. Fixed.""")

# ───────────── 8 · CLACKERS (o consertado) ─────────────
bloco("C1", """Number eight. Clackers. Two hard plastic balls on a cord. Pump your hand, and they smash together, top and bottom,
faster and faster.""", ideia=True, item=8, nome="CLACKERS")
bloco("C2", """Here's why they're on an eighties list. They were an early-seventies craze… that never fully went away. The government spent the next two decades chasing them.""", item=8)
bloco("C3", """In 1971, the FDA had reports of balls that shattered in use, and balls that flew off the cord like missiles.""",
      ideia=True, item=8)
bloco("C3b", """So it set a test. Each ball had to survive ten drops of a five-pound steel weight from four feet. One chip, and it
failed. The cord had to hold a hundred pounds. Each ball, under fifty grams.""", item=8)
bloco("C3b2", """Inspectors even cut balls open to look for cracks and bubbles inside. And the box had to carry a warning.""",
      item=8)
bloco("C3c", """Two years later, a brand-new agency, the Consumer Product Safety Commission, took the rule over.""", item=8)
bloco("C4", """In 1974, federal marshals seized about fifty thousand boxes in Wisconsin. The court case is literally called United
States versus fifty thousand cardboard boxes… of clacker balls. In 1976, a federal judge ruled they were banned.""", item=8)
bloco("C4b", """And they kept turning up. In December 1985, marshals in Phoenix seized almost four thousand, six hundred more. Three
years later, a Chicago company recalled its own.""", item=8)
bloco("C5", """Then came the fix, and it came from a toy company. In 1989, it asked the government to change the rule.""",
      ideia=True, item=8)
bloco("C6", """In 1994, the rule was rewritten. Clackers whose balls ride on rigid plastic arms, swinging on a pivot, were no longer
covered. That version is legal to this day. Same clack. No shrapnel.""", item=8)

# ───────────── FECHO (≈35 s): lição transversal + CTA curto ─────────────
bloco("F1", """So that's eight eighties toys, and eight rules they left behind. An orange tip. A lead limit that finally got enforced. Padding on the springs.
""", ideia=True)
bloco("F1a", """A hinge. A ban. A warning on the balloon bag. A label that says not a toy. And a five-pound weight.""")
bloco("F1b", """You've seen most of them a thousand times. Now you know where they came from.""")
bloco("F2", """Almost every fix came after the damage. Some took one bad year. Some took twenty-six. So the next time a warning label looks ridiculous…
somebody, somewhere, earned it. Next up… we open another aisle.""")


# ───────────────────────── geração ─────────────────────────
def palavras(t):
    return len(re.sub(r"\[[^]]*\]", "", t).split())


def frases(t):
    return max(1, len([f for f in re.split(r"(?<=[.?!…])\s+", t) if f.strip()]))


_QA = AQUI / "audio" / "qa_whisper.json"
DUR_REAL = {k: v["dur"] for k, v in json.loads(_QA.read_text()).items()} if _QA.exists() else {}   # voz real (etapa 2, 29/11/2026)


def dur_est(b):
    if b["id"] in DUR_REAL:
        return DUR_REAL[b["id"]] + 0.35 + (PAUSA_IDEIA if b["ideia"] else 0)   # voz real + respiro (+ pausa antes de IDEIA)
    return palavras(b["texto"]) / (PPM / 60) + PAUSA_FRASE * frases(b["texto"]) + (PAUSA_IDEIA if b["ideia"] else 0)


def main():
    t = 0.0
    blocos = []
    for b in B:
        d = dur_est(b)
        blocos.append(dict(id=b["id"], texto=b["texto"], ideia=b["ideia"], item=b["item"], nome=b["nome"],
                           palavras=palavras(b["texto"]), ini_est=round(t, 1), dur_est=round(d, 1)))
        t += d
    total = t
    longos = [b["id"] for b in blocos if b["palavras"] > 45]
    (AQUI / "blocos.json").write_text(json.dumps(blocos, ensure_ascii=False, indent=1) + "\n")
    npal = sum(b["palavras"] for b in blocos)
    itens = {}
    for b in blocos:
        if b["item"]:
            itens.setdefault(b["item"], [0, 0.0, b["ini_est"]])
            itens[b["item"]][0] += b["palavras"]
            itens[b["item"]][1] += b["dur_est"]
    L = [f"# SCRIPT · come-again/001-80s-toys · \"{TITULOS['A']}\"", "",
         "Gerado por `roteiro.py` (não edite à mão). Fatos e fontes: `SOURCES.md`. Bíblia: `canais/come-again/biblia/roteiro.md`.", "",
         f"**Promessa:** {PROMESSA}", "",
         f"**Títulos:** T1 {TITULOS['A']} / T2 {TITULOS['B']} / T3 {TITULOS['C']}", "",
         f"**{npal} palavras · ~{int(total // 60)}:{int(total % 60):02d} estimado** a {PPM} ppm + {PAUSA_FRASE} s por frase "
         f"(Hipótese; a etapa 2 mede com a voz). Blocos > 45 palavras: {longos or 'nenhum'}.", "",
         "| item | início est. | palavras | duração est. |", "|---|---|---|---|"]
    for k, (n, d, ini) in itens.items():
        L.append(f"| {k} | {int(ini // 60)}:{int(ini % 60):02d} | {n} | {d:.0f} s |")
    L.append("")
    for b in blocos:
        tag = " · IDEIA" if b["ideia"] else ""
        L += [f"**{b['id']}**{tag} · {int(b['ini_est'] // 60)}:{b['ini_est'] % 60:04.1f}", "", b["texto"], ""]
    (AQUI / "SCRIPT.md").write_text("\n".join(L))
    print(json.dumps(dict(palavras=npal, duracao_est=f"{int(total // 60)}:{int(total % 60):02d}", blocos=len(blocos),
                          longos=longos, itens={k: v[0] for k, v in itens.items()}), ensure_ascii=False))
    sb = AQUI / "storyboard_plan.py"
    if sb.exists():
        import importlib.util
        spec = importlib.util.spec_from_file_location("storyboard_plan", sb)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        m.gerar(AQUI, blocos)


if __name__ == "__main__":
    main()
