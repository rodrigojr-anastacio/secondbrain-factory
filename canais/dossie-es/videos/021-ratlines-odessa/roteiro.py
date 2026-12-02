#!/usr/bin/env python3
"""Fonte única do dossie-es 021 (ODESSA y las rutas de las ratas): roteiro + planos. Gera SCRIPT.md, blocos.json, cenas.json, STORYBOARD.md e storyboard.json.
Uso: python3 roteiro.py (na pasta do vídeo). Geração copiada do 020-mafia-rusa.

Embalagem aprovada no crivo r2 (02/12/2026, EMBALAGEM.md/CRIVO.md):
  A/T1 "Cómo los nazis llegaron a Argentina con papeles de un obispo, la Cruz Roja y Perón" + maleta com etiquetas Cruz Vermelha/Argentina, sello "APÁTRIDA" (objeto-simbolo, controle)
  B/T2 "ODESSA: la red nazi que sacó a criminales de guerra hacia Argentina" + página de passaporte argentino com o escudo, "RED NAZI" (documento-evidencia)
  C/T3 "Perón y el obispo que le pidió 5.000 visados para nazis | Expedientes de la red nazi" + Perón de uniforme branco, tira datilografada "«SOLDADOS»" (rosto-emocao)
Ângulo (ANGULO.md): la red de papeles: cada expediente es un papel datado y quién lo firmó; "ODESSA" es el nombre que el mundo le dio.
Hook = la carta de Hudal a Perón (31/08/1948) + el pedido de Stangl a la Cruz Roja como apátrida con la dirección del obispo.

Sintaxe dos planos (campo s): "chave|prompt" nova · "chave" reuso · "chave#enq" reuso com enquadramento · + "@@TEXTO" rótulo.
"""
import json, math, re, sys
from pathlib import Path

WPS = 2.38           # palavras/s medidas no 001–020 (erro de 1–3%)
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
TITULO = "Cómo los nazis llegaron a Argentina con papeles de un obispo, la Cruz Roja y Perón"
TITULOS = ("T1 Cómo los nazis llegaron a Argentina con papeles de un obispo, la Cruz Roja y Perón / "
           "T2 ODESSA: la red nazi que sacó a criminales de guerra hacia Argentina / "
           "T3 Perón y el obispo que le pidió 5.000 visados para nazis | Expedientes de la red nazi")
PROMESSA = ("Papel por papel, quién firmó la salida de los criminales nazis hacia la Argentina: un obispo en Roma, "
            "la Cruz Roja y el gobierno de Perón (y hasta el Ejército de EE. UU.), y por qué la 'ODESSA' de las novelas nunca hizo falta.")
sys.path.insert(0, str(Path.home() / "workspace/fabrica-youtube/canais/dossie-es/cta/inscricao"))
from inscricao import TEXTO as CTA_INSCRICAO

B = []
def cap(titulo): B.append({"cap": titulo})
def b(t, *s, card=None, ideia=False): B.append({"t": t, "s": list(s), "card": card, "ideia": ideia})

# ───────────────────────── HOOK ─────────────────────────
cap("Hook")
b("Roma, agosto de mil novecientos cuarenta y ocho. Un obispo austríaco escribe a Juan Perón, presidente de la Argentina.", card="ROMA, 1948")
b("Le pide cinco mil visados. No para refugiados, dice. Para soldados.")
b("Seis días antes, un fugitivo pidió a la Cruz Roja un documento de viaje. Se declaró apátrida. Dio como domicilio la dirección del obispo. Había dirigido Treblinka.")
b("Esta es TODA la historia de la ODESSA, la red nazi que llevó criminales de guerra a la Argentina. Y de quién firmó cada papel.", ideia=True)

# ───────────────────────── 1. EL CÓNSUL ─────────────────────────
cap("1. El Cónsul")
b("El Cónsul. Madrid, treinta de agosto de mil novecientos cuarenta y cuatro. El agregado naval de Estados Unidos envía un informe secreto.", card="MADRID, 1944")
b("Según el informe, alemanes en España consiguen pasaportes argentinos. Los emite el consulado en Lisboa. Y como lugar de nacimiento, muchas veces escriben: Buenos Aires.")
b("Hay una condición. Quien recibe el pasaporte firma que seguirá trabajando para la Patria, si hace falta. Es decir, para Alemania.")
b("En octubre de mil novecientos cuarenta y cinco, otro informe estadounidense apunta a Barcelona: el cónsul argentino vende pasaportes a nazis y a agentes, por cinco a siete mil dólares.")
b("Desde mil novecientos cuarenta y tres mandaba en Argentina un gobierno militar, con el coronel Perón como figura central. Pero otros papeles iban a salir de Roma. De un colegio croata.", ideia=True)

# ───────────────────────── 2. EL COLEGIO ─────────────────────────
cap("2. El Colegio")
b("El Colegio. Roma, doce de febrero de mil novecientos cuarenta y siete. Un agente del contraespionaje del ejército estadounidense, el CIC, informa sobre un edificio de la Vía Tomacelli.", card="ROMA, 1947")
b("Es el Colegio de San Jerónimo de los Ilirios, de sacerdotes croatas. Según el agente, lo vigilan jóvenes ustachas armados, vestidos de civil. Y dentro se saludan con el saludo ustacha.")
b("Los ustachas gobernaron Croacia como aliados de Hitler. Según el Museo del Holocausto de Estados Unidos, solo en Jasenovac asesinaron a entre setenta y siete mil y noventa y nueve mil personas.")
b("El informe sitúa allí, entre otros, al jefe del Estado ustacha, Ante Pavelić. Según el agente, quien mueve los hilos es un sacerdote: Krunoslav Draganović.")
b("Los americanos guardan el informe en su caja fuerte. Según el historiador Gerald Steinacher, ni siquiera avisan a los británicos. Para salir de Italia, esos hombres necesitaban un papel. Y ese papel llevaba una cruz roja.", ideia=True)

# ───────────────────────── 3. EL FORMULARIO ─────────────────────────
cap("3. El Formulario")
b("El Formulario. Roma, mil novecientos cuarenta y seis. En una oficina de la Cruz Roja Internacional se llena el formulario diez mil cien: un documento de viaje para quien la guerra dejó sin papeles.", card="ROMA, 1946")
b("Para llenarlo bastan dos testigos. Cuesta cincuenta liras.")
b("El truco, según Steinacher: declararse apátrida, o alemán del Tirol del Sur, con la carta de un sacerdote. Una delegada de la Cruz Roja en Roma lo explicó hablando de un obispo que firmaba muchas de esas cartas: ¿cómo íbamos a negar la palabra de un sacerdote?")
b("En julio de mil novecientos cuarenta y siete, la Cruz Roja informa a Estados Unidos de veinticinco mil documentos emitidos. Según Steinacher, para mil novecientos cincuenta y uno son al menos ciento veinte mil. La gran mayoría, para refugiados de verdad.")
b("Pero no todos. Y en la embajada estadounidense en Roma, un funcionario ya había empezado a hacer preguntas.", ideia=True)

# ───────────────────────── 4. EL INFORME ─────────────────────────
cap("4. El Informe")
b("El Informe. Roma, quince de mayo de mil novecientos cuarenta y siete. Vincent La Vista, funcionario estadounidense, firma un informe secreto sobre la emigración ilegal a través de Italia.", card="ROMA, 1947")
b("Sobre los documentos de la Cruz Roja escribe que valen como identidad, pero en realidad no identifican nada. El nombre es casi siempre inventado. La foto, pegada con cola común.")
b("Y apunta a la Iglesia: llama al Vaticano la mayor organización de ese tráfico. Steinacher cree que exagera: fueron clérigos y oficinas de la Iglesia, no el Vaticano.")
b("La Vista pide suspender esos documentos. En Washington hay una reunión secreta. No se decide nada. El informe no será público hasta mil novecientos ochenta y cuatro.")
b("Mientras tanto, desde Buenos Aires, el gobierno de Perón mira hacia Italia. Y manda a su propio hombre.", ideia=True)

