#!/usr/bin/env python3
"""Fonte única do dossie-es 025 (Sindona, Calvi y el banco del Vaticano: el dinero de la mafia siciliana): roteiro + planos.
Gera SCRIPT.md, blocos.json, cenas.json, STORYBOARD.md e storyboard.json.
Uso: python3 roteiro.py (na pasta do vídeo). Geração copiada do 024-outfit-chicago.

Embalagem aprovada no crivo r3 (08/12/2026, EMBALAGEM.md/CRIVO.md, 3/3):
  A/T1 "MAFIA SICILIANA: los dos banqueros que llevaron su dinero al Vaticano" + cofre com o brasão do Vaticano e coppola, "MAFIA SICILIANA" (objeto-simbolo)
  B/T2 "Cómo la mafia siciliana escondió su dinero en el banco del Papa" + ação ao portador com brasão chapado, "MAFIA SICILIANA" manuscrito (documento-evidencia)
  C/T3 "La Mafia Siciliana Escondió al Banquero del Papa | Expedientes del Banco Vaticano" + mafioso de coppola à porta em Palermo, banqueiro com pasta (cena-acao)
Ângulo (ANGULO.md + crivo de ângulo): o dinheiro da mafia siciliana no banco do Vaticano contado por papéis datados (revista, cheque,
decreto de Somoza, ações ao portador, malas, heroína do JFK, banco de Lima, envelope, maleta, resgate, testemunho), com o núcleo latino-americano.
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
b("El vendedor es el papa Pablo Sexto. Vende la mayor parte de las acciones del Vaticano en la Sociedad General Inmobiliaria, un gigante italiano de la construcción y los bienes raíces. El comprador es un abogado siciliano: Michele Sindona.")
b("Cuarenta y un años después, un tribunal de Roma escribirá que la mafia siciliana usaba el banco del Vaticano para lavar dinero en masa.")
b("Según el diario Il Post, en sus empresas Sindona invierte dinero de John Gambino, de una familia mafiosa de Nueva York. A través de él llega también el de jefes de Palermo, como Stefano Bontate y Salvatore Inzerillo.")
b("Ese dinero no se queda quieto. Tres años después deja su primer rastro en papel: un cheque.", ideia=True)

# ───────────────────────── 2. EL CHEQUE ─────────────────────────
cap("2. El Cheque")
b("El Cheque. Zúrich, once de diciembre de mil novecientos setenta y dos. A una cuenta suiza llamada Ehrenkreuz llegan tres millones doscientos setenta y ocho mil dólares.", card="ZÚRICH, 1972")
b("El dueño de la cuenta es Roberto Calvi, director general del Banco Ambrosiano de Milán. Según un tribunal de Milán, es su mitad de una venta inflada que armó con Sindona: una empresa de Luxemburgo, Zitropo, vendida cuatro mil millones de liras por encima de su valor.")
b("Un año antes, Sindona había llevado a Calvi con el obispo estadounidense Paul Marcinkus, que dirigía el banco del Vaticano, el Instituto para las Obras de Religión, conocido como IOR.")
b("Un cheque deja rastro. Así que Calvi busca países donde los bancos no hacen preguntas.", ideia=True)

# ───────────────────────── 3. EL DECRETO ─────────────────────────
cap("3. El Decreto")
b("El Decreto. Managua, doce de marzo de mil novecientos setenta y siete. El gobierno de Anastasio Somoza firma el decreto seiscientos dieciséis: autoriza bancos que solo operan con extranjeros.", card="MANAGUA, 1977")
b("Con ese decreto nace en Nicaragua una sucursal del Ambrosiano. En noviembre, un poder general pone su manejo en manos de la Cisalpine, el banco que Calvi y Sindona habían abierto en las Bahamas, y en cuyo consejo, según la revista Time, se sentaba Marcinkus.")
b("Según un informe de la Guardia de Finanzas italiana, el banco de Managua financió a Somoza, y llegó a ofrecer dinero a los sandinistas, que lo rechazaron. Sus préstamos a empresas de Panamá y Nicaragua nunca se cobraron.")
b("Managua es la puerta. Pero el dinero necesita un dueño sin nombre. Y cuatro meses después, Calvi se lo pide al Vaticano.", ideia=True)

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
b("En julio caen dos hombres que seguían ese dinero. En Milán, Giorgio Ambrosoli, el liquidador de los bancos de Sindona: en mil novecientos ochenta y seis, Sindona será condenado a cadena perpetua como autor intelectual. Y diez días después, en el Bar Lux de Palermo, Leoluca Bagarella, de los corleoneses, mata a Giuliano mientras paga un café.")
b("Doce días más tarde, Sindona desaparece de Nueva York. Según la sentencia de Milán, el secuestro fue una farsa, herida incluida, y pasó esos meses escondido en Palermo.")
b("Lo que faltaba saber era de dónde salía el dinero de la gente que lo escondía. La respuesta apareció en otro aeropuerto.", ideia=True)

# ───────────────────────── 6. LA HEROÍNA ─────────────────────────
cap("6. La Heroína")
b("La Heroína. Aeropuerto JFK, Nueva York, dieciséis de enero de mil novecientos ochenta. En la aduana aparecen veinticuatro kilos de heroína. Dos meses después, la policía italiana encuentra otros cuarenta en Cedrate di Gallarate, cerca de Milán.", card="NUEVA YORK, 1980")
b("Los dos casos llegan a la mesa de un juez instructor de Palermo: Giovanni Falcone. En mayo, la policía, los carabineros y la Guardia de Finanzas denuncian a cincuenta y cinco personas por asociación mafiosa.")
b("Según la orden de Falcone, los clanes Spatola, Inzerillo y Gambino mandaban heroína a Estados Unidos. Las escuchas hablan de heroína entre Milán y Palermo y de cambio de dólares, y algunos empleados de banco ayudaban.")
b("Son los mismos apellidos que aparecían junto al dinero de Sindona. Y Falcone deja una nota en su orden: extrañamente, no se denunciaba también a Michele Sindona.")
b("Sindona ya estaba preso en Nueva York: en marzo, un jurado lo había declarado culpable de sesenta y cinco cargos por la quiebra del Franklin National. El otro banquero seguía libre, y su punto débil estaba en Lima.", ideia=True)

# ───────────────────────── 7. EL BANCO DE LIMA ─────────────────────────
cap("7. El Banco de Lima")
b("El Banco de Lima. Lima, once de octubre de mil novecientos setenta y nueve. Nace el Banco Ambrosiano Andino. Entre sus socios, con un millón de dólares, está el Banco de la Nación del Perú.", card="LIMA, 1979")
b("Según un perito de la fiscalía de Roma, por Lima pasaron mil noventa y cuatro millones de dólares rumbo a sociedades patrocinadas por el IOR. En mayo de mil novecientos ochenta y uno, el Congreso peruano extiende al Andino una investigación sobre el Banco de la Nación.")
b("En julio, Calvi es condenado en Milán a cuatro años por sacar capitales de Italia, y sigue libre mientras apela. Consigue del IOR cartas que respaldan a sus empresas fantasma, y en diciembre sube el capital del Andino a setenta y cinco millones de dólares.")
b("Según el historiador británico Lawrence Freedman, la inteligencia británica creyó que un depósito del Andino garantizaba la compra peruana de misiles Exocet, en plena guerra de las Malvinas. Al final, el Ambrosiano le reclamaría al banco de Lima ciento ochenta y cuatro millones de dólares. Y en junio de mil novecientos ochenta y dos, Calvi huye.")
b(CTA_INSCRICAO, ideia=True)

# ───────────────────────── 8. EL SOBRE ─────────────────────────
cap("8. El Sobre")
b("El Sobre. Aeropuerto de Ronchi dei Legionari, cerca de Trieste, noche del once de junio de mil novecientos ochenta y dos. Un hombre entrega un sobre.", card="TRIESTE, 1982")
b("Según la sentencia de apelación, es Ernesto Diotallevi, enviado por el empresario Flavio Carboni. Dentro hay un pasaporte falso a nombre de Gian Roberto Calvini y siete u ocho millones de liras en efectivo.")
b("Según la justicia de Milán, en esos meses Calvi y Carboni habían desviado diecinueve millones de dólares del grupo, y Diotallevi recibió quinientos treinta mil.")
b("El quince de junio, Calvi llega a Londres. Tres días después lo encuentran colgado bajo el puente de Blackfriars, y Londres dice suicidio. Cuatro años más tarde, sus papeles aparecieron en la televisión italiana.", ideia=True)

# ───────────────────────── 9. EL MALETÍN ─────────────────────────
cap("9. El Maletín")
b("El Maletín. Roma, primero de abril de mil novecientos ochenta y seis. En un programa del periodista Enzo Biagi, un senador abre un maletín de fuelle.", card="ROMA, 1986")
b("Dice que es el maletín de Calvi. El senador Giorgio Pisanò lo muestra con documentos, llaves y fotografías, y Flavio Carboni asegura que es auténtico. Según la fiscalía de Roma, Carboni lo tenía desde hacía dos años e intentó sacarle provecho, primero con la familia y después con gente del Vaticano.")
b("Un juez investigó al obispo eslovaco Pavel Hnilica por intentar recuperarlo para el Vaticano; fue condenado y después absuelto. Para entonces, el Vaticano ya había acordado en Ginebra pagar unos doscientos cuarenta millones de dólares a los acreedores del Ambrosiano, por razones morales, sin aceptar ninguna responsabilidad legal.")
b("Y diez días antes del programa, Sindona murió en la cárcel de Voghera, después de tomar un café con cianuro. La fiscalía lo cerró como suicidio. Lo que había en el maletín nunca se supo del todo. De dónde venía parte del dinero, sí.", ideia=True)

# ───────────────────────── 10. EL RESCATE ─────────────────────────
cap("10. El Rescate")
b("El Rescate. Vigevano, cerca de Milán, dieciocho de diciembre de mil novecientos setenta y dos. Secuestran a Pietro Torielli. Lo liberan el siete de febrero, después de pagar.", card="VIGEVANO, 1972")
b("Treinta y ocho años más tarde, un tribunal de Roma sigue el dinero de ese rescate. En la sentencia de apelación del caso Calvi, de dos mil diez, escribe que la Cosa Nostra usaba el Banco Ambrosiano y el IOR para lavar dinero en masa: el de ese secuestro, el de Pippo Calò y el de Vito Ciancimino, exalcalde de Palermo.")
b("La misma sentencia absuelve a los acusados por falta de pruebas, pero deja escrito que a Calvi lo mataron. Y anota otro dato: Calvi había financiado el envío de armas a la dictadura argentina durante la guerra de las Malvinas.")
b("El tribunal pudo seguir el dinero hasta el banco del Papa. Quién fue a cobrarlo cuando se perdió lo contaron los propios mafiosos.", ideia=True)

# ───────────────────────── 11. LA FRENTE ─────────────────────────
cap("11. La Frente")
b("La Frente. Tres de octubre de mil novecientos noventa y uno. Tommaso Buscetta, el arrepentido más famoso de la mafia siciliana, recuerda ante los jueces una escena en Brasil.", card="1991")
b("El viejo jefe Gaetano Badalamenti le mostró una revista con un artículo sobre la muerte de Calvi. Se tocó la frente y le dijo en siciliano: tu ahijado está metido en esto hasta aquí. Años antes, Badalamenti ya le había nombrado a Pippo Calò, el llamado cajero de la Cosa Nostra.")
b("Tres meses antes, otro arrepentido, Francesco Marino Mannoia, había declarado lo que le contaron: que Calvi se había quedado con dinero de Calò y de Licio Gelli. Y en dos mil cinco, Antonino Giuffrè diría que parte del dinero de la mafia lavado a través del Ambrosiano nunca volvió.")
b("Ninguno de los tres lo vio: todo era de oídas. Pero los tres cuentan lo mismo: el dinero era de la mafia, y la mafia lo reclamó.", ideia=True)

# ───────────────────────── CIERRE ─────────────────────────
cap("Cierre. La Cabina")
b("Cierre. La Cabina. Todo empezó con un banquero saliendo de una cabina en Nueva York, contando que la mafia lo había secuestrado.")
b("Era al revés: la mafia siciliana lo escondía. Y su dinero, según la justicia italiana, pasaba por el banco de Calvi y por el banco del Papa. Cuando Badalamenti vio la noticia de Calvi, no dijo ningún nombre. Se tocó la frente.")
b("Con la mafia no hace falta un secuestro. Basta con deberle dinero.", ideia=True)
b("Y tú, ¿crees que en el Vaticano alguien sabía de quién era ese dinero? Déjalo en los comentarios.")

# ───────────────────────── STORYBOARD ─────────────────────────
SEM = ", no lettering anywhere, every sign blank"
NOFLAG = ", no flags"
FAR = ", seen from far away, no bodies, no blood"
ILEG = "the writing only as faint completely illegible blurred lines, no readable letters or numbers"
NOWARM = ", no warm amber glow"

# Personagens ("resembling" só para figura pública, nunca foto; adultos realistas, roupa da época)
SINDONA69 = "a slim man of about forty-nine in 1969 resembling Michele Sindona, receding dark hair combed back, thin face, thin smile, dark suit"
SINDONA79 = "a gaunt man of about fifty-nine in 1979 resembling Michele Sindona, grey receding hair, thin tired face, rumpled grey suit"
PAULVI = "an elderly pope of about seventy-two in 1969 resembling Pope Paul VI, white cassock and white skullcap, thin face, deep-set eyes"
CALVI72 = "a man of about fifty-two in 1972 resembling Roberto Calvi, receding dark hair, thick dark moustache, heavy-lidded eyes, dark suit"
CALVI82 = "a man of about sixty-one in 1981 resembling Roberto Calvi, thinning grey hair, grey moustache, tired heavy-lidded eyes, dark suit"
MARCINKUS = "a very tall broad-shouldered American bishop of about fifty in 1971 resembling Paul Marcinkus, square face, black clerical suit with a white collar and a small pectoral cross"
GAMBINO = "a man of about thirty-nine in 1979 resembling John Gambino, dark hair, square face, dark suit and open collar"
BONTATE = "a man of about forty in 1978 resembling Stefano Bontate, dark wavy hair, sideburns, elegant dark suit"
INZERILLO = "a man of about thirty-five in 1978 resembling Salvatore Inzerillo, dark hair, round face, open-collar shirt"
SOMOZA = "a heavy-set man of about fifty-two in 1977 resembling Anastasio Somoza Debayle, black moustache, dark hair, dark suit and tie"
SERBAN = "a psychiatrist of about fifty in 1979, glasses, grey suit, white shirt"
GIULIANO = "a police chief of about forty-eight in 1979 resembling Boris Giuliano, thick dark moustache, dark hair, short-sleeved white shirt"
AMBROSOLI = "a lawyer of about forty-five in 1979 resembling Giorgio Ambrosoli, short dark hair, glasses, dark suit and tie"
FALCONE = "an investigating judge of about forty-one in 1980 resembling Giovanni Falcone, short dark beard and moustache, dark hair, white shirt and dark tie"
DIOTALLEVI = "a man of about thirty-eight in 1982 resembling Ernesto Diotallevi, dark hair, square jaw, dark leather jacket"
CARBONI = "a man of about fifty in 1982 resembling Flavio Carboni, wavy greying hair, tanned face, light grey suit"
BIAGI = "a TV journalist of about sixty-six in 1986 resembling Enzo Biagi, grey hair, glasses, grey suit"
PISANO = "a senator of about sixty-two in 1986 resembling Giorgio Pisanò, grey hair, glasses, dark suit"
HNILICA = "a bishop of about sixty-five in 1986 resembling Pavel Hnilica, round face, glasses, black cassock with a purple sash"
CALO = "a man of about fifty-four in 1985 resembling Pippo Calò, receding grey hair, glasses, dark suit"
CIANCIMINO = "a man of about fifty-six in 1980 resembling Vito Ciancimino, glasses, grey hair, thick moustache, dark suit"
BUSCETTA = "a man of about sixty-three in 1991 resembling Tommaso Buscetta, tinted glasses, dark hair, dark suit"
BADALAMENTI = "a heavy old man of about sixty in 1983 resembling Gaetano Badalamenti, grey hair, broad face, open-collar white shirt"
MANNOIA = "a man of about forty in 1991 resembling Francesco Marino Mannoia, dark hair, moustache, plain sweater"
GELLI = "a man of about sixty-two in 1981 resembling Licio Gelli, grey hair combed back, glasses, elegant dark suit"
GIUFFRE = "a heavy grey-haired man of about sixty in 2005 resembling Antonino Giuffrè, glasses, plain dark jacket"
PLANE = "plain white airliner without any logo, without any number or lettering"
POL = "police officers in plain dark jackets without any badge or insignia"

SB = [
 # N001 NY, out/1979: da cabine sai um banqueiro ferido na perna
 ["nyc_1979_night|Tenth Avenue in Manhattan at night in October 1979, wet street, fire escapes, a lit public phone booth on a corner, yellow taxis" + SEM + NOWARM,
  f"booth_exit|{SINDONA79} stepping out of a lit public phone booth at night, limping, one hand on the door" + SEM,
  "leg_bandage|Close-up of a man's grey trouser leg rolled up on a hospital stretcher, a clean white gauze bandage around the calf, no blood"],
 # N002 diz que o sequestraram; psiquiatra: merece um Óscar
 ["phone_receiver|A telephone receiver hanging from its cord inside an empty lit public phone booth at night" + SEM,
  f"hospital_exam|{SERBAN} examining {SINDONA79}, who lies in a bed in a private hospital room in 1979" + SEM,
  "clipboard_notes|A doctor's hand writing notes on a clipboard beside a hospital bed, close-up, " + ILEG],
 # N003 Michele Sindona, negócios do Vaticano; escondido em Palermo com a máfia
 [f"sindona_portrait|{SINDONA79} standing in a dim Manhattan hotel suite, looking at the viewer" + SEM + "@@MICHELE SINDONA",
  "vatican_dome|The dome of Saint Peter's Basilica seen across the rooftops of Rome at dusk in the 1970s, cold light" + SEM + NOWARM,
  "palermo_alley_night|A narrow alley in Palermo at night in 1979, laundry lines, green shutters, a single lit window" + SEM],
 # N004 TODA la historia: Sindona, Calvi, banco do Vaticano, dinheiro da máfia
 [f"two_bankers|{SINDONA69} and {CALVI72} shaking hands in a wood-panelled Milan bank office in the early 1970s" + SEM,
  "ior_tower|The round medieval Tower of Nicholas V inside Vatican City, seat of the Vatican bank, seen from a courtyard, grey sky" + SEM + NOFLAG,
  "palermo_dawn|The bay of Palermo with Monte Pellegrino at dawn, small fishing boats" + SEM,
  "ledger_cap|A thick closed dark leather ledger with crossed keys embossed on its cover lying on a dark desk, a black Sicilian flat cap resting on it, cold side light" + SEM],
 # N005 La Revista: Time, nov/1969; venda secreta no Palácio Apostólico
 ["magazine_1969|A 1969 newsmagazine lying open on a desk, a black and white photograph of a pope on one page, " + ILEG,
  "apostolic_palace|The Apostolic Palace at the Vatican seen from Saint Peter's Square in 1969, a few windows lit at evening" + SEM + NOFLAG,
  "papal_study|A grand papal study with tall windows, a large desk with papers, red damask walls, empty, cold light" + SEM + NOWARM,
  f"secret_meeting|{PAULVI} seated at a desk listening to {SINDONA69}, who holds an open folder, in a palace room" + SEM + "@@PABLO VI"],
 # N006 Paulo VI vende as ações da Immobiliare; comprador: Sindona, advogado siciliano
 ["immobiliare_hq|A large 1960s modern office block in Rome with a construction crane beside it" + SEM,
  "rome_building_site|A 1960s construction site in Rome with apartment blocks rising and tall cranes" + SEM,
  "share_bundle|A bundle of old share certificates tied with a ribbon on a desk, " + ILEG,
  "palace_handshake|Close-up of two hands shaking over a desk in a palace room, one in a white sleeve, one in a dark suit sleeve",
  f"sindona_signing|{SINDONA69} signing papers at a long table with lawyers around him" + SEM,
  "patti_town|The small Sicilian seaside town of Patti on a hill above the Tyrrhenian Sea" + SEM],
 # N007 41 anos depois, tribunal de Roma: a máfia lavava dinheiro no banco do Vaticano
 ["rome_court|The exterior of the Rome courthouse at Piazzale Clodio in 2010, a grey day" + SEM + NOFLAG,
  "judgment_book|A thick bound court judgment lying on a wooden bench, " + ILEG,
  "counting_machine|Stacks of banknotes passing through a bank counting machine, close-up"],
 # N008 Il Post: dinheiro de John Gambino; Bontate, Inzerillo
 [f"gambino|{GAMBINO} in a Brooklyn social club in the late 1970s, looking at the viewer" + SEM + "@@JOHN GAMBINO",
  "brooklyn_street|A Brooklyn street in the 1970s with brownstones and parked cars" + SEM,
  f"bontate|{BONTATE} in the garden of a villa near Palermo" + SEM + "@@STEFANO BONTATE",
  f"inzerillo|{INZERILLO} standing by a car on a Palermo street" + SEM + "@@SALVATORE INZERILLO",
  "milan_bank_1970|A Milan private bank hall in 1970 with marble counters and clerks" + SEM],
 # N009 o dinheiro deixa rastro: um cheque
 ["drawer_cash|A desk drawer pulled open, full of banknote bundles, in a 1970s office",
  "blank_cheque|A blank 1970s bank cheque on a desk beside a fountain pen, " + ILEG,
  "lamp_papers|Papers spread on a desk under a lamp at night, close-up, " + ILEG],
 # N010 El Cheque: Zurique, 11/12/1972, conta Ehrenkreuz
 ["zurich_1972|The Bahnhofstrasse in Zurich in winter 1972, trams, light snow, bank facades" + SEM + NOFLAG,
  "swiss_bank_hall|The hushed hall of a Swiss private bank in 1972, a clerk at a wooden counter" + SEM,
  "stamp_slip|A bank clerk's hand stamping a transfer slip, close-up, " + ILEG,
  "account_ledger|An account ledger page with a column of figures, a pen pointing at one line, " + ILEG],
 # N011 Calvi, Banco Ambrosiano; Zitropo inflada
 [f"calvi_portrait|{CALVI72} at his desk in the Banco Ambrosiano in Milan" + SEM + "@@ROBERTO CALVI",
  "ambrosiano_hq|The stone facade of the Banco Ambrosiano headquarters in Milan in the 1970s" + SEM,
  "milan_court|A Milan courtroom in the 1980s, judges at a high bench" + SEM + NOFLAG,
  "luxembourg_1972|The old town of Luxembourg with its fortress walls in 1972" + SEM + NOFLAG,
  f"deal_signing|{SINDONA69} and {CALVI72} signing a contract across a desk" + SEM,
  "lira_stacks|Bundles of 1970s Italian lira banknotes stacked on a table, close-up"],
 # N012 Sindona leva Calvi a Marcinkus, do IOR
 [f"marcinkus|{MARCINKUS} walking through a Vatican courtyard" + SEM + "@@PAUL MARCINKUS",
  f"meeting_1971|{SINDONA69} introducing {CALVI72} to {MARCINKUS} in a Vatican reception room" + SEM,
  "ior_door|A heavy wooden door inside a medieval Vatican tower, a brass plate without any lettering" + SEM,
  "ior_vault|A vaulted room inside the Vatican bank with old steel safes and a clerk in a black cassock" + SEM],
 # N013 Calvi busca países sem perguntas
 ["globe_desk|An old globe on a banker's desk, a hand turning it, close-up",
  "tropical_bank|A white colonial bank building among palm trees in the tropics in the 1970s" + SEM],
 # N014 El Decreto: Manágua, 12/03/1977, decreto 616 de Somoza
 ["managua_1977|Managua in 1977, a low city by a lake with volcanoes behind and empty lots left by the 1972 earthquake" + SEM + NOFLAG,
  f"somoza|{SOMOZA} signing a document at a desk in a presidential office" + SEM + "@@ANASTASIO SOMOZA",
  "decree_sheet|An official decree typed on a sheet with a round seal, lying on a desk, " + ILEG,
  "lake_managua|Lake Managua with the Momotombo volcano in the distance, hot hazy light" + SEM],
 # N015 sucursal do Ambrosiano; poder à Cisalpine (Bahamas); Marcinkus no conselho
 ["managua_branch|A small modern bank office in Managua in 1977 with ceiling fans and one teller" + SEM,
  "notary_stamp|A notary's hand stamping a power of attorney, close-up, " + ILEG,
  "nassau_1971|Nassau harbour in the Bahamas in the 1970s, ships and pastel colonial buildings" + SEM + NOFLAG,
  "cisalpine_office|A colonial-style bank office in Nassau with louvered windows and a ceiling fan" + SEM,
  "board_backs|A boardroom table in Nassau with bankers in light suits and one very tall man in a black clerical suit, seen from behind" + SEM,
  f"marcinkus_board|{MARCINKUS} seated at a boardroom table among bankers" + SEM],
 # N016 Guardia di Finanza: financiou Somoza; ofereceu aos sandinistas, recusaram; empréstimos perdidos
 ["gdf_folder|An Italian finance police report in a grey folder on a desk, " + ILEG,
  "somoza_hill|The fortified hill of the presidential compound in Managua in 1978, walls and a gate" + SEM + NOFLAG,
  "sandinista_ridge|Guerrilla fighters in plain civilian clothes walking along a jungle ridge in Nicaragua in 1978, seen from far away" + SEM + NOFLAG,
  "envelope_back|A hand pushing an envelope back across a wooden table, close-up",
  "loan_files|A pile of loan files on a desk, " + ILEG],
 # N017 Managua é a porta; dono sem nome; Calvi pede ao Vaticano
 ["panama_1977|Panama City by the bay in 1977, low towers and palm trees" + SEM + NOFLAG,
  "decree_sheet",
  "vatican_dome"],
 # N018 Las Acciones: Milão, 26/07/1977, carta ao IOR
 ["milan_1977|The Duomo square in Milan in July 1977, trams and pedestrians" + SEM + NOFLAG,
  "letter_fold|A typed business letter on plain letterhead being folded into an envelope, " + ILEG,
  "ambrosiano_hq"],
 # N019 500 ações ao portador da United Trading; sem nome
 ["bearer_shares|A stack of ornate green bearer share certificates with rows of coupons, " + ILEG,
  "panama_office|A small office in Panama with a ceiling fan and empty desks" + SEM,
  "share_light|A hand holding a single bearer share certificate up to a window, close-up, " + ILEG,
  "ior_vault",
  "bank_safe|An old steel bank safe with a combination dial, its door open, a stack of certificates inside" + SEM],
 # N020 depósitos via IOR a Lugano; margem; ≥ 12 fantasmas, telefonista
 ["lugano_lake|The Lugano lakefront in the 1970s with bank buildings and mountains" + SEM + NOFLAG,
  "telex_print|A 1970s telex machine printing a transfer order, close-up, " + ILEG,
  "ior_clerk|A priest clerk in a black cassock at an adding machine in an old vaulted office" + SEM,
  "coins_hand|A few coins sliding from a stack into a clerk's hand, close-up",
  "nameplates|A wall of small brass company nameplates in an office lobby in Panama, all blank" + SEM,
  "switchboard|A telephone switchboard operator with a headset in a 1970s office in Nassau" + SEM,
  "cisalpine_office"],
 # N021 inspetores do Banco da Itália não separam; em Palermo um policial
 ["inspectors|Bank of Italy inspectors in suits going through boxes of files in a bank archive in 1978" + SEM,
  "mixed_files|Two piles of files mixed together on a table, papers spilling, close-up, " + ILEG,
  "bank_italy|Palazzo Koch, seat of the Bank of Italy, on Via Nazionale in Rome" + SEM + NOFLAG,
  "palermo_1979|A Palermo street in 1979 with scooters and small old Fiats" + SEM],
 # N022 Las Maletas: aeroporto de Palermo, jun/1979, US$ 500 mil
 ["palermo_airport|Palermo airport in 1979, a " + PLANE + " parked on the apron, mountains behind" + SEM,
  "baggage_hall|A 1979 airport baggage hall with suitcases on a belt and " + POL + SEM,
  "suitcases_cash|Two open leather suitcases full of bundled dollar banknotes on an inspection table" + SEM,
  "dollar_hands|A police officer's hands lifting a bundle of dollars out of a suitcase, close-up"],
 # N023 Boris Giuliano: heroína; cheques de Di Cristina; caderneta de Sindona
 [f"giuliano|{GIULIANO} in his office at the Palermo police headquarters" + SEM + "@@BORIS GIULIANO",
  "heroin_packets|Plastic packets of white powder on a police table, seen from above" + SEM,
  "cordon_1978|A Palermo street corner in 1978 cordoned off by police, a covered shape on the pavement" + FAR,
  "cheques_desk|A few crumpled bank cheques laid out on a police desk under a lamp, " + ILEG,
  "passbook|A small savings passbook open on a desk, " + ILEG,
  f"giuliano_night|{GIULIANO} reading papers late at night under a desk lamp" + SEM,
  "police_hq|The Palermo police headquarters building in 1979" + SEM + NOFLAG],
 # N024 julho: Ambrosoli (Sindona condenado em 1986); Giuliano no Bar Lux
 [f"ambrosoli|{AMBROSOLI} at his desk among stacks of bank files" + SEM + "@@GIORGIO AMBROSOLI",
  "milan_night|A quiet residential street in Milan at night in July 1979, a car parked by a building entrance" + FAR,
  "assizes_1986|The Milan Court of Assizes in 1986, a defendant's cage and judges at the bench" + SEM + NOFLAG,
  "milan_court",
  "bar_counter|The counter of a small Palermo café in the morning in 1979, a cup of coffee and coins on the counter" + SEM,
  "bar_street|A café on a Palermo street on a July morning in 1979, police cars stopped in front" + FAR,
  "man_walking|A young man in a light jacket walking away down a Palermo street, seen from behind" + SEM],
 # N025 Sindona some de NY; farsa, ferida incluída; escondido em Palermo
 ["hotel_pierre|The Hotel Pierre on Fifth Avenue in New York at dusk in 1979" + SEM + NOFLAG,
  "disguise|A false beard and a grey wig lying on a hotel bed beside a closed passport" + SEM,
  "palermo_alley_night",
  "judgment_book"],
 # N026 de onde saía o dinheiro de quem o escondia; outro aeroporto
 ["suitcases_cash",
  "jfk_1980|The JFK airport terminal in New York in winter 1980, " + PLANE + " at the gates" + SEM + NOFLAG,
  "counting_machine"],
 # N027 La Heroína: JFK, 16/01/1980, 24 kg; Gallarate, 40 kg
 ["customs_jfk|US customs officers in plain dark jackets opening a suitcase on a steel inspection table at JFK airport in 1980" + SEM,
  "heroin_rows|Packages of heroin wrapped in plastic laid in rows on a table, seen from above" + SEM,
  "gallarate_warehouse|A warehouse near Milan in 1980 with " + POL + " searching crates" + SEM,
  "lombardy_fog|A flat foggy industrial town in Lombardy in winter 1980" + SEM,
  "heroin_packets"],
 # N028 Falcone; maio: 55 denunciados
 [f"falcone|{FALCONE} at his desk in the Palace of Justice in Palermo, piles of files" + SEM + "@@GIOVANNI FALCONE",
  "palace_justice|The massive facade of the Palace of Justice in Palermo" + SEM + NOFLAG,
  "police_report|A thick police report bound with string on a desk, " + ILEG,
  "arrests_night|Police cars with lights on a Palermo street at night, men led to the cars" + FAR,
  f"falcone_reading|{FALCONE} reading a file, pen in hand" + SEM],
 # N029 Spatola, Inzerillo, Gambino: heroína aos EUA; escutas; empregados de banco
 ["clan_table|Three men in suits at a restaurant table in Palermo in 1979, seen from a distance" + SEM,
  "freighter|A freighter crossing the Atlantic at dusk" + SEM + NOFLAG,
  "wiretap|A 1980 reel-to-reel tape recorder with headphones on a police desk" + SEM,
  "exchange_counter|A bank teller counting dollars and lire at an exchange counter in 1980" + SEM,
  "nervous_clerk|A nervous bank clerk behind a counter in Palermo in 1980" + SEM],
 # N030 os mesmos sobrenomes; "extrañamente, no se denunciaba a Sindona"
 ["order_line|A typed judicial order page, a pen underlining one line, close-up, " + ILEG,
  f"falcone_writing|{FALCONE} writing by hand at night" + SEM,
  "sindona_portrait",
  "gambino"],
 # N031 Sindona preso em NY: 65 acusações (Franklin); o outro banqueiro livre; Lima
 ["foley_square|The federal courthouse at Foley Square in New York in 1980" + SEM + NOFLAG,
  "jury_1980|A jury of men and women in a 1980 federal courtroom" + SEM + NOFLAG,
  f"sindona_trial|{SINDONA79} seated at a defence table in a courtroom" + SEM,
  "franklin_closed|A Long Island bank branch in 1974 with its doors closed and people waiting outside" + SEM,
  "calvi_portrait"],
 # N032 El Banco de Lima: 11/10/1979, Andino; Banco de la Nación sócio
 ["lima_1979|Plaza San Martín in Lima in 1979, colonial buildings and old cars" + SEM + NOFLAG,
  "andino_office|A new bank office in Lima in 1979 with glass doors and a reception desk" + SEM,
  "banco_nacion|The neoclassical headquarters of the Banco de la Nación in Lima" + SEM + NOFLAG,
  "lima_signing|Peruvian and Italian bankers signing papers at a table in Lima in 1979" + SEM,
  "miraflores|The cliffs of Miraflores in Lima above the Pacific under a grey sky" + SEM],
 # N033 perito: US$ 1.094 mi via Lima; maio/1981 Congresso peruano
 ["telex_lima|A 1979 bank telex room in Lima with machines printing transfers" + SEM,
  "expert_desk|A desk piled with photocopied bank records and a calculator, " + ILEG,
  "peru_congress|The Legislative Palace of Peru in Lima" + SEM + NOFLAG,
  "congress_hearing|A Peruvian congressional committee hearing in 1981, congressmen at a long table" + SEM + NOFLAG,
  "nameplates",
  "telex_print"],
 # N034 jul/1981 Calvi condenado; cartas do IOR; capital a US$ 75 mi
 [f"calvi_verdict|{CALVI82} in a Milan courtroom in 1981, listening to the verdict" + SEM,
  "prison_walls|The walls of a small prison in Lombardy in 1981" + SEM,
  "patronage_letter|A short typed letter on plain letterhead with a signature, a fountain pen beside it, " + ILEG,
  "drawer_envelope|A hand sliding a sealed envelope into a desk drawer, close-up",
  "andino_office",
  "vault_trolley|Stacks of dollar banknotes on a bank vault trolley" + SEM],
 # N035 Freedman: Exocet, Malvinas; Ambrosiano reclama US$ 184 mi; jun/1982 Calvi foge
 ["warship_atlantic|A grey warship at sea in the South Atlantic in 1982, seen from far away" + SEM + NOFLAG,
  "missile_rail|An anti-ship missile on a launch rail on a ship deck, plain grey with no markings" + SEM,
  "london_cable|A British intelligence officer reading a cable in a London office in 1982" + SEM,
  "lima_officers|Two officers in plain khaki shirts without insignia talking in a Lima office in 1982" + SEM,
  "andino_office",
  "loss_ledger|A ledger page with one large figure circled in ink, " + ILEG,
  "calvi_portrait"],
 # N036 CTA de inscrição: 2 planos calmos de reuso, nada no canto superior direito, sem rótulo
 ["miraflores#aberto",
  "lima_1979#aberto"],
 # N037 El Sobre: Ronchi dei Legionari, noite de 11/06/1982
 ["ronchi_night|A small regional airport near Trieste at night in 1982, a small private jet without any markings on the apron" + SEM,
  "envelope_jet|Two men's hands exchanging a thick envelope beside a private jet at night, close-up",
  "trieste_night|Trieste and its bay at night in 1982, lights on the water" + SEM + NOFLAG,
  "jet_taxi|A small private jet without any markings taxiing at night" + SEM],
 # N038 Diotallevi, por Carboni; passaporte "Gian Roberto Calvini" e liras
 [f"diotallevi|{DIOTALLEVI} standing by a car at night" + SEM + "@@ERNESTO DIOTALLEVI",
  f"carboni|{CARBONI} on the phone in a hotel room" + SEM + "@@FLAVIO CARBONI",
  "fake_passport|An Italian passport lying open on a car seat, the photo page blurred, " + ILEG,
  "lire_envelope|A bundle of Italian lira notes in an open envelope, close-up"],
 # N039 US$ 19 mi desviados; Diotallevi US$ 530 mil
 ["transfer_form|A bank transfer form and a calculator on a desk, close-up, " + ILEG,
  "account_slip|A hand writing an account number on a small slip of paper, " + ILEG,
  "money_split|Two piles of dollar banknotes being divided on a table by two pairs of hands"],
 # N040 Londres 15/06; Blackfriars 18/06; suicídio; papéis na TV quatro anos depois
 ["london_1982|The Thames in London at dawn in June 1982 with Saint Paul's Cathedral" + SEM + NOFLAG,
  "blackfriars_dawn|Blackfriars Bridge in London at dawn, scaffolding under one arch, a police boat on the river" + FAR,
  "coroner_court|A London coroner's court in 1982, wood panelling and a jury box" + SEM + NOFLAG,
  "tv_1986|A 1980s television set in an Italian living room showing a studio talk show" + SEM],
 # N041 El Maletín: Roma, 01/04/1986, programa de Enzo Biagi; senador abre a pasta
 ["rai_studio|An Italian television studio in 1986 with cameras, studio lights and a host's desk" + SEM,
  f"biagi|{BIAGI} at the host desk in a TV studio" + SEM + "@@ENZO BIAGI",
  "bellows_case|A worn black leather bellows briefcase on a studio table, its flap open" + SEM,
  f"pisano|{PISANO} opening a briefcase on a TV studio table" + SEM + "@@GIORGIO PISANÒ"],
 # N042 documentos, chaves, fotos; Carboni atesta; a família, gente do Vaticano
 ["case_contents|Documents, a ring of keys and photographs spread out on a table beside a briefcase, " + ILEG,
  f"carboni_tv|{CARBONI} speaking in a TV studio under bright lights" + SEM,
  "keys_close|A ring of small old keys on a table, close-up",
  "prosecutor_office|A Rome prosecutor's office in the 1980s, files on shelves" + SEM,
  "villa_gate|The gate of an Italian villa at dusk" + SEM + NOWARM,
  "vatican_corridor|A long marble corridor in the Vatican with a priest walking away" + SEM],
 # N043 Hnilica; Genebra: ~US$ 240 mi por razões morais, sem responsabilidade legal
 [f"hnilica|{HNILICA} in a study with icons on the wall" + SEM + "@@PAVEL HNILICA",
  "judge_file|An Italian investigating judge reading a file in an office in 1989" + SEM,
  "geneva_1984|The Geneva lakefront in 1984 with the Jet d'Eau fountain" + SEM + NOFLAG,
  "geneva_table|Bankers in suits around a long conference table in Geneva, documents in front of them" + SEM,
  "pen_sign|A fountain pen signing an agreement, close-up, " + ILEG,
  "ior_tower"],
 # N044 Sindona: café com cianeto em Voghera; arquivado como suicídio; a pasta
 ["voghera_prison|A high-security prison in Voghera, Lombardy, in 1986, concrete walls and a guard tower" + SEM,
  "paper_cup|A paper cup of coffee on a steel tray in a prison cell, close-up",
  "steel_cell|A bare prison cell with a cot and a steel table" + SEM,
  "ambulance_gate|An ambulance leaving a prison gate at dawn" + FAR,
  "case_closed|The bellows briefcase closed on an empty table under a lamp" + SEM,
  "bellows_case"],
 # N045 El Rescate: Vigevano, 18/12/1972, sequestro de Pietro Torielli
 ["vigevano|The Renaissance Piazza Ducale in Vigevano on a foggy winter day in 1972" + SEM + NOFLAG,
  "fog_car|A dark car parked on a foggy country road at night in 1972" + FAR,
  "ransom_bag|A sports bag full of lira banknotes on the seat of a car" + SEM,
  "dawn_road|A man walking alone along a country road at dawn in February" + FAR],
 # N046 tribunal de Roma segue o resgate: Ambrosiano e IOR; Calò; Ciancimino
 ["rome_court",
  "judgment_book",
  "notes_machine|Lira banknotes being fed into a bank counting machine, close-up",
  "ambrosiano_hq",
  "ior_vault",
  f"calo|{CALO} in a courtroom cage, arms folded" + SEM + "@@PIPPO CALÒ",
  f"ciancimino|{CIANCIMINO} in a Palermo office" + SEM + "@@VITO CIANCIMINO",
  "palermo_city_hall|Palazzo delle Aquile, the city hall of Palermo" + SEM + NOFLAG],
 # N047 absolvidos; "a Calvi o mataram"; armas à ditadura argentina nas Malvinas
 ["verdict_2010|A judge reading a verdict in a Rome courtroom in 2010" + SEM + NOFLAG,
  "leaving_court|Three elderly men leaving a courtroom, seen from behind" + SEM,
  "blackfriars_dawn",
  "arms_crates|Wooden crates being loaded onto a cargo plane at night" + FAR + NOFLAG,
  "warship_atlantic"],
 # N048 o dinheiro até o banco do Papa; quem cobrou, contaram os mafiosos
 ["ior_tower",
  "ledger_cap",
  "clan_table"],
 # N049 La Frente: 03/10/1991, Buscetta recorda uma cena no Brasil
 [f"buscetta|{BUSCETTA} testifying behind a screen in an Italian courtroom" + SEM + "@@TOMMASO BUSCETTA",
  "court_1991|An Italian courtroom in 1991 with judges and lawyers" + SEM + NOFLAG,
  "rio_bay|The bay of Rio de Janeiro with Sugarloaf Mountain in the early 1980s" + SEM + NOFLAG,
  "brazil_veranda|The veranda of a house in Brazil with palm trees, two older men talking at a table" + SEM],
 # N050 Badalamenti: a revista, o dedo na testa; Calò, "o caixa"
 [f"badalamenti|{BADALAMENTI} on a veranda holding a magazine" + SEM + "@@GAETANO BADALAMENTI",
  "magazine_bridge|An open 1982 magazine on a table with a photograph of a bridge over a river, " + ILEG,
  f"forehead|{BADALAMENTI} touching his forehead with his index finger, looking at someone off frame" + SEM,
  f"buscetta_listen|{BUSCETTA} listening on a veranda, serious" + SEM,
  f"calo_street|{CALO} on a Rome street in 1985" + SEM,
  "cash_box|A metal cash box full of banknotes, close-up"],
 # N051 Mannoia (Calò e Gelli); Giuffrè: o dinheiro nunca voltou
 [f"mannoia|{MANNOIA} speaking to investigators in a bare room" + SEM + "@@FRANCESCO MARINO MANNOIA",
  f"gelli|{GELLI} in an elegant villa study" + SEM + "@@LICIO GELLI",
  f"giuffre|{GIUFFRE} testifying by video link, seen on a courtroom screen in 2005" + SEM + "@@ANTONINO GIUFFRÈ",
  "empty_vault|An empty bank vault with open safe-deposit drawers" + SEM,
  "transcript|A typed testimony transcript on a table, " + ILEG,
  "ambrosiano_hq"],
 # N052 ninguém viu; os três contam o mesmo: o dinheiro era da máfia e ela o reclamou
 ["witness_screen|A witness screen in a courtroom with a silhouette behind it" + SEM,
  "transcript",
  "counting_machine",
  "farmhouse_table|Men in flat caps around a table in a Sicilian farmhouse at night, faces in shadow" + SEM],
 # N053 Cierre. La Cabina
 ["booth_exit",
  "nyc_1979_night",
  "phone_receiver"],
 # N054 a máfia o escondia; o dinheiro no banco de Calvi e no do Papa; Badalamenti e a testa
 ["palermo_alley_night",
  "ambrosiano_hq",
  "vatican_dome",
  "badalamenti",
  "forehead"],
 # N055 aforismo
 ["ledger_cap",
  "bank_safe"],
 # N056 pergunta final
 ["vatican_dome",
  "ior_tower",
  "booth_exit"],
]

_NOTXT = ", no lettering, no text, no letters, no numbers, no hex codes"
THUMBS = [
    {"id": "thumb-A", "prompt": "Ink graphic novel illustration: front view in slight perspective of an old medium-grey steel bank safe with a combination dial and a handle, rim light along its edges, on its front a large enamel coat of arms: a white papal tiara above two crossed keys, one golden yellow and one silver, a black Sicilian flat cap (coppola) resting on top of the safe, clearly separated from it by the rim light, plain dark slate-blue background, cold side light, right half of the frame empty, no people, no warm amber glow" + _NOTXT},
    {"id": "thumb-B", "prompt": "Ink graphic novel illustration: a single old bearer share certificate seen from the front, filling almost the whole frame, slightly tilted on a dark wooden desk, cream paper with a simple green guilloche border, in the center a large flat comic-style coat of arms of the Vatican on a dark green oval: a white papal tiara above two crossed keys, one flat yellow and one flat grey, bold black outlines, no embossing, no shine, no gold glow, below it two empty blank lines, no other text, no coupons, no ribbon, cold neutral light, no warm amber glow" + _NOTXT},
    {"id": "thumb-C", "prompt": "Ink graphic novel illustration: Palermo in 1979, daytime, cold neutral light: on the left a large Sicilian man seen from the waist up in three-quarter view, wearing a black flat cap (coppola), dark waistcoat and white shirt, his face half in the shadow of the cap brim, glancing back over his shoulder, one hand holding open a heavy weathered green wooden door of an old stone house, nothing on his shoulders; in the doorway behind him a smaller man in a grey suit stepping inside in profile, clutching to his chest a black leather briefcase bearing a flat comic-style Vatican coat of arms (white papal tiara above two crossed keys, one flat yellow, one flat grey); narrow Palermo street with laundry lines and green shutters in the background, pale cold sky in the upper right third left empty, no wounds, no weapons, no warm amber glow" + _NOTXT},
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
