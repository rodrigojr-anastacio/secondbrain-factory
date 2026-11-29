# Roteiro do 008 (Em Relevo, temporada Super El Niño, E1): o Pacífico passou 1997 e 2015 — o que isso já faz com o Brasil.
# Fonte única do texto -> shared/blocos.json, SCRIPT.md, ROTEIRO.md. Base: EMBALAGEM.md + CRIVO.md (aprovado r3, 28/11/2026),
# ANGULO.md (as três réguas medidas por nós + a régua relativa + o que o satélite de chuva já mediu no Brasil) e pesquisa/FATOS.md.
# Formato igual ao 006/007: id, cap (aba), marcha (1 = hook mais rápido), fala (limpa, por extenso), fala_tts (tags v3 + extenso),
# tela (algarismos; "|" separa os cartões da legenda), fonte (IDs de pesquisa/FATOS.md), ideia (abre ideia nova).
# Promessa: medido no dado bruto do satélite, o Pacífico de 2026 passou 1997 e 2015 no termômetro, a mancha quente já é maior
# que o Brasil e encostou na América do Sul — e o mapa mostra o que isso já fez com a chuva do Brasil e o que pode fazer até fevereiro.
# Pagamentos (obrigações do EMBALAGEM): frase-âncora b01–b02 (< 0:20); tamanho + "encostou" b03 (< 0:45); Paraná 176% / Amazonas 62% b04
# (< 0:45, foto de Pitanga); loop adiado b05 (contorno de 2015, pago no b40); termômetro do Pacífico + curvas no cap. 1 (< 2:00);
# virada RONI no cap. 4 (~40%); RS 78% no cap. 5; probabilidades com fonte no cap. 6; título fechado só na RESPOSTA (> 80%).
# Fora (consenso da manada, ANGULO.md): origem do nome/pescadores, "piscina", "gangorra", "partindo o Brasil", 1877, 1983, botos de 2023,
# Indonésia, furacões, "super não é oficial" (é o E8), Norte × Sul como hook. Mecanismo em 2 blocos + card para o 002 (publicado).
# Sem "morte" no título; sem próximo vídeo; CTA puxa o 002 (FeSLzHvlkbo, publicado).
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
    s = s.replace("km²", "quilômetros quadrados").replace(" km", " quilômetros").replace(" mm", " milímetros")
    s = s.replace("°C", " graus").replace("NOAA", "NOA").replace("NASA", "NÁSA").replace("SMS", "ésse-ême-ésse").replace("CEP", "cép")
    s = s.replace("INMET", "INMÉT")
    return re.sub(r"\d+", lambda m: ext(int(m.group(0))), s)

def b(cap, texto, fonte="", ideia=False, tts_extra=None):
    """texto: com algarismos e tags [serious]/[curious]; frases separadas por '\\n' viram cartões da legenda."""
    texto = texto.strip()
    linhas = [l.strip() for l in texto.split("\n") if l.strip()]
    tela = " | ".join(TAG.sub("", l) for l in linhas)
    tts = extenso(" ".join(linhas)) if tts_extra is None else tts_extra
    B.append({"id": f"b{len(B)+1:02d}", "cap": cap, "marcha": 1 if len(B) < 5 else 2,
              "fala": TAG.sub("", tts).strip(), "fala_tts": tts, "tela": tela, "fonte": fonte, "ideia": ideia})

C1 = "1 · O TERMÔMETRO DO PACÍFICO"
C2 = "2 · DO TAMANHO DE QUANTOS BRASIS"
C3 = "3 · ENCOSTOU"
C4 = "4 · A OUTRA RÉGUA"
C5 = "5 · O QUE JÁ CHEGOU AO BRASIL"
C6 = "6 · ATÉ FEVEREIRO"
R = "A RESPOSTA"

# ---------------- HOOK (r2, crivo de ângulo r1: abre no chão do Brasil, não no "Pacífico recorde + maior que o Brasil" do Cosmos Brutal) ----------------
b("PITANGA (PR) · 5 NOV 2026",
  "[serious] Pitanga, Paraná, 5 de novembro. A água cobre o viveiro do governo.\nNo estado, o satélite da NASA mediu 176% da chuva normal.",
  "A1, P13 (paga T3/Thumb C)", ideia=True)
b("PACÍFICO EQUATORIAL · 27 NOV 2026",
  "A 10 mil km dali, o Pacífico estava 3,5 °C acima do normal.\nOs três maiores El Niños desde 1981, quando o satélite começou a medir, nunca chegaram a isso.",
  "P1, F12 (frase-âncora)")
