# Roteiro do 012 (Em Relevo, avulso experimental pedido pelo Rodrigo): E se Itaipu se rompesse? (HIPÓTESE)
# Fonte única do texto -> shared/blocos.json, SCRIPT.md, ROTEIRO.md, SOURCES.md. Base: EMBALAGEM.md + CRIVO.md (r3: pares A e C aprovados,
# 19/12/2026), ANGULO.md ("seguir a água no mapa até o fim do cânion", régua da água real como espinha) e pesquisa/FATOS.md
# (F = fonte publicada; P = cálculo nosso). Formato igual ao 008–011: id, cap, marcha (1 = trailer/hook mais rápido), fala (limpa, por
# extenso), fala_tts (tags + extenso), tela (algarismos; "|" separa cartões), fonte (IDs de FATOS.md), ideia, flash (trailer -> bloco do corpo).
# EXCEÇÃO DESTE EPISÓDIO (BRIEF): TRAILER narrado de 40–50 s com 5–7 flashes tirados do próprio corpo (escrito depois do corpo); hipótese
# dita em ≤ 10 s; sem apresentação nem CTA no trailer; volta com "Vamos do começo." e o corpo não repete a abertura literal.
# Obrigações (EMBALAGEM): flashes "cânion de mais de cem metros", "Foz: 338 hectares a mais; Ciudad del Este, 469", "é ali que o cânion
# acaba"; pergunta do T3 até ~1:20 + "a resposta está no mapa"; hectares por cidade até ~4:30; cânion medido até ~6:00 (Thumb C: "+100 m"
# = profundidade); fim do cânion até ~7:30; "10 mil anos" = "uma vez a cada dez mil anos, em média" na 1ª vez; modo de ruptura como o estudo.
# Segurança: sem tempo de chegada, sem mancha inventada, sem apontar ponto fraco (o modo de ruptura é dito como ESCOLHA do cenário do
# estudo), sem detalhe operacional; nada de "risco iminente".
# Fora (consenso da manada): boato como abertura, fórmula de 1892, blocos, piscinas, prédio de N andares, St. Francis, Kakhovka, tempos e
# alturas na Ponte da Amizade, remanso no Iguaçu, "a 400 km", "calha", "o vale segura", "fique tranquilo", "não perco o sono".
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from normaliza_pt import ext

B = []
TAG = re.compile(r"\[[a-z ]+\]\s*")

def extenso(s):
    s = s.replace("40199", "quatro, zero, um, nove, nove").replace("24ª", "vigésima quarta")
    s = s.replace("SMS", "ésse-ême-ésse").replace("CEP", "cép").replace("UFPR", "u-éfe-pê-érre")
    s = re.sub(r"(\d{1,3})\.(\d{3})\b", lambda m: m.group(1) + m.group(2), s)
    s = re.sub(r"(\d+),(\d+)\s*%", lambda m: ext(int(m.group(1))) + " vírgula " + ext(int(m.group(2))) + " por cento", s)
    s = re.sub(r"(\d+)\s*%", lambda m: m.group(1) + " por cento", s)
    s = re.sub(r"(\d+),(\d+)", lambda m: ext(int(m.group(1))) + " vírgula " + ext(int(m.group(2))), s)
    s = s.replace(" m³/s", " metros cúbicos por segundo").replace(" m³", " metros cúbicos").replace("km²", "quilômetros quadrados")
    s = re.sub(r"(\d) km\b", r"\1 quilômetros", s); s = re.sub(r"(\d) m\b", r"\1 metros", s)
    return re.sub(r"\d+", lambda m: ext(int(m.group(0))), s)

def b(cap, texto, fonte="", ideia=False, tts_extra=None, chave=None, flash=None, marcha=2):
    texto = texto.strip()
    linhas = [l.strip() for l in texto.split("\n") if l.strip()]
    tela = " | ".join(TAG.sub("", l) for l in linhas)
    tts = extenso(" ".join(linhas)) if tts_extra is None else tts_extra
    B.append({"id": None, "chave": chave, "cap": cap, "marcha": marcha, "fala": TAG.sub("", tts).strip(), "fala_tts": tts,
              "tela": tela, "fonte": fonte, "ideia": ideia, "flash": flash})

