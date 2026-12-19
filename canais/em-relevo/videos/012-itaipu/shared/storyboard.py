# Storyboard do 012 (Em Relevo, avulso experimental: E se Itaipu se rompesse? HIPÓTESE): plano por bloco
# -> shared/storyboard.json, shared/cenas.json (cópias na raiz) e STORYBOARD.md. Etapa 1 (19/12/2026). Tempos ESTIMADOS
# (trailer/hook 3,3 pal/s, corpo 2,9 pal/s); a etapa 2 amarra cada evento à palavra no Whisper e grava cues.json.
# ZERO IA no corpo: relevo real (AWS Terrain Tiles/SRTM), satélite NASA Blue Marble / Copernicus Sentinel-2 / Landsat (USGS, dom. público),
# perfis do vale (dados/perfis_vale.json, cálculo nosso), séries oficiais (Itaipu, EBY, COMIP), estudo Levis & Palú 2024 (documento público),
# fotos reais do Wikimedia Commons com licença POR ARQUIVO (pesquisa/MIDIAS-candidatas.md; conferir de novo ao baixar). Créditos só na descrição.
# Vídeo real: a busca de 19/12 não achou vídeo livre de Itaipu (Commons = NBR/TV Brasil, fora). A etapa 2 refaz a busca (Commons, Pexels,
# Pixabay, NASA/USGS) e, se achar vídeo com licença conferida por arquivo, ele entra nos blocos marcados "VÍDEO SE HOUVER".
# SIMULAÇÃO / HIPÓTESE: nenhuma água inventada no mapa (o estudo não publicou mancha georreferenciada). Tudo o que é do cenário do estudo
# entra como NÚMERO em papel claro com o selo fixo "HIPÓTESE · ESTUDO UFPR 2024"; nada de onda, mancha ou tempo de chegada.
# Estilos (visual v2): A = satélite/relevo real 3D; B = relevo editorial navy (rótulos/dado); G = dado sobre o relevo (perfis);
# doc = papel claro (régua, barras, documentos).
# ASSINATURA 1: A RÉGUA DA ÁGUA (doc) — régua vertical em m³/s com as marcas reais (média 11.263, 13/10/2026 10.700, 1983 39.790,
#   vertedouro 62.200, projeto 72.020) e, separadas por uma faixa coral HIPÓTESE, as do estudo (51.451; pico 221.149 — a régua estica e a
#   câmera recua 4× para caber). b17–b19, b21–b22, b04 (flash).
# ASSINATURA 2: OS CORTES DO CÂNION (G) — os 14 perfis de dados/perfis_vale.json como fatias verticais ao longo do rio no 3D (mesma linguagem
#   da Thumb C: bloco cortado, V do cânion, rio ciano no fundo, régua da borda ao rio); exagero vertical declarado. b06, b16, b27–b31, b34, b42.
# ASSINATURA 3: O CAMINHO DA ÁGUA (A) — câmera contínua do lago, pela crista, descendo o rio até Posadas–Encarnación, com marcos de km da
#   hidrovia (1927 → 1585). b02, b07, b13, b31, b33, b44.
# ASSINATURA 4: AS DUAS COLUNAS POR CIDADE (doc) — por cidade, "só a cheia" × "cheia + ruptura" em hectares (barras), selo HIPÓTESE. b05, b23–b24, b43.
# Sensibilidade: sem vítimas, sem pessoas em sofrimento, sem TV, sem mancha/onda/tempo de chegada, sem destacar pontos da estrutura
# (o trecho de terra do cenário aparece só como nome no mapa geral, sem zoom, sem seta de "ponto fraco").
import json
from pathlib import Path
A = Path(__file__).parent; R = A.parent
bl = {b["id"]: b for b in json.load(open(A / "blocos.json"))}

