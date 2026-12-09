# Roteiro do 010 (Em Relevo, temporada Super El Niño, E3): por que o calor do Super El Niño parou antes de São Paulo.
# Fonte única do texto -> shared/blocos.json, SCRIPT.md, ROTEIRO.md. Base: EMBALAGEM.md + CRIVO.md (aprovado r3, 05/12/2026),
# ANGULO.md (a linha do calor) e pesquisa/FATOS.md (P = cálculo nosso, F = fonte publicada).
# Formato igual ao 008/009: id, cap (aba), marcha (1 = hook mais rápido), fala (limpa, por extenso), fala_tts (tags + extenso),
# tela (algarismos; "|" separa os cartões da legenda), fonte (IDs de pesquisa/FATOS.md), ideia (abre ideia nova).
# Promessa: o Super El Niño não esquenta o Sudeste por igual — segura uma faixa de chuva no Centro-Sul; nesta primavera ela parou em cima
# de São Paulo (chuva recorde, máxima abaixo do normal na capital) e o calor ficou do outro lado da linha (GO, DF, TO, MG);
# com 44 verões de série, o verão do El Niño forte tem em média o dobro de dias de calor, com dois finais: 1982/83 chuvoso e 2023/24 seco.
# Pagamentos (obrigações do EMBALAGEM): Brasília/Centro-Oeste no hook (b01, Thumb A); setembro recorde em SP (b02); frase-âncora sem
# "frio" (b03, < 0:45); pergunta do T1 + loop 1983 × 2024 (b04); o que foi cada verão (b05, < 1:00, T3); a linha no mapa com "a capital"
# e o noroeste paulista (b06–b08, < 1:30, T1/Thumb A); termômetro do Pacífico (b09); "faixa de chuva" nomeada (b10, < 2:45, T2/Thumb B);
# bloqueio mais forte no inverno–primavera (b14); 2023 × 2026 (cap. 3); o "dobro" e 1983 × 2024 (cap. 5, < 8:00, T3/Thumb C);
# probabilidade oficial (b33); título fechado só na RESPOSTA (> 80%); loop pago lugar por lugar (b37–b38).
# Fora (consenso da manada, ANGULO.md): lago/botos, RS 2024 como hook, "barreira"/"batem e empacam", "piscina", "ponto de corte",
# "superlativo", "panela"/"estufa"/"fornalha", "mortes por calor", saúde/pets, "o pior ainda vem", "a frente fria não chega" (falso em 2026).
# Mecanismo em 2 blocos + card para o 008 (1BDzrSF9Xic, publicado). Sem "morte"; sem próximo vídeo; sem imagem de TV.
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from normaliza_pt import ext

B = []
TAG = re.compile(r"\[[a-z ]+\]\s*")

def extenso(s):
    s = s.replace("1º", "primeiro")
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

C1 = "1 · A LINHA"
C2 = "2 · A FAIXA DE CHUVA"
C3 = "3 · 2023 × 2026"
C4 = "4 · DE QUE LADO VOCÊ ESTÁ"
C5 = "5 · 44 VERÕES"
C6 = "6 · O VERÃO QUE COMEÇA"
R = "A RESPOSTA"

# ---------------- HOOK (abre no chão do Centro-Oeste e de São Paulo; nenhum vídeo da manada abre aqui) ----------------
b("RONDONÓPOLIS (MT) · 31 AGO 2026",
  "[serious] Rondonópolis, Mato Grosso, 31 de agosto de 2026. O termômetro marca 42,3 °C.\nNo mesmo fim de semana, Brasília tem as duas tardes mais quentes do ano.\nE a primavera nem tinha começado.",
  "F9 (42,3 °C Rondonópolis 31/08, INMET via Climatempo); F9b (Brasília, INMET: 33,0 °C em 30/08 e 33,6 °C em 31/08, as tardes mais quentes do ano até então); foto Agência Brasil 30/08 — Thumb A", ideia=True)