TR = "TRAILER"
H = "ITAIPU · 15 JUN 1983"
P = "A PERGUNTA"
C1 = "1 · O LAGO"
C2 = "2 · A RÉGUA DA ÁGUA"
C3 = "3 · A CONTA DO ESTUDO"
C4 = "4 · O CÂNION"
C5 = "5 · ONDE O CÂNION ACABA"
C6 = "6 · QUEM VIGIA"
R = "A RESPOSTA"

# ======================= TRAILER (escrito DEPOIS do corpo; cada flash = trecho de um bloco do corpo) =======================
b(TR, "[serious] Isto não aconteceu. Não há nenhum alerta. É uma hipótese:\ne se a barragem de Itaipu se rompesse?",
  "BRIEF (hipótese em ≤ 10 s); F9, F13 (sem alerta oficial)", ideia=True, flash="enquadramento (sem bloco: só a hipótese)", marcha=1)
b(TR, "Um lago de 29 bilhões de m³.\nUm mês inteiro de rio, parado.",
  "F3, P1", flash="lago-mes", marcha=1)
b(TR, "A única conta pública desse rompimento começa numa cheia de verdade.",
  "F8, F5", flash="estudo-1983", marcha=1)
b(TR, "[serious] Um pico de 221.149 m³/s.\nCinco vezes e meia a maior água já medida ali.",
  "F8, P3", flash="regua-pico", marcha=1)
b(TR, "Foz do Iguaçu: 338 hectares a mais debaixo d'água.\nCiudad del Este: 469.",
  "F8 (obrigação EMBALAGEM)", flash="cidades-foz", marcha=1)
b(TR, "Um cânion de mais de cem metros de fundo.",
  "P2 (obrigação EMBALAGEM; Thumb C '+100 m')", flash="canion-corte", marcha=1)
b(TR, "E uns 340 quilômetros rio abaixo, é ali que o cânion acaba.",
  "P2, F10 (obrigação EMBALAGEM)", flash="fim-canion", marcha=1)
b(TR, "[curious] Depois disso, ninguém fez a conta.\nVamos do começo.",
  "F8 (modelo para antes de Yacyretá); transição de volta (corte de câmera + whoosh)", flash="ninguem-calculou", marcha=1)

# ======================= CORPO =======================
# ---- hook do corpo: lugar + data + número (nenhum vídeo da manada abre em 1983) ----
b(H, "[serious] Rio Paraná, fronteira do Brasil com o Paraguai, 15 de junho de 1983. O lago de Itaipu tinha oito meses.\nNesse dia, o rio trouxe 39.790 m³ de água por segundo. A maior vazão de um dia em toda a série da própria Itaipu.",
  "F5 (máx. diária 15/06/1983, série 1983–2019), F12 (lago formado 13–27/10/1982) — foto real de arquivo da obra/lago se houver licença; senão satélite + gráfico", ideia=True, marcha=1)
b(H, "E é dessa cheia de verdade que nasce a única conta pública de um rompimento de Itaipu: um estudo da Universidade Federal do Paraná, de 2024.",
  "F8", chave="estudo-1983", marcha=1)
b(P, "[curious] Então, se Itaipu se rompesse, para onde iria toda essa água?\nSe você mora em Foz, em Ciudad del Este ou em Puerto Iguazú, essa pergunta é sobre a sua cidade.",
  "pergunta do T3 (< ~1:20 com o trailer) + 'você'", marcha=1)
b(P, "Não há nenhum risco anunciado. Isto é uma hipótese, feita só com números publicados.\nA resposta está no mapa. E, no fim, eu mostro o trecho do rio que ninguém calculou.",
  "F9, F13; loop adiado (pago em A RESPOSTA)")

# ---- 1 · O LAGO ----
b(C1, "[serious] Comece de cima. O lago de Itaipu: 170 quilômetros de comprimento, 1.350 km² de água.\nSão 29 bilhões de m³.",
  "F3", ideia=True)