# ───────────────────────── 5. EL ENVIADO ─────────────────────────
cap("5. El Enviado")
b("El Enviado. Buenos Aires, diciembre de mil novecientos cuarenta y siete. Carlos Fuldner vuelve a Europa como enviado personal del presidente Perón.", card="BUENOS AIRES, 1947")
b("Fuldner, hijo de alemanes, había nacido en Buenos Aires. Fue capitán de las SS. En mil novecientos cuarenta y cinco viajó a Madrid a preparar rutas de fuga. En mil novecientos cuarenta y siete escapó a la Argentina.")
b("Allí lo contrata Rodolfo Freude, jefe de Informaciones de la Presidencia. Ahora Fuldner trabaja desde Génova, con la Delegación Argentina de Inmigración en Europa.")
b("Según Steinacher, el consulado argentino en Roma da al menos cuatrocientos visados por mes; en abril de mil novecientos cuarenta y ocho, más de mil.")
b("En las cartas que llegan a un colegio de Roma, a Fuldner lo llaman Don Carlos. Y el rector de ese colegio esperaba visitas.", ideia=True)

# ───────────────────────── 6. EL PUENTE ─────────────────────────
cap("6. El Puente")
b("El Puente. Roma, verano de mil novecientos cuarenta y ocho. Franz Stangl, excomandante de los campos de exterminio de Sobibor y Treblinka, lleva meses fugado de una cárcel austríaca.", card="ROMA, 1948")
b("Años después se lo contaría a la periodista Gitta Sereny. Al cruzar un puente sobre el Tíber, se encuentra con un antiguo camarada. Que le pregunta si va a ver al obispo.")
b("El obispo es Alois Hudal, rector del colegio alemán de Santa María del Ánima. Según Stangl, lo recibe con las dos manos extendidas: usted debe de ser Franz Stangl. Lo estaba esperando.")
b("El veinticinco de agosto, Stangl pide su documento a la Cruz Roja como Paul Stangl, apátrida, con la dirección del Ánima. Cuando nota que el nombre no está bien, según Sereny, el obispo le responde: mejor no despertar al perro que duerme.")
b("Según su secretario, en el Ánima siempre había cuatro o cinco nazis escondidos. Y seis días después del pedido de Stangl, Hudal le escribió a Buenos Aires.", ideia=True)

# ───────────────────────── 7. LA CARTA ─────────────────────────
cap("7. La Carta")
b("La Carta. Roma, treinta y uno de agosto de mil novecientos cuarenta y ocho. El obispo Hudal le escribe al presidente Perón.", card="ROMA, 1948")
b("Le pide cinco mil visados: tres mil para alemanes y dos mil para austríacos. Según los historiadores que la leyeron, no los llama refugiados. Los llama combatientes antibolcheviques. Dice que su sacrificio salvó a Europa del dominio soviético.")
b("No se conoce una respuesta de Perón. Pero en mil novecientos sesenta y nueve, Perón le contó al historiador Félix Luna qué les había dicho a sus amigos alemanes en mil novecientos cuarenta y cinco: si Argentina no entraba en la guerra, ellos irían a Núremberg.")
b("Hudal tenía respaldo. En abril de mil novecientos cuarenta y nueve, según Steinacher, monseñor Giovanni Montini, de la Secretaría de Estado, le envía treinta mil liras para el comité de ayuda a austríacos que Hudal presidía. Y le escribe que el Papa bendice su trabajo. Montini sería Pablo Sexto.")
b("En sus memorias, publicadas tras su muerte, Hudal escribió que había arrancado a muchos de los llamados criminales de guerra de sus verdugos, con documentos falsos. Dos meses después de su carta, llegaba a Buenos Aires otro papel de la Cruz Roja, emitido en Roma. Con un pasajero que no era quien decía ser.")

# ───────────────────────── 8. EL HÚNGARO ─────────────────────────
cap("8. El Húngaro")
b("El Húngaro. Puerto de Buenos Aires, seis de noviembre de mil novecientos cuarenta y ocho. Del vapor Sestriere baja un pasajero con un documento de la Cruz Roja, número setenta y cuatro mil trescientos sesenta y nueve.", card="BUENOS AIRES, 1948")
b("Según el documento, es Pál Aranyos, ingeniero húngaro, viudo y con tres hijos. Lo emitieron en Roma, en julio. El dos de diciembre, el CIC informa quién es en realidad: Ante Pavelić. El jefe del Estado ustacha, el mismo de la lista del colegio de la Vía Tomacelli.")
b("En julio de mil novecientos cuarenta y nueve, la Cámara de Diputados argentina pide informes sobre su presunta llegada en un barco italiano. El gobierno de Perón lo niega.")
b("El diez de abril de mil novecientos cincuenta y siete, le disparan en El Palomar, cerca de Buenos Aires. Sobrevive, huye a Chile y luego a la España de Franco. Muere en Madrid en mil novecientos cincuenta y nueve, por complicaciones de sus heridas.")
b("Para entonces, los americanos ya habían puesto por escrito cómo funcionaba esa ruta. Y le habían dado un nombre.", ideia=True)

b(CTA_INSCRICAO, ideia=True)

# ───────────────────────── 9. LA COPIA ─────────────────────────
cap("9. La Copia")
b("La Copia. Viena, doce de julio de mil novecientos cuarenta y ocho. Dos agentes del CIC firman un informe con un asunto muy claro, en inglés: Rat Line. La línea de las ratas, de Austria a Sudamérica.", card="VIENA, 1948")
b("Es un trato con el padre Draganović. Los agentes ayudan a salir de Alemania a personas que le interesan a él. Él consigue visados argentinos para personas que le interesan al CIC.")
b("El informe lo admite: algunas personas de Draganović podrían interesar a la desnazificación. Y también a los rusos. Por eso, la operación no puede recibir aprobación oficial.")
b("Diez de abril de mil novecientos cincuenta. Otro informe cuenta la historia de la línea de las ratas italiana, y describe a Draganović como fascista y criminal de guerra fichado. Por esa ruta salió Klaus Barbie en mil novecientos cincuenta y uno: está en nuestro expediente de la Gestapo.")
b("Al pie del documento, alguien escribió a mano: copia número dos, quemada el catorce de abril. El nombre de la ruta lo escribió el ejército estadounidense. El otro nombre, ODESSA, ya circulaba como rumor en sus archivos. Pero daría la vuelta al mundo diecisiete años después.", ideia=True)

# ───────────────────────── 10. LA NOVELA ─────────────────────────
cap("10. La Novela")
b("La Novela. Marzo de mil novecientos sesenta y siete. Una semana después de la detención de Franz Stangl en Brasil, Simon Wiesenthal cuenta cómo lo encontró.", card="MARZO, 1967")
b("Y anuncia algo más: existe una organización de antiguos miembros de las SS que protege a los criminales de guerra. Se llama Odessa.")
b("Dos años después, según Steinacher, una carpeta vieja del ministerio austríaco sobre contrabandistas del Tirol recibe una tapa nueva: Organización ODESSA.")
b("En mil novecientos setenta y dos, el británico Frederick Forsyth publica la novela Odessa. En mil novecientos setenta y cuatro llega la película.")
b("Pero los fiscales alemanes de Ludwigsburg, que revisaron miles de documentos, le dijeron a Gitta Sereny, para su libro de mil novecientos setenta y cuatro, que no podían autenticar a la Odessa. Lo que los archivos sí muestran es otra cosa: firmas. Y en Buenos Aires, números.", ideia=True)

