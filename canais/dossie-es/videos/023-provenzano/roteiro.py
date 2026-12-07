#!/usr/bin/env python3
"""Fonte única do dossie-es 023 (Bernardo Provenzano, el jefe de la mafia siciliana): roteiro + planos. Gera SCRIPT.md, blocos.json, cenas.json, STORYBOARD.md e storyboard.json.
Uso: python3 roteiro.py (na pasta do vídeo). Geração copiada do 024-outfit-chicago.

Embalagem (EMBALAGEM.md/CRIVO.md, r3 de 06/12/2026; decisão de 07/12: 2 pares, par B reprovado na r3 pela thumb B):
  A/T1 "PROVENZANO: el jefe de la mafia siciliana que desapareció en su propio pueblo" + pizzini sobre a bandeira da Sicília, "MAFIA SICILIANA" (objeto-simbolo)
  C/T3 "El Jefe de la Mafia Siciliana que Nadie Vio | Expedientes de Corleone" + rosto de ~30 anos apagado a borracha até o papel, "MAFIA SICILIANA" escrito no branco (rosto-emocao)
Ângulo (ANGULO.md): "En Corleone, la mafia sabía hacer desaparecer a la gente. Su jefe lo aplicó a sí mismo."
Hook = Placido Rizzotto (1948 → DNA do pai em 2012), que volta em "El Informe" e no cierre "El Cementerio".

Sintaxe dos planos (campo s): "chave|prompt" nova · "chave" reuso · "chave#enq" reuso com enquadramento · + "@@TEXTO" rótulo.
"""
import json, math, re, sys
from pathlib import Path

WPS = 2.38           # palavras/s medidas no 001–024 (erro de 1–3%)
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
TITULO = "PROVENZANO: el jefe de la mafia siciliana que desapareció en su propio pueblo"
TITULOS = ("T1 (par A) PROVENZANO: el jefe de la mafia siciliana que desapareció en su propio pueblo / "
           "T3 (par C) El Jefe de la Mafia Siciliana que Nadie Vio | Expedientes de Corleone "
           "(par B/T2 fora: thumb B reprovada no crivo r3)")
PROMESSA = ("En Corleone, la mafia sabía hacer desaparecer a la gente; su jefe, Bernardo Provenzano, se hizo desaparecer "
            "a sí mismo en 1963, y cuarenta y tres años después lo encontraron a pocos kilómetros de casa. El expediente "
            "completo, de 1948 a 2018, contado por las veces que alguien lo tuvo delante, o tuvo delante su rastro, y no lo vio.")
sys.path.insert(0, str(Path.home() / "workspace/fabrica-youtube/canais/dossie-es/cta/inscricao"))
from inscricao import TEXTO as CTA_INSCRICAO

B = []
def cap(titulo): B.append({"cap": titulo})
def b(t, *s, card=None, ideia=False): B.append({"t": t, "s": list(s), "card": card, "ideia": ideia})

# ───────────────────────── HOOK ─────────────────────────
cap("Hook")
b("Corleone, mil novecientos cuarenta y ocho. El sindicalista Placido Rizzotto desaparece una noche.", card="CORLEONE, SICILIA, 1948")
b("En dos mil doce, el ADN de su padre identifica sus restos.")
b("En ese pueblo, la mafia sabía hacer desaparecer a la gente. En mil novecientos sesenta y tres, un joven de allí se hizo desaparecer a sí mismo.")
b("Cuarenta y tres años después lo encontraron a pocos kilómetros de casa.")
b("Esta es TODA la historia de Bernardo Provenzano, el jefe de la mafia siciliana que nadie vio.", ideia=True)

# ───────────────────────── 1. EL INFORME ─────────────────────────
cap("1. El Informe")
b("El Informe. Corleone, finales de mil novecientos cuarenta y nueve. El capitán de carabineros Carlo Alberto dalla Chiesa envía a la fiscalía de Palermo su informe sobre Rizzotto.", card="CORLEONE, 1949")
b("Dos detenidos han confesado que se lo llevaron aquella noche. Según ellos, lo mató Luciano Liggio, un joven mafioso del pueblo, y lo arrojó a una grieta de la Rocca Busambra, una montaña de la zona.")
b("En el juicio, los dos se retractan, y todos quedan absueltos por falta de pruebas. Los huesos aparecerán en esa grieta en dos mil nueve.")
b("En mil novecientos cincuenta, unos veinte días después de un segundo informe, el capitán es trasladado de urgencia. Treinta y dos años después, ya general, la mafia lo asesina en Palermo.")
b("Pero en aquel Corleone de mil novecientos cuarenta y ocho vivía un chico de quince años, hijo de campesinos: Bernardo Provenzano.")
b("Pocos años después, según los investigadores, ese chico estará entre los hombres armados de Liggio. Y Liggio tendrá un problema: el jefe del pueblo es el médico.", ideia=True)

# ───────────────────────── 2. EL MÉDICO ─────────────────────────
cap("2. El Médico")
b("El Médico. Corleone, años cincuenta. El hospital del pueblo lo dirige el doctor Michele Navarra. Según los historiadores de la mafia, también es el jefe de la mafia de Corleone.", card="CORLEONE, 1958")
b("Liggio fue uno de sus hombres. Ahora quiere mandar él. En junio de mil novecientos cincuenta y ocho, la gente de Navarra intenta matarlo y falla.")
b("El dos de agosto, Navarra vuelve en coche al pueblo. Viaja con un médico joven, Giovanni Russo, que no tiene nada que ver con la mafia. En la carretera los acribillan a balazos a los dos.")
b("Según las reconstrucciones de investigadores y arrepentidos, entre los hombres armados de Liggio estaba Provenzano, de veinticinco años. Empieza una guerra de unos cinco años, con decenas de muertos.")
b("Esa guerra terminará en un tribunal. Lejos de Corleone.", ideia=True)

# ───────────────────────── 3. LA SENTENCIA ─────────────────────────
cap("3. La Sentencia")
b("La Sentencia. Bari, diez de junio de mil novecientos sesenta y nueve. La guerra de Corleone se juzga lejos de Sicilia, para alejar el proceso de las presiones locales.", card="BARI, 1969")
b("Liggio y decenas de acusados escuchan la sentencia: absueltos de los homicidios por falta de pruebas.")
b("Falta uno de los nombres de esa guerra: Bernardo Provenzano, prófugo desde una orden de captura de septiembre de mil novecientos sesenta y tres, por el asesinato de tres hombres de Navarra.")
b("Liggio sale libre. Meses después, también él desaparece, antes del juicio de apelación.")
b("Y durante más de veinte años, quien hará ruido es otro hombre de Liggio: Totò Riina.", ideia=True)

