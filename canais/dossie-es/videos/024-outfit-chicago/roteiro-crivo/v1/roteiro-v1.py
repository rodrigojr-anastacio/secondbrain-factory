#!/usr/bin/env python3
"""Fonte única do dossie-es 024 (El Outfit de Chicago, la mafia de Al Capone): roteiro + planos. Gera SCRIPT.md, blocos.json, cenas.json, STORYBOARD.md e storyboard.json.
Uso: python3 roteiro.py (na pasta do vídeo). Geração copiada do 022-cinco-familias.

Embalagem aprovada no crivo r3 (06/12/2026, EMBALAGEM.md/CRIVO.md):
  A/T1 "LA MAFIA DE AL CAPONE: los 70 años que siguió sin él" + estojo de violino com o vão da Thompson cheio de fichas, "MAFIA DE CHICAGO" (objeto-simbolo)
  B/T2 "Cómo la mafia de Al Capone llegó a Hollywood, a la CIA y a Las Vegas" + mãos passando envelope, letreiro de Hollywood, "SIN CAPONE" (cena-acao)
  C/T3 "TODA la historia de la mafia de Chicago en 14 minutos | Después de Capone" + ficha policial de Capone, "CHICAGO 1931" (documento-evidencia)
Ângulo (ANGULO.md): "La mafia que siguió sin Capone": 11 de 13 expedientes depois da prisão dele; cada chefe cai por um papel de dinheiro.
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
b("El Funeral. Chicago, mayo de mil novecientos veinte. Asesinan a Big Jim Colosimo, dueño de burdeles y de un café famoso.", card="CHICAGO, 1920")
b("A su entierro van unas cinco mil personas. Según el Chicago Tribune, entre quienes cargan el ataúd hay tres jueces, ocho concejales y un congresista. El negocio ya tenía amigos.")
b("Lo hereda su segundo, Johnny Torrio. La ley seca acaba de empezar, y Torrio convierte el negocio en cerveza. Entre sus hombres hay un joven de Brooklyn: Al Capone.")
b("En enero de mil novecientos veinticinco, Torrio sobrevive a una emboscada. Ese año se va a Italia, y Capone, con veintiséis años, queda al mando.")
b("Gana una fortuna y no paga impuestos. Pero en un garito de Cicero, un empleado anota las ganancias de cada día en un libro de cuentas.", ideia=True)

# ───────────────────────── 2. EL JURADO ─────────────────────────
cap("2. El Jurado")
b("El Jurado. Chicago, octubre de mil novecientos treinta y uno. Juzgan a Capone por no pagar impuestos. Una prueba central es aquel libro. Su autor, el contable Leslie Shumway, localizado en Miami, lo reconoce ante el jurado.", card="CHICAGO, 1931")
b("Al empezar el juicio, el juez James Wilkerson cambia el panel completo de jurados por el de otro caso. Según los Archivos Nacionales, se temía que el primero estuviera comprado.")
b("El diecisiete de octubre, Capone es declarado culpable. Una semana después, once años de prisión. Va a Atlanta y después a Alcatraz. Nunca vuelve a mandar.")
b("Su organización no lo espera. La cara visible es ahora Frank Nitti, que también cumple condena por evadir impuestos. Y la ley seca está por terminar: hace falta un negocio nuevo.", ideia=True)

# ───────────────────────── 3. EL PAQUETE ─────────────────────────
cap("3. El Paquete")
b("El Paquete. Estados Unidos, mil novecientos treinta y cuatro. Con el apoyo del Outfit, George Browne gana la presidencia del sindicato de técnicos de teatro y cine. Su socio, Willie Bioff, es el que cobra.", card="ESTADOS UNIDOS, 1934")
b("El sindicato controla a los proyeccionistas. Con una huelga, puede apagar los cines de todo el país.")
b("En mil novecientos treinta y cinco, Nicholas Schenck, presidente de Loew's, la dueña de la MGM, paga cien mil dólares para evitar esa huelga. Después, cincuenta mil al año por cada gran estudio.")
b("Según la revista Time, Schenck lleva uno de esos pagos a Nueva York, al hotel Waldorf Astoria: cincuenta mil dólares en billetes. Capone está en Alcatraz. Su organización cobra a Hollywood.")
b("Pero su hermano Joseph, jefe de la Twentieth Century Fox, tiene su propio problema con los impuestos. Condenado, en mil novecientos cuarenta y uno decide hablar. Bioff y Browne caen. Y Bioff también habla.", ideia=True)

# ───────────────────────── 4. EL TREN ─────────────────────────
cap("4. Las Vías")
b("Las Vías. Chicago, diecinueve de marzo de mil novecientos cuarenta y tres. Un día antes, la justicia federal acusó a la cúpula del Outfit por la extorsión de Hollywood: Nitti, Paul Ricca, Louis Campagna, Johnny Roselli y otros.", card="CHICAGO, 1943")
b("Nitti ya pasó dieciocho meses preso y, según varios relatos, le teme al encierro. Ese día camina unas cinco cuadras hasta las vías del tren, en North Riverside.")
b("Unos obreros ferroviarios lo ven con una pistola en la mano y le gritan. Nitti se quita la vida ahí mismo.")
b("Los demás van a juicio. A fines de mil novecientos cuarenta y tres, el juez condena a Ricca, Campagna y a otros acusados a diez años de cárcel. Pero no cumplen ni cuatro.", ideia=True)

# ───────────────────────── 5. LA LIBERTAD ─────────────────────────
cap("5. La Libertad")
b("La Libertad. Estados Unidos, agosto de mil novecientos cuarenta y siete. Ricca, Campagna y otros condenados salen en libertad condicional. Es el primer día en que la ley lo permite.", card="ESTADOS UNIDOS, 1947")
b("Siete meses antes, en enero, Capone había muerto en Florida, enfermo, a los cuarenta y ocho años.")
b("La salida escandaliza. Un comité de la Cámara de Representantes investiga y concluye, según el escritor Gus Russo, que el sindicato del crimen dio la demostración más notable de poder político en la historia del país.")
b("Tres años después, el Senado llega a Chicago con una pregunta sencilla: de dónde sale el dinero de un policía.", ideia=True)

# ───────────────────────── 6. EL CAPITÁN ─────────────────────────
cap("6. El Capitán")
b("El Capitán. Chicago, otoño de mil novecientos cincuenta. El comité del senador Estes Kefauver, que investiga el crimen organizado, interroga a Daniel Gilbert, jefe de investigadores de la fiscalía del condado.", card="CHICAGO, 1950")
b("Lo llaman Tubbo. Admite una fortuna de unos trescientos mil dólares, en parte por apuestas.")
b("Un senador le pregunta si apostar es legal. Gilbert responde: «Bueno, no. No es legal.» La prensa lo bautiza el policía más rico del mundo.")
b("En enero de mil novecientos cincuenta y uno en Washington, le toca a Tony Accardo, el hombre fuerte del Outfit. Se acoge a la Quinta Enmienda más de cien veces. Pero tiene una casa que habla por él.", ideia=True)

# ───────────────────────── 7. EL MERCEDES ─────────────────────────
cap("7. El Mercedes")
b("El Mercedes. River Forest, a las afueras de Chicago. Accardo vive en una casa de veintidós habitaciones, con pista de bolos y órgano. Según Gus Russo, Murray Humphreys, el estratega del Outfit, le había advertido: «La gente lista no se muda a los suburbios.»", card="RIVER FOREST, 1951")
b("Ante el fisco, Accardo dice ganar unos sesenta y cinco mil dólares al año como vendedor de cerveza. Y deduce como gasto de trabajo casi cuatro mil dólares por su Mercedes deportivo.")
b("Para probar que no vende nada, los investigadores buscan a unos tres mil quinientos dueños de bares. En mil novecientos sesenta, Accardo es condenado.")
b("En mil novecientos sesenta y dos, un tribunal anula la condena. En el segundo juicio, Accardo sale absuelto. Para entonces, el gobierno tenía otro problema con el Outfit: lo estaba usando.", ideia=True)

# ───────────────────────── 8. LA REVISTA ─────────────────────────
cap("8. La Revista")
b("La Revista. Nueva York, septiembre de mil novecientos sesenta. En el hotel Plaza, Robert Maheu, un detective privado contratado por la CIA, se reúne con Johnny Roselli, uno de los condenados por la extorsión de Hollywood.", card="NUEVA YORK, 1960")
b("Según el Comité Church del Senado, fue la CIA la que buscó a la mafia: quería asesinar a Fidel Castro, y podía pagar ciento cincuenta mil dólares. Días después, en Miami, Roselli presenta a dos socios: un tal Sam Gold y un tal Joe.")
b("El oficial de la CIA a cargo descubre quiénes son al hojear el suplemento Parade, con una lista de los mafiosos más buscados. Sam Gold es Sam Giancana, el jefe del Outfit. Joe es Santo Trafficante, de Tampa.")
b("En abril de mil novecientos sesenta y dos, un oficial de la CIA entrega a Roselli cuatro píldoras de veneno en Miami. Castro sigue vivo.")
b("Ahora Giancana comparte un secreto con el gobierno de Estados Unidos.", ideia=True)

# ───────────────────────── 9. EL RANCHO ─────────────────────────
cap("9. El Rancho")
b("El Rancho. Cuernavaca, México, mil novecientos sesenta y seis. Giancana acaba de pasar cerca de un año preso por negarse a declarar ante un gran jurado. Según Russo, Accardo y Ricca lo apartan del mando, y él se instala en una finca amurallada, con su dinero en bancos mexicanos.", card="CUERNAVACA, 1966")
b("En julio de mil novecientos setenta y cuatro, México lo deporta. Según Russo, pierde los millones que tenía allí.")
b("En junio de mil novecientos setenta y cinco, el Comité Church lo cita para hablar de la CIA. Días antes, alguien lo asesina en el sótano de su casa en Oak Park, con una pistola calibre veintidós.")
b("Roselli sí declara. Al verano siguiente desaparece, y lo encuentran dentro de un tambor de acero, en una bahía de Florida. Dos hombres que la CIA buscó. Dos asesinatos que siguen sin resolverse.", ideia=True)
b(CTA_INSCRICAO, ideia=True)

# ───────────────────────── 10. EL PRÉSTAMO ─────────────────────────
cap("10. El Préstamo")
b("El Préstamo. Las Vegas, mil novecientos setenta y cuatro. Un empresario joven, Allen Glick, compra cuatro casinos, entre ellos el Stardust. Casi sesenta y tres millones de dólares se los presta el fondo de pensiones del sindicato de camioneros, los Teamsters.", card="LAS VEGAS, 1974")
b("Según el Museo de la Mafia, ese fondo lo controla de hecho Allen Dorfman, ligado a Chicago. Y el préstamo trae condiciones.")
b("Accardo y Joey Aiuppa, el nuevo jefe del Outfit, ponen a su hombre al frente de los casinos: Frank Rosenthal, un experto en apuestas de Chicago. En la calle ya está su hombre de fuerza, Tony Spilotro.")
b("En el cuarto de conteo del Stardust, las monedas se pesan en balanzas trucadas. Lo que falta sale en manos de mensajeros, rumbo a Chicago, Kansas City y Milwaukee.")
b("Y en Kansas City, alguien anota cada entrega en un cuaderno.", ideia=True)

# ───────────────────────── 11. LOS CUADERNOS ─────────────────────────
cap("11. Los Cuadernos")
b("Los Cuadernos. Kansas City, catorce de febrero de mil novecientos setenta y nueve. Es la casa del principio: la de Carl DeLuna, subjefe de la familia de Kansas City.", card="KANSAS CITY, 1979")
b("Un agente del FBI, William Ouseley, descifra el código. Según su relato, veintidós es Joey Aiuppa y veintiuno, su segundo, Jackie Cerone. Rosenthal es «Crazy», el loco. Glick, «Genius», el genio.")
b("Y en el juicio, Glick cuenta una amenaza. En mil novecientos setenta y ocho, DeLuna le leyó los nombres y las edades de sus hijos. Si no vendía los casinos, los matarían uno por uno. Glick vende.")
b("Enero de mil novecientos ochenta y seis. Un jurado de Kansas City condena a Aiuppa, Cerone, Joey Lombardo y Angelo LaPietra, jefes del Outfit, y a un mafioso de Cleveland.")
b("A Capone lo derribó un libro de cuentas. A sus herederos, unos cuadernos escondidos en un ducto. Pero en Las Vegas quedaba un hombre suelto.", ideia=True)

# ───────────────────────── 12. EL LIBRO NEGRO ─────────────────────────
cap("12. El Libro Negro")
b("El Libro Negro. Las Vegas, diciembre de mil novecientos setenta y ocho. Nevada inscribe a Tony Spilotro en su Libro Negro: la lista de personas que no pueden entrar en ningún casino del estado.", card="LAS VEGAS, 1978")
b("Spilotro no se va. Su banda roba tiendas abriendo agujeros en las paredes.")
b("Según la fiscalía, para Chicago Spilotro ya es un problema. En junio de mil novecientos ochenta y seis lo citan con su hermano Michael cerca de Chicago, con la promesa de un ascenso.")
b("Según un testigo del juicio de dos mil siete, los esperaban en un sótano. Ocho días después aparecen enterrados en un maizal de Indiana.")
b("En octubre, Nevada borra a Spilotro del Libro Negro. Casi la única forma de salir de esa lista es morir. Y el testigo que contó lo del sótano era un miembro del Outfit.", ideia=True)

# ───────────────────────── 13. EL ANUNCIO ─────────────────────────
cap("13. El Anuncio")
b("El Anuncio. Chicago, diciembre de mil novecientos noventa y dos. Joey Lombardo, que salió de prisión un mes antes, publica un aviso en los periódicos: afirma que nunca hizo un juramento secreto con armas y sangre, y pide denunciar al FBI a quien use su nombre.", card="CHICAGO, 1992")
b("Años después, en una prisión de Michigan, Frank Calabrese hijo graba en secreto a su propio padre, preso como él.")
b("Su tío, Nick Calabrese, se convierte en el primer miembro formal del Outfit que declara contra la organización. Lo delata el ADN de un guante, olvidado en un asesinato de mil novecientos ochenta y seis.")
b("En dos mil cinco llega la Operación Secretos de Familia: catorce acusados, dieciocho asesinatos. Lombardo huye. Lo detienen en enero de dos mil seis, después de una visita al dentista, con tres mil dólares encima.")
b("En septiembre de dos mil siete, el jurado condena a los cinco hombres del juicio, Lombardo entre ellos. Setenta y seis años después de la condena de Capone, un tribunal federal vuelve a condenar a la cúpula del Outfit.", ideia=True)

# ───────────────────────── CIERRE ─────────────────────────
cap("Cierre. La Cuenta")
b("Cierre. La Cuenta. Kansas City, mil novecientos setenta y nueve: unos cuadernos en un ducto. Capone llevaba décadas muerto, y su organización todavía anotaba lo que cobraba.")
b("Según el FBI de Chicago, en dos mil veinticinco el Outfit sigue activo: menos violento, con apuestas ilegales y fraude. Para el investigador John Binder, es una versión muy disminuida.")
b("La ametralladora de Capone se volvió fichas de casino y préstamos de pensiones. Y varias veces, lo que tumbó a sus jefes fue un papel con números: un libro de cuentas, una declaración de impuestos, unos cuadernos.", ideia=True)
b("Y tú, ¿qué crees que derriba antes a una mafia: una bala o un cuaderno? Déjalo en los comentarios. Y cómo nació la mafia en Sicilia, en nuestro expediente de la Cosa Nostra.")

# ───────────────────────── STORYBOARD ─────────────────────────
SEM = ", no lettering anywhere, every sign blank"
NOFLAG = ", no flags"
FAR = ", seen from far away, no bodies, no blood"
ILEG = "the writing only as faint completely illegible blurred lines, no readable letters or numbers"
NOWARM = ", no warm amber glow"

SB = [
]

THUMBS = [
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
