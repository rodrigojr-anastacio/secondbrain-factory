# Roteiro do 011 (Em Relevo, temporada Super El Niño, E4): Super El Niño — duas réguas e um mapa de chuva.
# Fonte única do texto -> shared/blocos.json, SCRIPT.md, ROTEIRO.md. Base: EMBALAGEM.md + CRIVO.md (r3: Pares A e C aprovados, 09/12/2026),
# ANGULO.md (duas réguas e um mapa de chuva) e pesquisa/FATOS.md (P = cálculo nosso, F = fonte publicada).
# Formato igual ao 008–010: id, cap (aba), marcha (1 = hook mais rápido), fala (limpa, por extenso), fala_tts (tags + extenso),
# tela (algarismos; "|" separa os cartões da legenda), fonte (IDs de pesquisa/FATOS.md), ideia (abre ideia nova).
# Pagamentos (obrigações do EMBALAGEM): chão do Sul no hook (b01, Sentinel 20/11/2023); frase-âncora literal (b02, < 0:35) + "a própria
# NOAA diz que ainda não" (b03); loop adiado "em que mapa olhar" (b04, pago b36–b37); termômetro do Pacífico (b05); ONI 2,73 "régua
# tradicional da própria NOAA" (b06–b07, < 1:30, T1); o Sul em três primaveras por estado, o Paraná dito em voz alta (cap. 2, < ~3:30,
# T3/Thumb C); a régua (cap. 3, "régua" no nome, 2,15 × 2,40, < ~5:00, T1); o piso (cap. 4, < ~6:15, Thumb A); o boletim lido (cap. 5);
# 2023 mais fraco e mais chuvoso (cap. 6); título fechado só na RESPOSTA (> 75%).
# Fora (consenso da manada): pescador/Natal, alísios, Walker, rotação da Terra, "Brasil em dois", banheira/piscina/rodo/gangorra/cofre/
# tampa/escudo/tabuleiro, "pele do oceano", "não é sentença", "desequilibra", "o pior ainda vem", "mentiram", "a ciência errou",
# "recorde" sem a régua, Rio Negro 2023, Blumenau 1983, RS 2024. Sem "morte"; sem próximo vídeo; sem imagem de TV.
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from normaliza_pt import ext

B = []
TAG = re.compile(r"\[[a-z ]+\]\s*")

def extenso(s):
    s = s.replace("1º", "primeiro")
    s = re.sub(r"\bRONI\b", "Rôni", s); s = re.sub(r"\bONI\b", "Ôni", s)
    s = re.sub(r"(\d{1,3})\.(\d{3})\b", lambda m: m.group(1) + m.group(2), s)
    s = re.sub(r"(\d+),(\d+)\s*°C", lambda m: ext(int(m.group(1))) + " vírgula " + ext(int(m.group(2))) + " graus", s)
    s = re.sub(r"(\d+),(\d+)", lambda m: ext(int(m.group(1))) + " vírgula " + ext(int(m.group(2))), s)
    s = re.sub(r"(\d+)\s*%", lambda m: m.group(1) + " por cento", s)
    s = s.replace("km²", "quilômetros quadrados").replace(" km", " quilômetros").replace(" mm", " milímetros").replace(" cm", " centímetros")
    s = s.replace("°C", " graus").replace("NOAA", "NOA").replace("NASA", "NÁSA").replace("SMS", "ésse-ême-ésse").replace("CEP", "cép")
    s = s.replace("INMET", "INMÉT").replace("INPE", "INPÊ")
    return re.sub(r"\d+", lambda m: ext(int(m.group(0))), s)

def b(cap, texto, fonte="", ideia=False, tts_extra=None):
    """texto: com algarismos e tags [serious]/[curious]; frases separadas por '\\n' viram cartões da legenda."""
    texto = texto.strip()
    linhas = [l.strip() for l in texto.split("\n") if l.strip()]
    tela = " | ".join(TAG.sub("", l) for l in linhas)
    tts = extenso(" ".join(linhas)) if tts_extra is None else tts_extra
    B.append({"id": f"b{len(B)+1:02d}", "cap": cap, "marcha": 1 if len(B) < 5 else 2,
              "fala": TAG.sub("", tts).strip(), "fala_tts": tts, "tela": tela, "fonte": fonte, "ideia": ideia})

