#!/usr/bin/env python3
"""Fonte única do dossie-es 025 (Sindona, Calvi y el banco del Vaticano: el dinero de la mafia siciliana): roteiro + planos.
Gera SCRIPT.md, blocos.json, cenas.json, STORYBOARD.md e storyboard.json.
Uso: python3 roteiro.py (na pasta do vídeo). Geração copiada do 024-outfit-chicago.

Embalagem aprovada no crivo r3 (08/12/2026, EMBALAGEM.md/CRIVO.md, 3/3):
  A/T1 "MAFIA SICILIANA: los dos banqueros que llevaron su dinero al Vaticano" + cofre com o brasão do Vaticano e coppola, "MAFIA SICILIANA" (objeto-simbolo)
  B/T2 "Cómo la mafia siciliana escondió su dinero en el banco del Papa" + ação ao portador com brasão chapado, "MAFIA SICILIANA" manuscrito (documento-evidencia)
  C/T3 "La Mafia Siciliana Escondió al Banquero del Papa | Expedientes del Banco Vaticano" + mafioso de coppola à porta em Palermo, banqueiro com pasta (cena-acao)
Ângulo (ANGULO.md): o dinheiro da mafia siciliana no banco do Vaticano contado por papéis datados (revista, cheque, carta, ações,
malas, depoimento, banco de Lima, envelope, maleta, testemunho, sentença), com o núcleo latino-americano (Lima, Manágua).
Hook = a cabine de Manhattan (16/10/1979), que volta no cierre "La Cabina".

Sintaxe dos planos (campo s): "chave|prompt" nova · "chave" reuso · "chave#enq" reuso com enquadramento · + "@@TEXTO" rótulo.
"""
import json, math, re, sys
from pathlib import Path

WPS = 2.38           # palavras/s medidas no 001–021 (erro de 1–3%)
BREAK, LONG = 0.35, 0.8
MAX_PLANO_INICIO = 3.0   # s por plano nos primeiros INICIO s (~20 cortes/min)
INICIO = 60.0
MAX_PLANO = 3.6      # s por plano depois (~17 cortes/min)
INEDITO_ATE = 180.0  # s: só imagens novas até aqui
JANELA = 60.0        # s: mesmo enquadramento da mesma imagem só depois disso
HOOK_MAX = 35.0      # s: bíblia 25–35 s
ENQ = ["médio-esq", "médio-dir", "detalhe-centro", "detalhe-alto", "detalhe-baixo", "aberto"]
MOV_NOVO = ["zoom-in lento", "pan esq→dir", "zoom-out lento", "pan dir→esq", "push-in leve", "tilt ↓ lento"]
MOV_ENQ = {"aberto": "zoom-out lento", "médio-esq": "pan esq→dir", "médio-dir": "pan dir→esq",
           "detalhe-centro": "push-in leve", "detalhe-alto": "tilt ↓ lento", "detalhe-baixo": "tilt ↑ lento"}
TITULO = "MAFIA SICILIANA: los dos banqueros que llevaron su dinero al Vaticano"
TITULOS = ("T1 MAFIA SICILIANA: los dos banqueros que llevaron su dinero al Vaticano / "
           "T2 Cómo la mafia siciliana escondió su dinero en el banco del Papa / "
           "T3 La Mafia Siciliana Escondió al Banquero del Papa | Expedientes del Banco Vaticano")
PROMESSA = ("Cómo el dinero de la mafia siciliana entró en el banco del Vaticano por manos de dos banqueros, Sindona y Calvi, "
            "y quién fue a cobrarlo cuando se perdió.")
sys.path.insert(0, str(Path.home() / "workspace/fabrica-youtube/canais/dossie-es/cta/inscricao"))
from inscricao import TEXTO as CTA_INSCRICAO

B = []
def cap(titulo): B.append({"cap": titulo})
def b(t, *s, card=None, ideia=False): B.append({"t": t, "s": list(s), "card": card, "ideia": ideia})

# ───────────────────────── HOOK ─────────────────────────
cap("Hook")
b("Nueva York, octubre de mil novecientos setenta y nueve. De una cabina telefónica sale un banquero herido en una pierna.", card="NUEVA YORK, 1979")
b("Dice que lo secuestraron. El psiquiatra que lo examina lo duda: si no lo secuestraron, merece un Óscar.")
b("Es Michele Sindona, que manejaba negocios del Vaticano. Y estuvo escondido en Palermo, con ayuda de la mafia siciliana.")
b("Esta es TODA la historia de Sindona, Calvi y el banco del Vaticano: el dinero de la mafia siciliana, y quién fue a cobrarlo.", ideia=True)

