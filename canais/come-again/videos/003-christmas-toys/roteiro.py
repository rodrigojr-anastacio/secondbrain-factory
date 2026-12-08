#!/usr/bin/env python3
"""Fonte única do roteiro de come-again/003-christmas-toys ("The Most Controversial Christmas Toys Ever Made"), 08/12/2026.

Uso: cd <esta pasta> && python3 roteiro.py        (python3 puro)
Gera: SCRIPT.md, blocos.json e, com storyboard_plan.py, storyboard.json, cenas.json, cenas-foto.json, STORYBOARD.md,
src/timeline-est.json e midia/medicao-prevista.json (tempos ESTIMADOS; a etapa 2 ancora no Whisper da voz real).

Bíblia: canais/come-again/biblia/ (prevalece) + estrutura do 002 (REGRAS-002: 10 itens de 80–100 s, sem "Number N" falado,
virada no começo do item, caso com adulto nomeado, comentário seco, "o que mudou" em ≤ 2 frases, ponte que vende o dano do
próximo, fecho ≤ 20 s com CTA para o vídeo anterior) + ajustes visuais de 08/12/2026 (visual.md §topo).
Embalagem: EMBALAGEM.md (crivo em CRIVO.md). Ângulo: ANGULO.md. Fatos: SOURCES.md (pesquisa/fatos.md).
Blocos: H1 hook · G Gilbert U-238 · K tumulto Cabbage Patch 1983 · B mísseis Battlestar · E Tickle Me Elmo · S Snacktime ·
F Furby/NSA · W Power Wheels · A Aqua Dots · M Magnetix · L chumbo 2007 → CPSIA · P1–P9 pontes · F1–F2 fecho (FC).
IDEIA = abre ideia nova (o storyboard troca de componente ali). Escrita para a fala: números por extenso, anos em dígitos.
"""
import json
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PPM = 170                 # Verity s2.1-pro (decisão 08/12): 0.93 deu 173 ppm no 002; alvo 165–175 (biblia/voz.md)
PAUSA_FRASE = 0.14        # tts_fish.py --pausa-frase 0.14 (padrão do 002)
PAUSA_IDEIA = 0.35        # s extra antes de bloco IDEIA (build.py)

TITULOS = {"A": "The Most Controversial Christmas Toys Ever Made",
           "B": "(par B reprovado no crivo r3: sem T2)",
           "C": "10 Christmas Toys That Went Horribly Wrong"}
PROMESSA = ("Ten Christmas toys Americans really bought, from a 1950 science kit with real uranium to beads recalled seven "
            "weeks before Christmas 2007: the scandal each one caused, and what changed after each one (sometimes nothing), "
            "ending with the 2008 law that is why every toy under the tree today passes a lab test.")

B = []


def bloco(bid, texto, ideia=False, item=None, nome=None):
    B.append(dict(id=bid, texto=" ".join(texto.split()), ideia=ideia, item=item, nome=nome))


# ───────────── HOOK (≤ 12 s): extremos dos itens 1 e 8 → título falado ─────────────
bloco("H1", """From a science kit with real uranium inside, to craft beads that became a knockout drug when swallowed… these
are the most controversial Christmas toys ever made.""", ideia=True)

