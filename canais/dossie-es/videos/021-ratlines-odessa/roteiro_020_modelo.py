#!/usr/bin/env python3
"""Fonte única do dossie-es 020 (La Mafia rusa): roteiro + planos. Gera SCRIPT.md, blocos.json, cenas.json, STORYBOARD.md e storyboard.json.
Uso: python3 roteiro.py (na pasta do vídeo). Geração copiada do 019-ndrangheta.

Embalagem aprovada no crivo r3 (30/11/2026, EMBALAGEM.md/CRIVO.md):
  A/T1 "MAFIA RUSA: los ladrones que nacieron en el Gulag de Stalin" + estrela de oito pontas tatuada em close (objeto-simbolo, controle)
  B/T2 "Cómo la mafia rusa sobrevivió a Stalin, a la URSS y a la justicia española" + mesmo cabide: ushanka/telogreika × paletó branco no iate (antes-depois)
  C/T3 "Moscú, 2020: la mafia rusa y los tatuajes que llegaron a juicio" + réu na jaula de vidro, águia bicéfala + tricolor (cena-acao)
Ângulo (ANGULO.md): una ley que ellos nunca quisieron poner en un papel (vivía en la palabra y en la piel) × los papeles del Estado;
hook = o tribunal de Moscou de outubro de 2020 (Ozmanov; tatuagens como prova).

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
TITULO = "MAFIA RUSA: los ladrones que nacieron en el Gulag de Stalin"
TITULOS = ("T1 MAFIA RUSA: los ladrones que nacieron en el Gulag de Stalin / "
           "T2 Cómo la mafia rusa sobrevivió a Stalin, a la URSS y a la justicia española / "
           "T3 Moscú, 2020: la mafia rusa y los tatuajes que llegaron a juicio")
PROMESSA = ("Cómo una hermandad de ladrones nacida en los campos de Stalin, con una ley que nunca quiso poner en un papel, "
            "sobrevivió noventa años a todos los papeles del Estado, de la URSS a los jueces de España, hasta que en 2020 "
            "sus tatuajes llegaron como prueba a un tribunal de Moscú.")
sys.path.insert(0, str(Path.home() / "workspace/fabrica-youtube/canais/dossie-es/cta/inscricao"))
from inscricao import TEXTO as CTA_INSCRICAO

B = []
def cap(titulo): B.append({"cap": titulo})
def b(t, *s, card=None, ideia=False): B.append({"t": t, "s": list(s), "card": card, "ideia": ideia})

# ───────────────────────── HOOK ─────────────────────────
cap("Hook")
b("Moscú, octubre de dos mil veinte. Un hombre de treinta y cuatro años escucha su sentencia.", card="MOSCÚ, 2020")
b("Entre las pruebas, una nota de criminales que lo llaman hermano. Y un peritaje de sus tatuajes.")
b("Once años de cárcel. Nueve, por un delito nuevo: ser un ladrón en ley, la cima del mundo criminal.")
b("Esta es TODA la historia de la mafia rusa: los ladrones que nacieron en el Gulag de Stalin. Y de una ley que ellos nunca quisieron poner en un papel.", ideia=True)

# ───────────────────────── 1. EL TEATRO ─────────────────────────
cap("1. El Teatro")
b("El Teatro. Islas Solovetski, en el mar Blanco, mil novecientos veintiocho. Uno de los primeros campos soviéticos tiene hasta un teatro para los presos.", card="SOLOVKI, 1928")
b("Allí llega un preso de veintidós años, el futuro filólogo Dmitri Lijachov. Casi un año comparte celda con Iván Komisárov, el llamado rey de los urkas de Solovki: los ladrones profesionales.")
b("Según las memorias de Lijachov, en un drama de Lérmontov, Komisárov era el suplente del actor principal.")
b("En mil novecientos treinta y cinco, Lijachov publica un estudio sobre el habla de los ladrones. Escribe que sus vidas siguen una red de reglas estrictas. Hasta en el último detalle.")
b("Pero esas reglas no estaban en ningún código. Y el Estado estaba a punto de escribir una ley que llenaría los campos de condenados.", ideia=True)

# ───────────────────────── 2. EL DECRETO ─────────────────────────
cap("2. El Decreto")
b("El Decreto. Moscú, cuatro de junio de mil novecientos cuarenta y siete. La cúpula del parlamento soviético firma un decreto contra el robo de bienes del Estado.", card="MOSCÚ, 1947")
b("Robar al Estado cuesta de siete a diez años de prisión. En grupo, por segunda vez o en gran cantidad, de diez a veinticinco.")
b("Según una monografía publicada en Georgia, en el Cáucaso, en el hampa lo llamaron el papel negro. Los campos se llenan de reincidentes.")
b("Muchos ya habían pasado por el frente: según el historiador Federico Varese, en la guerra cerca de un millón de presos salieron de los campos al ejército. Para la ley de los ladrones, quien tomaba un fusil del Estado dejaba de ser uno de ellos.")
b("Muchos volvieron a los campos. Y en un puerto del Pacífico, esa ley se iba a leer en la piel.", ideia=True)

# ───────────────────────── 3. LA FILA ─────────────────────────
cap("3. La Fila")
b("La Fila. Vanino, puerto de tránsito en el Pacífico, camino de Kolimá. Mil novecientos cuarenta y ocho.", card="VANINO, 1948")
b("Según el escritor Varlam Shalámov, diecisiete años preso, allí unos ladrones que fueron a la guerra anuncian una ley nueva. A su jefe lo llaman el Rey.")
b("A los presos que le señalan, les ordena quitarse la camisa. A los ladrones de la ley vieja los reconocen por los tatuajes.")
b("Para salvarse, cada uno debe besar un cuchillo y aceptar la ley nueva. Según Shalámov, a los que se negaban los mataban.")
b("A los que aceptaron, sus antiguos hermanos los llamaban suki: en ruso, perras. Y en Moscú, el Ministerio del Interior empezó a poner esa guerra por escrito.", ideia=True)

# ───────────────────────── 4. LA ORDEN ─────────────────────────
cap("4. La Orden")
b("La Orden. Moscú, veinticinco de febrero de mil novecientos cincuenta. El viceministro del Interior, Iván Serov, firma una orden.", card="MOSCÚ, 1950")
b("En cada campo hay que identificar entre quince y veinte criminales con señales de arrepentimiento. Pasarlos a un régimen más suave. Y reclutar informantes entre ellos.")
b("Diciembre de mil novecientos cincuenta y dos. Un informe del campo de obras número quinientos ocho registra un choque: cincuenta y un antiguos ladrones contra cuarenta y dos presos. Los guardias disparan. Seis muertos y veintinueve heridos.")
b("Ese año, según documentos citados por historiadores, una conferencia de jefes del Gulag lo admite. Se aprovecharon de la enemistad entre bandos. Y empiezan a perder el control.")
b("Por esos años, en un barracón de Ucrania, doce españoles conocieron de cerca a presos del hampa soviética.", ideia=True)

# ───────────────────────── 5. EL BALDE ─────────────────────────
cap("5. El Balde")
b("El Balde. Járkov, Ucrania, hacia mil novecientos cincuenta. José Ruano, de Almansa, en Albacete, voluntario de la División Azul, entra en un barracón con otros once españoles.", card="JÁRKOV, UCRANIA")
b("Dentro hay veinticinco presos rusos. Según sus memorias, casi todos blanóis, probablemente del ruso blatnói: bandidos que operaban por su cuenta, armados y en banda.")
b("Un español intenta beber de un balde de agua caliente y lo derriban. Empieza una pelea. Y el balde sirve de arma.")
b("Después, cuenta Ruano, se hicieron amigos y les explicaron cómo se organizaban. Más tarde, en otro campo, todas las mañanas aparecían presos asesinados entre bandos. Lo llamó una carnicería consentida: los guardias lo permitían.")
b("Ruano volverá a España en mil novecientos cincuenta y cuatro, en el Semíramis, el barco del expediente del Gulag. Un año después, la ley de los ladrones aparece en un papel. La escribe uno que la dejó.", ideia=True)

# ───────────────────────── 6. LA CARTA ─────────────────────────
cap("6. La Carta")
b("La Carta. Siete de julio de mil novecientos cincuenta y cinco. Un antiguo ladrón en ley, de apellido Bulátov, escribe al fiscal general de la Unión Soviética.", card="URSS, 1955")
b("Le entrega trece reglas del mundo de los ladrones. Según los historiadores, es la primera versión escrita que se conserva de ese código.")
b("El ladrón no trabaja para el Estado. No sirve en el ejército. No declara como testigo. Y una de las reglas dice: las leyes de la Unión Soviética no existen para el ladrón.")
b("Antes de esa carta, el título se daba a escondidas. Según un informe policial citado por Varese, en celdas de aislamiento de Krasnoyarsk se lo dieron a un preso con notas de celda en celda. Una decía: si su alma es pura, que entre.")
b("Veinticuatro años después, un velorio en Georgia mostró lo que esa ley pensaba del lujo.", ideia=True)

# ───────────────────────── 7. EL VELORIO ─────────────────────────
cap("7. El Velorio")
b("El Velorio. Tiflis, Georgia, mil novecientos setenta y nueve. Ladrones de Georgia, Armenia, Rostov, Odesa y Sochi llegan al velorio de un criminal de alto rango.", card="TIFLIS, 1979")
b("Según el Ministerio del Interior georgiano, un jefe llegado de Rostov mira el lujo de la casa. Se acerca al ataúd. Y le agarra la oreja al muerto.")
b("Y dice: un ladrón debe vivir como ladrón, no como ministro. Todos los ladrones salen de la casa. El muerto pierde el título.")
b("Ese año, según relatos nunca probados, ladrones y empresarios clandestinos pactan en el sur de Rusia un porcentaje: el diez o el veinte por ciento.")
b("El dinero empezaba a cambiar a los ladrones. Y en Moscú, la policía decidió estudiarlos por escrito.", ideia=True)

# ───────────────────────── 8. LA CIRCULAR ─────────────────────────
cap("8. La Circular")
b("La Circular. Moscú, doce de octubre de mil novecientos ochenta y cinco. El Ministerio del Interior soviético reparte en secreto el informe trescientos veinticuatro, sobre los ladrones en ley.", card="MOSCÚ, 1985")
b("Según la monografía georgiana, es el primer intento del gobierno central de analizarlos como institución.")
b("Georgia lanza una campaña. Hasta mediados de mil novecientos ochenta y seis detiene a cincuenta y dos ladrones en ley. A algunos los condenan por posesión de armas, por drogas o por quebrantar el destierro.")
b("A ninguno, por ser ladrón en ley: el Código Penal no castigaba pertenecer a esa hermandad. Muchos se mudan a Moscú.")
b("Cinco años después, la Unión Soviética desaparece. Y en Nueva York, mafiosos rusos ya le pagaban a otra mafia.", ideia=True)
b(CTA_INSCRICAO, ideia=True)

# ───────────────────────── 9. EL GALÓN ─────────────────────────
cap("9. El Galón")
b("El Galón. Washington, quince de mayo de mil novecientos noventa y seis. Un subcomité del Senado escucha a Anthony Casso, antiguo número dos de la familia Lucchese, de la Cosa Nostra.", card="WASHINGTON, 1996")
b("Habla de un fraude con la gasolina en Brooklyn. Empresas fantasma se la vendían entre ellas y la última desaparecía sin pagar los impuestos.")
b("Según Casso, los empresarios rusos de ese negocio pagaban a tres familias de la Cosa Nostra un centavo por galón. Unos quinientos mil dólares al mes.")
b("Un año antes, en Brighton Beach, el barrio ruso de Brooklyn, el FBI había detenido por extorsión a Viacheslav Ivankov, llegado de Moscú en mil novecientos noventa y dos. Las autoridades lo consideraban un ladrón en ley.")
b("Más al sur, en Miami, otro emigrante soviético negociaba con un cártel colombiano algo más grande que gasolina.", ideia=True)

# ───────────────────────── 10. EL SUBMARINO ─────────────────────────
cap("10. El Submarino")
b("El Submarino. Hialeah, junto a Miami, años noventa. Ludwig Fainberg, emigrante nacido en Odesa, tiene un club nocturno llamado Porky's.", card="MIAMI, AÑOS 90")
b("Según la prensa estadounidense, con dos socios ofrece al cártel de Cali un submarino soviético. Precio: unos treinta y cinco millones de dólares.")
b("Para convencerlos, enseñan fotos junto a un submarino en una base naval rusa. El submarino nunca se entrega.")
b("Agentes federales lo graban hablando del negocio. En mil novecientos noventa y siete lo acusan. Se declara culpable, declara contra un socio y termina deportado.")
b("Para entonces, otros nombres de la mafia rusa buscaban otro lugar al sol: la costa de España.", ideia=True)

# ───────────────────────── 11. LA FIESTA ─────────────────────────
cap("11. La Fiesta")
b("La Fiesta. Cerca de Alicante, marzo de dos mil tres. Un hotel celebra los cincuenta años de Zajar Kalashov. La policía lo considera un ladrón en ley.", card="ALICANTE, 2003")
b("Un informante ruso había avisado. Según una investigación del medio estadounidense ProPublica, cámaras ocultas filman a los invitados.")
b("Junio de dos mil cinco: operación Avispa. Según la prensa, veintiocho detenidos y unas ochocientas cuentas congeladas. Según un cable diplomático, otro ladrón en ley, Tariel Oniani, huyó horas antes.")
b("Kalashov cae en Dubái en dos mil seis y lo extraditan a España. En junio de dos mil diez, la Audiencia Nacional española lo condena a siete años y medio de prisión por lavado de dinero.")
b("Según ese cable, era el jefe mafioso ruso de más rango preso fuera de Rusia. Pero en Mallorca, otra operación ya apuntaba a otro nombre grande.", ideia=True)

# ───────────────────────── 12. EL ICONO ─────────────────────────
cap("12. El Icono")
b("El Icono. Mallorca, trece de junio de dos mil ocho: operación Troika. En Calviá detienen a Guennadi Petrov. Para la Fiscalía española, es uno de los jefes de la organización de Tambov.", card="MALLORCA, 2008")
b("Según ProPublica, se incautan diecisiete millones de dólares en efectivo y dos yates. Un guardia civil recordaría un icono ortodoxo que, según él, valía más que el Bentley de Petrov.")
b("En enero de dos mil diez, según un cable diplomático estadounidense, el fiscal José Grinda considera que Rusia, Bielorrusia y Chechenia son, en la práctica, estados mafiosos.")
b("Petrov nunca fue juzgado: en dos mil doce se fue a Rusia con permiso del tribunal y no volvió. En dos mil dieciocho, la Audiencia Nacional absuelve a los diecisiete acusados: no se probó que supieran el origen criminal del dinero.")
b("En el caso Troika, la justicia española no pudo probarlo con sus papeles. Pero en Washington y en Moscú, otros papeles ya los estaban nombrando.", ideia=True)

# ───────────────────────── 13. LA LEY ─────────────────────────
cap("13. La Ley")
b("La Ley. Washington, veintidós de diciembre de dos mil diecisiete. El Tesoro de Estados Unidos sanciona a los ladrones en ley como organización criminal transnacional.", card="WASHINGTON, 2017")
b("Según el comunicado, la organización nació en los campos de prisioneros estalinistas. Sus miembros reciben el título tras demostrar una biografía criminal ideal. En la lista está Kalashov.")
b("Primero de abril de dos mil diecinueve. En Moscú, el presidente firma una reforma del Código Penal: ocupar la posición más alta en la jerarquía criminal se castiga con ocho a quince años de cárcel.")
b("Ya no hacía falta probar un robo ni una extorsión: bastaba probar el rango. Y para probarlo, la policía buscó lo que siempre habían llevado encima.", ideia=True)

# ───────────────────────── CIERRE ─────────────────────────
cap("Cierre. La Piel")
b("La Piel. Moscú, octubre de dos mil veinte. Volvemos al hombre del banquillo. Se llama Shalva Ozmanov. Según la prensa rusa, es nieto de un hermano de Zajar Kalashov, el hombre que España tuvo preso.", card="MOSCÚ, 2020")
b("Es la primera condena en Moscú por ese delito. Un peritaje lee sus tatuajes como si fueran un expediente.")
b("Según la enciclopedia de tatuajes de Danzig Baldáiev, guardia de una prisión de Leningrado, las estrellas en las rodillas querían decir: no me arrodillaré ante la autoridad.")
b("Durante décadas, su ley vivió en la palabra y en la piel. Ninguna ley del Estado castigaba ser un ladrón en ley. Hasta dos mil diecinueve. Y al final, la piel fue la prueba.", ideia=True)
b("Y tú, ¿crees que un tatuaje debería servir como prueba en un juicio? Déjalo en los comentarios.")

# ───────────────────────── STORYBOARD ─────────────────────────
SEM = ", no lettering anywhere, every sign blank"
NOFLAG = ", no flags"
FAR = ", seen from far away, no bodies, no blood"
ILEG = "the writing only as faint completely illegible blurred lines, no readable letters"
MAPA = "flat scan of an old printed paper map seen from directly above, muted colors, only coastlines, rivers and terrain shading, completely blank: no labels, no text, no letters, no pins, no markers, no arrows, no table, no frame, no ocean names"
GUARDA = "guards in long plain grey greatcoats without any insignia"
# Personagens ("resembling" só para figura pública, nunca foto; roupa civil sem insígnias; adultos realistas)
LIJ = "a thin young Russian man of twenty-two in 1928 resembling a young Dmitry Likhachev, short dark hair, narrow intelligent face, bareheaded, worn quilted prisoner jacket"
LIJ35 = "a slim Russian man of about twenty-nine in 1935 resembling Dmitry Likhachev, narrow intelligent face, short dark hair, plain jacket and tie"
KOMIS = "a tough Russian professional thief of about thirty-five in 1928, shaved head, sharp cheekbones, heavy-lidded confident eyes, worn dark jacket over a collarless shirt, bareheaded"
SHAL = "a gaunt Russian man of about sixty in the 1960s resembling the writer Varlam Shalamov, deeply lined hollow face, deep-set eyes, short grey hair, plain dark jacket"
SEROV = "a Soviet official of about forty-five in 1950 resembling Ivan Serov, round heavy face, thinning hair combed back, dark civilian suit and tie, bareheaded"
RUANO = "a thin Spanish man of about thirty around 1950, cropped dark hair, dark eyes, unshaven hollow cheeks, grey quilted padded camp jacket (telogreika), bareheaded"
BULAT = "a former Soviet prisoner of about forty in 1955, cropped greying hair, hard lined face, plain worn civilian jacket over a collarless shirt"
CASSO = "an Italian-American man of about fifty-four in 1996 resembling Anthony Casso, heavy-set, dark receding hair, dark suit and tie"
IVAN = "a Russian man of about fifty-five in 1995 resembling Vyacheslav Ivankov, thick dark moustache, dark hair, heavy brows, intense eyes, dark leather jacket"
FAIN = "a burly man of about thirty-five in the 1990s resembling Ludwig Fainberg, broad face, short dark hair, open-collar dark shirt"
KALA = "a Georgian man of about fifty in 2003 resembling Zakhar Kalashov, short greying dark hair, heavy dark brows, dark eyes, dark suit with an open-collar shirt"
PETROV = "a Russian man of about sixty in 2008 resembling Gennady Petrov, grey hair, round fleshy face, light summer shirt"
GRINDA = "a Spanish prosecutor of about forty-five in 2010 resembling José Grinda, short greying hair, serious face, dark suit and tie"
OZM = "a man of about thirty-four with short dark hair and stubble, his face half in shadow, plain dark sweater"

SB = [
 # N001 Moscú 2020: un hombre de 34 años escucha su sentencia
 ["moscow_court_ext|The modern grey building of the Moscow City Court on an overcast October day in 2020, wide steps, a few people with umbrellas outside" + SEM + NOFLAG,
  f"ozm_cage|{OZM} standing inside a glass defendant's cage in a Russian courtroom, arms at his sides, listening, cold light" + SEM + NOFLAG,
  "judge_bench|A Russian judge in a black robe reading from completely blank sheets at a raised bench with dark wood panels, seen from the side" + SEM + NOFLAG],
 # N002 una nota de criminales que lo llaman hermano; peritaje de tatuajes
 ["evidence_note|A small folded handwritten note inside a clear plastic evidence bag on a court table, " + ILEG,
  "tattoo_photos|Several photographs of tattooed shoulders and knees with eight-pointed stars, no faces, spread on a desk beside a large magnifying glass" + SEM,
  "expert_report|A thick expert report bound with string lying on a court table, completely blank cover, no writing"],
 # N003 once años; nueve por ser ladrón en ley, la cima del mundo criminal
 ["prison_gate_ru|The gate of a Russian prison colony in winter: high grey concrete wall, coils of barbed wire, a watchtower, snow" + SEM + NOFLAG,
  "star_shoulder|Close view of a man's bare shoulder and collarbone with a large eight-pointed star tattooed in blue-black ink, no face, cold side light" + SEM,
  "throne_chair|A single heavy empty wooden armchair at the head of a long dark table in a dim room, many plain chairs along the sides" + SEM],
 # N004 frase-ancla: TODA la historia; nacieron en el Gulag de Stalin; una ley nunca puesta en papel
 ["dossier_desk|A thick brown cardboard dossier on a dark desk under a green lamp, a red rubber stamp beside it, a few loose photographs without visible faces" + SEM,
  "ussr_map|" + MAPA + ", showing the whole Soviet Union from the Baltic and the Black Sea on the left to the Pacific coast on the right, with the White Sea in the north",  # o código desenha pinos: Solovki (mar Blanco), Moscú, Járkov, Krasnoyarsk, Vanino, Kolimá
  "gulag_camp_snow|A Stalin-era Gulag camp in deep snow: rows of long wooden barracks, watchtowers, barbed wire, a column of prisoners in grey padded jackets very small in the distance" + FAR + SEM,
  "stalin_office|A Soviet office of the 1940s with a framed portrait of a man resembling Joseph Stalin on the wall above an empty desk with a green lamp" + SEM + NOFLAG,
  "blank_paper_hand|A hand holding a pen above a completely blank sheet of paper without touching it, dark wooden desk, cold light, no writing"],
 # N005 Solovki 1928: mar Blanco, uno de los primeros campos, con teatro
 ["solovki_monastery|The Solovetsky monastery on an island in the White Sea in 1928: massive walls of huge boulders, round stone towers, old domes, grey sea and a small wooden boat in front" + SEM + NOFLAG,
  "white_sea|Low forested islands of the White Sea seen from a boat, cold grey water with floating ice, pale sky" + SEM,
  f"solovki_work|Prisoners in worn 1920s coats carrying logs along the monastery wall, {GUARDA} watching" + FAR + SEM,
  "camp_theatre|A small camp theatre inside an old monastery hall in 1928: a wooden stage with a painted mountain backdrop and a dark red curtain, benches of prisoners seen from behind" + SEM],
 # N006 llega Lijachov, 22 años; comparte celda con Komisárov, rey de los urkas
 [f"lij_arrival|{LIJ} stepping off a wooden boat onto a pier at Solovki with a small bundle, the boulder walls of the monastery behind him" + SEM + "@@DMITRI LIJACHOV",
  "cell_solovki|A crowded prison cell in a former monastery: low vaulted stone ceiling, plank bunks in rows, a small deep window" + SEM,
  f"komis_portrait|{KOMIS} sitting on a plank bunk in a vaulted cell, relaxed and in command, other prisoners keeping their distance" + SEM + "@@IVÁN KOMISÁROV",
  "lij_komis|A thin young prisoner on a lower bunk and a shaved-head older prisoner on the opposite bunk talking across a vaulted stone cell, a candle between them" + SEM,
  "urkas_cards|A group of professional thieves of the 1920s in caps playing cards face down on a bunk, seen from across a dim cell" + SEM],
 # N007 en un drama de Lérmontov, Komisárov era el suplente del actor principal
 ["lermontov_stage|On the small camp theatre stage, actors in 19th-century Caucasian costumes perform a romantic drama before a painted backdrop of mountains, footlights" + SEM,
  f"komis_wings|{KOMIS} standing in the wings of the small theatre holding a rolled script, watching the stage" + SEM,
  "theatre_costumes|A cramped backstage room under a vaulted ceiling with a rack of theatre costumes, a Circassian coat with cartridge pockets and a sabre made of wood" + SEM],
 # N008 1935: Lijachov publica un estudio sobre el habla de los ladrones; reglas estrictas
 [f"lij_desk_1935|{LIJ35} writing at a desk piled with books in a Leningrad room, a tall window" + SEM,
  "journal_open|An open 1930s scholarly journal on a desk beside a pen and glasses, " + ILEG,
  "thieves_circle|Thieves in a camp barracks sitting in a circle on the floor around an older thief who speaks while the others listen, seen from above" + SEM,
  "thief_bunk_details|A thief's few belongings laid out with care on a plank bunk: a folded scarf, a comb, a tin mug, a deck of cards face down, all perfectly aligned" + SEM],
 # N009 esas reglas no estaban en ningún código; el Estado iba a escribir una ley
 ["law_codes|A shelf of thick Soviet law code volumes with plain dark spines, no titles, in a dim office" + SEM,
  "kremlin_1947|The Kremlin walls and towers with red stars seen across the frozen Moskva river in winter 1947, grey sky" + SEM + NOFLAG,
  "train_east|A long freight train of wooden boxcars crossing the snowy taiga toward the east, smoke from the locomotive" + FAR + SEM],
 # N010 Moscú 1947: el parlamento soviético firma un decreto contra el robo de bienes del Estado
 ["presidium_hall|A grand Kremlin hall in 1947 with a long table covered in green cloth, older officials in dark civilian suits seated, chandeliers, tall windows" + SEM + NOFLAG,
  "decree_sign|A hand with a fountain pen signing a typed decree with a round stamp, " + ILEG,
  "kolkhoz_grain|A woman in a headscarf on a collective farm in 1947 slipping a handful of grain into her apron pocket beside a heap of grain, seen from behind" + SEM,
  "factory_1947|A Soviet factory gate in 1947, workers in caps passing a guard post, one with a small bundle under his coat" + SEM + NOFLAG],
 # N011 de siete a diez años; en grupo, de diez a veinticinco
 ["courtroom_1947|A small bare Soviet courtroom in 1947 with a judge and two assessors behind a table and a defendant standing" + SEM + NOFLAG,
  "group_dock|Four men in worn coats standing together in a wooden court dock in 1947, heads lowered, a guard in a plain grey greatcoat without any insignia behind them" + SEM,
  "prison_wagon|Prisoners in worn coats climbing into a barred railway prison car on a station platform" + FAR + SEM + NOFLAG],
 # N012 monografía de Georgia: el papel negro; los campos se llenan de reincidentes
 ["georgia_monograph|An open academic book on a library table in Tbilisi, the Caucasus mountains through the window, " + ILEG,
  "black_paper|A single sheet of black paper lying on a desk beside a white typed sheet, hard lamp light, no writing on either",
  "camp_crowd|Hundreds of prisoners in grey padded jackets standing in rows in the snow in front of camp barracks, seen from a watchtower" + FAR + SEM],
 # N013 un millón de presos al ejército (Varese); quien tomaba un fusil dejaba de ser ladrón
 ["varese_study|A man of about fifty resembling the criminologist Federico Varese, short dark hair, plain jacket, sitting in a book-lined university study" + SEM + "@@FEDERICO VARESE",
  "prisoners_to_front|A column of prisoners in a camp yard in 1942 receiving army greatcoats from the back of a truck" + FAR + SEM,
  "soviet_trench|Soviet soldiers in plain greatcoats with rifles in a snowy trench line in 1943, seen from behind" + FAR + SEM + NOFLAG,
  "rifle_hand|Close view of a hand taking a rifle with a plain wooden stock from a rack, no markings" + SEM,
  "thieves_turn_back|A group of thieves in a barracks turning their backs on a man in an old army greatcoat standing at the door" + SEM,
  "old_thief_glare|An older thief with tattooed hands sitting on a bunk, staring coldly toward the door" + SEM],
 # N014 muchos volvieron a los campos; un puerto del Pacífico; la ley en la piel
 ["veterans_return|Men in worn army greatcoats without any insignia marching back through a camp gate in the snow under guard" + FAR + SEM,
  "pacific_port_dusk|A bleak port on the Pacific coast at dusk with wooden piers, a cargo steamer, barbed wire and bare hills" + SEM + NOFLAG,
  "tattoo_back|Close view of a man's bare back with old blue tattoos of a church with domes, cold light, no face" + SEM],
 # N015 Vanino 1948: puerto de tránsito camino de Kolimá
 ["vanino_port|The transit port of Vanino on the Pacific coast in 1948: a huge transit camp of wooden barracks and barbed wire on the hillside above a bay, a steamer at the pier" + SEM + NOFLAG,
  "transit_zone|Thousands of prisoners in grey padded jackets sitting on the ground in a vast transit camp zone, seen from high above" + FAR + SEM,
  "kolyma_ship|A rusty steamer heading north through a cold sea with ice floes, a plume of smoke, low clouds" + SEM + NOFLAG + "@@CAMINO DE KOLIMÁ"],
 # N016 Shalámov, 17 años preso; ladrones que fueron a la guerra anuncian ley nueva; el Rey
 [f"shal_portrait|{SHAL} sitting at a small table in a modest room, looking up from a page" + SEM + "@@VARLAM SHALÁMOV",
  "kolyma_mine|A Kolyma gold mine in winter, prisoners with wheelbarrows on a frozen slope" + FAR + SEM,
  "suka_gang|A gang of hard men in a transit camp, some in old army greatcoats without any insignia, others in padded jackets, standing together confidently" + SEM,
  "the_king|A big man of about forty in an old army greatcoat without any insignia, broad face, standing in the middle of his gang with arms crossed like a chief" + SEM + "@@EL REY"],
 # N017 les ordena quitarse la camisa; los reconocen por los tatuajes
 ["line_shirts|A line of prisoners in a transit camp yard pulling off their shirts, seen from behind, tattoos visible on their backs" + FAR + SEM,
  "tattoo_chest|Close view of a bare chest with two blue eight-pointed stars tattooed below the collarbones, no face, cold light" + SEM,
  "finger_points|A man in an army greatcoat pointing at one prisoner in a line, seen from behind his shoulder" + FAR + SEM],
 # N018 besar un cuchillo y aceptar la ley nueva; a los que se negaban los mataban
 ["knife_table|A crude camp knife with a wooden handle lying alone on a rough plank table, cold light" + SEM,
  "knife_offered|A hand holding a crude knife out flat toward a prisoner, only hands and torsos visible, tense" + SEM,
  "barracks_dark|The dark doorway of a barracks at night in a transit camp, shadows of men inside" + FAR + SEM],
 # N019 suki, perras; el Ministerio del Interior empieza a poner la guerra por escrito
 ["two_groups|Two groups of prisoners facing each other across a frozen camp yard at a distance, tense, seen from a watchtower" + FAR + SEM,
  "transit_zone#médio-dir",
  "mvd_office_1950|A Moscow ministry office around 1950 with a big desk, a green lamp, black telephones, tall windows and a typist in the corner" + SEM + NOFLAG,
  "typewriter_report|An old typewriter with a half-typed sheet in it, " + ILEG],
 # N020 Moscú 1950: el viceministro Iván Serov firma una orden
 ["mvd_building|A massive Stalin-era ministry building in Moscow in winter 1950, heavy columns, black cars at the entrance" + SEM + NOFLAG,
  f"serov_desk|{SEROV} signing a document at a large desk under a green lamp" + SEM + NOFLAG + "@@IVÁN SEROV",
  "order_stamp|A typed order with a red round stamp at the bottom lying on a desk, " + ILEG],
 # N021 identificar 15–20 criminales arrepentidos; régimen suave; informantes
 ["camp_office_file|A camp commandant's office with card files, a man in a plain dark tunic without any insignia at a desk sorting small portrait photographs" + SEM,
  "prisoner_interview|A prisoner in a padded jacket sitting across a table from an official in a plain dark tunic without any insignia, a lamp between them" + SEM,
  "mvd_office_1950#médio-esq",
  "barracks_dark#médio-esq"],
 # N022 campo de obras 508, 1952: 51 contra 42; los guardias disparan
 ["construction_camp|A Gulag construction camp in 1952: a railway embankment being built through the taiga, barracks and watchtowers" + SEM + "@@CAMPO DE OBRAS 508",
  "clash_far|Two crowds of prisoners rushing at each other across a snowy camp yard, seen from a watchtower very far away" + FAR + SEM,
  "tower_guard|A watchtower in the snow with a guard in a long plain greatcoat aiming a rifle down, seen from below" + FAR + SEM,
  "report_1952|A typed camp report with columns of figures on a desk, " + ILEG,
  "gulag_camp_snow#médio-dir"],
 # N023 conferencia de jefes del Gulag: se aprovecharon de la enemistad; pierden el control
 ["gulag_conference|A meeting hall in 1952 with camp chiefs in plain dark tunics without any insignia at long tables, a speaker at a lectern, seen from the back" + SEM + NOFLAG,
  "two_groups#detalhe-centro",
  "transit_zone#detalhe-alto",
  "archive_reading|A historian reading yellowed documents at a table in a Moscow archive reading room, " + ILEG],
 # N024 en un barracón de Ucrania, doce españoles
 ["ukraine_barracks|A prisoner camp of wooden barracks on the flat snowy steppe of Ukraine around 1950" + SEM,
  "spaniards_group|Twelve thin dark-haired Spanish prisoners in grey padded jackets standing together in the snow" + FAR + SEM,
  "camp_crowd#médio-esq"],
 # N025 Járkov c. 1950: José Ruano, de Almansa, División Azul, con otros once
 ["kharkov_camp|A prisoner camp on the outskirts of Kharkov around 1950, factory chimneys in the distance, snow" + SEM + NOFLAG,
  f"ruano_portrait|{RUANO} standing in a snowy camp yard, looking at the camera, tired and wary" + SEM + "@@JOSÉ RUANO",
  "almansa|The town of Almansa in Albacete around 1940, its castle on a rocky outcrop above white houses, dry plain" + SEM + NOFLAG + "@@ALMANSA, ALBACETE",
  "barracks_enter|Twelve men in grey padded jackets entering the door of a wooden barracks, seen from behind" + SEM],
 # N026 25 presos rusos; blanóis/blatnói: bandidos armados en banda
 ["barracks_inside|Inside a crowded wooden barracks in 1950: two-tier plank bunks, an iron stove, about twenty hard-faced Russian prisoners staring at the newcomers" + SEM,
  "blatnoi_group|Three Russian criminals sitting on an upper bunk, one with tattooed hands, caps tilted, watching" + SEM,
  "urkas_cards#médio-dir"],
 # N027 el balde de agua caliente; pelea; el balde sirve de arma
 ["bucket_stove|A dented metal bucket of hot water steaming on a barracks stove" + SEM,
  "fight_far|A brawl in a dim barracks seen from across the room, men grappling between bunks, a bucket flying" + FAR + SEM,
  "bucket_stove#detalhe-baixo"],
 # N028 se hicieron amigos; otro campo, asesinados entre bandos; carnicería consentida
 ["shared_bread|Spanish and Russian prisoners sitting together on a bunk sharing bread and tea, talking" + SEM,
  "camp_crowd#detalhe-alto",
  f"guards_smoke|Two {GUARDA} smoking by a watchtower with their backs to the camp" + SEM,
  "ruano_portrait#médio-dir"],
 # N029 Ruano vuelve en 1954 en el Semíramis; un año después la ley en un papel; la escribe uno que la dejó
 ["semiramis_ship|The white steamship Semiramis arriving at the port of Barcelona in April 1954, crowds on the quay, plain hull without any lettering" + SEM + NOFLAG + "@@SEMÍRAMIS",
  "quay_embrace|On the quay, a thin man in a worn coat embraced by an elderly woman in black, a crowd around them" + SEM,
  "ruano_portrait#detalhe-alto",
  "letter_pen|A man's hand writing a letter by hand at a table at night under a bare bulb, " + ILEG,
  "dossier_desk#médio-dir"],
 # N030 URSS 1955: Bulátov escribe al fiscal general
 [f"bulat_writes|{BULAT} writing a letter at a small table by a window" + SEM + "@@BULÁTOV",
  "prosecutor_office|The office of the Soviet Prosecutor General in Moscow in 1955, a large desk, heavy curtains, an official opening mail" + SEM + NOFLAG,
  "envelope_1955|A plain envelope lying on a desk, completely blank, no writing, no stamps",
  "letter_pen#detalhe-centro"],
 # N031 trece reglas; primera versión escrita que se conserva
 ["thirteen_rules|A handwritten letter page divided into thirteen short paragraphs, on a desk under a lamp, " + ILEG,
  "envelope_1955#detalhe-centro",
  "archive_reading#médio-dir"],
 # N032 no trabaja para el Estado, no sirve en el ejército, no declara; las leyes soviéticas no existen para él
 ["thief_refuses|A thief lying on his bunk with arms behind his head while the other prisoners march out to work" + SEM,
  "rifle_hand#detalhe-centro",
  "prisoner_interview#médio-dir",
  "law_codes#detalhe-baixo"],
 # N033 el título a escondidas; Krasnoyarsk: notas de celda en celda; "si su alma es pura, que entre"
 ["krasnoyarsk_prison|A grim brick prison in Krasnoyarsk on the Yenisei river in winter in the 1950s" + SEM + NOFLAG + "@@KRASNOYARSK",
  "isolation_cells|A corridor of solitary confinement cells with heavy iron doors and small hatches" + SEM,
  "note_hatch|A tiny folded paper note being passed through the food hatch of a cell door, a hand only" + SEM,
  "note_string|A folded paper note tied to a string swinging between the barred windows of two cells at night" + SEM,
  "note_unfold|Hands unfolding a small creased paper note in a dark cell, " + ILEG,
  "varese_study#médio-dir"],
 # N034 veinticuatro años después, un velorio en Georgia
 ["tbilisi_old|Old Tbilisi in 1979 with carved wooden balconies over the Kura river and churches on the hill" + SEM + NOFLAG,
  "dossier_desk#detalhe-alto"],
 # N035 Tiflis 1979: ladrones de Georgia, Armenia, Rostov, Odesa y Sochi llegan al velorio
 ["lux_house|A luxurious house in Tbilisi in 1979 with a carved wooden balcony and a courtyard, black Volga cars parked outside" + SEM + NOFLAG,
  "mourners_arrive|Men in dark coats and caps from many cities climbing the steps of the house" + FAR + SEM,
  "coffin_room|A richly furnished room with carpets and a crystal chandelier, a closed coffin draped in dark cloth among candles and flowers" + SEM,
  "tbilisi_old#médio-dir"],
 # N036 el jefe de Rostov mira el lujo; se acerca al ataúd; le agarra la oreja al muerto
 ["rostov_boss|A stern older thief of about sixty in a plain dark coat, cropped grey hair, looking around the room with contempt" + SEM,
  "lux_house#detalhe-centro",
  "coffin_approach|The stern older man walking toward a coffin through a crowd of mourners, seen from behind, the inside of the coffin not visible" + SEM,
  "hand_reach|Close view of a hand reaching toward the edge of a coffin, nothing inside visible, candles behind" + SEM],
 # N037 "un ladrón debe vivir como ladrón, no como ministro"; todos salen; pierde el título
 ["rostov_boss#médio-dir",
  "mourners_leave|All the men in dark coats walking out of the luxurious house, leaving the door open, seen from the courtyard" + SEM,
  "coffin_room#médio-esq"],
 # N038 relatos nunca probados: pacto con empresarios clandestinos, 10 o 20 %
 ["south_dacha|A dacha in the south of Russia in 1979, men in suits and men in leather jackets seated facing each other at a garden table" + FAR + SEM,
  "cash_rubles|Stacks of Soviet ruble banknotes being divided into two piles on a table, hands only" + SEM,
  "underground_workshop|A clandestine workshop in a Soviet basement in 1979, workers sewing clothes at machines under bare bulbs" + SEM],
 # N039 el dinero cambiaba a los ladrones; en Moscú la policía decide estudiarlos
 ["thief_furcoat|A thief in an expensive fur hat and leather coat stepping out of a black Volga in winter in the 1980s" + SEM,
  "moscow_1985|A Moscow street in winter 1985 with Stalinist buildings, a trolleybus and snow" + SEM + NOFLAG,
  "cash_rubles#detalhe-centro"],
 # N040 Moscú 1985: el MVD reparte en secreto el informe 324
 ["mvd_1985|A Soviet Interior Ministry office in 1985 with a big desk, several telephones, net curtains and a filing cabinet" + SEM + NOFLAG,
  "secret_folder|A grey folder with a red diagonal band lying on a desk, completely blank cover, no writing",
  "mvd_office_1950#detalhe-centro",
  "typewriter_report#médio-dir"],
 # N041 primer intento del gobierno central de analizarlos como institución
 ["georgia_monograph#médio-dir",
  "chart_blank|A blackboard with a chalk diagram of empty boxes connected by lines, one box at the top, no letters" + SEM],
 # N042 Georgia lanza una campaña: 52 ladrones detenidos; armas, drogas, destierro
 ["tbilisi_police_night|Unmarked Volga cars of the Georgian police in a Tbilisi street at night, officers small in the distance" + FAR + SEM + NOFLAG,
  "tbilisi_police_night#médio-esq",
  "pistol_table|A pistol and a small paper packet on a police evidence table with a blank tag" + SEM,
  "tbilisi_old#detalhe-alto",
  "exile_village|A remote snowy village far from any city, a lone man in a coat walking down the only road" + SEM],
 # N043 a ninguno por ser ladrón en ley; muchos se mudan a Moscú
 ["law_codes#médio-esq",
  "train_moscow|A passenger train arriving at a Moscow station in 1986, men with suitcases on the platform" + SEM + NOFLAG,
  "thief_furcoat#médio-dir"],
 # N044 la URSS desaparece; en Nueva York los rusos ya pagaban a otra mafia
 ["kremlin_1991|The Kremlin at night in December 1991, snow, the dome of the Senate building with an empty flagpole" + SEM,
  "brooklyn_90s|A Brooklyn street in the early 1990s under the elevated subway, storefronts with blank signs" + SEM + NOFLAG,
  "cash_rubles#médio-esq"],
 # N045 CTA de inscripción (2 planos calmos de reuso del expediente 8, sin rótulo)
 ["exile_village#médio-esq",
  "train_moscow#médio-dir"],
 # N046 Washington 1996: subcomité del Senado; Anthony Casso, número dos de los Lucchese
 ["capitol_1996|The US Capitol in Washington in May 1996, spring trees, clear sky" + SEM + NOFLAG,
  "senate_hearing|A US Senate hearing room in 1996: senators on a raised wooden dais facing a witness table with microphones" + SEM + NOFLAG,
  f"casso_witness|{CASSO} seated at a witness table with a microphone, speaking" + SEM + "@@ANTHONY CASSO",
  "senators_listen|Three senators in suits listening from the dais, one leaning toward a microphone" + SEM + NOFLAG],
 # N047 fraude de la gasolina en Brooklyn; empresas fantasma
 ["gas_brooklyn|A gas station in Brooklyn at night in the early 1990s with blank price signs and a fuel tanker truck" + SEM + NOFLAG,
  "tanker_terminal|Fuel tanker trucks lined up at a terminal with big storage tanks, dusk" + SEM,
  "tanker_terminal#médio-dir"],
 # N048 un centavo por galón a tres familias; 500.000 dólares al mes
 ["casso_witness#médio-dir",
  "penny_pump|Close view of a single copper penny resting on a gasoline pump nozzle" + SEM,
  "club_payment|Two men in leather jackets handing an envelope to three men in suits at a Brooklyn social club table" + FAR + SEM,
  "dollar_bag|Stacks of dollar bills in an open gym bag on a car seat" + SEM],
 # N049 Brighton Beach 1995: el FBI detiene a Viacheslav Ivankov
 ["brighton_beach|Brighton Beach Avenue in 1995 under the elevated subway, shops with blank signs, Russian émigrés walking" + SEM + NOFLAG + "@@BRIGHTON BEACH",
  "brooklyn_90s#médio-dir",
  "fbi_arrest|Plainclothes agents in plain dark windbreakers without lettering leading a man out of an apartment building at dawn" + FAR + SEM + NOFLAG,
  f"ivan_portrait|{IVAN} looking straight ahead with a hard stare, a brick wall behind" + SEM + "@@VIACHESLAV IVANKOV",
  "arrivals_1992|A man in a leather jacket with a suitcase walking through an airport arrivals hall in 1992, seen from behind" + SEM],
 # N050 en Miami, otro emigrante soviético negociaba con un cártel colombiano
 ["miami_90s|Miami Beach in the 1990s with art deco hotels, palm trees and blank signs" + SEM + NOFLAG,
  "cartel_booth|Two men in pale suits meeting a heavyset man in a dark shirt in a dim nightclub booth" + FAR + SEM,
  "dollar_bag#detalhe-centro"],
 # N051 Hialeah, años 90: Ludwig Fainberg y su club Porky's
 ["porkys_club|A low strip-mall nightclub in Hialeah near Miami at night in the 1990s, a neon outline around a completely blank sign board, a parking lot with cars" + SEM + NOFLAG + "@@HIALEAH",
  f"fain_portrait|{FAIN} standing at the bar of a dim nightclub" + SEM + "@@LUDWIG FAINBERG",
  "odessa_port|The port city of Odessa in the 1960s with the long Potemkin stairs and ships in the harbour" + SEM + NOFLAG + "@@ODESA"],
 # N052 ofrece al cártel de Cali un submarino soviético por 35 millones
 ["cali_city|The city of Cali in Colombia in the 1990s, low towers and green hills behind" + SEM + NOFLAG + "@@CALI",
  "napkin_sub|Three men at a nightclub table, one sketching the outline of a submarine on a paper napkin, no writing" + SEM,
  "submarine_sea|A Soviet diesel submarine on the surface of a grey sea, plain dark hull without any number or marking" + FAR + SEM + NOFLAG],
 # N053 fotos junto a un submarino en una base naval rusa; nunca se entrega
 ["naval_base|A grey Russian naval base in the 1990s with rusting diesel submarines moored at a concrete pier, cranes, overcast, hulls without any number" + SEM + NOFLAG,
  "photo_sub|Three men in civilian coats posing for a photograph on a pier in front of a moored submarine" + FAR + SEM + NOFLAG,
  "naval_base#médio-dir"],
 # N054 agentes federales lo graban; 1997 acusado; culpable; deportado
 ["wiretap_van|Inside a surveillance van at night, a federal agent with headphones beside a cassette recorder" + SEM,
  "miami_courthouse|A federal courthouse in Miami with columns and palm trees in 1998" + SEM + NOFLAG,
  "deport_plane|A man in a plain shirt climbing the airstair of a plain white plane without any logo, two agents beside him" + FAR + SEM + NOFLAG],
 # N055 otros nombres buscaban un lugar al sol: la costa de España
 ["costa_blanca|The Spanish Mediterranean coast near Alicante in the early 2000s with white high-rises along a beach and palm trees" + SEM + NOFLAG,
  "spain_map|" + MAPA + ", showing the Iberian Peninsula and the western Mediterranean with the Balearic Islands, alone in a plain sea, no other land except the African coast at the bottom",  # o código desenha pinos: Madrid, Alicante, Mallorca (Calviá), Marbella
  "miami_90s#médio-dir"],
 # N056 cerca de Alicante 2003: un hotel celebra los 50 años de Zajar Kalashov
 ["alicante_hotel|A large resort hotel near Alicante at night in March 2003, lit terraces and palms, blank signs" + SEM + NOFLAG,
  "banquet_hall|A banquet hall with round tables and a big birthday cake, guests in suits raising glasses" + SEM,
  f"kala_portrait|{KALA} seated at the head of a banquet table, calm, a glass in his hand" + SEM + "@@ZAJAR KALASHOV",
  "spain_map#detalhe-centro"],
 # N057 un informante avisó; cámaras ocultas filman a los invitados
 ["informant_phone|A man in a coat making a call from a public phone booth at night, face turned away" + SEM,
  "hidden_camera|Close view of a tiny hidden camera lens in a ceiling fixture of a banquet hall" + SEM,
  "monitor_guests|A police monitor showing grainy footage of banquet guests, an officer's silhouette in front of it" + SEM],
 # N058 2005 operación Avispa: 28 detenidos, 800 cuentas; Oniani huye horas antes
 ["avispa_raid|Police cars with blue lights outside a luxury villa on the Spanish coast at dawn in 2005, officers small in the distance" + FAR + SEM + NOFLAG + "@@OPERACIÓN AVISPA",
  "dollar_bag#médio-esq",
  "oniani_leave|A man in a dark coat getting hurriedly into a car at night, face not visible" + FAR + SEM + "@@TARIEL ONIANI",
  "monitor_guests#médio-dir"],
 # N059 Kalashov cae en Dubái 2006; extradición; 2010 Audiencia Nacional: 7 años y medio
 ["dubai_2006|The skyline of Dubai in 2006 with towers under construction and cranes in the desert haze" + SEM + NOFLAG + "@@DUBÁI",
  "extradition_jet|A plain white jet without any logo on a runway at night, two officers escorting a man up the stairs" + FAR + SEM + NOFLAG,
  "audiencia_nacional|The sober stone courthouse of the Audiencia Nacional in Madrid, a few lawyers outside, grey day" + SEM + NOFLAG + "@@AUDIENCIA NACIONAL",
  "spanish_court|A Spanish courtroom with judges in black robes on a raised bench and a defendant behind a glass screen" + SEM + NOFLAG,
  "kala_portrait#médio-dir"],
 # N060 el jefe ruso de más rango preso fuera de Rusia; en Mallorca, otra operación
 ["cable_paper|A diplomatic cable printout on an embassy desk, " + ILEG,
  f"kala_cell|{KALA} sitting on the bunk of a plain prison cell in Spain, hands clasped" + SEM,
  "mallorca_coast|The coast of Mallorca with cliffs, pine trees, turquoise sea and villas on the hillside" + SEM + NOFLAG,
  "alicante_hotel#detalhe-alto"],
 # N061 Mallorca 2008: operación Troika; en Calviá detienen a Guennadi Petrov; Tambov
 ["calvia_villa|A luxury villa above the sea in Calvià, Mallorca, at dawn in June 2008, pool and palms, police cars at the gate far away" + SEM + NOFLAG + "@@CALVIÁ",
  "troika_raid|Officers in plain dark clothes without lettering entering a villa garden at dawn" + FAR + SEM + NOFLAG + "@@OPERACIÓN TROIKA",
  f"petrov_portrait|{PETROV} standing on a villa terrace above the sea, unsmiling" + SEM + "@@GUENNADI PETROV",
  "stpete_canal|Saint Petersburg in the 1990s, a grey canal embankment with old pastel facades and a dark Lada parked by the railing, overcast sky" + SEM + NOFLAG + "@@SAN PETERSBURGO"],
 # N062 17 millones en efectivo y dos yates; un icono ortodoxo que valía más que el Bentley
 ["cash_seized|Stacks of euro and dollar banknotes laid out on a long table, hands of officers counting" + SEM,
  "yachts|Two large white yachts moored at a Mallorca marina, plain hulls without names" + SEM + NOFLAG,
  "icon_bentley|An old Russian Orthodox icon with gold leaf hanging on the wall of a villa salon, through the window a dark green Bentley parked in the driveway" + SEM],
 # N063 2010: el fiscal José Grinda: Rusia, Bielorrusia y Chechenia, estados mafiosos
 [f"grinda_portrait|{GRINDA} sitting at a desk in a Madrid office with case files" + SEM + NOFLAG + "@@JOSÉ GRINDA",
  "grinda_portrait#médio-dir",
  "east_map|" + MAPA + ", showing eastern Europe and the Caucasus from the Baltic Sea to the Caspian Sea",  # o código desenha pinos: Rusia (Moscú), Bielorrusia (Minsk), Chechenia (Grozni)
  "cable_paper#médio-dir"],
 # N064 Petrov se va a Rusia en 2012 y no vuelve; 2018: absueltos los 17
 ["airport_departure|A man of about sixty-four in a light jacket walking alone toward a departure gate in an airport, seen from behind" + SEM,
  "petrov_portrait#médio-dir",
  "audiencia_nacional#médio-dir",
  "spanish_court#médio-esq",
  "ruling_bound|A thick bound court ruling on a bench, completely blank cover, no writing"],
 # N065 la justicia española no pudo probarlo; Washington y Moscú, otros papeles
 ["ruling_bound#detalhe-alto",
  "icon_bentley#detalhe-centro",
  "treasury_dc|The neoclassical facade of the US Treasury building in Washington with its long colonnade on a winter day" + SEM + NOFLAG],
 # N066 Washington 2017: el Tesoro sanciona a los ladrones en ley
 ["treasury_office|An office inside the US Treasury in December 2017, an official signing documents at a desk, snow outside the window" + SEM + NOFLAG,
  "treasury_dc#detalhe-alto",
  "sanctions_list|A printed list of names with an official seal lying on a desk, " + ILEG],
 # N067 nacida en los campos estalinistas; biografía criminal ideal; Kalashov en la lista
 ["gulag_camp_snow#médio-esq",
  "ring_tattoos|A man's hand resting on a table with tattooed rings on the fingers and a star on the back of the hand, simple symbols, no letters" + SEM,
  "kala_portrait#detalhe-alto",
  "sanctions_list#detalhe-centro"],
 # N068 abril 2019: el presidente firma la reforma del Código Penal: 8 a 15 años por el rango
 ["kremlin_2019|The Kremlin in spring 2019 seen from the Moskva river embankment, red walls and towers" + SEM + NOFLAG,
  "kremlin_2019#detalhe-alto",
  "putin_sign|A man resembling Vladimir Putin in a dark suit signing a completely blank document at a desk in a Kremlin office, " + ILEG + SEM + NOFLAG,
  "criminal_code|A thick Russian criminal code volume with a plain dark cover, no lettering, on a desk",
  "throne_chair#médio-dir"],
 # N069 bastaba probar el rango; la policía buscó lo que siempre llevaban encima
 ["chart_blank#detalhe-alto",
  "police_photo_tattoo|A Russian police investigator photographing the tattooed back of a man standing against a wall, seen from behind" + SEM,
  "star_shoulder#médio-esq",
  "tattoo_chest#médio-dir"],
 # N070 Cierre: Moscú 2020: Shalva Ozmanov, sobrino nieto de Kalashov
 ["moscow_court_ext#médio-dir",
  f"ozm_seated|{OZM} seated inside the glass cage of a Russian courtroom, looking down at his hands" + SEM + NOFLAG + "@@SHALVA OZMANOV",
  "ozm_cage#detalhe-centro",
  "kala_cell#médio-dir",
  "kala_portrait#médio-esq"],
 # N071 primera condena en Moscú por ese delito; el peritaje lee los tatuajes
 ["expert_tattoo|A forensic expert in a white lab coat examining enlarged photographs of tattoos with a magnifying glass at a desk" + SEM,
  "expert_report#médio-dir",
  "judge_bench#médio-esq"],
 # N072 Danzig Baldáiev, guardia en Leningrado; estrellas en las rodillas
 ["kresty_prison|The red-brick Kresty prison in Leningrad on the bank of the Neva, cross-shaped blocks and a church dome, winter" + SEM + NOFLAG,
  "baldaev_drawing|A man of about sixty in the 1980s, a former prison guard with short grey hair, drawing tattoo designs in ink at a desk in a Leningrad flat" + SEM + "@@DANZIG BALDÁIEV",
  "tattoo_drawings|Sheets of ink drawings of tattoo designs (stars, churches with domes, daggers) spread on a desk, simple symbols, no letters or words" + SEM,
  "knee_stars|Close view of two bare knees each tattooed with a large eight-pointed star in blue-black ink" + SEM],
 # N073 su ley vivió en la palabra y en la piel; hasta 2019; la piel fue la prueba
 ["thieves_circle#médio-dir",
  "tattoo_back#detalhe-centro",
  "criminal_code#detalhe-alto",
  "evidence_easel|An enlarged photograph of a tattooed eight-pointed star on an easel in a Russian courtroom beside the empty witness stand" + SEM + NOFLAG],
 # N074 pregunta final
 ["ozm_cage#médio-dir",
  "star_shoulder#detalhe-alto",
  "dossier_desk#detalhe-centro"],
]

THUMBS = [
    {"id": "thumb-A", "prompt": "Ink graphic novel illustration: extreme close-up of the bare shoulder and collarbone of a man, no face, filling the left half of the frame, a large eight-pointed star tattooed on the skin below the collarbone in blue-black ink with clean sharp points, cold side light from the left with hard shadows on the skin, the entire right half of the frame plain empty dark slate, no yellow, not a compass rose, no other tattoos, no lettering, no text, no letters, no numbers, no hex codes"},
    {"id": "thumb-B", "prompt": "Ink graphic novel illustration: one large wooden coat hanger (at least 60% of the frame height) hanging on a nail on a frosty plank wall of a labour camp barracks at night, on it a grey quilted padded prisoner jacket (telogreika) with a plain blank chest patch, and on the hook a grey Soviet ushanka fur hat with a large red Soviet star on the front, cold bluish light, frost on the boards, no people, no lettering, no text, no letters, no numbers, no hex codes"},
    {"id": "thumb-B2", "prompt": "Ink graphic novel illustration: in bright daylight, one large wooden coat hanger (at least 60% of the frame height) hooked on a shiny chrome rail of a yacht, on it a white linen suit jacket, directly behind the jacket only the dark navy-blue hull of the yacht, around and above it a vivid blue sunny sea and a clear pale sky filling the upper part, the whole image much brighter than a night scene, no people, no villa, no flag, no lettering, no text, no letters, no numbers, no hex codes"},
    {"id": "thumb-C", "prompt": "Ink graphic novel illustration: a Russian courtroom with dark wood panels, in the left foreground a man standing inside a large glass defendant's cage, the glass cage the largest element and the brightest area of the frame, the man facing the viewer with both hands on the glass, his face half in shadow, plain dark sweater, no visible tattoos, in the right background behind an empty judges' bench a large Russian double-headed eagle coat of arms in pale bronze relief (at least a quarter of the frame height) and a Russian flag on a pole with three horizontal stripes white on top, blue in the middle, red at the bottom, cold light, no other people, no lettering, no text, no letters, no numbers, no hex codes"},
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