C1 = "1 · O TERMÔMETRO ANTIGO"
C2 = "2 · TRÊS PRIMAVERAS NO SUL"
C3 = "3 · A RÉGUA DA NOAA"
C4 = "4 · O PISO DOS TRÓPICOS"
C5 = "5 · SUPER?"
C6 = "6 · O QUE O NÚMERO NÃO DIZ"
R = "A RESPOSTA"

# ---------------- HOOK (chão do Sul; nenhum vídeo da manada abre aqui) ----------------
b("PORTO ALEGRE · 20 NOV 2023",
  "[serious] Porto Alegre, 20 de novembro de 2023. Do satélite europeu, o Jacuí saiu do leito e a água chega à porta da cidade.\nNaquela primavera, o Rio Grande do Sul recebeu quase o dobro da chuva normal de outubro e novembro.",
  "F11 (Copernicus Sentinel-2, 20/11/2023); P5b (RS out+nov 2023 = 194% do normal, IMERG) — foto de chão com gente na etapa 2 (Agência Brasil nov/2023, licença conferida)", ideia=True)
b("RIO GRANDE DO SUL · OUT–NOV 2026",
  "Em 2026, o Pacífico esquentou mais do que em qualquer El Niño medido pela régua tradicional da NOAA. E o Rio Grande do Sul fechou outubro e novembro com menos chuva que o normal.\nEm 2023, com um El Niño mais fraco, tinha recebido quase o dobro do normal.",
  "frase-âncora literal (EMBALAGEM, < 0:35); F1 (ONI 2,73); P5b (RS 81% × 194%) — mapa marrom do RS (Thumb C)")
b("A PERGUNTA",
  "E a própria NOAA diz que este ainda não é o maior.\nSe você ouviu falar em Super El Niño, ouviu duas promessas: o maior da história e a maior chuva no Sul.",
  "F2 (RONI 2,15 < 2,40); F3 — 'você' < 0:30")
b("A PERGUNTA",
  "[curious] Então, é ou não é o maior? Depende da régua. E a NOAA tem duas.\nNo fim, eu mostro em que mapa olhar para saber da chuva da sua cidade neste verão. E não é o do Pacífico.",
  "pergunta do T1 + loop adiado (pago nos b36–b37)")

# ---------------- 1 · O TERMÔMETRO ANTIGO (1ª resposta com número < 1:30 + termômetro do Pacífico) ----------------
b(C1,
  "[serious] A primeira régua é o termômetro do Pacífico. A NOAA, a agência americana de oceano e atmosfera, mede a água de uma caixa do Pacífico no Equador e compara com o normal.\nNo dia 1º de dezembro, ele chegou a 3,80 °C acima do normal, mais do que em qualquer dia de 1982, 1997 ou 2015.",
  "P1 (OISST diário, caixa Niño 3.4: 3,80 em 01/12/2026 (pico), 3,78 em 07/12; picos 2,76/2,58/3,29) — atualizar na etapa 2 com o dado do dia", ideia=True)
b(C1,
  "Para dar o tamanho de um El Niño, a NOAA usa a média de três meses: o índice ONI, a régua tradicional da própria NOAA.\nDe setembro a novembro de 2026, ele deu 2,73. O maior valor desde 1950, quando a série começa.",
  "F1 (ONI SON/2026 = 2,73, maior trimestre da série)")
b(C1,
  "O de 2015 parou em 2,59. O de 1997, em 2,37. O de 1982, em 2,14.\nPor essa régua, a resposta é sim: este é o maior El Niño já medido.",
  "F1 (picos 2,59 NDJ 2015-16, 2,37 NDJ 1997-98, 2,14 DJF 1983) — paga T1 'pelo termômetro antigo é o maior' (< 1:30)")
