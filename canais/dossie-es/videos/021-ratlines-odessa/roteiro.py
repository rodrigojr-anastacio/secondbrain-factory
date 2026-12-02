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
b("El Formulario. Roma, después de la guerra. El Comité Internacional de la Cruz Roja entrega documentos de viaje a quienes la guerra dejó sin papeles.", card="ROMA, 1946")
b("El primer modelo es el formulario diez mil cien. Para llenarlo bastan dos testigos. Cuesta cincuenta liras.")
b("El truco, según Steinacher: declararse apátrida, o alemán del Tirol del Sur, con la carta de un sacerdote. Una delegada de la Cruz Roja en Roma lo explicó así: era obispo, ¿cómo íbamos a negar la palabra de un sacerdote?")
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
b("No se conoce una respuesta de Perón. Pero años más tarde, en un libro autobiográfico, Perón llamó a los juicios de Núremberg una infamia.")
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
SB = []
THUMBS = []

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
