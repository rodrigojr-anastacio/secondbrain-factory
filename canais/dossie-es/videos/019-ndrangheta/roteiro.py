#!/usr/bin/env python3
"""Fonte única do dossie-es 019 (La 'Ndrangheta): roteiro + planos. Gera SCRIPT.md, blocos.json, cenas.json, STORYBOARD.md e storyboard.json.
Uso: python3 roteiro.py (na pasta do vídeo). Geração copiada do 017-gulag.

Embalagem aprovada no crivo r3 (29/11/2026, EMBALAGEM.md/CRIVO.md):
  A/T1 "'NDRANGHETA: la mafia italiana que superó a la Cosa Nostra" + bota da Itália, Calábria vermelha, Sicília cinza (mapa-lugar, controle)
  B/T2 "Cómo la mafia italiana de Calabria echó raíces en América Latina" + bloco de mármore aberto com pacotes e estêncil da bota (objeto-simbolo)
  C/T3 "El Mafioso Italiano que Vivía como Brasileño en Uruguay | Expedientes de la 'Ndrangheta" + muro arrombado à noite, fuga (cena-acao)
Ângulo (ANGULO.md): la mafia italiana que echó raíces en América Latina (Medellín, Bogotá, São Paulo, Montevideo, Praia Grande);
hook = a fuga de Morabito da Cárcel Central (24/06/2019).

Sintaxe dos planos (campo s): "chave|prompt" nova · "chave" reuso · "chave#enq" reuso com enquadramento · + "@@TEXTO" rótulo.
"""
import json, math, re, sys
from pathlib import Path

WPS = 2.38           # palavras/s medidas no 001–015 (erro de 1–3%)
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
TITULO = "'NDRANGHETA: la mafia italiana que superó a la Cosa Nostra"
TITULOS = ("T1 'NDRANGHETA: la mafia italiana que superó a la Cosa Nostra / "
           "T2 Cómo la mafia italiana de Calabria echó raíces en América Latina / "
           "T3 El Mafioso Italiano que Vivía como Brasileño en Uruguay | Expedientes de la 'Ndrangheta")
PROMESSA = ("Cómo una mafia de pueblos de Calabria, sin hacer ruido, superó a la Cosa Nostra: porque sus hombres se fueron a vivir "
            "donde está la cocaína, en América Latina. Contada en 12 expedientes, empezando por el 'empresario brasileño' que se fugó "
            "por la azotea de una cárcel de Montevideo.")
sys.path.insert(0, str(Path.home() / "workspace/fabrica-youtube/canais/dossie-es/cta/inscricao"))
from inscricao import TEXTO as CTA_INSCRICAO

B = []
def cap(titulo): B.append({"cap": titulo})
def b(t, *s, card=None, ideia=False): B.append({"t": t, "s": list(s), "card": card, "ideia": ideia})

# ───────────────────────── HOOK ─────────────────────────
cap("Hook")
b("Montevideo, junio de dos mil diecinueve. De madrugada, tres presos abren un agujero en el techo de la Cárcel Central.", card="MONTEVIDEO, 2019")
b("Pasan al edificio de al lado. Según la vecina, de ochenta años, ella misma les abrió la puerta.")
b("Uno vivía en Uruguay como el brasileño Francisco Capeletto. Era Rocco Morabito, uno de los prófugos más buscados de Italia.")
b("Esta es TODA la historia de la 'Ndrangheta, la mafia italiana que superó a la Cosa Nostra. Y que echó raíces en América Latina.", ideia=True)

# ───────────────────────── 1. LA CUENTA ─────────────────────────
cap("1. La Cuenta")
b("La Cuenta. Roma, dos mil siete. La comisión antimafia del Parlamento italiano hace el recuento de los arrepentidos: los mafiosos que aceptaron hablar.", card="ROMA, 2007")
b("Son setecientos noventa y cuatro. De la Camorra napolitana, doscientos cincuenta y uno. De la Cosa Nostra siciliana, doscientos cuarenta y tres. De la 'Ndrangheta, solo cien.")
b("La 'Ndrangheta tiene sus raíces en el siglo diecinueve, en los pueblos de Calabria, la punta de la bota italiana. Su célula, la 'ndrina, se forma con parientes de sangre y con matrimonios entre clanes.")
b("Cien arrepentidos contra doscientos cuarenta y tres sicilianos: menos de la mitad. Según la Dirección Investigativa Antimafia, hoy es la organización criminal más poderosa de Italia. Y de esas familias salieron hombres que enviaron cocaína desde Bogotá escondida en bloques de mármol.")
b("Pero antes de la cocaína, el dinero llegó por otro delito. Y una madre decidió encadenarse ella misma.", ideia=True)

# ───────────────────────── 2. LAS CADENAS ─────────────────────────
cap("2. Las Cadenas")
b("Las Cadenas. Locri, Calabria, junio de mil novecientos ochenta y nueve. Una mujer del norte de Italia se encadena en la plaza del pueblo, delante de las cámaras.", card="LOCRI, 1989")
b("Se llama Angela Casella. Hace diecisiete meses, en Pavía, secuestraron a su hijo Cesare, de dieciocho años. Sus captores lo esconden en el Aspromonte, las montañas del sur de Calabria.")
b("Ella vino a desafiar a los secuestradores en su tierra. Cesare queda libre en enero de mil novecientos noventa, tras setecientos cuarenta y tres días.")
b("Desde los años setenta, los secuestros dejaban mucho dinero a los clanes calabreses. El caso más famoso fue el de John Paul Getty, nieto del magnate petrolero, en mil novecientos setenta y tres: lo retuvieron en Calabria.")
b("Según la comisión antimafia, el dinero de los secuestros financió camiones, máquinas y empresas de construcción. Y esas empresas ya existían cuando llegó la obra más grande de Calabria.", ideia=True)

# ───────────────────────── 3. LA SIDERÚRGICA ─────────────────────────
cap("3. La Siderúrgica")
b("La Siderúrgica. Gioia Tauro, mil novecientos setenta y cuatro. Para calmar una revuelta en Reggio, el gobierno italiano promete a Calabria una gran siderúrgica, con su puerto.", card="GIOIA TAURO, 1974")
b("Según el sociólogo Pino Arlacchi, las empresas de la obra ofrecen a las familias locales un tres por ciento para que las dejen trabajar. Las familias lo rechazan: quieren los subcontratos.")
b("La siderúrgica nunca se construye: Europa ya tenía acero de sobra. Lo que queda es el puerto.")
b("En mil novecientos noventa y cinco empieza a mover contenedores. Según la policía fiscal italiana, entre dos mil veintiuno y dos mil veintitrés se incautaron en sus muelles unas treinta y siete toneladas de cocaína.")
b("Pero en los años ochenta, los clanes de Reggio estaban en guerra entre ellos.", ideia=True)

# ───────────────────────── 4. EL PACTO ─────────────────────────
cap("4. El Pacto")
b("El Pacto. Reggio Calabria, septiembre de mil novecientos noventa y uno. Tras seis años de guerra entre clanes, los jefes firman un pacto.", card="REGGIO CALABRIA, 1991")
b("Según la comisión antimafia, aquella guerra dejó seiscientas veintiuna víctimas. Para evitar otra, crean un órgano por encima de las familias: la Provincia.")
b("Ocho meses después, el veintitrés de mayo de mil novecientos noventa y dos, la Cosa Nostra asesina al juez Giovanni Falcone con una bomba en la autopista de Capaci. Ese verano, Italia endurece la cárcel para los jefes mafiosos.")
b("Según InSight Crime, desde los años noventa los clanes calabreses empiezan a instalar a sus propios hombres en Colombia. Diez años después, su cocaína cruzaba el Atlántico disfrazada de piedra.", ideia=True)

