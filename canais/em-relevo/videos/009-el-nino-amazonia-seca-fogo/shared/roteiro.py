# Roteiro do 009 (Em Relevo, temporada Super El Niño, E2): o fogo da Amazônia subiu para o norte.
# Fonte única do texto -> shared/blocos.json, SCRIPT.md, ROTEIRO.md. Base: EMBALAGEM.md + CRIVO.md (aprovado r3, 02/12/2026),
# ANGULO.md (o endereço do fogo: a onda que sobe para o norte; Roraima como exemplo-chave) e pesquisa/FATOS.md (P = cálculo nosso, F = fonte).
# Formato igual ao 008: id, cap (aba), marcha (1 = hook mais rápido), fala (limpa, por extenso), fala_tts (tags v3 + extenso),
# tela (algarismos; "|" separa os cartões da legenda), fonte (IDs de pesquisa/FATOS.md), ideia (abre ideia nova).
# Promessa: o Super El Niño não pôs fogo na Amazônia inteira — empurrou a seca e o fogo para o norte (Pará, Amapá e Roraima com recordes
# em out/nov de 2026, MT e RO abaixo da média), e lá, perto e acima do Equador, a estação seca só termina em março.
# Pagamentos (obrigações do EMBALAGEM): rio Branco 12 cm + "pico do fogo ainda nem chegou" + recordes de RR b01 (< 0:25, T2/Thumb B);
# frase-âncora b02 (< 0:25); pergunta do T1 + loop b04; termômetro do Pacífico b06; mapa de novembro + "EM NOVEMBRO?" + recordes b07–b10
# (< 1:30, T1/Thumb A); horizonte até março com probabilidade b11 (< 1:30, T3); calendário normal + antecipação b12–b14 (< 2:30);
# Roraima / o rio / pico do fogo cap. 4 (< 5:30, T2); fev/2024 + jan–mar 2016/2024 cap. 5 (< 7:30, T3/Thumb C); total de 2026 abaixo da
# média b17; raio < 1% b16; título fechado só na RESPOSTA (> 80%); loop pago no b39 (NASA: sul da Amazônia em ago–set/2027).
# Fora (consenso da manada, ANGULO.md): botos/peixes, 45 dias sem navegação, contêineres, Ponta Negra, Tapajós/hidrovia, pescadores/Natal,
# "rios voadores", "esponja", "roda de ar", "piscina", "gangorra", "dominó/cascata", "matemática cruel", "não risca o fósforo",
# "Amazônia pede socorro", RS 2024, Norte × Sul como hook. Mecanismo em 1 bloco + card para o 002 (FeSLzHvlkbo, publicado).
# Sem "morte" no título; sem próximo vídeo; sem imagem de TV.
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
    s = s.replace("INMET", "INMÉT").replace("INPE", "INPÊ").replace("INPA", "INPÁ")
    return re.sub(r"\d+", lambda m: ext(int(m.group(0))), s)

def b(cap, texto, fonte="", ideia=False, tts_extra=None):
    """texto: com algarismos e tags [serious]/[curious]; frases separadas por '\\n' viram cartões da legenda."""
    texto = texto.strip()
    linhas = [l.strip() for l in texto.split("\n") if l.strip()]
    tela = " | ".join(TAG.sub("", l) for l in linhas)
    tts = extenso(" ".join(linhas)) if tts_extra is None else tts_extra
    B.append({"id": f"b{len(B)+1:02d}", "cap": cap, "marcha": 1 if len(B) < 5 else 2,
              "fala": TAG.sub("", tts).strip(), "fala_tts": tts, "tela": tela, "fonte": fonte, "ideia": ideia})

C1 = "1 · O MAPA DE NOVEMBRO"
C2 = "2 · O FOGO QUE MUDA DE ENDEREÇO"
C3 = "3 · PARÁ E AMAPÁ"
C4 = "4 · ACIMA DO EQUADOR"
C5 = "5 · O PICO DO FOGO"
C6 = "6 · A CHUVA QUE FALTA"
R = "A RESPOSTA"

