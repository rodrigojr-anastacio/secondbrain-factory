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