b(C1,
  "Só que o El Niño é famoso no Brasil por outra coisa: primavera chuvosa no Sul. É nessa estação que o sinal dele na chuva gaúcha costuma ser mais forte.\nEntão, se este é o maior, a chuva deveria ter sido a maior também. Foi?",
  "F10 (Grimm: sinal do El Niño na chuva do Sul mais forte na primavera)")

# ---------------- 2 · TRÊS PRIMAVERAS NO SUL (paga T3/Thumb C) ----------------
b(C2,
  "[serious] Este é o Rio Grande do Sul em outubro e novembro de 2026. A chuva foi medida pelo satélite da NASA e comparada com a média de 20 anos. Cálculo nosso.\nMarrom é chuva abaixo da média. O centro e o sul do estado ficaram marrons. Só a faixa norte passou da média.",
  "P5b (IMERG out+nov 2026, anomalia × climatologia 2001–2020; mapa dados/nasa/imerg-RS-2026-anomalia) — a imagem da Thumb C", ideia=True)
b(C2,
  "Somando o estado inteiro, o Rio Grande do Sul recebeu 81% da chuva normal desses dois meses.\nNa primavera de 2023, tinha recebido 194%. Na de 2015, outro El Niño forte, 156%.",
  "P5b (RS 277/343 mm = 81%; 2023 = 194%; 2015 = 156%) — paga T3 'menos chuva que o normal na primavera'")
b(C2,
  "Se você mora em Santa Catarina, choveu acima do normal, mas bem menos que nas outras duas: 126% agora, contra 223% em 2023 e 148% em 2015.",
  "P5b (SC 126/223/148%)")
b(C2,
  "A exceção é o Paraná. Lá, 2026 foi a mais chuvosa das três primaveras: 172% do normal, acima de 2015 e de 2023.\nO centro da chuva deste ano ficou no centro-sul do Paraná. Em 2023, tinha ficado no Alto Uruguai, na divisa de Santa Catarina com o Rio Grande do Sul.",
  "P5b (PR 172 × 158 × 154%); P5 (máximos: 2026 −24,75/−52,55; 2023 −27,6/−52,8) — o Paraná dito em voz alta")
b(C2,
  "Esse desvio da chuva para o norte já apareceu em dois vídeos nossos desta temporada, o do Paraná alagado e o de São Paulo com o setembro mais chuvoso desde 1943. Os dois estão no card.",
  "P7 (callback 008 1BDzrSF9Xic e 010 jvu9nGBS6P0, publicados; 1 frase + card)")
b(C2,
  "No outro extremo do país, o padrão de seca se repetiu: o Amazonas recebeu 65% da chuva normal desses dois meses. Em 2015, tinha recebido 66%. Quase igual.",
  "P6 (AM 65% × 66% em 2015 × 76% em 2023)")
b(C2,
  "Então o Pacífico mais quente da régua tradicional não deu ao Sul a primavera mais chuvosa. Deu ao Paraná, e deixou o Rio Grande do Sul abaixo do normal.\nE tem um detalhe nessa história: pela régua que a NOAA usa oficialmente desde fevereiro, ele nem é o maior.",
  "P5b, F2 — abre a pergunta seguinte na mesma frase")

# ---------------- 3 · A RÉGUA DA NOAA (paga T1 'pela NOAA, ainda não') ----------------
b(C3,
  "[serious] Em 1º de fevereiro de 2026, a NOAA trocou a régua oficial do El Niño. O nome é RONI, o índice relativo.\nEle olha a mesma caixa do Pacífico, mas desconta quanto o resto da faixa tropical do planeta está mais quente que o normal naquele momento.",
  "F2 (NWS PNS 26-05: RONI oficial desde 01/02/2026; Niño 3.4 − média 20°N–20°S, reescalado)", ideia=True)