b(C1, "Para ter a escala certa, a gente mediu o lago com o próprio rio. Na vazão média, 11.263 m³/s, o Paraná levaria uns 30 dias para encher tudo isso.\nO lago é um mês de rio, parado.",
  "P1 (29 × 10⁹ ÷ 11.263 = 29,8 dias); F5 (média 1983–2019)", chave="lago-mes")
b(C1, "Quem segura esse mês de rio são quase oito quilômetros de barragem, em dez trechos: concreto no meio, pedra e terra nas pontas.",
  "F1 (7.919 m), F2 (dez trechos)")
b(C1, "A crista fica a 225 metros acima do nível do mar. No pé da barragem, o rio corre perto dos 100.\nGuarde essa diferença: é ela que diz para onde a água iria.",
  "F1 (crista na cota 225); P2 (espelho d'água ~99 m logo abaixo da barragem, Terrain Tiles)")

# ---- 2 · A RÉGUA DA ÁGUA (vazões reais × vertedouro × projeto) ----
b(C2, "[serious] Antes da hipótese, a régua do que este rio já fez. Num dia comum, passam uns 11 mil m³/s. Em 13 de outubro de 2026, depois de semanas de chuva, o vertedouro soltava 10.700: 17,2% da capacidade.",
  "F5 (11.263); F6a (Itaipu, 13/10/2026)", ideia=True)
b(C2, "Subindo a régua: 39.790 em 1983. No topo, o vertedouro: 62.200 m³/s. E a barragem foi projetada para uma cheia de 72.020.",
  "F5, F4")
b(C2, "Ou seja: a maior água real deste rio passa pelo vertedouro com folga. Para ir além, é preciso imaginar uma cheia que nunca foi medida aqui. Foi o que o estudo fez.",
  "F4, F5 (39.790 < 62.200) — abre o cap. 3 na mesma frase")

# ---- 3 · A CONTA DO ESTUDO (paga T2-material e a obrigação dos hectares por cidade, < ~4:30) ----
b(C3, "[serious] O estudo é de Levis e Palú, da Federal do Paraná, apresentado num congresso de recursos hídricos em 2024.\nEles pegaram o formato da cheia de 1983 e aumentaram até uma cheia de 10 mil anos: uma cheia que acontece, em média, uma vez a cada dez mil anos.",
  "F8 (Levis & Palú, II FluHidros/ABRHidro, ago/2024; hidrograma na forma de 1983)", ideia=True)
b(C3, "Em Itaipu, 51.451 m³/s, 1,3 vez a de 1983. Só isso não rompe a barragem: o vertedouro dá conta. Para a água passar por cima, os autores somaram outra coisa improvável no mesmo dia: seis das 14 comportas sem abrir.\nAí, no modelo, cede o trecho de terra da margem esquerda, do lado do Brasil. Foi o cenário que eles escolheram; outros modos de ruptura não foram avaliados.",
  "F8 (51.451; 'galgamento só com falha de 6 de 14 comportas'); P4 (1,3×); F2 (terra margem esquerda) e ressalva dos autores — modo de ruptura dito como escolha do cenário, não como ponto fraco")
b(C3, "[serious] O pico chega a 221.149 m³/s.\nCinco vezes e meia a cheia de 1983. Três vezes e meia o vertedouro inteiro aberto.",
  "F8; P3 (5,6× / 3,6×)", chave="regua-pico")
b(C3, "Para quem mora na fronteira, o estudo mediu a área urbana alagada em cada cidade. Em Foz do Iguaçu, só a cheia já alagaria 23 hectares. Com o rompimento, 361.\nSão 338 hectares a mais, uns 3,4 km², numa faixa ao longo do rio.",
  "F8 (área urbana, cenário só cheia × cheia + ruptura; Foz 23 → 361; +338) — paga T2 (< ~4:30); sem fração da área urbana (sem fonte segura)", chave="cidades-foz")
b(C3, "Em Ciudad del Este, de 109 para 578: 469 a mais. Em Puerto Iguazú, de 9 para 153.\nSomando as três, o rompimento acrescenta uns 950 hectares de cidade debaixo d'água.",
  "F8 (CDE +469; PI +144); P6 (+950)")
b(C3, "É muito para quem mora nessas ruas, mas não é a cidade inteira. E tempo de chegada eu não vou inventar: aqui entra só o que foi publicado.",
  "F8; regra do BRIEF (sem tempo de chegada)")
