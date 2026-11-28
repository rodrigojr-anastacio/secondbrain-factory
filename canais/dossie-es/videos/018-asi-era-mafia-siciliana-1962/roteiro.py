#!/usr/bin/env python3
"""Fonte única do dossie-es 018 (Así era formar parte de la mafia siciliana, Catania 1962): roteiro + planos.
Gera SCRIPT.md, blocos.json, cenas.json, STORYBOARD.md e storyboard.json. Uso: python3 roteiro.py (na pasta do vídeo).
RAMO: biblia-ingreso (canais/dossie-es/biblia-ingreso/: 2ª pessoa, 8 expedientes por etapa de vida, recluta-fio, ficha de ingreso).
Geração copiada do 017-gulag (+ campo FICHA por expediente).

Embalagem aprovada no crivo r3 (28/11/2026, EMBALAGEM.md/CRIVO.md):
  A/T1 "Así era formar parte de la MAFIA SICILIANA (Catania, 1962)" + ficha de ingreso com foto 3x4 e carimbo ACEPTADO (documento-evidencia, controle do ramo)
  B/T2 "Cómo te reclutaba la mafia siciliana en 1962, según uno que dijo que sí" + rosa-aviso na mão de um velho de coppola, DILE QUE NO (objeto-simbolo)
  C/T3 "Las reglas de la mafia siciliana que te dictaban al entrar (Catania, 1962)" + velho de pé ditando diante de 3 sentados, MAFIA SICILIANA (cena-acao)
Ângulo (ANGULO.md): uma época (1962–1987), um lugar (Catania/Palermo), dois homens que estiveram dentro: Antonino Calderone
(Arlacchi, Gli uomini del disonore, 1992) e Leonardo Vitale (ordinanza do maxiprocesso). Hook e cierre: a rosa do tio.

Sintaxe dos planos (campo s): "chave|prompt" nova · "chave" reuso · "chave#enq" reuso com enquadramento · + "@@TEXTO" rótulo.
Campo FICHA (por expediente): o campo da ficha de ingreso datilografado na abertura do expediente (texto composto no código, nunca na IA).
"""
import json, math, re, sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "workspace/fabrica-youtube/canais/dossie-es/cta/inscricao"))
from inscricao import TEXTO as CTA_INSCRICAO

WPS = 2.38           # palavras/s medidas no 001–015 (erro de 1–3%)
BREAK, LONG = 0.35, 0.8
MAX_PLANO_INICIO = 3.0   # s por plano nos primeiros INICIO s (~20 cortes/min)
INICIO = 60.0
MAX_PLANO = 3.6      # s por plano depois (~17 cortes/min)
INEDITO_ATE = 180.0  # s: só imagens novas até aqui
JANELA = 60.0        # s: mesmo enquadramento da mesma imagem só depois disso
HOOK_MAX = 36.0      # s: ramo ≤ 35 s (+1 s de margem da estimativa)
ENQ = ["médio-esq", "médio-dir", "detalhe-centro", "detalhe-alto", "detalhe-baixo", "aberto"]
MOV_NOVO = ["zoom-in lento", "pan esq→dir", "zoom-out lento", "pan dir→esq", "push-in leve", "tilt ↓ lento"]
MOV_ENQ = {"aberto": "zoom-out lento", "médio-esq": "pan esq→dir", "médio-dir": "pan dir→esq",
           "detalhe-centro": "push-in leve", "detalhe-alto": "tilt ↓ lento", "detalhe-baixo": "tilt ↑ lento"}
TITULO = "Así era formar parte de la MAFIA SICILIANA (Catania, 1962)"
TITULOS = ("T1 Así era formar parte de la MAFIA SICILIANA (Catania, 1962) / "
           "T2 Cómo te reclutaba la mafia siciliana en 1962, según uno que dijo que sí / "
           "T3 Las reglas de la mafia siciliana que te dictaban al entrar (Catania, 1962)")
PROMESSA = ("Entras en una familia de la mafia siciliana en 1962 y recorres, con lo que contaron dos hombres que estuvieron dentro "
            "(Antonino Calderone y Leonardo Vitale), cada etapa: cómo te eligen, el juramento, las reglas, el dinero, la casa, "
            "lo que pasaba si fallabas y cómo se salía.")