PV = "dados/perfis_vale.json"
F = lambda k: f"dl/fotos/{k}.jpg"     # baixar do Commons na etapa 2 (URL e licença em pesquisa/MIDIAS-candidatas.md)
J04 = "dl/thumbs-base/J04.jpg"         # baixada (domínio público, MTur/Zig Koch)
ESTUDO = "dl/docs/levis-palu-2024.pdf"   # A BAIXAR: files.abrhidro.org.br/Eventos/Trabalhos/239/II-FLUHIDROS0156-1-0-20240801-223716.pdf (documento público; só título/autores e a tabela de áreas em recorte)
LAND83 = "dl/sat/landsat-1983-itaipu.jpg"      # A BAIXAR: Landsat 4 MSS/TM 1983 do lago recém-formado (USGS, domínio público); plano B: S02 (NASA EO, ASTER 2001 + MSS 1973)
LAND83AR = "dl/sat/landsat-1983-corrientes.jpg"  # A BAIXAR: Landsat 1983 do Paraná em Corrientes/Resistencia na cheia (USGS, domínio público); plano B: foto histórica da cheia de 1983 na Argentina com licença conferida
POSADAS = "dl/fotos/posadas-encarnacion.jpg"   # A BAIXAR: Commons, ponte San Roque González (Posadas–Encarnación) e o rio largo; licença por arquivo
PIGU = "dl/fotos/puerto-iguazu.jpg"            # A BAIXAR: Commons, Puerto Iguazú vista do rio; licença por arquivo
NOTA = "dl/docs/itaipu-nota-2026-09-29.png"    # A GERAR: print limpo da nota oficial da Itaipu (29/09/2026) em papel claro, sem logotipo em destaque
CHEQ = "dl/docs/chequeado-2026-10-14.png"      # A GERAR: recorte do título + selo FALSO do Chequeado (14/10/2026), citação
SEL = "selo fixo HIPÓTESE · ESTUDO UFPR 2024"