# ───────────── 1 · GILBERT U-238 ATOMIC ENERGY LAB (objeto da Thumb A; fecha antes de 1:45) ─────────────
bloco("G1", """And every one of them landed somebody on a naughty list. But first, the box that ticked. Christmas, 1950. A
science set under the tree sounds perfectly normal. This one came with a Geiger counter and four little jars of real
uranium ore.""", ideia=True, item=1, nome="U-238 ATOMIC ENERGY LAB")
bloco("G2", """It was called the U-238 Atomic Energy Lab, and it came from Alfred Carlton Gilbert, the New Haven toy maker who
had already sold America the Erector Set.""", item=1)
bloco("G3", """Inside were radioactive sources, a cloud chamber where you could watch particles streak by like tiny shooting
stars, and a viewer that let you see flashes of radiation in the dark. The ads called it the closest man had come to
watching the atom.""", ideia=True, item=1)
bloco("G4", """And the strangest thing in the box wasn't the uranium. It was a booklet from the federal government, called
Prospecting for Uranium, and it came with the kit as standard equipment.""", ideia=True, item=1)
bloco("G5", """The manual did have one warning. Don't open the ore jars, because the rocks tend to flake and crumble, and you'd
risk spreading radioactive ore around your laboratory. The laboratory, of course, being a kid's bedroom.""", item=1)
bloco("G6", """So how many families bought one? Hardly any. Gilbert himself later blamed the high price and the sophistication of
the thing, which is a polite way of saying parents looked at it and said no.""", item=1)
bloco("G7", """What changed after? Nothing. No law and no recall, just a kit that disappeared from the catalog after 1951,
because parents wouldn't pay for it.""", ideia=True, item=1)
bloco("G8", """Hold on to that government booklet, though. Washington shows up in one more box on this list, and that time, it
brings rules.""", item=1)

bloco("P1", """Uranium, at least, sat quietly in a jar. Thirty-three Christmases later, the dangerous part of the toy aisle was
the shoppers.""")

# ───────────── 2 · TUMULTO DA CABBAGE PATCH, 1983 (cena da Thumb B; começa até 2:00) ─────────────
bloco("K1", """Cabbage Patch Kids. A soft doll with yarn hair, and a birth certificate and adoption papers in every box. About
as harmless as a toy gets, right? Well, not in November 1983.""", ideia=True, item=2, nome="CABBAGE PATCH RIOTS")
bloco("K2", """The maker, Coleco, ran TV ads all fall, and the stores simply didn't have the dolls. Coleco's president, Arnold
Greenberg, told Time magazine exactly how it worked: we create the demand itself.""", item=2)
bloco("K3", """At a Zayre store in Wilkes-Barre, Pennsylvania, about a thousand people waited eight hours for two hundred and fifty
advertised dolls. When it was finally time, the line turned into a crush.""", ideia=True, item=2)
bloco("K4", """A department manager named William Shigo grabbed a baseball bat to hold the crowd back. His words, as Time reported
them: get back, you're breaking my legs.""", item=2)
bloco("K5", """A woman from nearby Kingston left with a broken leg. In Charleston, West Virginia, another store watched what Time
called a near riot, and the manager summed it up in three words: it got ugly.""", item=2)
bloco("K6", """In Milwaukee, two radio hosts joked that the dolls would be dropped from a bomber over the ballpark, and people
actually showed up in the freezing cold, holding baseball gloves and credit cards.""", ideia=True, item=2)
bloco("K7", """So what changed? In Nassau County, New York, the consumer affairs commissioner, James Picken, accused Coleco of false
advertising for selling a doll on TV that nobody could buy. And Coleco suspended its TV ads, at least for a while.""",
      ideia=True, item=2)
bloco("K8", """No law came out of it. Just a toy company told to please stop advertising its toy.""", item=2)

bloco("P2", """But at least that broken leg came from the crowd. Five Christmases earlier, the hazard came out of the box, fired by a
spring.""")

# ───────────── 3 · MÍSSEIS DE MOLA DO BATTLESTAR GALACTICA, 1978 (mito derrubado) ─────────────
bloco("B1", """Battlestar Galactica toys. The show premiered in September 1978, and by Christmas, kids wanted the Colonial Viper,
the spaceship that fired little red missiles. Spring-loaded rockets were nothing new. So what was different this time?""",
      ideia=True, item=3, nome="BATTLESTAR MISSILES")