# Ficha de ingreso (ramo): campo + texto (≤ 4 palavras) datilografado na abertura de cada expediente; carimbo no fim do 3 e do 8
FICHA = {
    "1. El Reclutamiento": ("NOMBRE", "ANTONINO CALDERONE"),
    "2. La Prueba": ("PRUEBA", "CONDUCIR UN COCHE"),
    "3. El Juramento": ("PADRINO", "TÍO PEPPINO · 1962"),
    "4. Las Reglas": ("REGLAS", "SOLO DE PALABRA"),
    "5. El Dinero": ("SUELDO", "NINGUNO"),
    "6. Un Día Cualquiera": ("CASA", "FINGIR AYUDA"),
    "7. La Falta": ("FALTAS", "SEGÚN PAZ O GUERRA"),
    "8. La Salida": ("SALIDA", "HABLAR, 1987"),
}
CARIMBO = {"3. El Juramento": "ACEPTADO", "8. La Salida": "BAJA"}   # carimbo vermelho no último plano do expediente

B = []
def cap(titulo): B.append({"cap": titulo})
def b(t, *s, card=None, ideia=False): B.append({"t": t, "s": list(s), "card": card, "ideia": ideia})

# ───────────────────────── HOOK ─────────────────────────
cap("Hook")
b("Milán, mil novecientos sesenta y dos. Un tío mafioso te advierte:", card="MILÁN, 1962")
b("«En Catania te harán una propuesta. Dile que no. Es como una rosa: si la tocas, te pincha.»")
b("Al pie del Etna, te dictan las reglas: nunca la policía, nunca la mujer de otro. Una aguja te pincha un dedo. Dijiste que sí.")
b("Este es el expediente de lo que era formar parte de la mafia siciliana, de la entrada a la salida. Lo cuenta el que dijo que sí: Antonino Calderone.", ideia=True)

# ───────────────────────── 1. EL RECLUTAMIENTO ─────────────────────────
cap("1. El Reclutamiento")
b("El Reclutamiento. Catania, mil novecientos sesenta y dos. En la mafia nadie pide entrar. Según Calderone, los mayores de la familia, amigos del padre y parientes de la madre, observan a los muchachos desde pequeños y escogen a los que destacan.", card="CATANIA, 1962")
b("Calderone tiene veintiséis años y la sangre adecuada. Su tío Luigi Saitta es mafioso. Su hermano Pippo ya es hombre de honor. Treinta años después, ya mafioso confeso, se lo contará todo al sociólogo Pino Arlacchi en un libro.")
b("La familia de Catania, cuenta, nunca llegó a cuarenta hombres de honor, en una ciudad de casi medio millón de habitantes. Y los nombres se discuten durante meses.")
b("Y el mismo tío que te dijo «dile que no», de vuelta en Catania, te dice: «Una de estas noches vamos a darnos un banquete». Tú entiendes qué significa. Calderone, treinta años después, todavía duda de si aquel consejo era sincero.")
b("Esta ficha nunca existió: la Cosa Nostra no deja papeles. La llenamos con lo que él contó. Y lo primero que contó es que ya lo habían puesto a prueba, sin que él lo notara.", ideia=True)

# ───────────────────────── 2. LA PRUEBA ─────────────────────────
cap("2. La Prueba")
b("La Prueba. Te piden que conduzcas un coche. Es el de un radiólogo, amigo de tu tío, al que alguien intenta extorsionar.")
b("Calderone esperaba otra prueba, pero ese fue su examen. Verlo al volante le decía a cualquiera que el médico estaba bajo la protección de su familia.")
b("A otros, cuenta, se les pedía mucho más, para que ya no pudieran echarse atrás. A él no. Quizá, dice, por venir de una familia de tradición mafiosa.")
b("En Palermo, dos años antes, otro joven había pasado una prueba distinta: Leonardo Vitale. Según la sentencia del maxiproceso, su tío Titta, jefe de la familia de Altarello, le pregunta primero si se siente capaz de matar un caballo. Lo que vino después fue un asesinato, en octubre de mil novecientos sesenta. Vitale lo confesó él mismo a la policía.")
b("Calderone dice que, si le hubieran pedido matar a alguien, probablemente se habría escabullido. No hizo falta. Una noche de primavera lo suben a un coche, rumbo al Etna.", ideia=True)