# id: (estilo, transição, plano principal, camadas, mídias [(arquivo, palavra-gatilho, formato)])
S = {
# ======================= TRAILER (flashes = planos reais dos blocos do corpo; montar DEPOIS do corpo) =======================
"b01": ("A", "abre no preto, 0,5 s sem trilha", "Câmera alta e lenta sobre o lago e a barragem em satélite claro (o plano de abertura do b13, ainda sem rótulos); na palavra 'hipótese' a imagem dessatura 30% e entra a faixa coral.",
        ["faixa coral grande HIPÓTESE (fica 3 s)", "texto E SE ITAIPU SE ROMPESSE?"], []),
"b02": ("A", "corte seco + tum", "FLASH de b14: o lago inteiro visto do alto, o contorno pisca em ciano; contador sobe até 29 BI m³ e vira '≈ 30 DIAS DE RIO'.",
        ["contador 29 BILHÕES DE m³", "chip ≈ 1 MÊS DE RIO"], [(F("A02"), "lago", "inserto 1,5 s")]),
"b03": ("doc", "whoosh de papel", "FLASH de b10/b20: a 1ª página do estudo em papel claro, push-in no título; corte para o hidrograma de 1983 (linha) por 1 s.",
        ["chip 1983"], [(ESTUDO, "conta", "documento 2 s")]),
"b04": ("doc", "corte seco, 0,5 s sem trilha antes do número", "FLASH de b22: a RÉGUA DA ÁGUA estica para cima e a câmera recua até 221.149; marca de 1983 lá embaixo.",
        [SEL, "contador 221.149 m³/s", "chip 5,6× 1983"], []),
"b05": ("doc", "corte seco", "FLASH de b23–b24: as duas colunas de Foz (23 → 361 ha) crescem; corte para as de Ciudad del Este (109 → 578).",
        [SEL, "FOZ +338 ha", "CIUDAD DEL ESTE +469 ha"], [(F("J10"), "Foz", "fundo esmaecido 1,5 s")]),
"b06": ("G", "voo rápido para baixo", "FLASH de b27: o bloco 3D cortado logo abaixo da barragem; a régua branca desce da borda ao rio.",
        ["régua +100 m"], [(PV, "cânion", "perfil")]),
"b07": ("A", "voo longo e rápido rio abaixo (whoosh)", "FLASH de b34: a câmera desce o rio e pousa em Posadas–Encarnación; as bordas do vale se abaixam e o rio se alarga.",
        ["marco km 1585", "cartão POSADAS · ENCARNACIÓN"], [(POSADAS, "acaba", "inserto 1,5 s")]),
"b08": ("B", "na palavra 'começo': corte de câmera duro + whoosh reverso + 0,4 s de preto (a transição de volta)", "FLASH de b35: o rio depois de Posadas em relevo editorial navy, sem nenhum dado (vazio proposital); depois a transição de volta ao início.",
        ["texto SEM CONTA PUBLICADA"], []),
# ======================= CORPO =======================
"b09": ("A", "abre parado e começa a descer (sem eco do trailer)", "Satélite de 1983 (Landsat, o lago com 8 meses) em Ken Burns; a câmera desce até o rio abaixo da barragem; contador de vazão sobe até 39.790.",
        ["cartão RIO PARANÁ · 15 JUN 1983", "contador 39.790 m³/s", "chip MAIOR VAZÃO DIÁRIA DA SÉRIE (1983–2019)"], [(LAND83, "1983", "tela cheia 4 s")]),
"b10": ("doc", "corte para papel", "A 1ª página do estudo em papel claro (título, autores, evento) e o hidrograma de 1983 desenhado por baixo.",
        ["rótulo LEVIS & PALÚ · UFPR · 2024"], [(ESTUDO, "estudo", "documento 3 s")]),
"b11": ("A", "câmera sobe devagar sobre a tríplice fronteira", "As três cidades em satélite claro com pinos (Foz, Ciudad del Este, Puerto Iguazú); na palavra 'você', os pinos pulsam.",
        ["pergunta PARA ONDE IRIA TODA ESSA ÁGUA?", "pinos FOZ · CIUDAD DEL ESTE · PUERTO IGUAZÚ"], [(F("C04"), "cidade", "inserto 2 s")]),
"b12": ("B", "", "Relevo editorial navy; o rio inteiro até Posadas aparece como fio e a parte depois de Posadas fica apagada (o loop).",
        ["faixa coral HIPÓTESE · SÓ NÚMEROS PUBLICADOS", "na palavra 'ninguém': trecho apagado pisca"], []),
"b13": ("A", "voo do sul para o norte sobre o lago", "ASSINATURA 3 abre: o lago em satélite claro (Sentinel-2), câmera alta acompanhando os 170 km.",
        ["aba 1 · O LAGO", "fichas 170 km · 1.350 km² · 29 BI m³"], [(F("A02"), "lago", "inserto 2,5 s")]),
"b14": ("doc", "o mapa encolhe para o canto", "Relógio de dias em papel claro: a vazão média enche um tanque com o volume do lago; o calendário corre até 30.",
        ["11.263 m³/s · MÉDIA 1983–2019", "≈ 30 DIAS", "UM MÊS DE RIO"], []),
"b15": ("A", "câmera desce até a crista", "A barragem inteira vista de cima em satélite; os dez trechos acendem em sequência como uma linha (sem zoom em nenhum).",
        ["chip ~8 km · 10 TRECHOS", "legenda CONCRETO · PEDRA · TERRA"], [(J04, "barragem", "inserto 2 s"), (F("J03"), "trechos", "inserto 1,5 s")]),
"b16": ("G", "", "Corte lateral 3D na barragem: a crista a 225 m e o rio a ~100 m; a diferença é marcada com uma régua (prévia da ASSINATURA 2).",
        ["225 m (CRISTA)", "~100 m (RIO)", "na palavra 'guarde': a régua pisca"], [(F("J08"), "pé da barragem", "inserto 2 s"), (PV, "diferença", "perfil")]),
"b17": ("doc", "papel sobe do rodapé", "ASSINATURA 1 abre: a RÉGUA DA ÁGUA vazia; marca da média (11 mil) e de 13/10/2026 (10.700, 17,2%). Foto real do vertedouro aberto em Ken Burns ao lado (legenda com o ANO DA FOTO, nunca 2026 se não for).",
        ["aba 2 · A RÉGUA DA ÁGUA", "marca MÉDIA 11.263", "marca 13 OUT 2026 · 10.700 (17,2%)"], [(F("V10"), "vertedouro", "foto 1240 px, 3 s; VÍDEO SE HOUVER")]),
"b18": ("doc", "", "Na régua: 1983 (39.790); o topo do vertedouro (62.200) como linha grossa; a cheia de projeto (72.020) tracejada acima.",
        ["marca 1983 · 39.790", "linha VERTEDOURO 62.200", "tracejado PROJETO 72.020"], [(F("V07"), "vertedouro", "inserto 2 s")]),
"b19": ("doc", "", "A marca de 1983 brilha bem abaixo da linha do vertedouro (a folga em destaque); acima de 72.020, a régua continua em branco com a faixa HIPÓTESE.",
        ["chip FOLGA", "faixa coral ACIMA DISTO: HIPÓTESE"], [(F("V14"), "folga", "inserto 2 s, legenda VERTEDOURO DE ITAIPU · JAN 2016")]),
"b20": ("doc", "corte para papel", "O estudo em papel claro (título, autores, evento) e o hidrograma de 1983 sendo escalado para cima (a mesma forma, mais alta).",
        ["aba 3 · A CONTA DO ESTUDO", SEL, "chip CHEIA DE 10 MIL ANOS = 1 VEZ A CADA 10 MIL ANOS, EM MÉDIA"], [(ESTUDO, "estudo", "documento 2,5 s")]),
"b21": ("doc", "", "Na régua: 51.451 abaixo da linha do vertedouro (o vertedouro dá conta). Depois, dois chips de condição do cenário (CHEIA DE 10 MIL ANOS + 6 DE 14 COMPORTAS SEM ABRIR). O mapa geral da barragem pequeno no canto com o nome do trecho de terra, sem zoom, sem seta.",
        [SEL, "marca 51.451 (1,3× 1983)", "chips CONDIÇÕES DO CENÁRIO", "nota OUTROS MODOS NÃO AVALIADOS"], []),
"b22": ("doc", "0,5 s sem trilha antes do número", "A régua estica e a câmera recua até 221.149; as marcas reais viram tracinhos lá embaixo.",
        [SEL, "contador 221.149 m³/s", "chips 5,6× 1983 · 3,6× VERTEDOURO"], []),
"b23": ("doc", "corte", "ASSINATURA 4: duas colunas para Foz (SÓ A CHEIA 23 ha × CHEIA + RUPTURA 361 ha); a diferença +338 se destaca; foto real do rio visto da ponte em direção a Foz ao fundo, esmaecida.",
        [SEL, "FOZ DO IGUAÇU · 23 → 361 ha", "+338 ha ≈ 3,4 km²", "nota FAIXA AO LONGO DO RIO · SEM MAPA PUBLICADO"], [(F("J10"), "Foz", "fundo esmaecido")]),
"b24": ("doc", "", "As colunas de Ciudad del Este (109 → 578) e Puerto Iguazú (9 → 153) entram ao lado; soma +950 ha.",
        [SEL, "CIUDAD DEL ESTE +469", "PUERTO IGUAZÚ +144", "TOTAL +950 ha"], [(F("C02"), "Ciudad del Este", "inserto 1,5 s"), (PIGU, "Puerto Iguazú", "inserto 1,5 s")]),
"b25": ("A", "o papel sai; satélite claro", "As três cidades inteiras em satélite claro, sem nenhuma mancha; contorno urbano leve (a escala da cidade × os hectares, sem fração).",
        ["chip NÃO É A CIDADE INTEIRA", "chip SEM TEMPO DE CHEGADA"], []),
"b26": ("B", "botão de inscrição 2 s", "Relevo editorial navy; o número 221.149 encolhe ao lado de um ponto de interrogação; a câmera começa a descer para o rio.",
        ["botão INSCREVA-SE (2 s)", "pergunta POR QUE TÃO POUCO?"], []),
"b27": ("G", "voo para baixo até o rio (whoosh)", "ASSINATURA 2: o bloco 3D cortado logo abaixo da barragem (relevo real, exagero vertical declarado); a régua desce da borda ao rio.",
        ["aba 4 · O CÂNION", "régua 135 m", "nota RELEVO REAL · VERTICAL 2×"], [(PV, "corte", "perfil"), (F("J07"), "vale", "inserto 2 s")]),
"b28": ("G", "a câmera desliza rio abaixo de fatia em fatia", "Novas fatias: Ponte da Amizade (133 m) e Marco das Três Fronteiras (109 m), com fotos reais nos dois lugares.",
        ["PONTE DA AMIZADE · 133 m", "MARCO DAS TRÊS FRONTEIRAS · 109 m"], [(F("J11"), "Ponte da Amizade", "inserto 2 s"), (F("J14"), "Marco", "inserto 2 s")]),
"b29": ("G", "", "Volta ao corte da barragem: crista 225 e rio ~100 lado a lado; o fundo do cânion acende; as cidades aparecem lá em cima, nas bordas.",
        ["225 → ~100", "MAIS DE 100 m DE FUNDO"], [(F("J05"), "cânion", "foto 1240 px, 2,5 s")]),
"b30": ("G", "", "No corte, uma faixa ciano TRANSLÚCIDA e rotulada sobe só como ESQUEMA (sem cota, sem cidade) para mostrar 'partes baixas junto ao rio'.",
        ["rótulo ESQUEMA · SEM COTA", SEL, "citação 'NÃO É RODEADO DE PLANÍCIES' (estudo)"], []),
"b31": ("A", "voo contínuo rio abaixo", "ASSINATURA 3: a câmera segue o rio com Paraguai e Argentina dos lados; fatias aparecem em Eldorado (156), Corpus (75) e Candelaria (60).",
        ["ELDORADO 156 m", "CORPUS 75 m", "CANDELARIA 60 m"], [(PV, "cânion continua", "perfis")]),
"b32": ("A", "câmera sobe de novo sobre a fronteira", "As cinco cidades da tríplice fronteira com pinos e população somada.",
        ["≈ 825 MIL PESSOAS", "pinos 5 CIDADES"], [(F("C03"), "cidades", "inserto 2 s")]),
"b33": ("A", "voo longo rio abaixo com marcos de km", "ASSINATURA 3: marcos da hidrovia 1927 → 1585 passando; pouso em Posadas–Encarnación.",
        ["aba 5 · ONDE O CÂNION ACABA", "km 1927 → km 1585 (≈ 340 km)", "cartão POSADAS · ENCARNACIÓN"], [(POSADAS, "Posadas", "foto 1240 px, 2,5 s")]),
"b34": ("G", "", "A fatia de Posadas–Encarnación: bordas a ~15 m; uma linha +20 m mostra o vale passando de 9 km de largura; comparação com a fatia da barragem (135 m).",
        ["BORDAS ~15 m", "+20 m → > 9 km", "É ALI QUE O CÂNION ACABA"], [(PV, "acaba", "perfil")]),
"b35": ("B", "", "Relevo editorial: a área do modelo do estudo (412 km) acesa; Yacyretá logo abaixo e tudo depois dela apagado.",
        ["MODELO: 412 km", "YACYRETÁ: FORA DO MODELO", "SEM CONTA PÚBLICA DAQUI PARA BAIXO"], []),
"b36": ("B", "0,5 s sem trilha", "O trecho apagado pisca uma vez (paga o loop do b12).",
        ["O TRECHO QUE NINGUÉM CALCULOU"], []),
"b37": ("A", "voo para o sul sobre as planícies", "Satélite de 1983 da cheia real no Paraná (Corrientes/Resistencia), legenda com o ano; a câmera mostra a planície.",
        ["cartão ARGENTINA · CHEIA DE 1982–83", "≈ 4 MILHÕES DE ha", "≈ 300 MIL PESSOAS FORA DE CASA"], [(LAND83AR, "planícies", "tela cheia 4 s")]),
"b38": ("doc", "", "Duas barras de escala em papel claro: CÂNION (centenas de ha, estudo) × PLANÍCIE (milhões de ha, cheia real de 1983); a de cima quase some.",
        ["CENTENAS × MILHÕES", "chip A MAIOR INCERTEZA"], [(F("J05"), "cânion", "inserto 1,5 s"), (LAND83AR, "planície", "inserto 1,5 s")]),
"b39": ("A", "corte para a barragem", "A barragem em satélite claro; ícones simples (instrumento, dreno, sismógrafo) contam; foto real da parede de jusante.",
        ["aba 6 · QUEM VIGIA", "≈ 3 MIL INSTRUMENTOS · ≈ 5 MIL DRENOS", "7 ESTAÇÕES SISMOLÓGICAS · DESDE 1978"], [(F("J02"), "barragem", "foto 1240 px, 2,5 s")]),
"b40": ("doc", "", "Linha do tempo em papel claro de 1975 a 2026 com 24 marcas; a última acende.",
        ["24ª AVALIAÇÃO · 27 NOV 2026", "SEM ANOMALIAS"], []),
"b41": ("doc", "", "Os dois boatos como documentos: a nota de desmentido da Itaipu (29/09/2026) e o selo FALSO do Chequeado (14/10/2026).",
        ["29 SET 2026 · DESMENTIDO", "14 OUT 2026 · FALSO"], [(NOTA, "desmentiu", "documento 2 s"), (CHEQ, "Chequeado", "documento 2 s")]),
"b42": ("G", "câmera alta, depois mergulha no cânion", "A RESPOSTA: o caminho inteiro em um só movimento: lago → crista → corte do cânion (+100 m).",
        ["aba A RESPOSTA", "MAIS DE 100 m"], [(PV, "cânion", "perfil"), (F("J06"), "rocha", "foto 1240 px, 2 s")]),
"b43": ("doc", "", "As três colunas por cidade juntas (ASSINATURA 4), com o selo de hipótese.",
        [SEL, "FOZ +338 · CDE +469 · PI +144"], []),
"b44": ("A", "voo rio abaixo até Posadas", "Pouso em Posadas–Encarnación; o trecho depois fica apagado; inserto do satélite de 1983 (milhões de ha).",
        ["O TRECHO QUE NINGUÉM CALCULOU"], [(LAND83AR, "1983", "inserto 1,5 s")]),
"b45": ("doc", "", "Duas colunas em papel claro: O QUE SE SABE × O QUE NÃO SE SABE (3 itens cada).",
        ["SE SABE: RELEVO · ESTUDO · CHEIA REAL", "NÃO SE SABE: TEMPO · OUTROS MODOS · DEPOIS DO CÂNION"], []),
"b46": ("A", "câmera sobe devagar sobre a tríplice fronteira ao entardecer", "Fecho: a fronteira em satélite; cartão do SMS; 'confira no site da Itaipu'; foto real da Ponte da Amizade.",
        ["cartão CEP POR SMS → 40199", "chip CONFIRA NO SITE DA ITAIPU", "pinos FOZ · CDE · PUERTO IGUAZÚ"], [(F("J12"), "Foz", "foto 1240 px, 3 s")]),
}