b("SÃO PAULO · SET 2026",
  "Duas semanas depois, em São Paulo, a chuva de 14 dias já tinha passado o recorde de setembro, que era de 1983.\nO mês fechou como o setembro mais chuvoso desde 1943.",
  "F1 (INMET: 253,8 mm em 14 dias > 243,1 mm de set/1983; Climatempo/INMET: mais chuvoso desde 1943); foto Agência Brasil 09/09")
b("O MAPA",
  "Era para o El Niño mais forte em décadas esquentar o Sudeste.\nEm São Paulo, o calor da estação não veio. Ficou do outro lado de uma linha, em Brasília, Goiânia e Palmas.\nSe você mora no Centro-Oeste, sentiu na pele. Se mora em São Paulo, abriu o guarda-chuva.",
  "frase-âncora (EMBALAGEM, sem 'frio'); P1 (CPC) — 'você' < 0:30")
b("O MAPA",
  "[curious] Então por que o calor do Super El Niño parou antes de São Paulo? E de que lado essa linha fica no verão?\nA resposta está no mapa.\nE, no fim, eu mostro para qual verão os números apontam, o de 1983 ou o de 2024, em São Paulo, Goiânia e Cuiabá.",
  "pergunta do T1 + loop adiado (pago nos b37–b38)")
b("O MAPA",
  "Os dois foram verões de El Niño forte, e opostos.\nO de 1983, chuvoso, com menos da metade dos dias de calor de um verão comum. O de 2024, seco, com mais de três vezes.",
  "P4 (ERA5, 7 capitais: 1982/83 = 3,6 dias; 2023/24 = 31,6; normal ≈ 9,5) — paga T3 cedo (< 1:00)")

# ---------------- 1 · A LINHA (1ª resposta com número < 1:30 + termômetro do Pacífico) ----------------
b(C1,
  "[serious] A primeira peça é este mapa: a temperatura máxima medida de setembro a novembro, comparada com o normal.\nDado das estações, da NOAA, calculado por nós. Vermelho é mais quente. Azul, mais fresco.",
  "P1 (NOAA CPC Global Unified Temperature, anomalia Tmax set–nov/2026 × 1991–2020)", ideia=True)
b(C1,
  "Goiânia ficou 1,3 °C acima do normal. Palmas, 2,5.\nNa cidade de São Paulo, a máxima média ficou 0,7 °C abaixo do normal. Em Campo Grande, 1,6 abaixo.",
  "P1 (Goiânia +1,3; Palmas +2,5; BH +0,9; SP capital −0,7; Campo Grande −1,6) — paga T1/Thumb A")
b(C1,
  "Entre os dois lados há uma linha. Ela desce do Mato Grosso, segue a divisa de Mato Grosso do Sul com Goiás e corta o interior paulista.\nO noroeste de São Paulo ficou do lado quente. A capital, do lado fresco. Novembro teve dias quentes lá, a estação inteira, não.",
  "P1 (mapa dados/cpc/tmax-son2026-check.png; nov/2026 SP +0,3); F3 (calor a partir da 2ª semana de nov)")
b(C1,
  "E por trás desse mapa está o termômetro do Pacífico.\nNo dia 3 de dezembro, a faixa do oceano que mede o El Niño estava 3,68 °C acima do normal, segundo a NOAA.\nO El Niño começa com meio grau.",
  "P5 (Niño 3.4 OISST 03/12/2026 = +3,68) — assinatura da temporada")

# ---------------- 2 · A FAIXA DE CHUVA (mecanismo ≤ 75 s; termo do T2 no nome do capítulo) ----------------
b(C2,
  "[serious] A segunda peça é a chuva, medida pelo satélite da NASA de setembro a novembro.\nAzul é chuva acima da média. Repare: é uma faixa de chuva.\nDo Paraná e do Mato Grosso do Sul, ela passa por São Paulo e chega ao sul de Goiás e de Minas.",
  "P3 (GPM IMERG V07, anomalia set–nov/2026 × 2001–2020) — paga T2/Thumb B", ideia=True)
