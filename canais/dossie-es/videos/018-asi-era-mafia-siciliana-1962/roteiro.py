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
SEM = ", no lettering anywhere, every sign blank"
NOINS = ", no flags, no insignia, no badges, no emblems"
FAR = ", seen from far away, no bodies, no blood"
NOGUN = ", no weapons visible"
ILEG = "the writing only as faint completely illegible blurred lines, no readable letters"
BLANK = "completely blank sheets of paper, no writing at all"
MAPA = "flat scan of an old printed paper map seen from directly above, muted colors, only coastlines, rivers and terrain shading, completely blank: no labels, no text, no letters, no pins, no markers, no arrows, no table, no frame, no sea names"
# Personagens ("resembling" só para figuras públicas com foto conhecida; roupa civil; adultos realistas; o "tú" nunca armado)
CALD = "a slim Sicilian man of about twenty-six in 1962, dark wavy hair combed back, thin serious face, dark suit and white open-collar shirt"
TIO = "a gaunt old Sicilian man of about sixty in 1962 with a white bandage covering the middle of his face, grey stubble, in pyjamas"
PIPPO = "a heavy-set Sicilian man of about thirty-seven in 1962, receding dark hair, dark suit and tie"
PEPPINO = "a stern elderly Sicilian man of about seventy in 1962, white hair combed back, dark three-piece suit"
NITTO = "a young Sicilian man of about twenty-four in 1962, thick dark hair, square jaw, dark suit, unsmiling"
ERCO = "a wiry young Sicilian man of about twenty in 1962, flat cap, worn jacket, standing up angrily"
VITALE60 = "a thin young Sicilian man of about nineteen in 1960, dark hair, sad wary eyes, plain worn jacket"
VITALE73 = "a thin Sicilian man of about thirty-two in 1973, dark hair, anxious intense eyes, beige raincoat"
TITTA = "a heavy older Sicilian man of about fifty-five in 1960, flat cap, dark jacket, hard face"
WIFE = "a young Sicilian woman of about twenty-six in 1970, dark hair in a short bob, simple blouse and skirt"
CALD70 = "a Sicilian man of about thirty-five in 1970, dark hair combed back, light suit"
GENTILE = "a frail old man of about seventy-five in the late 1960s, thin white hair, worn grey cardigan"
CALD86 = "a tired Sicilian man of about fifty in 1986, greying hair, open-collar shirt, unshaven"
FALCONE = "an Italian magistrate of about forty-eight in 1987 resembling Giovanni Falcone, short dark hair, dark beard and moustache neatly trimmed, dark suit"
ARLA = "an Italian sociologist of about forty in 1991 resembling Pino Arlacchi, short dark hair, glasses, dark sweater over a shirt"