LIC = {"dl/fotos/A02": ("IHA Central Office, CC BY 2.0 (Commons)", "A BAIXAR"), "dl/fotos/J02": ("Adrian Michael, CC BY-SA 3.0", "A BAIXAR"),
       "dl/fotos/J03": ("Cmasi, CC BY-SA 4.0", "A BAIXAR"), "dl/fotos/J05": ("Lumamaia, CC BY-SA 3.0", "A BAIXAR"),
       "dl/fotos/J07": ("Albasmalko, CC BY-SA 3.0", "A BAIXAR"), "dl/fotos/J06": ("Trilhas e Lugares, CC BY-SA 2.0 (o download de 19/12 voltou HTML: baixar pela URL original do Commons)", "A BAIXAR"), "dl/fotos/J08": ("Gabriel Resende Veiga, CC BY-SA 4.0", "A BAIXAR"),
       "dl/fotos/J10": ("Falk2, CC BY-SA 4.0", "A BAIXAR"), "dl/fotos/J11": ("Falk2, CC BY-SA 4.0", "A BAIXAR"),
       "dl/fotos/J12": ("Pedro Nardi, CC BY 4.0", "A BAIXAR"), "dl/fotos/J14": ("Falk2, CC BY-SA 4.0", "A BAIXAR"),
       "dl/fotos/C02": ("O.Mustafin, CC0", "A BAIXAR"), "dl/fotos/C03": ("O.Mustafin, CC0", "A BAIXAR"), "dl/fotos/C04": ("Falk2, CC BY-SA 4.0", "A BAIXAR"),
       "dl/fotos/V07": ("Krzysztof Rudnik, CC BY-SA 3.0", "A BAIXAR"), "dl/fotos/V14": ("Cesar I. Martins, CC BY 2.0 (jan/2016)", "A BAIXAR"), "dl/fotos/V10": ("Adrian Michael, CC BY-SA 3.0 (ano da foto na legenda)", "A BAIXAR"),
       "dl/fotos/posadas": ("Commons, licença por arquivo", "A BUSCAR"), "dl/fotos/puerto": ("Commons, licença por arquivo", "A BUSCAR"),
       J04: ("MTur Destinos/Zig Koch, domínio público (crédito pedido)", "baixada"),
       ESTUDO: ("Levis & Palú 2024, II FluHidros/ABRHidro, documento público (citação)", "A BAIXAR"),
       LAND83: ("USGS Landsat, domínio público (plano B: NASA EO S02)", "A BUSCAR"), LAND83AR: ("USGS Landsat, domínio público", "A BUSCAR"),
       NOTA: ("Itaipu Binacional, nota pública (citação)", "A GERAR"), CHEQ: ("Chequeado, citação do título/selo", "A GERAR"),
       PV: ("cálculo nosso, AWS Terrain Tiles (Mapzen/SRTM)", "pronto")}