# ---------------- HOOK (abre no chão de Roraima: régua do rio Branco; nenhum vídeo da manada abre aqui) ----------------
b("BOA VISTA (RR) · 26 NOV 2026",
  "[serious] Boa Vista, Roraima, 26 de novembro. A régua do rio Branco marca 12 cm.\nÉ a menor medição da história ali.\nE o pico do fogo em Roraima, de janeiro a março, ainda nem chegou.",
  "F5 (rio Branco 12 cm, Defesa Civil/ANA), F2/F3 + P1 (pico jan–mar) — paga T2/Thumb B", ideia=True)
b("AMAZÔNIA · NOV 2026",
  "No mesmo mês, o satélite contou o maior número de focos de fogo no norte da Amazônia desde 2003.\nPará, Amapá e Roraima bateram recorde.",
  "P2 (12.587 ao norte de 3°S, recorde), P1 (recordes por UF) — frase-âncora")
b("O MAPA",
  "Enquanto isso, no sul da Amazônia, onde o fogo costuma se concentrar, Mato Grosso e Rondônia ficaram muito abaixo da média.\nSe você mora em Santarém, em Macapá ou em Boa Vista, o fogo veio para o seu lado do mapa.\nE o INMET prevê chuva abaixo da média em grande parte do Norte até fevereiro, com 98% de chance de um El Niño forte ou muito forte.",
  "P1 (MT/RO × PA/AP/RR), F6 (INMET 01/12; 98%) — contraste próprio + 'você' + horizonte com probabilidade (paga T3 cedo)")
b("O MAPA",
  "[curious] Então por que o fogo da Amazônia subiu para o norte? E até quando ele pode durar lá?\nA resposta está no mapa.\nE, no fim, eu mostro onde a NASA espera que essa onda chegue em 2027.",
  "pergunta do T1 + loop adiado (pago no b40, F1)")

# ---------------- 1 · O MAPA DE NOVEMBRO (1ª resposta com número < 1:30 + termômetro do Pacífico) ----------------
b(C1,
  "[serious] A primeira peça da resposta é este mapa.\nCada ponto é um foco de calor de novembro, visto pelo satélite de referência do INPE.\nForam 21.638 na Amazônia: o segundo maior novembro desde 2003.",
  "P1", ideia=True)
b(C1,
  "E novembro costuma ser o mês em que o fogo vai embora.\nNa maioria dos anos, ele tem de um quinto a pouco mais da metade do fogo de setembro.\nEm 2026, novembro teve 1,7 vez o fogo de setembro.",
  "P1 (razão nov/set 0,2–0,6 na maioria dos anos; 2026 = 1,72) — paga 'EM NOVEMBRO?'")
b(C1,
  "Agora olhe onde estão os pontos.\nAcima da linha de Manaus, foram 12.587 focos em novembro.\nO maior número desde 2003, quase o dobro da média.",
  "P2 (ao norte de 3°S; média 6.712 → 1,9×)")
b(C1,
  "O Pará teve o outubro com mais fogo da série: 12.457 focos.\nO Amapá, o novembro com mais fogo. Roraima, recorde nos dois meses.\nEm Mato Grosso, outubro teve 497 focos. A média é 2.838.",
  "P1 (PA out recorde; AP nov recorde; RR out/nov recordes; MT/RO 3–7× abaixo)")
b(C1,
  "E por trás desse mapa está o termômetro do Pacífico.\nNo dia 28 de novembro, a faixa do oceano que a NOAA usa para medir o El Niño estava 3,6 °C acima do normal.\nO limite do El Niño é meio grau.",
  "P5 (Niño 3.4 OISST 28/11 = +3,60) — assinatura da temporada")

# ---------------- 2 · O FOGO QUE MUDA DE ENDEREÇO (calendário normal + o que 2026 mudou; mecanismo ≤ 75 s) ----------------
b(C2,
  "[serious] Só que o fogo da Amazônia sobe para o norte todo ano.\nEm setembro, em média, só 7 de cada 100 focos ficam acima da linha de Manaus.\nEm novembro, metade. Em março, metade fica acima do Equador.",
  "P2 (set 6,6%; nov 50%; mar 50,6% ao norte do Equador)", ideia=True)