# ───────────────────────── 5. EL MÁRMOL ─────────────────────────
cap("5. El Mármol")
b("El Mármol. Calabria, enero de dos mil cuatro. Los carabineros italianos cierran una investigación con nombre en clave: Decollo, despegue.", card="CALABRIA, 2004")
b("Según la investigación, la cocaína viajaba en bloques de mármol. Una empresa de Bogotá los enviaba a una marmolería de Nicotera, en Calabria. Entraban por el puerto de Gioia Tauro.")
b("Otra investigación italiana, según InSight Crime, apuntó más arriba: compradores ligados a la 'Ndrangheta le pagaban a Salvatore Mancuso, jefe paramilitar colombiano, unos tres mil dólares por kilo.")
b("El trece de mayo de dos mil ocho, Colombia extradita a Mancuso a Estados Unidos. Diecisiete días después, el Tesoro estadounidense pone a la 'Ndrangheta en su lista de narcotraficantes extranjeros.")
b("En Italia, su nombre todavía no estaba en el Código Penal. Y en el norte, sus jefes se reunían en un salón con el nombre de dos jueces asesinados por la mafia.", ideia=True)

# ───────────────────────── 6. EL BRINDIS ─────────────────────────
cap("6. El Brindis")
b("El Brindis. Paderno Dugnano, cerca de Milán. Treinta y uno de octubre de dos mil nueve. Una treintena de hombres cena en una mesa en forma de herradura.", card="PADERNO DUGNANO, 2009")
b("El salón es un centro social que lleva el nombre de Falcone y Borsellino, los jueces asesinados por la Cosa Nostra. Lo había inaugurado un año antes el hermano de Borsellino.")
b("Según los investigadores, esa noche eligen a su jefe en Lombardía y brindan por un antiguo jefe asesinado el año anterior. Los carabineros lo graban.")
b("En febrero de dos mil diez, un decreto pone por fin la palabra 'ndrangheta en el artículo del Código Penal sobre asociaciones mafiosas. En julio, dos operaciones coordinadas detienen a unas trescientas personas, entre Calabria y Lombardía.")
b("Pero la cocaína no se compraba en Milán. Se compraba en Colombia. Y allí la policía empezaba a detener a italianos.", ideia=True)

# ───────────────────────── 7. LOS EMISARIOS ─────────────────────────
cap("7. Los Emisarios")
b("Los Emisarios. Colombia, dos mil trece. En seis meses, la policía detiene a varios hombres que la revista Semana llama emisarios de la mafia italiana.", card="COLOMBIA, 2013")
b("Uno, en Bogotá, trabajaba para la Cosa Nostra. Otros dos, según Semana, para la 'Ndrangheta: el italoargentino Domenico Trimboli, en el barrio Laureles de Medellín, y Santo Scipione, en una finca de Santa Fe de Antioquia.")
b("En julio, en un centro comercial de Bogotá, detienen a un hombre con documentos venezolanos a nombre de Silvano Martino. Es Roberto Pannunzi, romano de madre calabresa, buscado por la justicia italiana.")
b("Pero la red no dependía de un solo hombre. En Brasil, los pagos se hacían en las mesas de un centro comercial.", ideia=True)

# ───────────────────────── 8. LAS MESAS ─────────────────────────
cap("8. Las Mesas")
b("Las Mesas. São Paulo, marzo de dos mil catorce. La Policía Federal de Brasil cierra la operación Monte Pollino, abierta a petición de Italia.", card="SÃO PAULO, 2014")
b("Según la investigación, la cocaína llegaba de Perú y Bolivia. Se guardaba cerca de Campinas y salía por el puerto de Santos, con ayuda de al menos dos trabajadores sobornados.")
b("Los pagos a los intermediarios se hacían en las zonas de comida de centros comerciales de São Paulo. En un año, entre Brasil y Europa, se incautaron más de mil trescientos kilos.")
b("En noviembre, según la prensa brasileña, la Policía Federal vincula por primera vez con la 'Ndrangheta al Primer Comando de la Capital, el PCC. El caso: más de tres toneladas de cocaína boliviana por Santos.")
b("Para entonces, uno de los prófugos más buscados de Italia llevaba más de una década en Uruguay. Con documentos brasileños.", ideia=True)
b(CTA_INSCRICAO, ideia=True)

# ───────────────────────── 9. EL HOTEL ─────────────────────────
cap("9. El Hotel")
b("El Hotel. Montevideo, septiembre de dos mil diecisiete. Según el diario El Observador, un hombre que se presenta como empresario brasileño de la soja discute con su esposa. Se va a dormir a un hotel del centro.", card="MONTEVIDEO, 2017")
b("Los hoteles uruguayos reportan a sus huéspedes al Ministerio del Interior. Y la policía ya había pedido a Italia las huellas dactilares de ese hombre. Francisco Capeletto era Rocco Morabito, calabrés, prófugo desde mil novecientos noventa y cuatro.")
b("Italia lo había condenado a treinta años por tráfico de cocaína. Según la prensa, vivía en Punta del Este desde comienzos de los años dos mil.")
b("En la Cárcel Central espera la extradición. En junio de dos mil dieciocho, según El Observador, un informe de inteligencia describe un plan de fuga por el techo. Dice que Morabito ofrecía ochenta mil dólares a quien lo ayudara.")
b("Un año después, la fuga ocurre tal como decía el informe. Por el escándalo renuncia el director de cárceles. Y dos semanas más tarde, en Brasil, otra captura: la policía tuvo que pesar el dinero.", ideia=True)

# ───────────────────────── 10. LA BALANZA ─────────────────────────
cap("10. La Balanza")
b("La Balanza. Praia Grande, en la costa de São Paulo, ocho de julio de dos mil diecinueve. La Policía Federal entra en una casa de lujo con cámaras en cada entrada.", card="PRAIA GRANDE, 2019")
b("Detiene a Nicola Assisi y a su hijo Patrick, prófugos de la justicia italiana. Según la prensa italiana, había pasaportes falsos y tanto efectivo que lo pesaron en vez de contarlo: unos veinte kilos de billetes.")
b("Según InSight Crime, Assisi era un intermediario que conectaba a proveedores sudamericanos con grupos como el PCC.")
b("En dos mil veintitrés, según la agencia europea Eurojust, la 'Ndrangheta cambiaba armas de Pakistán por cocaína del PCC.")
b("Mientras los clanes mandaban gente al otro lado del océano, en Calabria un juez se preguntó qué pasaba con los hijos.", ideia=True)

# ───────────────────────── 11. LOS HIJOS ─────────────────────────
cap("11. Los Hijos")
b("Los Hijos. Reggio Calabria, dos mil doce. El juez de menores Roberto Di Bella empieza a dictar una medida nueva: alejar de sus familias a menores criados en hogares de la 'Ndrangheta.", card="REGGIO CALABRIA, 2012")
b("No es un castigo, insiste: es protección. Desde los once años, los envían a vivir lejos de Calabria. Según el diario Il Sole 24 Ore, hasta dos mil diecinueve fueron alejados unos setenta.")
b("Algunas mujeres que rompieron con la familia lo pagaron caro. Lea Garofalo fue asesinada en Milán en dos mil nueve; la justicia italiana condenó a su expareja.")
b("Según Di Bella, cerca de ocho de cada diez chicos alejados no cometieron delitos al llegar a adultos. En julio de dos mil veintiséis, el Senado italiano aprueba el programa como ley: Libres de elegir.")
b("Es una apuesta contra la regla de la familia: si la familia no habla, que los hijos puedan irse. Pero fuera de Italia, los nombres seguían sumándose en otra lista.", ideia=True)