b(C2,
  "Em boa parte dela, choveu de 200 a 600 mm acima do normal. No sudoeste do Paraná, 1.150 mm em três meses.\nAo norte da faixa, a chuva ficou perto da média.",
  "P3 (máx. 1.150 mm em −26,05/−52,65; +200 a +600 mm; seco só N/W de MT)")
b(C2,
  "Por que uma faixa? Com o Pacífico quente, a corrente de vento que passa a uns 12 km de altura fica mais forte sobre o sul do continente.\nEla guia as frentes frias e as deixa lentas no Centro-Sul.\nO desenho que o satélite da NASA mediu é o rastro delas: a chuva se acumulou onde as frentes demoraram a passar, mês após mês.",
  "F7 (Grimm, Barros & Doyle 2000; Kousky et al. 1984: jato subtropical reforçado → frentes semiestacionárias) + P3 (a faixa medida como rastro) — palavras nossas; crivo-ângulo r1: amarrado ao dado")
b(C2,
  "Debaixo da faixa, nuvem e chuva seguram a temperatura. Fora dela, céu aberto e sol, dia após dia.\nComo o Pacífico chegou a esse ponto está no vídeo do Pacífico aqui do canal, no card.",
  "consequência (P1 × P3) + callback ao 008 (1BDzrSF9Xic)")
b(C2,
  "Esse efeito é mais forte no inverno e na primavera. No verão, segundo o INMET, a influência do El Niño no Sudeste varia mais de um episódio para outro.",
  "F5 (INMET), F7 (mais forte no inverno–primavera) — obrigação do EMBALAGEM")

# ---------------- 3 · 2023 × 2026 (revelação em degraus) ----------------
b(C3,
  "[serious] A terceira peça é o mesmo mapa da temperatura, na mesma estação, em 2023, o El Niño anterior.\nSão Paulo ficou 3,3 °C acima do normal. Cuiabá, 4 graus.",
  "P2 (CPC set–nov/2023: SP +3,3; Cuiabá +4,0; Campo Grande +2,3)", ideia=True)
b(C3,
  "Em 13 de novembro de 2023, a capital chegou a 37,7 °C, a segunda maior marca da cidade desde 1943.\nMesmo fenômeno, mesma estação, e 4 graus de diferença nas máximas de São Paulo.",
  "F8 (INMET 37,7 °C em 13/11/2023); P1 × P2 (+3,3 − (−0,7) = 4,0)")
b(C3,
  "A diferença está em onde a faixa de chuva parou.\nNa primavera de 2023, Porto Alegre recebeu o dobro da chuva normal, e São Paulo, a chuva de sempre.\nEm 2026, foi o contrário: São Paulo recebeu o dobro, e Porto Alegre ficou perto do normal.",
  "P4 (ERA5 chuva set–nov: 2023 PoA 199%, SP 106%; 2026 SP 202%, PoA 110%)")
b(C3,
  "De um El Niño para o outro, a faixa andou uns 850 km para o norte.\nEm 2023, Goiânia recebeu metade da chuva normal e teve as máximas 3 graus acima.",
  "P4 (Porto Alegre–São Paulo ≈ 850 km; ERA5 2023 Goiânia 51% / +3,1)")
b(C3,
  "Em 2015, o desenho apareceu de novo: Campo Grande abaixo do normal, Goiânia e Belo Horizonte mais de 3 graus acima.\nTrês El Niños, a mesma linha. Muda só onde ela passa.",
  "P2 (CPC set–nov/2015: Campo Grande −0,9; Goiânia +3,1; BH +3,3)")
b(C3,
  "Se você gosta de ver o clima medido no mapa, se inscreve no Em Relevo.\nPorque agora a gente vai de cidade em cidade, dos dois lados da linha.",
  "CTA ponte (~4:00)")