b(C2,
  "É o calendário da seca.\nNo sul da Amazônia, o tempo seco vai de junho a setembro.\nMais ao norte, a chuva demora mais a voltar. E acima do Equador, a estação seca vai de outubro a março.\nA seca anda para o norte, e o fogo vai atrás.",
  "F2 (sul: jul–set; Roraima: out–mar), F3, F9")
b(C2,
  "Em 2026, essa subida veio diferente.\nEm setembro, 20 de cada 100 focos já estavam acima da linha de Manaus. Três vezes o normal.\nEm novembro, quase o dobro de focos da média.",
  "P2 (set/2026 20,2% × 6,6%; nov 1,9×)")
b(C2,
  "Por quê? Com o Pacífico quente, o ar úmido sobe lá no meio do oceano e volta a descer sobre o norte e o leste da Amazônia.\nAr descendo não vira nuvem.\nO satélite de chuva da NASA mediu: em outubro e novembro, a região Norte recebeu só 58% da chuva normal.\nO passo a passo está no vídeo do El Niño aqui do canal, no card.",
  "mecanismo (fato obrigatório do tema, palavras nossas), P4 (IMERG Norte 58%) + callback ao 002 (FeSLzHvlkbo)")
b(C2,
  "[serious] Um dado da NASA ajuda a ler esses pontos.\nNa Amazônia, raios acendem menos de 1% dos focos.\nO que mudou de lugar foram as condições para o fogo se espalhar.",
  "F1 (raio < 1%)", ideia=True)
b(C2,
  "E tem um número que muda a leitura.\nSomando janeiro a novembro, 2026 tem menos focos que a média na Amazônia: 70 mil, contra 105 mil.\nNão é o ano de mais fogo. É o ano em que o fogo mudou de endereço.",
  "P1 (jan–nov 2026 = 70.285 × média 105.528)")

# ---------------- 3 · PARÁ E AMAPÁ ----------------
b(C3,
  "Se você gosta de ver o clima medido no mapa, se inscreve no Em Relevo.\nPorque agora a gente sobe o mapa, estado por estado.",
  "CTA ponte (~4:00)")
b(C3,
  "[serious] Comece pelo Pará.\nO fogo de outubro e novembro se espalhou ao longo do rio Amazonas, de Santarém até a foz.\nEm novembro, o estado teve 14.582 focos. A média é 8 mil.",
  "F1 (Santarém até a foz), P1 (PA nov 14.582 × 8.116)", ideia=True)
b(C3,
  "O vento levou essa fumaça rio acima, até Manaus.\nNa cidade, agosto teve 95% menos chuva que o normal, e setembro, 60% menos.",
  "F1 (INMET via NASA EO: ago −95%, set −60%); fumaça em Manaus em 1 frase (cena do 002)")
b(C3,
  "No Amazonas, o fogo também passou da média em outubro: 2.271 focos, contra 1.620.\nSe você mora em Manaus, foi essa conta que chegou pela janela.",
  "P1 (AM out 2.271 × 1.620)")
b(C3,
  "E a NASA notou outra coisa.\nMuitas das florestas que queimam agora são as mesmas que queimaram nos El Niños de 2015 e de 2023.\nE, segundo a NASA, parte delas deve queimar com mais força, porque o fogo anterior deixou as árvores chamuscadas.",
  "F1 ('many of the same forests that burned during the El Niño events in 2023 and 2015 are burning again')")
b(C3,
  "Mais acima, o Amapá, cortado pelo Equador.\nNovembro de 2026 foi o mês de novembro com mais fogo da série no estado: 1.951 focos.\nDuas vezes e meia a média.",
  "P1 (AP nov 1.951 × 772; recorde anterior 1.424 em 2015)")
b(C3,
  "[curious] E se você mora em Santarém, em Macapá ou em Boa Vista, a pergunta é a mesma.\nAté quando?",
  "transição (abre o cap. 4 na mesma frase)")

# ---------------- 4 · ACIMA DO EQUADOR (Roraima; termo do T2: o rio / o pico do fogo) ----------------
b(C4,
  "[serious] Para responder, suba mais um pouco no mapa.\nRoraima fica quase todo acima do Equador.\nE acima do Equador, o calendário vira.",
  "F9 (Boa Vista ~2°49'N)", ideia=True)