b(C3, "Se você gosta de ver o mundo medido no mapa, se inscreve no Em Relevo.\nPorque fica a pergunta: por que tão pouco, perto de 221 mil metros cúbicos por segundo? A resposta está no relevo.",
  "CTA ponte (1 frase) + abre o cap. 4 na mesma frase")

# ---- 4 · O CÂNION (dado nosso; Thumb C '+100 m'; < ~6:00) ----
b(C4, "[serious] Desça a câmera até o rio. Este é o corte do vale logo abaixo da barragem, medido por nós num modelo de relevo de satélite.\nDa borda até a água, 135 metros.",
  "P2 (Terrain Tiles z12; corte 'logo abaixo da barragem' 135 m)", ideia=True, chave="canion-corte")
b(C4, "Na Ponte da Amizade, entre Foz e Ciudad del Este, 133. No Marco das Três Fronteiras, onde o Iguaçu encontra o Paraná, 109.",
  "P2")
b(C4, "Lembra da diferença do começo? A crista a 225 e o rio perto dos 100.\nA água que saísse cairia dentro de um cânion de rocha com mais de cem metros de fundo. As cidades ficam lá em cima, nas bordas.",
  "F1, P2 — paga a Thumb C ('+100 m' = profundidade)")
b(C4, "Por isso as áreas do estudo são faixas: a água que sobe no fundo do cânion alcança as partes baixas, junto ao rio. Os autores escrevem que o vale ali não é rodeado de planícies.",
  "F8 ('não é rodeado de planícies'); P2")
b(C4, "E o cânion continua, com o Paraguai de um lado e a Argentina do outro. Em Eldorado, 156 metros. Em Corpus, 75. Em Candelaria, 60.",
  "P2 (Eldorado 156, Corpus 75, Candelaria 60)")
b(C4, "Nas cinco cidades da tríplice fronteira vivem perto de 825 mil pessoas. Para elas, o relevo é a primeira resposta. Mas um cânion não é infinito.",
  "F14, P5 (~825 mil) — abre o cap. 5 na mesma frase")

# ---- 5 · ONDE O CÂNION ACABA (< ~7:30) ----
b(C5, "[serious] Uns 340 quilômetros rio abaixo da tríplice fronteira, pela quilometragem da hidrovia, ficam Posadas, na Argentina, e Encarnación, no Paraguai.",
  "F10 (km 1927 → km 1585)", ideia=True)
b(C5, "Aqui, o nosso corte mostra outro rio. As bordas ficam só uns 15 metros acima da água. E, subindo 20 metros, o vale passa de nove quilômetros de largura.\nÉ ali que o cânion acaba.",
  "P2 (Posadas–Encarnación: 15 m; > 8,8 km a +20 m) — obrigação EMBALAGEM", chave="fim-canion")
b(C5, "E o estudo para antes disso. O modelo cobre 412 quilômetros de rio e não inclui a represa de Yacyretá, que fica logo abaixo: os autores não tinham os dados dela.\nDali para baixo, não encontramos nenhuma conta pública de um rompimento de Itaipu.",
  "F8 (412 km, sem dados de Yacyretá); FATOS-brutos §5 (estudo até a Argentina: não encontrado)", chave="ninguem-calculou")
b(C5, "Esse é o trecho que ninguém calculou. E o que se sabe dele vem de uma cheia real, sem barragem nenhuma rompida.",
  "paga o loop do b(PERGUNTA) — 1ª parte")
b(C5, "Na cheia de 1982 e 1983, a mesma que passou por Itaipu, os rios se espalharam pelas planícies argentinas: quase 4 milhões de hectares inundados em seis províncias, e cerca de 300 mil pessoas fora de casa.",
  "F11 (CEPAL 2018, citando SRH 1983)")
b(C5, "Repare na escala. No cânion, o estudo fala em centenas de hectares. Na planície, uma cheia natural já passou dos milhões.\nO relevo muda tudo. E é por isso que o que viria depois de Posadas é a maior incerteza desta hipótese.",
  "F8, F11 — incerteza dita em voz alta")