# ───────────────────────── 1. LA REVISTA ─────────────────────────
cap("1. La Revista")
b("La Revista. Noviembre de mil novecientos sesenta y nueve. La revista Time cuenta una venta negociada en secreto dentro del Palacio Apostólico, en Roma.", card="ROMA, 1969")
b("El vendedor es el papa Pablo Sexto. Vende la mayor parte de las acciones del Vaticano en la Sociedad General Inmobiliaria, la mayor inmobiliaria de Italia. El comprador es un abogado siciliano: Michele Sindona.")
b("Cuarenta y un años después, un tribunal de Roma escribirá que la mafia siciliana usaba el banco del Vaticano para lavar dinero en masa.")
b("Sindona ayuda al papa a sacar su dinero de las empresas italianas. Y en sus propias empresas, según el diario Il Post, invierte dinero de John Gambino, de una familia mafiosa de Nueva York. A través de él llega también el de jefes de Palermo, como Stefano Bontate y Salvatore Inzerillo.")
b("Pero un banquero solo no basta. Sindona necesita un socio en Milán.", ideia=True)

# ───────────────────────── 2. EL CHEQUE ─────────────────────────
cap("2. El Cheque")
b("El Cheque. Zúrich, once de diciembre de mil novecientos setenta y dos. A una cuenta suiza llamada Ehrenkreuz llegan tres millones doscientos setenta y ocho mil dólares.", card="ZÚRICH, 1972")
b("El dueño de la cuenta es Roberto Calvi, director general del Banco Ambrosiano de Milán. Según un tribunal de Milán, es su mitad de una venta inflada que armó con Sindona: una empresa de Luxemburgo, Zitropo, vendida cuatro mil millones de liras por encima de su valor.")
b("Un año antes, Sindona había presentado a Calvi con el obispo estadounidense Paul Marcinkus, que dirigía el banco del Vaticano, el Instituto para las Obras de Religión, conocido como IOR. Ese mismo año, Sindona y Calvi montaron un banco en las Bahamas, y según la revista Time, Marcinkus entró en su consejo.")
b("Ya son dos banqueros, y los dos trabajan con el Vaticano. El primero en caer es Sindona. Y el hombre que revisa sus cuentas le escribe una carta a su esposa.", ideia=True)

# ───────────────────────── 3. LA CARTA ─────────────────────────
cap("3. La Carta")
b("La Carta. Milán, veinticinco de febrero de mil novecientos setenta y cinco. Un abogado escribe a su mujer: este encargo me va a costar muy caro.", card="MILÁN, 1975")
b("Se llama Giorgio Ambrosoli, y lo nombraron liquidador de los bancos italianos de Sindona, que se hundieron en mil novecientos setenta y cuatro. En Nueva York también cayó el suyo, el Franklin National: según la revista Time, la mayor quiebra bancaria de la historia de Estados Unidos.")
b("Ambrosoli sigue el dinero durante cuatro años. Según la revista Time, encuentra una comisión de cinco millones seiscientos mil dólares pagada por Sindona a un obispo estadounidense y a un banquero de Milán. Las autoridades italianas los identificaron: Marcinkus y Calvi. Y en enero de mil novecientos setenta y nueve empiezan las llamadas con amenazas.")
b("Según la justicia de Palermo, la voz era de Giacomo Vitale, cuñado del jefe mafioso Stefano Bontate. Mientras tanto, Calvi guardaba sus papeles más delicados en un lugar donde ningún juez italiano podía entrar: el Vaticano.", ideia=True)