# ---------------- 4 · DE QUE LADO VOCÊ ESTÁ (região por região) ----------------
b(C4,
  "[serious] Comece por baixo da faixa.\nSão Paulo teve o setembro mais chuvoso desde 1943, o segundo outubro mais chuvoso da série da prefeitura e o terceiro novembro mais chuvoso desde 1961.\nNa soma dos três meses, quase o dobro da chuva normal.",
  "F1 (set), F2 (CGE out 220,3 mm, 2º desde 1995), F3 (INMET nov, 3º desde 1961); P4 (ERA5 202%)", ideia=True)
b(C4,
  "Se você mora em São Paulo, a primavera do El Niño mais forte em décadas foi de guarda-chuva, não de ventilador.\nO Rio ficou parecido: 68% a mais de chuva e a máxima perto do normal.\nMas em novembro o calor apareceu por lá, 1,2 grau acima.",
  "P4 (ERA5 Rio 168%), P1 (CPC Rio −0,2 na estação; nov +1,2)")
b(C4,
  "No meio da faixa, Campo Grande teve a primavera mais fresca entre as capitais que medimos: 1,6 °C abaixo do normal, com 58% a mais de chuva.\nE no começo de dezembro, uma frente fria levou temporais até Mato Grosso e Goiás. No dia 4, a máxima de Campo Grande não passou de 27 graus.",
  "P1 (CPC Campo Grande −1,6), P4 (ERA5 CG 158%, Curitiba 169%), F10 (frente de 03–04/12, CG ≤ 27 °C)")
b(C4,
  "[serious] Agora suba no mapa, para o lado quente.\nGoiânia, 1,3 grau acima nas máximas da primavera. Brasília, 0,7.\nE no fim de setembro, o INMET pôs o Centro-Oeste em alerta vermelho de onda de calor, com previsão de 41 °C em Cuiabá.",
  "P1 (Goiânia +1,3; Brasília +0,7), F9 (alerta vermelho 26–30/09; 41 °C previstos em Cuiabá)", ideia=True)
b(C4,
  "Belo Horizonte mostra o limite da regra.\nA cidade ficou na borda da faixa: recebeu 87% a mais de chuva e, mesmo assim, a máxima da primavera ficou quase 1 grau acima do normal. Em novembro, 2,2 acima.\nNa borda, cabem as duas coisas na mesma estação: temporal numa semana, sol forte na outra.",
  "P4 (ERA5 BH 187%), P1 (CPC BH +0,9; nov +2,2) — exceção dita em voz alta (lição 007)")
b(C4,
  "Mais ao norte, Palmas teve a primavera mais quente entre as capitais que medimos: 2,5 °C acima do normal.\nCuiabá fica quase em cima da linha. Na estação, só 0,3 acima, mas novembro esquentou: 2 graus acima.\nSe você mora em Palmas ou em Cuiabá, está do lado onde o sol manda.",
  "P1 (CPC Palmas +2,5; Cuiabá +0,3; nov +2,0)")
b(C4,
  "[curious] E aí vem a pergunta de quem mora dos dois lados: o verão vai repetir a primavera?",
  "transição (abre o cap. 5 na mesma frase)")

# ---------------- 5 · 44 VERÕES (o dobro; 1983 × 2024; paga T3/Thumb C) ----------------
b(C5,
  "[serious] Para responder, a gente olhou para trás: 44 verões, do de 1982 ao de 2025, em sete capitais, com a reanálise do Copernicus, o serviço europeu de clima.\nContamos os dias de calor fora do comum, com a máxima entre os 10% mais quentes de cada lugar. Num verão comum, são uns 9 ou 10.",
  "P4 (ERA5 via Open-Meteo; Tmax dez–fev ≥ p90 local 1991–2020; normal 9,1–10,0)", ideia=True)