# ───────────────────────── 11. LOS NÚMEROS ─────────────────────────
cap("11. Los Números")
b("Los Números. Buenos Aires, mil novecientos noventa y ocho. Seis años antes, un decreto de Menem había levantado el secreto de los archivos sobre nazis. Wiesenthal lo llamó puro show.", card="BUENOS AIRES, 1998")
b("El periodista Uki Goñi pasa meses en el archivo de Migraciones, en el antiguo Hotel de Inmigrantes. Cada inmigrante tenía un expediente de desembarco, con su número.")
b("Goñi encuentra dos seguidos, de mil novecientos cuarenta y ocho: el doscientos once mil setecientos doce y el doscientos once mil setecientos trece. Uno era el de Erich Priebke. El otro, el de Josef Mengele.")
b("Según Goñi, llegaron en barcos distintos y con siete meses de diferencia. El expediente de Adolf Eichmann también se abrió en mil novecientos cuarenta y ocho, aunque él llegó en mil novecientos cincuenta.")
b("Para Goñi, es la prueba de un sistema organizado. Pero cuando pidió ver los expedientes completos, le dijeron que no había nada.", ideia=True)

# ───────────────────────── 12. LA HOGUERA ─────────────────────────
cap("12. La Hoguera")
b("La Hoguera. Buenos Aires, veintiséis de octubre de mil novecientos noventa y ocho. Goñi se reúne con el director de Migraciones, Hugo Franco.", card="BUENOS AIRES, 1998")
b("Según Goñi, Franco le dice: no hay nada, nada, nada. Y que, de haber podido, habría quemado esos papeles viejos. Pero el Congreso no lo dejó.")
b("El cuatro de diciembre, según Goñi, un funcionario lo saca al parque frente al antiguo hotel. Habla bajo: esos expedientes eran muy comprometedores. Los destruyeron hace dos años. Y eso no se podía poner en una carta oficial.")
b("Según Goñi, otros funcionarios le dan el detalle: una hoguera de noche, en mil novecientos noventa y seis, detrás del antiguo hotel, al borde del muelle. Todo desapareció. Y los papeles de esta red no estaban solo en Buenos Aires.", ideia=True)

# ───────────────────────── CIERRE ─────────────────────────
cap("Cierre. La Respuesta")
b("Cierre. La Respuesta. Los papeles que ardieron en Buenos Aires dejaron huella en otros países: los formularios, en Ginebra; los informes del CIC, en Estados Unidos; la carta del obispo, en el archivo de su colegio en Roma.")
b("En dos mil veintitrés, el rector del Ánima pidió perdón a los sobrevivientes por el papel de Hudal. De la respuesta de Perón a los cinco mil visados, en cambio, hasta hoy no se conoce nada.")
b("La ODESSA de las novelas tenía una jerarquía secreta que nadie pudo probar. La red de verdad se sostuvo con algo más simple: papeles. Y gente con autoridad dispuesta a firmarlos.", ideia=True)
b("Y tú, ¿quién crees que debió rendir cuentas primero: el obispo, la Cruz Roja, los americanos o el gobierno de Perón? Déjalo en los comentarios. Y cómo cayó otro viajero de esta ruta está en nuestro expediente del Mossad.")

# ───────────────────────── STORYBOARD ─────────────────────────
SEM = ", no lettering anywhere, every sign blank"
NOFLAG = ", no flags"
FAR = ", seen from far away, no bodies, no blood"
ILEG = "the writing only as faint completely illegible blurred lines, no readable letters"
MAPA = "flat scan of an old printed paper map seen from directly above, muted colors, only coastlines, rivers and terrain shading, completely blank: no labels, no text, no letters, no pins, no markers, no arrows, no table, no frame, no ocean names"
NOSALUTE = "arms at their sides, nobody saluting"
# Personagens ("resembling" só para figura pública, nunca foto; roupa civil ou batina, sem insígnias, sem quepe; adultos realistas)
HUDAL = "a bishop of about sixty-three in 1948 resembling Alois Hudal, heavy-set Austrian man, round glasses, grey hair, black cassock with a purple sash and a purple skullcap"
HUDAL_OLD = "an elderly bishop in his seventies resembling Alois Hudal, thinning white hair, round glasses, black cassock with a purple sash and a purple skullcap"
STANGL = "a tall man of about forty in 1948 resembling Franz Stangl, lean face, short dark hair, plain worn civilian jacket over an open-collar shirt, bareheaded"
PERON = "a man of about fifty resembling Juan Perón in the late 1940s, confident half-smile, slicked-back dark hair, dark civilian suit and tie, bareheaded"
PERON69 = "an elderly man of seventy-three resembling Juan Perón in exile in 1969, white hair, dark suit and tie, bareheaded"
PAVE = "a heavy-set man of about fifty-nine in 1948 resembling Ante Pavelić, receding dark hair, heavy jowls, plain dark civilian suit and tie, bareheaded"
DRAGA = "a Croatian priest of about forty-five in 1947 resembling Krunoslav Draganović, round face, dark hair, black cassock with a white collar, bareheaded"
FULD = "a man of about thirty-seven in 1948 resembling Carlos Fuldner, fair hair, athletic build, light civilian suit and tie, bareheaded"
FREUDE = "a stout man of about forty-five in 1947 resembling Rodolfo Freude, dark hair combed back, dark civilian suit and tie, bareheaded"
WIES = "a man of about fifty-eight in 1967 resembling Simon Wiesenthal, grey hair, bushy grey moustache, dark suit and tie, bareheaded"
WIES84 = "an old man of about eighty-four in 1992 resembling Simon Wiesenthal, white hair, bushy white moustache, dark suit and tie, bareheaded"
GONI = "a man of about forty-five in 1998 resembling the journalist Uki Goñi, wavy dark hair, casual jacket over a plain shirt"
MONTI = "a priest of about fifty-one in 1949 resembling Giovanni Montini, thin ascetic face, prominent ears, black cassock with a purple sash, bareheaded"
LAVISTA = "an American embassy official of about forty in 1947 resembling Vincent La Vista, short dark hair, dark suit and tie, bareheaded"
STEIN = "a historian of about fifty resembling Gerald Steinacher, short brown hair, glasses, tweed jacket"
SERENY = "a woman journalist of about fifty in 1971 resembling Gitta Sereny, short brown-grey hair, plain cardigan"
LUNA = "a historian of about forty-three in 1969 resembling Félix Luna, dark hair, glasses, plain jacket and tie"
FORS = "a British writer of about thirty-four in 1972 resembling Frederick Forsyth, dark wavy hair, sideburns, open-collar shirt"
MENEM = "a man of about sixty-two in 1992 resembling Carlos Menem, long sideburns, dark hair, dark suit and tie"
FRANCO = "a heavy-set Argentine official of about fifty-five in 1998, thinning grey hair, grey suit and tie, bareheaded"