# ───────────────────────── 4. EL MAPA ─────────────────────────
cap("4. El Mapa")
b("El Mapa. Palermo, dos mil nueve. Massimo Ciancimino, hijo de un exalcalde de Palermo condenado por sus lazos con la mafia, cuenta a los fiscales una historia sobre una detención famosa.", card="PALERMO, 2009")
b("La del quince de enero de mil novecientos noventa y tres, cuando los carabineros detuvieron en Palermo a Totò Riina, condenado después como máximo responsable de la guerra de los años ochenta y de los atentados contra los jueces Falcone y Borsellino.")
b("Según Ciancimino, Provenzano devolvió a su padre un mapa de Palermo con un círculo en la zona donde se escondía Riina.")
b("Es su versión. Los carabineros que lo detuvieron la niegan, y nunca quedó probada en un tribunal.")
b("Con Riina preso, el que manda es un hombre al que casi nadie ha visto en treinta años. Y en mil novecientos noventa y cinco, alguien está a punto de verlo.", ideia=True)

# ───────────────────────── 5. EL ESTABLO ─────────────────────────
cap("5. El Establo")
b("El Establo. Palermo, cinco de marzo de dos mil dos. Ante el fiscal Nino Di Matteo, el coronel de carabineros Mauro Obinu explica por qué nadie entró en una casa rural siete años antes.", card="PALERMO, 2002")
b("«Estaba constantemente ocupada por pastores, vacas y ovejas», dice.")
b("La casa está cerca de Mezzojuso, a unos cuarenta kilómetros de Palermo. El treinta y uno de octubre de mil novecientos noventa y cinco, allí debe reunirse con Provenzano un mafioso de Caltanissetta, Luigi Ilardo. Ilardo es informante del coronel Michele Riccio.", card="MEZZOJUSO, 1995")
b("Riccio avisa a sus superiores. Según él, no le dieron hombres ni medios. Nadie entra en la casa. En mayo de mil novecientos noventa y seis, días antes de entrar en el programa de protección, Ilardo es asesinado en Catania.")
b("El general Mario Mori y Obinu fueron juzgados por favorecer al prófugo, y absueltos en todas las instancias. Y Provenzano seguía escribiendo.", ideia=True)

# ───────────────────────── 6. LA CARTA ─────────────────────────
cap("6. La Carta")
b("La Carta. Campo de Palermo, cuatro de diciembre de dos mil dos. En una casa rural, los investigadores sacan de su escondite un frasco de vidrio.", card="SICILIA, 2002")
b("Dentro hay cartas escritas a máquina: la correspondencia de Provenzano con Antonino Giuffrè, jefe de la mafia de Caccamo. Giuffrè, detenido en abril y ya colaborador de la justicia, llevó a los investigadores hasta allí.")
b("En una de sus cartas a Giuffrè, el jefe pide algo muy concreto, con faltas de ortografía: «fíjate si alrededor de la finca pudieron poner una o más cámaras».")
b("El hombre al que nadie veía vivía pendiente de no ser visto. Y un año después tendrá que salir de Sicilia.")
b("Para eso necesitará algo más que papeles doblados: el nombre de otro hombre.", ideia=True)

# ───────────────────────── 7. EL PANADERO ─────────────────────────
cap("7. El Panadero")
b("El Panadero. Villabate, junto a Palermo, dos mil cinco. Gaspare Troia, panadero del pueblo, declara que nunca ha estado en Marsella.", card="VILLABATE, 2005")
b("Pero en dos mil tres, un hombre con su nombre, un documento falso y un formulario europeo de la autoridad sanitaria de Palermo pasó por clínicas de Marsella y fue operado de la próstata.")
b("Ese hombre era Bernardo Provenzano. El panadero le había prestado, sin saberlo o sin querer saberlo, la única cosa que el jefe no tenía: una vida a la vista.")
b("Según los investigadores, el hijo del panadero, Salvatore Troia, formaba parte de la red que protegía al prófugo. Lo detienen en enero de dos mil cinco, en una gran operación contra esa red, y los registros de teléfonos reconstruyen el viaje.")
b("Un año antes, al jefe le había llegado un papel de Trapani.", ideia=True)

# ───────────────────────── 8. LAS SILLAS ─────────────────────────
cap("8. Las Sillas")
b("Las Sillas. Sicilia, dos mil cuatro. Provenzano manda con papeles escritos a máquina, que pasan por varios hombres antes de llegar. En vez de nombres, números.", card="TRAPANI, 2004")
b("Uno lo escribe Matteo Messina Denaro, jefe de la mafia de Trapani, desde el oeste de la isla. Se disculpa: no puede cumplir un encargo.")
b("Explica por qué: están todos presos, «también los suplentes y los suplentes de los suplentes». Y añade: «Creo que al final arrestarán hasta las sillas, cuando hayan terminado con las personas».")
b("El Estado se estaba acercando. No al jefe, sino a los hombres que llevaban sus papeles.", ideia=True)
b(CTA_INSCRICAO, ideia=True)

# ───────────────────────── 9. LAS CUATRO PÁGINAS ─────────────────────────
cap("9. Las Cuatro Páginas")
b("Las Cuatro Páginas. Palermo, abril de dos mil seis. Entre los papeles que la policía se lleva de un escondite hay una carta de cuatro páginas de Matteo Messina Denaro, el de las sillas.", card="PALERMO, 2006")
b("También hay cartas de los Lo Piccolo, padre e hijo, los jefes de Palermo. Según el Giornale di Sicilia, para los investigadores aquello es una mina de información.")
b("El escondite es una casita de pastor en la Montagna dei Cavalli, en el campo de Corleone. La policía entró el once de abril, un día después de las elecciones generales.")
b("Dentro estaba él, con setenta y tres años. Bernardo Provenzano, a pocos kilómetros de casa.")
b("Los nombres de esas cartas son los que vendrán después.", ideia=True)

# ───────────────────────── 10. EL RELEVO ─────────────────────────
cap("10. El Relevo")
b("El Relevo. Giardinello, cerca de Palermo, cinco de noviembre de dos mil siete. Unos cuarenta policías rodean una casa y detienen a Salvatore Lo Piccolo y a su hijo Sandro.", card="GIARDINELLO, 2007")
b("Según la investigación, tras la caída de Provenzano, los Lo Piccolo intentaron rehacer su red de mensajeros. En la casa encuentran más papelitos.")
b("Los delata un antiguo cobrador de cuotas de extorsión, detenido en agosto, que empezó a hablar con los investigadores. El método de los papeles sobrevive. Sus carteros, no.")
b("El autor de la carta de las sillas tarda mucho más en caer. El dieciséis de enero de dos mil veintitrés, Messina Denaro es detenido en una clínica de Palermo, donde recibía quimioterapia con el nombre de un hombre real: Andrea Bonafede.", card="PALERMO, 2023")
b("Como Provenzano con el panadero de Villabate, usaba el nombre de un hombre real. Para entonces, el jefe de Corleone llevaba más de seis años muerto.")
b("Había pasado diez años en aislamiento. Murió en julio de dos mil dieciséis, en un hospital de Milán, a los ochenta y tres años.", ideia=True)

