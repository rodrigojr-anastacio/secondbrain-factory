#!/usr/bin/env python3
"""Fonte única do roteiro de come-again/002-vintage-candy ("The Most Dangerous Vintage Candy Ever Sold"), 30/11/2026.

Uso: cd <esta pasta> && python3 roteiro.py        (python3 puro)
Gera: SCRIPT.md, blocos.json e, com storyboard_plan.py, storyboard.json, cenas.json, cenas-foto.json, STORYBOARD.md,
src/timeline-est.json e midia/medicao-prevista.json (tempos ESTIMADOS; a etapa 2 ancora no Whisper da voz real).

Bíblia: canais/come-again/biblia/ + REGRAS-002 (canais/come-again/pesquisa/ritmo-2026-11-30/REGRAS-002.md, que vale por cima
da bíblia neste vídeo: 10 itens de 80–100 s, sem "Number N" falado, virada no começo do item, caso com adulto nomeado,
comentário seco no meio, "o que mudou" em ≤ 2 frases, ponte que vende o dano do próximo, fecho ≤ 20 s com CTA para o 001).
Embalagem aprovada: EMBALAGEM.md (crivo r3). Ângulo: ANGULO.md. Fatos: SOURCES.md (todo número com fonte primária).
Blocos: H1 hook · Y bala amarela (chumbo) · K caixas de prêmio · O Halloween laranja · T bugigangas na máquina ·
W bombons de uísque · C cigarro de doce · V chocolate com cumarina · Q pipoca Red 32 · M Red No. 2 · E Red No. 3 ·
P1–P9 pontes · F1–F2 fecho. IDEIA = abre ideia nova (o storyboard troca de componente ali).
Escrita para a fala: números por extenso, anos em dígitos; blocos ≤ ~45 palavras.
"""
import json
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PPM = 170                 # alvo REGRAS-002 §1 (165–175 na legendas.srt final)
PAUSA_FRASE = 0.14        # tts_fish.py --pausa-frase 0.14 (REGRAS-002 §1)
PAUSA_IDEIA = 0.35        # s extra antes de bloco IDEIA (build.py)

TITULOS = {"A": "The Most Dangerous Vintage Candy Ever Sold", "B": "10 Vintage Candies Regulators Caught Too Late",
           "C": "Vintage Candy and the Rules That Finally Stopped It"}
PROMESSA = ("Ten candies Americans really bought, from the 1870s penny counter to the 1970s candy bag, that put real people "
            "at risk, and the exact rule each one forced, with the government documents on screen.")

B = []


def bloco(bid, texto, ideia=False, item=None, nome=None):
    B.append(dict(id=bid, texto=" ".join(texto.split()), ideia=ideia, item=item, nome=nome))


# ───────────── HOOK (≤ 12 s): 2 extremos de dano concreto (itens 4 e 8) → título falado → ângulo ─────────────
bloco("H1", """From gumball machines loaded with metal toys kids could swallow, to popcorn that made a hundred and ninety-six
people sick… this is the most dangerous vintage candy ever sold. Each one changed a rule.""", ideia=True)

# ───────────── 1 · BALA AMARELA COM CROMATO DE CHUMBO (objeto da Thumb A; paga a promessa até 1:45) ─────────────
bloco("Y1", """But first, we're starting with the yellow candy. A penny bought you a handful of bright drops from the glass jar on
the counter, and the brighter the yellow, the better it sold. So what made it that yellow? Well, very often, paint.""",
      ideia=True, item=1, nome="LEAD-YELLOW PENNY CANDY")
bloco("Y2", """In 1877, the Boston Board of Health went shopping for penny candy, bag after bag, and handed the whole haul to a
Harvard chemist named Edward Wood, so he could find out what the colors were made of.""", item=1)
bloco("Y3", """What he found was that more than a third of the candy makers colored their sweets with chromate of lead, the
same chrome yellow that went into house paint. In his own report: a deadly poison in very small quantities.""",
      ideia=True, item=1)