# ───────────────────────── 3. EL JURAMENTO ─────────────────────────
cap("3. El Juramento")
b("El Juramento. Primavera de mil novecientos sesenta y dos. Un pueblo al pie del Etna, la casa de un marmolista que también es de la familia. Dentro, hombres que conocías de la vida diaria, con otros oficios, y que se llaman a sí mismos hombres de honor.", card="AL PIE DEL ETNA, 1962")
b("Ustedes son ocho muchachos. Entre ellos, Benedetto Santapaola, al que todos llaman Nitto. Recuerda ese nombre: vuelve más adelante.")
b("El que preside, el tío Peppino Indelicato, levanta la voz: «Esto es Cosa Nostra. No es mafia. Mafia la llaman los policías y los periódicos».")
b("Luego vienen las reglas, que oirás enseguida, y una última puerta: «Si no quieren entrar, todavía están a tiempo. Pero con sangre se entra, y con sangre se sale». De la Cosa Nostra no se renuncia.")
b("El tío Peppino toma una aguja: «¿Con qué mano disparas?». Te pincha ese dedo, y la sangre cae sobre una imagen de la Virgen de la Anunciación que arde mientras juras. A Vitale, en Palermo, en mil novecientos sesenta, lo pincharon con una espina de naranjo amargo.")
b("Todos te besan. Ya eres hombre de honor. Después, cuenta Calderone, destaparon no sé cuántas botellas de vino espumoso y comieron no sé cuántos pollos asados. «Nunca olvidaré esa noche». Treinta años después dice otra cosa: que la Cosa Nostra real era muy distinta de la que le presentaron. Empezando por las reglas.", ideia=True)

# ───────────────────────── 4. LAS REGLAS ─────────────────────────
cap("4. Las Reglas")
b("Las Reglas. Tú las oyes de pie, sin un papel delante: no se escriben, se dicen de viva voz. Las dice el tío Peppino. Primera: si un hombre de honor está prófugo, otro debe esconderlo en su casa. Y la mujer o la hija de otro, jamás: quien las mire, dice, es hombre muerto.")
b("Segunda: nunca ir a la policía, nunca denunciar. Quien lo haga, debe morir. Tercera: prohibido robar.")
b("Ahí se levanta uno de los ocho, Natale Ercolano, y grita: «¡Alto! ¡Yo no estoy de acuerdo!». Ercolano vive de robar. Y según Calderone, casi todos los muchachos de la sala también.")
b("El tío Peppino sonríe, y al final de la ceremonia le explica: «Yo no te puedo dar un sueldo. No tengo el dinero. Así que roba. Pero nunca a un hombre de honor ni a sus parientes. A todos los demás, sí».")
b("Siguen las demás: no explotar la prostitución, no pelear entre ellos, callar ante los extraños. Y nunca presentarte solo a otro miembro: debe presentarlos un tercero, con una fórmula como «Este es como tú y como yo».")
b("Cuarenta y cinco años después, en dos mil siete, según la prensa italiana, la policía encuentra un decálogo escrito a máquina con reglas muy parecidas, en el escondite de un jefe mafioso de Palermo. Calderone ya las había juzgado: «Son bonitas. Pero son una utopía». Y la primera que entiende de verdad es la del sueldo.", ideia=True)