bloco("B2", """The missiles were about an inch and a quarter long, which is just the right size to fit in a small mouth. In
December, after a few accidents, Mattel added a warning label: do not point or fire red missiles into mouth or toward
face.""", item=3)
bloco("B3", """The label came too late, and it wasn't enough. That January, the government and Mattel announced a recall, because children had swallowed or
inhaled the missiles, including a four-year-old who died.""", ideia=True, item=3)
bloco("B4", """The deal for families: mail the red missiles back, and get a free Hot Wheels car. Which is one way to apologize,
with a different toy from the same company. The 1979 Vipers didn't fire at all.""", item=3)
bloco("B5", """Now, you may have heard this is where the choking hazard warning came from. It's a good story. The paperwork says
otherwise.""", ideia=True, item=3)
bloco("B6", """The small-parts rule the government finished that June had been in the works since 1973, and it only covers toys
for children under three. These spaceships were made for older kids, so that rule wouldn't even have touched them.""",
      item=3)
bloco("B7", """So what changed? A recall and a redesign. The rule everybody credits was already on its way, and it was aimed at
babies.""", ideia=True, item=3)

bloco("P3", """And if a missile in the mouth sounds bad, the next Christmas toy put a store clerk in the hospital without ever
leaving its box.""")

# ───────────── 4 · TICKLE ME ELMO, 1996 (nada mudou) ─────────────
bloco("E1", """Tickle Me Elmo. You squeezed him, he giggled, and after a few squeezes he shook all over and laughed like crazy.
One fuzzy red doll. Who fights over that? Well, in December 1996, a lot of grown-ups.""", ideia=True, item=4,
      nome="TICKLE ME ELMO")
bloco("E2", """The toy maker, Tyco, went into the fall expecting to sell about a hundred thousand. Then a TV talk show host started
giving them away on air, and within a week the forecast jumped to a million.""", item=4)
bloco("E2b", """Funny thing is, the toy almost wasn't Elmo. It started out as a tickling chimp that a dozen companies turned down,
and nearly became a Tasmanian Devil before Sesame Street got it.""", item=4)
bloco("E3", """On a Saturday in mid-December, a Wal-Mart in Fredericton, New Brunswick, got forty-eight Elmos, and a crowd had
been waiting in line for hours.""", ideia=True, item=4)
bloco("E4", """A clerk named Robert Waller was bringing the boxes down from the shelves when somebody yelled that the Elmos were
there. In his words: they rushed us.""", item=4)
bloco("E5", """He was trampled and sent to the hospital. The Elmos, for the record, were completely unharmed.""", item=4)
bloco("E6", """Within days, classified ads were asking up to almost thirty times the store price, for a doll that just laughed.""",
      ideia=True, item=4)
bloco("E7", """The fix? Officially, there wasn't one. No recall, no fine, no law, because the toy itself was never the problem.""",
      ideia=True, item=4)
bloco("E7b", """Tyco just chartered planes to fly more Elmos in from Asia, and cut back its TV ads. As Tyco's preschool president,
Neil Friedman, put it: no one plans a shortage.""", item=4)

bloco("P4", """But while Elmo only hurt the people who wanted him, the next doll went after the kids who got her.""")

# ───────────── 5 · SNACKTIME CABBAGE PATCH KIDS, 1996 (callback do item 2) ─────────────
bloco("S1", """Remember the doll from the riot? Years later, the same Cabbage Patch line came back for Christmas 1996 with
a new trick: Snacktime Kids, the dolls that ate.""", ideia=True, item=5, nome="SNACKTIME KIDS")
bloco("S2", """You fed them plastic carrots and French fries, and motorized jaws pulled the food in. The only off switch? Take off
the doll's little backpack. Which is hard to do while it's chewing on your hair.""", item=5)
bloco("S3", """By the end of December, the Consumer Product Safety Commission had a stack of reports of hair or fingers caught
in those jaws, on a doll Mattel had been shipping since August.""", ideia=True, item=5)
bloco("S4", """On New Year's Eve, the agency and Mattel announced warning labels. Six days later, Mattel pulled the doll from
every store in the country, and offered forty dollars back for each one.""", item=5)
bloco("S4a", """A Mattel spokesman called it "just making it official." For that Christmas morning, it was a little late.""",
      item=5)
