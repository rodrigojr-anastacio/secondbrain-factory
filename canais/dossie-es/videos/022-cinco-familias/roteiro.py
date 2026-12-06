#!/usr/bin/env python3
"""Fonte única do dossie-es 022 (Las Cinco Familias de Nueva York): roteiro + planos. Gera SCRIPT.md, blocos.json, cenas.json, STORYBOARD.md e storyboard.json.
Uso: python3 roteiro.py (na pasta do vídeo). Geração copiada do 021-ratlines-odessa.

Embalagem aprovada no crivo r3 (05/12/2026, EMBALAGEM.md/CRIVO.md):
  A/T1 "LAS 5 FAMILIAS: la mafia de Nueva York y el juicio que la derribó" + cadeira vazia com fedora afundada no concreto, Empire State, "MAFIA / 5 FAMILIAS" (objeto-simbolo)
  B/T2 "TODA la historia de la MAFIA DE NUEVA YORK en 14 minutos | Las 5 Familias" + Manhattan aérea com 5 obras em vermelho, "MAFIA S.A." (mapa-lugar)
  C/T3 "Nueva York, 1983: la mafia que decidía quién construía la ciudad" + betoneira à noite sob a Ponte do Brooklyn, estêncil "MAFIA" (cena-acao)
Ângulo (ANGULO.md): "El impuesto de la mafia": as Cinco Famílias cobravam um imposto escondido a Nova York (concreto, frete da roupa,
peixe, lixo) e o Estado derrubou a cúpula seguindo essa conta. Hook = a fita de Scopo (1983): "tienes que ver a cada Familia".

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
TITULO = "LAS 5 FAMILIAS: la mafia de Nueva York y el juicio que la derribó"
TITULOS = ("T1 LAS 5 FAMILIAS: la mafia de Nueva York y el juicio que la derribó / "
           "T2 TODA la historia de la MAFIA DE NUEVA YORK en 14 minutos | Las 5 Familias / "
           "T3 Nueva York, 1983: la mafia que decidía quién construía la ciudad")
PROMESSA = ("Las Cinco Familias le cobraban a Nueva York un impuesto escondido (en el concreto de los edificios, el flete de la ropa, "
            "el pescado y la basura) y el Estado derribó a su cúpula siguiendo ese dinero: el juicio de 1986 que dio cien años "
            "a los jefes fue, en buena medida, un juicio sobre concreto.")
sys.path.insert(0, str(Path.home() / "workspace/fabrica-youtube/canais/dossie-es/cta/inscricao"))
from inscricao import TEXTO as CTA_INSCRICAO

B = []
def cap(titulo): B.append({"cap": titulo})
def b(t, *s, card=None, ideia=False): B.append({"t": t, "s": list(s), "card": card, "ideia": ideia})

# ───────────────────────── HOOK ─────────────────────────
cap("Hook")
b("Nueva York, mil novecientos ochenta y tres. Un contratista quiere hacer el concreto de una obra.", card="NUEVA YORK, 1983")
b("Un jefe sindical responde: «De dos millones para arriba, no puedes. Tienes que ver a cada Familia. Y te van a decir que no.»")
b("Queda grabado. Cintas así llevarán a la cúpula de la mafia a un tribunal. Y a cien años de cárcel.")
b("Esta es TODA la historia de las Cinco Familias de Nueva York. Y del impuesto que le cobraron a una ciudad entera.", ideia=True)

# ───────────────────────── 1. EL CLUB ─────────────────────────
cap("1. El Club")
b("El Club. Manhattan, principios de los años ochenta. Según la acusación federal, los contratos de concreto de dos a quince millones de dólares tienen dueño.", card="MANHATTAN, 1981")
b("Un grupo cerrado de empresas, el Club, se reparte las obras. La Comisión de la mafia decide quién gana cada licitación. Los demás presentan ofertas más caras, para perder.")
b("De cada contrato, según los fiscales, el dos por ciento va a la Comisión. Lo recauda el hombre de la cinta: Ralph Scopo, presidente del sindicato de trabajadores del concreto y soldado de la familia Colombo.")
b("Según la acusación, Anthony Salerno, de la familia Genovese, tiene una parte oculta en dos proveedoras: S&A Concrete y Transit-Mix.")
b("La cuenta se paga en cada edificio. A principios de los ochenta, la yarda cúbica de concreto cuesta en Manhattan unos noventa dólares. En Boston o en Filadelfia, unos cincuenta. Ese es el impuesto. Y para cobrarlo, la mafia funciona como algo que sus jefes siempre negaron: una organización.", ideia=True)

# ───────────────────────── 2. LA LEY ─────────────────────────
cap("2. La Ley")
b("La Ley. Nueva York, mil novecientos ochenta. El FBI abre la Operación Genus, contra las Cinco Familias a la vez. Uno de sus micrófonos terminará en el coche de Ralph Scopo.", card="NUEVA YORK, 1980")
b("El arma legal ya existía. Diez años antes, el Congreso había aprobado la RICO, escrita por Robert Blakey, abogado de un comité del Senado. Si una organización comete delitos en serie, se puede juzgar a la organización. No solo al que dispara. También al que manda y al que cobra.")
b("Pero casi nadie la había usado contra la mafia. William Webster, director del FBI, lo resumió así: tuvimos la RICO casi diez años antes de saber qué hacer con ella.")
b("Durante esos años, el gobierno ni siquiera nombraba al enemigo. En mil novecientos setenta, el fiscal general John Mitchell había prohibido las palabras mafia y Cosa Nostra en los comunicados oficiales.")
b("Para usar la RICO había que probar que la empresa existía. La prueba más valiosa saldría de un Jaguar. Y empezó con un recolector de basura que no quiso entrar en el juego.", ideia=True)

# ───────────────────────── 4. EL JAGUAR ─────────────────────────
cap("3. El Jaguar")
b("El Jaguar. Long Island, mil novecientos ochenta y dos. Robert Kubecka tiene una pequeña empresa de recolección de basura. Desde los años setenta se niega a entrar en el cártel que se reparte los clientes.", card="LONG ISLAND, 1982")
b("Kubecka acepta llevar un micrófono para una fuerza especial del estado. Su información apunta a Salvatore Avellino, capitán de la familia Lucchese.")
b("Avellino es también el chofer de su jefe, Antonio Corallo. En mil novecientos ochenta y tres, mientras Avellino y su esposa están en una cena con baile, los investigadores esconden un micrófono en el tablero de su Jaguar.")
b("Durante meses, el coche graba a Corallo hablando de basura, de construcción y de cómo funciona la Comisión.")
b("En mil novecientos ochenta y nueve, Kubecka y su cuñado fueron asesinados en su oficina. En mil novecientos noventa y cuatro, Avellino se declaró culpable de conspirar para asesinarlos. Pero las cintas del Jaguar ya estaban en manos de un fiscal federal.", ideia=True)

# ───────────────────────── 5. LA ACUSACIÓN ─────────────────────────
cap("4. La Acusación")
b("La Acusación. Nueva York, finales de febrero de mil novecientos ochenta y cinco. Ralph Scopo, el hombre de la cinta, es arrestado. No está solo: la fiscalía federal de Rudolph Giuliani acusa a nueve hombres.", card="NUEVA YORK, 1985")
b("Salerno, de los Genovese. Paul Castellano, de los Gambino. Corallo, de los Lucchese. Gennaro Langella, que dirige a los Colombo. Y Scopo, que en abril deja la presidencia del sindicato.")
b("Lo nuevo es el blanco. Con la RICO, la acusación trata a la Comisión como una empresa. Una empresa criminal, con un negocio central: el Club del concreto.")
b("La mesa tenía cinco sillas. En mil novecientos ochenta y cinco, una ya estaba vacía. Según el periodista Anthony DeStefano, la Comisión había echado a los Bonanno: un agente del FBI, Joseph Pistone, había vivido seis años entre ellos como Donnie Brasco.")
b("Aun así, el jefe de los Bonanno, Philip Rastelli, entra en la acusación. Y los fiscales buscan a un testigo que se sentó en esa mesa desde el principio.", ideia=True)

# ───────────────────────── 6. EL LIBRO ─────────────────────────
cap("5. El Libro")
b("El Libro. Tucson, Arizona, septiembre de mil novecientos ochenta y cinco. En una sala improvisada junto a un hospital se instala un juez federal llegado de Nueva York: Richard Owen.", card="TUCSON, 1985")
b("Viene por un testigo de ochenta años: Joseph Bonanno, antiguo jefe de su familia. En mil novecientos ochenta y tres publicó sus memorias, Un hombre de honor, donde describe las reuniones de la Comisión.")
b("Los fiscales quieren que lo repita bajo juramento. Bonanno alega problemas de salud, y el juez escucha a los médicos de las dos partes.")
b("El cinco de septiembre, Bonanno se niega a declarar. Owen lo manda a prisión por desacato. Lo llama un desafío arrogante al deber de declarar.")
b("Sale en noviembre de mil novecientos ochenta y seis, tras unos catorce meses preso, con el juicio ya en marcha. Y en ese juicio, la defensa dice en voz alta lo que la mafia siempre había negado.", ideia=True)

# ───────────────────────── 7. LA ADMISIÓN ─────────────────────────
cap("6. La Admisión")
b("La Admisión. Manhattan, septiembre de mil novecientos ochenta y seis. Empieza el juicio de la Comisión. Paul Castellano ya no está: lo asesinaron en diciembre de mil novecientos ochenta y cinco frente a un restaurante de Manhattan.", card="MANHATTAN, 1986")
b("En los alegatos de apertura, Samuel Dawson, abogado de Salvatore Santoro, de los Lucchese, lo reconoce: la mafia existe y tiene miembros. Lo que la defensa niega son los delitos.")
b("Según el periodista Selwyn Raab, es la primera vez que un abogado defensor lo admite así en un tribunal.")
b("Pero el gobierno tiene las cintas del Jaguar y las del concreto. Para el profesor James Jacobs, la pregunta de fondo era otra: si ser jefe de la Cosa Nostra merecía, por sí solo, cadena perpetua.", ideia=True)

# ───────────────────────── 8. LOS CIEN AÑOS ─────────────────────────
cap("7. Los Cien Años")
b("Los Cien Años. Nueva York, diecinueve de noviembre de mil novecientos ochenta y seis. Tras seis días de deliberación, el jurado declara culpables a los ocho acusados que quedan en el juicio.", card="NUEVA YORK, 1986")
b("El trece de enero de mil novecientos ochenta y siete, el juez Owen dicta las penas. Salerno, Corallo, Langella, el jefe de los Colombo Carmine Persico y otros tres: cien años de cárcel cada uno. Entre ellos, Ralph Scopo, el hombre de la cinta.")
b("La condena incluye extorsión, usura y asesinato. Pero el negocio que sostuvo la acusación fue el Club. El juicio que derribó a la cúpula de la mafia fue, en buena medida, un juicio sobre concreto.")
b("Lo que cayó fue la Comisión. Las familias seguían en pie. Y el impuesto se seguía cobrando en la calle: en las ventanas de tu edificio, en la ropa que vestías, en el pescado que comías, en la basura que sacabas.", ideia=True)
b(CTA_INSCRICAO, ideia=True)

# ───────────────────────── 8. LAS VENTANAS ─────────────────────────
cap("8. Las Ventanas")
b("Las Ventanas. Nueva York, mayo de mil novecientos noventa. La Autoridad de Vivienda de la ciudad lleva años cambiando las ventanas de sus edificios. Según la fiscalía federal, son contratos por unos ciento cuarenta y cinco millones de dólares.", card="NUEVA YORK, 1990")
b("La acusación dice que cuatro de las Cinco Familias controlaban esas obras con licitaciones arregladas y sobornos sindicales. Según la fiscalía, al menos un dólar por ventana. Y eran más de un millón de ventanas.")
b("El testigo estrella es Peter Savino, un empresario de ventanas ligado a la mafia que llevó un micrófono para el gobierno. La defensa dice que fue él quien lo organizó todo.")
b("Entre los nueve acusados del juicio está Peter Gotti, hermano de John Gotti, el jefe de los Gambino, que en mil novecientos noventa y dos sería condenado a cadena perpetua.")
b("En octubre de mil novecientos noventa y uno, el jurado condena a dos consejeros de las familias Genovese y Colombo, y absuelve a cinco acusados. Ante el jurado, el impuesto de las ventanas quedó a medias. El de la ropa lo iba a reconocer la propia familia que lo cobraba.", ideia=True)

# ───────────────────────── 9. LA ROPA ─────────────────────────
cap("9. La Ropa")
b("La Ropa. Distrito de la confección, Manhattan, finales de los años ochenta. Cada prenda viaja en camión. Y según la fiscalía, los camiones los controlan dos hermanos: Thomas y Joseph Gambino.", card="MANHATTAN, 1988")
b("Según la acusación, ningún fabricante puede cambiar de transportista. El flete sale alrededor de un cuarenta por ciento más caro.")
b("El fiscal de Manhattan, Robert Morgenthau, hace algo poco común: monta un pequeño taller de costura en Chinatown, manejado por agentes encubiertos. Y graba lo que le exigen.")
b("En octubre de mil novecientos noventa llegan los cargos. En febrero de mil novecientos noventa y dos, los Gambino se declaran culpables. Pagan doce millones de dólares, venden unos cuatrocientos camiones y dejan el negocio. Por este caso, no van a la cárcel.")
b("Según el analista Steven Malanga, el flete por prenda bajó de unos cuarenta centavos a quince. Para entonces, el fiscal de la Comisión buscaba otro cargo. Y tenía otro mercado en la mira.", ideia=True)

# ───────────────────────── 11. EL PESCADO ─────────────────────────
cap("10. El Pescado")
b("El Pescado. Mercado de Fulton, en el sur de Manhattan. Cada madrugada llegan camiones con toneladas de pescado. Según los fiscales, la familia Genovese cobra por descargar, por estacionar y hasta por dejar trabajar.", card="FULTON, 1995")
b("En mil novecientos ochenta y dos condenan a Carmine Romano, el capo que controlaba el sindicato. El cobro sigue.")
b("En mil novecientos noventa y cuatro, Rudolph Giuliani, el fiscal de la Comisión, llega a la alcaldía. En mil novecientos noventa y cinco, su gobierno exige licencia a quien descarga en el mercado.")
b("Días después de esas medidas, el veintinueve de marzo, arde el Tin Building, un edificio del mercado de mil novecientos siete. Cuatro alarmas. Hubo sospechas de incendio provocado. El Daily News tituló: algo huele a pescado.")
b("La ciudad trae un descargador independiente. Según Malanga, cobraba un diecinueve por ciento menos que la tarifa de la mafia. Quedaba otro negocio, el que pasaba cada noche por todas las puertas: la basura.", ideia=True)

# ───────────────────────── 12. LA BASURA ─────────────────────────
cap("11. La Basura")
b("La Basura. Nueva York, mil novecientos noventa y tres. Cada restaurante y cada oficina pagan recolección privada. Según la fiscalía, un cártel de recolectores ligado a los Gambino y los Genovese se reparte los clientes.", card="NUEVA YORK, 1993")
b("Ese año llega una empresa gigante de Texas, Browning-Ferris, con precios mucho más bajos. Según la revista Fortune, menos de dos meses después aparece la cabeza de un pastor alemán bajo el buzón de uno de sus representantes. En la boca, una nota: bienvenido a Nueva York.")
b("Y el detective Rick Cowan se infiltra en una recicladora de Brooklyn como Danny Benedetto, y graba al cártel.")
b("En junio de mil novecientos noventa y cinco, Morgenthau presenta ciento catorce cargos contra veintitrés empresas y casi veinte personas. En mil novecientos noventa y seis, la ciudad crea una comisión que da licencia a los recolectores.")
b("Según la alcaldía, en pocos años las tarifas bajan casi a la mitad. Ese salto da una idea del impuesto.", ideia=True)

# ───────────────────────── CIERRE ─────────────────────────
cap("Cierre. La Frase")
b("Cierre. La Frase. Nueva York, mil novecientos ochenta y tres: «Tienes que ver a cada Familia. Y te van a decir que no.» En el concreto, esa era la regla. En la ropa, el pescado y la basura, la lógica era la misma.")
b("A mediados de los noventa llegaron las licencias, el descargador independiente del Fulton y los camiones de Texas. Y esa respuesta dejó de funcionar.")
b("La Comisión sobrevivió a décadas de guerras entre sus jefes. No sobrevivió a sus propias cuentas.", ideia=True)
b("Y tú, ¿crees que hoy en tu ciudad alguien cobra un impuesto así? Déjalo en los comentarios. Y cómo nació la Comisión, con Lucky Luciano, está en nuestro expediente de la Cosa Nostra.")

# ───────────────────────── STORYBOARD ─────────────────────────
SEM = ", no lettering anywhere, every sign blank"
NOFLAG = ", no flags"
FAR = ", seen from far away, no bodies, no blood"
ILEG = "the writing only as faint completely illegible blurred lines, no readable letters or numbers"
NOWARM = ", no warm amber glow"
# Personagens ("resembling" só para figura pública, nunca foto; adultos realistas, roupa civil)
SCOPO = "a heavy-set man of about fifty-five in 1983 resembling Ralph Scopo, thinning grey hair, large glasses, open-collar shirt under a dark windbreaker"
SALERNO = "a heavy-set man of about seventy-four in 1985 resembling Anthony 'Fat Tony' Salerno, jowly face, a cigar in his mouth, a grey fedora and dark overcoat"
CORALLO = "a lean man of about seventy-two in 1985 resembling Antonio Corallo, grey hair combed back, thin face, dark overcoat over a suit"
CASTEL = "a tall man of about seventy in 1985 resembling Paul Castellano, white hair, large nose, glasses, dark three-piece suit"
LANGELLA = "a man of about forty-six in 1985 resembling Gennaro Langella, dark hair, heavy brows, dark suit and open collar"
PERSICO = "a man of about fifty-three in 1986 resembling Carmine Persico, dark hair combed back, narrow face, dark suit and tie"
RASTELLI = "a man of about sixty-seven in 1985 resembling Philip Rastelli, bald head, round face, dark suit"
SANTORO = "a man of about seventy in 1986 resembling Salvatore Santoro, grey hair, glasses, dark suit"
AVELLINO = "a man of about forty-eight in 1983 resembling Salvatore Avellino, dark wavy hair, leather car coat over a sweater"
KUBECKA = "a man of about thirty-five in 1982, short dark hair, moustache, plain work jacket and jeans"
GIULIANI = "a man of about forty in 1985 resembling Rudolph Giuliani, receding dark hair, dark suit and tie"
GIULIANI94 = "a man of about fifty in 1994 resembling Rudolph Giuliani as mayor, balding with combed-over hair, dark suit and tie"
BLAKEY = "a lawyer of about thirty-four in 1970 resembling G. Robert Blakey, short dark hair, horn-rimmed glasses, white shirt and narrow tie"
WEBSTER = "a man of about fifty-six in 1980 resembling William H. Webster, director of the FBI, grey hair, dark suit and tie"
MITCHELL = "a man of about fifty-seven in 1970 resembling John N. Mitchell, balding, jowly, holding a pipe, dark suit"
NIXON = "a man of about fifty-seven in 1970 resembling Richard Nixon, dark receding hair, dark suit and tie"
OWEN = "a federal judge of about sixty-three in 1985 resembling Judge Richard Owen, grey hair, black robe"
BONANNO = "an old man of eighty in 1985 resembling Joseph Bonanno, white hair, glasses, cardigan over an open-collar shirt"
DAWSON = "a defense lawyer of about fifty in 1986, grey suit, glasses, standing with open hands"
RAAB = "a journalist of about seventy in 2005 resembling Selwyn Raab, grey hair, glasses, tweed jacket"
JACOBS = "a law professor of about forty-five in 1994 resembling James B. Jacobs, short beard, glasses, tweed jacket"
MORGEN = "a tall bald man of about seventy-one in 1990 resembling Robert Morgenthau, glasses, dark suit"
JGOTTI = "a man of about fifty in 1990 resembling John Gotti, swept-back silver hair, expensive double-breasted suit"
PGOTTI = "a man of about fifty in 1990 resembling Peter Gotti, dark hair going grey, glasses, dark suit"
PISTONE = "a man of about thirty-seven in 1977 resembling Joseph Pistone undercover, dark hair, moustache, leather jacket"
SAVINO = "a businessman of about forty-five in 1990, dark hair, open-collar shirt under a sports jacket"
GAMBS = "two brothers in their forties in 1990 resembling Thomas and Joseph Gambino, dark hair, expensive suits, standing on a sidewalk"
COWAN = "a man in his thirties in 1993 in a business suit, short hair, behind an office desk"

SB = [
 # N001 NY 1983, contratista quiere el concreto
 ["nyc_1983|New York skyline in 1983 at dusk seen from across the East River, the Twin Towers and the Empire State Building, cranes on new towers" + SEM + NOFLAG,
  "contractor_desk|A building contractor of about fifty in 1983 in shirtsleeves at a cluttered desk spreading out construction blueprints, a hard hat beside him, night office lamp" + SEM,
  "pour_site|A deep foundation pit of a Manhattan construction site at night, wooden formwork and rebar ready for concrete, floodlights" + SEM + NOWARM],
 # N002 jefe sindical: cada Familia, te dirán que no
 [f"union_boss|{SCOPO} sitting at a table in a dim back office, leaning forward and talking, his face half in shadow, a coffee cup" + SEM,
  "five_doors|Five closed heavy wooden doors in a row along a dim corridor, each with a plain brass handle, cold light" + SEM,
  "hand_no|A man's hand raised palm out across a table in refusal, close-up, cigarette smoke, dark background",
  "blueprint_back|A rolled blueprint pushed back across a table by a hand, the other man's hands empty, close-up" + SEM],
 # N003 grabado; tribunal; cien años
 ["tape_reels|A reel-to-reel tape recorder with spinning reels on a table in the back of a dark surveillance van, headphones hanging, 1980s",
  "courtroom_wide|A wide wood-paneled federal courtroom in Manhattan in the 1980s, empty benches, the judge's bench high in the center, cold light" + SEM + NOFLAG,
  "cell_door|A heavy steel prison cell door closing in a long grey corridor, no people visible" + SEM],
 # N004 frase-ancla: TODA la historia de las Cinco Familias; impuesto
 ["manhattan_aerial_night|Aerial view of Manhattan at night in the 1980s, the grid of lit streets and towers, the dark rivers on both sides" + SEM,
  "five_chairs|Five high-backed empty wooden chairs around a round dark table in a smoky back room, a single hanging lamp" + SEM,
  "mixer_street|A 1980s concrete mixer truck rolling through a Midtown Manhattan street between towers, yellow taxis, blank drum" + SEM,
  "invoice_desk|A paper invoice lying on a desk beside cash and a pen, " + ILEG],
 # N005 El Club: contratos de 2 a 15 millones tienen dueño
 ["manhattan_cranes|Manhattan in the early 1980s seen from a rooftop, several office towers under construction with steel skeletons and tower cranes, grey sky" + SEM + NOFLAG,
  "tower_skeleton|Looking up at the steel skeleton of a skyscraper under construction in Manhattan, ironworkers small on the beams" + SEM,
  "indictment_pages|A thick stack of typed federal indictment pages on a wooden desk under a green lamp, " + ILEG,
  "contracts_stack|A stack of construction contracts and bid documents tied with a rubber band, " + ILEG],
 # N006 el Club se reparte las obras; la Comisión decide
 ["club_meeting|Five older men in dark suits around a table in the back room of a Manhattan restaurant, faces in shadow, glasses of wine, one pointing at a paper" + SEM,
  "bid_envelopes|Several sealed brown bid envelopes fanned on a desk, " + ILEG,
  "hand_picks|A man's hand with a gold ring sliding one envelope forward out of a row of envelopes on a table, close-up",
  "bidders_hall|Contractors in suits waiting on benches in a plain municipal hallway, holding folders" + SEM,
  "pen_bid|A pen writing on a bid form, close-up, " + ILEG],
 # N007 dos por ciento; Scopo, sindicato, Colombo
 ["cash_bands|Stacks of banded cash on a dark table under a lamp, close-up",
  f"scopo_portrait|{SCOPO} standing in a union hall, arms crossed, looking at the viewer" + SEM + "@@RALPH SCOPO",
  "union_hall|A crowded union hall meeting in the early 1980s, concrete workers in work jackets on folding chairs, a man speaking at the front" + SEM + NOFLAG,
  "workers_pour|Concrete workers in rubber boots spreading wet concrete on a building floor deck, a pump hose overhead" + SEM,
  "social_club|The plain storefront of a Brooklyn social club at night, the window painted over, a few men outside smoking, blank sign" + SEM,
  "envelope_pass|Two men's hands passing a thick white envelope between them across a car seat, close-up"],
 # N008 Salerno, S&A y Transit-Mix
 [f"salerno_portrait|{SALERNO} sitting in a social club, looking sideways" + SEM + "@@ANTHONY SALERNO",
  "concrete_plant|A ready-mix concrete plant in New York in the 1980s with tall silos, conveyor belts and mixer trucks lined up, grey day" + SEM,
  "mixer_fleet|A yard of identical concrete mixer trucks parked in rows, drums blank, seen from above" + SEM],
 # N009 90 vs 50 dólares; Boston, Filadelfia; impuesto; organización
 ["new_tower|A finished glass office tower in Manhattan in 1984 rising over older buildings, people small on the sidewalk" + SEM,
  "chute_pour|Close-up of grey concrete pouring from the chute of a mixer truck into a form",
  "boston_1983|Boston skyline in the early 1980s seen from the harbor, the Custom House clock tower and a few towers" + SEM + NOFLAG,
  "philly_1983|Philadelphia skyline in the early 1980s with the City Hall tower and its statue dominating" + SEM + NOFLAG,
  "scale_coins|An old brass balance scale on a desk, one pan heavy with a pile of coins, the other pan with a small pile, close-up",
  "org_board|A large corkboard with five rows of small blank photo cards connected by red string, seen in a dim office, faces not visible" + SEM],
 # N010 La Ley: Genus 1980; micrófono en el coche de Scopo
 ["fbi_office_1980|FBI agents in shirtsleeves and ties in a crowded New York field office in 1980, desks, typewriters, filing cabinets" + SEM + NOFLAG,
  "surveillance_van|A plain van parked at night on a Queens street, a faint light inside, seen from across the street" + SEM,
  "bug_seat|Gloved hands hiding a tiny microphone under the seat of a parked 1980s sedan, a flashlight beam, close-up",
  "scopo_car|A dark 1980 sedan parked on a quiet Queens street under a streetlamp" + SEM],
 # N011 RICO 1970, Blakey; juzgar a la organización
 ["capitol_1970|The United States Capitol in Washington in 1970 on a grey autumn day, a few old cars" + SEM + NOFLAG,
  f"nixon_signs|{NIXON} signing a document at a large desk in an office, aides in suits watching" + SEM + NOFLAG,
  f"blakey_portrait|{BLAKEY} working at a desk covered in law books in a Senate office" + SEM + "@@ROBERT BLAKEY",
  "law_book|A thick open law book on a desk with a pen and reading glasses, " + ILEG,
  "gunman_back|The silhouette of a man in a coat with a pistol at his side seen from behind under a streetlamp, far away, no victim" + FAR,
  "boss_office|An older man in a suit seated behind a desk in a dark office giving orders to a younger man standing, the boss's face in shadow" + SEM],
 # N012 Webster: casi diez años sin saber usarla
 [f"webster_portrait|{WEBSTER} at a podium with microphones" + SEM + NOFLAG + "@@WILLIAM WEBSTER",
  "dusty_shelf|A row of law books gathering dust on a shelf in an office, a cobweb in the corner" + SEM,
  "fbi_hq|The concrete J. Edgar Hoover FBI building in Washington around 1980, seen from the street" + SEM + NOFLAG,
  "blank_calendar|Pages of a blank wall calendar flying off in the wind of an open window, no numbers"],
 # N013 Mitchell prohíbe las palabras
 [f"mitchell_portrait|{MITCHELL} behind a desk in a wood-paneled office" + SEM + NOFLAG + "@@JOHN MITCHELL",
  "doj_building|The Department of Justice building in Washington in 1970, stone facade, a few old cars" + SEM + NOFLAG,
  "typewriter_release|A typewriter with a sheet of paper half typed in a government office, " + ILEG,
  "marker_crossout|A black marker crossing out words on a typed page, close-up, " + ILEG],
 # N014 probar que la empresa existía; Jaguar; recolector de basura
 ["jaguar_night|A dark 1980s Jaguar sedan parked at night outside a catering hall with lit windows, wet pavement" + SEM,
  "garbage_truck_li|A small private garbage truck driving on a Long Island suburban road at dawn, trees and houses" + SEM,
  "jaguar_rear|The rear of a dark 1980s Jaguar sedan driving away on a wet suburban road at night, red tail lights" + SEM,
  "evidence_board|Investigators looking at a board of surveillance photos pinned with string in a state office, faces of the men in the photos too small to see" + SEM],
 # N015 El Jaguar: Kubecka
 [f"kubecka_portrait|{KUBECKA} standing next to his garbage truck in a yard" + SEM + "@@ROBERT KUBECKA",
  "truck_cab|A man in a work jacket driving a garbage truck at dawn, seen through the windshield, his face partly hidden by the visor" + SEM,
  "dumpster_row|A row of commercial dumpsters behind a strip of suburban stores at dawn" + SEM,
  "cartel_men|Three men in leather jackets leaning on a car in a parking lot, faces shadowed, watching" + SEM,
  "garbage_truck_li#médio-esq"],
 # N016 micrófono; fuerza especial; Avellino
 ["wire_chest|A man taping a small microphone and wire to his chest in a bathroom mirror, his face cropped out of frame",
  "octf_listen|State investigators wearing headphones listening to tapes in a small office full of recorders" + SEM,
  f"avellino_portrait|{AVELLINO} standing beside a dark Jaguar" + SEM + "@@SALVATORE AVELLINO"],
 # N017 chofer de Corallo; cena con baile; micrófono en el tablero
 [f"corallo_portrait|{CORALLO} in the back seat of a car looking out of the window" + SEM + "@@ANTONIO CORALLO",
  "banquet_couples|Elegant couples entering a Long Island catering hall at night in 1983, seen from the parking lot" + SEM,
  "dashboard_bug|Hands with a small flashlight hiding a tiny microphone behind the dashboard panel of a luxury car at night, close-up",
  "jaguar_night#detalhe-centro"],
 # N018 graba a Corallo: basura, construcción, Comisión
 ["car_talk|Two men talking inside a moving car at night, seen from the back seat, the driver's eyes in the mirror" + SEM,
  "octf_listen#médio-dir",
  "five_chairs#médio-esq"],
 # N019 Kubecka y su cuñado asesinados; Avellino culpable 1994; cintas al fiscal
 ["office_night_police|The small office of a truck company at night with police cars and their lights outside, seen from far away" + FAR + SEM,
  "avellino_court|A man in a suit standing before a judge in a courtroom in 1994, seen from behind" + SEM + NOFLAG,
  "tapes_box|A cardboard box full of cassette tapes being handed over a desk, close-up, blank labels",
  "prosecutor_desk|A federal prosecutor's desk piled with cassette tapes and transcripts, a lamp, night" + SEM],
 # N020 La Acusación: Scopo arrestado; Giuliani
 [f"arrest_dawn|FBI agents in windbreakers escorting a handcuffed heavy-set older man in glasses out of a house at dawn" + SEM,
  f"giuliani_presser|{GIULIANI} at a press conference podium full of microphones, charts on easels behind him blank" + SEM + NOFLAG + "@@RUDOLPH GIULIANI",
  "press_flashes|Photographers with flashes crowding a press conference in 1985" + SEM,
  "indictment_pages#médio-esq"],
 # N021 los acusados
 [f"castellano_portrait|{CASTEL} at the door of a large house" + SEM + "@@PAUL CASTELLANO",
  "corallo_portrait#médio-dir",
  f"langella_portrait|{LANGELLA} walking out of a courthouse" + SEM + NOFLAG + "@@GENNARO LANGELLA",
  "scopo_portrait#detalhe-centro"],
 # N022 la Comisión como una empresa
 ["boardroom|Five old men in dark suits around a polished boardroom table like a corporate board meeting, a pitcher of water, faces small" + SEM,
  "corp_chart|A large blank corporate organization chart drawn on a whiteboard with boxes and lines, a hand holding a marker" + SEM,
  "mixer_street#detalhe-centro"],
 # N023 cinco sillas, una vacía; Brasco
 ["chair_empty|A round table with five chairs, four pushed in and one pulled away and empty, dust on its seat, a single lamp" + SEM,
  f"pistone_portrait|{PISTONE} sitting at the bar of a Brooklyn social club" + SEM + "@@«DONNIE BRASCO»",
  "card_game|Men playing cards in a smoky Brooklyn social club in the late 1970s, faces partly shadowed" + SEM,
  "badge_drawer|An FBI badge and a revolver hidden at the back of a kitchen drawer, close-up, blank badge"],
 # N024 Rastelli; un testigo de la mesa
 [f"rastelli_portrait|{RASTELLI} in a prison visiting room" + SEM + "@@PHILIP RASTELLI",
  "desert_house|A low adobe house in Tucson with saguaro cactus and mountains, hot afternoon" + SEM,
  "subpoena|A folded subpoena on a doorstep in the sun, " + ILEG],
 # N025 El Libro: Tucson, sala improvisada, juez Owen
 ["tucson_1985|Tucson in 1985, a wide street with low buildings and the Santa Catalina mountains" + SEM + NOFLAG,
  "hospital_tucson|A hospital building in Tucson with palm trees in the heat" + SEM,
  "improvised_court|A hospital conference room turned into a courtroom: folding tables, lawyers, a court reporter, a judge in a robe at the head" + SEM + NOFLAG,
  f"owen_portrait|{OWEN} sitting at a folding table, listening" + SEM + "@@RICHARD OWEN"],
 # N026 Bonanno 80 años; memorias
 [f"bonanno_portrait|{BONANNO} sitting in an armchair at home" + SEM + "@@JOSEPH BONANNO",
  "memoir_book|A hardcover book lying on a side table next to reading glasses, plain dark cover with no title",
  "old_meeting|A 1950s back room with older men in suits around a table, sepia tones, faces small" + SEM],
 # N027 bajo juramento; salud; médicos
 ["oath_hand|A hand raised to take an oath in a courtroom, close-up",
  "doctors_testify|Two doctors in white coats holding medical charts before a judge in a makeshift courtroom" + SEM + NOFLAG,
  "ekg_chart|A paper heart monitor strip on a hospital tray, close-up, no numbers"],
 # N028 se niega; desacato
 ["bonanno_silent|An old man with white hair and glasses sitting with arms folded, lips tightly closed, at a table" + SEM,
  "marshals|Two US marshals in suits walking slowly beside an elderly man down a hospital corridor" + SEM,
  "prison_corridor|A federal prison corridor with barred doors and fluorescent light" + SEM],
 # N029 sale en 1986; juicio en marcha
 ["prison_gate|An old man with a coat walking out of a prison gate on a grey November day, seen from far" + SEM,
  "foley_courthouse|The United States federal courthouse at Foley Square in Manhattan with its columns and broad steps, 1986" + SEM + NOFLAG,
  "reporters_steps|Reporters and cameramen waiting on courthouse steps in 1986" + SEM,
  "defense_table|Defense lawyers and defendants in suits at a long table in a courtroom, seen from behind" + SEM + NOFLAG],
 # N030 La Admisión: empieza el juicio; Castellano asesinado
 ["courtroom_full|A packed federal courtroom in 1986, rows of spectators, defendants in suits at the tables" + SEM + NOFLAG,
  "steakhouse_dusk|The exterior of a Manhattan steakhouse at dusk in December, Christmas lights, an empty sidewalk, seen from far" + FAR + SEM,
  "castellano_portrait#detalhe-alto",
  "jury_box|Twelve jurors in a jury box listening, 1986 clothes" + SEM],
 # N031 Dawson: la mafia existe
 [f"dawson_speech|{DAWSON} addressing the jury in a courtroom" + SEM + NOFLAG + "@@SAMUEL DAWSON",
  f"santoro_portrait|{SANTORO} sitting at the defense table" + SEM + "@@SALVATORE SANTORO",
  "jury_box#médio-dir"],
 # N032 Raab: primera vez
 [f"raab_portrait|{RAAB} writing at a desk covered in files and newspapers" + SEM + "@@SELWYN RAAB",
  "reporters_notes|Court reporters scribbling in notebooks on a courtroom bench" + SEM],
 # N033 cintas; Jacobs: ser jefe merecía perpetua
 ["tape_evidence|A reel-to-reel tape player on an evidence table in a courtroom, headphones, an evidence tag blank",
  "octf_listen#detalhe-centro",
  f"jacobs_portrait|{JACOBS} in a university office lined with books" + SEM + "@@JAMES JACOBS",
  "boss_office#médio-dir"],
 # N034 Los Cien Años: veredicto
 ["jury_room|A jury deliberation room with a long table, papers and coffee cups, twelve chairs" + SEM,
  "foreman|A jury foreman standing and reading a verdict sheet in a courtroom" + SEM + NOFLAG,
  "defendants_stand|Older men in suits standing at the defense table, seen from behind, heads slightly bowed" + SEM,
  "foley_courthouse#detalhe-alto"],
 # N035 penas: cien años
 [f"owen_bench|{OWEN} at a high judge's bench pronouncing sentence" + SEM + NOFLAG,
  "salerno_portrait#detalhe-alto",
  "corallo_portrait#detalhe-centro",
  f"persico_portrait|{PERSICO} standing at a defense table" + SEM + NOFLAG + "@@CARMINE PERSICO",
  "cell_door#médio-esq",
  "scopo_portrait#médio-dir"],
 # N036 juicio sobre concreto
 ["gavel_concrete|A judge's wooden gavel resting on a rough slab of grey concrete, close-up, cold light",
  "tower_skeleton#detalhe-alto",
  "club_meeting#médio-esq",
  "envelope_pass#detalhe-centro"],
 # N037 cayó la Comisión; el impuesto en la calle
 ["chair_empty#detalhe-centro",
  "nyc_street_1987|A busy New York avenue in 1987 with shops, yellow cabs and pedestrians" + SEM + NOFLAG,
  "housing_towers|Brick public housing towers in Brooklyn around 1990 with rows of windows, some under repair with scaffolding" + SEM,
  "garment_racks|Workers pushing racks of clothes along a crowded Seventh Avenue street in Manhattan" + SEM,
  "fish_crates|Wooden crates of fresh fish on ice at a wholesale market at dawn, close-up" + SEM,
  "garbage_curb|Black garbage bags piled on a Manhattan curb at night beside a restaurant" + SEM],
 # N038 CTA de inscrição: reuso calmo, sem rosto/objeto-chave no canto superior direito
 ["manhattan_aerial_night#detalhe-baixo",
  "nyc_street_1987#detalhe-baixo"],
 # N039 Las Ventanas: Autoridad de Vivienda, 145 millones
 ["housing_towers#médio-esq",
  "window_installers|Workers installing new aluminum windows on the facade of a public housing tower, scaffolding" + SEM,
  "window_frames|Stacks of new aluminum window frames in a warehouse" + SEM,
  "window_contract|A housing contract on a desk with a pen, " + ILEG],
 # N040 cuatro familias; un dólar por ventana; un millón de ventanas
 ["back_room_four|Four men in suits in a back room dividing papers on a table, faces in shadow" + SEM,
  "dollar_sill|A single dollar bill lying on a new window sill, close-up, no readable numbers",
  "facade_grid|A huge facade grid of identical apartment windows filling the frame" + SEM,
  "bid_envelopes#médio-dir"],
 # N041 Savino, micrófono; la defensa
 [f"savino_portrait|{SAVINO} in a window factory office" + SEM + "@@PETER SAVINO",
  "wire_chest#médio-dir",
  "lawyer_points|A defense lawyer pointing at a witness on the stand in a Brooklyn courtroom in 1991" + SEM + NOFLAG],
 # N042 Peter Gotti, hermano de John Gotti
 [f"pgotti_portrait|{PGOTTI} walking into a courthouse" + SEM + NOFLAG + "@@PETER GOTTI",
  f"jgotti_portrait|{JGOTTI} outside a Little Italy social club" + SEM + "@@JOHN GOTTI",
  "ravenite|A Little Italy social club storefront on Mulberry Street at night, curtained windows, blank sign, a brick building above" + SEM],
 # N043 veredicto 1991; quedó a medias
 ["verdict_1991|A Brooklyn federal courtroom in 1991, a jury foreman reading a verdict" + SEM + NOFLAG,
  "two_led_away|Two older men in suits being led away by marshals in a courthouse hallway" + SEM,
  "acquitted_leave|Men in suits leaving a courthouse, smiling, reporters around" + SEM + NOFLAG,
  "window_frames#detalhe-centro",
  "facade_grid#detalhe-alto"],
 # N044 La Ropa: distrito de la confección; hermanos Gambino
 ["garment_district|The Garment District in Manhattan in the late 1980s, box trucks double-parked, racks of clothes on the sidewalk" + SEM + NOFLAG,
  "sewing_room|Rows of workers at sewing machines in a crowded Manhattan factory loft" + SEM,
  f"gambino_brothers|{GAMBS}" + SEM + "@@LOS HERMANOS GAMBINO",
  "garment_racks#médio-esq"],
 # N045 nadie cambia de transportista; 40% más caro
 ["freight_bill|A freight bill on a factory desk next to a calculator, " + ILEG,
  "owner_worried|A small factory owner in his fifties looking at a bill with his head in his hand, sewing machines behind" + SEM],
 # N046 Morgenthau monta un taller en Chinatown
 [f"morgenthau_portrait|{MORGEN} in his office with stacks of files" + SEM + NOFLAG + "@@ROBERT MORGENTHAU",
  "chinatown_1988|A narrow Chinatown street in Manhattan in 1988 with fire escapes and shops" + SEM,
  "undercover_shop|Undercover agents posing as managers in a small sewing shop, one hiding a tape recorder in a box of fabric" + SEM,
  "recorder_fabric|A small cassette recorder hidden among rolls of fabric, close-up"],
 # N047 cargos 1990; culpables 1992; 12 millones; 400 camiones
 ["plea_court|Two men in suits standing before a judge in a state courtroom in 1992" + SEM + NOFLAG,
  "trucks_lot|Rows of box trucks parked in a lot with blank sale tags on the windshields" + SEM,
  "garment_district#detalhe-alto",
  "gambino_brothers#médio-dir"],
 # N048 Malanga: flete 40 → 15 centavos; Giuliani busca otro cargo
 ["magazine_desk|An open magazine on a desk beside a coffee cup, " + ILEG,
  "garment_racks#detalhe-centro",
  "city_hall|New York City Hall with its cupola in a small park, early 1990s" + SEM + NOFLAG],
 # N049 El Pescado: Fulton
 ["fulton_dawn|The Fulton Fish Market under the elevated highway in lower Manhattan at dawn, workers with hand hooks moving crates, trucks" + SEM,
  "fish_unload|Men unloading crates of fish from a refrigerated truck at night" + SEM,
  "lot_collector|A man collecting cash from a truck driver in a dark parking lot by the river" + SEM,
  "fish_crates#detalhe-centro"],
 # N050 Romano condenado 1982
 ["romano_court|A middle-aged man in a suit standing before a federal judge in 1982, seen from behind" + SEM + NOFLAG,
  "fulton_dawn#médio-esq"],
 # N051 Giuliani alcalde; licencias
 [f"giuliani_mayor|{GIULIANI94} at a desk in a City Hall office signing papers" + SEM + NOFLAG,
  "license_card|A blank plastic identification license card with an empty photo box on a desk, close-up, no text",
  "fish_unload#médio-dir"],
 # N052 arde el Tin Building
 ["tin_fire|An old two-story market building on the waterfront in lower Manhattan engulfed in flames at night, fire trucks and ladders, the Brooklyn Bridge behind" + FAR + SEM,
  "firefighters|Firefighters spraying water from hoses at a burning building at night" + SEM,
  "ruins_morning|The smoldering charred shell of a market building the next morning, wet street" + SEM,
  "tabloids|A stack of folded newspapers on a newsstand with blank headlines"],
 # N053 descargador independiente 19% menos; la basura
 ["unloaders_new|Uniformed workers driving forklifts with fish crates at the market at dawn" + SEM,
  "carting_night|Private garbage trucks working on a Midtown Manhattan street at night" + SEM,
  "fish_crates#médio-dir"],
 # N054 La Basura: cártel de recolectores
 ["restaurant_alley|A restaurant back alley at night with garbage bags and a dumpster" + SEM,
  "office_dumpster|A large commercial dumpster behind an office building" + SEM,
  "cartel_men#médio-dir",
  "carting_lineup|A line of private garbage trucks parked in a Brooklyn yard, blank doors" + SEM],
 # N055 Browning-Ferris; la cabeza del perro y la nota
 ["bfi_truck|A clean modern 1990s garbage truck with blank sides on a Manhattan street at morning" + SEM,
  "porch_night|The front porch of a suburban house at night, a mailbox by the door, a dark shape on the step below it in deep shadow, seen from far away, nothing gory visible" + SEM,
  "note_folded|A small folded paper note on a doormat in the dark, close-up, " + ILEG,
  "exec_porch|A businessman in a suit standing frozen at his front door at night, seen from behind" + SEM],
 # N056 Cowan infiltrado como Danny Benedetto
 [f"cowan_undercover|{COWAN} in a paper recycling plant office, bales of paper visible through the window" + SEM + "@@«DANNY BENEDETTO»",
  "paper_bales|Huge bales of waste paper stacked in a Brooklyn recycling plant" + SEM,
  "recorder_fabric#detalhe-centro"],
 # N057 114 cargos; comisión de licencias 1996
 [f"morgen_presser|{MORGEN} at a press conference beside stacks of evidence boxes" + SEM + NOFLAG,
  "evidence_boxes|Stacks of cardboard evidence boxes in a district attorney's office, blank labels" + SEM,
  "carting_lineup#detalhe-centro",
  "license_office|A city commission office with filing cabinets and license applications on a counter" + SEM],
 # N058 tarifas a la mitad
 ["office_dumpster#médio-dir",
  "scale_coins#detalhe-centro",
  "garbage_curb#médio-dir"],
 # N059 Cierre: la frase; concreto, ropa, pescado, basura
 ["tape_reels#médio-esq",
  "union_boss#médio-dir",
  "five_doors#detalhe-centro",
  "tower_skeleton#aberto",
  "garment_district#médio-esq",
  "fish_crates#detalhe-alto"],
 # N060 licencias, descargador, camiones de Texas
 ["license_card#detalhe-alto",
  "unloaders_new#médio-esq",
  "bfi_truck#médio-esq"],
 # N061 aforismo
 ["chair_empty#aberto",
  "invoice_desk#detalhe-centro"],
 # N062 pregunta final; Cosa Nostra
 ["manhattan_aerial_night#aberto",
  "nyc_street_1987#detalhe-alto",
  "old_meeting#médio-esq"],
]

THUMBS = [
    {"id": "thumb-A", "prompt": "Ink graphic novel illustration: a single empty high-backed wooden chair with a black fedora hat resting on its seat, on the left half of the frame, the chair sunk up to the seat in a rough block of wet grey concrete, the legs hidden, concrete rippling around it and dripping over the edge of the block, trowel marks, plain dark slate-blue smooth background, behind it on the right a very large ink silhouette of the Empire State Building in lighter grey-blue, the upper left area empty dark slate, no people, no red, no warm amber glow, no lettering, no text, no letters, no numbers, no hex codes"},
    {"id": "thumb-B", "prompt": "Ink graphic novel illustration: oblique aerial view of 1980s Manhattan island at dusk seen from the south, the whole island visible with the dark rectangle of Central Park and rivers on both sides, buildings in grey ink, five skyscrapers under construction with steel skeletons and tower cranes clearly spread across the island, the upper quarter an empty plain cream sky, no people, no warm amber glow, no lettering, no text, no letters, no numbers, no hex codes"},
    {"id": "thumb-C", "prompt": "Ink graphic novel illustration: night construction site at the foot of the Brooklyn Bridge in the 1980s, the bridge's stone gothic towers and cables large in the background against a lighter cold blue-grey sky, a large 1980s concrete mixer truck in three-quarter view filling most of the frame, its drum turning and its chute pouring grey concrete into a foundation form in the foreground, a blank flat area on the side of the drum, harsh cold floodlight on the drum, no people, no warm amber glow, no lettering, no text, no letters, no numbers, no hex codes"},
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