# ───────────────────────── 5. EL DINERO ─────────────────────────
cap("5. El Dinero")
b("El Dinero. Según Calderone, la familia no pagaba sueldo a sus soldados: cada uno tenía que ganarse la vida por su cuenta.")
b("Tú tienes un negocio. Calderone recibe enseguida una gasolinera, gracias a los contactos políticos de su hermano: pequeña, en la calle Seis de Abril de Catania. Un par de años después, otra en Giarre: una estación de servicio enorme, con tres lavaderos de coches.")
b("No pasan ni dos semanas desde su entrada cuando su jefe de decena, su superior directo, quiere entrar de socio en la gasolinera. Su hermano Pippo le explica la regla: los negocios legales son tuyos. Los ilegales hay que consultarlos con los de arriba.")
b("En Catania, cuenta, cobrarle protección a un pequeño comerciante no se consideraba honorable: lo comparaban con la usura. El blanco eran las grandes empresas. Hasta finales de los sesenta, dice, su familia vivía de favores, contrabando y mercancía robada a alguien. «No se apuntaba a la riqueza».")
b("En Palermo, según la sentencia, Vitale le quema el coche al responsable de un consorcio de riego, y ese hombre acaba contratándolo: cuarenta mil liras al mes. Así se ganaba la vida un hombre de honor. Y en casa, había que fingir.", ideia=True)
b(CTA_INSCRICAO, ideia=True)   # CTA de inscrição: fim do EXP. 5 (~60%); no fim do 6 dava 68,8% (limite 70%)

# ───────────────────────── 6. UN DÍA CUALQUIERA ─────────────────────────
cap("6. Un Día Cualquiera")
b("Un Día Cualquiera. Ahora tienes que llevar dos vidas. Catania, catorce de diciembre de mil novecientos setenta. Calderone se casa, a los treinta y cinco años, con una joven que trabaja en el consorcio agrario.", card="CATANIA, 1970")
b("Hasta la luna de miel pasa por la familia: una cena de jefes en Nápoles, un hotel en Roma reservado, según él, por un actor cercano a la Cosa Nostra. En Milán, una llamada de Pippo: a un hombre de honor de Catania le acaban de disparar.")
b("«Siempre intenté no decirle nada», cuenta. «Fingí, mientras pude, llevar una vida normal y tranquila. Lo mismo con mis hijos. Lo entendieron todo igual. Pero fingir ayuda». Los hombres de la Cosa Nostra, dice, cuidan mucho lo que les cuentan a sus mujeres.")
b("Mientras tanto, su hermano sube. En febrero de mil novecientos setenta y cinco, en Enna, nace la comisión regional que impulsó Pippo. Él mismo escribe el estatuto, y lo eligen su primer secretario.")
b("Pippo había escrito el estatuto que debía poner orden entre las familias de toda la isla. Tres años después, iba a descubrir quién lo respetaba.", ideia=True)

# ───────────────────────── 7. LA FALTA ─────────────────────────
cap("7. La Falta")
b("La Falta. Aquella noche te dijeron que de la Cosa Nostra se sale con sangre. Calderone cuenta algo que no estaba en el discurso: depende del momento.")
b("En tiempo de guerra, dice, se es más severo. En tiempo de paz, a veces se deja pasar. Según Calderone, su familia dejó vivir a Nick Gentile, un viejo mafioso que, dice, había huido de Estados Unidos tras colaborar con la policía, y que hasta publicó un libro. Desde Palermo pedían su muerte. Pippo llegó a dar la orden. Nadie la cumplió. Gentile acabó en un pueblo de Agrigento, viviendo de la pasta que le daban los vecinos.")
b("Pero en septiembre de mil novecientos setenta y ocho la guerra llega a su casa. A Pippo Calderone, el hombre que escribió el estatuto, le disparan en una emboscada cerca de Catania. Muere tres días después.", card="CATANIA, 1978")
b("Antonino sospecha de un hombre que ya conoces: Nitto Santapaola, uno de los ocho que juraron contigo al pie del Etna, aliado de los corleoneses de Palermo. No había pruebas seguras, y Santapaola dijo no saber quién lo había hecho. Calderone empieza a buscar la salida.", ideia=True)