# ───────────────────────── 11. LA CONDENA ─────────────────────────
cap("11. La Condena")
b("La Condena. Palermo, julio de dos mil dieciséis. El arzobispo de la ciudad, Corrado Lorefice, habla del jefe muerto: «No podemos sino expresar una condena, pero el juicio corresponde a Dios».", card="PALERMO, 2016")
b("El cuestor, Guido Longo, ya había prohibido el funeral público. Explica que su decisión tiene que ver con la publicidad del acto, no con el sacramento.")
b("La alcaldesa de Corleone, sobre el entierro en el cementerio del pueblo, responde: «Esto no lo puedo impedir».")
b("Dos años después llega otra condena: el Tribunal Europeo de Derechos Humanos condena a Italia en un solo punto. La última renovación de su aislamiento no evaluó su estado mental.")
b("Sus cenizas, para entonces, ya estaban en Corleone.", ideia=True)

# ───────────────────────── CIERRE ─────────────────────────
cap("Cierre. El Cementerio")
b("El Cementerio. Corleone. En el cementerio municipal está la urna de Placido Rizzotto. En dos mil doce lo enterraron con funeral de Estado y con el presidente de la República.", card="CORLEONE, HOY")
b("En el mismo cementerio están las cenizas de Provenzano, sin funeral. Y desde noviembre de dos mil diecisiete, Totò Riina, enterrado sin ceremonia pública. Ahí también están Liggio y el doctor Navarra.")
b("A Rizzotto, Italia tardó sesenta y cuatro años en devolverle el nombre. Y a Provenzano, que vivió cuarenta y tres años para que nadie lo viera, lo enterraron así: sin público.", ideia=True)
b("Si quieres la historia entera de la Cosa Nostra, ese expediente también está en este canal.")
b("Y tú, ¿qué pesó más en esos cuarenta y tres años: el silencio de su pueblo o los errores del Estado? Déjalo en los comentarios.")

# ───────────────────────── STORYBOARD ─────────────────────────
SEM = ", no lettering anywhere, every sign blank"
NOFLAG = ", no flags"
FAR = ", seen from far away, no bodies, no blood"
ILEG = "the writing only as faint completely illegible blurred lines, no readable letters or numbers"
NOWARM = ", no warm amber glow"
NOUNI = ", plain dark clothes, no insignia, no badges, no emblems"

RIZZOTTO = "a thin Sicilian man of about thirty-four in 1948 resembling trade unionist Placido Rizzotto, dark wavy hair combed back, open-collar white shirt, worn dark jacket"
DALLA49 = "a young carabinieri captain of about twenty-nine in 1949 resembling Carlo Alberto dalla Chiesa, dark hair, thin dark moustache, dark tunic without insignia"
LIGGIO48 = "a young Sicilian man of about twenty-three in 1948 resembling Luciano Liggio, thick dark wavy hair, round face, heavy eyebrows, dark jacket, flat cap"
PROV15 = "a thin Sicilian peasant boy of fifteen in 1948, short dark hair, patched shirt and trousers, serious face"
PROV25 = "a thin young Sicilian man of about twenty-five in 1958, dark hair combed back, serious silent face, white shirt, dark trousers"
PROV30 = "a thin Sicilian man of about thirty in 1963, dark hair combed back, serious silent expression, dark suit and white shirt"
PROV73 = "a thin old man of seventy-three resembling Bernardo Provenzano in 2006, white hair, thin-rimmed glasses, grey stubble, dark wool sweater"
NAVARRA = "a heavy-set Sicilian doctor of about fifty-three in 1958 resembling Michele Navarra, round face, round glasses, thinning dark hair, dark suit"
RUSSO = "a young Sicilian doctor of about twenty-eight in 1958, neat dark hair, light summer suit"
RIINA93 = "a short stocky man of about sixty-two in 1993 resembling Totò Riina, round face, grey hair, dark jacket"
MCIANC = "a man of about forty-five in 2009 resembling Massimo Ciancimino, short dark hair, stubble, dark suit, open collar"
VCIANC = "an elderly Sicilian man of about seventy in 1993 resembling former Palermo mayor Vito Ciancimino, large tinted glasses, grey hair, dark suit"
OBINU = "a carabinieri colonel of about fifty in 2002, short grey hair, dark civilian suit and tie"
DIMATTEO = "a prosecutor of about forty in 2002, short dark hair, dark suit, reading glasses"
ILARDO = "a Sicilian man of about forty-four in 1995 resembling Luigi Ilardo, dark hair, moustache, dark leather jacket"
RICCIO = "a carabinieri colonel of about fifty in 1995, short dark hair, moustache, dark civilian suit"
GIUFFRE = "a stocky Sicilian man of about fifty-seven in 2002 resembling Antonino Giuffrè, grey hair, heavy face, dark country jacket"
OLDPAT = "an old Sicilian man of about seventy in 2003, grey hair, thin face, hospital gown, nobody recognizable"
TROIA = "an old Sicilian baker of about seventy-two, grey hair, white baker's apron, flour on his hands"
MMD04 = "a man of about forty-two in 2004 resembling Matteo Messina Denaro, dark hair, aviator sunglasses, elegant dark jacket"
MMD23 = "a man of about sixty in 2023 resembling Matteo Messina Denaro, grey hair, tinted glasses, brown sheepskin coat, white cap"
PASTOIA = "a heavy man of about sixty-five in 2005, grey hair, glasses, dark coat"
MANDALA = "a man of about forty in 2005, dark hair, short beard, dark jacket"
LOPIC = "a man of about sixty-five in 2007 resembling Salvatore Lo Piccolo, grey hair, glasses, dark sweater"
SANDRO = "a man of about thirty-two in 2007, short dark hair, beard, dark jacket"
POLICE06 = "Italian plainclothes police officers in dark jackets and balaclavas"