# ───────────────────────── 4. LAS ACCIONES ─────────────────────────
cap("4. Las Acciones")
b("Las Acciones. Milán, veintiséis de julio de mil novecientos setenta y siete. El Banco Ambrosiano le escribe al banco del Vaticano.", card="MILÁN, 1977")
b("Le pide que guarde quinientas acciones al portador: todo el capital de una empresa de Panamá, la United Trading Corporation. Una acción al portador no lleva nombre. Es de quien la tiene en la mano. El Ambrosiano asume toda la responsabilidad.")
b("Otras cartas mandan pasar depósitos por el IOR hacia esa empresa, en un banco de Lugano. Y el IOR se queda con un pequeño margen en cada traspaso. Según la revista Time, Calvi llegó a tener al menos una docena de empresas fantasma en Panamá, con empleados de su banco de las Bahamas como directores, incluida una telefonista.")
b("Al año siguiente, los inspectores del Banco de Italia no logran separar lo que es del Ambrosiano y lo que es del Vaticano. Y en Palermo, un policía empieza a seguir otro dinero.", ideia=True)

# ───────────────────────── 5. LAS MALETAS ─────────────────────────
cap("5. Las Maletas")
b("Las Maletas. Aeropuerto de Palermo, junio de mil novecientos setenta y nueve. Entre el equipaje de un vuelo que llega de Nueva York, la policía encuentra dos maletas con quinientos mil dólares en efectivo.", card="PALERMO, 1979")
b("Para Boris Giuliano, jefe de la brigada móvil, es el pago de un cargamento de heroína. Según el diario Il Post, un año antes había encontrado unos cheques en el cuerpo de un jefe mafioso asesinado, Giuseppe Di Cristina. Los cheques lo llevaron a una libreta de ahorro al portador que usaba Michele Sindona.")
b("El once de julio, en Milán, un sicario mata a Giorgio Ambrosoli frente a su casa, la víspera de firmar su declaración contra Sindona. En mil novecientos ochenta y seis, un tribunal condenará a Sindona a cadena perpetua como autor intelectual del crimen.")
b("Diez días después, Giuliano paga un café en el Bar Lux de Palermo, y Leoluca Bagarella, de los corleoneses, lo mata allí mismo. Doce días más tarde, Sindona desaparece de Nueva York.", ideia=True)

# ───────────────────────── 6. LA HERIDA ─────────────────────────
cap("6. La Herida")
b("La Herida. Siete de marzo de mil novecientos ochenta y uno. Un médico siciliano, Joseph Miceli Crimi, les cuenta a los jueces lo que hizo en una villa de Torretta, cerca de Palermo.", card="ITALIA, 1981")
b("El veinticinco de septiembre de mil novecientos setenta y nueve, a petición del propio Sindona, le disparó en la pierna. Estaban presentes John Gambino y la mujer que lo había alojado en Palermo. La herida tenía que probar el secuestro.")
b("Sindona había volado a Viena con pasaporte falso, peluca y barba postiza, y por Atenas llegó a Sicilia. Vivió escondido en casas de gente ligada a la familia mafiosa Spatola. A mediados de octubre volvió a Nueva York.")
b("Buscando quién lo había ayudado, los jueces Giuliano Turone y Gherardo Colombo mandan registrar las propiedades de Licio Gelli. El diecisiete de marzo aparece la lista de la logia P2, una historia que contamos en el expediente de los masones. En la lista está Roberto Calvi.")
b("Dos meses después, Calvi está preso. Y para salvar su banco necesita una carta del Vaticano.", ideia=True)

# ───────────────────────── 7. EL BANCO DE LIMA ─────────────────────────
cap("7. El Banco de Lima")
b("El Banco de Lima. Lima, once de octubre de mil novecientos setenta y nueve. Nace el Banco Ambrosiano Andino. Entre sus socios, con un millón de dólares, está el Banco de la Nación del Perú.", card="LIMA, 1979")
b("Calvi ya tenía otro en Managua, autorizado por un decreto de Somoza. Desde Lima y Managua salen préstamos hacia las empresas fantasma de Panamá. Según un perito de la fiscalía de Roma, por Lima pasaron mil noventa y cuatro millones de dólares rumbo a sociedades patrocinadas por el IOR.")
b("En Lima, los directores dudan de esas empresas. En mil novecientos ochenta y uno, condenado a cuatro años y libre mientras apela, Calvi consigue cartas de patrocinio del IOR: el banco del Vaticano declara que controla esas sociedades.")
b("Pero según la revista Time, cinco días antes Calvi le había escrito en secreto a Marcinkus: esas cartas no harían al IOR responsable de ninguna deuda. Los bancos de América Latina nunca vieron esa contracarta. Las cartas vencían en junio de mil novecientos ochenta y dos. Y en junio, Calvi huye.")
b(CTA_INSCRICAO, ideia=True)