def main():
    ids = list(bl)
    falta = [i for i in ids if i not in S]; sobra = [i for i in S if i not in bl]
    assert not falta and not sobra, (falta, sobra)
    t = 0.4; out = []; cenas = []
    for i in ids:
        x = bl[i]; w = len(x["fala"].split()); r = 3.3 if x["marcha"] == 1 else 2.9; d = w / r + (0.9 if x["cap"] == "TRAILER" else 0.6)
        est, tr, plano, camadas, midias = S[i]
        out.append({"id": i, "cap": x["cap"], "t_est": round(t, 1), "dur_est": round(d, 1), "estilo": est, "transicao": tr, "plano": plano,
                    "camadas": camadas, "midias": [{"arquivo": a, "gatilho": g, "formato": f} for a, g, f in midias],
                    "flash_de": x.get("flash_bloco")})
        cenas.append({"bloco": i, "tipo": "mapa" if est in "ABG" else est, "estilo": est, "descricao": plano})
        for a, g, f in midias:
            cenas.append({"bloco": i, "tipo": "foto" if a.startswith("dl/") else "dado", "arquivo": a, "gatilho": g, "formato": f})
        t += d
    json.dump({"_doc": "Etapa 1: plano por bloco (tempos estimados). A etapa 2 converte em cues.json amarrado ao Whisper. Trailer = b01–b08 (flash_de = bloco do corpo de onde sai o plano).",
               "duracao_est_s": round(t, 1), "blocos": out}, open(A / "storyboard.json", "w"), ensure_ascii=False, indent=1)
    json.dump({"_doc": "Lista plana de planos/mídias. ZERO imagem de IA no corpo; relevo/satélite/perfis reais, fotos Commons com licença por arquivo, documentos públicos. Hipótese só como número com selo, nunca como mancha/onda.", "cenas": cenas},
              open(A / "cenas.json", "w"), ensure_ascii=False, indent=1)
    for f in ("storyboard.json", "cenas.json"):
        (R / f).write_text((A / f).read_text())
    arquivos = sorted({m["arquivo"] for b in out for m in b["midias"]})
    reais = [a for a in arquivos if a.startswith("dl/")]
    est = {k: sum(b["dur_est"] for b in out if b["estilo"] == k) for k in ("A", "B", "G", "doc")}
    eventos = sum(1 + len(b["camadas"]) + len(b["midias"]) for b in out)
    tf = [b["t_est"] for b in out if any(m["arquivo"].startswith(("dl/fotos", "dl/thumbs", "dl/sat")) for m in b["midias"])]
    gaps = [round(y - x) for x, y in zip(tf, tf[1:])]
    mm = lambda s: f"{int(s//60)}:{int(s%60):02d}"
    L = ["# Storyboard: Em Relevo 012 (E se Itaipu se rompesse? hipótese — seguir a água até o fim do cânion)", "",
         f"Etapa 1 (19/12/2026). Fonte: `shared/storyboard.py` → `shared/storyboard.json`, `shared/cenas.json` (cópias na raiz). Duração estimada **~{mm(t)}**; {len(out)} blocos; ~{eventos} eventos visuais (~{eventos/(t/60):.0f}/min, alvo 2–4 s por evento); "
         f"tempo por estilo: A {est['A']:.0f} s · B {est['B']:.0f} s · G {est['G']:.0f} s · doc {est['doc']:.0f} s. **Zero imagem de IA no corpo**; {len(arquivos)} mídias/dados distintos, {len(reais)} reais (fotos, satélite, documentos); custo de imagem US$ 0.",
         f"Foto/satélite real nos tempos ~{', '.join(mm(x) for x in tf)} (maior intervalo ~{max(gaps) if gaps else 0} s; meta: imagem real a cada ≤ 60–90 s).", "",
         "## Trailer (b01–b08): flash → bloco do corpo",
         "Montar **depois** do corpo, com os planos reais do bloco de origem (encurtados, fora de ordem, tensão crescente: lago → estudo → pico → cidades → cânion → fim → vazio). Sem apresentação nem CTA. Volta: b08 termina em 'Vamos do começo.' + corte de câmera duro, whoosh reverso e 0,4 s de preto; o b09 abre em outro plano (1983), sem repetir a abertura. **QA:** conferir na `legendas.srt` o início/fim de cada flash e o corte de volta (≤ 0:50).", "",
         "| flash | t est. | bloco de origem | plano |", "|---|---|---|---|"]
    for b in out[:8]:
        L.append(f'| {b["id"]} | {mm(b["t_est"])} | {b["flash_de"] or "—"} | {b["plano"]} |')
    L += ["", "## Linguagem visual (visual v2 do canal)",
          "- **A = satélite/relevo real 3D**; **B = relevo editorial navy**; **G = perfis/cortes sobre o relevo**; **doc = papel claro** (régua, colunas, documentos). Câmera sempre em movimento; trocas A↔B só no corte; legenda só LUGAR · DATA; créditos só na descrição.",
          "- **Hipótese x operação normal:** foto real do vertedouro = operação normal, com o **ano da foto** na legenda (nunca '2026' se a foto não for de 2026). Tudo do cenário do estudo leva o selo fixo **HIPÓTESE · ESTUDO UFPR 2024** e entra só como número/coluna; o único esquema de água (b30) é rotulado **ESQUEMA · SEM COTA**. Nenhuma mancha, onda ou tempo de chegada.",
          "- **Segurança:** o trecho de terra do cenário só aparece como nome no mapa geral (b21), sem zoom e sem seta; nada de detalhe operacional.", "",
          "## Assinaturas",
          "1. **A régua da água** (b04, b17–b19, b21–b22): régua vertical em m³/s; marcas reais embaixo, faixa coral HIPÓTESE acima de 72.020; estica até 221.149.",
          "2. **Os cortes do cânion** (b06, b16, b27–b31, b34, b42): fatias 3D de `dados/perfis_vale.json` ao longo do rio, régua da borda ao rio, exagero vertical declarado (mesma linguagem da Thumb C, `embalagem/kit/previa_c.py`).",
          "3. **O caminho da água** (b02, b07, b13, b31, b33, b44): câmera contínua do lago a Posadas, marcos km 1927 → 1585.",
          "4. **As colunas por cidade** (b05, b23–b24, b43): só a cheia × cheia + ruptura, em ha.", "",
          "## Vídeo real com licença",
          "Busca de 19/12: nenhum vídeo livre de Itaipu (Commons = NBR/TV Brasil, fora). **Etapa 2:** refazer a busca (Commons, Pexels, Pixabay, NASA/USGS) e registrar o resultado no `FONTES-E-LICENCAS.md`; se achar com licença conferida por arquivo, entra em b17 (vertedouro) e b29 (cânion), marcados 'VÍDEO SE HOUVER'. Sem vídeo, fica a foto com Ken Burns.", "",
          "## Mídias reais e dados", "| arquivo | blocos | licença/crédito (descrição) | status |", "|---|---|---|---|"]
    for a in arquivos:
        bs = ", ".join(b["id"] for b in out if any(m["arquivo"] == a for m in b["midias"]))
        cred, st = next((v for k, v in LIC.items() if a.startswith(k)), ("", ""))
        L.append(f"| `{a}` | {bs} | {cred} | {st} |")
    L += ["", "## Plano por bloco", "| bloco | t est. | estilo | plano | camadas |", "|---|---|---|---|---|"]
    for b in out:
        L.append(f'| {b["id"]} | {mm(b["t_est"])} | {b["estilo"]} | {b["plano"]} | {" · ".join(b["camadas"])} |')
    L += ["", "## Sensibilidade",
          "Sem vítimas, sem pessoas em sofrimento, sem TV, sem IA no corpo; a cheia de 1983 só por satélite (ou foto histórica com licença, de longe); legendas neutras LUGAR · DATA; nada da manada como cena (piscinas, prédio de N andares, St. Francis, Kakhovka, tempos na ponte, fórmula de 1892)."]
    (R / "STORYBOARD.md").write_text("\n".join(L) + "\n")
    print(len(out), "blocos;", f"{t:.0f} s;", eventos, "eventos;", len(arquivos), "mídias;", "reais em", [mm(x) for x in tf], "gaps", gaps)

if __name__ == "__main__":
    main()