b("O MAPA",
  "Nem 1982. Nem 1997. Nem 2015.\nNa média do dia, pelo termômetro tradicional da NOAA.",
  "P1, F2")
b("O MAPA",
  "[curious] O Pacífico passou 1997 e 2015.\nO que isso já faz com o Brasil, e o que ainda pode fazer até fevereiro?\nA resposta está no mapa.\nE, no fim, eu ponho a mancha de 2015 em cima da de 2026, para você ver a diferença.",
  "pergunta do T1 + loop adiado (pago no b39)", ideia=True)
b("O MAPA",
  "A primeira medida é o tamanho.\nNo dia 27, a água pelo menos 3 graus acima do normal cobria 14,3 milhões de km².\nO Brasil inteiro tem 8,5.",
  "P3, F16 (paga T2/Thumb B, logo depois da pergunta)")

# ---------------- 1 · O TERMÔMETRO DO PACÍFICO (assinatura da temporada; curvas < 2:00) ----------------
b(C1,
  "Este é o termômetro do Pacífico.\nUma faixa do oceano sobre a linha do Equador, a meio caminho entre a Austrália e a América do Sul, onde a NOAA tira a média da água todo dia.\nO limite do El Niño é baixo: meio grau.",
  "P1, F7", ideia=True)
b(C1,
  "Agora ponha as curvas lado a lado, de 1º de outubro ao fim de novembro.\n1982. 1997. E 2015, o mais alto dos três: 3,3 graus.",
  "P1")
b(C1,
  "A linha de 2026 começa outubro já acima do pico de 2015 e não desce mais.\nEm 56 dos 58 dias, ficou por cima.\nNo dia 23 de novembro, chegou a 3,7.",
  "P1 (contagem própria: 56 de 58 dias > 3,29)")
b(C1,
  "E não é só a conta do dia.\nNo boletim semanal oficial da NOAA, a semana de 18 de novembro marcou 3,3.\nO pico semanal de 2015 foi 3; o de 1997, 2,3.",
  "F2")
b(C1,
  "Então é o maior El Niño já medido?\nEssa é só uma das réguas.\nE a segunda, o tamanho, a gente já viu que é maior que o Brasil. Mas maior quanto que os outros?",
  "transição (abre o cap. 2 na mesma frase)")

# ---------------- 2 · DO TAMANHO DE QUANTOS BRASIS (sem repetir o 14,3 do hook) ----------------
b(C2,
  "Olhe a mancha de cima, no dia 27 de novembro, com o Brasil na mesma escala.\nPintamos só a água 3 graus acima do normal: o país inteiro cabe dentro, e ainda sobra área.",
  "P3, F16", ideia=True)
b(C2,
  "Agora baixe a régua para 2 graus acima do normal e compare dias iguais.\nEm 2026, são quase 23 milhões de km².\nNo mesmo dia de 2015, eram 11. No mesmo dia de 1997, também 11.\nO dobro.",
  "P3")
b(C2,
  "Quanto maior a área de mar quente, mais ar quente e úmido sobe, e mais longe o efeito chega.\nE, em 2026, a mancha chegou a um lugar que pesa muito para quem mora no Brasil.",
  "transição; mecanismo geral (F9, CPC)")

# ---------------- 3 · ENCOSTOU (o lugar + mecanismo ≤ 75 s amarrado à costa do Peru) ----------------
b(C3,
  "A ponta leste da mancha está colada na costa do Peru e do Equador, no pé dos Andes.\nAli, no dia 27, a água estava 6,5 graus acima do normal.",
  "P4", ideia=True)
b(C3,
  "No boletim da NOAA, essa faixa da costa marcou 5,7 na semana de 18 de novembro.\nNo El Niño de 1997, o pico semanal ali foi 4. No de 2015, 2,7.\nO Peru está em alerta de El Niño costeiro, com magnitude que o governo chama de extraordinária, até fevereiro.",
  "F5, F6")
b(C3,
  "E por que o lugar importa para você?\nOnde o mar esquenta, o ar sobe e forma nuvem de chuva.\nCom a água quente encostada na América do Sul, a chuva que costuma ficar do outro lado do Pacífico se aproxima do continente.",
  "mecanismo (fato obrigatório do tema, palavras nossas; detalhe no 002)", ideia=True)
b(C3,
  "E todo ar que sobe precisa descer em outro lugar.\nNum El Niño, um desses lugares é a Amazônia: com o ar descendo, a nuvem não se forma.\nJá sobre o Sul, o desenho se inverte. O passo a passo está no vídeo do El Niño aqui do canal, no card.",
  "mecanismo (fato obrigatório do tema; INMET F14 para o padrão Sul/Norte) + callback ao 002 (FeSLzHvlkbo, publicado)")