bloco("Y4", """And Boston wasn't some strange exception. When a state chemist tested the yellow, orange and green candies a few
years earlier, thirty-six out of forty carried the very same pigment.""", item=1)
bloco("Y5", """Some of the white peppermints in Boston turned out to be about one-tenth plaster, which at least explains the
crunch.""", item=1)
bloco("Y6", """Nobody could stop it nationally, because no federal law said what candy was not allowed to contain. Every city was
on its own.""", item=1)
bloco("Y7", """The fix came in 1906, decades too late for Boston, with the Pure Food and Drug Act. It named chrome yellow, right there in the text, as something
candy could not contain.""", ideia=True, item=1)
bloco("Y8", """A year later, Harvey Wiley's food board went further and allowed just seven coal-tar colors in food. Remember that
list. Three of those seven will be back in this video, and not in a good way.""", item=1)

bloco("P1", """And if lead in the paint sounds bad, the next penny candy came with a lump of lead inside it.""")

# ───────────── 2 · CAIXAS DE PRÊMIO (chumbo, moeda, sorteio) ─────────────
bloco("K1", """Penny prize boxes. You paid one cent, bit into the candy, and sometimes there was a little surprise waiting inside.
A treat and a toy for a penny. Great deal, right? Well, that depends on the surprise.""", ideia=True, item=2,
      nome="PENNY PRIZE BOXES")
bloco("K2", """In 1931, a candy company in Charleston, South Carolina, shipped boxes of hollow penny candy down to Florida. Tucked
inside each piece of candy were little trinkets made of lead.""", item=2)
bloco("K3", """The government charged the company because lead, sealed inside something a kid puts in their mouth, counts as a
poisonous ingredient. The fine? Ten dollars. Lead was cheap, and apparently so was the penalty.""", item=2)
bloco("K4", """That same year, inspectors in western New York seized boxes of penny chocolate pigs sent by R. F. Keppel and
Brother, a candy maker in Lancaster, Pennsylvania. Inside the chocolate: a real copper cent.""", ideia=True, item=2)
bloco("K5", """The official charge called the coin a deleterious ingredient, which might have made the candy injurious to health.
The pigs were destroyed a month later.""", item=2)
bloco("K6", """Keppel's bigger business was called break and take: boxes of penny candy where a few lucky pieces hid a prize or a
free cent, sold by stores near schools, to school children, worth about two hundred and thirty-four thousand dollars a
year.""", ideia=True, item=2)
bloco("K7", """The fix came from the Supreme Court. In 1934, Justice Harlan Stone wrote that the scheme exploited children who
were unable to protect themselves, and the Federal Trade Commission could shut it down.""", ideia=True, item=2)
bloco("K8", """So the coin in the pig was illegal as food, and the gamble around it was illegal as business. The chocolate was the
only legal part of the deal.""", item=2)

bloco("P2", """But at least a coin is hard to miss. The next candy made kids sick, and it looked perfectly normal.""")

# ───────────── 3 · DOCE LARANJA DE HALLOWEEN (Orange No. 1, a 1ª das 7 cores) ─────────────
bloco("O1", """Halloween candy. The orange kind. The color in it was approved by the government, tested and certified, batch by
batch. So what could possibly go wrong? Well, nobody had set a limit on how much of it went in.""", ideia=True,
      item=3, nome="HALLOWEEN ORANGE CANDY")
bloco("O2", """One autumn, in 1950, kids started getting sick after eating an orange Halloween candy. The trouble was the color itself,
used so heavily that the dye made up as much as two percent of the candy.""", item=3)
bloco("O3", """And here's the twist. That dye, Orange Number One, was one of Harvey Wiley's seven safe colors, on the list since the
very start.""", item=3)
bloco("O4", """The industry fought to keep it anyway. In 1954, at a lawyers' meeting in Chicago, a vice president of the drug
company Eli Lilly, Walton Wheeler, said it should take more than a mere Halloween stomach ache to condemn a color.""",
      ideia=True, item=3)
bloco("O5", """The government's own tests disagreed, because in big doses the dye did real damage, and every rat on the heaviest
diet died early. A stomach ache, it turned out, was the polite version.""", item=3)
bloco("O5b", """When the government finally wrote up its findings, it said the only known case of this kind of illness in people
had been caused by that one color. The Halloween candy was the evidence.""", item=3)
bloco("O6", """The fix? In November 1955, Health Secretary Marion Folsom removed it from food. The order put it in one line: a
toxic color cannot be classified as a harmless color.""", ideia=True, item=3)
bloco("O7", """Two other colors went out with it. One of them was called Red Number Thirty-Two. Hold on to that name. It's coming
back, and it brought popcorn.""", item=3)