SB = [
 # N001 Milán 1962: un tío mafioso te advierte
 ["milan_hospital|A hospital corridor in Milan in 1962, tall windows, white iron beds in a long ward, nuns in white passing" + SEM + "@@MILÁN, 1962",
  f"tio_bed|{TIO} lying in a white iron hospital bed, speaking low to {CALD} who leans in beside the bed" + SEM],
 # N002 «Dile que no. Es como una rosa: si la tocas, te pincha»
 [f"tio_closeup|Close view of {TIO}, raising one thin finger in warning, a window behind him" + SEM,
  "rose_table|Wide shot of a single red rose lying on a white hospital bedside table next to a glass of water, cool morning light, its thorns clearly visible",
  "rose_thorn|Close detail of the stem of a red rose with long sharp thorns, a young man's fingertip about to touch one, no blood"],
 # N003 Al pie del Etna, te dictan las reglas; una aguja te pincha un dedo; dijiste que sí
 ["etna_night|Mount Etna at night in spring 1962 with a faint plume of smoke, a small Sicilian village of stone houses at its foot, a few lit windows" + SEM,
  f"ceremony_glimpse|A dim room in a country house, {PEPPINO} standing and speaking to a row of young men in dark suits seated in front of him, one lamp" + SEM + NOGUN,
  "needle_hand|Close view of an old man's hand holding a long sewing needle near a young man's open hand, dim lamp light, no blood",
  f"cald_yes|{CALD} looking straight ahead in a dim room, jaw set, half his face in shadow" + SEM],
 # N004 Este es el expediente… de la entrada a la salida. Lo cuenta el que dijo que sí: Antonino Calderone
 ["dossier_open|A brown cardboard dossier folder being opened on a dark wooden desk under a green banker's lamp" + SEM,
  "door_light|A heavy wooden door half open onto a dark room, a strip of light on a tiled floor" + SEM,
  "door_exit|The same kind of wooden door seen from inside, opening onto a bright sunlit street, a man's silhouette walking out" + SEM,
  f"cald_portrait|{CALD} standing on a Catania street with baroque buildings behind him, hands in his pockets" + SEM + "@@ANTONINO CALDERONE",
  "typewriter_dark|A 1960s typewriter on a desk at night with a blank sheet in it, " + BLANK],
 # N005 El Reclutamiento. Catania 1962. Nadie pide entrar; los mayores observan a los muchachos desde pequeños
 ["catania_1962|Catania in 1962, the baroque cathedral square with the black lava stone elephant fountain, Mount Etna in the distance, people in 1960s clothes, old cars" + SEM + "@@CATANIA, 1962",
  "old_men_bench|Three old Sicilian men in flat caps and dark jackets sitting on a bench in a piazza, watching the street" + SEM,
  "boys_street|Sicilian boys of about ten playing football in a narrow stone street with laundry hanging overhead" + SEM,
  "father_kiss|Two middle-aged Sicilian men greeting each other with a kiss on the cheek in front of a café, a small boy holding one man's hand looking up" + SEM,
  "youths_cafe|Young Sicilian men in white shirts at café tables on a pavement, an older man watching them from a doorway" + SEM,
  "eyes_window|An older man looking down through half-closed wooden shutters at the street below" + SEM],
 # N006 Calderone, 26 años, la sangre adecuada; tío Luigi Saitta mafioso; Pippo hombre de honor; 30 años después, Arlacchi
 [f"cald_mirror|{CALD} adjusting his tie in front of a small mirror in a modest bedroom" + SEM,
  "family_photo|An old black and white family photograph lying on a lace tablecloth, a group of Sicilian men and women in 1950s clothes, faces small",
  f"pippo_intro|{PIPPO} standing at a doorway in Catania, confident, cigarette in hand" + SEM + "@@PIPPO CALDERONE",
  "uncle_cards|Older Sicilian men in dark suits playing cards at a table in a back room, cigarette smoke" + SEM,
  f"arlacchi_tape|{ARLA} with a cassette tape recorder on a table, listening to a man whose face is in shadow" + SEM + "@@PINO ARLACCHI",
  "book_1992|A thick paperback book lying on a desk, plain dark cover, no title, no lettering, a pair of glasses beside it"],
 # N007 La familia de Catania nunca llegó a cuarenta hombres; ciudad de casi medio millón; los nombres se discuten durante meses
 ["catania_roofs|The rooftops and domes of Catania seen from above in the 1960s, the sea on one side and Etna on the other" + SEM,
  "small_group|A small group of men in dark suits standing in a quiet courtyard, seen from far away" + SEM,
  "names_meeting|Five older men around a kitchen table at night, talking quietly, one shaking his head, coffee cups" + SEM,
  "calendar_window|A window with closed shutters and a beam of afternoon light moving across a tiled floor, passing time" + SEM],
 # N008 el mismo tío: «Una de estas noches vamos a darnos un banquete»; tú entiendes; duda de si era sincero
 [f"tio_home|{TIO.replace('in pyjamas', 'in a dark jacket')} sitting in a chair in a Catania apartment, his hand on the knee of {CALD}" + SEM,
  "banquet_table|A long table set for a feast in a country house, bottles of wine and bread, empty chairs, evening light" + SEM,
  f"cald_think|{CALD} walking alone at night along a seafront promenade in Catania, thoughtful" + SEM,
  "rose_dry|A red rose drying on a windowsill, petals beginning to curl, thorns on the stem",
  "catania_evening|A Catania street at evening in 1962, people strolling on the corso, shop windows lit" + SEM],
 # N009 Esta ficha nunca existió: la Cosa Nostra no deja papeles; ya lo habían puesto a prueba sin que lo notara
 ["burned_paper|A small sheet of paper burning in a metal ashtray in a dark room, " + BLANK,
  "empty_drawer|An empty open desk drawer, nothing inside, dust" + SEM,
  "files_none|A dark wooden filing cabinet with all drawers closed and no labels" + SEM,
  "street_watch|A man in a dark suit watching from a parked car across a sunny Catania street" + SEM,
  "car_keys|A hand dropping car keys into another man's open palm, close view" + SEM],
 # N010 La Prueba. Conducir el coche de un radiólogo extorsionado
 ["fiat_1962|A dark 1960s Italian sedan parked outside a doctor's clinic with a frosted glass door in Catania" + SEM + "@@CATANIA, 1962",
  f"cald_driving|{CALD} driving the dark sedan through a narrow Catania street, both hands on the wheel" + SEM,
  "radiologist|A worried Italian doctor of about fifty in a white coat standing at the clinic window, watching the street" + SEM],
 # N011 Calderone esperaba otra prueba; verlo al volante = el médico estaba bajo protección
 ["car_passing|The dark sedan passing slowly in front of a café where men turn their heads to look" + SEM,
  "shopkeepers_look|Two shopkeepers in aprons in a doorway watching the sedan pass, exchanging a glance" + SEM,
  "xray_room|A 1960s radiology room with a large X-ray machine, empty, cool light" + SEM,
  "clinic_plate|A clinic entrance with a polished brass plate on the wall, completely blank brass, no engraving"],
 # N012 a otros se les pedía mucho más; a él no: familia de tradición mafiosa
 ["dark_alley|A dark narrow alley at night in Catania, a single street lamp, two figures far away at the end" + FAR + SEM,
  "shadow_men|The long shadows of three men on a whitewashed wall at sunset" + SEM,
  "family_tree|An old Sicilian family in front of their house in the 1930s, a black and white photograph on a table, the faces tiny",
  "ring_table|A heavy gold ring lying on a dark wooden table beside a coffee cup"],
 # N013 Palermo, dos años antes: Vitale; su tío Titta (Altarello) le pregunta si sería capaz de matar un caballo; después un asesinato (1960); lo confesó
 ["palermo_1960|The outskirts of Palermo in 1960, citrus groves and low farmhouses, mountains behind, a dusty road" + SEM + "@@PALERMO, 1960",
  f"vitale_young|{VITALE60} standing in a citrus grove, hands in pockets" + SEM + "@@LEONARDO VITALE",
  f"titta_vitale|{TITTA} talking to {VITALE60} beside a stone wall in the countryside, pointing towards a field" + SEM + NOGUN,
  "horse_field|A brown horse alone in a dry field near a farmhouse at dusk, seen from far away" + SEM,
  "farm_dusk|An empty country road between orange groves at dusk, a parked old car with its lights off" + FAR + SEM,
  "court_papers|A thick bound volume of court papers open on a desk, " + ILEG + ", a magistrate's pen",
  "police_hq|The stone facade of a police headquarters in Palermo in the 1970s, tall shuttered windows, a few parked cars" + SEM,
  "orange_branch|A branch of a bitter orange tree with dark leaves, small oranges and long thorns, close view"],
 # N014 si le hubieran pedido matar a alguien, se habría escabullido; una noche de primavera, rumbo al Etna
 [f"cald_window|{CALD} at a window at night looking out, uneasy, smoking" + SEM,
  "car_night|A dark 1960s sedan driving up a winding road at night, headlights on, Mount Etna's dark silhouette above" + SEM,
  "car_inside|Inside a 1960s car at night, four men in dark suits seen from behind, the road lit by headlights" + SEM,
  "etna_road|A country road climbing through black lava fields and vineyards toward Mount Etna under a full moon" + SEM],
 # N015 El Juramento. Primavera 1962, un pueblo al pie del Etna, casa de un marmolista; hombres de la vida diaria, "hombres de honor"
 ["etna_village|A small stone village on the slopes of Mount Etna at dusk, prickly pears and vineyards, the volcano smoking above" + SEM + "@@AL PIE DEL ETNA, 1962",
  "villa_courtyard|The courtyard of a modest country villa at night, a few dark cars parked, light from the windows" + SEM,
  "marble_yard|A marble workshop yard beside a house, blocks and slabs of white marble, a chisel on a workbench, evening" + SEM,
  "men_arrive|Men in dark suits arriving at the door of a country villa at night, shaking hands" + SEM,
  "known_faces|A butcher, a truck driver and a clerk, ordinary middle-aged Sicilian men, now in dark suits standing together in a room" + SEM,
  "villa_room|A large room in a country villa with a long table, a single hanging lamp, chairs along the wall" + SEM],
 # N016 Ustedes son ocho; entre ellos Nitto Santapaola
 ["eight_young|Eight young Sicilian men in dark suits standing in a row against a wall in a dim room, nervous" + SEM,
  f"nitto|{NITTO} standing among the young men, staring ahead" + SEM + "@@NITTO SANTAPAOLA",
  f"pippo_argue|{PIPPO} arguing in a low voice with two older men in a corner of the room" + SEM],
 # N017 Peppino Indelicato: «Esto es Cosa Nostra. No es mafia. Mafia la llaman los policías y los periódicos»
 [f"peppino_speak|{PEPPINO} standing at the head of the table, raising his voice, one finger raised" + SEM + "@@PEPPINO INDELICATO",
  "newspaper_stack|A stack of 1960s Italian newspapers on a kiosk counter, only photographs visible, no headlines, no readable letters",
  "carabinieri_far|Two policemen in dark uniforms with caps standing in a piazza at night, seen from far away" + NOINS + SEM],
 # N018 Luego las reglas y una última puerta: «Si no quieren entrar, todavía están a tiempo. Con sangre se entra, con sangre se sale». No se renuncia.
 ["door_ajar|The door of the room standing ajar, the dark courtyard visible beyond it" + SEM,
  "young_hesitate|Close view of the hands of a young man clenched on his knees, seated, dim light" + SEM,
  "faces_row|The faces of three young men in a row in lamp light, serious, looking up" + SEM,
  "door_closing|An older man's hand slowly closing a heavy wooden door from inside" + SEM],
 # N019 la aguja: «¿Con qué mano disparas?»; la imagen de la Virgen arde; a Vitale, espina de naranjo amargo (1960)
 [f"needle_ask|{PEPPINO} holding a long needle, leaning toward {CALD} who raises his right hand" + SEM + NOGUN,
  "finger_prick|Close view of a fingertip and the point of a needle almost touching, dim light, no blood visible",
  "holy_card|A small old devotional card of the Annunciation, the Virgin and an angel in faded colours, held between a young man's fingers, a match flame touching its corner",
  "card_ash|Grey ash and a curled burnt fragment of paper in an open palm, close view",
  "thorn_vitale|A long thorn snapped from a bitter orange branch lying on a rough wooden table in a farmhouse, close view",
  "vitale_farmhouse|A low farmhouse in the countryside near Palermo at night with one lit window" + SEM],
 # N020 todos te besan; hombre de honor; espumoso y pollos asados; «nunca olvidaré esa noche»; la Cosa Nostra real era distinta
 ["kiss_cheek|An older Sicilian man kissing a young man on both cheeks in a dim room, others waiting in line" + SEM,
  "toast_glasses|Hands raising glasses of sparkling wine over a long table, corks on the tablecloth" + SEM,
  "roast_chicken|Platters of roast chickens and bread on a long table in a country house, men eating and laughing, seen from the end of the table" + SEM,
  f"cald_smile|{CALD} at the table with a glass in hand, a faint uncertain smile" + SEM,
  "table_after|The long table after the feast, empty bottles and plates, chairs pushed back, the lamp still on" + SEM,
  f"arlacchi_listen|{ARLA} listening seriously across a table, a tape recorder turning" + SEM,
  "etna_dawn|Mount Etna at dawn seen from the village road, cool grey light" + SEM],
 # N021 Las Reglas: de viva voz, sin papel; 1) esconder al prófugo; la mujer o la hija de otro, jamás: hombre muerto
 [f"peppino_rules|{PEPPINO} standing and speaking, empty hands, the young men listening in silence" + SEM + NOGUN,
  "no_paper|An empty wooden table under a lamp, no papers, only a glass of water" + SEM,
  "hideout_room|A man hiding in a back room of a farmhouse behind a curtain, a mattress on the floor, another man bringing food" + SEM,
  "balcony_woman|A young woman's silhouette on a Sicilian balcony with a wrought-iron railing, seen from the street below" + SEM,
  "averted_eyes|A man in a dark suit at a café looking down at his coffee as a woman passes, close view" + SEM],
 # N022 2) nunca a la policía; quien lo haga debe morir; 3) prohibido robar
 ["police_door|The closed front door of a police station at night, a lamp above it, an empty street" + SEM,
  "wallet_table|A leather wallet lying on a café table, a man's hand stopping short of it" + SEM],
 # N023 Natale Ercolano se levanta: «¡Alto! ¡Yo no estoy de acuerdo!»; vive de robar; casi todos los muchachos también
 [f"ercolano_up|{ERCO} jumping to his feet in the dim room, arm raised, the other young men turning to look" + SEM + "@@NATALE ERCOLANO",
  "market_theft|A crowded Catania street market in the 1960s, a young man's hand slipping a watch from a stall" + SEM,
  "young_glances|Young men in dark suits exchanging nervous glances, seated in a row" + SEM],
 # N024 Peppino sonríe; al final: «No te puedo dar un sueldo. No tengo el dinero. Roba, pero nunca a un hombre de honor…»
 [f"peppino_smile|{PEPPINO} smiling faintly, gesturing for the young man to sit down" + SEM,
  "empty_pockets|An old man turning out the empty pockets of his trousers, close view" + SEM,
  f"peppino_ercolano|{PEPPINO} with a hand on the shoulder of {ERCO}, speaking to him in front of the others" + SEM],
 # N025 las demás: no explotar la prostitución, no pelear, callar; presentación por un tercero «Este es como tú y como yo»
 ["cafe_silence|Men in dark suits at a café table falling silent as a stranger walks past" + SEM,
  "three_men_intro|Three Sicilian men in a piazza, one in the middle introducing the other two who shake hands" + SEM,
  "handshake_close|Close view of two men's hands shaking while a third man's hand rests on one of their shoulders" + SEM],
 # N026 2007: decálogo escrito a máquina en el escondite de un jefe de Palermo; «Son bonitas. Pero son una utopía»; el sueldo
 ["arrest_2007|Italian police officers in plain dark jackets leading a grey-haired man out of a villa at night, car lights, seen from far away" + NOINS + SEM + "@@PALERMO, 2007",
  "typed_list|A single typed sheet with a numbered list in an evidence bag on a table, " + ILEG,
  "briefcase_open|An open brown leather briefcase on a table with papers and a small holy picture inside, " + ILEG,
  f"cald_older|{CALD86} sitting at a table in a bare room, shaking his head slowly" + SEM],
 # N027 El Dinero: la familia no pagaba sueldo; cada uno se ganaba la vida
 ["empty_envelope|An empty paper envelope lying open on a kitchen table, a few coins beside it" + SEM,
  "workers_morning|Sicilian men going to work in the morning in Catania, a tram, a bakery opening" + SEM],
 # N028 gasolinera por los contactos de su hermano: pequeña, calle Seis de Abril; Giarre: enorme, tres lavaderos
 ["gas_station|A small 1960s Italian petrol station on a city street in Catania, two old pumps, a little office, no logos" + SEM + "@@CATANIA",
  f"cald_pump|{CALD} in shirtsleeves filling a customer's car at the petrol pump" + SEM,
  "giarre_station|A large 1960s service station on a main road near the sea with several pumps and car wash bays, Etna behind" + SEM + "@@GIARRE",
  "car_wash|A car being washed by two workers with buckets and sponges in a 1960s car wash bay" + SEM],
 # N029 el jefe de decena quiere entrar de socio; Pippo: lo legal es tuyo, lo ilegal se consulta
 ["capo_station|A middle-aged man in a dark suit leaning on the counter of the petrol station office, smiling, talking to the young owner" + SEM,
  f"pippo_explain|{PIPPO} explaining something with open hands to {CALD} at a café table" + SEM,
  "ledger_closed|A closed ledger book on an office desk, a pen on top" + SEM],
 # N030 en Catania cobrar protección a un comerciante pequeño no era honorable (usura); el blanco: grandes empresas; favores, contrabando, mercancía robada
 ["small_shop|A small grocer's shop in Catania in the 1960s, an old shopkeeper behind the counter" + SEM,
  "construction_site|A large 1960s construction site with cranes and concrete frames on the edge of Catania" + SEM,
  "smuggled_crates|Wooden crates of cigarettes being unloaded from a small boat at night on a rocky Sicilian shore" + FAR + SEM,
  "truck_night|A truck parked in a dark warehouse yard, men moving boxes quietly" + SEM],
 # N031 Vitale quema el coche del responsable de un consorcio de riego; lo contratan: 40.000 liras al mes; en casa había que fingir
 ["car_burn_far|A small car burning at night at the edge of a field, flames and smoke, seen from far away, nobody around" + SEM,
  "irrigation_canal|A concrete irrigation canal between citrus groves near Palermo, a small pump house" + SEM,
  "lire_notes|A few old Italian lira banknotes folded on a table, close view, no readable text on them"],
 # N032 CTA de inscrição: 2 planos de reuso calmos do expediente (sem rosto/objeto no canto superior direito)
 ["workers_morning#médio-dir", "gas_station#detalhe-alto"],
 # N033 Un Día Cualquiera: dos vidas. Catania, 14/12/1970: se casa a los 35 con una joven del consorcio agrario
 ["wedding_church|The steps of a baroque church in Catania in December 1970, a wedding party coming out, rice in the air" + SEM + "@@CATANIA, 1970",
  f"wedding_couple|{CALD70} and {WIFE} in wedding clothes standing on the church steps" + SEM,
  "agrarian_office|A 1960s agricultural cooperative office with wooden desks, sacks of seed and a young woman typing" + SEM],
 # N034 luna de miel: cena en Nápoles, hotel en Roma por un actor cercano; en Milán, una llamada: dispararon a un hombre de honor
 ["naples_dinner|A seaside restaurant in Naples at night in 1970, a long table of men in suits and a young couple, the bay behind" + SEM,
  "rome_hotel|The lobby of an elegant hotel in Rome in 1970, marble floor, a young couple with suitcases at the reception" + SEM,
  "phone_call|A man in a dark suit answering a telephone in a hotel room in Milan, his face suddenly serious, his wife watching from the bed" + SEM,
  "hospital_milan|The entrance of a Milan hospital at night in 1970, an ambulance parked outside" + SEM],
 # N035 «Siempre intenté no decirle nada… Fingí… mis hijos… fingir ayuda»; cuidan lo que cuentan a sus mujeres
 [f"dinner_family|{CALD70} at a family dinner table with {WIFE} and two small children, smiling, a quiet apartment" + SEM,
  f"wife_window|{WIFE} at the kitchen window at night looking at the street, worried" + SEM,
  "children_door|Two small children peeking through a half-open door at their father talking quietly with a visitor" + SEM],
 # N036 febrero de 1975, Enna: nace la comisión regional que impulsó Pippo; escribe el estatuto; primer secretario
 ["enna_1975|The hilltop town of Enna in winter 1975, stone houses on the ridge, a country house in the valley" + SEM + "@@ENNA, 1975",
  "farmhouse_meeting|A dozen older men in dark coats around a long table in a country house, winter light" + SEM,
  f"pippo_writing|{PIPPO.replace('thirty-seven in 1962', 'fifty in 1975')} writing by hand on sheets of paper at a desk, " + ILEG],
 # N037 Pippo había escrito el estatuto…; tres años después, iba a descubrir quién lo respetaba
 ["statute_pages|Handwritten pages stacked on a desk under a lamp, " + ILEG,
  "sicily_map|" + MAPA + ", showing the island of Sicily alone in the center of a plain sea, no other land"],
 # N038 La Falta: te dijeron que se sale con sangre; depende del momento
 ["scale_balance|An old brass balance scale on a dark table, one side lower than the other",
  "villa_room_night|The same long room of the country villa, empty now, the single lamp swinging slightly" + SEM],
 # N039 en guerra se es más severo; en paz se deja pasar; Nick Gentile (huyó de EEUU tras colaborar, publicó un libro); Palermo pedía su muerte; nadie cumplió la orden; acabó viviendo de la pasta de los vecinos
 [f"gentile_village|{GENTILE} sitting alone on a chair outside a poor house in a dusty village in the province of Agrigento" + SEM + "@@NICK GENTILE",
  "ny_1930s|A New York street in the 1930s with fire escapes and old cars, seen from far away" + SEM,
  "memoir_book|A worn paperback memoir with a plain cover lying on a rustic table, no title, no lettering",
  "order_whisper|Two men in dark suits whispering in a doorway, one of them shaking his head" + SEM,
  "neighbor_pasta|A neighbour woman in black handing a plate of pasta to an old man at his doorway" + SEM],
 # N040 septiembre 1978: a Pippo le disparan en una emboscada cerca de Catania; muere tres días después
 ["coast_road|A coastal road near Catania at night in 1978, a car stopped askew with its doors open and headlights on, seen from far away, nobody visible" + SEM + "@@CATANIA, 1978",
  "hospital_1978|A hospital corridor in Catania at night in 1978, a few men in suits waiting on benches" + SEM,
  "black_ribbon|A black mourning ribbon tied on the door of a house, morning light" + SEM],
 # N041 sospecha de Nitto Santapaola (uno de los ocho), aliado de los corleoneses; no había pruebas seguras; Santapaola dijo no saber; Calderone busca la salida
 [f"nitto_1978|{NITTO.replace('twenty-four in 1962', 'forty in 1978')} at a funeral among men in dark coats, looking sorrowful" + SEM,
  "eight_young#detalhe-centro",
  f"cald_alone|{CALD86.replace('fifty in 1986', 'forty-three in 1978')} standing alone on a balcony at night looking at the dark city" + SEM],
 # N042 La Salida: con sangre se sale; antes, otro buscó otra puerta. Palermo, 30/03/1973: Vitale entra en la jefatura y lo cuenta todo; se acusa de asesinatos
 ["palermo_1973|A Palermo street in March 1973, a police headquarters building with tall windows, 1970s cars" + SEM + "@@PALERMO, 1973",
  f"vitale_enter|{VITALE73} walking alone up the steps of the police headquarters" + SEM,
  f"vitale_confess|{VITALE73} seated across a desk from a police officer in a plain suit who types on a typewriter, an office lamp" + SEM,
  "typed_statement|A typed statement page in a typewriter, " + ILEG],
 # N043 no le creen; seminfermo mental; memorial «la mafia, con sus falsas leyes…»; casi todos absueltos, él condenado; años internado; sale en 1984; 2/12, al volver de misa, lo matan
 [f"vitale_court|{VITALE73} standing alone in a courtroom cage in a large Italian courtroom, the benches behind him" + SEM,
  "memorial_hand|A hand writing a long letter on lined paper with a ballpoint pen, " + ILEG,
  "asylum|The high walls and barred windows of an old psychiatric prison in Sicily, seen from far away" + SEM,
  "church_steps|The steps of a Palermo church on a December Sunday morning, people coming out after mass, seen from far away" + SEM,
  "empty_steps|The same church steps empty, a few pigeons, a single dropped hat on the stone" + SEM],
 # N044 Calderone: febrero 1983 huye solo; su mujer vende el oro de los niños; Suiza, Menton, Niza; la familia se reúne; enero 1984, lavandería; «felices, felices, felices»
 ["train_border|A night train crossing an Alpine border in winter 1983, snow, lit carriage windows" + SEM,
  "gold_sold|A woman's hands placing small gold chains and a child's bracelet on a jeweller's counter" + SEM,
  "nice_1984|The seafront promenade of Nice in 1984, palm trees, the blue bay, 1980s cars" + SEM + "@@NIZA, 1984",
  "laundromat|A small self-service laundromat in Nice in 1984 with rows of washing machines, a man and a woman folding sheets, smiling" + SEM],
 # N045 9/5/1986 detenido en Niza; en diciembre decide hablar; 16/4/1987, Marsella, Falcone
 ["arrest_nice|French police officers in plain clothes leading a grey-haired man out of a laundromat into a car, seen from across the street" + NOINS + SEM + "@@NIZA, 1986",
  f"cald_cell|{CALD86} sitting on a prison bed in a French cell, looking at the floor" + SEM,
  f"falcone_marseille|{FALCONE} seated at a table in a bare office in Marseille, facing {CALD86}, a court clerk typing" + SEM + "@@GIOVANNI FALCONE"],
 # N046 867 páginas, más de dos mil nombres; según Arlacchi, 160 órdenes de captura; muere en 2013 con otra identidad
 ["page_stacks|Tall stacks of typed pages on a long table in a magistrate's office, " + ILEG,
  "names_wall|A large board covered with small pinned index cards connected by string in a dark office, the cards blank",
  "arrests_dawn|Police cars with blue lights outside apartment blocks in Catania at dawn in 1988, seen from far away" + NOINS + SEM,
  "unknown_house|A small anonymous house by the sea at dusk, far from everything, one lit window" + SEM],
 # N047 Cierre. La Rosa. Milán, 1962: un tío enfermo le había dicho: dile que no. Es como una rosa
 ["tio_bed#detalhe-centro", "rose_table#médio-dir", "rose_thorn#aberto"],
 # N048 Calderone la tocó: 21 años entre gasolineras, obras, favores y reglas; perdió a su hermano (jefe de una organización que mataba) y su país; salió hablando
 ["gas_station#médio-dir",
  "black_ribbon#detalhe-centro",
  "cald_portrait#médio-dir",
  "rose_hand|A man's hand holding a red rose by the stem, thorns pressing into the palm, no blood, dark background"],
 # N049 La rosa pinchaba… nadie le dijo cuánto tiempo iba a sangrar
 ["rose_fallen|A single red rose lying on dark grey stone steps, a few petals scattered",
  "etna_night#médio-esq"],
 # N050 Vitale: la sentencia, el crédito que merecía; hoy, el primer arrepentido
 ["court_papers#detalhe-alto",
  "vitale_young#médio-dir",
  "palermo_court|The Palace of Justice in Palermo seen from far away on a clear day" + SEM],
 # N051 Y tú, ¿habrías dicho que sí?
 ["dossier_close|A brown dossier being closed on a dark desk under a green lamp" + SEM,
  "rose_table#detalhe-alto"],
]