b(C3,
  "Com esse desconto, o mesmo El Niño, nos mesmos três meses, cai de 2,73 para 2,15.",
  "F1, F2 (SON/2026: ONI 2,73 → RONI 2,15)")
b(C3,
  "E a ordem muda. O El Niño de 1982 e 1983 chegou a 2,40. O de 1997, a 2,28. O de 2015, a 2,25.\nPela régua oficial, 2026 está em quarto lugar entre os El Niños desde 1950. Por enquanto.",
  "F2 (picos RONI 2,40 DJF 1983, 2,28 NDJ 1997-98, 2,25 NDJ 2015-16; 2026 4º como evento) — paga T1")
b(C3,
  "O serviço de meteorologia da Austrália, que também mede o El Niño descontando o resto dos trópicos, chega ao mesmo lugar: no boletim de 24 de novembro, o evento ainda não tinha passado o pico de 1982 e 1983.",
  "F6 (BoM 24/11/2026: relativo +2,67 semanal; 'has yet to exceed… 1982–83')")
b(C3,
  "Se você gosta de ver o clima medido no mapa, se inscreve no Em Relevo.\nPorque agora vem a peça que explica a diferença entre as duas réguas, e ela está no mar inteiro, não só no Pacífico.",
  "CTA ponte (~4:00)")

# ---------------- 4 · O PISO DOS TRÓPICOS (mecanismo ≤ 75 s; Thumb A) ----------------
b(C4,
  "[serious] Este é o Pacífico no dia 7 de dezembro, medido pela NOAA. Em cima, a temperatura da água comparada com o normal, como ela é: a mancha quente atravessa o oceano.\nEmbaixo, o mesmo dia, descontando o quanto a faixa tropical inteira estava acima do normal. A mancha encolhe e recua para o leste.",
  "P4 (OISST 07/12/2026, anomalia × anomalia − 1,53) — a imagem da Thumb A", ideia=True)
b(C4,
  "Esse desconto a gente chama aqui de piso dos trópicos. É a média de toda a faixa entre 20 graus sul e 20 graus norte, em volta do planeta inteiro. Nós calculamos o piso no pico de cada El Niño.\nEm 1982, ele estava 0,22 °C acima do normal. Em 1997, 0,50. Em 2015, 0,79. Em 2023, 0,94. Agora, 1,53.",
  "P2 (OISST, média 20°S–20°N, peso cos(lat), no dia do pico: 0,22/0,50/0,79/0,94/1,53)")
b(C4,
  "Ou seja: o termômetro antigo mede o El Niño somado ao piso. E o piso nunca esteve tão alto.\nO pico de 2026 é o mais alto, mas boa parte da altura vem do chão, que subiu junto.",
  "P1, P2 — leitura nossa dos dois números")
b(C4,
  "Por que a NOAA mudou? Pesquisadores dos Estados Unidos e da Holanda, em estudos de 2021 e de 2024, mostraram que, com os trópicos inteiros esquentando, o índice antigo passou a misturar El Niño com aquecimento de fundo.\nE a chuva dos trópicos responde ao contraste, ao quanto o Pacífico está mais quente que o resto da faixa tropical. A régua relativa acompanha melhor esse efeito no céu.",
  "F7 (van Oldenborgh et al. 2021, ERL; L'Heureux et al. 2024, J. Climate) — conferir o resumo na etapa 2")
b(C4,
  "Um exemplo de quanto isso muda o rótulo: em 2023, o termômetro antigo chegou a 1,99, quase um El Niño muito forte. Na régua relativa, 1,42. Um El Niño moderado.",
  "F1 (ONI 2023 pico 1,99), F2 (RONI 2023 pico 1,42), F4 (faixas: moderado 1,0–1,5; muito forte ≥ 2,0)")

# ---------------- 5 · SUPER? (o boletim lido: prova, não tese) ----------------
b(C5,
  "[serious] E o super? A gente leu o boletim da NOAA de 12 de novembro, o mais recente antes deste vídeo.\nA palavra super não aparece nele. O boletim fala em El Niño forte a muito forte, com mais de 79% de chance de continuar assim até março.",
  "F3 (ENSO Diagnostic Discussion 12/11/2026: 'strong-to-very strong', '>79%'; 'super' ausente, conferido no HTML)", ideia=True)