# ───────────────────────── 8. EL SOBRE ─────────────────────────
cap("8. El Sobre")
b("El Sobre. Aeropuerto de Ronchi dei Legionari, cerca de Trieste, noche del once de junio de mil novecientos ochenta y dos. Un hombre entrega un sobre.", card="TRIESTE, 1982")
b("Según la sentencia de apelación, es Ernesto Diotallevi, enviado por el empresario Flavio Carboni. Dentro hay un pasaporte falso a nombre de Gian Roberto Calvini y siete u ocho millones de liras en efectivo.")
b("Calvi había escapado de Roma el día anterior. El quince de junio aterriza en Londres. Lo instalan en el departamento ochocientos ochenta y uno de un edificio de Chelsea, que alquilaron por veintidós días. El diecisiete, en Milán, su secretaria cae desde una ventana del banco, y el consejo lo destituye.")
b("La mañana del dieciocho, un empleado de correos lo encuentra colgado bajo el puente de Blackfriars, con piedras y ladrillos en los bolsillos. Londres dice suicidio. Y con él desaparece algo que siempre llevaba encima.", ideia=True)

# ───────────────────────── 9. EL MALETÍN ─────────────────────────
cap("9. El Maletín")
b("El Maletín. Roma, primero de abril de mil novecientos ochenta y seis. En un programa del periodista Enzo Biagi, un senador abre un maletín de fuelle.", card="ROMA, 1986")
b("Dice que es el maletín de Calvi. El senador Giorgio Pisanò lo muestra con documentos, llaves y fotografías, y Flavio Carboni asegura que es auténtico. Según la fiscalía de Roma, Carboni lo tenía desde hacía dos años e intentó sacarle provecho, primero con la familia y después con gente del Vaticano.")
b("Un juez investigó al obispo eslovaco Pavel Hnilica por intentar recuperarlo para el Vaticano; fue condenado y después absuelto. Para entonces, el Vaticano ya había acordado en Ginebra pagar unos doscientos cuarenta millones de dólares a los acreedores del Ambrosiano, por razones morales, sin aceptar ninguna responsabilidad legal.")
b("Y diez días antes del programa, Sindona murió en la cárcel de Voghera, después de tomar un café con cianuro. La fiscalía lo cerró como suicidio. Lo que había en el maletín nunca se supo del todo. Lo que contaron después los arrepentidos de la mafia, sí.", ideia=True)

# ───────────────────────── 10. LA FRENTE ─────────────────────────
cap("10. La Frente")
b("La Frente. Tres de octubre de mil novecientos noventa y uno. Tommaso Buscetta, el arrepentido más famoso de la mafia siciliana, recuerda ante los jueces una escena en Brasil.", card="1991")
b("El viejo jefe Gaetano Badalamenti le mostró una revista con un artículo sobre la muerte de Calvi. Se tocó la frente y le dijo en siciliano: tu ahijado está metido en esto hasta aquí. Años antes, Badalamenti ya le había nombrado a Pippo Calò, el llamado cajero de la Cosa Nostra.")
b("Tres meses antes, otro arrepentido, Francesco Marino Mannoia, había declarado lo que le contaron: que Calvi se había quedado con dinero de Calò y de Licio Gelli. Y en dos mil cinco, Antonino Giuffrè diría que parte del dinero de la mafia lavado a través del Ambrosiano nunca volvió.")
b("Ninguno de los tres lo vio: todo era de oídas. Y Roma tardó catorce años más en sentar a alguien en el banquillo.", ideia=True)

# ───────────────────────── 11. LA SENTENCIA ─────────────────────────
cap("11. La Sentencia")
b("La Sentencia. Roma, siete de mayo de dos mil diez. Un tribunal de apelación confirma la absolución de Pippo Calò, Flavio Carboni y Ernesto Diotallevi, por falta de pruebas.", card="ROMA, 2010")
b("Pero en su motivación deja dos frases. La primera: a Calvi lo mataron, no se quitó la vida. La segunda es la que abrió este expediente: la Cosa Nostra usaba el Banco Ambrosiano y el IOR para lavar dinero en masa. Entre ese dinero, cita el rescate de un secuestro de mil novecientos setenta y dos y los fondos de Vito Ciancimino, exalcalde de Palermo.")
b("El tribunal escribe también que había demasiados motivos y demasiados interesados: la mafia, la camorra, la P2, el IOR, los políticos. Y hasta los servicios secretos británicos, porque Calvi había financiado armas para la dictadura argentina durante la guerra de las Malvinas.")
b("Nadie fue condenado por su muerte. Y Marcinkus, investigado en Milán por la quiebra del banco, nunca fue juzgado: los jueces italianos no tenían jurisdicción sobre el Vaticano. Y la investigación sobre Gelli terminó archivada.", ideia=True)