# ───────────────────────── 12. LA LISTA ─────────────────────────
cap("12. La Lista")
b("La Lista. Bogotá, once de julio de dos mil veinticinco. La policía colombiana detiene a Giuseppe Palermo, alias Peppe. Según las autoridades, era el jefe de la 'Ndrangheta para América Latina.", card="BOGOTÁ, 2025")
b("Según la prensa colombiana, vivía en Bogotá desde dos mil veintitrés, con un restaurante de quesos como fachada.")
b("En noviembre de dos mil veintiséis, el Tesoro de Estados Unidos vuelve a sancionar a la 'Ndrangheta. Según el Tesoro, opera en más de ochenta países. Y la vincula con el Cártel de Sinaloa, el Cártel Jalisco Nueva Generación y el Clan del Golfo.")
b("Las listas cuentan países. Pero cómo llega la 'Ndrangheta a esos países se entiende mejor en una puerta de Montevideo.", ideia=True)

# ───────────────────────── CIERRE ─────────────────────────
cap("Cierre. La Puerta")
b("La Puerta. Montevideo, junio de dos mil diecinueve. Según la vecina, ella misma abre la puerta de la calle a tres desconocidos. Uno de ellos es Rocco Morabito.", card="MONTEVIDEO, 2019")
b("Dos años después lo encuentran en João Pessoa, en Brasil, en el mismo edificio que otro prófugo de la 'Ndrangheta. Hoy cumple condena en Italia.")
b("Francisco Capeletto, brasileño. Silvano Martino, venezolano. Un italiano con un restaurante de quesos en Bogotá. Dos nombres falsos y una fachada, en tres países. La 'Ndrangheta no conquistó América Latina: se mudó a ella. Con otro nombre en la puerta.", ideia=True)
b("Y tú, ¿habías oído hablar de la 'Ndrangheta en tu país? Déjalo en los comentarios.")

# ───────────────────────── STORYBOARD ─────────────────────────
SEM = ", no lettering anywhere, every sign blank"
NOFLAG = ", no flags"
FAR = ", seen from far away, no bodies, no blood"
ILEG = "the writing only as faint completely illegible blurred lines, no readable letters"
MAPA = "flat scan of an old printed paper map seen from directly above, muted colors, only coastlines, rivers and terrain shading, completely blank: no labels, no text, no letters, no pins, no markers, no arrows, no table, no frame, no ocean names"
# Personagens ("resembling", nunca foto; roupa civil sem insígnias; adultos realistas)
MORAB = "a stocky Calabrian man of about fifty in 2019 resembling Rocco Morabito, short greying dark hair, heavy jaw, deep-set tired eyes, plain dark polo shirt"
CAPEL = "a stocky man of about forty-eight in 2017 resembling Rocco Morabito posing as a wealthy South American businessman, short dark hair going grey, tanned, crisp pale linen shirt, sunglasses pushed up on his head"
MORA94 = "a Calabrian man of about twenty-eight in 1994 resembling a young Rocco Morabito, thick dark hair, sideburns, dark leather jacket"
ANGELA = "a woman of about fifty in 1989 resembling Angela Casella, short brown hair, plain dark dress, determined weathered face"
PANN = "an elderly man of about sixty-five in 2013 resembling Roberto Pannunzi, white hair, thin glasses, tanned"
ASSISI = "a man of about sixty in 2019 resembling Nicola Assisi, short grey hair, tanned heavy face, plain open-collar shirt"
DIBELLA = "an Italian juvenile judge of about fifty in 2012 resembling Roberto Di Bella, short greying hair, thin glasses, dark suit and tie"
FALCONE = "an Italian magistrate of about fifty-three in 1992 resembling Giovanni Falcone, receding dark hair, strong brow, dark suit and tie"
MANCUSO = "a Colombian man of about forty-three in 2008 resembling Salvatore Mancuso, dark thick hair, trimmed moustache, plain olive shirt without any insignia"
PALERMO = "an Italian man of about fifty in 2025 resembling Giuseppe Palermo, round face, short dark hair, light jacket"
LEA = "a woman of about thirty-five in 2008 resembling Lea Garofalo, long dark hair, serious eyes, simple dark top"
ARLA = "an Italian sociologist of about thirty-five in 1986 resembling Pino Arlacchi, dark hair, moustache, jacket without tie"