b(C3,
  "E, se você gosta de ver o clima medido no mapa, se inscreve no Em Relevo.\nPorque agora a conta muda: no vídeo do El Niño, a gente mostrou que a NOAA trocou de termômetro. Veja o que esse termômetro diz hoje.",
  "CTA ponte (~4:00) + callback ao 002 + abre o cap. 4")

# ---------------- 4 · A OUTRA RÉGUA (virada honesta, ~40%) ----------------
b(C4,
  "[serious] Desde fevereiro de 2026, a NOAA classifica o El Niño por um índice relativo.\nEle desconta o quanto o oceano tropical inteiro está mais quente que o normal.",
  "F7", ideia=True)
b(C4,
  "O motivo: hoje o mar todo está mais quente do que em 1982 ou 1997.\nUm pedaço quente se destaca menos dos vizinhos, e a régua antiga inflava os El Niños recentes.",
  "F7 (definição NWS PNS 26-05)")
b(C4,
  "Nessa régua, a média de agosto a outubro de 2026 ficou em 1,97.\nO pico de 2015 foi 2,25. O de 1997, 2,28. O de 1982, 2,40.\nPela régua oficial, 2026 ainda está atrás dos três.",
  "F7")
b(C4,
  "Só que é uma média de três meses, e o pico ainda está por vir.\nA NOAA calcula cerca de 60% de chance de esse índice passar de 2,5 entre outubro e janeiro, o que seria o maior desde 1950.\nÉ uma chance, não uma certeza.",
  "F9")
b(C4,
  "E a agência de meteorologia da Austrália diz o mesmo de outro jeito: pela medida relativa, o evento ainda não passou o mês mais quente de 1982 e 1983.\nMas o Brasil não sente a régua.\nSente a chuva. E a chuva, a NASA mede do espaço.",
  "F10; transição para o cap. 5")

# ---------------- 5 · O QUE JÁ CHEGOU AO BRASIL (região por região; RS 78%) ----------------
b(C5,
  "O satélite de chuva da NASA mede, a cada meia hora, quanto chove em cada pedaço do Brasil.\nSomamos de 1º de outubro a 25 de novembro e comparamos com a média de 2001 a 2020.",
  "P13", ideia=True)
b(C5,
  "Volte a Pitanga, onde o vídeo começou.\nO Paraná inteiro recebeu, em média, 590 mm. O normal seria 323.\n176% do normal.",
  "P13", ideia=True)
b(C5,
  "No centro-sul do estado, um ponto do mapa passou de 868 mm.\nQuase um metro de água em oito semanas, a poucas dezenas de quilômetros do viveiro.",
  "P13 (máx. em −24,75/−52,55; Pitanga ~−24,76/−51,76)")
b(C5,
  "Se você mora no Paraná ou no oeste de Santa Catarina, isso não é previsão.\nÉ o que já caiu.\nE o solo encharcado sobe a chance de enxurrada a cada temporal novo.",
  "P13; risco geral (Defesa Civil)")
b(C5,
  "Agora suba o mapa até o Amazonas.\nLá, o satélite mediu 211 mm, onde o normal seria 337.\n62%: faltaram quase 4 de cada 10 litros de chuva.",
  "P13", ideia=True)
b(C5,
  "É o outro lado da mancha encostada: sobre a floresta, o céu fica mais limpo do que deveria.\nFaltou chuva justamente onde o ar está descendo.",
  "P13; mecanismo do b17")
b(C5,
  "[curious] E o Rio Grande do Sul?\nDepois de 2023 e 2024, muita gente esperava o estado debaixo d'água de novo.\nO satélite mediu o contrário: 268 mm, contra 318 do normal.\n78%. Abaixo da média.",
  "P13", ideia=True)
b(C5,
  "Isso não desmente o El Niño. Ele muda as chances, não dá ordens.\nAté aqui, o mapa mostra o volume grande mais ao norte, sobre o Paraná; o porquê de cada temporal ainda vai ser estudado.\nE, para os próximos meses, o INMET coloca o Sul com mais chance de chuva acima do normal.",
  "P13, F14")
b(C5,
  "No mapa do país inteiro, o desenho fica claro: azul do Paraná até Minas, laranja no Norte.\nA média do Brasil quase empata com o normal; o mapa mostra onde sobrou e onde faltou.",
  "P13 (anomalia IMERG Brasil, temporada-el-nino)")