bloco("S4b", """The release that ended it even opened with a brag: more than eighty million Cabbage Patch dolls had been
adopted since 1983.""", item=5)
bloco("S5", """The agency's chairman, Ann Brown, said the incidents could be upsetting to children and adults. Which is a very
official way to describe a doll eating your hair.""", item=5)
bloco("S6", """And the rule that came after? There wasn't one. The doll was gone within a week. The official release even
said that neither Mattel's testing nor the government's had found a serious safety hazard.""", ideia=True, item=5)

bloco("P5", """And if a doll that eats hair sounds creepy, the next toy spooked the National Security Agency.""")

# ───────────── 6 · FURBY NA NSA, 1998–99 (≤ 80 s; ninguém se machucou; nada mudou) ─────────────
bloco("F1", """Furby. A fuzzy robot owl that started out speaking its own language, then slowly switched to English, as if it
were learning from you. That was the whole selling point. And in December 1998, that was the problem.""", ideia=True,
      item=6, nome="FURBY")
bloco("F2", """That month, an internal memo went around the NSA. Personal recording equipment was already banned in its spaces,
and the memo said that included toys like Furbies, with built-in recorders that repeat the audio.""", item=6)
bloco("F3", """When the story broke in January, the man selling Furby, Roger Shiffman of Tiger Electronics, was blunt: Furby has
absolutely no ability to do any recording whatsoever.""", ideia=True, item=6)
bloco("F4", """And he was right. Furby didn't learn a thing. It just unlocked more of the English it already had, on a schedule,
so the code-breakers had been outsmarted by a stuffed owl's sales pitch.""", item=6)
bloco("F5", """The fix? Nothing new. The NSA never wrote a Furby rule. It just applied the recorder ban it already had,
to an owl.""", ideia=True, item=6)

bloco("P6", """At least a Furby couldn't hurt anybody. The next big present could start a fire in your garage, and the company
knew it.""")

# ───────────── 7 · POWER WHEELS, 1998 → multa recorde de 2001 ─────────────
bloco("W1", """Power Wheels. A little battery car that a kid could actually drive down the driveway, a few miles an hour. The big
box under the tree. The kind of gift every parent assumes somebody tested very carefully. Well.""", ideia=True, item=7,
      nome="POWER WHEELS")
bloco("W2", """In October 1998, Fisher-Price recalled up to ten million of them, because wiring and electrical parts could
overheat, melt or short out, sometimes while the car was just parked or charging.""", item=7)
bloco("W3", """The recall counted about a hundred and fifty fires, some in homes and garages, and some cars that wouldn't stop
when the kid let go of the pedal.""", ideia=True, item=7)
bloco("W4", """Then the government looked at what the company had known. Starting in 1995, Fisher-Price had heard about a hundred
and sixteen fires, and hadn't reported them the way the law requires.""", ideia=True, item=7)
bloco("W4b", """The first written report reached the government only after the agency asked for it.""", item=7)
bloco("W5", """Ann Brown, still running the safety commission, put it this way: Fisher-Price knew about hundreds of problems with
Power Wheels, yet did nothing for years.""", item=7)
bloco("W6", """So what changed? In 2001, the company agreed to a one point one million dollar civil penalty, the largest the
agency had ever imposed on a toy company, while denying the allegations. It paid in three installments.""",
      ideia=True, item=7)

bloco("P7", """And if a toy car hiding fires sounds bad, the next toy hid a drug inside a bead, and it was pulled seven weeks before
Christmas.""")

# ───────────── 8 · AQUA DOTS, 2007 (extremo B do hook) ─────────────
bloco("A1", """Aqua Dots. Tiny colored beads you arranged into a picture, sprayed with water, and they fused together. An arts
and crafts kit for ages four and up. What could be more wholesome? Well, that depends on the glue.""", ideia=True,
      item=8, nome="AQUA DOTS")