SB = [
 # N001 Roma 1948: el obispo escribe a Perón
 [f"rome_1948|Rome in August 1948: terracotta rooftops and the great dome of Saint Peter's in hazy summer light seen from a hill" + SEM + NOFLAG,
  f"hudal_desk|{HUDAL} sitting at a heavy desk in a book-lined study, writing with a fountain pen on a sheet of paper, warm lamp light" + SEM + "@@ALOIS HUDAL",
  f"peron_portrait|{PERON} seated at a presidential desk in a formal office with tall windows, hands folded, looking at the viewer" + SEM + NOFLAG + "@@JUAN PERÓN"],
 # N002 cinco mil visados; no para refugiados, para soldados
 [f"letter_blank|A typed letter lying on a desk under a lamp beside a fountain pen, " + ILEG,
  f"soldiers_far|A long column of weary men in plain grey worn uniforms without any insignia marching away along a country road, seen from behind and far away, {NOSALUTE}" + FAR],
 # N003 seis días antes: fugitivo, Cruz Roja, apátrida, dirección del obispo; dirigió Treblinka
 ["redcross_window|A plain wooden counter in a Red Cross office in Rome in 1948, a clerk in a dark suit behind it, a stamp pad, a queue of men in worn coats seen from behind" + SEM,
  f"stangl_applicant|{STANGL} leaning over a counter filling in a printed form with a pen, a clerk across from him" + SEM + "@@FRANZ STANGL",
  "form_blank|A blank printed travel-document form lying on a counter beside a round rubber stamp, the lines for the name left empty, " + ILEG,
  "treblinka_far|An empty flat field in dusk light with a long barbed wire fence, a lone wooden watchtower and a railway spur ending in nothing, bare ground, no people" + FAR + SEM],
 # N004 frase-ancla: TODA la historia de la ODESSA
 ["papers_stack|A tall stack of old passports and travel documents tied with string on a dark desk under a green lamp, every cover blank, no lettering" + SEM,
  "odessa_map|" + MAPA + ", showing Europe on the upper right, the Mediterranean, the Atlantic Ocean in the middle and South America on the lower left, Italy and Argentina clearly visible",  # o código desenha pinos: Roma, Génova, Buenos Aires + seta
  "hand_stamp|A hand pressing a round rubber stamp onto a blank sheet of paper, an ink pad beside it, dark desk, cold light, no lettering",
  "file_cabinet|Rows of dark grey steel filing cabinets in an archive hall, one drawer pulled open showing brown folders, no labels" + SEM],
 # N005 El Cónsul: Madrid 30/08/1944, adjunto naval de EE. UU.
 ["madrid_1944|A wide Madrid boulevard in 1944 with trams and tall stone buildings, a few cars of the 1930s, overcast light" + SEM + NOFLAG,
  "naval_attache|An American naval attaché of 1944 in a plain dark civilian suit typing a report at a desk in an embassy office, a window with Madrid rooftops, the sheet in the typewriter blank, bareheaded" + SEM,
  "secret_report|A thin folder with a plain red band lying on a desk beside a typewriter, completely blank cover, no writing",
  "embassy_madrid|The stone facade of a 1940s embassy building in Madrid with a plain empty flagpole and a black car parked at the curb" + SEM + NOFLAG],
 # N006 pasaportes argentinos en Lisboa; lugar de nacimiento Buenos Aires
 ["lisbon_consulate|A narrow consulate building in Lisbon in 1944 on a hillside street with tiled walls, a blank brass plaque, a tram passing" + SEM + NOFLAG,
  "argentine_passport|A closed dark-blue passport booklet lying on a desk, with a plain golden sun emblem on the cover, no lettering, no text",
  "passport_page|An open passport page of cream paper with faint light-blue guilloche, the fields and the photo glued on completely illegible, " + ILEG + "@@NACIDO EN: BUENOS AIRES",
  "german_men_cafe|Two men in 1940s civilian suits at a Madrid café table with coffee cups, one sliding a small booklet across the table, seen from across the room, faces in shadow" + SEM],
 # N007 condición: seguir trabajando para la Patria
 ["signing_pledge|A man in a dark suit signing a sheet of paper at a consulate desk while an official watches, plain wall behind them, no flag, no banner, no flagpole anywhere, the sheet completely blank, " + ILEG,
  "embassy_gate|A quiet Madrid street with the closed iron gate of a villa behind a hedge, a black car parked, evening light" + SEM + NOFLAG,
  "pledge_paper|A single sheet with a wax seal and a ribbon lying on a dark desk, " + ILEG],
 # N008 Barcelona oct. 1945: el cónsul vende pasaportes por 5-7 mil dólares
 ["barcelona_1945|The seafront promenade of Barcelona in October 1945 with palm trees, old harbour cranes and a grey morning sea" + SEM + NOFLAG,
  "consul_desk|A stout Argentine consul of 1945 in a dark suit with a moustache counting a thick bundle of banknotes at his desk, a man in a hat standing opposite him, faces partly in shadow" + SEM + NOFLAG,
  "banknotes_passports|A pile of plain banknotes without any numbers or lettering next to three closed passports on a wooden table",
  "buyers_waiting|Three men in 1940s overcoats and hats waiting on a bench in a consulate corridor, faces turned away, suitcases at their feet" + SEM],
 # N009 desde 1943 gobierno militar; papeles también saldrán de Roma
 ["coup_1943|The pink presidential palace of Buenos Aires in 1943 with soldiers in plain khaki uniforms without any insignia standing far away in front of it, small figures, " + NOSALUTE + SEM + NOFLAG,
  f"peron_colonel|{PERON} standing at a window of a government building in 1943 looking out at a plaza, hands behind his back" + SEM + NOFLAG,
  "pink_palace|The pink presidential palace of Buenos Aires in 1944 seen across the plaza, a few passers-by, soft light" + SEM + NOFLAG,
  "rome_street_1947|A narrow Roman street of 1947 leading to a plain stone building with shuttered windows, cobblestones, wet after rain" + SEM + NOFLAG],
 # N010 El Colegio: Roma 12/02/1947, agente del CIC, Vía Tomacelli
 ["via_tomacelli|A Roman street of 1947 (Via Tomacelli) with tall ochre buildings of five storeys, cobblestones, a few parked cars of the 1940s, overcast winter light" + SEM + NOFLAG + "@@VÍA TOMACELLI",
  "cic_agent|An American Army counter-intelligence agent of 1947 in a plain trench coat and hat standing in a doorway across the street, hands in his pockets, hat brim low, observing" + SEM,
  "cic_typewriter|An agent typing a report on a typewriter in a US Army office in Rome in 1947, a desk lamp, a window over rooftops, the sheet blank" + SEM,
  "intel_folder|A brown folder with a blank cover on a metal desk, a red tab, an ashtray and a telephone, 1940s" + SEM],
 # N011 Colegio de San Jerónimo: jóvenes ustachas armados de civil
 ["san_girolamo|The Collegio San Girolamo degli Illirici in Rome: a plain old stone building with a modest facade, a closed wooden door and shuttered windows on a narrow street" + SEM + NOFLAG + "@@COLEGIO DE SAN JERÓNIMO",
  "young_guards|Young men in plain civilian coats and caps standing at a college door, one with a pistol bulge under his jacket, " + NOSALUTE + ", seen from across the street, wary, faces small" + SEM,
  "college_hall|A bare stone hall of a Catholic college in 1947 with a long wooden table, a crucifix on the wall and narrow windows, men in black cassocks seen from behind, " + NOSALUTE + SEM,
  "cloister_corridor|A dim cloister corridor with arched windows, two priests in black cassocks walking away and a young man in civilian clothes watching from an alcove" + SEM],
 # N012 ustachas aliados de Hitler; Jasenovac
 ["croatia_map|" + MAPA + ", showing the Balkans, the Adriatic Sea, the Sava and Danube rivers and northern Italy on the left",  # o código desenha pinos: Zagreb, Jasenovac
  "ustasha_far|Men in plain dark civilian jackets and caps with rifles standing in a snowy town square of 1942, small figures seen from far away, " + NOSALUTE + FAR + SEM + NOFLAG,
  "jasenovac_field|An empty flat riverbank field beside the Sava with a long barbed wire fence and a lone low brick chimney in the distance, grey sky, no people" + FAR + SEM,
  "holocaust_museum|A quiet hall of a Holocaust museum with dim lights and a long wall of plain blank panels, one visitor seen from behind" + SEM],
 # N013 Pavelić; Draganović mueve los hilos
 [f"pavelic_college|{PAVE} standing at a window of a dim room looking down at the street, a curtain half drawn" + SEM + "@@ANTE PAVELIĆ",
  f"draga_portrait|{DRAGA} sitting at a desk in a small office with a crucifix on the wall and a black telephone, looking at the viewer" + SEM + "@@KRUNOSLAV DRAGANOVIĆ",
  "list_names|A typed list of names on a sheet beside a pencil on a dark desk, " + ILEG],
 # N014 caja fuerte; no avisan a los británicos; papel con cruz roja
 ["us_safe|A large grey steel safe in a US Army office with its door open, a hand placing a thin folder inside, a man in a civilian suit seen from behind" + SEM,
  "british_empty_tray|An empty in-tray on a polished desk in a London government office, a telephone and a green lamp, nobody present" + SEM,
  "locked_drawer|A heavy key turning in the lock of a steel filing drawer in a dim office, a hand only",
  "men_waiting|Men in worn coats waiting on a bench in a Roman office corridor, each holding a folded paper, seen from the side" + SEM,
  "redcross_form_close|A close view of a cream travel document with a plain red cross at the top and blank lines below, " + ILEG],
 # N015 El Formulario: Cruz Roja, Roma 1946, formulario 10.100
 ["redcross_office|The interior of the Red Cross office in Rome in 1946: wooden counters, clerks in dark suits behind glass, a ceiling fan, a large plain red cross painted on the wall" + SEM,
  "form_10100|A printed travel-document form with a plain red cross at the top, the lines for name and birthplace completely blank, lying on a counter" + SEM + "@@FORMULARIO 10.100",
  "clerk_hands|A clerk's hands stamping a form with a round rubber stamp, an ink pad, the form blank",
  "refugees_rome_1946|Ordinary displaced families with children and bundles gathered in a Roman square among ruined buildings in 1946, seen from across the square" + SEM],
 # N016 dos testigos
 ["two_witnesses|Two men in cheap suits standing beside a seated applicant at a counter while a clerk writes, all seen from the side, blank forms" + SEM],
 # N017 apátrida o tirolés; carta de un sacerdote; delegada; "¿cómo íbamos a negar?"
 ["stateless_man|A man in a worn overcoat with a suitcase standing at a counter with open hands, seen from the side, bareheaded" + SEM,
  "tyrol_village|A South Tyrol mountain village with a church tower below snowy peaks, wooden balconies, late afternoon" + SEM + NOFLAG,
  "priest_letter|A priest in a black cassock signing a letter at a small desk with a crucifix, the sheet blank" + SEM,
  "delegate_woman|A woman Red Cross delegate of about forty in 1947, dark hair pinned up, plain dark dress and white blouse, sitting in an office with open hands in a questioning gesture" + SEM,
  "hudal_desk#detalhe-centro",
  "priest_letter#médio-esq"],
 # N018 25 mil documentos; 120 mil en 1951; casi todos de refugiados verdaderos
 ["redcross_ledgers|Rows of ledgers and index cards on long wooden shelves in a Red Cross office in Rome, spines completely blank" + SEM,
  "refugee_queue|A long queue of ordinary refugee families in worn coats with suitcases and children waiting outside an office building in Rome in 1947, seen from across the street" + SEM,
  "form_10100#detalhe-alto",
  "docs_crates|Wooden crates filled with folded travel documents stacked in a warehouse, all blank" + SEM,
  "refugees_rome_1946#médio-dir"],
 # N019 pero no todos; embajada de EE. UU.
 ["us_embassy_rome|The US embassy in Rome in 1947, a grand palace facade with a plain flagpole, cars at the curb, wet street" + SEM + NOFLAG,
  "official_questions|A hand holding a Red Cross travel document up to a lamp in a dim embassy office, the door half open behind, a shadow of a man" + SEM,
  "redcross_form_close#detalhe-centro"],
 # N020 La Vista: informe secreto 15/05/1947
 [f"lavista_desk|{LAVISTA} at an embassy desk signing a thick report, a window with Roman rooftops, a lamp" + SEM + "@@VINCENT LA VISTA",
  "secret_report_rome|A thick report with a blank cover on a desk, its pages fanned out, " + ILEG,
  "us_embassy_rome#médio-esq",
  "italy_map|" + MAPA + ", showing the whole of Italy with the Alps to the north, the Tyrrhenian and Adriatic seas and Austria at the top"],  # o código desenha pinos/rota: Bolzano, Génova, Roma
 # N021 documentos de la Cruz Roja no identifican nada: nombre inventado, foto con cola
 ["photo_glue|A passport-sized photograph glued with a visible smear of common glue onto a blank cream document, the man in the photo turned away and out of focus",
  "fake_name|A pen crossing out and rewriting a line on a blank form under a lamp, " + ILEG,
  "redcross_form_close#detalhe-alto",
  "glue_pot|A jar of common paste glue with a brush beside a small photograph and a blank travel document on a desk"],
 # N022 el Vaticano / Steinacher: clérigos y oficinas
 ["vatican_st_peters|Saint Peter's Square and the basilica in 1947 under a pale sky, a few tiny figures, wide view" + SEM + NOFLAG,
  f"steinacher|{STEIN} sitting at a desk in an archive reading a folder, modern day, shelves behind him" + SEM + "@@GERALD STEINACHER",
  "clergy_office|A small church office with a priest in a black cassock stamping papers, shelves of folders and a crucifix" + SEM,
  "lavista_desk#detalhe-alto"],
 # N023 La Vista pide suspender; reunión secreta en Washington; público en 1984
 ["washington_1947|A neoclassical government building in Washington in 1947 with wide steps and cars of the 1940s, overcast" + SEM + NOFLAG,
  "secret_meeting|A closed-door meeting around a long table: six men in dark suits seen from behind, venetian blinds, cigarette smoke, blank papers" + SEM,
  "secret_report_rome#detalhe-centro",
  "archive_1984|A reading room of a government archive in the 1980s: a researcher alone at a long table opening a grey box of folders" + SEM],
 # N024 Perón mira hacia Italia
 ["ba_port_1947|The port of Buenos Aires in 1947 with cranes, docked cargo ships and a customs building, wide, cloudy" + SEM + NOFLAG,
  "pink_palace#médio-esq",
  "ship_sea_chart|A large blank nautical sea chart on a table with a brass compass and a small model steamship, seen from above, no writing"],
 # N025 Fuldner, enviado personal de Perón
 [f"fuldner_portrait|{FULD} standing on a quay with a hat in his hand, a suitcase beside him, ships behind" + SEM + NOFLAG + "@@CARLOS FULDNER",
  "liner_departure|A transatlantic liner leaving the dock with crowds waving from the quay, ropes, smoke, seen from the quay" + SEM + NOFLAG,
  "ba_port_1947#detalhe-baixo"],
 # N026 hijo de alemanes; capitán de las SS; Madrid 1945; huye 1947
 ["fuldner_house|A middle-class house in Buenos Aires in the 1920s with a steep German-style gabled roof, a garden gate and a lemon tree" + SEM + NOFLAG,
  "bombed_street|A bombed German street in 1945 with ruined facades, a lone man in a dark overcoat and hat walking away, seen from far away" + SEM + NOFLAG,
  "german_men_cafe#médio-dir",
  "atlantic_crossing|A small steamship crossing a grey Atlantic at night with a single lit porthole" + SEM + NOFLAG,
  "ba_port_1947#médio-esq"],
 # N027 Freude; Génova; Delegación Argentina de Inmigración
 [f"freude_office|{FREUDE} at a large desk in a presidential information office in Buenos Aires, a telephone and a stack of folders, a tall window" + SEM + NOFLAG + "@@RODOLFO FREUDE",
  "genoa_port|The port of Genoa in 1948 with ships at the quay, the tall old stone lighthouse, cranes and hills crowded with apartment blocks" + SEM + NOFLAG + "@@GÉNOVA",
  "delegation_office|A small shipping office in Genoa with a counter, a wall map, clerks, a typewriter and windows onto the harbour" + SEM],
 # N028 consulado en Roma: 400 visados por mes; más de mil en abril
 ["argentine_consulate_rome|The facade of a consulate in Rome in 1948, a stone building with a plain flagpole and a queue of men at the door" + SEM + NOFLAG,
  "visa_stamps|A long row of blank open passports on a table with many hands stamping each in sequence" + SEM,
  "hand_stamp#detalhe-centro"],
 # N029 cartas a un colegio de Roma; Don Carlos
 ["letters_pile|A bundle of letters tied with string on a priest's desk, the envelopes blank" + SEM,
  "fuldner_portrait#detalhe-centro",
  "college_door|A heavy wooden door of a Roman college opening onto a dim hall, the silhouette of a priest waiting inside" + SEM],
 # N030 Stangl fugado
 ["stangl_walking|" + STANGL + " walking along a Roman street in summer carrying a small battered suitcase and glancing back" + SEM + NOFLAG,
  "austrian_prison|A grey Austrian prison wall at night with a rope hanging from the top, an empty yard and a single lit window, seen from far away" + SEM,
  "empty_clearing|A pine forest clearing with an abandoned railway siding and rusty rails ending in nothing, overcast, no people" + FAR + SEM,
  "rome_1948#médio-dir"],
 # N031 puente sobre el Tíber; antiguo camarada
 [f"sereny_interview|{SERENY} sitting across a table from a man whose back is to the viewer, a tape recorder between them, a plain room" + SEM + "@@GITTA SERENY",
  "tiber_bridge|A stone bridge over the Tiber in Rome with statues of angels, dusk, the river dark below" + SEM,
  "two_men_bridge|Two men in worn civilian coats meeting on the stone bridge, one tall, shaking hands, river below" + SEM,
  "comrade_whisper|An older man leaning to speak into the ear of a tall man, both in plain dark coats, faces partly turned" + SEM],
 # N032 Santa María del Ánima; Hudal recibe con las manos extendidas
 ["anima_church|The German national church Santa Maria dell'Anima in Rome near Piazza Navona: an Italian Renaissance-baroque stone facade with a small bell tower on a narrow street" + SEM + NOFLAG + "@@SANTA MARÍA DELL'ANIMA",
  f"hudal_welcome|{HUDAL} standing in an open doorway of a college with both hands extended in welcome, a tall man in a plain jacket stepping in, warm interior light" + SEM,
  "hudal_desk#detalhe-alto",
  "anima_courtyard|The arcaded cloister courtyard of the Anima with a small fountain, quiet afternoon" + SEM],
 # N033 25/08: Stangl pide documento como Paul Stangl; perro que duerme
 ["stangl_application|A tall man's hand holding a pen over a blank Red Cross application form on a counter, the address line empty, " + ILEG,
  "redcross_office#médio-esq",
  "sleeping_dog|A big dog asleep on the stone floor of a cloister in warm light, a pair of black shoes beside it" + SEM,
  f"hudal_stangl_talk|{HUDAL} speaking quietly with a tall man in a study, the tall man uneasy, a blank form on the desk between them" + SEM,
  "anima_courtyard#detalhe-baixo"],
 # N034 cuatro o cinco nazis escondidos; seis días después escribe a Buenos Aires
 ["anima_rooms|A narrow upper corridor of a Roman college with identical closed doors and one lit door ajar, a man's shadow on the floor" + SEM,
  "hidden_men|Four men in plain civilian clothes sitting silently around a small table in a shuttered room, faces turned away or in shadow" + SEM,
  "hudal_desk#detalhe-baixo",
  "airmail_envelope|A sealed airmail envelope with a blank face lying on a desk beside a fountain pen" + SEM],
 # N035 La Carta: Roma 31/08/1948
 ["hudal_letter_close|Close view of a bishop's hand in a black sleeve with a ring writing on cream paper, " + ILEG,
  "hudal_desk#médio-esq",
  "peron_portrait#médio-dir"],
 # N036 5.000 visados: combatientes antibolcheviques
 ["typed_pages|A typed multi-page letter lying open under a lamp on a bishop's desk, " + ILEG,
  "soldiers_far#médio-esq",
  "europe_east_map|" + MAPA + ", showing Germany, Austria, Poland, the Baltic coast and the plains of the Soviet Union to the east",  # o código desenha seta leste→oeste
  "ex_soldiers_camp|Hundreds of men in plain civilian coats seated in a barbed-wire internment camp field in 1946, seen from far away, no insignia" + FAR + SEM,
  "hudal_letter_close#detalhe-baixo"],
 # N037 sin respuesta; 1969 Perón a Luna; Núremberg
 ["unanswered_desk|An empty presidential desk with an unopened letter in the in-tray, evening light through tall windows" + SEM,
  f"peron_exile|{PERON69} sitting in a Madrid living room with a tall window, speaking calmly" + SEM + NOFLAG,
  f"luna_interview|{LUNA} listening intently with a notebook in hand on a sofa" + SEM + "@@FÉLIX LUNA",
  "german_friends_1945|A Buenos Aires club interior in 1945 with men in dark suits around a table, cigar smoke, a tall window, faces in shadow" + SEM,
  "nuremberg_courtroom|The Nuremberg Palace of Justice courtroom in 1946: a wide hall with wooden benches and tall windows, empty, seen from the back" + SEM + NOFLAG,
  "peron_portrait#médio-esq"],
 # N038 Montini: 30 mil liras; Pablo VI
 [f"montini_portrait|{MONTI} at a desk of the Vatican Secretariat of State, a window with the dome of Saint Peter's behind him" + SEM + "@@GIOVANNI MONTINI",
  "vatican_corridor|A long frescoed corridor of the Apostolic Palace with a priest carrying a folder, quiet" + SEM,
  "lire_envelope|A bundle of plain old banknotes without numbers in a simple envelope on a desk beside a typed note, " + ILEG,
  "hudal_committee|A small committee in a Roman room with a bishop in cassock presiding at a table with five men, a coffee pot, blank papers" + SEM,
  "vatican_st_peters#médio-esq",
  "hudal_desk#detalhe-centro"],
 # N039 memorias; documentos falsos; dos meses después llega otro papel
 ["hudal_memoir|A thick old memoir book with a plain dark blank cover on a desk beside a pair of round glasses and a lamp" + SEM,
  f"old_hudal|{HUDAL_OLD} in a book-lined study, hands folded, looking at the viewer" + SEM,
  "forger_desk|Hands forging a blank document with a fine pen under a magnifying lamp, a row of rubber stamps",
  "form_10100#médio-esq",
  "passenger_unknown|A passenger seen from behind in a plain overcoat and hat on the deck of a ship looking at the horizon" + SEM + NOFLAG,
  "atlantic_crossing#médio-dir",
  "hudal_committee#médio-dir"],
 # N040 El Húngaro: Buenos Aires 06/11/1948, vapor Sestriere, documento 74.369
 ["sestriere_dock|A mid-sized 1940s Italian passenger steamer with a single funnel moored at the port of Buenos Aires, gangway down, passengers descending, hull without lettering" + SEM + NOFLAG + "@@VAPOR SESTRIERE",
  "ba_arrival_hall|Passengers with suitcases walking along a quay toward a customs shed in Buenos Aires in 1948, wide view" + SEM + NOFLAG,
  f"hungarian_passenger|{PAVE}, wearing plain round glasses and a hat, descending a ship's gangway with a small suitcase, his face turned down" + SEM + NOFLAG,
  "doc_74369|A Red Cross travel document held open in two hands under a lamp, cream paper, blank fields, " + ILEG + "@@Nº 74.369",
  "ba_port_1947#detalhe-centro"],
 # N041 Pál Aranyos = Pavelić
 [f"aranyos_portrait|{PAVE}, wearing plain round glasses, sitting stiffly in a plain suit in a rented room, hands on his knees" + SEM + "@@PÁL ARANYOS",
  "widower_photo|A framed photograph of three small children on a bedside table in a small rented room, the faces too small to see" + SEM,
  "cic_ba_report|An American agent in a civilian suit reading a typed report at a desk in Buenos Aires in 1948, a window with palm trees" + SEM,
  "pavelic_college#detalhe-centro",
  "via_tomacelli#médio-dir",
  "san_girolamo#médio-esq"],
 # N042 1949: Diputados piden informes; el gobierno lo niega
 ["argentine_congress|The Argentine National Congress with its green dome in 1949 seen across a plaza, overcast" + SEM + NOFLAG,
  "deputies_session|The chamber of deputies in session with rows of men in dark suits at curved desks and a speaker at a lectern, blank papers" + SEM + NOFLAG,
  "sestriere_dock#médio-dir",
  "govt_denial|A government spokesman in a dark suit shaking his head before reporters with notebooks" + SEM + NOFLAG],
 # N043 1957: atentado en El Palomar; Chile; España; muere en Madrid 1959
 ["el_palomar_street|A quiet suburban street of El Palomar near Buenos Aires in 1957: low houses, a tree-lined road, a parked car and a city bus stopped at the curb, seen from far away, no bodies, no blood" + SEM,
  "bus_stop|An old Buenos Aires city bus standing at a stop with its doors open on an empty street, seen from far away, no bodies, no blood" + SEM,
  f"pavelic_clinic|{PAVE} wrapped in a blanket in a wicker chair on a clinic terrace, seen from behind, a nurse nearby" + SEM,
  "andes_flight|Snow-capped Andes seen from the window of an old propeller plane, cold light",
  "madrid_1959|A wide Madrid avenue in 1959 with a few old cars, grey sky, a hospital building on the corner" + SEM + NOFLAG,
  "pavelic_college#detalhe-alto"],
 # N044 los americanos lo pusieron por escrito
 ["rat_line_folder|A manila folder lying on a metal table in a US Army office in Vienna, completely blank cover, a typewriter beside it" + SEM,
  "cic_typewriter#detalhe-centro",
  "us_safe#médio-esq"],
 # N045 CTA de inscrição: reuso do expediente anterior (El Húngaro), calmo, sem rosto/objeto-chave no canto superior direito
 ["sestriere_dock#detalhe-baixo",
  "ba_arrival_hall#médio-esq"],
 # N046 La Copia: Viena 12/07/1948, informe Rat Line
 ["vienna_1948|Vienna in 1948: the Ringstrasse with bombed buildings under repair and the spire of Saint Stephen's in the distance, grey day, few cars" + SEM + NOFLAG,
  "cic_vienna_office|Two US Army counter-intelligence agents in plain civilian suits signing a report in an office in Vienna, a typewriter, venetian blinds" + SEM,
  "rat_line_report|The first page of a typed report on a desk with only faint illegible lines, a red tab and a paper clip, under a lamp, " + ILEG + "@@RAT LINE",
  "rat_line_folder#detalhe-alto",
  "alpine_route|A winding mountain road over an Alpine pass with a lone truck and patches of snow" + SEM],
 # N047 trato con Draganović: él consigue visados argentinos
 [f"draga_handshake|{DRAGA} shaking hands with an American agent in a civilian suit over a desk in a dim room, a crucifix on the wall" + SEM,
  "draga_portrait#médio-esq",
  "visas_exchange|Two stacks of blank paper exchanged across a table: a pile of blank travel documents slid toward one man and a pile of blank visas toward the other" + SEM,
  "german_border|A snowy road checkpoint at a border with a striped barrier pole and a small hut, a car waiting" + SEM + NOFLAG],
 # N048 la operación no puede recibir aprobación oficial
 ["denaz_office|An office of an Allied denazification board in 1948: a clerk with filing cards, long shelves of index drawers, no labels" + SEM,
  "soviet_watchers|Two men in long grey overcoats and hats watching a building from a parked car at night, seen from across the street, faces hidden" + SEM,
  "rat_line_report#detalhe-centro",
  "closing_drawer|A hand pushing a desk drawer shut on a folder, dim light" + SEM],
 # N049 10/04/1950: Draganović fichado; Barbie 1951; expediente de la Gestapo
 ["cic_report_1950|A thin typed report on a desk in a US Army office in Rome with cypress trees in the window, " + ILEG + "@@INFORME DEL CIC, 1950",
  "draga_portrait#médio-dir",
  "index_card|A police index-card drawer open to a single card with a small photograph of a man's face turned away, " + ILEG,
  "barbie_boarding|A man in a plain dark overcoat and hat walking up the gangway of an ocean liner at Genoa carrying a suitcase, seen from behind" + SEM + NOFLAG,
  "genoa_port#médio-dir",
  "gestapo_file|A thick dossier tied with string, with a worn grey blank cover, lying on a desk in dim light, no lettering"],
 # N050 copia número dos, quemada; ODESSA como rumor
 ["handwritten_footnote|The bottom of a typed page with a faint handwritten pencil note, close view under a lamp, " + ILEG + "@@COPIA Nº 2 · QUEMADA 14 ABR",
  "burning_paper|A metal wastebasket with burning papers in a dim office, smoke rising, no people" + SEM,
  "rat_line_report#detalhe-alto",
  "archive_rumor|A US Army archive shelf with a single folder pulled halfway out, its tab blank" + SEM,
  "printing_press|A rotary printing press in motion with streams of blank paper, ink rollers, a dim factory" + SEM,
  "cic_report_1950#médio-esq"],
 # N051 marzo 1967: Wiesenthal, Stangl detenido en Brasil
 [f"wiesenthal_press|{WIES} speaking to a small group of journalists with notebooks in a cramped Vienna office, files stacked behind him" + SEM + "@@SIMON WIESENTHAL",
  "sao_paulo_1967|An industrial street in São Paulo in 1967 with smokestacks, old cars and a hazy sky" + SEM + NOFLAG,
  "stangl_arrest|Two plain-clothed police officers walking a man in a plain jacket along a street, seen from far away" + SEM,
  "stangl_walking#médio-esq"],
 # N052 organización de antiguos SS: Odessa
 ["wiesenthal_press#detalhe-alto",
  "secret_society|A circle of shadowy men in dark coats around a table in a smoky cellar, faces hidden, one hanging lamp" + SEM,
  "mystery_door|A door in a dark corridor with a keyhole and light shining beneath it" + SEM],
 # N053 carpeta vieja de contrabandistas del Tirol con tapa nueva
 ["austria_ministry|A Vienna ministry archive office with high ceilings, an official in a grey suit holding an old folder, shelves behind" + SEM,
  "tyrol_smugglers|Men with rucksacks crossing a snowy Alpine pass at night, small figures far away" + FAR + SEM,
  "new_cover|A hand pasting a new blank cardboard cover onto an old yellowed folder, glue and scissors on the desk, no lettering" + "@@ORGANISATION ODESSA"],
 # N054 Forsyth 1972, película 1974
 [f"forsyth_typing|{FORS} typing on a portable typewriter in a plain room, the sheet blank" + SEM + "@@FREDERICK FORSYTH",
  "novel_paperback|A thick paperback thriller on a bedside table, completely blank dark cover, no lettering anywhere" + SEM,
  "cinema_1974|A 1970s cinema facade at night with a blank marquee and empty poster frames, a small queue" + SEM + NOFLAG],
 # N055 Ludwigsburg: no pudieron autenticar; firmas; números en Buenos Aires
 ["ludwigsburg|A plain 1960s German government building with a long room of filing cabinets inside, a prosecutor in a dark suit reading" + SEM + NOFLAG,
  "prosecutors|Two German prosecutors in dark suits at a table covered with stacks of document folders" + SEM,
  "sereny_interview#detalhe-centro",
  "signatures|A fanned stack of documents each with a faint illegible signature at the bottom, " + ILEG,
  "file_cabinet#detalhe-baixo",
  "numbers_ba|A row of old cardboard file folders on an archive shelf in Buenos Aires, each tab blank, a few with faint illegible numbers" + SEM],
 # N056 Buenos Aires 1998: decreto de Menem; Wiesenthal: puro show
 [f"menem_decree|{MENEM} signing a document at a presidential desk while press photographers wait, seen from the side" + SEM + NOFLAG + "@@CARLOS MENEM",
  f"wiesenthal_old|{WIES84} shaking his head skeptically in a Vienna office with stacks of files" + SEM,
  "pink_palace#detalhe-baixo",
  "sealed_archive|A locked iron door at the end of a long government corridor with strips of tape across it" + SEM],
 # N057 Goñi, archivo de Migraciones, Hotel de Inmigrantes
 [f"goni_archive|{GONI} sitting alone at a table with grey document boxes in a dim archive, taking notes in a notebook" + SEM + "@@UKI GOÑI",
  "hotel_inmigrantes|The old Hotel de Inmigrantes in Buenos Aires: a long reddish brick building with rows of windows beside the river docks, plain, no signs" + SEM + NOFLAG + "@@HOTEL DE INMIGRANTES",
  "landing_files|Stacks of old landing records bound in canvas folders, each with a blank paper tag, on shelves in a dusty room" + SEM,
  "goni_archive#detalhe-alto"],
 # N058 211.712 y 211.713: Priebke y Mengele
 ["consecutive_files|Two thin cardboard landing folders side by side on a wooden table, tabs completely blank with only a faint illegible number each, one slightly open, under a lamp" + SEM + "@@Nº 211.712 / 211.713",
  "priebke_file|A thin folder with a clipped small photograph of a man of about thirty-five turned three-quarters and out of focus, bareheaded, in plain civilian clothes" + SEM + "@@ERICH PRIEBKE",
  "mengele_file|A thin folder with a clipped small photograph of a man of about thirty-seven turned three-quarters and out of focus, bareheaded, in plain civilian clothes" + SEM + "@@JOSEF MENGELE",
  "landing_files#detalhe-centro",
  "goni_archive#médio-esq"],
 # N059 barcos distintos; Eichmann
 ["two_ships|Two different passenger steamers at different docks in the harbour of Genoa, one with a single funnel and one with two funnels, seen from the quay, hulls without lettering" + SEM + NOFLAG,
  "eichmann_file|A single folder at the bottom of a drawer opened a crack, dust on it, its tab " + ILEG + "@@ADOLF EICHMANN",
  "consecutive_files#médio-dir",
  "ba_dock_1950|A passenger ship arriving at dusk in Buenos Aires in 1950 with a single passenger on deck, calm river" + SEM + NOFLAG],
 # N060 sistema organizado; "no había nada"
 [f"goni_asking|{GONI} standing at a counter of a government archive office while an official behind it shakes his head, bare shelves behind" + SEM,
  "landing_files#médio-esq",
  "empty_shelf|A long metal archive shelf with only dust and an empty gap where boxes once stood" + SEM],
 # N061 La Hoguera: 26/10/1998, Hugo Franco
 [f"franco_office|{FRANCO} behind a large desk in a government office, one hand raised dismissively" + SEM + NOFLAG + "@@HUGO FRANCO",
  "goni_asking#médio-esq",
  "hotel_inmigrantes#médio-dir"],
 # N062 habría quemado; el Congreso no lo dejó
 ["burn_wish|A man's hand holding a lit match above a stack of old papers in a metal bin, shadow on the wall, no face" + SEM,
  "congress_night|A long corridor inside the Argentine Congress at night, marble floor, tall doors, empty" + SEM + NOFLAG,
  "franco_office#detalhe-centro",
  "argentine_congress#médio-esq"],
 # N063 04/12: parque frente al hotel; destruidos hace dos años
 ["park_hotel|A small park with plane trees in front of the old Hotel de Inmigrantes, two men on a path seen from behind, speaking low" + SEM,
  "official_whisper|A middle-aged official in a grey suit glancing over his shoulder and speaking low to a man with a notebook beside a park bench, seen from the side" + SEM,
  "hotel_inmigrantes#detalhe-alto",
  "compromising_files|Heavy brown folders tied with ribbon in wooden crates on a loading cart in a corridor" + SEM,
  "official_letter_blank|A blank official letterhead on a desk with an untouched fountain pen, no writing" + SEM],
 # N064 hoguera de noche en 1996; todo desapareció
 ["bonfire_night|A large bonfire at night on a concrete pier behind a long dark brick building, flames and sparks, a few tiny silhouettes far away, no faces" + FAR + SEM,
  "pier_smoke|The edge of an old pier at night with black water and smoke drifting, ashes on the planks, no people" + SEM,
  "hotel_inmigrantes#médio-esq",
  "ashes|A pile of grey paper ash with a few charred corners of blank pages on dark concrete",
  "bonfire_night#detalhe-alto"],
 # N065 papeles en Ginebra, EE. UU., archivo del colegio en Roma
 ["geneva|Geneva on a grey winter day: old-town rooftops with the lakeside quay and mountains beyond, a plain stone building with tall windows" + SEM + NOFLAG + "@@GINEBRA",
  "us_archive|A large archive stack room in the United States with long aisles of grey archive boxes, no labels" + SEM,
  "anima_archive|A small private church archive in a Roman college: an old oak cabinet with one drawer open and a letter lying inside, candlelight" + SEM,
  "redcross_ledgers#médio-esq",
  "anima_church#médio-dir"],
 # N066 2023: el rector pide perdón; Perón sin respuesta
 ["rector_apology|A priest rector of about fifty-five in 2023 in a black clerical suit with a white collar standing in a church nave before a small group of elderly people seated, head bowed" + SEM,
  "survivors_pews|Elderly people seated in the pews of a church seen from behind, a few holding hands, soft light" + SEM,
  "anima_church#detalhe-alto",
  "unanswered_desk#detalhe-centro",
  "hudal_letter_close#médio-esq"],
 # N067 la ODESSA de las novelas vs papeles
 ["secret_society#médio-esq",
  "paper_chain|A long row of hands each passing the same blank sheet of paper to the next across a very long table, cold light" + SEM,
  "signing_hands|Close view of a hand signing a blank sheet with a fountain pen, a stamp pad and a stack of papers waiting" + SEM,
  "papers_stack#médio-esq",
  "authority_row|Three men in dark suits, a bishop in cassock and purple sash and a clerk with a rubber stamp standing side by side behind a long desk, seen from the front at a distance, faces small" + SEM],
 # N068 pregunta final; Mossad
 ["four_seats|Four empty chairs in a row in a bare hearing room, each with an object on the seat: a purple bishop's skullcap, a white cloth with a plain red cross, a plain folded khaki army cap without any insignia, a folded light-blue and white sash" + SEM,
  "hudal_desk#aberto",
  "redcross_office#detalhe-centro",
  "cic_vienna_office#médio-esq",
  "peron_portrait#detalhe-alto",
  "mossad_house|A modest suburban house on a dusty Buenos Aires street at dusk with a black car parked outside, seen from far away, no people" + SEM + NOFLAG],
]