b(C4,
  "Quando Manaus entra na época de chuva, Roraima entra na seca.\nO pico do fogo lá é de janeiro a março.\nEm média, março tem quase cinco vezes os focos de outubro.",
  "F2, F3, P1 (média RR 2003–2025: out 132, jan 421, fev 449, mar 637)")
b(C4,
  "É aí que entra o rio Branco, o rio de Boa Vista.\nDepois da cheia de junho, ele baixa até março, junto com a seca.\nEm junho de 2026, o satélite via o rio largo, cobrindo a várzea. Em novembro, sobrou um canal estreito entre bancos de areia.",
  "F4 (SGB: vazante até março), imagem NASA HLS + OPERA DSWx (18/06 × 25/11/2026) — paga T2/Thumb B")
b(C4,
  "No dia 26 de novembro, a régua de Boa Vista marcou 12 cm.\nEm outubro, choveu 18,6 mm em Roraima, segundo a Embrapa. A média é 67.\nPartes de sete municípios passaram 61 dias sem chuva.",
  "F5 (12 cm; 18,6 × 67,1 mm; 61 dias)")
b(C4,
  "Ou seja: o rio secou antes do pico do fogo.\nE Roraima já bateu recorde de focos em outubro e em novembro, os meses mais fracos da temporada.",
  "P1 (RR out 453, nov 525 = recordes) — paga o T2")
b(C4,
  "De setembro até 25 de novembro, Roraima somou 1.135 focos.\nBonfim e Normandia, na fronteira com a Guiana, e Caracaraí lideram.\nE mais de um terço caiu em terras indígenas, sobretudo a Raposa Serra do Sol.",
  "F5 (Femarh/INPE: 1.135 focos; Bonfim 173, Caracaraí 147, Normandia 136; TIs 406 = 35,8%; Raposa Serra do Sol 211)")
b(C4,
  "O governo do estado proibiu qualquer queimada desde 15 de outubro.\nE estendeu a proibição por mais 45 dias a partir de dezembro.",
  "F5 (Comitê Estadual, 26/11/2026)")
b(C4,
  "Roraima já viu isso.\nNo El Niño de 1997 e 1998, o fogo queimou dezenas de milhares de km² no estado, segundo pesquisadores do INPA.",
  "F7 (Barbosa & Fearnside 1999; versão segura do número)")

# ---------------- 5 · O PICO DO FOGO (o último El Niño como precedente; paga T3/Thumb C) ----------------
b(C5,
  "[serious] E o último El Niño mostra o que pode vir.\nEm fevereiro de 2024, os satélites da NASA contaram 2.057 focos em Roraima.\nCinco vezes a média de fevereiro. O maior fevereiro da série.",
  "F2 (NASA EO: 2.057, 5× a média, recorde de fevereiro), P3", ideia=True)
b(C5,
  "Esta é uma das frentes de fogo daquele mês, vista pelo satélite europeu Sentinel-2, no dia 22 de fevereiro.\nA fumaça branca sai do fogo e se espalha sobre a floresta.",
  "imagem Copernicus Sentinel-2/Pierre Markuse (CC BY 2.0), 22/02/2024 — Thumb C")
b(C5,
  "E não foi só 2024.\nSomando janeiro a março, os dois anos com mais fogo na Amazônia desde 2003 são 2016 e 2024.\nOs dois logo depois de um El Niño forte. Em Roraima, esses verões tiveram perto de três vezes o fogo normal.",
  "P3 (jan–mar 2016 = 8.240; 2024 = 7.860; RR 3.338 e 4.090 × 1.297)")
b(C5,
  "Depois do El Niño de 2015 e 2016, pesquisadores brasileiros estudaram o fogo de Roraima.\nAs duas coisas que mais explicavam onde ele aparecia eram a distância até uma estrada e o efeito direto do El Niño.\nOu seja: onde a gente chega, e onde a chuva some.",
  "F8 (Fonseca et al. 2017, Ecological Applications)")
b(C5,
  "Isso não quer dizer que 2027 vai repetir.\nDepende da chuva que vier e de quem acender fogo.\nMas a previsão oficial aponta chuva abaixo da média no Norte até fevereiro, e o rio Branco já está no fundo.",
  "F6 (INMET), F4/F5 — probabilidade, não certeza")