# ---- 6 · QUEM VIGIA (uma camada curta; institucional) ----
b(C6, "[serious] E quem olha para essa barragem? Pelos números que a própria Itaipu publica: perto de 3 mil instrumentos e 5 mil drenos, com leitura programada todo dia, e sete estações sismológicas, desde 1978.",
  "F9", ideia=True)
b(C6, "E um conselho de consultores de fora avalia a estrutura desde 1975. A 24ª avaliação terminou em 27 de novembro de 2026, sem anomalias nos dez trechos.",
  "F9 (Board de Consultores; 24ª avaliação 27/11/2026)")
b(C6, "Mesmo assim, boatos correm. Em 29 de setembro de 2026, uma mensagem falando em risco de rompimento correu nas redes. A Itaipu desmentiu na mesma noite: não existia alerta oficial nenhum.\nE, na cheia de outubro, circulou na Argentina que o Brasil inundava o vizinho de propósito. Também era falso, segundo a checagem do Chequeado: a cheia vinha da chuva.",
  "F13 (29/09/2026); F13b (Chequeado, 14/10/2026: FALSO)")

# ---- A RESPOSTA (título fechado > 75%) + loop pago + fecho útil ----
b(R, "[serious] Então, se Itaipu se rompesse, para onde iria toda essa água?\nPara dentro de um cânion de rocha com mais de cem metros de fundo, que começa no pé da barragem e segue por centenas de quilômetros.",
  "P2 — fecha o T3", ideia=True)
b(R, "No único estudo publicado, numa cheia de 10 mil anos e com quase metade das comportas sem abrir, ela subiria no fundo desse cânion e alcançaria faixas baixas das cidades: 338 hectares a mais em Foz, 469 em Ciudad del Este, 144 em Puerto Iguazú.",
  "F8 — paga T2/T1")
b(R, "E onde o cânion acaba, em Posadas e Encarnación, começa o trecho que ninguém calculou. Lá, a régua que existe é a cheia de 1983, que alagou milhões de hectares sem barragem nenhuma rompida.",
  "P2, F8, F11 — paga o loop (o trecho que ninguém calculou)")
b(R, "O que se sabe: o relevo prende a água perto da fronteira, e o estudo mede o que transborda nas margens.\nO que não se sabe: tempo de chegada, outros modos de ruptura e tudo o que vem depois do cânion.",
  "F8 (ressalvas) — o que se sabe × incertezas")
b(R, "Se você mora no Brasil, cadastre o seu CEP por SMS no 40199 para receber os alertas da Defesa Civil. E, antes de passar adiante qualquer mensagem de rompimento, confira no site da própria Itaipu.\nManda este vídeo para quem mora em Foz, em Ciudad del Este ou em Puerto Iguazú.",
  "S1 (40199); F13 — fecho útil e compartilhável")

# ======================= ids, mapa dos flashes, saídas =======================
for i, x in enumerate(B):
    x["id"] = f"b{i+1:02d}"
chaves = {x["chave"]: x["id"] for x in B if x["chave"]}
for x in B:
    if x["flash"]:
        x["flash_bloco"] = chaves.get(x["flash"], "—")