b(C5,
  "E define o que seria um evento histórico: passar de 2,5 na régua relativa, acima de todos os El Niños desde 1950.\nA chance disso, para os trimestres que fecham em dezembro e em janeiro, era de cerca de 60%, segundo a NOAA, no boletim de novembro.",
  "F3 ('historic event… +2.5°C or more for a 3-month RONI value… ~60% for OND and NDJ') — probabilidade com fonte e data")
b(C5,
  "Na nossa conta diária, com o mesmo tipo de desconto e sem o ajuste oficial da NOAA, 2026 já passou o El Niño de 1997. Mas ainda não o de 1982 nem o de 2015.\nSuper, então, é apelido. O tamanho oficial é um número, e esse número ainda está subindo.",
  "P3 (Niño 3.4 − trópicos, diário: 2026 2,33 × 1997 2,13; 1982 2,57; 2015 2,50); F3 ('continue to strengthen')")

# ---------------- 6 · O QUE O NÚMERO NÃO DIZ ----------------
b(C6,
  "[serious] Agora volte ao Rio Grande do Sul. Em 2023, o El Niño era mais fraco nas duas réguas: 1,99 no termômetro antigo e 1,42 no oficial.\nE a primavera gaúcha teve quase o dobro da chuva normal. Em 2026, com 2,73 e 2,15, ficou abaixo do normal.",
  "F1, F2, P5b — o contraste medido do título C", ideia=True)
b(C6,
  "Não é erro de ninguém. No mesmo boletim, a NOAA escreve que, mesmo com um El Niño muito forte, os impactos típicos ficam mais prováveis, mas não garantidos.\nE o INMET lembra que a influência do El Niño varia de um episódio para outro.",
  "F3 ('higher, though not guaranteed'); F9 (INMET)")
b(C6,
  "A pesquisadora Alice Grimm, da Universidade Federal do Paraná, mostrou que o sinal do El Niño na chuva do Sul é mais forte na primavera, mas muda de um evento para outro. As três primaveras que medimos mostram isso no mapa.\nEm 2015, o centro da chuva ficou no sul gaúcho. Em 2023, no Alto Uruguai. Em 2026, no centro-sul do Paraná.",
  "F10 (Grimm 2003; Grimm & Tedeschi 2009); P5 (máximos de cada ano)")
b(C6,
  "Se você mora no Sul, essa é a parte que importa: o mesmo tipo de El Niño pode encharcar a sua cidade numa primavera e passar mais ao norte na outra. O tamanho dele não diz onde.",
  "P5, P5b — consequência para 'você'")
b(C6,
  "E o verão? O Painel El Niño do governo federal, no boletim de novembro, prevê para dezembro a fevereiro chuva entre a normal e acima da média em áreas do Sul e no Sudeste, e abaixo da média no Norte.\nÉ previsão de probabilidade para a estação inteira, não para um dia ou uma cidade.",
  "F8 (Painel El Niño nº 6, nov/2026) — probabilidade com fonte e data")

# ---------------- A RESPOSTA (título fechado aqui, > 75%) + pagamento do loop ----------------
b(R,
  "[serious] Então, este é o maior El Niño da história?\nPela régua tradicional da NOAA, sim: 2,73, o maior desde 1950.\nPela régua oficial, que desconta o piso dos trópicos, ainda não: 2,15, contra 2,40 de 1983. E a NOAA dava cerca de 60% de chance de ele virar o maior também nessa régua.",
  "F1, F2, F3 — fecha o T1 (> 75%)", ideia=True)
b(R,
  "As duas respostas são verdadeiras ao mesmo tempo, porque medem coisas diferentes. Uma mede o Pacífico com o piso dos trópicos embaixo. A outra mede só o quanto o Pacífico se destaca desse piso.",
  "P2, F2 — síntese")