SB = [
 # N001 Montevideo 2019: tres presos abren un agujero en el techo de la Cárcel Central
 ["carcel_central|The old grey Central Prison of Montevideo seen from the street at night, a tall multi-storey building in the middle of the city centre, flat roof with a low parapet, a taller apartment building right next to it, street lamps, no people" + SEM + NOFLAG,
  "roof_hole|The flat tar roof of an old city building at night with a jagged hole in the roof surface, three small dark figures crouching beside it, seen from the neighbouring rooftop far away" + FAR + SEM + "@@CÁRCEL CENTRAL",
  "neighbor_roof|The roof of the neighbouring apartment building at night, a small rooftop door standing open and a metal ladder against the parapet, the lights of Montevideo below" + SEM + NOFLAG],
 # N002 la vecina de 80 años les abrió la puerta
 ["neighbor_old|An elderly woman of about eighty in a house dress and cardigan standing in the open doorway of an old Montevideo apartment building at night, one hand on the door, looking out calmly" + SEM,
  "open_door_night|Close view of a heavy wooden street door of an old building open a hand's width, warm light from the hallway spilling onto the wet pavement at night" + SEM,
  "mvd_street_night|A quiet narrow street in the old centre of Montevideo at night, closed shops with blank shutters, parked cars, a single street lamp" + SEM + NOFLAG],
 # N003 vivía como el brasileño Francisco Capeletto; Rocco Morabito, prófugo
 [f"capeletto_terrace|{CAPEL} sitting at a terrace table by the sea in Punta del Este, a glass of juice in front of him, relaxed" + SEM + NOFLAG,
  f"morabito_corridor|{MORAB}, a heavier and more tired face, standing in a dim prison corridor at night looking toward the camera" + SEM + "@@ROCCO MORABITO",
  "police_corkboard|A corkboard in an Italian police office with rows of blank black and white portrait sheets pinned in a grid, red thread between some of them, a desk lamp" + SEM],
 # N004 frase-ancla: TODA la historia de la 'Ndrangheta; la mafia que superó a la Cosa Nostra; América Latina
 ["dossier_desk|A thick brown cardboard dossier on a dark desk under a green lamp, a red rubber stamp beside it, a few loose photographs without visible faces" + SEM,
  "italy_map|" + MAPA + ", showing the whole of Italy from the Alps to Sicily with the Mediterranean around it, Calabria the toe of the boot clearly visible in the south",  # o código desenha: pino/mancha vermelha na Calábria (ponta da bota) e Sicília em cinza
  "southamerica_map|" + MAPA + ", showing the whole of South America with the Caribbean at the top and the Atlantic on the right, Colombia, Brazil and Uruguay clearly visible",  # o código desenha pinos: Colombia (Bogotá), Brasil (São Paulo), Uruguay (Montevideo)
  "archive_shelf|A long wall of grey archive shelves full of identical brown dossiers in a dim records room, a single lamp, a ladder" + SEM],
 # N005 Roma 2007: comisión antimafia, recuento de arrepentidos
 ["rome_2007|A Roman street of ochre palazzi in autumn 2007, a few cars and scooters, the dome of a church in the distance" + SEM + NOFLAG,
  "hearing_room|A large hearing room of the Italian Parliament with a horseshoe of wooden desks and microphones, empty chairs, tall windows, a few commissioners seated in the distance" + SEM + NOFLAG + "@@COMISIÓN ANTIMAFIA",
  "witness_chair|An empty witness chair facing a long table with a single microphone, a glass of water and a thick folder, soft overhead light" + SEM,
  "folders_cart|A metal archive cart loaded with hundreds of thick plain dossiers in grey folders, wheeled down a parliament corridor" + SEM],
 # N006 794 arrepentidos: Camorra 251, Cosa Nostra 243, 'Ndrangheta 100
 ["naples_bay|The bay of Naples with Vesuvius in the haze and old apartment blocks on the waterfront, evening light" + SEM + NOFLAG,
  "palermo_street|A busy old street in Palermo with baroque church facades, balconies with laundry and small three-wheeled trucks" + SEM + NOFLAG,
  "calabria_village_hills|A small village of stone houses clinging to a dry hillside in Calabria with the sea far below, a bell tower, late afternoon" + SEM,
  "piles_three|Three stacks of paper folders of very different heights on a long wooden table, the tallest and the middle one clearly higher than the third, seen from the side in a plain office" + SEM],
 # N007 raíces siglo XIX en pueblos de Calabria; la 'ndrina: parientes y matrimonios entre clanes
 ["calabria_map|" + MAPA + ", showing the toe of Italy: Calabria seen from above with the Tyrrhenian Sea on the left, the Ionian Sea on the right and the tip of Sicily across the strait",  # o código desenha pinos: Locri, Reggio Calabria, Gioia Tauro, Nicotera, Aspromonte (região)
  "village_lane|A narrow stone lane of a Calabrian mountain village in the 1800s, a donkey with baskets, women in dark shawls in the doorways" + SEM,
  "family_table|A large rustic family table in a stone farmhouse kitchen in Calabria, three generations of men and women seated eating together, oil lamp, seen from the end of the table" + SEM,
  "wedding_plaza|A wedding procession in a small Calabrian village square, the bride and groom in the middle surrounded by two large groups of relatives, seen from far away" + FAR + SEM,
  "farm_courtyard_men|Six men in dark waistcoats and flat caps seated in a circle on stools in a farmhouse courtyard, olive trees behind, talking quietly, seen from above and far" + SEM],
 # N008 100 contra 243; DIA: la más poderosa; mármol desde Bogotá
 ["piles_compare|Two stacks of paper folders on a table, one tall and one just under half its height, a pencil between them, plain office light" + SEM,
  "antimafia_office|An Italian anti-mafia investigators' office with a wall map of Europe, desks heaped with folders, a window onto a grey city" + SEM,
  "bogota_skyline|The skyline of Bogotá in the 2000s with brick high-rises, the green Andes mountains rising right behind the city, low clouds" + SEM + NOFLAG,
  "marble_block_saw|A workshop with a huge white marble block on a cutting table, a diamond saw and white dust in the air, plastic-wrapped packages stacked at the side" + SEM,
  "cargo_ship_sea|A large container ship crossing a dark open sea under a heavy sky, seen from far away" + SEM + NOFLAG],
 # N009 antes de la cocaína, otro delito; una madre decidió encadenarse
 ["ransom_bag|A plain dark suitcase left on a dirt road at night under a single hanging lamp in a mountain landscape, nobody around" + SEM,
  "chain_stone|A heavy iron chain with a padlock coiled on a stone bench in a small square at midday, empty square behind it" + SEM,
  "mother_back|A woman of about fifty in a plain dark dress seen from behind walking determinedly into a sunlit Calabrian town square, a small suitcase in her hand" + SEM],
 # N010 Locri 1989: Angela Casella se encadena en la plaza
 ["locri_plaza|The main square of Locri, a Calabrian coastal town in June 1989, low pastel buildings, a fountain, cafe tables, strong summer light" + SEM + NOFLAG,
  f"angela_chained|{ANGELA} sitting on the steps of the fountain in the square with a chain wound around her waist locked to the iron railing, looking straight ahead, composed" + SEM + "@@ANGELA CASELLA",
  "tv_cameras|A 1980s television crew with a large shoulder camera and a boom microphone filming a woman in a square, seen from behind" + SEM,
  "cafe_men_watch|Old men in flat caps at cafe tables on a Calabrian square watching in silence toward the middle of the square, coffee cups, 1989" + SEM],
 # N011 hijo Cesare 18 años secuestrado en Pavía; Aspromonte
 ["pavia_street|A street in the town of Pavia in northern Italy in 1987, brick arcades and the old covered bridge over the river Ticino in the mist" + SEM + NOFLAG,
  "boy_room|A teenage boy's bedroom with an unmade bed, school books, a bicycle against the wall and a poster of a football team, no one in the room, morning light" + SEM,
  "aspromonte_peaks|The rugged Aspromonte mountains in southern Calabria, steep forested ridges and bare rock under a cloudy sky, no houses" + SEM + "@@ASPROMONTE",
  "aspromonte_cave|The dark mouth of a cave on a steep Aspromonte hillside among boulders and scrub, a lone shepherd with a few goats very far in the distance" + FAR + SEM],
 # N012 ella desafía a los secuestradores; Cesare libre enero 1990; 743 días
 ["angela_speaks|A woman of about fifty standing on the steps of a square addressing a crowd with her hand raised, a megaphone at her side, Calabrian buildings behind" + SEM,
  "hill_road_dawn|A young man of about twenty walking down a mountain track at dawn toward a paved road where a car is waiting, thin and tired, seen from far away" + FAR + SEM,
  "wall_tally|A rough stone wall with a great many tally marks scratched in groups of five, cold light from one side" + SEM],
 # N013 años setenta: secuestros; Getty 1973 en Calabria
 ["getty_mansion|A grand Roman villa with a long gravel drive and iron gates in 1973, press photographers waiting at the gate, grey day" + SEM + NOFLAG,
  "oil_pumpjacks|A field of oil pumpjacks on a dry plain at sunset, a large oil derrick in the distance" + SEM,
  "clan_cafe_70s|Several men in dark jackets and flat caps sitting at a bar table in a small Calabrian town in the 1970s, a Fiat 500 parked outside, smoke from cigarettes" + SEM,
  "hut_aspromonte|A rough shepherd's stone hut deep in the Aspromonte forest, a thin line of smoke, mist among the trees, seen from far away" + FAR + SEM,
  "lire_stacks|Stacks of old 1970s banknotes tied with rubber bands on a rough wooden table beside a plain paper bag" + SEM],
 # N014 dinero de secuestros: camiones, máquinas, empresas de construcción
 ["dump_trucks|A row of battered 1970s dump trucks parked in a dusty yard in Calabria, an orange grove behind, evening" + SEM,
  "excavators_yard|Two yellow excavators and a concrete mixer in a rural construction yard in southern Italy in the late 1970s, a small brick office shed" + SEM,
  "small_firm|A small family construction firm's site with piles of bricks, cement bags and a pickup, two workers in overalls, new apartment blocks half built behind" + SEM,
  "gioia_plain_70s|A vast flat plain of orange and olive groves along the Tyrrhenian coast of Calabria in the 1970s, a surveyor with a tripod in the foreground, empty beach and sea behind" + SEM],
 # N015 Gioia Tauro 1974: revuelta de Reggio; siderúrgica y puerto
 ["reggio_revolt|A street barricade of burning tyres in Reggio Calabria in 1970, columns of black smoke seen from far away with the Strait of Messina and the Sicilian coast in the haze" + FAR + SEM + "@@REGGIO CALABRIA, 1970",
  "palazzo_rome|The facade of a Roman government palace with tall columns and tall windows, a few black cars outside, grey autumn day, 1974" + SEM + NOFLAG,
  "steel_model|An architect's scale model of a giant steel plant with tiny chimneys and railways on a large table in a ministry hall, men in suits leaning over it" + SEM,
  "gioia_survey|Government surveyors with wooden stakes and rolls of plans marking out a huge empty plain beside the sea near Gioia Tauro in 1974" + SEM],
 # N016 Arlacchi: 3% para dejar trabajar; las familias lo rechazan; subcontratos
 [f"arlacchi_desk|{ARLA} sitting at a desk in a university office with piles of papers, a window onto a Calabrian hillside" + SEM + "@@PINO ARLACCHI",
  "contractors_hut|Three engineers in hard hats and suits in a construction site hut with plans pinned to the wall, one holding a plain envelope" + SEM,
  "envelope_table|A plain blank envelope pushed across a bare table from one hand to another, only the hands visible, harsh lamp light" + SEM,
  "families_refuse|Several men in dark jackets standing with arms crossed in front of a construction fence at a vast empty site, seen from far away" + FAR + SEM],
 # N017 la siderúrgica nunca se construye; Europa tenía acero de sobra; queda el puerto
 ["steel_empty_lot|A huge cleared field with unfinished concrete foundations, rusting rebar and a single idle crane, weeds growing, grey sky" + SEM,
  "steel_mill_europe|A busy European steel mill with tall chimneys, glowing furnaces and stacks of steel coils on a freight yard, dusk" + SEM,
  "gioia_survey#médio-esq"],
 # N018 1995 contenedores; 37 toneladas entre 2021 y 2023
 ["gioia_port_aerial|The container port of Gioia Tauro seen from a height, rows of gantry cranes along the quay, stacks of colourful containers, the Tyrrhenian Sea and Calabrian mountains behind" + SEM + NOFLAG,
  "containers_stack|Walls of stacked shipping containers in a port yard seen from the ground between two rows, a straddle carrier passing, low sun" + SEM,
  "customs_inspect|Customs officers in plain dark jackets with no lettering opening the doors of a shipping container with a torch in a port yard at night" + SEM,
  "packages_table|Rows of tightly wrapped rectangular packages in plain brown tape lined up on a long metal table, no markings, harsh light" + SEM,
  "gioia_plain_70s#detalhe-alto"],
 # N019 en los ochenta los clanes de Reggio estaban en guerra
 ["reggio_strait_80s|A quiet narrow street of Reggio Calabria in the early 1980s with shuttered shops and one parked Fiat, early morning, a glimpse of the Strait of Messina at the end of the street" + SEM,
  "clan_cafe_70s#médio-dir"],
 # N020 Reggio 1991: pacto
 ["reggio_seafront|The seafront promenade of Reggio Calabria in 1991 with palms, a ferry crossing the Strait of Messina and the Sicilian coast and Etna very far in the haze" + SEM + NOFLAG,
  "farmhouse_table_men|Many men in dark jackets seated around a long table in a plain farmhouse room, glasses of wine, seen from behind and from far away, low window light" + SEM,
  "handshake_close|Two hands clasped across a bare wooden table in a sober close-up, rolled sleeves, nobody's face visible" + SEM],
 # N021 621 víctimas; la Provincia por encima de las familias
 ["street_memorial|A Calabrian street corner with small bunches of flowers and a lit candle on a wall, nobody around, late afternoon" + SEM,
  "pyramid_board|A blackboard in a bare room with a simple chalk pyramid diagram of empty boxes, one box at the top above the rest, no letters" + SEM,
  "farmhouse_table_men#detalhe-alto"],
 # N022 Capaci 1992; Falcone; cárcel dura
 ["capaci_smoke|The motorway near Capaci in Sicily on a bright May day, a column of black smoke rising from the road far in the distance, mountains and the sea on the right" + FAR + SEM,
  f"falcone_portrait|{FALCONE} looking straight ahead, serious, an office window with Palermo behind him" + SEM + "@@GIOVANNI FALCONE",
  "palermo_sheets|A silent crowd on a Palermo street in 1992 with white bedsheets hung from the balconies of the buildings, seen from far away" + SEM,
  "prison_tower|A concrete high-security prison with a watchtower and a double fence seen from outside at dusk, grey sky" + SEM + NOFLAG,
  "cell_corridor|A long empty corridor of heavy steel cell doors in a modern prison, cold fluorescent light" + SEM],
 # N023 desde los noventa, hombres en Colombia; la cocaína cruza el Atlántico disfrazada de piedra
 ["atlantic_map|" + MAPA + ", showing the Atlantic Ocean between Italy and the Mediterranean on the right and the northern coast of South America with Colombia on the left",  # o código desenha: arco vermelho Bogotá/Colômbia → Gioia Tauro/Calábria, pinos nos dois
  "arrival_bogota|A man in a pale linen suit with a small suitcase walking across the tarmac toward a Bogotá airport terminal in the 1990s, Andes mountains behind" + SEM,
  "stone_crate|Slabs of grey and white stone packed upright in a big wooden shipping crate on a pallet in a warehouse" + SEM,
  "containers_stack#detalhe-alto"],
 # N024 Calabria 2004: Decollo
 ["calabria_dawn_raid|Unmarked police cars with blue lights standing on a narrow street of a Calabrian town at dawn, officers small in the distance" + FAR + SEM + NOFLAG,
  "nicotera_coast|The hill town of Nicotera crowning a cliff above the Tyrrhenian Sea, whitewashed houses, olive trees, January light" + SEM + NOFLAG + "@@NICOTERA",
  "decollo_file|A thick dossier with a plain blank cover lying on a table covered with maps and photographs, a red paper tab on the cover" + SEM],
 # N025 bloques de mármore Bogotá → Nicotera; Gioia Tauro
 ["bogota_warehouse|A marble warehouse on the edge of Bogotá with large white blocks on pallets, a forklift, green mountains behind" + SEM + NOFLAG,
  "marmoleria_nicotera|A stone-cutting yard in southern Italy with big marble blocks stacked in rows, a gantry crane and white dust on the ground" + SEM,
  "marble_block_saw#médio-esq",
  "gioia_port_aerial#médio-dir"],
 # N026 Mancuso; 3.000 dólares por kilo
 [f"mancuso_portrait|{MANCUSO} standing before dense tropical forest, arms crossed, serious" + SEM + "@@SALVATORE MANCUSO",
  "ranch_meeting|Four men around a table on the veranda of a Colombian ranch house, two of them in pale Italian-cut jackets and two in farm clothes, a map spread on the table, seen from far away" + FAR + SEM,
  "dollar_stacks|Stacks of hundred-dollar bills wrapped in rubber bands piled on a table beside a plain digital scale, harsh light" + SEM,
  "packages_table#detalhe-centro"],
 # N027 extradición 13 mayo 2008; Tesoro de EE.UU.
 ["extradition_plane|A plain white jet on a Bogotá airfield at dawn with a few vehicles beside it, a steel airstair, officers in plain dark vests very small in the distance" + FAR + SEM + NOFLAG,
  "treasury_dc|The neoclassical facade of the US Treasury building in Washington with its long colonnade on a clear spring day" + SEM + NOFLAG + "@@WASHINGTON",
  "list_desk|A long typed list of names on a desk with a red approval stamp and a pen, " + ILEG,
  "mancuso_portrait#médio-esq"],
 # N028 Código Penal sin su nombre; salón con el nombre de dos jueces
 ["penal_code_book|A thick Italian law code bound in dark cloth with a ribbon bookmark, closed on a desk beside a brass lamp, no title, no lettering",
  "lombardy_fog|A foggy Lombard plain in winter with rows of poplars and a distant bell tower, a lone road" + SEM,
  "social_center_facade|The plain facade of a community social centre in a Lombard suburb, a covered entrance, bicycles outside, a blank plaque on the wall" + SEM + NOFLAG,
  "hall_two_frames|Two framed portraits of two men in dark suits side by side on the wall of an empty community hall, plain frames, chairs stacked below" + SEM],
 # N029 Paderno Dugnano 2009: cena en mesa en herradura
 ["paderno_hall|A community hall in a Milan suburb with a horseshoe-shaped table where about thirty men in dark shirts and jackets sit eating, paper festive banners without any writing on the walls" + SEM + NOFLAG,
  "social_center_facade#médio-dir",
  "toast_glasses|Close view of many raised wine glasses clinking over a long table covered with white paper, hands only" + SEM + "@@LA CENA",
  "carabinieri_van|An unmarked plain white van parked across the street from a hall at night, its side window slightly open, seen from far away" + FAR + SEM],
 # N030 centro Falcone y Borsellino; inaugurado por el hermano de Borsellino
 ["ribbon_cut|An older grey-haired man in a dark suit cutting a ribbon across the entrance of a new community hall with large scissors, a small crowd applauding, spring 2008" + SEM,
  "hall_empty|The empty interior of a community hall with chairs stacked, a horseshoe of tables folded against the wall, daylight from high windows" + SEM,
  "hall_two_frames#detalhe-centro",
  "lombardy_fog#detalhe-alto"],
 # N031 eligen jefe en Lombardía; brindan por antiguo jefe; carabineros graban
 ["boss_toast|An older man of about seventy in a dark suit at the head of a long table raising a glass, guests seated down both sides, seen from the far end of the room" + SEM,
  "hidden_mic|Close view of a tiny microphone hidden inside a ceiling lamp fitting above a table, wire running into the ceiling" + SEM,
  "surveillance_room|A dim police surveillance room with a desk, headphones, a reel-to-reel recorder and a monitor showing a dark grainy room, an officer's back" + SEM],
 # N032 decreto feb 2010; julio ~300 detenidos
 ["decree_paper|A single typed government decree on a desk with a round red stamp and a fountain pen, " + ILEG,
  "penal_code_book#detalhe-alto",
  "dawn_raid_lights|A road in Lombardy at dawn with rows of unmarked police vehicles with blue lights flashing, officers small in the distance" + FAR + SEM + NOFLAG,
  "calabria_dawn_raid#médio-dir",
  "milan_court|The imposing facade of the Palace of Justice of Milan with its wide steps, a few lawyers in black robes small on the steps, overcast" + SEM + NOFLAG],
 # N033 cocaína se compraba en Colombia; policía empezaba a detener a italianos
 ["coca_hillside|A steep green Andean hillside of coca bushes in rows with a farmer's hut and low clouds, a single worker very far away" + FAR + SEM,
  "bogota_street_police|Plain pickup trucks and a few officers in plain dark vests on a Bogotá street of brick buildings, a closed shop, late morning" + SEM + NOFLAG,
  "arrival_bogota#médio-dir"],
 # N034 Colombia 2013: emisarios
 ["bogota_downtown|The centre of Bogotá in 2013 with brick towers, buses and a crowded avenue, the Andes mountains rising behind the city" + SEM + NOFLAG,
  "magazine_kiosk|A Bogotá newsstand with stacks of glossy weekly news magazines with blank covers, a vendor in a cap" + SEM,
  "detained_far|Three men in light jackets walking beside plainclothes officers across a plaza toward a building, seen from far away" + FAR + SEM + NOFLAG],
 # N035 Bogotá Cosa Nostra; Trimboli Laureles; Scipione Santa Fe de Antioquia
 ["bogota_apartment|A modern apartment tower in a Bogotá neighbourhood, balconies with plants, the Andes behind, an unmarked police car parked below" + SEM + NOFLAG,
  "trimboli_portrait|A man of about fifty in a plain polo shirt, thinning dark hair, seated in a police office looking down, daylight from a window" + SEM + "@@DOMENICO TRIMBOLI",
  "laureles_street|A leafy residential street in the Laureles district of Medellín with mid-rise apartment buildings, palms and trees, motorbikes parked" + SEM + NOFLAG + "@@LAURELES, MEDELLÍN",
  "finca_antioquia|A country finca with a long veranda and tiled roof among dry hills near the colonial town of Santa Fe de Antioquia, cattle in a field" + SEM + NOFLAG + "@@SANTA FE DE ANTIOQUIA",
  "scipione_portrait|A man of about fifty-five in a plain work shirt and hat, grey stubble, standing in the yard of a finca looking at the camera" + SEM],
 # N036 julio, centro comercial de Bogotá; Silvano Martino; Pannunzi
 ["bogota_mall|The atrium of a modern shopping centre in Bogotá with escalators, shoppers and glass roof, bright afternoon" + SEM,
  f"pannunzi_portrait|{PANN} in a casual jacket walking across a shopping centre atrium looking over his shoulder" + SEM + "@@ROBERTO PANNUNZI",
  "fake_passport|A plain dark passport booklet lying open on a table to a page with a small blank photo and blank lines, no emblem, no lettering, no numbers",
  "mall_arrest|Two plainclothes officers walking an older man in a light jacket out of a shopping centre entrance, seen from far away" + FAR + SEM + NOFLAG],
 # N037 la red no dependía de un solo hombre; Brasil, pagos en mesas de un centro comercial
 ["corkboard_threads|A large corkboard in an investigators' room with many blank photographs joined by tangled red threads, a dozen pins, a desk lamp" + SEM,
  "sao_paulo_skyline|The huge skyline of São Paulo with endless high-rises under a hazy sky, a motorway crossing the foreground" + SEM + NOFLAG,
  "corkboard_threads#médio-dir"],
 # N038 São Paulo 2014: Monte Pollino
 ["pf_building_sp|Plain white vans parked outside a modern federal police building in São Paulo, officers in plain dark vests with no lettering standing by, early morning" + SEM + NOFLAG,
  "briefing_board|A whiteboard in a police briefing room with blank photographs, arrows and a map of Brazil's coast, officers seated listening" + SEM + "@@MONTE POLLINO",
  "decree_paper#detalhe-centro"],
 # N039 cocaína de Perú y Bolivia; Campinas; Santos; dos trabajadores sobornados
 ["andes_truck|A lone truck on a dusty highland road in Bolivia with brown mountains and a huge empty sky, the upper right of the image clear sky" + FAR + SEM,
  "campinas_warehouse|A big plain industrial warehouse in the Campinas region with trucks parked at loading docks, flat red earth and eucalyptus, midday" + SEM + NOFLAG + "@@CAMPINAS",
  "santos_port|The port of Santos in Brazil with rows of cranes, stacked containers and green hills behind, hazy morning" + SEM + NOFLAG + "@@SANTOS",
  "envelope_table#médio-dir"],
 # N040 pagos en zonas de comida; más de 1.300 kg incautados
 ["foodcourt_sp|A packed food court of a São Paulo shopping centre at lunchtime, crowds with trays at long tables, tall glass windows, blank signs above every counter" + SEM,
  "two_men_table|Two men in casual clothes sitting at a food court table, one sliding a paper shopping bag across to the other, seen from a side angle, faces turned away" + SEM,
  "cash_shopping_bag|A paper shopping bag from a shopping centre half open showing bundles of banknotes, set on a plastic chair" + SEM,
  "packages_table#médio-dir"],
 # N041 nov 2014: PF vincula PCC con 'Ndrangheta; 3 toneladas por Santos
 ["pf_press_table|A press conference table with many microphones and a plain blue backdrop without any lettering, federal police officers in plain dark vests seated" + SEM,
  "pcc_yard|A crowded São Paulo state prison yard seen from the watchtower, hundreds of men in white T-shirts standing in rows, concrete walls" + FAR + SEM,
  "pallets_packages|Wooden pallets stacked high with wrapped packages in a warehouse, a forklift, officers' torch lights sweeping from far away" + FAR + SEM,
  "santos_port#médio-dir",
  "containers_stack#detalhe-baixo"],
 # N042 Uruguay desde hacía una década con documentos brasileños
 ["punta_beach|The long beach and pine-covered peninsula of Punta del Este in summer with a few sun umbrellas and yachts, calm sea" + SEM + NOFLAG,
  "fake_passport#detalhe-centro",
  "capeletto_terrace#médio-dir"],
 # N043 CTA de inscripción (2 planos calmos de reuso del expediente 8)
 ["campinas_warehouse#detalhe-baixo",
  "andes_truck#médio-esq"],
 # N044 Montevideo 2017: hotel; empresario de soja
 ["mvd_hotel|An art-deco hotel facade in the centre of Montevideo at dusk with a lit blank awning, wet street and a few parked cars" + SEM + NOFLAG,
  "hotel_reception|A hotel reception desk in Montevideo with a clerk behind it and a guest at the counter seen from behind with a small bag, brass lamps, night" + SEM,
  "couple_argue|A man in a crisp light shirt and a woman arguing in a modern living room seen through the door from the hallway, tense postures, evening light" + SEM,
  f"capeletto_suitcase|{CAPEL} leaving a house at night with a small suitcase, the porch light behind him" + SEM,
  "soy_fields|Vast green soybean fields with a combine harvester far in the distance under a big sky, Uruguay countryside" + SEM],
 # N045 hoteles reportan al Ministerio del Interior; huellas; prófugo desde 1994
 ["hotel_register|A hand writing a name on a blank hotel guest register page, a brass bell and keys on the counter, close view" + SEM,
  "interior_ministry|A neoclassical government building in the centre of Montevideo with columns and tall doors, a few officials on the steps, grey daylight" + SEM + NOFLAG,
  "fingerprint_card|A blank fingerprint card with ten inked fingerprints lying on a desk beside an ink pad, no text" + SEM,
  f"morabito_1994|{MORA94} standing in a Calabrian village street at dusk with a car behind him" + SEM,
  "police_corkboard#detalhe-alto"],
 # N046 Italia lo condenó a 30 años; Punta del Este desde inicios de los 2000
 ["courtroom_italy|A grand Italian courtroom of the 1990s with the judges' bench, wooden cages at the side and rows of empty benches, light from tall windows" + SEM + NOFLAG,
  "punta_marina|The marina of Punta del Este with white yachts and the peninsula's apartment towers in the background, golden light" + SEM + NOFLAG + "@@PUNTA DEL ESTE",
  "punta_house|A modern luxury beach house behind pine trees in Punta del Este, a pool, big glass windows and a high wall" + SEM,
  "capeletto_terrace#detalhe-alto"],
 # N047 Cárcel Central: extradición; junio 2018 informe de inteligencia; plan de fuga; 80.000 dólares
 ["carcel_central#médio-esq",
  "cell_mvd|The inside of a small old prison cell in Montevideo with a bunk, a stone wall and a small barred window with a patch of sky" + SEM,
  "intel_report|A typed intelligence report on a ministry desk with several lines highlighted in yellow, " + ILEG,
  "roof_sketch|A hand-drawn sketch on paper of a building roof with arrows and a stairwell, pencil lines only, " + ILEG,
  "dollar_stacks#detalhe-alto"],
 # N048 un año después la fuga; renuncia el director; en Brasil, otra captura
 ["roof_hole#aberto",
  "ceiling_hole_inside|A hole in the ceiling of a prison corridor seen from inside, plaster dust on the floor and rough light from above" + SEM,
  "director_desk|A government office desk with a single resignation envelope, a pen and an empty leather chair, window behind" + SEM,
  "brazil_dawn_coast|The Brazilian coast at dawn with a line of high-rise apartment blocks along the beach and a plain police car on the avenue, calm sea" + SEM + NOFLAG,
  "neighbor_old#detalhe-alto"],
 # N049 Praia Grande 2019: casa de lujo con cámaras
 ["praia_grande_house|A luxury white two-storey house behind a high wall in Praia Grande on the coast of São Paulo state, palms, the sea close by, security cameras visible on every wall" + SEM + NOFLAG,
  "security_cameras|Close view of several CCTV cameras mounted on a white wall at a gate, a palm frond in the corner" + SEM,
  "pf_gate_far|Federal police in plain dark vests with no lettering lined up at the high gate of a coastal house at dawn, seen from far away" + FAR + SEM + NOFLAG,
  "brazil_dawn_coast#médio-dir"],
 # N050 Nicola Assisi y su hijo; pasaportes falsos; dinero pesado
 [f"assisi_portrait|{ASSISI} seated on a sofa in a luxury living room, tired expression, a window with palms behind" + SEM + "@@NICOLA ASSISI",
  "assisi_son|A young man of about thirty with short dark hair in a plain T-shirt sitting beside a table in a bright house, looking down" + SEM + "@@PATRICK ASSISI",
  "fake_passport#médio-esq",
  "money_scale|A large kitchen scale with bundles of banknotes stacked on it, more bundles in plastic bags around it on a table, bright interior" + SEM,
  "dollar_stacks#médio-dir"],
 # N051 Assisi: intermediario entre proveedores sudamericanos y el PCC
 ["middleman_table|One man seated at the middle of a long table between two groups of men on opposite sides, seen from above, a map on the table" + SEM,
  "pcc_yard#médio-esq",
  "southamerica_map#médio-dir"],
 # N052 2023 Eurojust: armas de Pakistán por cocaína del PCC
 ["eurojust_hague|A modern glass government building in The Hague with trees and a canal in front, grey day" + SEM + NOFLAG,
  "arms_crates|Wooden crates with rifle barrels visible in one open lid stacked in a warehouse, seen from far away, no people" + FAR + SEM,
  "packages_table#médio-esq"],
 # N053 clanes mandaban gente al otro lado del océano; en Calabria un juez
 ["cargo_ship_sea#médio-esq",
  "calabria_map#detalhe-baixo",
  "juvenile_court|The facade of a juvenile court building in Reggio Calabria with a plain staircase and a small tree in a tub, a few families entering, morning" + SEM + NOFLAG],
 # N054 Reggio 2012: Roberto Di Bella; medida nueva
 [f"dibella_portrait|{DIBELLA} seated at his judge's desk, a thick file open in front of him, a window with the sea behind" + SEM + "@@ROBERTO DI BELLA",
  "juvenile_courtroom|A small juvenile courtroom with a wooden desk, a few chairs, a children's drawing pinned to a cork wall, daylight" + SEM,
  "reggio_seafront#médio-dir",
  "boy_room#detalhe-alto"],
 # N055 no es castigo, es protección; desde los 11; ~70 alejados
 ["train_platform|Four boys of about twelve with backpacks seen from behind walking along a train platform beside an adult educator, a regional train waiting, morning light" + SEM,
  "classroom_back|A bright classroom in northern Italy with schoolchildren seen from behind at their desks, a teacher at the board with blank chalk, a window onto green hills" + SEM,
  "shared_house_table|The kitchen of a communal house with a woman educator and four teenagers seated around a table sharing a meal, seen from far across the room" + SEM,
  "reggio_seafront#detalhe-alto"],
 # N056 mujeres que rompieron; Lea Garofalo; Milán 2009
 [f"lea_portrait|{LEA} looking at the camera with a calm direct gaze, soft light from a window, a plain background" + SEM + "@@LEA GAROFALO",
  "milan_street_2009|A residential street of Milan in autumn 2009 at dusk with apartment buildings, a tram passing and bare trees" + SEM + NOFLAG,
  "kitchen_handbag|A worn leather handbag and a pair of reading glasses lying on a kitchen table in warm evening light, a half-drunk cup of tea" + SEM,
  "courtroom_italy#médio-dir"],
 # N057 Di Bella: 8 de cada 10; julio 2026 Senado aprueba "Libres de elegir"
 ["young_baker|A young man of about twenty-five in a white apron smiling in a small bakery in northern Italy, trays of fresh bread, morning light" + SEM,
  "senate_exterior|The ochre facade of the Italian Senate building in Rome with its carved doorway and a few senators crossing the street, summer" + SEM + NOFLAG + "@@SENADO",
  "senate_chamber|The semicircular Senate chamber with senators seated in rows and one standing at the microphone, seen from the gallery" + SEM + NOFLAG,
  "dibella_portrait#detalhe-alto",
  "open_door_path|An open door of a stone house with a sunlit path winding away over green hills, nobody in view" + SEM],
 # N058 apuesta contra la regla de la familia; los nombres en otra lista
 ["village_leaving|A young person with a backpack seen from behind walking out of a stone village along a road at dawn toward a distant sea" + SEM,
  "family_table#médio-dir",
  "list_desk#detalhe-baixo",
  "southamerica_map#aberto"],
 # N059 Bogotá 2025: Giuseppe Palermo
 ["bogota_tower_dawn|The towers of Bogotá at dawn with the Monserrate mountain and its small white church above the clouds" + SEM + NOFLAG,
  f"palermo_portrait|{PALERMO} seated in a police station room with his hands in his lap, plain wall behind" + SEM + "@@GIUSEPPE PALERMO",
  "bogota_arrest|Unmarked police pickup trucks outside a residential tower in Bogotá early morning, officers small in the distance" + FAR + SEM + NOFLAG,
  "pf_press_table#médio-esq"],
 # N060 vivía en Bogotá desde 2023; restaurante de quesos de fachada
 ["cheese_restaurant|A small restaurant storefront on a Bogotá street with big wheels of cheese in the window, a blank sign above the door and tables with checked cloths" + SEM + NOFLAG,
  "cheese_restaurant#detalhe-centro",
  "palermo_portrait#médio-esq"],
 # N061 Tesoro 2026; más de 80 países; Sinaloa, CJNG, Clan del Golfo
 ["treasury_dc#médio-dir",
  "world_map|" + MAPA + ", showing the whole world as a flat map with the Americas on the left, Europe and Africa in the middle and Asia on the right",  # o código desenha pontos vermelhos em dezenas de países (>80) e traços ligando Itália, Colômbia, México, Brasil
  "sinaloa_hills|Dry mountain landscape of northern Mexico with a dusty road winding through and a single pickup truck far away" + FAR + SEM,
  "jalisco_agave|Endless rows of blue agave plants in Jalisco with a volcano on the horizon at sunset, no people" + SEM,
  "uraba_coast|The humid green coast of the Gulf of Urabá in Colombia with banana plantations and a muddy river mouth, grey sky" + SEM,
  "list_desk#aberto"],
 # N062 las listas cuentan países; se entiende en una puerta de Montevideo
 ["treasury_dc#detalhe-baixo",
  "mvd_door_night|A tall wooden street door of an old building in Montevideo at night with a single bulb above it and a brass handle, empty pavement" + SEM,
  "carcel_central#detalhe-alto"],
 # N063 Cierre La Puerta: la vecina abre la puerta a tres desconocidos
 ["three_shadows_door|Three men seen from behind stepping through a heavy street door into the light of a hallway at night, Montevideo, one older and heavier than the others" + SEM,
  "neighbor_old#médio-esq",
  "open_door_night#detalhe-centro",
  "morabito_corridor#médio-dir"],
 # N064 João Pessoa dos años después; mismo edificio que otro prófugo; cumple condena en Italia
 ["joao_pessoa_building|A modern apartment building on the seafront of João Pessoa with palm trees, the Atlantic behind it, bright morning, a plain police car parked" + SEM + NOFLAG + "@@JOÃO PESSOA",
  "ciampino_plane|A white plane on the tarmac of Rome Ciampino airport at dawn with a few vehicles around it, officers small in the distance" + FAR + SEM + NOFLAG + "@@CIAMPINO",
  "cell_corridor#detalhe-centro"],
 # N065 Capeletto, Martino, restaurante de quesos; dos nombres falsos y una fachada; se mudó
 ["capeletto_terrace#médio-esq",
  "pannunzi_portrait#médio-dir",
  "cheese_restaurant#médio-esq",
  "atlantic_map#detalhe-centro",
  "nameplate_blank|A plain blank brass plate beside a heavy wooden door, completely blank plate, no lettering, evening light"],
 # N066 pregunta final
 ["dossier_desk#detalhe-centro",
  "italy_map#médio-dir"],
]