bloco("P3", """But while that candy came in a wrapper, the next one rolled out of a machine with metal toys a kid could inhale.""")

# ───────────── 4 · BUGIGANGAS NA MÁQUINA DE CHICLETE (extremo A) ─────────────
bloco("T1", """Gumball machines with prizes. Drop a coin, turn the crank, and maybe a tiny ring rolls out with your gum. A free bonus,
right? Except the ring and the gum came out of the same chute, into the same small hand.""", ideia=True, item=4,
      nome="GUMBALL MACHINE TRINKETS")
bloco("T2", """In 1950, federal inspectors went after a vending company from Suffolk, Virginia, whose machines stood in Norfolk, and counted what was inside them.
For every two hundred and twenty-five pieces of gum, sixty-five metal and plastic trinkets.""", item=4)
bloco("T2b", """Little animals, toy watches, hats, boots, rings and brooches, every one of them small enough to drop down the
same chute as the gum.""", item=4)
bloco("T3", """In 1951, Judge Albert Bryan sided with the government. The trinkets, he wrote, are easily aspirated and readily
swallowed, and the customers of these machines are the neighborhood children.""", ideia=True, item=4)
bloco("T4", """Then the appeals court threw it out. The toys weren't inside the gum, so the gum wasn't adulterated. Selling them
together, the court said, was a local matter.""", item=4)
bloco("T5", """So a ring inside your gum was a federal case. A ring next to your gum was the town's problem.""", item=4)
bloco("T6", """Years later, the FDA was telling Congress it had reports of children who swallowed these trinkets, or hurt their teeth
and mouths on them.""", ideia=True, item=4)
bloco("T7", """The fix came in June 1966. Congress wrote it into food law: no object embedded in candy, unless it actually does a
job, like the stick in a lollipop.""", ideia=True, item=4)
bloco("T8", """That's when the copper cent in the chocolate pig finally got its own rule, thirty-five years too late. The stick got an
exemption. The toy didn't.""", item=4)

bloco("P4", """And if a toy in your candy sounds bad, the next one put whiskey inside the chocolate and sold it by the shot.""")

# ───────────── 5 · BOMBONS DE UÍSQUE (ninguém ferido; ≤ 80 s) ─────────────
bloco("W1", """Liquor-filled chocolates. Fancy, grown-up, a little naughty. Except some of them weren't sold by the box. They were sold
by the shot.""", ideia=True, item=5, nome="WHISKEY CHOCOLATES")
bloco("W2", """In 1935, a Chicago candy man named Willard Casterline shipped chocolates to Missouri with a label that read: five
cents a shot, not a confection, not to be sold to minors, real tax paid whiskey.""", item=5)
bloco("W3", """Why insist it wasn't candy? Because candy with liquor in it had been illegal under federal law since 1906. Call it a
drink, and maybe nobody checks.""", ideia=True, item=5)
bloco("W4", """The label also promised a finger for a nickel, and showed a man in a tuxedo raising a chocolate, so you knew it was a
classy kind of loophole.""", item=5)
bloco("W5", """The government didn't buy it. A chocolate is a chocolate. Casterline pleaded guilty and paid a fifteen-dollar fine,
plus costs.""", item=5)
bloco("W5b", """And he wasn't alone. A wholesaler outside Chicago sold bourbon cordials marked not a confection and not to be sold to
minors, and paid twenty-five dollars. That was the going rate for the loophole, so the loophole kept selling.""", item=5)
bloco("W6", """The fix? The 1938 food law kept the ban and drew the line in writing: candy could carry alcohol only under half a
percent, and only from flavoring extracts.""", ideia=True, item=5)

bloco("P5", """But at least the whiskey candy admitted what it was. The next one was built to teach kids how to smoke.""")