b(C5,
  "Nos quatro verões de El Niño forte da série, a média foi de 18 dias. O dobro.\nEm Cuiabá, 28 e meio. Em Goiânia, quase 20. Em São Paulo, 15.",
  "P4 (média das 7: 18,0 × 8,6; Cuiabá 28,5; Goiânia 19,8; SP 15,2) — paga T3/Thumb C ('2×')")
b(C5,
  "Só que a média esconde dois extremos.\nO verão de 2024 foi o com mais dias de calor da série: 31 e meio, em média, nas sete capitais. Cuiabá teve 57. Campo Grande, 49. São Paulo, 29.\nE choveu pouco. São Paulo teve 77% da chuva normal. Campo Grande, menos da metade.",
  "P4 (2023/24 = 31,6, máximo da série; Cuiabá 57; CG 49; SP 29; chuva SP 77%, CG 46%)")
b(C5,
  "[curious] Agora o de 1983, o verão do El Niño que encheu os rios do Sul do país.\nNo Sudeste e no Centro-Oeste, foi o contrário de uma onda de calor: 3 dias e meio de calor fora do comum, em média. Campo Grande não teve nenhum.\nNas máximas, foi um dos três verões mais frescos da série.",
  "P4 (1982/83 = 3,6 dias; CG 0; anomalia média −0,99 °C = 2º mais fresco dos 44)")
b(C5,
  "Por que justo aquele verão foi tão fresco? Porque a chuva não saiu de cima: em Belo Horizonte, 58% a mais que o normal. Em São Paulo, 29%.\nNa série, o verão de El Niño com chuva teve pouco calor. O seco teve muito.",
  "P4 (chuva DJF 1982/83: BH 158%, Goiânia 150%, SP 129%) — paga o loop menor")
b(C5,
  "E calor forte também aparece sem El Niño.\nO verão de 2014, de seca no Sudeste, teve 36 dias de calor em São Paulo.\nO El Niño muda as chances. Não decide sozinho.",
  "P4 (SP DJF 2014 = 36 dias), F5 (não se atribui um evento só ao El Niño)")

# ---------------- 6 · O VERÃO QUE COMEÇA (probabilidade com fonte) ----------------
b(C6,
  "[serious] E o verão que começa agora?\nA previsão oficial está no Painel El Niño, feito pelo INMET, pelo INPE e por outros órgãos federais.\nEle dá 79% de chance de o El Niño seguir muito forte até fevereiro.",
  "F4 (Painel El Niño nº 6, nov/2026: 79% muito forte, 19% forte)", ideia=True)
b(C6,
  "Para o Sudeste e o Sul, a previsão é de chuva entre a normal e acima da média.\nPara a temperatura, alta chance de ficar acima da média em grande parte do país.\nOu seja: a previsão põe a faixa de chuva de novo sobre o Centro-Sul, com calor acima do normal em volta dela.",
  "F4 (CPTEC/INMET/Funceme dez–fev: chuva normal a acima no Sul/Sudeste; temperatura acima em grande parte do país)")
b(C6,
  "Tem mais uma pista, e ela puxa para o outro lado.\nA pesquisadora Alice Grimm, da Universidade Federal do Paraná, mostrou que, em anos de El Niño, a chuva da primavera no centro-leste do Brasil tende a se inverter em janeiro.\nPrimavera chuvosa costuma virar janeiro mais seco, e vice-versa. É tendência, não regra.",
  "F6 (Grimm 2003, J. Climate 16: inversão primavera → janeiro, retroalimentação solo–atmosfera)")
# ---------------- A RESPOSTA (título fechado aqui, > 80%) + pagamento do loop ----------------
b(R,
  "[serious] Então, por que o calor do Super El Niño parou antes de São Paulo?\nPorque nesta primavera a faixa de chuva parou em cima da cidade. Debaixo dela, nuvem e chuva recorde. Ao norte, sol e máximas acima do normal.\nEm 2023, a mesma faixa ficou no Rio Grande do Sul, e São Paulo teve 3,3 graus a mais.",
  "P1, P3, P2, P4 — síntese pelos números do próprio vídeo", ideia=True)