THUMBS = [
    {"id": "thumb-A", "prompt": "Ink graphic novel illustration: an aged yellowed membership form card lying slightly tilted on a dark wooden table, occupying the left two thirds of the frame, a large black-and-white 3x4 photograph of a serious young Sicilian man of about twenty-six in a dark suit clipped to the upper left of the card (the photo is big and clear), the card's typed lines only as faint completely illegible blurred texture, the top strip of the card left completely blank and empty for a header, behind the table a window showing Mount Etna clearly smoking and a baroque church dome of Catania against a pale sky, the upper right corner plain, no lettering, no text, no letters, no numbers, no stamp, no hex codes"},
    {"id": "thumb-B", "prompt": "Ink graphic novel illustration: an old Sicilian man's wrinkled hand in a worn dark jacket sleeve holding out a single long-stemmed red rose toward the viewer as a warning, large sharp thorns on the stem pointed at the camera in sharp focus, the old man wears a flat coppola cap, his face cut off by the top of the frame and in shadow, behind him Mount Etna smoking and baroque rooftops and a church dome of Catania in clear focus under a pale sky, simple background, the lower right area plain, slate-blue and paper tones, no ring, no blood, no text, no letters, no hex codes"},
    {"id": "thumb-C", "prompt": "Ink graphic novel illustration: night interior of a Sicilian country house, a single hanging lamp lighting the face and raised index finger of a standing older man in a dark three-piece suit who is speaking sternly, his hands empty, three older men in dark suits seated at a table in front of him facing the camera with faces in shadow, foreground left the blurred back of a young man's head and shoulder seen from behind, a window with Mount Etna's silhouette, enough mid-tones to read on a small screen, simple composition, the lower right corner plain dark wall, no paper, no weapons, no text, no letters, no hex codes"},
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