bloco("A2", """The coating that made the beads stick was supposed to use a chemical called one, five-pentanediol. At a factory in
China, a cheaper cousin went in instead: one, four-butanediol.""", item=8)
bloco("A3", """The difference is what that one does inside a body. Swallowed, it turns into G H B, the sedative often called a
knockout drug, so a child who ate the beads could pass out, or slip into a coma.""", ideia=True, item=8)
bloco("A4", """In the U.S., a toddler swallowed several dozen beads and fell into a coma, then recovered. Another child spent five
days in the hospital. """, item=8)
bloco("A4b", """On November 7th, 2007, about four point two million kits were recalled, weeks after the company first heard about
sick kids.""", item=8)
bloco("A5", """Seven weeks before Christmas. Right when they were supposed to be going under the tree.""", item=8)
bloco("A6", """Days later, a safety commission official named Richard O'Brien went to the factory in Shenzhen. According to a
diplomatic cable, the customer had asked for beads that stuck better, and the factory found a cheaper way to do it.""",
      ideia=True, item=8)
bloco("A7", """So what changed? In 2011, the maker, Spin Master, paid a one point three million dollar civil penalty for not
reporting fast enough, and denied breaking the law. By then, a much bigger change was already on the books.""",
      ideia=True, item=8)

bloco("P8", """And Aqua Dots weren't the only toy putting kids in the hospital that year. The next one sent them to surgery, and it
was made of magnets.""")

# ───────────── 9 · MAGNETIX, 2005–07 (o mais grave) ─────────────
bloco("M1", """Magnetix. Plastic rods and steel balls that snapped together into towers and bridges. A building set is the most
educational gift there is, right? Except these pieces hid tiny, powerful magnets, and the magnets could fall out.""",
      ideia=True, item=9, nome="MAGNETIX")
bloco("M2", """One magnet is no big deal. But two or more, swallowed, can find each other through the walls of the intestines, and
pinch them, twist them or tear right through.""", item=9)
bloco("M3", """That's how a twenty-month-old boy near Seattle died, on Thanksgiving Day 2005.""", ideia=True, item=9)
bloco("M4", """In March 2006, the importer, Rose Art, offered to replace millions of sets. Its first explanation, according to the
government's later account, was unusually abusive play by older siblings.""", item=9)
bloco("M4b", """And by the time it first reported the problem to the government, it already had more than a thousand consumer
complaints.""", item=9)
bloco("M5", """By April 2007, the recall had grown past four million, with twenty-seven children hurt inside, and the agency's
acting chairman, Nancy Nord, said it was deeply concerned about small, powerful magnets.""", ideia=True, item=9)
bloco("M5b", """At a Senate hearing that summer, Senator Dick Durbin compared the injury to a gunshot wound to the stomach.""",
      item=9)
bloco("M6", """So what changed? In 2007, the industry's toy standard added a magnet limit for the first time. But it was
voluntary, a guideline instead of a law, so nobody actually had to follow it.""", ideia=True, item=9)
bloco("M7", """That was the hole. And that same summer, it got too big to ignore.""", item=9)

bloco("P9", """Because that summer, America's biggest toy company had to admit what was in its paint.""")

# ───────────── 10 · VERÃO DO CHUMBO, 2007 → CPSIA, 2008 (o "consertado") ─────────────
bloco("L1", """Christmas 2007 is where this list has to end, because of what happened that summer. Painted preschool toys. Elmo,
Big Bird, Dora, the kind of toys toddlers chew on. Nobody worries about the paint, right? Well.""", ideia=True,
      item=10, nome="LEAD PAINT 2007")