THUMBS = [
    {"id": "thumb-A", "prompt": "Ink graphic novel illustration: an old worn brown leather suitcase standing upright on the left half of the frame, seen at a three-quarter angle, with two large luggage tags tied to the handle, the tags big and clearly readable by shape: one cream paper tag with a large plain red cross, and one tag with light-blue, white and light-blue horizontal stripes and a small yellow sun, plain dark slate-blue smooth background, faint dock planks only at the very bottom, the entire right half of the frame empty dark slate, cold side light, no people, no lettering, no text, no letters, no numbers, no hex codes"},
    {"id": "thumb-B", "prompt": "Ink graphic novel illustration: one single open page of a 1940s Argentine passport seen from the front, slightly tilted, on the left half of the frame, cream paper with light-blue guilloche pattern, the national coat of arms of Argentina drawn very large and dominating the top of the page (golden sun, oval divided light-blue and white, two clasped hands holding a pole with a red Phrygian cap, laurel wreath), below it only blank typed field lines as faint illegible marks, no photo window or only a very small secondary one, no table, no lamp, no stamp, plain dark slate-blue smooth background, the entire right half of the frame empty dark slate, cold light, no lettering, no text, no letters, no numbers, no hex codes"},
    {"id": "thumb-C", "prompt": "Ink graphic novel illustration: half-body portrait on the left of the frame of a man resembling Juan Domingo Perón around 1948, wearing the white dress uniform of an Argentine general with a peaked cap, plain uniform without readable medals, insignia or badges, nobody saluting, arms down, his face about 45% of the frame height, a confident half-smile, looking straight at the viewer, behind him a blurred pink colonial government palace facade (the Casa Rosada) with no flags, plain dark slate background tones elsewhere, the entire right half of the frame empty dark slate, no lettering, no text, no letters, no numbers, no hex codes"},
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