THUMBS = [
    {"id": "thumb-A", "prompt": "Ink graphic novel illustration: a flat bold map of Italy (the boot) seen from directly above, paper-coloured land (warm cream) with a thick black outline, on a flat plain slate-blue sea, the toe of the boot (Calabria, the southernmost tip) filled with deep red like spilled stamp ink slightly bleeding over the outline, the island of Sicily drawn with the same outline but filled with pale faded grey, the boot tilted and large occupying the left half and centre of the frame, the entire right third of the frame plain empty slate-blue sea, no people, no objects, no labels, no names, no lettering, no text, no letters, no numbers, no flags, no hex codes"},
    {"id": "thumb-B", "prompt": "Ink graphic novel illustration: a large block of white marble veined with grey, seen in three-quarter view, occupying the left 60% of the frame, sawn in half with the front half pulled slightly away revealing a carved hollow packed with rectangular parcels wrapped in plastic, on the face of the block turned toward the camera a big black stencil silhouette of the boot of Italy (at least one fifth of the height of the frame, undistorted, clearly the shape of Italy), flat plain dark slate background, fine marble dust on the floor, the right half of the frame empty and dark, no people, no flags, no lettering, no text, no letters, no numbers, no hex codes"},
    {"id": "thumb-C", "prompt": "Ink graphic novel illustration: night, seen from outside and from below, the brick wall of the top floor of an old city building with a huge jagged irregular hole broken through it, the hole the dominant mass filling about 45% of the frame on the left and centre, bricks and dust falling outward toward the viewer in the foreground in a diagonal, inside the hole a small half-body (about 25% of the frame height) of a dark-haired man in a light shirt climbing out, one hand gripping the edge, looking back over his shoulder, a pale slate-blue night sky with a moon in the upper right third as the brightest area of the frame, the upper right sky plain and empty, no other people, no lettering, no text, no letters, no hex codes"},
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