# ───────────────────────── 8. LA SALIDA ─────────────────────────
cap("8. La Salida")
b("La Salida. Te lo dijeron aquella noche: con sangre se sale. Antes que Calderone, otro hombre de honor había buscado otra puerta. Palermo, treinta de marzo de mil novecientos setenta y tres. Leonardo Vitale entra por su cuenta en la jefatura de policía y lo cuenta todo: el rito, las familias, los nombres. Y se acusa a sí mismo de varios asesinatos.", card="PALERMO, 1973")
b("No le creen. Lo declaran seminfermo mental. En un memorial escribe: «Después vino la mafia, con sus falsas leyes y sus falsos ideales». Casi todos los que nombró quedan absueltos; el único condenado es él. Pasa años internado. Sale en junio de mil novecientos ochenta y cuatro. El dos de diciembre, al volver de misa, lo matan.")
b("Calderone elige otra puerta. En febrero de mil novecientos ochenta y tres huye solo de Catania. Su mujer vende el oro de los niños para pagarle el viaje. Suiza, Menton y, por fin, Niza, donde la familia se reúne con él meses después. En enero de mil novecientos ochenta y cuatro abren una lavandería. «Éramos felices», dice. «Felices, felices, felices».")
b("El nueve de mayo de mil novecientos ochenta y seis, la policía francesa lo detiene en Niza. En diciembre decide hablar. El dieciséis de abril de mil novecientos ochenta y siete, en Marsella, responde por primera vez a las preguntas de Giovanni Falcone.", card="NIZA, 1986")
b("Su declaración ocupa ochocientas sesenta y siete páginas y más de dos mil nombres. Según Arlacchi, de ella salieron ciento sesenta órdenes de captura. Calderone muere en dos mil trece, con otra identidad, en un lugar que nunca se reveló.", ideia=True)

# ───────────────────────── CIERRE ─────────────────────────
cap("Cierre. La Rosa")
b("La Rosa. Milán, mil novecientos sesenta y dos. Un tío enfermo le había dicho a un muchacho: dile que no. Es como una rosa.", card="MILÁN, 1962")
b("Calderone la tocó. Vivió veintiún años entre gasolineras, obras, favores y reglas que, según él, nadie cumplía. Perdió a su hermano, que había sido jefe de una organización que mataba. Perdió su país. Y salió por donde le dijeron que no se podía salir: hablando.")
b("La rosa pinchaba, y se lo advirtieron desde el primer día. Lo que nadie le dijo es cuánto tiempo iba a sangrar.", ideia=True)
b("De Vitale, la sentencia del maxiproceso, redactada por el equipo de Falcone, dice que ojalá encuentre, al menos muerto, el crédito que merecía. Hoy se le considera el primer arrepentido de la mafia.")
b("Y tú, ¿habrías dicho que sí? Déjalo en los comentarios.")

# ───────────────────────── STORYBOARD (planos por bloco, na ordem dos blocos) ─────────────────────────
SB = []

THUMBS = []

_textos = [x for x in B if "t" in x]
if SB:
    assert len(SB) == len(_textos), f"SB {len(SB)} x blocos {len(_textos)}"
    for _blk, _s in zip(_textos, SB): _blk["s"] = _s

# a 1ª prova do 001 (04/11) saiu com moldura de papel: todo prompt leva sangria explícita
SANGRIA = ", full-bleed illustration filling the entire frame edge to edge, no border, no margin, no white frame, no panel outline"
# ───────────────────────── geração ─────────────────────────
TAG = re.compile(r"\[[^\]]*\]\s*")   # [break], [long-break], [emphasis] e as tags de tom ([curious] etc.)
def limpo(t): return re.sub(r"\s+", " ", TAG.sub("", t)).strip()
def falado(t):
    n = 0
    for w in limpo(t).split():
        d = re.sub(r"\D", "", w)
        n += (5 if len(d) == 4 else 3 if len(d) == 3 else 2 if d else 1) if d and d == w.strip(".,:;?!") else 1
    return n
def dur(t): return falado(t) / WPS + t.count("[break]") * BREAK + t.count("[long-break]") * LONG + 0.1
def fmt(s): return f"{int(s // 60)}:{s % 60:04.1f}"

