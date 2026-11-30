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
            "donde está la cocaína, en América Latina. Contada en 13 expedientes, empezando por el 'empresario brasileño' que se fugó "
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
b("Pero antes de la cocaína, el dinero llegó por otro delito. Y una de sus víctimas estuvo encadenada en la montaña.", ideia=True)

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
b("En julio, en un centro comercial de Bogotá, detienen a un hombre con documentos venezolanos a nombre de Silvano Martino. Es Roberto Pannunzi, romano de madre calabresa. Ya lo habían detenido en Medellín en mil novecientos noventa y cuatro, y en dos mil diez se había escapado de una clínica en Italia.")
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
b("Francisco Capeletto, brasileño. Silvano Martino, venezolano. Un italiano con un restaurante de quesos en Bogotá. Mientras la Cosa Nostra peleaba con el Estado en Sicilia, la 'Ndrangheta mandó a sus hombres a vivir donde nace la cocaína. Con otro nombre en la puerta.", ideia=True)
b("Y tú, ¿habías oído hablar de la 'Ndrangheta en tu país? Déjalo en los comentarios.")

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