if __name__ == "__main__":
    pasta = Path(__file__).parent
    json.dump(B, open(pasta / "blocos.json", "w"), ensure_ascii=False, indent=1)
    n = sum(len(re.findall(r"\w+", x["fala"])) for x in B)
    ntr = sum(len(re.findall(r"\w+", x["fala"])) for x in B if x["cap"] == TR)
    ch = sum(len(x["fala_tts"]) for x in B)
    t = 0.4; linhas = []; fim_tr = None
    for x in B:
        w = len(re.findall(r"\w+", x["fala"]))
        r = 3.3 if x["marcha"] == 1 else 2.9      # trailer/hook ~198 pal/min × corpo ~173 (bíblia voz.md)
        linhas.append((x, t))
        t += w / r + (0.9 if x["cap"] == TR else 0.6)
        if x["cap"] == TR: fim_tr = t
    for x, tt in linhas: print(f'{x["id"]} {int(tt//60)}:{tt%60:04.1f} {x["cap"]}')
    print(len(B), "blocos;", n, "palavras (trailer", ntr, ");", ch, "caracteres TTS; total", f"{int(t//60)}:{t%60:04.1f}; trailer até {fim_tr:.0f} s")
    tempo = {x["id"]: tt for x, tt in linhas}
    mm = lambda s: f"{int(s//60)}:{int(s%60):02d}"
    top = ["# ROTEIRO · Em Relevo 012 · E se Itaipu se rompesse? (hipótese) — seguir a água até o fim do cânion", "",
           "Promessa: se Itaipu se rompesse (hipótese, sem risco anunciado), para onde iria a água? No mapa: o cânion de mais de 100 m que a recebe, quanto de Foz, Ciudad del Este e Puerto Iguazú o único estudo público calculou que alagaria (338/469/144 ha a mais), onde o cânion acaba (Posadas–Encarnación) e o trecho do rio que ninguém calculou.",
           "Pares aprovados (crivo r3, 2 de 3): A = T1 \"O cânion que receberia a água se Itaipu rompesse\" + Thumb A (mapa-lugar, vista de cima, ATÉ ONDE?) · C = T3 \"Se a barragem de Itaipu rompesse, para onde iria toda essa água?\" + Thumb C (numero-estatistica, corte 3D, +100 m)",
           f"Gerado por `shared/roteiro.py` · {len(B)} blocos · {n} palavras (trailer {ntr}) · {ch} caracteres no TTS · ~{mm(t)} estimados (trailer/hook ~198 pal/min, corpo ~173); trailer ~0:00–{mm(fim_tr)}.",
           "", "## Trailer: flash → bloco do corpo (a montagem usa os planos reais do bloco; QA confere os timecodes no render)", "",
           "| flash | tempo est. | texto | bloco de origem | tempo est. do bloco |", "|---|---|---|---|---|"]
    for x, tt in linhas:
        if x["cap"] == TR:
            ob = x.get("flash_bloco", "—")
            top.append(f'| {x["id"]} | {mm(tt)} | {x["tela"].replace("|", "/")} | {ob} ({x["flash"]}) | {mm(tempo[ob]) if ob in tempo else "—"} |')
    top += ["", "## Blocos", "", "| bloco | tempo est. | aba | texto (tela) | fonte |", "|---|---|---|---|---|"]
    for x, tt in linhas:
        top.append(f'| {x["id"]} | {mm(tt)} | {x["cap"]} | {x["tela"].replace("|", "/")} | {x["fonte"].replace("|", "/")} |')
    (pasta.parent / "SCRIPT.md").write_text("\n".join(top) + "\n")
    (pasta.parent / "ROTEIRO.md").write_text("\n".join(top) + "\n")
    # SOURCES.md: cada ID de pesquisa/FATOS.md usado, com a fonte e os blocos que o usam
    fatos = {}
    for l in (pasta.parent / "pesquisa" / "FATOS.md").read_text().splitlines():
        m = re.match(r"\| (F\d+[ab]?|P\d+|S\d+) \| (.*)", l)
        if m: fatos[m.group(1)] = m.group(2).rstrip(" |")
    uso = {}
    for x in B:
        for k in sorted(set(re.findall(r"\b(F\d+[ab]?|P\d+|S\d+)\b", x["fonte"]))):
            uso.setdefault(k, []).append(x["id"])
    src = ["# SOURCES · Em Relevo 012 · Itaipu (hipótese)", "",
           "Gerado por `shared/roteiro.py` a partir de `pesquisa/FATOS.md` (F = fonte publicada; P = cálculo nosso; S = serviço). Nenhum vídeo é fonte. Brutos e trechos citados: `pesquisa/FATOS-brutos.md`. Relevo: AWS Terrain Tiles (Terrarium), `dados/perfis_vale.json`.", "",
           "| ID | blocos | fato · fonte (FATOS.md) |", "|---|---|---|"]
    for k in sorted(uso, key=lambda z: (z[0], int(re.sub(r"\D", "", z)), z)):
        src.append(f"| {k} | {', '.join(uso[k])} | {fatos.get(k, '(ver FATOS.md)')} |")
    (pasta.parent / "SOURCES.md").write_text("\n".join(src) + "\n")