# ───────────────────────── CIERRE ─────────────────────────
cap("Cierre. La Cabina")
b("Cierre. La Cabina. Todo empezó con un banquero saliendo de una cabina en Nueva York, contando que lo habían secuestrado.")
b("Era al revés: el secuestro era una farsa, y la mafia siciliana lo escondía. Los dos banqueros que movieron su dinero acabaron muertos, uno en una celda y otro bajo un puente. Los arrepentidos dicen que la mafia fue a cobrar. Ningún tribunal pudo probarlo.")
b("Un banquero puede fingir su propio secuestro. Lo que no puede fingir es que el dinero sigue ahí.", ideia=True)
b("Y tú, ¿crees que en el Vaticano alguien sabía de quién era ese dinero? Déjalo en los comentarios.")

# ───────────────────────── STORYBOARD ─────────────────────────
SEM = ", no lettering anywhere, every sign blank"
NOFLAG = ", no flags"
FAR = ", seen from far away, no bodies, no blood"
ILEG = "the writing only as faint completely illegible blurred lines, no readable letters or numbers"
NOWARM = ", no warm amber glow"

SB = []

_NOTXT = ", no lettering, no text, no letters, no numbers, no hex codes"
THUMBS = [
    {"id": "thumb-A", "prompt": "Ink graphic novel illustration: an open leather violin case seen from directly above, filling most of the frame, red velvet lining with the empty molded shape of a Thompson submachine gun with drum magazine, the gun-shaped cavity filled with stacked white casino chips, the open lid on the right side showing plain dark leather with an empty area for a stamp, on a dark green felt table, cold top light, no people, no warm amber glow" + _NOTXT},
    {"id": "thumb-B", "prompt": "Ink graphic novel illustration: in the lower left foreground two large hands in 1930s dark suit sleeves with white cuffs and cufflinks passing a thick brown envelope stuffed with banknotes, the envelope open at one end, no faces, background slightly soft: the Los Angeles hills at dusk with a large white hillside sign shape made of tall white block shapes with no readable letters, a pale clear dusk sky in the upper right third left empty, no warm amber glow" + _NOTXT},
    {"id": "thumb-C", "prompt": "Ink graphic novel illustration: police identification photo of Al Capone, two portraits side by side filling about three quarters of the frame, front view on the left and right profile on the right, head and shoulders, no hat, dark suit and tie, stern face, scars on the left cheek, in the front view he holds a large blank black placard at chest level, horizontal height chart lines in light grey on the wall behind, a narrow slate-blue border, no warm amber glow" + _NOTXT},
]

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
            script.append(f"\n## {blk['cap']}\n"); cap_atual = blk["cap"]; marca_cap = True; continue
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
            if marca_cap and j == 0: nota.append(f"capítulo: {cap_atual}"); marca_cap = False
            if blk["card"] and j == 0: nota.append(f"cartão de data: {blk['card']}")
            if rot: nota.append(f"rótulo: {rot}")
            if rot and len(rot) > 30: avisos.append(f"{bid}: rótulo longo ({rot})")
            if cada < 1.8 or cada > MAX_PLANO + 0.5: avisos.append(f"{bid}: plano de {cada:.1f}s")
            planos.append({"plano": len(planos) + 1, "ini": round(ini, 2), "fim": round(ini + cada, 2),
                           "bloco": bid, "trecho": " ".join(palavras[a:z]), "chave": k, "imagem": ids[k],
                           "nova": nova, "enq": enq, "mov": mov, "rot": rot, "nota": "; ".join(nota)})
        if cap_atual == "Hook" and t + d > HOOK_MAX: avisos.append(f"{bid}: hook passa de {HOOK_MAX:.0f}s ({fmt(t + d)})")
        t += d

    total = t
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