# ---------------- 6 · ATÉ FEVEREIRO (probabilidades com fonte e data) ----------------
b(C6,
  "E daqui para frente?\nNo boletim de 12 de novembro, a NOAA diz que o El Niño ainda deve se fortalecer, antes de começar a enfraquecer no início de 2027.\nA chance de continuar forte ou muito forte até março passa de 79%.",
  "F9", ideia=True)
b(C6,
  "A Austrália espera o pico em dezembro ou janeiro.\nE o INMET, no painel de 29 de outubro, pintou o trimestre até janeiro assim: Sul e pedaços do Sudeste e do Centro-Oeste puxando para o azul.\nA maior parte do Norte e áreas do Nordeste, para o laranja.",
  "F10, F14")
b(C6,
  "Com temperatura acima do normal em quase todo o país.\nÉ probabilidade: aumenta a chance, não marca dia nem cidade.",
  "F14")
b(C6,
  "E o efeito não acaba no pico.\nNo último gigante, o de 2015, a seca na Amazônia bateu recorde e entrou por 2016, segundo um estudo publicado na revista Scientific Reports.\nO Pacífico esfria primeiro; o chão do Brasil demora mais.",
  "H1 (Jiménez-Muñoz et al. 2016, Sci Rep 6:33130)")

# ---------------- A RESPOSTA (título fechado aqui, > 80%) + pagamento do loop ----------------
b(R,
  "Então, o que o Pacífico de 2026 já faz com o Brasil?\nNa leitura de cada dia, ficou acima de 1997 e de 2015 desde outubro.\nA mancha de 2 graus tem o dobro da área. E a ponta dela está colada no Peru.",
  "P1, P3, P4 (fecha o T1)", ideia=True)
b(R,
  "Na régua relativa, ainda não passou ninguém, e pode passar até janeiro.\nMas a chuva já respondeu: Paraná com 176%, Amazonas com 62%.\nE o Rio Grande do Sul, por enquanto, fora do roteiro.",
  "F7, F9, P13")
b(R,
  "E aqui está o que eu prometi.\nA mancha de 2 graus de 27 de novembro de 2026.\nPor cima, o contorno da mesma mancha, no mesmo dia, em 2015.\nCabe duas vezes.",
  "P3 (paga o loop do b04)")
b(R,
  "No Paraná e em Santa Catarina, com o chão encharcado, o alerta da Defesa Civil no celular vale ouro: é só mandar o CEP por SMS para 40199.\nNo Amazonas, vale acompanhar o nível dos rios.\nE manda este vídeo para quem mora lá.",
  "fecho útil (SMS 40199, Defesa Civil)",
  tts_extra="No Paraná e em Santa Catarina, com o chão encharcado, o alerta da Defesa Civil no celular vale ouro: é só mandar o cép por ésse-ême-ésse para quarenta mil cento e noventa e nove. No Amazonas, vale acompanhar o nível dos rios. E manda este vídeo para quem mora lá.")
b(R,
  "Se você quer entender o caminho do Pacífico até a sua chuva, o nosso vídeo do El Niño está aqui no canal.\nE se inscreve no Em Relevo, para entender o clima do Brasil no mapa.",
  "CTA: puxa sessão para FeSLzHvlkbo (002, publicado); sem gancho de próximo vídeo")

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
    top = ["# ROTEIRO · Em Relevo 008 · Super El Niño: o Pacífico passou 1997 e 2015",
           "",
           "Promessa: medido no dado bruto do satélite, o Pacífico de 2026 passou 1997 e 2015 no termômetro, a mancha de mar quente já é maior que o Brasil e encostou na América do Sul — e o mapa mostra o que isso já fez com a chuva do Brasil e o que pode fazer até fevereiro.",
           "Títulos: T1 \"O Pacífico passou 1997 e 2015: o que o Super El Niño já faz com o Brasil\" / T2 \"A mancha de mar quente do Super El Niño que já é maior que o Brasil\" / T3 \"Super El Niño: do Pacífico ao Paraná, o que já mudou na chuva\"",
           f"Gerado por `shared/roteiro.py` · {len(B)} blocos · {n} palavras · {ch} caracteres no TTS · ~{int(t//60)}:{int(t%60):02d} estimados (hook a ~198 pal/min, corpo ~173).",
           "", "| bloco | tempo est. | aba | texto (tela) | fonte |", "|---|---|---|---|---|"]
    for x, tt in linhas:
        top.append(f'| {x["id"]} | {int(tt//60)}:{int(tt%60):02d} | {x["cap"]} | {x["tela"]} | {x["fonte"]} |')
    (pasta.parent / "SCRIPT.md").write_text("\n".join(top) + "\n")
    (pasta.parent / "ROTEIRO.md").write_text("\n".join(top) + "\n")