SB = [
 # ── HOOK
 # N001 Corleone 1948; Rizzotto desaparece una noche
 ["corleone_1948|The Sicilian hill town of Corleone in 1948 seen from a distance at dusk, stone houses climbing a rocky hill, a church bell tower, bare fields around" + SEM,
  f"rizzotto_night|{RIZZOTTO} walking away alone down a narrow stone alley of a Sicilian village at night, seen from behind, a single street lamp" + SEM + "@@PLACIDO RIZZOTTO"],
 # N002 2012: ADN del padre identifica los restos
 ["dna_lab|A forensic laboratory in 2012, gloved hands holding a small test tube with a numbered label in front of a bone fragment on a steel tray, cold white light" + NOWARM + ", the label blank",
  "rocca_busambra|The massive limestone ridge of Rocca Busambra in Sicily under a grey sky, a dark crack in the rock face, dry grass, no people"],
 # N003 En ese pueblo, la mafia sabía hacer desaparecer a la gente; 1963, un joven se hizo desaparecer
 ["empty_chair_kitchen|An empty wooden chair at a poor Sicilian kitchen table in 1948, a plate and a glass waiting, an open door to the dark night" + NOWARM,
  "corleone_alley_women|Two Sicilian women in black shawls watching from a doorway in a stone alley of Corleone, faces half in shadow" + SEM,
  f"prov30_fading|{PROV30} standing in a dusty country road at sunset, his figure dissolving into ink wash and blank paper at the edges",
  "empty_road_1963|An empty country road winding through bare Sicilian hills in 1963, nobody on it, a low sun"],
 # N004 43 años después, a pocos km de casa
 ["shack_hills_2006|A small stone shepherd's hut alone on a bare green hillside near Corleone in spring 2006, seen from far away, sheep grazing, Corleone visible in the distance" + SEM,
  "corleone_2006_far|The town of Corleone in 2006 seen across green spring fields from a hillside, a few kilometres away" + SEM],
 # N005 TODA la historia de Bernardo Provenzano
 ["dossier_cover|A buff cardboard case folder closed on a dark desk under a desk lamp, a red wax seal, a typewriter beside it" + SEM + NOWARM,
  "sicily_map|A flat scan of a plain antique map of the island of Sicily alone in the center of a plain sea, no other land, no names, no pins, no table, no frame",
  "pizzini_pile|A small pile of tiny white paper notes folded into very small squares and sealed with clear adhesive tape, on a rough wooden table, close-up, no readable writing"],

 # ── 1. EL INFORME
 # N006 dalla Chiesa envía su informe, finales de 1949
 [f"dalla_desk|{DALLA49} typing a report at a heavy desk in a bare carabinieri barracks office in 1949, a window with shutters, " + ILEG + "@@CAP. DALLA CHIESA",
  "report_1949|Close-up of typewritten report pages in a buff folder on a 1949 office desk, an ink stamp, " + ILEG,
  "carabinieri_barracks_1949|The small carabinieri barracks of Corleone in 1949, a stone building with shutters, a bicycle against the wall" + SEM + NOFLAG,
  "palermo_court_1949|The neoclassical palace of justice in Palermo in 1949 seen from the street, stone steps, a few men in hats" + SEM + NOFLAG],
 # N007 dos detenidos confesaron; Liggio lo mató y lo arrojó a una grieta de la Rocca Busambra
 ["two_detainees|Two Sicilian peasant men in worn jackets sitting on a bench in a bare 1949 police room, heads down, a guard's shadow on the wall" + NOUNI,
  f"liggio48|{LIGGIO48} standing at the corner of a stone street in Corleone, looking sideways with a hard stare" + SEM + "@@LUCIANO LIGGIO",
  "busambra_crack|A deep dark vertical crack in pale limestone rock on Rocca Busambra, seen from above, dry thorn bushes, nothing inside visible",
  "busambra_far|The long grey ridge of Rocca Busambra seen from very far away across empty Sicilian wheat fields, clouds",
  "criscione_collura|Two Sicilian peasant men of about thirty in 1949 in worn jackets and flat caps, seen in profile under a single bulb in a bare room, heads bowed" + NOUNI,
  "night_mule_track|A mule track climbing a rocky Sicilian mountain at night under a pale moon, nobody visible" + FAR],
 # N008 juicio, se retractan, absueltos; huesos en 2009
 ["court_1950|A crowded 1950 Sicilian courtroom, two defendants behind a wooden rail, a judge at a high bench, men in hats in the public benches" + SEM + NOUNI,
  "speleo_2009|Firefighters with helmets and ropes lowering into a crack in a limestone mountain in 2009, seen from above, cold daylight" + NOUNI,
  "bones_box|A small plain wooden evidence box closed on a laboratory table, cold light, nothing visible inside" + NOWARM],
 # N009 traslado de urgencia en 1950; 32 años después asesinado como general
 ["transfer_order|A single typewritten sheet on a desk beside a captain's cap and a packed leather suitcase, 1950, " + ILEG,
  "train_1950|A steam train leaving a small Sicilian station in 1950, steam and smoke, an empty platform" + SEM,
  "palermo_1982_night|A street in Palermo at night in 1982 seen from far away, a small car stopped under street lamps, police lights in the distance" + FAR + SEM,
  "dalla_portrait_old|A black-and-white style ink portrait of an Italian general of about sixty-one with a grey moustache, dark suit, resembling Carlo Alberto dalla Chiesa, calm stern face"],
 # N010 un chico de quince años, hijo de campesinos: Bernardo Provenzano
 [f"prov15_field|{PROV15} working with a hoe in a dry wheat field outside Corleone, his father bent beside him, hot light" + "@@BERNARDO PROVENZANO",
  "peasant_house|A poor two-room peasant house of stone in Corleone in 1948, earthen floor, a donkey tied outside" + SEM,
  "corleone_square_1948|The main square of Corleone in 1948, men in flat caps standing in groups, a church facade" + SEM],
 # N011 entre los hombres armados de Liggio; el jefe del pueblo es el médico
 [f"liggio_men|{LIGGIO48} with three young men in flat caps walking on a country road, hunting rifles over their shoulders, seen from behind",
  f"prov25_shadow|{PROV25} standing in the shade of a farm wall holding a shotgun pointed down, watchful",
  "doctor_bag|A doctor's leather bag and a stethoscope on a wooden desk in a 1950s country hospital office, a window onto the hills",
  "hospital_corleone|A small old hospital building of pale stone in Corleone in the 1950s, iron balcony, a few people waiting at the door" + SEM],

 # ── 2. EL MÉDICO
 # N012 Navarra dirige el hospital y la mafia de Corleone
 [f"navarra_ward|{NAVARRA} in a white doctor's coat walking through a hospital ward with iron beds, nurses stepping aside" + "@@MICHELE NAVARRA",
  f"navarra_office|{NAVARRA} sitting behind a desk receiving a peasant who holds his cap in both hands, respectful",
  "men_waiting_doctor|Sicilian men in hats waiting in a hospital corridor in the 1950s, not patients, watching the door" + SEM,
  "corleone_1958|Corleone in 1958 seen from the road below, the rock of the castle above the houses, summer haze" + SEM],
 # N013 Liggio quiere mandar; junio 1958 intentan matarlo y fallan
 [f"liggio_cigar|A Sicilian man of about thirty-three in 1958 resembling Luciano Liggio, thick dark hair, round face, smoking a cigar, leaning on a farm gate, arrogant look",
  "ambush_farm|A stone farmhouse in the Sicilian countryside at dawn, bullet marks on the wall, an overturned bucket, nobody" + FAR,
  "liggio_horse|A man in a flat cap riding a mule along a dry hillside track near Corleone in 1958, a rifle across the saddle, seen from far away",
  "farm_wall_bullets|Close-up of a rough farm wall with fresh bullet holes and chipped plaster, morning light"],
 # N014 2 de agosto: Navarra y el joven médico Russo, acribillados en la carretera
 [f"navarra_car|{NAVARRA} in the passenger seat of a black 1950s Fiat 1100 on a Sicilian country road, {RUSSO} at the wheel, summer afternoon",
  f"russo_portrait|{RUSSO} smiling slightly, sitting at the wheel of a car, open window" + "@@GIOVANNI RUSSO",
  "ss118_road|A narrow Sicilian country road winding between dry hills in August 1958, heat haze, nobody",
  "car_ravine|A black 1950s car fallen in a dry ravine below a country road, seen from far away from the road above, nobody visible" + FAR,
  "hats_road|Two straw hats lying on the dusty edge of a country road, long afternoon shadows"],
 # N015 Provenzano entre los armados de Liggio; guerra de cinco años
 [f"prov25_portrait|{PROV25} looking straight ahead, half of his face in shadow, a rifle strap on his shoulder",
  "corleone_shutters|A street of Corleone at noon with every shutter closed, empty, a black cat crossing" + SEM,
  "funeral_1959|A small funeral procession of women in black walking up a stone street in Corleone in 1959, seen from far away" + SEM,
  "newspaper_stack|A stack of 1960 Sicilian newspapers tied with string on a kiosk counter, only photographs visible, no headlines, " + ILEG],
 # N016 esa guerra terminará en un tribunal, lejos de Corleone
 ["file_cabinet|Rows of grey metal filing cabinets in a 1960s police archive, one drawer open with buff folders" + SEM,
  "train_south|A 1960s Italian train crossing a dry southern landscape far from Sicily, seen from far away" + FAR],

 # ── 3. LA SENTENCIA
 # N017 Bari, 10/06/1969: la guerra de Corleone juzgada lejos de Sicilia
 ["bari_court_1969|The large stone courthouse of Bari in 1969 seen from the street, carabinieri vans parked in front" + SEM + NOFLAG,
  "italy_map|A flat scan of a plain map of southern Italy showing Sicily and the heel of the Italian boot with Apulia, no names, no pins, no table, no frame",
  "cage_1969|A long metal cage for defendants in a 1969 Italian courtroom, dozens of men in suits inside, lawyers in black robes in front" + SEM,
  "bari_seafront|The seafront of Bari in 1969, a wide promenade with street lamps along the Adriatic, a few people walking" + SEM],
 # N018 Liggio y decenas de acusados absueltos
 ["verdict_1969|A judge in a black robe reading a sentence at a high bench in a 1969 Italian courtroom, the public standing" + SEM,
  "liggio_1969|A Sicilian man of about forty-four in 1969 resembling Luciano Liggio, thick dark hair, round face, glasses, smiling behind the bars of a courtroom cage, cigar" + "@@LUCIANO LIGGIO",
  "relatives_hug|Sicilian relatives in black embracing on the courthouse steps in Bari in 1969, seen from far away" + SEM],
 # N019 falta Provenzano, prófugo desde la orden de 1963
 ["empty_seat_cage|One empty place on the bench inside the defendants' cage of an empty 1969 courtroom, afternoon light",
  "warrant_1963|A typewritten arrest warrant on official paper lying on a desk in 1963, a fountain pen beside it, " + ILEG,
  f"prov30_mugshot|Police identification photo of {PROV30}, front view, plain wall behind him" + "@@BERNARDO PROVENZANO",
  "bagarella_mugshot|Police identification photo of a young Sicilian man of about twenty-seven in 1963 with dark curly hair and a hard face, front view, plain wall" + "@@CALOGERO BAGARELLA"],
 # N020 Liggio sale libre; meses después desaparece antes de la apelación
 ["liggio_free|A Sicilian man of about forty-four in 1969 resembling Luciano Liggio walking out of a courthouse door into sunlight, lawyers around him, seen from far away" + SEM,
  "empty_flat_rome|An empty rented apartment in Rome in 1970, an unmade bed, an open wardrobe with empty hangers",
  "carabinieri_door|Carabinieri in 1960s dark uniforms without insignia knocking on a wooden door in a city stairwell" + SEM],
 # N021 más de veinte años: el ruido lo hará Totò Riina
 ["riina_young|Police identification photo of a short stocky Sicilian man of about thirty-nine in 1969 resembling Totò Riina, round face, dark hair, front view" + "@@TOTÒ RIINA",
  "palermo_1970s|Palermo in the 1970s seen from Monte Pellegrino, the dense city and the port, haze" + SEM,
  "hills_dawn|Bare Sicilian hills at dawn with a single figure very small walking away along a ridge" + FAR],

 # ── 4. EL MAPA
 # N022 2009: Massimo Ciancimino cuenta a los fiscales una historia
 [f"mciancimino|{MCIANC} sitting before prosecutors at a long table in a modern office in 2009, papers in front of him" + "@@MASSIMO CIANCIMINO",
  f"vciancimino|{VCIANC} sitting in an armchair in a dim apartment, a folded newspaper on his knee" + "@@VITO CIANCIMINO",
  "palermo_city_hall|Palazzo delle Aquile, the city hall of Palermo, seen from the square at dusk" + SEM + NOFLAG],
 # N023 15/01/1993 Riina detenido; condenado por la guerra y los atentados
 ["palermo_1993|A residential street of Palermo in January 1993 with modern apartment blocks and palm trees, grey morning" + SEM,
  f"riina_arrest|{RIINA93} being pulled out of a small car by plainclothes carabinieri in dark jackets on a Palermo street, seen from far away" + SEM,
  "capaci_far|A motorway near Palermo in 1992 seen from a hill very far away, a section of road torn open, smoke rising" + FAR + SEM,
  f"riina_cage|{RIINA93} standing in a courtroom cage in the 1990s, hands on the bars, expressionless" + "@@TOTÒ RIINA"],
 # N024 el mapa con un círculo
 ["palermo_map_circle|A folded paper street map of Palermo opened on a table, one district circled by hand in ink, no names, no readable words, close-up",
  "map_hands|Two old hands passing a folded paper map across a table in a dim room, faces not visible",
  "villa_gate|The closed iron gate of a walled villa in a Palermo suburb, palm trees behind the wall" + SEM],
 # N025 su versión; los carabineros la niegan; nunca probada
 ["carabinieri_denial|Two carabinieri officers in dark civilian suits giving testimony at a courtroom witness stand in the 2010s" + SEM,
  "trattativa_court|A large modern bunker courtroom in Palermo in the 2010s, judges in robes, lawyers, cages empty, fluorescent light" + SEM,
  "faceless_photo|An identification photo pinned to a police board with the face area left as blank white paper, close-up, " + ILEG],
 # N026 manda un hombre que casi nadie ha visto en 30 años; 1995 alguien está a punto de verlo
 ["empty_chair_head|An empty chair at the head of a long table in a bare Sicilian farmhouse room, other chairs pushed back",
  "countryside_1995|Rolling Sicilian countryside in autumn 1995, a lonely stone farmhouse at the end of a dirt road" + SEM,
  "binoculars_view|A view through binoculars of a distant stone farmhouse on a hillside, the round binocular frame dark around it"],

 # ── 5. EL ESTABLO
 # N028 Palermo 2002: Obinu ante el fiscal Di Matteo
 [f"obinu_testimony|{OBINU} sitting across a desk from {DIMATTEO} in a prosecutor's office in Palermo in 2002, a recorder on the desk" + "@@CNEL. MAURO OBINU",
  "palermo_courthouse_2002|The modern palace of justice of Palermo in 2002, a police car at the entrance" + SEM + NOFLAG,
  "minutes_page|A typed transcript of an interrogation lying on a desk, a pen, " + ILEG],
 # N029 «pastores, vacas y ovejas»
 ["farm_cows_sheep|A stone farmhouse near Mezzojuso surrounded by cows and sheep and two shepherds in caps, green autumn hills" + SEM],
 # N030 Mezzojuso, 31/10/1995; Ilardo, informante de Riccio
 ["mezzojuso_far|The village of Mezzojuso in Sicily seen from far away in autumn, houses on a slope, fields around" + SEM,
  f"ilardo|{ILARDO} driving a car on a country road, looking at the road ahead, autumn" + "@@LUIGI ILARDO",
  f"riccio|{RICCIO} talking on a landline phone in a small office at night, a notebook open" + "@@CNEL. MICHELE RICCIO",
  "farmhouse_road_1995|A dirt road leading to an isolated stone farmhouse among olive trees in October 1995, a parked car near the door, seen from far away"],
 # N031 Riccio avisa; nadie entra; Ilardo asesinado en Catania mayo 1996
 ["phone_desk_1995|A telephone and an ashtray full of cigarette ends on an office desk at night in 1995, a closed window",
  "farmhouse_dusk|The same isolated stone farmhouse among olive trees at dusk, door closed, nobody around",
  "catania_night|A street in Catania at night in 1996 seen from far away, a parked car with an open door, police lights" + FAR + SEM],
 # N032 Mori y Obinu juzgados; absueltos 2013, 2016; Casación 2017; Provenzano seguía escribiendo
 ["mori_court|An elderly retired Italian general of about seventy-four in 2013 resembling Mario Mori, grey hair, dark suit, listening in a courtroom",
  "verdict_reading_2013|A judge reading a verdict in a modern Palermo courtroom in 2013, lawyers standing" + SEM,
  "typewriter_hands_1995|Old hands typing on a portable typewriter in a dim stone room, a small window" + NOWARM],

 # ── 6. LA CARTA
 # N032 04/12/2002: un frasco de vidrio escondido en una casa rural
 ["farmhouse_palermo|An abandoned stone farmhouse in the countryside near Palermo on a grey December day, investigators' cars parked outside" + SEM,
  "glass_jar|A glass jar with rolled typed letters inside, half hidden behind loose stones in the wall of a rural farmhouse, a gloved hand reaching for it, close-up, no readable writing",
  "jar_table|The glass jar opened on a table, rolled papers taken out, evidence tags, " + ILEG],
 # N033 cartas a máquina: correspondencia con Giuffrè, colaborador
 ["typed_letter|A short typewritten letter on cheap paper, folded in four, lying on a table, " + ILEG,
  f"giuffre_arrest|{GIUFFRE} sitting between two investigators in a plain office, hands folded on the table" + "@@ANTONINO GIUFFRÈ",
  "caccamo|The hill town of Caccamo in Sicily with its castle on a rock, seen from far away" + SEM,
  "investigators_jar|Two investigators in plain clothes walking toward a rural farmhouse led by a heavy grey-haired man, seen from behind" + SEM],
 # N034 «fíjate si alrededor de la finca pudieron poner una o más cámaras»
 ["farm_camera|A small surveillance camera hidden on a pole among trees, pointed at a country estate with a farmhouse, seen from behind the camera",
  "letter_closeup|A separate typed letter, not from the jar. Extreme close-up of typewritten lines on paper with crossed-out letters and typing errors, " + ILEG],
 # N035 vivía pendiente de no ser visto; un año después saldrá de Sicilia
 ["window_shutter|An old man's hand pushing a wooden shutter barely open in a stone room, looking out at bare hills, face not visible",
  f"giuffre_talks|{GIUFFRE} talking to investigators at a table with a tape recorder, plain room",
  "blank_id_form|A blank paper identity card form on a wooden table, an empty photo box and empty lines, a pen beside it, close-up"],
 # N036 necesitará el nombre de otro hombre
 ["ferry_messina|A car ferry crossing the Strait of Messina in 2003 seen from far away, the Calabrian coast behind" + SEM + NOFLAG,
  "highway_france|A car driving on a motorway along the French Mediterranean coast in summer 2003, seen from above" + SEM],

 # ── 7. EL PANADERO
 # N037 Villabate 2005: Gaspare Troia declara que nunca estuvo en Marsella
 [f"troia_baker|{TROIA} standing at the oven of a small bakery in Villabate, loaves of bread on wooden shelves" + SEM + "@@GASPARE TROIA",
  "villabate|The town of Villabate near Palermo in 2005, plain apartment buildings and a busy street" + SEM,
  f"troia_statement|{TROIA} without apron, in a cardigan, sitting in front of an investigator's desk, hands on his knees, puzzled"],
 # N038 2003: alguien con su nombre, documento falso y formulario europeo, operado en Marsella
 ["fake_id|A worn Italian paper identity card lying open on a table, the photo and all text blurred and illegible, a rubber stamp beside it, close-up",
  "e111_form|A European health insurance form on a counter with an official round stamp, a pen beside it, close-up, " + ILEG,
  "marseille_clinic|A modern private clinic building near Marseille in 2003, palm trees, the sea in the distance" + SEM + NOFLAG,
  "operating_room|An operating room in a French clinic in 2003, surgeons in green gowns and masks around a table, bright lights, no blood"],
 # N039 era Provenzano; una vida a la vista
 [f"old_patient_window|{OLDPAT} standing at a clinic window looking at the sea, seen from behind",
  f"troia_bread|{TROIA} handing a loaf of bread across the counter of his bakery to a customer, calm",
  "two_shadows|Two old men's shadows side by side on a sunny white wall, one bent, one straight"],
 # N040 el hijo Salvatore en la red; detenido en enero de 2005; registros de teléfonos
 ["raid_2005|Italian police cars with flashing lights in a Palermo street before dawn in January 2005, officers entering a building" + SEM,
  "son_car|A man of about forty driving a car at night, seen from the back seat, face not visible, motorway lights" + SEM,
  "phone_records|Printed phone records with columns highlighted in yellow marker, close-up, " + ILEG,
  "france_map|A flat scan of a plain map showing Sicily, the Tyrrhenian Sea and the south coast of France, no names, no pins, no table, no frame"],
 # N041 un año antes, un papel de Trapani
 ["folded_note_hand|A hand holding a tiny folded paper note sealed with clear tape between two fingers, close-up",
  "trapani_far|The city of Trapani at the western tip of Sicily seen from far away at dusk, salt pans and windmills in front" + SEM],

 # ── 8. LAS SILLAS
 # N043 pizzini: doblados, cinta adhesiva, de mano en mano, números
 ["typing_note|Old hands typing a short note on a portable typewriter on a kitchen table, close-up, no readable writing",
  "hand_to_hand|Two hands passing a tiny folded paper note in a crowded Sicilian market, close-up, faces not visible",
  "numbers_note|A small paper note covered in typed rows of numbers, close-up, the numbers only as blurred illegible marks"],
 # N044 Messina Denaro, jefe de la mafia de Trapani, se disculpa
 [f"mmd04|{MMD04} sitting at a table in a dim room writing on a sheet of paper, a pistol-free tidy desk, lamp" + "@@MATTEO MESSINA DENARO",
  "castelvetrano|The town of Castelvetrano in the Trapani province seen from far away among olive groves, white houses" + SEM],
 # N045 «están todos presos… arrestarán hasta las sillas»
 ["empty_chairs_room|A row of empty wooden chairs against a bare wall in an abandoned room, cold light from a window" + NOWARM,
  "prison_corridor|A long corridor of an Italian prison with closed cell doors, a guard far away" + SEM,
  "chair_spotlight|A single empty wooden chair in the middle of an empty room under a hanging bulb"],
 # N046 el Estado se acercaba a los hombres que llevaban sus papeles
 ["courier_moped|A man on an old moped riding on a dusty country road in Sicily, a small bag on his back, seen from far away",
  "surveillance_van|The inside of a police surveillance van at night, headphones, screens showing a country road, an officer's back" + SEM],
 # N047 CTA inscripción: reuso calmo del expediente
 ["trapani_far#médio-esq", "castelvetrano#médio-dir"],

 # ── 9. LAS CUATRO PÁGINAS
 # N047 abril 2006: carta de cuatro páginas de Messina Denaro entre los papeles del escondite
 ["four_pages|Four handwritten pages unfolded side by side on a police evidence table under a lamp, close-up, " + ILEG,
  "evidence_boxes|Police officers carrying sealed cardboard evidence boxes out of a stone hut into a van" + SEM,
  "mmd_letter_hand|A hand in a latex glove lifting one page of a long letter from an evidence bag, " + ILEG],
 # N048 cartas de los Lo Piccolo; una mina de información
 ["letters_spread|Dozens of small folded letters and notes spread out and numbered with evidence tags on a long table in a police office at night, " + ILEG,
  "investigators_night|Investigators in shirtsleeves reading papers around a table late at night in an old police office, paper cups, desk lamps" + SEM + NOWARM,
  "newspaper_2006|A folded Sicilian newspaper of April 2006 on a desk, only a photograph of a hillside visible, no headline, " + ILEG],
 # N049 casita de pastor en la Montagna dei Cavalli; la policía entra el 11/04, tras las elecciones
 ["montagna_cavalli|Montagna dei Cavalli near Corleone in April 2006, green slopes, a small stone farmhouse with a shed, sheep, seen from far away" + SEM,
  "election_posters|A Sicilian town wall covered with torn election posters in April 2006, only faces and colours visible, no readable text",
  f"police_run|{POLICE06} running across a green field toward a small stone farmhouse" + SEM],
 # N050 dentro estaba él, con 73 años, a pocos kilómetros de casa
 [f"prov73_table|{PROV73} sitting calmly at a small table in a bare stone room, hands on the table, looking up" + "@@BERNARDO PROVENZANO",
  f"prov73_led|{PROV73} being led out of the stone hut between {POLICE06}, calm, seen from far away" + SEM,
  "corleone_from_hut|The town of Corleone seen in the distance from the doorway of a stone hut on a hillside, spring fields between"],
 # N051 los nombres de esas cartas son los que vendrán después
 ["names_numbers|A typed list of numbers and initials on a small paper note, close-up, the marks only as blurred illegible shapes",
  "palermo_night_2006|Palermo at night in 2006 seen from the hills, the lights of the city and the dark sea" + SEM],

 # ── 10. EL RELEVO
 # N058 Giardinello, 05/11/2007: detienen a Salvatore y Sandro Lo Piccolo
 ["giardinello|A villa among olive trees near Giardinello, Sicily, surrounded by police cars at dusk in November 2007, seen from far away" + SEM,
  f"lopiccolo|{LOPIC} being led out of a villa by police officers in dark jackets" + "@@SALVATORE LO PICCOLO",
  f"sandro|{SANDRO} handcuffed between two police officers, looking down" + "@@SANDRO LO PICCOLO"],
 # N059 intentaron rehacer su red de mensajeros; más papelitos
 ["notes_drawer|A drawer opened by a gloved hand, full of small folded paper notes, close-up, no readable writing",
  "palermo_trapani_road|A motorway along the north coast of Sicily between Palermo and Trapani, seen from above, sea on one side" + SEM],
 # N060 los delata un antiguo cobrador de extorsiones, detenido en agosto
 ["informant_room|A man of about forty in a hoodie seen from behind sitting in a bare interrogation room facing two investigators" + SEM,
  "shop_shutter|A small shopkeeper in Palermo pulling up the metal shutter of his shop at morning, worried look" + SEM],
 # N061 Messina Denaro detenido en 2023 en una clínica, como Andrea Bonafede
 ["maddalena_clinic|A modern private clinic building in Palermo on a January morning in 2023, carabinieri cars outside" + SEM,
  f"mmd23|{MMD23} walking between two carabinieri in dark jackets and balaclavas outside a clinic" + "@@MATTEO MESSINA DENARO",
  "id_card_2023|An Italian identity card lying on a clinic waiting room chair, the photo and text blurred and illegible, close-up",
  "clinic_waiting|A clinic waiting room in 2023 with plastic chairs and a few patients, one empty chair" + SEM],
 # N062 como Provenzano en Marsella; el jefe de Corleone llevaba más de seis años muerto
 ["two_forms|Two identity documents side by side on a table, one old and yellowed, one new, both photos and texts blurred and illegible, close-up",
  "corleone_2023|Corleone in 2023 seen from the hills at sunset, quiet streets" + SEM],
 # Había pasado diez años en aislamiento; muere en Milán en 2016
 ["cell_41bis|A small bare prison cell with a single bed, a steel toilet and a barred high window, an old man sitting with his back to the camera",
  "glass_visit|A prison visiting room divided by thick glass, an old man on one side, an empty chair and an intercom phone on the other" + SEM,
  "milan_hospital|The San Paolo hospital in Milan seen from the street on a summer day, a large modern building" + SEM],

 # ── 11. LA CONDENA
 # julio 2016: el arzobispo Lorefice
 ["palermo_cathedral|The cathedral of Palermo seen from the square on a summer day" + SEM + NOFLAG,
  "lorefice|An Italian archbishop of about fifty-four in 2016 resembling Corrado Lorefice, short grey hair, glasses, simple black clerical clothes, speaking calmly to reporters" + "@@ARZOBISPO CORRADO LOREFICE",
  "church_empty|The empty nave of a Sicilian church with rows of empty pews, candles unlit"],
 # el cuestor Guido Longo ya había prohibido el funeral público
 ["questura_palermo|The police headquarters building in Palermo seen from the street, police cars parked in front" + SEM + NOFLAG,
  "veto_decree|A typed official order on plain paper with a round stamp lying on a desk, close-up, " + ILEG,
  "longo|An Italian police chief of about sixty in 2016, grey hair, glasses, dark suit, sitting at a desk in an office" + "@@CUESTOR GUIDO LONGO"],
 # la alcaldesa: «Esto no lo puedo impedir»
 ["corleone_town_hall|The town hall of Corleone on a summer day, a stone facade on a small square" + SEM + NOFLAG,
  "savona|A Sicilian woman of about fifty in 2016 with dark hair and glasses, dark jacket, standing at the window of a town hall office" + "@@LEA SAVONA, ALCALDESA",
  "corleone_cemetery_gate|The iron gate of the cemetery of Corleone in summer, cypress trees behind the wall" + SEM],
 # 2018: otra condena, el TEDH contra Italia en un solo punto
 ["echr_building|The Human Rights Building of the European Court of Human Rights in Strasbourg, two round towers of glass and steel by the river, autumn" + SEM + NOFLAG,
  "echr_hall|The main courtroom of the European Court of Human Rights with judges in black robes at a curved bench, blue seats" + SEM,
  "renewal_decree|A typed ministerial decree on a desk with an official round stamp and a signature line, close-up, " + ILEG],
 # cenizas ya en Corleone
 ["urn_car|A small plain urn on the back seat of a dark car driving on a country road toward Corleone" + SEM],

 # ── CIERRE
 # N068 cementerio de Corleone: urna de Rizzotto, funeral de Estado 2012 con el presidente
 ["corleone_cemetery|The municipal cemetery of Corleone with white marble family chapels and cypress trees, the town on the hill behind, overcast" + SEM,
  "state_funeral_2012|A state funeral in the main church of Corleone in May 2012, a coffin draped in a plain cloth, carabinieri honour guard in dress uniform without insignia, a crowd" + SEM + NOFLAG,
  "rizzotto_niche|A cemetery niche with fresh flowers and a small framed black-and-white photo of a young man with wavy dark hair, the inscription illegible" + SEM],
 # N069 cenizas de Provenzano sin funeral; Riina sin ceremonia; Liggio y Navarra
 ["family_tomb|A closed family tomb of grey marble in a Sicilian cemetery, no flowers, the inscription illegible" + SEM,
  "service_gate|A side service gate of a cemetery at dawn, a hearse entering, nobody else" + SEM,
  "cypress_row|A row of cypress trees between marble tombs in the cemetery of Corleone, long shadows" + SEM],
 # N070 aforismo: 64 años para devolverle el nombre; enterrado sin público
 ["rizzotto_niche#detalhe-centro",
  "empty_cemetery_path|An empty gravel path in a cemetery leading to a closed tomb, nobody, grey sky",
  "prov30_fading#detalhe-alto"],
 # N071 la historia entera de la Cosa Nostra en este canal
 ["sicily_map#detalhe-centro", "dossier_cover#médio-dir"],
 # N072 pregunta final
 ["shack_hills_2006#aberto", "corleone_1948#detalhe-baixo", "corleone_2006_far#médio-esq"],
]