# ───────────── 6 · CIGARRO DE DOCE (ninguém ferido; ≤ 80 s) ─────────────
bloco("C1", """Candy cigarettes. A white sugar stick with a red tip, in a box that looked an awful lot like the real pack. Totally
harmless, right? One state looked at it and saw a training kit.""", ideia=True, item=6, nome="CANDY CIGARETTES")
bloco("C2", """In March 1953, North Dakota banned them. The bill came from two state senators, one of them a retired country doctor
named E. C. Stucke.""", item=6)
bloco("C3", """The reason was printed in the law itself: kids who bought them would want the real thing. Sell them anyway, and you
faced up to a thousand dollars, or ninety days in jail.""", ideia=True, item=6)
bloco("C4", """Ninety days. For a sugar stick. North Dakota was not kidding around.""", item=6)
bloco("C5", """The rest of the country laughed, because a wire-service reporter picked up the story and it ran in papers
everywhere.""", item=6)
bloco("C5a", """The only federal move against candy cigarettes was about the box. Inspectors found a pack sized for twelve that held
eight, so the problem was not enough candy cigarettes.""", item=6)
bloco("C5b", """Decades later, a survey of about twenty-six thousand adults found that people who'd used candy cigarettes were about
twice as likely to have smoked. It's a link, not proof, but North Dakota had guessed it first.""", ideia=True, item=6)
bloco("C6", """The fix? There never was one. The law quietly disappeared in a 1967 rewrite of the state code, and nothing federal ever
took its place.""", ideia=True, item=6)

bloco("P6", """So far, that's just sugar. The next candy had a liver toxin written right into the official recipe.""")

# ───────────── 7 · CHOCOLATE COM CUMARINA (fava tonka) ─────────────
bloco("V1", """Chocolate with a hint of vanilla. Or something that smelled like vanilla, and cost a lot less. A cheap shortcut,
sure, but a shortcut is not a crime. Well, this one should have been.""", ideia=True, item=7, nome="TONKA-FLAVORED CHOCOLATE")
bloco("V2", """The flavor was coumarin, the sweet compound in the tonka bean. After a federal hearing in 1940, the standards that
define chocolate in America listed coumarin as an allowed optional ingredient.""", item=7)
bloco("V3", """That means the government's own recipe for milk chocolate, and for sweet chocolate and cocoa, said this was fine. Nobody had to hide it, because it was right there on the approved list.""",
      ideia=True, item=7)
bloco("V4", """Then the companies that made coumarin ran their own lab tests, and in the government's words, those tests showed it
had toxic properties. It damaged the organs of the
test animals, and the livers most of all.""", item=7)
bloco("V5", """So the makers told the FDA they would stop selling it for food, before anyone forced them to. When the people selling
a chemical quit selling it, you can skip the second opinion.""", item=7)
bloco("V6", """The fix? In March 1954, Health Secretary Oveta Culp Hobby signed the order: coumarin was a poisonous and deleterious
substance, and it came out of the chocolate standards.""", ideia=True, item=7)
bloco("V8", """Fourteen years on the official list, and it only left because the sellers blinked first.""", item=7)

bloco("P7", """But while coumarin was caught in lab animals, the next treat made a hundred and ninety-six real people sick.""")

# ───────────── 8 · PIPOCA COM RED No. 32 (extremo B, o mais grave) ─────────────
bloco("Q1", """Colored popcorn. Bright red, sticky, perfect for the holidays. And remember Red Number Thirty-Two, from the Halloween
order? It had already been banned. Except the ban hadn't kicked in yet.""", ideia=True, item=8, nome="RED-DYED POPCORN")
bloco("Q2", """The order was signed in November 1955, and it gave companies ninety days to stop. In December, before that clock ran
out, popcorn colored with Red Thirty-Two made a hundred and ninety-six people acutely ill, adults and children.""",
      ideia=True, item=8)
bloco("Q3", """That number comes from the government itself, because the color makers had gone to court to get the ban reopened,
and the agency pointed straight at the popcorn when it said no.""", item=8)
bloco("Q3b", """To be clear, the popcorn didn't cause the ban. The order had already been signed. The popcorn just proved the point,
in the worst way possible, a few weeks later.""", item=8)
bloco("Q3c", """Even FDA Commissioner George Larrick said these colors were harmless in the amounts people normally ate, and not
harmless in large amounts. The trouble was that the law said harmless, period, and candy makers didn't do normal amounts.""", item=8)
bloco("Q4", """It's hard to argue a color is harmless while people are still sick from it.""", item=8)
bloco("Q5", """And the lab results were brutal. Rats fed a diet that was two percent of this dye died within about a week. The same
color had been coloring treats for years.""", ideia=True, item=8)
bloco("Q6", """The fix? In August 1956, a federal appeals court upheld the ban. Congress carved out one exception, for coloring the
skins of oranges, and even that ran out in 1959.""", ideia=True, item=8)
bloco("Q7", """So for three more years, the dye that couldn't touch your popcorn could still be painted on the outside of your
orange. And for a hundred and ninety-six people, the ban came ninety days too late.""", item=8)