b(R,
  "E para qual dos dois verões os números apontam?\nPara Cuiabá, o lado de 2024. Nos verões de El Niño forte, a cidade teve três vezes os dias de calor de um verão comum, e ficou fora da faixa de chuva.\nPara Goiânia, também o lado quente: ficou acima do normal nas três primaveras de El Niño forte que medimos.",
  "P4 (Cuiabá 28,5 × 8,4 = 3,4×), P1/P2 (Goiânia +1,3 em 2026, +2,3 em 2023, +3,1 em 2015) — pagamento do loop do b04")
b(R,
  "Para São Paulo, depende da faixa.\nSe ela continuar em cima da cidade, como indica a previsão oficial de chuva, o verão fica mais perto do de 1983, com menos calor que a média dos El Niños.\nSe ela se desfizer em janeiro, como a pesquisa da UFPR mostra que pode acontecer, o lado de 2024 volta ao jogo. É tendência, não certeza.",
  "F4, F6, P4 — pagamento do loop (São Paulo), com probabilidade")
b(R,
  "Para o verão, uma dica de cada lado da linha. Do lado quente, em Cuiabá, Palmas ou Goiânia: água por perto, atividade ao ar livre nas horas mais frescas e atenção aos avisos do INMET.\nDebaixo da faixa, a atenção é com temporal e alagamento: mande o seu CEP por SMS para o 40199 e receba os alertas da Defesa Civil.\nE manda este vídeo para quem mora do outro lado da linha.",
  "fecho útil (INMET; Defesa Civil 40199)",
  tts_extra="Para o verão, uma dica de cada lado da linha. Do lado quente, em Cuiabá, Palmas ou Goiânia: água por perto, atividade ao ar livre nas horas mais frescas e atenção aos avisos do INMÉT. Debaixo da faixa, a atenção é com temporal e alagamento: mande o seu cép por ésse-ême-ésse para o quatro, zero, um, nove, nove e receba os alertas da Defesa Civil. E manda este vídeo para quem mora do outro lado da linha.")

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
    top = ["# ROTEIRO · Em Relevo 010 · Por que o calor do Super El Niño parou antes de São Paulo",
           "",
           "Promessa: o Super El Niño não esquenta o Sudeste por igual — ele segura uma faixa de chuva no Centro-Sul; nesta primavera ela parou em cima de São Paulo (chuva recorde, máxima abaixo do normal na capital) e o calor ficou do outro lado da linha (Goiás, Brasília, Tocantins, Minas); com 44 verões de série, o verão de El Niño forte tem em média o dobro de dias de calor, com dois finais possíveis: 1982/83 chuvoso e fresco, 2023/24 seco e quente.",
           "Títulos: T1 \"Por que o calor do Super El Niño parou antes de São Paulo\" / T2 \"A faixa de chuva que segurou o calor do Super El Niño\" / T3 \"Super El Niño: o verão do Sudeste pode repetir 1983 ou 2024\"",
           f"Gerado por `shared/roteiro.py` · {len(B)} blocos · {n} palavras · {ch} caracteres no TTS · ~{int(t//60)}:{int(t%60):02d} estimados (hook a ~198 pal/min, corpo ~173).",
           "", "| bloco | tempo est. | aba | texto (tela) | fonte |", "|---|---|---|---|---|"]
    for x, tt in linhas:
        top.append(f'| {x["id"]} | {int(tt//60)}:{int(tt%60):02d} | {x["cap"]} | {x["tela"]} | {x["fonte"]} |')
    (pasta.parent / "SCRIPT.md").write_text("\n".join(top) + "\n")
    (pasta.parent / "ROTEIRO.md").write_text("\n".join(top) + "\n")