b(R,
  "E a chuva da sua cidade não está em nenhuma das duas.\nO tamanho do El Niño é uma pergunta sobre o Pacífico. A chuva da sua cidade se lê no mapa da chuva: o do satélite, o das estações do INMET, mês a mês, e o boletim do Painel El Niño.",
  "P5b, F8, F9 — pagamento do loop do b04 (em que mapa olhar)")
b(R,
  "No Rio Grande do Sul, o El Niño mais fraco de 2023 molhou mais que o maior de 2026. No Paraná, foi o contrário.\nPara o verão, cadastre o seu CEP por SMS no 40199 e receba os alertas da Defesa Civil. E manda este vídeo para quem ouviu que este El Niño ia ser o maior de todos.",
  "P5b; S1 (40199)",
  tts_extra="No Rio Grande do Sul, o El Niño mais fraco de dois mil e vinte e três molhou mais que o maior de dois mil e vinte e seis. No Paraná, foi o contrário. Para o verão, cadastre o seu cép por ésse-ême-ésse no quatro, zero, um, nove, nove e receba os alertas da Defesa Civil. E manda este vídeo para quem ouviu que este El Niño ia ser o maior de todos.")

if __name__ == "__main__":
    pasta = Path(__file__).parent
    json.dump(B, open(pasta / "blocos.json", "w"), ensure_ascii=False, indent=1)
    n = sum(len(re.findall(r"\w+", x["fala"])) for x in B)
    ch = sum(len(x["fala_tts"]) for x in B)
    print(len(B), "blocos;", n, "palavras faladas;", ch, "caracteres para o TTS")
    t = 0.4
    linhas = []
    for x in B:
        w = len(re.findall(r"\w+", x["fala"]))
        r = 3.3 if x["marcha"] == 1 else 2.9      # hook a ~1,36× (~198 pal/min) × corpo ~173 pal/min (bíblia voz.md)
        linhas.append((x, t))
        print(f'{x["id"]} {int(t//60)}:{t%60:04.1f} {w:3d}p {x["cap"]}')
        t += w / r + 0.6
    print(f"total estimado {int(t//60)}:{t%60:04.1f}")
    top = ["# ROTEIRO · Em Relevo 011 · Super El Niño: duas réguas e um mapa de chuva",
           "",
           "Promessa: pela régua tradicional da própria NOAA (ONI) o Super El Niño já é o maior desde 1950 (2,73); pela régua oficial desde fevereiro (RONI) ainda não (2,15 × 2,40 de 1983); e o Rio Grande do Sul, que ouviu falar na maior chuva, ficou abaixo do normal em outubro e novembro (81%, contra 194% em 2023). O vídeo mostra as duas réguas no mapa, por que discordam (o piso dos trópicos) e o que isso muda para a chuva da sua cidade.",
           "Pares aprovados (crivo r3, 2 de 3): A = T1 \"Super El Niño: pelo termômetro antigo é o maior; pela NOAA, ainda não\" + Thumb A (conflito-xvy, QUAL RÉGUA?) · C = T3 \"O maior El Niño do termômetro antigo, e o RS com menos chuva que o normal na primavera\" + Thumb C (mapa-lugar, E A CHEIA?)",
           f"Gerado por `shared/roteiro.py` · {len(B)} blocos · {n} palavras · {ch} caracteres no TTS · ~{int(t//60)}:{int(t%60):02d} estimados (hook a ~198 pal/min, corpo ~173).",
           "", "| bloco | tempo est. | aba | texto (tela) | fonte |", "|---|---|---|---|---|"]
    for x, tt in linhas:
        top.append(f'| {x["id"]} | {int(tt//60)}:{int(tt%60):02d} | {x["cap"]} | {x["tela"]} | {x["fonte"]} |')
    (pasta.parent / "SCRIPT.md").write_text("\n".join(top) + "\n")
    (pasta.parent / "ROTEIRO.md").write_text("\n".join(top) + "\n")