# ---------------- 6 · A CHUVA QUE FALTA ----------------
b(C6,
  "[serious] Do espaço, o satélite de chuva da NASA mostra quase toda a região Norte abaixo da média em outubro e novembro.\nO Amazonas recebeu 65% da chuva normal.\nE, em Manaus, o rio Negro entrou em dezembro parado em 15,83 metros, abaixo do esperado para a época.",
  "P4 (IMERG AM 65%), F4 (SGB 1/12: 15,83 m)", ideia=True)
b(C6,
  "Mas olhe Rondônia no mesmo mapa.\nTambém choveu abaixo da média lá, e o estado teve 303 focos em outubro, contra uma média de 2.214.\nA falta de chuva, sozinha, não desenha esse mapa: o que pesa é onde a seca chegou antes da hora.",
  "P4 (mapa IMERG: RO abaixo), P1 (RO out 303 × 2.214)")

# ---------------- A RESPOSTA (título fechado aqui, > 80%) + pagamento do loop ----------------
b(R,
  "[serious] Então, por que o fogo da Amazônia subiu para o norte?\nPorque a seca subiu antes da hora.\nEm setembro, 20 de cada 100 focos já estavam acima da linha de Manaus, três vezes o normal. Em novembro, veio o recorde da série.",
  "P2 — síntese pelos números do próprio vídeo", ideia=True)
b(R,
  "O calendário do fogo já sobe para o norte todo ano.\nEm 2026, com o Pacífico 3,6 °C acima do normal, o Norte recebeu 58% da chuva de outubro e novembro, e essa subida veio mais cedo e mais cheia.\nE acima do Equador, onde o rio Branco já está no fundo, a seca só termina em março.",
  "P2, P5, P4, F2, F4")
b(R,
  "E para onde a onda vai depois?\nA NASA espera o pico do risco de fogo no sul da Amazônia brasileira e no Paraguai em agosto e setembro de 2027.\nÉ a mesma onda, voltando para o sul com a próxima seca.",
  "F1 (Morton: ago–set/2027) — pagamento do loop do b04")
b(R,
  "Se você mora em Roraima, no Amapá ou no Pará: em Roraima, qualquer queimada está proibida até meados de janeiro.\nFogo fora de controle, ligue 193.\nE manda este vídeo para quem mora lá.",
  "F5 (proibição até ~15/01/2027); fecho útil",
  tts_extra="Se você mora em Roraima, no Amapá ou no Pará: em Roraima, qualquer queimada está proibida até meados de janeiro. Fogo fora de controle, ligue cento e noventa e três. E manda este vídeo para quem mora lá.")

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
    top = ["# ROTEIRO · Em Relevo 009 · Super El Niño: o fogo da Amazônia subiu para o norte",
           "",
           "Promessa: o mapa mostra que o Super El Niño não pôs fogo na Amazônia inteira — empurrou a seca e o fogo para o norte (em outubro e novembro de 2026, Pará, Amapá e Roraima bateram recordes de focos, enquanto Mato Grosso e Rondônia ficaram abaixo da média), e lá, perto e acima do Equador, a estação seca só termina em março.",
           "Títulos: T1 \"Super El Niño: por que o fogo da Amazônia subiu para o norte\" / T2 \"O rio de Roraima que secou antes do pico do fogo\" / T3 \"Super El Niño: o fogo no norte da Amazônia pode ir até março\"",
           f"Gerado por `shared/roteiro.py` · {len(B)} blocos · {n} palavras · {ch} caracteres no TTS · ~{int(t//60)}:{int(t%60):02d} estimados (hook a ~198 pal/min, corpo ~173).",
           "", "| bloco | tempo est. | aba | texto (tela) | fonte |", "|---|---|---|---|---|"]
    for x, tt in linhas:
        top.append(f'| {x["id"]} | {int(tt//60)}:{int(tt%60):02d} | {x["cap"]} | {x["tela"]} | {x["fonte"]} |')
    (pasta.parent / "SCRIPT.md").write_text("\n".join(top) + "\n")
    (pasta.parent / "ROTEIRO.md").write_text("\n".join(top) + "\n")
