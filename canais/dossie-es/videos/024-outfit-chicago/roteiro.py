#!/usr/bin/env python3
"""Fonte única do dossie-es 024 (El Outfit de Chicago, la mafia de Al Capone): roteiro + planos. Gera SCRIPT.md, blocos.json, cenas.json, STORYBOARD.md e storyboard.json.
Uso: python3 roteiro.py (na pasta do vídeo). Geração copiada do 022-cinco-familias.

Embalagem aprovada no crivo r3 (06/12/2026, EMBALAGEM.md/CRIVO.md):
  A/T1 "LA MAFIA DE AL CAPONE: los 70 años que siguió sin él" + estojo de violino com o vão da Thompson cheio de fichas, "MAFIA DE CHICAGO" (objeto-simbolo)
  B/T2 "Cómo la mafia de Al Capone llegó a Hollywood, a la CIA y a Las Vegas" + mãos passando envelope, letreiro de Hollywood, "SIN CAPONE" (cena-acao)
  C/T3 "TODA la historia de la mafia de Chicago en 14 minutos | Después de Capone" + ficha policial de Capone, "CHICAGO 1931" (documento-evidencia)
Ângulo (ANGULO.md + crivo de ângulo r1): "La mafia que siguió sin Capone" contada por papéis datados (cada expediente abre num documento: crónica, testemunho, carta, transcrição, declaração, revista, citação, cadernos, Livro Negro, aviso).
Hook = os cadernos de Carl DeLuna (Kansas City, 14/02/1979), que voltam em "Los Cuadernos" e no cierre.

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
TITULO = "LA MAFIA DE AL CAPONE: los 70 años que siguió sin él"
TITULOS = ("T1 LA MAFIA DE AL CAPONE: los 70 años que siguió sin él / "
           "T2 Cómo la mafia de Al Capone llegó a Hollywood, a la CIA y a Las Vegas / "
           "T3 TODA la historia de la mafia de Chicago en 14 minutos | Después de Capone")
PROMESSA = ("La mafia de Al Capone no terminó con Capone: su organización, el Outfit, siguió más de setenta años sin él, "
            "entró en Hollywood, en la CIA y en Las Vegas, y sus jefes cayeron, varias veces, por un papel con números.")
sys.path.insert(0, str(Path.home() / "workspace/fabrica-youtube/canais/dossie-es/cta/inscricao"))
from inscricao import TEXTO as CTA_INSCRICAO

B = []
def cap(titulo): B.append({"cap": titulo})
def b(t, *s, card=None, ideia=False): B.append({"t": t, "s": list(s), "card": card, "ideia": ideia})

# ───────────────────────── HOOK ─────────────────────────
cap("Hook")
b("Kansas City, catorce de febrero de mil novecientos setenta y nueve. El FBI registra la casa de un mafioso.", card="KANSAS CITY, 1979")
b("En el sótano, el ático y los ductos hay cuadernos escondidos: dinero robado a casinos de Las Vegas. Parte va a Chicago.")
b("Capone llevaba treinta y dos años muerto. Su organización seguía cobrando.")
b("Esta es TODA la historia del Outfit de Chicago, la mafia de Al Capone. Y de cómo, sin él, llegó a Hollywood, a la CIA y a Las Vegas.", ideia=True)

# ───────────────────────── 1. EL FUNERAL ─────────────────────────
cap("1. El Funeral")
b("El Funeral. Chicago, mayo de mil novecientos veinte. Entierran a Big Jim Colosimo, rey de los burdeles del sur de la ciudad, asesinado días antes en su café.", card="CHICAGO, 1920")
b("Según el Chicago Tribune, entre quienes cargan el ataúd hay tres jueces, ocho concejales y un congresista. Detrás caminan unas cinco mil personas. El negocio ya tenía amigos.")
b("Lo hereda su segundo, Johnny Torrio, justo cuando empieza la ley seca. Y en mil novecientos veinticinco, uno de sus hombres, un joven de Brooklyn, queda al mando: Al Capone.")
b("Capone dura seis años. En mil novecientos treinta y uno lo condenan a once años de prisión por no pagar impuestos, y no vuelve a dirigir nada.")
b("La empresa que cargó aquel ataúd sigue abierta. Y pronto encuentra un cliente mucho más rico que cualquier bar de Chicago.", ideia=True)

# ───────────────────────── 2. EL PAQUETE ─────────────────────────
cap("2. El Paquete")
b("El Paquete. Nueva York, octubre de mil novecientos cuarenta y uno. En un tribunal federal declara Nicholas Schenck, presidente de Loew's, la dueña de la MGM.", card="NUEVA YORK, 1941")
b("Según la revista Time, cuenta que en mil novecientos treinta y cinco los proyeccionistas amenazaron con apagar unos sesenta cines de Nueva York. Para evitarlo, pagó cien mil dólares.")
b("Los que cobraban eran George Browne, presidente del sindicato de técnicos de teatro y cine, y su socio Willie Bioff. Los dos, puestos ahí con el apoyo del Outfit.")
b("Después, cincuenta mil dólares al año por cada gran estudio. Schenck recuerda uno de esos pagos: un paquete de billetes que deja en una habitación del hotel Waldorf Astoria. Capone está en Alcatraz. Su organización le cobra a Hollywood.")
b("Bioff y Browne son condenados. Y en mil novecientos cuarenta y tres, la acusación llega hasta Chicago: Frank Nitti, la cara visible del Outfit, se quita la vida antes del juicio. Paul Ricca y los demás reciben diez años.", ideia=True)

# ───────────────────────── 3. LA CARTA ─────────────────────────
cap("3. La Carta")
b("La Carta. Atlanta, mil novecientos cuarenta y cinco. Ricca y sus socios están presos en la penitenciaría federal. Y el director escribe a sus superiores.", card="ATLANTA, 1945")
b("Según el escritor Gus Russo, la carta dice: se está pagando dinero para conseguir el traslado de estos hombres a Leavenworth. El traslado se hace igual.")
b("Dos años después, el once de agosto de mil novecientos cuarenta y siete, la junta federal les da la libertad condicional el primer día en que la ley lo permite. El fiscal del caso, Boris Kostelanetz, se había opuesto: los llamaba sucesores notorios del poder de Al Capone.")
b("Uno de los miembros de la junta explicaría después que lo habían convencido de algo: que la banda de Al Capone ya no funcionaba en Chicago.")
b("Un comité de la Cámara de Representantes investiga y concluye, según Russo, que el sindicato del crimen dio la demostración más notable de poder político en la historia del país. Tres años después, el Senado llega a Chicago con otra pregunta: de dónde sale el dinero de un policía.", ideia=True)

# ───────────────────────── 4. EL CAPITÁN ─────────────────────────
cap("4. El Capitán")
b("El Capitán. Chicago, octubre de mil novecientos cincuenta. En la transcripción del comité del senador Estes Kefauver queda el interrogatorio de Daniel Gilbert, capitán de policía y jefe de investigadores de la fiscalía del condado. Lo llaman Tubbo.", card="CHICAGO, 1950")
b("Gilbert admite una fortuna de unos trescientos mil dólares. Dice que la ganó apostando. Un senador le pregunta si apostar es legal. Gilbert responde: «Bueno, no. No es legal.»")
b("La prensa lo bautiza el policía más rico del mundo.")
b("En enero de mil novecientos cincuenta y uno, en Washington, le toca a Tony Accardo, el hombre fuerte del Outfit. Se acoge a la Quinta Enmienda más de cien veces.")
b("Murray Humphreys, el estratega, va sin abogado y tampoco responde. Según Russo, después manda tallar una placa con su frase: me niego a responder porque podría incriminarme. Lo que Accardo no dice, lo dice su casa.", ideia=True)

# ───────────────────────── 5. EL MERCEDES ─────────────────────────
cap("5. El Mercedes")
b("El Mercedes. Chicago, mil novecientos sesenta. En las declaraciones de impuestos de Tony Accardo hay una línea curiosa: casi cuatro mil dólares deducidos por un Mercedes deportivo, como gasto de trabajo.", card="CHICAGO, 1960")
b("Su trabajo, según esos papeles, es vendedor de cerveza, con un sueldo de sesenta y cinco mil dólares al año. Vive en River Forest, en una casa de veintidós habitaciones, con pista de bolos y órgano.")
b("Para probar que el vendedor no vende nada, el fiscal Richard Ogilvie busca a unos tres mil quinientos dueños de bares. Según la revista Time, ninguno lo había visto vender cerveza.")
b("En noviembre, el jurado lo condena por declaración falsa. En mil novecientos sesenta y dos, un tribunal de apelación anula el juicio, y en el segundo Accardo sale absuelto.")
b("Mientras el fisco perseguía a Accardo, otra agencia del gobierno buscaba al Outfit. No para juzgarlo. Para contratarlo.", ideia=True)

# ───────────────────────── 6. LA REVISTA ─────────────────────────
cap("6. La Revista")
b("La Revista. Miami, otoño de mil novecientos sesenta. Un oficial de la CIA, James O'Connell, abre el suplemento dominical Parade. Trae una lista de los mafiosos más buscados.", card="MIAMI, 1960")
b("Ahí reconoce a los dos socios que le acaban de presentar como Sam Gold y Joe. Sam Gold es Sam Giancana, el jefe del Outfit. Joe es Santo Trafficante, de Tampa.")
b("Según el Comité Church del Senado, fue la CIA la que buscó a la mafia, para asesinar a Fidel Castro. El contacto fue Johnny Roselli, uno de los condenados por la extorsión de Hollywood. La agencia podía pagar ciento cincuenta mil dólares.")
b("Ese mismo octubre, en Las Vegas, una camarera encuentra en un cuarto un aparato de escucha conectado al teléfono. El técnico que lo puso trabaja para una agencia contratada por el intermediario de la CIA. La fianza la paga Roselli.")
b("Según el mismo comité, la CIA pidió después al Departamento de Justicia que no llevara ese caso a juicio. Castro sobrevivió a las píldoras de veneno. Y el Outfit se quedó con un secreto del gobierno.", ideia=True)

# ───────────────────────── 7. LA CITACIÓN ─────────────────────────
cap("7. La Citación")
b("La Citación. Washington, junio de mil novecientos setenta y cinco. El Comité Church quiere interrogar a Sam Giancana sobre la CIA.", card="WASHINGTON, 1975")
b("Giancana ya no manda. Tras un año preso por desacato, según Russo, Accardo y Ricca lo apartaron, y vivió ocho años en una finca amurallada de Cuernavaca, en México.")
b("En julio de mil novecientos setenta y cuatro, policías mexicanos lo sacan de noche de su casa y lo deportan. Según Russo, al llegar a Chicago parece un inmigrante recién bajado del barco.")
b("La noche del diecinueve de junio, días antes de la fecha con el comité, lo asesinan en su casa de Oak Park. El informe final lo deja en una nota: lo mataron antes de que pudieran interrogarlo.")
b("Roselli sí declara, tres veces. En el verano de mil novecientos setenta y seis, un pescador encuentra su cuerpo en un tambor de acero, en una bahía de Florida. Los dos casos siguen sin resolverse. Tres años después, el FBI encontraría otra pista en Kansas City.", ideia=True)
b(CTA_INSCRICAO, ideia=True)

# ───────────────────────── 8. LOS CUADERNOS ─────────────────────────
cap("8. Los Cuadernos")
b("Los Cuadernos. Kansas City, mil novecientos setenta y nueve. Los cuadernos del principio, los de la casa del subjefe local, Carl DeLuna, llegan a un agente del FBI: William Ouseley.", card="KANSAS CITY, 1979")
b("Según su relato, el código se deja leer. Veintidós es Joey Aiuppa, el jefe del Outfit. Veintiuno, su segundo, Jackie Cerone. Rosenthal es «Crazy», el loco. Glick, «Genius», el genio.")
b("Frank Rosenthal es el hombre de Chicago al frente del casino Stardust. Allen Glick, el dueño en los papeles: en mil novecientos setenta y cuatro compró cuatro casinos con casi sesenta y tres millones prestados por el fondo de pensiones de los camioneros, los Teamsters.")
b("Según el Museo de la Mafia, en el cuarto de conteo las monedas se pesan en balanzas trucadas. Lo que falta viaja en manos de mensajeros a Chicago, Kansas City, Milwaukee y Cleveland. En los cuadernos hay también pagos a viejos mafiosos y a familias de presos.")
b("La empresa de Capone tenía contabilidad, nómina y pensiones. Y uno de los nombres del cuaderno iba a contar en un tribunal cómo había perdido sus casinos.", ideia=True)

# ───────────────────────── 9. EL TESTIMONIO ─────────────────────────
cap("9. El Testimonio")
b("El Testimonio. Kansas City, finales de mil novecientos ochenta y cinco. Allen Glick, el «Genius» de los cuadernos, sube al estrado.", card="KANSAS CITY, 1985")
b("Cuenta que en mil novecientos setenta y ocho Carl DeLuna le leyó los nombres y las edades de sus hijos. Si no vendía los casinos, los matarían uno por uno.")
b("Según la revista Time, Glick lo explica así ante el jurado: podía pensar que su vida era prescindible, pero no la vida de sus hijos. Al año siguiente, vende.")
b("En enero de mil novecientos ochenta y seis, el jurado condena a Aiuppa, de setenta y ocho años, a Cerone, a Joey Lombardo y a Angelo LaPietra, jefes del Outfit. Para el FBI de Chicago, es el proceso más importante contra la mafia en la historia del país.")
b("Pero el hombre del Outfit en las calles de Las Vegas no estaba en ese juicio. Nevada lo había apartado de otra manera.", ideia=True)

# ───────────────────────── 10. EL LIBRO NEGRO ─────────────────────────
cap("10. El Libro Negro")
b("El Libro Negro. Nevada, diciembre de mil novecientos setenta y ocho. La Comisión de Juego inscribe a Tony Spilotro en su Libro Negro.", card="NEVADA, 1978")
b("Es una lista de personas que no pueden pisar ningún casino del estado. El casino que los deje entrar se arriesga a perder la licencia. Spilotro, enviado por Chicago siete años antes, ya no puede entrar en los casinos que su organización vacía.")
b("En mil novecientos ochenta y dos estalla una bomba en el coche de Frank Rosenthal, el «Crazy» de los cuadernos, frente a un restaurante de Las Vegas. Sobrevive. Nadie fue detenido.")
b("En junio de mil novecientos ochenta y seis, Spilotro y su hermano Michael desaparecen cerca de Chicago. Días después aparecen enterrados en un maizal de Indiana.")
b("En octubre, Nevada borra a Spilotro del Libro Negro: casi la única forma de salir de esa lista es morir. Al año siguiente, inscribe a Rosenthal. Y veinte años después, un miembro del Outfit contaría quién esperaba a los hermanos.", ideia=True)

# ───────────────────────── 11. EL ANUNCIO ─────────────────────────
cap("11. El Anuncio")
b("El Anuncio. Chicago, diciembre de mil novecientos noventa y dos. Joey Lombardo, que salió de prisión un mes antes, publica un aviso en los periódicos: afirma que nunca hizo un juramento secreto con armas y sangre, y pide denunciar al FBI a quien use su nombre.", card="CHICAGO, 1992")
b("En abril de dos mil cinco, la fiscalía federal presenta otro papel: una acusación contra catorce hombres por dieciocho asesinatos, con el Outfit tratado como una empresa criminal. La llaman Operación Secretos de Familia.")
b("Nace de un hijo que grabó en secreto a su padre en la cárcel, Frank Calabrese, y de un tío, Nick Calabrese, al que delató el ADN de un guante. Nick cuenta lo de Spilotro.")
b("Lombardo huye. Lo detienen en enero de dos mil seis, después de una visita al dentista, con tres mil dólares encima. En dos mil siete lo condenan, entre otros cargos, por un asesinato de mil novecientos setenta y cuatro. La prueba: su huella digital en la solicitud del título de un auto.")
b("Setenta y seis años después de la condena de Capone, un tribunal federal vuelve a condenar a la cúpula del Outfit.", ideia=True)

# ───────────────────────── CIERRE ─────────────────────────
cap("Cierre. La Cuenta")
b("Cierre. La Cuenta. Kansas City, mil novecientos setenta y nueve: unos cuadernos en un ducto. Capone llevaba décadas muerto, y su organización todavía anotaba lo que cobraba.")
b("Según el FBI de Chicago, en dos mil veinticinco el Outfit sigue activo: menos violento, con apuestas ilegales y fraude. Para el investigador John Binder, es una versión muy disminuida.")
b("Los jefes cambiaron, cayeron o desaparecieron. La cuenta nunca dejó de llevarse.", ideia=True)
b("Y tú, ¿crees que en Chicago alguien todavía lleva esa cuenta? Déjalo en los comentarios. Y cómo nació la mafia en Sicilia, en nuestro expediente de la Cosa Nostra.")

# ───────────────────────── STORYBOARD ─────────────────────────
SEM = ", no lettering anywhere, every sign blank"
NOFLAG = ", no flags"
FAR = ", seen from far away, no bodies, no blood"
ILEG = "the writing only as faint completely illegible blurred lines, no readable letters or numbers"
NOWARM = ", no warm amber glow"

# Personagens ("resembling" só para figura pública, nunca foto; adultos realistas, roupa da época)
COLOSIMO = "a heavy-set man of about forty-nine in 1920 resembling 'Big Jim' Colosimo, dark hair, thick black moustache, flashy pale suit, diamond rings"
TORRIO = "a short neat man of about thirty-eight in 1920 resembling Johnny Torrio, round face, receding hair, conservative dark suit"
CAPONE = "a heavy-set young man of about twenty-six in 1925 resembling Al Capone, round face with scars on his left cheek, grey fedora, double-breasted suit"
NSCHENCK = "a man of about sixty in 1941 resembling Nicholas Schenck, president of Loew's, thinning dark hair, heavy-lidded eyes, dark suit"
BIOFF = "a stocky man of about forty-one in 1941 resembling Willie Bioff, round face, thinning hair, round glasses"
BROWNE = "a very large heavy man of about forty-five in 1941 resembling George E. Browne, big round face, double chin, dark suit"
NITTI = "a slim man of about fifty-five in 1943 resembling Frank Nitti, slicked-back grey hair, thin moustache, dark overcoat"
RICCA = "a man of about forty-six in 1943 resembling Paul Ricca, dark hair combed back, long face, dark suit"
RICCA_PRISON = "a man of about forty-seven in 1945 resembling Paul Ricca, dark hair combed back, long face, plain grey prison clothes"
RICCA_47 = "a man of about forty-nine in 1947 resembling Paul Ricca, dark hair combed back, long face, expensive new suit and fedora"
KOSTEL = "a federal prosecutor of about forty in 1947 resembling Boris Kostelanetz, dark wavy hair, glasses, dark suit"
GILBERT = "a stout police captain of about sixty in 1950 resembling Daniel 'Tubbo' Gilbert, heavy jowly face, glasses, dark double-breasted suit"
KEFAUVER = "a tall senator of about forty-seven in 1950 resembling Estes Kefauver, horn-rimmed glasses, dark suit"
ACCARDO = "a solid man of about forty-five in 1951 resembling Tony Accardo, dark hair, heavy brows, dark suit and tie"
ACCARDO60 = "a solid man of about fifty-four in 1960 resembling Tony Accardo, greying dark hair, heavy brows, dark suit"
HUMPHREYS = "a slim man of about fifty-one in 1951 resembling Murray 'Curly' Humphreys, wavy grey hair, elegant light suit, sly half smile"
OGILVIE = "a young prosecutor of about thirty-seven in 1960 resembling Richard B. Ogilvie, short dark hair, a scar on his jaw, white shirt and tie"
OCONNELL = "a CIA officer of about forty in 1960, short hair, plain grey suit, white shirt"
GIANCANA = "a small wiry man of about fifty-two in 1960 resembling Sam Giancana, receding dark hair, sunglasses, sharp silk suit"
GIANCANA74 = "a man of about sixty-six in 1974 resembling Sam Giancana, bald with a grey fringe, glasses, open-collar shirt"
TRAFF = "a man of about forty-six in 1960 resembling Santo Trafficante Jr., thick glasses, dark hair, light summer suit"
ROSELLI = "a slim elegant man of about fifty-five in 1960 resembling Johnny Roselli, silver hair combed back, tanned face, tailored suit"
ROSELLI75 = "a slim man of about seventy in 1975 resembling Johnny Roselli, white hair combed back, tanned lined face, tailored suit"
MAHEU = "a man of about forty-three in 1960 resembling Robert Maheu, round face, dark hair, business suit"
OUSELEY = "an FBI agent of about forty in 1979, short hair, white shirt with rolled sleeves and loosened tie, reading glasses"
DELUNA = "a heavy-set man of about fifty in 1978 resembling Carl 'Tuffy' DeLuna, dark hair, thick glasses, open-collar shirt"
AIUPPA = "a squat bald man of about seventy in 1977 resembling Joseph Aiuppa, thick glasses, heavy jowls, dark suit"
CERONE = "a man of about sixty-three in 1977 resembling Jackie Cerone, grey hair, glasses, dark suit"
ROSENTHAL = "a lean man of about forty-five in 1975 resembling Frank 'Lefty' Rosenthal, swept dark hair, tinted glasses, pastel sport coat"
ROSENTHAL82 = "a lean man of about fifty-two in 1982 resembling Frank 'Lefty' Rosenthal, small bandages on his face, tinted glasses, sport coat"
GLICK = "a young businessman of about thirty-two in 1974 resembling Allen Glick, neat dark hair, glasses, conservative suit"
GLICK85 = "a man of about forty-three in 1985 resembling Allen Glick, neat dark hair, glasses, conservative grey suit"
SPILOTRO = "a short muscular man of about forty in 1978 resembling Tony Spilotro, dark hair, square face, open-collar shirt and sport coat"
LOMBARDO86 = "a man of about fifty-seven in 1986 resembling Joseph 'Joey' Lombardo, grey hair, glasses, dark suit"
LOMBARDO92 = "a man of about sixty-three in 1992 resembling Joseph 'Joey' Lombardo, grey hair, glasses, raincoat"
LOMBARDO06 = "an old man of about seventy-seven in 2006 resembling Joseph 'Joey' Lombardo, white beard, glasses"
CALABSR = "a man of about sixty in 2000 resembling Frank Calabrese Sr., grey hair, hard face, khaki prison uniform"
NICK = "a lean man of about sixty in 2005 resembling Nicholas Calabrese, grey hair, glasses, plain sweater"
BINDER = "a researcher of about sixty-five in 2025 resembling author John J. Binder, glasses, grey hair, cardigan"

SB = [
 # N001 Kansas City, 14/02/1979; FBI registra la casa
 ["kc_1979|Kansas City skyline at dusk in winter 1979 seen across the Missouri River, bare trees, light snow" + SEM + NOFLAG,
  "fbi_raid_house|FBI agents in 1970s overcoats and ties walking up to a two-story brick house on a quiet Kansas City residential street on a grey February morning, light snow" + SEM,
  "warrant_door|A man's gloved hand knocking on a wooden front door, a folded search warrant in the other hand, close-up, " + ILEG],
 # N002 sótano, ático, ductos; cuadernos; Las Vegas; Chicago
 ["duct_notebooks|A metal ventilation duct opened in a basement wall, a flashlight beam revealing a bundle of small spiral notebooks hidden inside, dust in the light, cold light" + NOWARM,
  "attic_search|An FBI agent with a flashlight searching between the rafters of a dim attic, old boxes and insulation" + SEM,
  "notebook_open|An open small spiral notebook on a kitchen table filled with columns of handwritten numbers and initials, close-up, " + ILEG,
  "vegas_strip_1979|The Las Vegas Strip at night in 1979 seen from a distance, casino lights glowing against the dark desert" + SEM],
 # N003 frase-ancla: Capone 32 años muerto; seguía cobrando
 ["capone_grave|A plain granite family headstone in a snowy Chicago-area cemetery, bare trees, grey winter sky, the inscription only as faint illegible lines",
  "cash_count_table|Hands counting stacks of banknotes into piles on a kitchen table under a hanging lamp, close-up"],
 # N004 TODA la historia; Hollywood, CIA, Las Vegas
 ["chicago_1979|Chicago skyline in 1979 seen from Lake Michigan at dusk, the Sears Tower and the John Hancock Center" + SEM + NOFLAG,
  "capone_shadow|The silhouette of a heavy man in a fedora and overcoat seen from behind on a 1920s Chicago street under a streetlamp, face not visible" + SEM,
  "hollywood_hills|The Los Angeles hills at dusk in the 1930s with a large white hillside sign seen from very far away, the letters only tiny blurred white shapes" + SEM,
  "cia_hq|The CIA headquarters in Langley, Virginia, in the early 1960s, a long modern concrete facade among trees, grey sky" + SEM + NOFLAG,
  "vegas_casino_1970s|A 1970s Las Vegas casino floor full of slot machines and green card tables, gamblers, cigarette smoke, chandeliers" + SEM],
 # N005 El Funeral: Chicago 1920, Colosimo asesinado en su café
 ["chicago_1920|A street in Chicago's South Side in 1920, brick buildings, streetcars, horse carts and early automobiles, men in straw boater hats" + SEM + NOFLAG,
  "colosimo_cafe|The elegant interior of a 1920 Chicago café-restaurant with chandeliers, red velvet booths and a small stage, empty, morning light" + SEM,
  f"colosimo_portrait|{COLOSIMO} standing in his café, thumbs in his vest pockets, proud" + SEM + "@@BIG JIM COLOSIMO",
  "cafe_vestibule|The tiled vestibule of a café seen from the street, a police officer at the door, a straw hat lying on the floor" + FAR],
 # N006 los que cargan el ataúd: jueces, concejales, congresista; cinco mil
 ["coffin_bearers|Men in black suits carrying an ornate bronze coffin down the steps of a Chicago house in 1920, dignified older men among them, a crowd behind" + SEM,
  "funeral_crowd|A huge crowd of thousands of mourners filling a Chicago street in 1920 behind a horse-drawn hearse and a brass band, seen from above" + SEM + NOFLAG,
  "aldermen_hats|A row of politicians in black suits holding their bowler hats to their chests at a graveside" + SEM,
  "newspaper_1920|A 1920 newspaper front page with a large photograph of a funeral procession, " + ILEG],
 # N007 Torrio hereda; ley seca; cerveza; 1925 Capone al mando
 [f"torrio_portrait|{TORRIO} in a back office beside an adding machine and piles of cash" + SEM + "@@JOHNNY TORRIO",
  "prohibition_barrels|Federal agents pouring barrels of beer into a street gutter in Chicago in 1920, a crowd watching" + SEM + NOFLAG,
  "brewery_night|A brewery yard at night in 1920s Chicago, trucks being loaded with wooden barrels in the dark" + SEM,
  "speakeasy|A crowded 1920s speakeasy behind a hidden door, men and women drinking beer, a small jazz band, smoke" + SEM,
  f"young_capone|{CAPONE} on a Chicago street, hands in his coat pockets, looking at the viewer" + SEM + "@@AL CAPONE"],
 # N008 seis años; 1931, once años por impuestos; no vuelve a dirigir
 ["capone_mug|Police identification photo of Al Capone in ink, two portraits side by side, front view and right profile, head and shoulders, no hat, suit and tie, stern face, scars on the left cheek, holding a blank black placard at chest level, height chart lines on the wall behind, no readable letters or numbers",
  "courthouse_1931|The Federal Building in Chicago in 1931, reporters with box cameras crowding the steps" + SEM + NOFLAG,
  "tax_ledger|An old ledger book open on a courtroom evidence table, columns of handwritten figures, " + ILEG,
  "alcatraz|Alcatraz island prison in San Francisco Bay in the 1930s seen from the water in fog" + SEM + NOFLAG],
 # N009 la empresa sigue abierta; un cliente más rico
 ["coffin_handles|Close-up of men's black-gloved hands gripping the brass handles of a coffin",
  "office_ledger_1932|A 1930s back office in Chicago, a man in shirtsleeves writing in a large ledger, an open drawer of cash" + SEM,
  "movie_palace|A grand 1930s movie palace at night, a long line of people at the box office, the marquee blank" + SEM],
 # N010 El Paquete: NY 1941, tribunal; Nicholas Schenck declara
 ["ny_court_1941|The Foley Square federal courthouse in New York in 1941, its columns and tower on a grey autumn day" + SEM + NOFLAG,
  "courtroom_1941|A 1941 federal courtroom in New York, wood paneling, a jury box full of men in suits, reporters" + SEM + NOFLAG,
  f"nschenck_stand|{NSCHENCK} testifying on the witness stand, one hand raised" + SEM + "@@NICHOLAS SCHENCK",
  "studio_lot|A 1930s Hollywood film studio lot with large sound stages and extras in costume walking between them" + SEM],
 # N011 proyeccionistas, sesenta cines; cien mil dólares
 ["projection_booth|A 1930s cinema projection booth, a projectionist threading film into a large carbon-arc projector, a beam of light" + SEM,
  "dark_screen|A large 1930s movie theater full of people, the screen gone dark, people turning their heads" + SEM,
  "ny_cinemas|Times Square in 1935 at night with several movie theater marquees, all blank, crowds and taxis" + SEM + NOFLAG,
  "cash_100k|Neat stacks of 1930s banknotes bundled with paper bands on a desk under a lamp, close-up"],
 # N012 Browne y Bioff, con el apoyo del Outfit
 [f"browne_portrait|{BROWNE} at a union convention podium, delegates applauding" + SEM + "@@GEORGE BROWNE",
  f"bioff_portrait|{BIOFF} in a hotel room smoking a cigar, looking at the viewer" + SEM + "@@WILLIE BIOFF",
  "union_convention|A 1934 union convention hall, delegates in suits on folding chairs, cigar smoke" + SEM + NOFLAG,
  "outfit_shadows|Three men in fedoras and overcoats standing in the shadow of a Chicago elevated train structure at night, faces hidden" + SEM],
 # N013 cincuenta mil al año; paquete en el Waldorf Astoria; Capone en Alcatraz
 ["envelope_hands|Two large hands in 1930s dark suit sleeves with white cuffs passing a thick brown envelope stuffed with banknotes, close-up, no faces",
  "studio_gates|The ornate gates of a 1930s Hollywood studio, a black limousine entering, palm trees" + SEM,
  "waldorf_1930s|The Waldorf-Astoria hotel on Park Avenue in New York in the 1930s, its twin towers, doormen and black cars" + SEM + NOFLAG,
  "hotel_bed_package|A brown paper package of banknotes lying on a made bed in an elegant 1930s hotel room, curtains drawn",
  "alcatraz_cell|A narrow 1930s prison cell at Alcatraz, a cot and a small sink, light through the bars" + SEM],
 # N014 Bioff y Browne condenados; 1943 acusación; Nitti; Ricca diez años
 [f"bioff_led|{BIOFF} and {BROWNE} in overcoats led down courthouse steps by U.S. marshals, photographers with flashbulbs" + SEM,
  "chicago_1943|Downtown Chicago in winter 1943, the elevated train, people in heavy coats, blank posters" + SEM + NOFLAG,
  f"nitti_portrait|{NITTI} standing by a window in a dim apartment, looking out" + SEM + "@@FRANK NITTI",
  "rail_tracks|Railroad tracks in a freight yard on the edge of Chicago on a grey March afternoon, a lone figure in an overcoat walking along the tracks, railway workers in the distance" + FAR,
  f"ricca_portrait|{RICCA} seated in a courtroom, expressionless" + SEM + "@@PAUL RICCA"],
 # N015 La Carta: Atlanta 1945; presos; el director escribe
 ["atlanta_pen|The Atlanta federal penitentiary in the 1940s, a massive classical stone facade behind walls and guard towers" + SEM + NOFLAG,
  f"ricca_yard|{RICCA_PRISON} standing in a prison yard among inmates, looking aside" + SEM,
  "warden_desk|A prison warden of about sixty in 1945 writing a letter at a desk with a fountain pen, a typewriter, a barred window behind" + SEM],
 # N016 "se está pagando dinero para el traslado"; Leavenworth
 ["letter_typed|A typed letter on plain prison letterhead lying on a desk, a fountain pen beside it, " + ILEG,
  "lawyer_cash|An envelope of cash slid across a lawyer's desk in a 1940s office, close-up of hands",
  "leavenworth|The Leavenworth federal penitentiary in Kansas in the 1940s with its huge domed main building on the flat prairie" + SEM + NOFLAG,
  "prison_bus|A 1940s prison transport bus on a two-lane road through flat Kansas farmland, summer" + SEM],
 # N017 11/08/1947, primer día; Kostelanetz se opone
 ["parole_board|Three parole board officials in suits at a long table in a government office in 1947, files in front of them" + SEM + NOFLAG,
  "gate_open|A prison gate opening and a man in a new suit walking out carrying a small suitcase, seen from behind, bright summer light" + SEM,
  "calendar_aug|A 1947 wall calendar page with one day circled in ink, " + ILEG,
  f"kostel_portrait|{KOSTEL} at his desk writing a letter" + SEM + "@@BORIS KOSTELANETZ",
  "objection_sign|A fountain pen signing a typed legal letter, close-up, " + ILEG,
  "young_capone#detalhe-centro"],
 # N018 "la banda de Al Capone ya no funcionaba en Chicago"
 ["board_member|A tired parole board member of about sixty in 1947 in a grey suit talking to reporters in a hallway" + SEM,
  "chicago_1947|A busy downtown Chicago street in 1947, streetcars, men in fedoras, blank neon signs" + SEM + NOFLAG,
  f"ricca_free|{RICCA_47} getting into a black car on a Chicago street" + SEM,
  "outfit_shadows#aberto"],
 # N019 comité de la Cámara; poder político; el Senado llega a Chicago
 ["house_committee|A congressional committee hearing in Washington in 1947, congressmen at a raised dais, a witness at a table with microphones" + SEM + NOFLAG,
  "report_pages|A printed congressional report lying open on a desk, " + ILEG,
  "capitol_1947|The U.S. Capitol in 1947 seen from the Mall, grey sky" + SEM + NOFLAG,
  "courthouse_1931#aberto",
  "union_station|A train arriving at Chicago's Union Station in 1950, men in hats with briefcases stepping onto the platform" + SEM,
  "police_badge|A Chicago police captain's star badge on a desk next to a pile of cash, close-up"],
 # N020 El Capitán: transcripción Kefauver; Tubbo Gilbert
 ["kefauver_hearing|A 1950 Senate committee hearing in a Chicago federal courtroom, senators at a table with microphones, newsreel cameras and reporters" + SEM + NOFLAG,
  f"kefauver_portrait|{KEFAUVER} at the hearing table, listening" + SEM + "@@ESTES KEFAUVER",
  "transcript_stack|A stack of typed hearing transcripts held with metal clips, " + ILEG,
  f"gilbert_portrait|{GILBERT} at the witness table, hands folded" + SEM + "@@DANIEL «TUBBO» GILBERT",
  "stenographer|A court stenographer's hands typing on a stenotype machine, close-up"],
 # N021 trescientos mil; apuestas; "Bueno, no. No es legal."
 ["cash_100k#detalhe-baixo",
  "bookie_room|A 1950 bookmaking room with blackboards of race results, telephones and men in hats" + SEM,
  "ballpark_1950|A 1950 baseball game in a Chicago ballpark seen from the stands, crowd in hats" + SEM,
  f"gilbert_answer|{GILBERT} leaning into a microphone to answer, sweating slightly" + SEM],
 # N022 el policía más rico del mundo
 ["newsstand_1950|A 1950 Chicago newsstand stacked with newspapers, headlines only as illegible blurred blocks" + SEM,
  "police_badge#detalhe-centro"],
 # N023 Accardo en Washington, Quinta Enmienda más de cien veces
 ["washington_1951|The Senate office building in Washington in winter 1951, snow on the steps" + SEM + NOFLAG,
  f"accardo_hearing|{ACCARDO} at a hearing table beside his lawyer, silent, microphones in front of him" + SEM + "@@TONY ACCARDO",
  "kefauver_hearing#médio-dir",
  "stenographer#médio-esq"],
 # N024 Humphreys sin abogado; la placa; la casa
 [f"humphreys_portrait|{HUMPHREYS} alone at a hearing table, no lawyer beside him" + SEM + "@@MURRAY HUMPHREYS",
  "carved_plaque|A carved wooden plaque on a den wall, the words only as faint illegible carved lines",
  "transcript_stack#detalhe-baixo",
  "accardo_house|A large stone mansion with a wide lawn in River Forest, a wealthy Chicago suburb, in the 1950s, a long black car in the drive" + SEM,
  "stenographer#detalhe-alto"],
 # N025 El Mercedes: la línea de la declaración
 ["tax_return|A 1950s U.S. federal income tax return form on a desk with a fountain pen, " + ILEG,
  "mercedes_sl|A 1950s Mercedes-Benz 300 SL sports car with gull-wing doors parked in a suburban driveway" + SEM,
  f"accardo_1960|{ACCARDO60} in an office looking over papers" + SEM,
  "irs_office|An IRS office in Chicago in 1960, agents at desks with adding machines and files" + SEM + NOFLAG],
 # N026 vendedor de cerveza, 65 mil; casa de 22 habitaciones, bolos, órgano
 ["beer_cases|Stacks of beer cases in a brewery warehouse in 1960, blank labels" + SEM,
  "tax_return#detalhe-baixo",
  "mansion_bowling|A private bowling lane in the basement of a 1950s mansion, polished wood, pins at the end" + SEM,
  "pipe_organ|A large pipe organ in the living room of a 1950s mansion under a chandelier" + SEM,
  "accardo_house#médio-esq"],
 # N027 Ogilvie y los tres mil quinientos bares
 [f"ogilvie_portrait|{OGILVIE} in a federal office with stacks of files" + SEM + "@@RICHARD OGILVIE",
  "tavern_bar|A Chicago neighborhood tavern in 1960, a bartender talking to a man in a suit holding a notebook" + SEM,
  "tavern_list|A long typed list of tavern names on many sheets spread on a desk, " + ILEG,
  "chicago_1947#médio-esq"],
 # N028 condenado en noviembre; anulación; absuelto
 ["verdict_1960|A jury foreman standing in a Chicago courtroom in 1960 reading a verdict" + SEM + NOFLAG,
  "courtroom_1941#médio-esq",
  f"accardo_leaves|{ACCARDO60} walking out of a courthouse smiling, reporters around him" + SEM,
  "tax_return#detalhe-alto"],
 # N029 otra agencia buscaba al Outfit: para contratarlo
 ["irs_office#médio-dir",
  "cia_hq#detalhe-centro",
  "corridor_handshake|Two men in suits shaking hands in a dim hotel corridor in 1960, faces in shadow" + SEM],
 # N030 La Revista: Miami 1960; O'Connell abre Parade
 ["miami_1960|Miami Beach in 1960, art deco hotels and palm trees on a sunny morning, old cars" + SEM + NOFLAG,
  f"oconnell_portrait|{OCONNELL} sitting on a hotel bed reading a Sunday newspaper magazine" + SEM + "@@JAMES O'CONNELL",
  "parade_magazine|A 1960 Sunday newspaper magazine open on a hotel table showing a page with a grid of ten small portrait photos, all text as faint illegible lines",
  "hotel_phone|A 1960 hotel room telephone ringing on a nightstand, close-up"],
 # N031 Sam Gold = Giancana; Joe = Trafficante
 ["mugshot_grid|Close-up of a magazine page with a grid of small grainy portrait photos of men, one circled in pen, the captions illegible",
  f"giancana_portrait|{GIANCANA} at a Miami hotel bar" + SEM + "@@SAM GIANCANA",
  f"traff_portrait|{TRAFF} at a café table in Miami" + SEM + "@@SANTO TRAFFICANTE",
  "miami_1960#médio-dir"],
 # N032 la CIA buscó a la mafia: Castro; Roselli; 150 mil
 ["castro_rally|Fidel Castro in 1960 in olive fatigues speaking at a rally in Havana, seen from far away in the crowd" + SEM + NOFLAG,
  f"maheu_portrait|{MAHEU} in a hotel lobby" + SEM + "@@ROBERT MAHEU",
  f"roselli_portrait|{ROSELLI} in an elegant hotel lounge" + SEM + "@@JOHNNY ROSELLI",
  "plaza_hotel|The Plaza Hotel in New York in 1960 facing Central Park" + SEM + NOFLAG,
  "cash_100k#detalhe-centro"],
 # N033 Las Vegas: la camarera y el aparato; fianza de Roselli
 ["vegas_1960|The Las Vegas Strip in 1960 at dusk, desert behind, blank signs" + SEM,
  "maid_bug|A hotel maid in a 1960 uniform discovering a small electronic device with wires connected to a telephone behind a nightstand" + SEM,
  "wiretap_device|Close-up of a 1960 wiretap device with wires clipped to a telephone line",
  "deputy_arrest|A Las Vegas sheriff's deputy in 1960 leading a man in a suit out of a hotel" + SEM,
  "envelope_hands#detalhe-alto"],
 # N034 la CIA pide a Justicia no juzgar; píldoras; secreto
 ["justice_dept|The Department of Justice building in Washington in 1962" + SEM + NOFLAG,
  "report_pages#detalhe-centro",
  "pill_bottle|A small glass pill bottle with a few white pills on a dark table, close-up",
  "havana_1961|The Havana Malecón seafront in 1961, old cars, waves" + SEM + NOFLAG,
  "giancana_portrait#detalhe-alto"],
 # N035 La Citación: Washington 1975, Comité Church
 ["church_hearing|A 1975 Senate committee hearing room in Washington, senators at a long dais, television cameras" + SEM + NOFLAG,
  "subpoena|A typed congressional subpoena on a desk, " + ILEG,
  "capitol_1975|The U.S. Capitol in summer 1975 seen from the Mall" + SEM + NOFLAG],
 # N036 apartado por Accardo y Ricca; Cuernavaca, finca amurallada
 ["accardo_1960#médio-esq",
  "cuernavaca_villa|A walled villa in Cuernavaca, Mexico, in the late 1960s, bougainvillea over white walls, a wrought-iron gate, palm trees" + SEM,
  f"giancana_mexico|{GIANCANA74} by a pool in a walled garden, sunglasses in his hand" + SEM,
  "cash_100k#detalhe-alto"],
 # N037 julio 1974, deportado de noche; llega como inmigrante
 ["night_arrest_mx|Mexican police officers at night at the gate of a walled villa in 1974, flashlights, an older man in a robe led out" + FAR,
  "plane_night|A 1970s airliner on a tarmac at night, a man walking up the stairs between two agents" + SEM,
  "ohare_1974|The arrivals hall of Chicago's O'Hare airport in 1974, an older bald man with a small bag among travelers, photographers" + SEM,
  "chicago_1979#aberto"],
 # N038 19/06/1975: Oak Park; la nota del informe
 ["oak_park_house|A modest brick bungalow on a tree-lined street in Oak Park, Illinois, at night in June 1975, a single light in the basement window" + SEM,
  "police_lights|Police cars with flashing lights in front of a suburban house at night, officers and tape" + FAR,
  "basement_kitchen|A small basement kitchen at night, a frying pan on the stove, a chair pushed back, no people" + SEM,
  "report_footnote|A thick printed Senate report open to a page with a footnote, " + ILEG,
  "church_hearing#médio-esq"],
 # N039 Roselli declara; tambor en la bahía; sin resolver; pista en Kansas City
 [f"roselli_testifies|{ROSELLI75} at a Senate hearing table speaking into a microphone" + SEM,
  "church_hearing#detalhe-alto",
  "drum_bay|A small fishing boat in a calm Florida bay in August 1976, a fisherman looking at a rusty steel drum floating in the water" + FAR,
  "biscayne|Biscayne Bay near Miami in 1976, mangroves and calm water in the morning haze" + SEM,
  "case_files|Two dusty police case files tied with string on a shelf, " + ILEG,
  "kc_1979#médio-esq"],
 # N040 CTA de inscrição: reuso calmo, sem rosto/objeto-chave no canto superior direito
 ["biscayne#detalhe-baixo",
  "capitol_1975#detalhe-baixo"],
 # N041 Los Cuadernos: Kansas City 1979, DeLuna, Ouseley
 ["notebook_open#detalhe-centro",
  f"deluna_portrait|{DELUNA} in his kitchen, arms crossed" + SEM + "@@CARL DELUNA",
  f"ouseley_portrait|{OUSELEY} at a desk studying small spiral notebooks with a magnifying glass" + SEM + "@@WILLIAM OUSELEY",
  "fbi_kc_office|An FBI field office in Kansas City in 1979, agents at metal desks, filing cabinets, fluorescent light" + SEM + NOFLAG],
 # N042 el código: 22 Aiuppa, 21 Cerone, Crazy, Genius
 ["code_page|A handwritten notebook page with circled numbers and nicknames, a red pencil beside it, close-up, " + ILEG,
  f"aiuppa_portrait|{AIUPPA} in a Chicago restaurant booth" + SEM + "@@JOEY AIUPPA",
  f"cerone_portrait|{CERONE} on a sidewalk in Chicago" + SEM + "@@JACKIE CERONE",
  "evidence_board|A corkboard with four blank portrait cards connected by red string, an agent's hand pointing at one" + SEM],
 # N043 Rosenthal en el Stardust; Glick dueño en los papeles; préstamo Teamsters
 ["stardust_1975|A 1970s Las Vegas casino at night with a huge glittering star-shaped sign, no readable letters, the Strip around it" + SEM,
  f"rosenthal_portrait|{ROSENTHAL} on a casino floor, arms folded" + SEM + "@@FRANK ROSENTHAL",
  f"glick_portrait|{GLICK} at a press conference in a casino ballroom" + SEM + "@@ALLEN GLICK",
  "four_casinos|Four 1970s Las Vegas casino towers in a row at dusk seen from the desert road" + SEM,
  "pension_office|A 1970s union pension fund office building in the Chicago suburbs, flat facade, parking lot" + SEM + NOFLAG,
  "loan_papers|A thick loan agreement being signed with a gold pen on a glossy desk, close-up, " + ILEG],
 # N044 balanzas trucadas; mensajeros; pagos a viejos mafiosos y familias de presos
 ["count_room|A 1970s casino count room, men in shirtsleeves weighing buckets of coins on large industrial scales, fluorescent light" + SEM,
  "scale_rigged|Close-up of an industrial coin scale dial and a hand adjusting a screw underneath",
  "courier_airport|A man in a 1970s suit carrying a briefcase through an airport terminal" + SEM,
  "violin_case_chips|An open leather violin case seen from above, red velvet lining with the empty molded shape of a Thompson submachine gun with drum magazine, the gun-shaped cavity filled with stacked white casino chips, on a dark green felt table, cold top light" + NOWARM,
  "envelope_door|An elderly man in a cardigan receiving an envelope at his front door, close-up of hands",
  "notebook_open#detalhe-baixo"],
 # N045 contabilidad, nómina, pensiones; uno de los nombres iba a hablar
 ["notebook_open#aberto",
  "violin_case_chips#detalhe-alto",
  "glick_portrait#detalhe-centro",
  "ouseley_portrait#médio-dir"],
 # N046 El Testimonio: Kansas City 1985, Glick en el estrado
 ["kc_courthouse|The federal courthouse in Kansas City in autumn 1985" + SEM + NOFLAG,
  f"glick_stand|{GLICK85} on a witness stand, hand raised to take the oath" + SEM,
  "courtroom_kc|A 1985 federal courtroom, elderly defendants in suits at the defense tables" + SEM + NOFLAG],
 # N047 1978: DeLuna le lee los nombres de sus hijos
 [f"deluna_threat|{DELUNA} leaning across a desk in a dim office toward a younger man in glasses, reading from a paper" + SEM,
  "children_photo|A framed family photo of three children on an office desk, close-up",
  "sale_contract|A contract of sale lying on a desk with a pen, " + ILEG,
  "deluna_portrait#detalhe-centro"],
 # N048 "mi vida… pero no la de mis hijos"; vende
 ["jury_kc|A jury of men and women in 1985 clothes listening in a jury box" + SEM,
  f"glick_speaking|{GLICK85} speaking quietly into a microphone, looking down" + SEM,
  "children_photo#detalhe-centro",
  "sale_contract#detalhe-alto"],
 # N049 enero 1986: Aiuppa, Cerone, Lombardo, LaPietra; FBI
 ["aiuppa_portrait#detalhe-alto",
  "cerone_portrait#detalhe-alto",
  f"lombardo_1986|{LOMBARDO86} at a defense table in a courtroom" + SEM + "@@JOEY LOMBARDO",
  "transcript_stack#médio-dir",
  "fbi_presser|An FBI official at a press conference in 1986 behind several microphones, reporters" + SEM + NOFLAG,
  "courtroom_kc#médio-dir"],
 # N050 el hombre del Outfit en Las Vegas no estaba en ese juicio
 [f"spilotro_street|{SPILOTRO} on a Las Vegas sidewalk at night, lights behind him" + SEM + "@@TONY SPILOTRO",
  "vegas_strip_1979#médio-dir",
  "desert_road|A Nevada highway through the desert at dusk, the lights of Las Vegas far away" + SEM],
 # N051 El Libro Negro: Nevada, diciembre 1978
 ["gaming_commission|A Nevada Gaming Commission hearing in 1978, commissioners at a dais, a packed room" + SEM + NOFLAG,
  "black_book|A thick black binder open on a desk with pages of portrait photos and typed entries, " + ILEG,
  "spilotro_street#detalhe-centro"],
 # N052 no pueden pisar un casino; licencia; los casinos que su organización vacía
 ["casino_door|A casino security guard stopping a man at the entrance of a 1970s Las Vegas casino, seen from inside" + SEM,
  "black_book#detalhe-centro",
  "vegas_casino_1970s#médio-esq",
  f"spilotro_glass|{SPILOTRO} looking through the glass doors of a casino from the outside at night" + SEM,
  "stardust_1975#médio-dir",
  "count_room#detalhe-alto"],
 # N053 1982: bomba en el coche de Rosenthal; sobrevive
 ["car_fire|A Cadillac burning in a restaurant parking lot at night in Las Vegas, smoke, fire trucks arriving, no people near" + FAR,
  "vegas_strip_1979#detalhe-baixo",
  f"rosenthal_1982|{ROSENTHAL82} walking with a lawyer past photographers" + SEM,
  "police_lights#médio-dir"],
 # N054 junio 1986: desaparecen; maizal de Indiana
 ["suburb_1986|A quiet Chicago suburb street in June 1986, brick houses, two men getting into a dark Lincoln sedan" + SEM,
  "cornfield|A cornfield in northern Indiana in June 1986, police tape and investigators far away in the rows, overcast" + FAR,
  "police_lights#detalhe-alto",
  "case_files#médio-esq"],
 # N055 Nevada lo borra; casi la única salida; Rosenthal 1987; un testigo del Outfit
 ["black_book#detalhe-alto",
  "page_removed|A hand removing a page from a black binder, close-up, " + ILEG,
  "rosenthal_portrait#detalhe-alto",
  "gaming_commission#aberto",
  "witness_back|A grey-haired witness in a 2007 federal courtroom seen from behind, facing the jury" + SEM],
 # N056 El Anuncio: Chicago 1992, el aviso de Lombardo
 ["chicago_1992|Downtown Chicago in December 1992, snow, the elevated train" + SEM + NOFLAG,
  f"lombardo_1992|{LOMBARDO92} reading a newspaper in a diner booth" + SEM,
  "classified_ad|A newspaper classified ads page with one boxed notice circled in pen, " + ILEG,
  "oath_symbols|A dagger, a burning candle and a holy card on a dark table, symbolic, no blood",
  "fbi_kc_office#médio-esq",
  "newsstand_1950#detalhe-alto"],
 # N057 2005: la acusación; catorce hombres, dieciocho asesinatos; empresa criminal
 ["indictment|A thick federal indictment document held with a binder clip on a table, " + ILEG,
  "presser_2005|A U.S. Attorney at a podium in Chicago in 2005 announcing indictments, a board of blank photo cards behind him" + SEM + NOFLAG,
  "evidence_board#médio-esq",
  "dirksen|The Dirksen federal building in Chicago, a dark steel tower, 2005" + SEM + NOFLAG],
 # N058 Calabrese hijo graba al padre; Nick y el guante
 ["prison_yard|A federal prison yard in Michigan around 2000, two men in khaki uniforms walking side by side, the younger one with a thin wire under his collar" + SEM,
  f"calabsr_portrait|{CALABSR} talking with hand gestures in a prison yard" + SEM + "@@FRANK CALABRESE",
  "glove_evidence|A single leather glove in a clear evidence bag on a lab table, close-up",
  f"nick_portrait|{NICK} in an interview room" + SEM + "@@NICK CALABRESE",
  "dna_lab|A forensic DNA lab in 2002, a technician with a pipette" + SEM],
 # N059 Lombardo huye; el dentista; tres mil dólares; la huella en el título
 ["wanted_poster|A 2005 wanted poster pinned to a board, the face a pencil sketch, " + ILEG,
  "dentist_office|A small dentist's office in a Chicago suburb in winter 2006, the chair empty, cold light" + SEM,
  "arrest_2006|FBI agents arresting an elderly bearded man on a snowy suburban street in January 2006, seen from across the street" + SEM,
  "cash_count_table#médio-dir",
  f"lombardo_2006|{LOMBARDO06} in a federal courtroom" + SEM,
  "fingerprint_card|A fingerprint card and a car title application form side by side under a magnifier on a lab table, " + ILEG,
  "courtroom_2007|A packed federal courtroom in Chicago in 2007, five elderly defendants at the tables" + SEM + NOFLAG],
 # N060 76 años después de Capone; la cúpula condenada
 ["capone_mug#detalhe-centro",
  "courtroom_2007#detalhe-alto",
  "dirksen#médio-dir"],
 # N061 Cierre: los cuadernos en un ducto; seguía anotando
 ["duct_notebooks#detalhe-centro",
  "notebook_open#médio-esq",
  "capone_grave#aberto",
  "cash_count_table#detalhe-alto"],
 # N062 FBI 2025: sigue activo; Binder
 ["fbi_chicago_2025|The FBI Chicago field office building in 2025, a modern glass facade" + SEM + NOFLAG,
  "video_poker|Rows of video gaming machines glowing in a dim Chicago-area bar in 2025, no people" + SEM,
  "laptop_bets|A laptop on a kitchen table at night showing a blurred online betting page, " + ILEG,
  f"binder_portrait|{BINDER} in a library among books" + SEM + "@@JOHN BINDER"],
 # N063 los jefes cambiaron; la cuenta nunca dejó de llevarse
 ["coffin_bearers#detalhe-alto",
  "tax_ledger#detalhe-centro"],
 # N064 pregunta final; Cosa Nostra
 ["violin_case_chips#aberto",
  "chicago_1920#aberto",
  "kc_1979#aberto",
  "chicago_1979#detalhe-baixo"],
]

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
