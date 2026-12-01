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