bloco("L2", """On August 2nd, 2007, Fisher-Price recalled almost a million preschool toys, because a contractor in China had used
paint with too much lead. Two weeks later came more recalls, including Sarge from the movie Cars.""", item=10)
bloco("L3", """By the end of the year there had been dozens of lead recalls, and parents were going through the toy box, wondering
what to throw out, right before Christmas.""", ideia=True, item=10)
bloco("L4", """In September, Mattel's chief executive, Bob Eckert, sat in front of a Senate subcommittee and said he was there as
a CEO, but also as a dad.""", ideia=True, item=10)
bloco("L4b", """The lead toys were less than half of one percent of what they made, he said, and that number
should be zero.""", ideia=True, item=10)
bloco("L5", """Then the acting head of the safety agency, Nancy Nord, admitted the real gap: there was no existing requirement
that importers certify there was no lead paint in their toys.""", ideia=True, item=10)
bloco("L6", """So what changed? On August 14th, 2008, the Consumer Product Safety Improvement Act became law. It cut the lead
allowed in toy paint to ninety parts per million, and made independent lab testing mandatory for children's products,
that magnet limit included.""", ideia=True, item=10)
bloco("L7", """Remember Gilbert's booklet from the government, sitting in the uranium kit? This time, Washington's paperwork goes
behind every box: a test from an accredited lab.""", item=10)
bloco("L8", """So the toys made for kids under your tree this year have to pass one. It only took fifty-eight Christmases.""",
      item=10)

# ───────────── FECHO (≤ 20 s): lição + CTA falado para o 002 ─────────────
bloco("FC1", """Almost every fix on this list showed up after the toy was already wrapped. The naughtiest name on the list? The
rulebook, for showing up late.""", ideia=True)
bloco("FC2", """And if you think toys were bad, vintage candy was worse. One of them came with a real copper penny baked inside.
That one's right here.""")


# ───────────────────────── geração ─────────────────────────
def palavras(t):
    return len(re.sub(r"\[[^]]*\]", "", t).split())


def frases(t):
    return max(1, len([f for f in re.split(r"(?<=[.?!…])\s+", t) if f.strip()]))


_QA = AQUI / "audio" / "qa_whisper.json"
DUR_REAL = {k: v["dur"] for k, v in json.loads(_QA.read_text()).items()} if _QA.exists() else {}   # voz real (etapa 2)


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
    L = [f"# SCRIPT · come-again/003-christmas-toys · \"{TITULOS['A']}\"", "",
         "Gerado por `roteiro.py` (não edite à mão). Fatos e fontes: `SOURCES.md`. Bíblia: `canais/come-again/biblia/roteiro.md`.", "",
         f"**Promessa:** {PROMESSA}", "",
         f"**Títulos:** T1 {TITULOS['A']} / T2 {TITULOS['B']} / T3 {TITULOS['C']}", "",
         f"**{npal} palavras · ~{int(total // 60)}:{int(total % 60):02d} estimado** a {PPM} ppm + {PAUSA_FRASE} s por frase "
         f"(Hipótese; a etapa 2 mede com a voz Verity). Blocos > 45 palavras: {longos or 'nenhum'}.", "",
         "| item | início est. | palavras | duração est. |", "|---|---|---|---|"]
    for k, (n, d, ini) in itens.items():
        L.append(f"| {k} | {int(ini // 60)}:{int(ini % 60):02d} | {n} | {d:.0f} s |")
    L.append("")
    for b in blocos:
        tag = " · IDEIA" if b["ideia"] else ""
        L += [f"**{b['id']}**{tag} · {int(b['ini_est'] // 60)}:{b['ini_est'] % 60:04.1f}", "", b["texto"], ""]
    (AQUI / "SCRIPT.md").write_text("\n".join(L))
    print(json.dumps(dict(palavras=npal, duracao_est=f"{int(total // 60)}:{int(total % 60):02d}", blocos=len(blocos),
                          longos=longos, itens={k: [v[0], round(v[1])] for k, v in itens.items()}), ensure_ascii=False))
    sb = AQUI / "storyboard_plan.py"
    if sb.exists():
        import importlib.util
        spec = importlib.util.spec_from_file_location("storyboard_plan", sb)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        m.gerar(AQUI, blocos)


if __name__ == "__main__":
    main()