def main():
    out = Path(__file__).parent
    blocos, cenas, prompts, planos, script, avisos = [], [], {}, [], [], []
    ids, uso = {}, {}              # chave -> I###; (chave, enq) -> último início
    t, n = 0.0, 0
    for blk in B:
        if "cap" in blk:
            script.append(f"\n## {blk['cap']}\n"); cap_atual = blk["cap"]; marca_cap = True
            if cap_atual in FICHA: script.append(f"*Ficha de ingreso: {FICHA[cap_atual][0]}: {FICHA[cap_atual][1]}*\n")
            continue
        n += 1; bid = f"N{n:03d}"
        blocos.append({"id": bid, "texto": blk["t"], "ideia": blk["ideia"]})
        script.append(f"**[{bid}]** {limpo(blk['t'])}\n")
        d = dur(blk["t"])
        specs = []
        for s in blk["s"]:
            s, _, rot = s.partition("@@")
            if "|" in s:
                k, p = s.split("|", 1)
                assert k not in prompts, f"chave repetida {k}"
                prompts[k] = p; specs.append((k, None, rot or None))
            else:
                k, _, e = s.partition("#"); assert k in prompts, f"{bid}: chave {k} sem prompt antes"
                specs.append((k, e or None, rot or None))
        if not specs:   # roteiro antes do storyboard: bloco ainda sem planos
            avisos.append(f"{bid}: sem planos"); prompts.setdefault("_tbd", "TBD"); specs = [("_tbd", None, None)]
        need = math.ceil(d / (MAX_PLANO_INICIO if t < INICIO else MAX_PLANO))
        if len(specs) < need:
            if t + d <= INEDITO_ATE + 5:
                avisos.append(f"{bid} ({fmt(t)}): faltam planos novos ({len(specs)}/{need})")
            else:
                proprias = [k for k, _, _ in specs] or [planos[-1]["chave"]]
                i = 0
                while len(specs) < need:
                    specs.insert(min(2 * i + 1, len(specs)), (proprias[i % len(proprias)], None, None)); i += 1
        palavras = limpo(blk["t"]).split()
        cada = d / len(specs)
        for j, (k, e, rot) in enumerate(specs):
            ini = t + j * cada
            nova = k not in ids
            if nova:
                ids[k] = f"I{len(ids) + 1:03d}"
                cenas.append({"id": ids[k], "prompt": prompts[k] + SANGRIA})
                enq, mov = "aberto", MOV_NOVO[len(ids) % len(MOV_NOVO)]
            else:
                if ini < INEDITO_ATE: avisos.append(f"{bid} ({fmt(ini)}): reuso antes de 3:00 ({k})")
                cand = [e] if e else ENQ
                livres = [c for c in cand if ini - uso.get((k, c), -1e9) >= JANELA]
                nunca = [c for c in livres if (k, c) not in uso]
                if planos and planos[-1]["chave"] == k:   # mesmo plano anterior: evita repetir o recorte
                    nunca = [c for c in nunca if c != planos[-1]["enq"]]
                enq = (nunca or livres or cand)[0]
                if not livres: avisos.append(f"{bid} ({fmt(ini)}): {k}/{enq} repetido em < {JANELA:.0f}s")
                mov = MOV_ENQ[enq]
            uso[(k, enq)] = ini
            a, z = round(j * len(palavras) / len(specs)), round((j + 1) * len(palavras) / len(specs))
            nota = []
            if marca_cap and j == 0:
                nota.append(f"capítulo: {cap_atual}"); marca_cap = False
                if cap_atual in FICHA: nota.append(f"ficha: {FICHA[cap_atual][0]} = {FICHA[cap_atual][1]}")
            if blk["card"] and j == 0: nota.append(f"cartão de data: {blk['card']}")
            if rot: nota.append(f"rótulo: {rot}")
            if rot and len(rot) > 30: avisos.append(f"{bid}: rótulo longo ({rot})")
            if cada < 1.8 or cada > MAX_PLANO + 0.5: avisos.append(f"{bid}: plano de {cada:.1f}s")
            planos.append({"plano": len(planos) + 1, "ini": round(ini, 2), "fim": round(ini + cada, 2),
                           "bloco": bid, "trecho": " ".join(palavras[a:z]), "chave": k, "imagem": ids[k],
                           "nova": nova, "enq": enq, "mov": mov, "rot": rot, "nota": "; ".join(nota), "cap": cap_atual,
                           "ficha": FICHA.get(cap_atual) if (j == 0 and "capítulo" in "; ".join(nota)) else None})
        if cap_atual == "Hook" and t + d > HOOK_MAX: avisos.append(f"{bid}: hook passa de {HOOK_MAX:.0f}s ({fmt(t + d)})")
        t += d

    total = t
    for c, sel in CARIMBO.items():
        ult = [p for p in planos if p["cap"] == c]
        if ult: ult[-1]["carimbo"] = sel; ult[-1]["nota"] = (ult[-1]["nota"] + "; " if ult[-1]["nota"] else "") + f"carimbo: {sel}"
    cenas.extend({"id": t["id"], "prompt": t["prompt"] + SANGRIA} for t in THUMBS)
    reuso = [p for p in planos if not p["nova"]]
    apos = [p for p in planos if p["ini"] >= INEDITO_ATE]
    reuso_apos = [p for p in apos if not p["nova"]]
    words = sum(len(limpo(b_["texto"]).split()) for b_ in blocos)
    stats = {"palavras": words, "duracao_s": round(total), "planos": len(planos),
             "imagens_video": len(ids), "imagens_total": len(cenas),
             "reuso_pct": round(100 * len(reuso) / len(planos), 1),
             "reuso_pct_apos_3min": round(100 * len(reuso_apos) / max(1, len(apos)), 1),
             "plano_medio_s": round(total / len(planos), 2),
             "cortes_1o_min": sum(1 for p in planos if p["ini"] < 60), "rotulos": sum(1 for p in planos if p["rot"]),
             "capitulos": sum(1 for x in B if "cap" in x and x["cap"][0].isdigit()), "avisos": avisos}

    (out / "blocos.json").write_text(json.dumps(blocos, ensure_ascii=False, indent=1) + "\n")
    (out / "cenas.json").write_text(json.dumps(cenas, ensure_ascii=False, indent=1) + "\n")
    (out / "storyboard.json").write_text(json.dumps({"stats": stats, "planos": planos}, ensure_ascii=False, indent=1) + "\n")
    (out / "SCRIPT.md").write_text(
        f"# {TITULO}: roteiro\n\nPromessa: {PROMESSA}\n\nTítulos: {TITULOS}\n\n"
        f"Gerado por `roteiro.py` (fonte única; edite lá). {words} palavras, ~{fmt(total)} estimados a {WPS*60:.0f} ppm (com as pausas entre frases).\n"
        "Os blocos [Nxxx] são os mesmos de `blocos.json` (lá com as tags do Fish).\n" + "\n".join(script))
    linhas = [f"# Storyboard: {TITULO}",
              "",
              f"Gerado por `roteiro.py`. {len(planos)} planos em ~{fmt(total)} (média de {stats['plano_medio_s']} s), "
              f"{len(ids)} imagens únicas no vídeo + thumb-base, reuso de {stats['reuso_pct']}% "
              f"({stats['reuso_pct_apos_3min']}% depois dos 3 min; 0% antes).",
              "",
              "Tempos estimados a 150 ppm; o render deve reescalar cada bloco pela duração real do áudio. "
              "Enquadramentos: aberto = imagem inteira; médio-esq/dir = ~1,4x no terço; detalhe-* = ~1,8–2x na região. "
              "Cartões de data e rótulos de mapa são feitos no código (serifa), sobre a imagem.",
              "",
              "| plano | tempo | bloco | narração | imagem | nova/reuso | enquadramento | movimento | nota |",
              "|---|---|---|---|---|---|---|---|---|"]
    for p in planos:
        linhas.append(f"| {p['plano']} | {fmt(p['ini'])}–{fmt(p['fim'])} | {p['bloco']} | {p['trecho']} | "
                      f"{p['imagem']} `{p['chave']}` | {'nova' if p['nova'] else 'reuso'} | {p['enq']} | {p['mov']} | {p['nota']} |")
    (out / "STORYBOARD.md").write_text("\n".join(linhas) + "\n")
    print(json.dumps(stats, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