bloco("P8", """Still, everyone knew which dye to blame for that one. The next dye spent sixteen years with a cancer question hanging over
it.""")

# ───────────── 9 · RED No. 2 E O M&M VERMELHO (ninguém ferido) ─────────────
bloco("M1", """Red Number Two. Remember Harvey Wiley's seven safe colors? This was another one, under the old name amaranth. Decades
in the food supply, no problem. Then Soviet scientists reported tumors in rats, and American scientists weren't
sure they believed it.""", ideia=True, item=9, nome="RED DYE No. 2")
bloco("M2", """In January 1976, FDA Commissioner Alexander Schmidt banned it, because the data could no longer show it was safe. The
agency's own study in older female rats had found more cancers at the highest dose.""", ideia=True, item=9)
bloco("M2b", """By then it had been living on a temporary approval for sixteen years, renewed fifteen times, because nobody could
settle whether it was safe. So the answer, in the end, was simply: we can't say it is.""", item=9)
bloco("M3", """Here's the odd part. The agency didn't recall anything. Food already made with Red Two could stay on the shelves until
somebody bought it.""", item=9)
bloco("M3b", """The ban itself, printed in the Federal Register that February, admitted the whole problem in one line: the available
data do not permit a determination of safety.""", item=9)
bloco("M4", """A consumer advocate named Anita Johnson called it a charade: safe to eat it now, but not a year from now.""", item=9)
bloco("M5", """And the most famous casualty didn't even contain the dye. Red M&M's had never used Red Two. Mars dropped the color
anyway, so no one would have to ask.""", ideia=True, item=9)
bloco("M6", """In 1982, a University of Tennessee student named Paul Hethmon started a society to bring them back. Red finally
returned in 1987. The red M&M was banned by nobody, and missing for eleven years.""", item=9)

bloco("P9", """But while Red Two is long gone, the last color from Wiley's list is still going into candy right now, cancer finding and all.""")

# ───────────── 10 · RED No. 3 (o "consertado", em 2027; ≤ 100 s) ─────────────
bloco("E1", """Red Number Three. That bright cherry pink in some candies, frostings and cookies. It was the third villain on Harvey
Wiley's list, approved since 1907. Surely somebody checked it after that? They did. Eventually.""", ideia=True, item=10,
      nome="RED DYE No. 3")
bloco("E2", """Cosmetics lost it first, because rat studies tied it to cancer. So for decades, you couldn't put it in a lipstick, but
you could still eat it in a candy.""", item=10)
bloco("E2b", """In the nineties, the FDA announced it planned to pull it from food as well, then never followed through.""", ideia=True, item=10)
bloco("E2c", """It took a petition from consumer groups, led by the Center for Science in the Public Interest, to restart the whole thing a few
years ago, and the FDA finally agreed the law left it no choice.""", ideia=True, item=10)
bloco("E3", """The fix? In January 2025, the FDA revoked it for food, and companies have until January 2027 to take it out.""",
      ideia=True, item=10)
bloco("E3b", """The FDA's own list of where you'll still find it until then: certain candy, cakes and cupcakes, cookies, frozen
desserts, frostings and icings. Check the label for Red Three, or erythrosine.""", item=10)
bloco("E4", """And to be fair, the FDA says the way it causes cancer in male rats doesn't happen in humans. It's leaving because the law
doesn't allow cancer-causing colors in food, full stop.""", item=10)
bloco("E5", """So the last of Wiley's three bad colors gets out of your candy a hundred and twenty years after it got in. Finally.""",
      item=10)

# ───────────── FECHO (≤ 20 s): lição + CTA falado para o 001 ─────────────
bloco("F1", """Almost every rule on this list showed up after the candy did, and the last one still hasn't kicked in.""", ideia=True)
bloco("F2", """And if you think candy was bad, eighties toys were worse. One of them hid a gun law inside an energy bill. That one's
right here.""")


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
    L = [f"# SCRIPT · come-again/002-vintage-candy · \"{TITULOS['A']}\"", "",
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