_NOTXT = ", no lettering, no text, no letters, no numbers, no hex codes"
THUMBS = [
    {"id": "thumb-A", "prompt": "Ink graphic novel illustration, top-down close-up of a small pile of twelve to fifteen tiny white paper notes folded into very small squares and sealed with clear adhesive tape, two or three of them half-unfolded showing faint unreadable typewritten lines, scattered on the flag of Sicily spread on a table: diagonal red and yellow halves with the trinacria emblem (Medusa head with three bent legs and wheat ears) large in the upper right, at least one third of the frame height, partially covered by one note; the lower left area dark red and empty for text, no people, no warm amber glow" + _NOTXT},
    {"id": "thumb-C", "prompt": "Graphic novel ink and pencil portrait on a flat dark slate-blue background, a thin Sicilian man about 30 years old with dark hair combed back, almost frontal, looking straight at the viewer with a serious silent expression, eyes eyebrows and forehead sharply drawn, everything from the nose down erased with a rubber eraser into blank white paper with irregular rubbed edges, smudged graphite edges and eraser crumbs at the bottom, clearly erased, not a mask, not a cloth, the white erased area is the brightest part of the image; the face fills most of the height on the right side, the left third plain slate background left empty; nobody else, no background scenery, no hat, no warm amber glow" + _NOTXT},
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
