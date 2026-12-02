# Storyboard do 009 (Em Relevo, temporada Super El Niño, E2: o fogo da Amazônia subiu para o norte): plano por bloco
# -> shared/storyboard.json, shared/cenas.json e STORYBOARD.md. Etapa 1 (02/12/2026). Tempos ESTIMADOS (hook 3,3 pal/s, corpo 2,9 pal/s);
# a etapa 2 amarra cada evento à palavra no Whisper (build_cues do 006/007/008) e grava cues.json.
# Nada aqui é imagem gerada por IA: relevo/satélite com NASA Blue Marble NG (GIBS) + ETOPO/SRTM; focos de calor reais do INPE (CSV do satélite de
# referência AQUA_M-T, ~/cache/tmp/el009/br_2026MM.csv e anuais ref_AAAA.zip; agregados em dados/focos-*.json); chuva NASA GPM IMERG (dados/nasa/);
# rio Branco no satélite NASA HLS + máscara de água NASA/JPL OPERA DSWx-HLS; termômetro do Pacífico NOAA OISST (dados/scripts/oisst_calc.py);
# imagens de satélite reais (NASA Earth Observatory, domínio público; Copernicus Sentinel-2/Pierre Markuse CC BY 2.0); fotos reais com licença
# conferida por arquivo (a baixar na etapa 2). Créditos SÓ na descrição; na tela só LUGAR · DATA.
# Estilos (visual v2 do 002/005–008): A = satélite (Blue Marble + relevo), B = relevo editorial (navy) para dado/rótulo,
# G = dado de satélite sobre o relevo (focos INPE em brasa; IMERG laranja × azul; água OPERA em ciano), doc = papel claro (barras e linhas).
# ASSINATURA 1: A ONDA DO FOGO — os focos reais do INPE caindo no mapa 3D da Amazônia, mês a mês (set → out → nov), com a LINHA DE MANAUS (3°S)
#   e a LINHA DO EQUADOR desenhadas; contador de focos acima da linha (b05–b08, b10–b12, b38–b40). Mesma peça da Thumb A.
# ASSINATURA 2: O RIO QUE ENCOLHEU — rio Branco em Boa Vista no satélite, junho × novembro, água medida em ciano (b01, b25–b27). Mesma peça da Thumb B.
# ASSINATURA 3: O TERMÔMETRO DO PACÍFICO (temporada) — faixa Niño 3.4 no globo + valor do dia (b09).
# Sensibilidade: sem vítimas, sem pessoas em sofrimento, sem animal morto, sem TV; legenda neutra LUGAR · DATA; terras indígenas só como área no mapa.
import json
from pathlib import Path
A = Path(__file__).parent; R = A.parent
bl = {b["id"]: b for b in json.load(open(A / "blocos.json"))}

FC = "dl/fotos-candidatas/"
HLS_JUN = FC + "hls-rio-branco-20260618.jpg"          # NASA HLS (GIBS), 18/06/2026, domínio público
HLS_NOV = FC + "hls-rio-branco-20261125.jpg"          # NASA HLS (GIBS), 25/11/2026, domínio público
DSWX = FC + "dswx-hi-2026-"                           # NASA/JPL OPERA DSWx-HLS, máscara de água (06-18 e 11-25), domínio público
S2 = FC + "sentinel2-roraima-20240222-markuse.jpg"    # Copernicus Sentinel-2, 22/02/2024, processado por Pierre Markuse, CC BY 2.0 (Commons)
EO_RR = FC + "nasa-eo-landsat-roraima-20240223.jpg"   # NASA Earth Observatory, Landsat 9 OLI-2, 23/02/2024, domínio público
S3_RR = FC + "copernicus-s3-roraima-20240221.jpg"     # Copernicus Sentinel-3, 21/02/2024 ("Attribution": crédito na descrição; recortar rótulos/logos)
MODIS_PA = FC + "nasa-modis-aqua-para-20261124.jpg"    # NASA MODIS Aqua cor verdadeira (GIBS), 24/11/2026, domínio público: fumaça sobre o Pará/foz
EO_26 = FC + "nasa-eo-amazonfires-20261012.jpg"       # NASA Earth Observatory, MODIS/Aqua 12/10/2026, domínio público (fumaça Manaus–Santarém–foz)
F_RIO = "dl/fotos/rio-branco-boa-vista-seco.jpg"      # A BAIXAR: foto de chão do leito seco do rio Branco em Boa Vista com gente (Agência Brasil CC BY / Commons / Governo de RR com licença); plano B: HLS_NOV
F_BV = "dl/fotos/boa-vista-orla.jpg"                  # A BAIXAR: Commons, orla/Ponte dos Macuxis em Boa Vista, licença conferida
F_PA = "dl/fotos/para-queimada.jpg"                   # A BAIXAR: Agência Brasil/Agência Gov (CC BY) ou Commons, queimada no oeste do Pará/Santarém, sem pessoas em sofrimento; plano B: EO_26
F_AP = "dl/fotos/macapa-equador.jpg"                  # A BAIXAR: Commons, Marco Zero do Equador em Macapá (licença conferida)
F_LAV = "dl/fotos/lavrado-roraima.jpg"                # A BAIXAR: Commons, lavrado/savana de Roraima na seca (Raposa Serra do Sol/Normandia), sem pessoas identificáveis
F_MAN = "dl/fotos/rio-negro-manaus.jpg"               # A BAIXAR: Commons/Agência Brasil, rio Negro em Manaus com data conferida (orla em vazante)
F_BRIG = "dl/fotos/brigada-roraima.jpg"               # A BAIXAR: Ibama/Prevfogo ou Corpo de Bombeiros de RR, brigada em ação preventiva (CC BY/domínio público), sem vítimas
FOC = "dados/focos-"                                  # dados/focos-inpe.json (mês × UF) e dados/focos-lat.json (latitude) + CSVs brutos do INPE para os pontos
NA = "dados/nasa/"                                    # IMERG out–nov/2026: NORTE e AM (anomalia); RR/AP/PA a gerar na etapa 2
OI = "dados/oisst-009.json"                           # A GERAR na etapa 2 com dados/scripts/oisst_calc.py (P5: 28/11 = +3,60)

# id: (estilo, transição, plano principal, camadas/overlays, mídias [(arquivo, palavra-gatilho, formato)])
S = {
# ---------------- HOOK ----------------
"b01": ("A", "", "Abre na FOTO de chão do leito seco do rio Branco em Boa Vista (gente caminhando na areia, ponte ao fundo), push-in 3 s; na palavra 'régua', a câmera sobe e vira o satélite: o mesmo rio visto de cima (HLS 25/11) com a água medida em ciano, fina.",
        ["cartão BOA VISTA (RR) · 26 NOV 2026", "na palavra 'doze': régua animada 12 CM · MENOR DA HISTÓRIA NA ESTAÇÃO", "na palavra 'janeiro': chip PICO DO FOGO EM RR: JAN–MAR"],
        [(F_RIO, "Boa Vista", "tela cheia 3 s, push-in"), (F_BV, "medição", "foto 2 s: a cidade e a ponte, gente na orla"), (HLS_NOV, "régua", "satélite de cima"), (DSWX + "11-25.png", "régua", "água em ciano")]),
"b02": ("G", "voo para o sudeste, a câmera sobe até ver a Amazônia inteira (whoosh)", "ASSINATURA 1 (estreia): a câmera sobe de Boa Vista até o bloco 3D da Amazônia brasileira (Blue Marble claro + relevo leve); os focos reais de novembro caem como pontos em brasa; a LINHA DE MANAUS (3°S) tracejada acende; PA, AP e RR piscam em contorno branco.",
        ["cartão AMAZÔNIA · NOV 2026", "contador ACIMA DA LINHA DE MANAUS: 12.587 FOCOS · MAIOR DESDE 2003", "carimbos RECORDE sobre PA, AP, RR"],
        [(FOC + "lat.json", "focos", "pontos de nov/2026")]),
"b03": ("G", "", "A câmera desliza para o sul do bloco: MT e RO quase sem pontos (contorno branco + chip ABAIXO DA MÉDIA); volta ao norte cheio de pontos; nas palavras 'Santarém, Macapá, Boa Vista', três pinos acendem. No fim, a camada IMERG (anomalia laranja) cobre o Norte por 2 s.",
        ["chips MT · RO ABAIXO DA MÉDIA", "pinos SANTARÉM · MACAPÁ · BOA VISTA", "na palavra 'noventa e oito': medidor 98% EL NIÑO FORTE OU MUITO FORTE (DEZ–FEV) · INMET"],
        [(EO_26, "Santarém", "satélite real 2 s: fumaça de out/2026"), (NA + "imerg-NORTE-out-nov-anomalia-camada.png", "chuva", "camada 2 s")]),
"b04": ("A", "", "Câmera gira devagar por cima da Amazônia de satélite, de sul para norte (o sentido da onda); a linha do Equador se desenha no topo.",
        ["pergunta: POR QUE O FOGO DA AMAZÔNIA SUBIU PARA O NORTE?", "subtítulo: E ATÉ QUANDO?", "na palavra '2027': seta tracejada para o sul aparece 1 s e some (o loop)"], []),
# ---------------- 1 · O MAPA DE NOVEMBRO ----------------
"b05": ("G", "", "ASSINATURA 1: o mapa de novembro inteiro, pontos em brasa caindo em ondas; legenda de 1 ponto = 1 foco.",
        ["aba 1 · O MAPA DE NOVEMBRO", "contador 21.638 FOCOS · NOV 2026", "chip 2º MAIOR NOVEMBRO DESDE 2003 · INPE (SATÉLITE DE REFERÊNCIA)"],
        [(FOC + "inpe.json", "focos", "total nov")]),
"b06": ("doc", "o mapa encolhe para o canto", "Barras grossas por ano (2003–2026): razão novembro ÷ setembro; quase todas baixas (0,2–0,6) e a de 2026 em brasa, 1,7.",
        ["eixo só com 2003 · 2015 · 2026", "rótulo NOV ÷ SET", "ficha 2026: 1,7×"], [(FOC + "inpe.json", "setembro", "razão por ano")]),
"b07": ("G", "volta ao mapa", "A linha de Manaus (3°S) em destaque; os pontos acima dela ficam em brasa forte, os de baixo em cinza; contador sobe até 12.587; ao lado, a média (6.712) como barra fantasma.",
        ["rótulo LINHA DE MANAUS (3°S)", "contador 12.587 · MAIOR DESDE 2003 · QUASE 2× A MÉDIA"], [(FOC + "lat.json", "linha", "acima de 3°S")]),
"b08": ("G", "", "Zoom em sequência: Pará (contorno + ficha), Amapá, Roraima; depois corte para Mato Grosso com pouquíssimos pontos e duas barras (497 × média 2.838).",
        ["ficha PARÁ · OUT 12.457 · RECORDE", "ficha AMAPÁ · NOV 1.951 · RECORDE", "ficha RORAIMA · OUT E NOV · RECORDE", "barras MT OUT 497 × MÉDIA 2.838"], [(F_PA, "Pará", "inserto 2 s"), (FOC + "inpe.json", "Pará", "por UF")]),
"b09": ("A", "voo longo para oeste por cima dos Andes (sem corte)", "ASSINATURA 3: o globo gira até o Pacífico; a faixa Niño 3.4 se desenha em linha branca e pulsa em brasa (OISST do dia); volta ao Brasil no fim.",
        ["termômetro grande +3,6 °C · 28 NOV 2026", "régua LIMITE DO EL NIÑO: +0,5 °C"], [(OI, "três vírgula seis", "valor do dia")]),
# ---------------- 2 · O FOGO QUE MUDA DE ENDEREÇO ----------------
"b10": ("G", "", "ASSINATURA 1 em animação de calendário: a média 2003–2025 de cada mês (set → out → nov → dez → jan → fev → mar) cai no mapa como nuvem de pontos que anda de sul para norte; o contador de % acima da linha de Manaus muda (7% → 50%); em março, metade acima do Equador.",
        ["aba 2 · O FOGO QUE MUDA DE ENDEREÇO", "relógio de meses no canto (SET … MAR)", "contadores 7 EM 100 → METADE"], [(FOC + "lat.json", "setembro", "% por mês, média")]),
"b11": ("B", "", "Mapa editorial do Norte com faixas de estação seca por latitude (sul: JUN–SET; centro: até NOV; acima do Equador: OUT–MAR), uma seta grande de sul para norte acompanhando a fala.",
        ["faixas SECA JUN–SET · SECA ATÉ NOV · SECA OUT–MAR", "seta A SECA ANDA PARA O NORTE"], [(F_LAV, "Equador", "inserto 2 s: lavrado seco de Roraima")]),
"b12": ("G", "corte", "Lado a lado: setembro médio × setembro de 2026 (pontos acima da linha de Manaus: 7% × 20%); depois novembro médio × novembro de 2026.",
        ["chips SET MÉDIO 7% · SET 2026 20% (3×)", "chip NOV 2026 · QUASE 2× A MÉDIA"], [(FOC + "lat.json", "setembro", "comparação")]),
"b13": ("A", "a câmera sobe para ver o continente e o Pacífico", "Setas brancas de ar subindo sobre o Pacífico quente e descendo sobre o norte/leste da Amazônia (camada desenhada em código, simples); a camada IMERG de anomalia (laranja = abaixo) cobre o Norte; na palavra 'card', miniatura do 002.",
        ["rótulo AR DESCE · MENOS NUVEM", "contador NORTE: 58% DA CHUVA NORMAL (OUT–NOV) · NASA", "card do vídeo 002"], [(MODIS_PA, "nuvem", "satélite real 3 s: céu sem nuvem e fumaça sobre o Pará, 24/11"), (NA + "imerg-NORTE-out-nov-anomalia-camada.png", "satélite", "camada IMERG")]),
"b14": ("B", "", "Ficha simples sobre o mapa: ícone de raio com 1% ao lado, o resto do círculo vazio (sem ilustração de pessoas).",
        ["ficha RAIOS: MENOS DE 1% DOS FOCOS · NASA"], []),
"b15": ("doc", "", "Duas barras grossas: jan–nov 2026 (70 mil) × média 2003–2025 (105 mil); depois o mapa volta com os pontos se deslocando para o norte.",
        ["barras 2026 70 MIL × MÉDIA 105 MIL (JAN–NOV)", "selo O FOGO MUDOU DE ENDEREÇO"], [(FOC + "inpe.json", "janeiro", "totais")]),
# ---------------- 3 · PARÁ E AMAPÁ ----------------
"b16": ("B", "", "Ponte: botão INSCREVA-SE 2 s sobre o mapa; a câmera começa a subir pelo mapa.", ["botão INSCREVA-SE (2 s)"], []),
"b17": ("A", "pouso oblíquo no baixo Amazonas", "Bloco 3D do baixo Amazonas (Santarém → foz) em satélite claro com os focos de out–nov em brasa ao longo do rio; FOTO real de queimada no oeste do Pará por 3 s; volta ao bloco.",
        ["aba 3 · PARÁ E AMAPÁ", "rótulos SANTARÉM · FOZ DO AMAZONAS", "ficha PARÁ · NOV 14.582 × MÉDIA 8 MIL"], [(F_PA, "Pará", "tela cheia 3 s"), (FOC + "inpe.json", "novembro", "PA nov")]),
"b18": ("A", "a câmera segue o vento rio acima", "IMAGEM real da NASA (MODIS, 12/10/2026): a fumaça cinza sobre o rio entre Santarém e Manaus; seta de vento rio acima até o pino de Manaus.",
        ["legenda MANAUS–SANTARÉM · 12 OUT 2026", "fichas AGO −95% · SET −60% DE CHUVA (MANAUS)"], [(EO_26, "fumaça", "satélite real 4 s, push-in")]),
"b19": ("G", "", "Zoom no Amazonas com os pontos de outubro; duas barras: 2.271 × média 1.620; pino em Manaus.",
        ["ficha AMAZONAS · OUT 2.271 × MÉDIA 1.620"], [(FOC + "inpe.json", "Amazonas", "AM out")]),
"b20": ("A", "", "Sobre o bloco do baixo Amazonas, manchas tracejadas das áreas que queimaram em 2015 e 2023 (camada desenhada a partir do mapa da NASA/INPE se houver; senão só rótulo) e os focos de 2026 por cima.",
        ["rótulo AS MESMAS FLORESTAS DE 2015 E 2023 · NASA"], []),
"b21": ("A", "voo para o norte, a linha do Equador passa por baixo", "Bloco 3D do Amapá cortado pela linha do Equador (branca); FOTO real do Marco Zero em Macapá 2 s; pontos de novembro em brasa; barras 1.951 × 772.",
        ["ficha AMAPÁ · NOV 1.951 · RECORDE (2,5× A MÉDIA)"], [(F_AP, "Equador", "inserto 2 s"), (FOC + "inpe.json", "novembro", "AP nov")]),
"b22": ("A", "", "Câmera parada um instante nos três pinos (Santarém, Macapá, Boa Vista), depois começa a subir para Roraima.", ["pergunta ATÉ QUANDO?"], []),
# ---------------- 4 · ACIMA DO EQUADOR ----------------
"b23": ("A", "subida longa até Roraima (whoosh leve)", "Bloco 3D de Roraima (relevo: Monte Roraima e serras ao norte, lavrado claro, floresta ao sul) com a linha do Equador no sul do estado; o estado fica quase todo acima dela.",
        ["aba 4 · ACIMA DO EQUADOR", "rótulo LINHA DO EQUADOR"], []),
"b24": ("doc", "", "Dois calendários de barras lado a lado (focos médios por mês, 2003–2025): Amazonas × Roraima; o de Roraima com o pico em jan–mar (março 637 × outubro 132).",
        ["rótulos MANAUS: CHUVA DEZ–MAI · RORAIMA: SECA OUT–MAR", "ficha MARÇO ≈ 5× OUTUBRO (RR)"], [(FOC + "inpe.json", "pico", "média mensal RR × AM")]),
"b25": ("G", "pouso em Boa Vista", "ASSINATURA 2: o rio Branco em Boa Vista no satélite, tela dividida JUNHO × NOVEMBRO, a água medida em ciano: larga, cobrindo a várzea × canal estreito entre bancos de areia; a divisória desliza da esquerda para a direita (cortina).",
        ["chips JUNHO · NOVEMBRO", "rótulo RIO BRANCO · BOA VISTA"], [(HLS_JUN, "junho", "metade esquerda"), (DSWX + "06-18.png", "junho", "água"), (HLS_NOV, "novembro", "metade direita"), (DSWX + "11-25.png", "novembro", "água")]),
"b26": ("B", "", "Régua do rio animada até 12 cm; ficha de chuva de outubro (18,6 × 67 mm, barras); mapa de RR com 7 municípios hachurados (61 dias sem chuva).",
        ["régua 12 CM · 26 NOV 2026", "barras OUT 18,6 MM × MÉDIA 67", "rótulo 61 DIAS SEM CHUVA (7 MUNICÍPIOS)"], [(F_BV, "Boa Vista", "inserto 2 s")]),
"b27": ("G", "", "O rio fino de novembro volta à tela por 2 s e o calendário de barras de RR aparece por cima, com outubro e novembro de 2026 em brasa acima de todos os anos.",
        ["chip O RIO SECOU ANTES DO PICO DO FOGO", "fichas RR OUT 453 · NOV 525 · RECORDES"], [(HLS_NOV, "rio", "reuso com outro recorte")]),
"b28": ("G", "", "Mapa de RR com os pontos de set–nov/2026; Bonfim, Normandia e Caracaraí com pino; as terras indígenas Raposa Serra do Sol e São Marcos em contorno tracejado (área, sem pessoas); FOTO do lavrado seco 2 s.",
        ["ficha 1.135 FOCOS (1 SET–25 NOV)", "rótulos BONFIM · NORMANDIA · CARACARAÍ", "ficha TERRAS INDÍGENAS: 35,8%"], [(F_LAV, "Raposa", "tela cheia 2 s")]),
"b29": ("B", "", "Linha do tempo horizontal: 15 OUT (proibição) → 30 NOV → +45 DIAS (meados de JAN), em blocos.",
        ["rótulo QUEIMADA PROIBIDA EM RR · 15 OUT → MEADOS DE JAN"], [(F_BRIG, "proibiu", "inserto 2 s")]),
"b30": ("A", "", "Bloco de RR em tom de arquivo (dessaturado) com o rótulo 1997–1998; mancha translúcida grande sobre o estado (representação, sem pretender o contorno exato).",
        ["cartão RORAIMA · 1997–1998", "ficha DEZENAS DE MILHARES DE KM² · INPA"], []),
# ---------------- 5 · O PICO DO FOGO ----------------
"b31": ("A", "corte para o satélite de 2024", "IMAGEM real da NASA (Landsat 9, 23/02/2024): cicatrizes vermelhas e fumaça em Roraima; push-in; barras de fevereiro por ano com 2024 em brasa (2.057).",
        ["aba 5 · O PICO DO FOGO", "legenda RORAIMA · 23 FEV 2024", "ficha FEV 2024: 2.057 FOCOS · 5× A MÉDIA"], [(EO_RR, "fevereiro", "tela cheia 4 s")]),
"b32": ("A", "", "IMAGEM real do Sentinel-2 (22/02/2024), começando no quadro largo (65 km) e fechando até a frente de fogo da Thumb C, com a fumaça branca saindo dela.",
        ["legenda RORAIMA · 22 FEV 2024"], [(S2, "Sentinel", "zoom contínuo 6 s")]),
"b33": ("doc", "", "Barras jan–mar por ano (2003–2026) na Amazônia: 2016 e 2024 em brasa, as mais altas; marcadores EL NIÑO 2015–16 e 2023–24 acima delas; ficha RR ~3×.",
        ["rótulos 2016 · 2024", "ficha RORAIMA JAN–MAR ≈ 3× O NORMAL"], [(FOC + "inpe.json", "janeiro", "jan–mar por ano")]),
"b34": ("B", "", "Mapa de RR com as estradas principais (BR-174, BR-210, BR-401, BR-432; OSM) em linhas finas e os focos de fev/2024 colados nelas.",
        ["rótulo PESQUISA (2017): ESTRADAS + EFEITO DO EL NIÑO"], [(S3_RR, "estrada", "satélite real de fundo 3 s, recortado sem rótulos")]),
"b35": ("B", "", "Medidor de probabilidade (INMET) sobre o mapa do Norte; o rio Branco fino no canto.",
        ["medidor CHUVA ABAIXO DA MÉDIA NO NORTE ATÉ FEV · INMET", "chip RIO BRANCO: NO FUNDO"], []),
# ---------------- 6 · A CHUVA QUE FALTA ----------------
"b36": ("G", "a câmera desce para o Amazonas", "Camada IMERG de anomalia (laranja × azul) sobre o Norte inteiro; contador AMAZONAS 65%; FOTO do rio Negro em Manaus em vazante 3 s com a régua 15,83 M.",
        ["aba 6 · A CHUVA QUE FALTA", "contador AMAZONAS: 65% DA CHUVA NORMAL", "régua RIO NEGRO 15,83 M · 1 DEZ 2026"], [(NA + "imerg-AM-anomalia-camada.png", "satélite", "camada"), (F_MAN, "Negro", "tela cheia 3 s")]),
"b37": ("G", "", "Mesma camada IMERG, câmera sobre Rondônia: laranja (seco) e quase nenhum ponto de fogo por cima; barras 303 × 2.214.",
        ["ficha RONDÔNIA · OUT 303 × MÉDIA 2.214", "rótulo SECO, MAS COM POUCO FOGO"], [(FOC + "inpe.json", "Rondônia", "RO out")]),
# ---------------- A RESPOSTA ----------------
"b38": ("G", "a câmera sobe até ver a Amazônia inteira (volta ao mapa do b02)", "ASSINATURA 1: o calendário da onda em fast-forward (set → nov) com os pontos de 2026 andando para o norte mais cedo que a média (fantasma cinza).",
        ["aba A RESPOSTA", "chips SET 20% (3×) · NOV RECORDE"], [(FOC + "lat.json", "setembro", "2026 × média")]),
"b39": ("G", "", "O mesmo mapa com a camada IMERG por baixo dos pontos; o termômetro do Pacífico pequeno no canto (+3,6 °C); o rio Branco fino aparece em inserto no topo (acima do Equador).",
        ["fichas PACÍFICO +3,6 °C · NORTE 58% DA CHUVA", "rótulo ACIMA DO EQUADOR: SECA ATÉ MARÇO"], [(NA + "imerg-NORTE-out-nov-anomalia-camada.png", "chuva", "camada"), (HLS_NOV, "rio", "inserto")]),
"b40": ("A", "a câmera gira para o sul", "Pagamento do loop: seta grande tracejada do norte de volta para o sul da Amazônia e o Paraguai; o sul acende em laranja translúcido com o rótulo AGO–SET 2027 (previsão NASA).",
        ["rótulo PICO DO RISCO NO SUL DA AMAZÔNIA · AGO–SET 2027 · NASA"], []),
"b41": ("B", "", "Fecho útil sobre o mapa do Norte: ficha da proibição em RR até meados de janeiro; ícone de telefone 193 (SVG); 'manda este vídeo' com pinos de Boa Vista, Macapá e Santarém.",
        ["ficha QUEIMADA PROIBIDA EM RR ATÉ MEADOS DE JAN", "ficha FOGO FORA DE CONTROLE: 193", "tela final com o vídeo 002"], [(F_BRIG, "fogo", "reuso 2 s com outro recorte")]),
}

def main():
    ids = list(bl)
    falta = [i for i in ids if i not in S]; sobra = [i for i in S if i not in bl]
    assert not falta and not sobra, (falta, sobra)
    t = 0.4; out = []; cenas = []
    for i in ids:
        x = bl[i]; w = len(x["fala"].split()); r = 3.3 if x["marcha"] == 1 else 2.9; d = w / r + 0.6
        est, tr, plano, camadas, midias = S[i]
        out.append({"id": i, "cap": x["cap"], "t_est": round(t, 1), "dur_est": round(d, 1), "estilo": est, "transicao": tr,
                    "plano": plano, "camadas": camadas, "midias": [{"arquivo": a, "gatilho": g, "formato": f} for a, g, f in midias]})
        cenas.append({"bloco": i, "tipo": "mapa" if est in "ABG" else est, "estilo": est, "descricao": plano})
        for a, g, f in midias:
            cenas.append({"bloco": i, "tipo": "foto" if a.startswith("dl/") else "dado", "arquivo": a, "gatilho": g, "formato": f})
        t += d
    json.dump({"_doc": "Etapa 1: plano por bloco (tempos estimados). A etapa 2 converte em cues.json amarrado ao Whisper.",
               "duracao_est_s": round(t, 1), "blocos": out}, open(A / "storyboard.json", "w"), ensure_ascii=False, indent=1)
    json.dump({"_doc": "Lista plana de planos/mídias (nenhuma imagem de IA; dados INPE/NASA/NOAA, satélite NASA/Copernicus, fotos com licença conferida).", "cenas": cenas},
              open(A / "cenas.json", "w"), ensure_ascii=False, indent=1)
    arquivos = sorted({m["arquivo"] for b in out for m in b["midias"]})
    reais = [a for a in arquivos if a.startswith("dl/")]
    est = {k: sum(b["dur_est"] for b in out if b["estilo"] == k) for k in ("A", "B", "G", "doc")}
    eventos = sum(1 + len(b["camadas"]) + len(b["midias"]) for b in out)
    tf = [b["t_est"] for b in out if any(m["arquivo"].startswith("dl/") for m in b["midias"])]
    gaps = [round(y - x) for x, y in zip(tf, tf[1:])]
    L = ["# Storyboard: Em Relevo 009 (Super El Niño: o fogo da Amazônia subiu para o norte)", "",
         f"Etapa 1 (02/12/2026). Fonte: `shared/storyboard.py` → `shared/storyboard.json`, `shared/cenas.json` (regenere com `python3 shared/storyboard.py`). "
         f"Duração estimada **~{int(t//60)}:{int(t%60):02d}**; {len(out)} blocos; ~{eventos} eventos visuais (~{eventos/(t/60):.0f}/min, alvo 2–4 s por evento); "
         f"tempo por estilo: A {est['A']:.0f} s · B {est['B']:.0f} s · G {est['G']:.0f} s · doc {est['doc']:.0f} s. **Zero imagem de IA**; {len(arquivos)} mídias/dados distintos, {len(reais)} imagens reais (satélite + fotos); custo de imagem US$ 0.",
         f"Imagem real (foto ou satélite real) nos tempos ~{', '.join(f'{int(x//60)}:{int(x%60):02d}' for x in tf)} (maior intervalo ~{max(gaps) if gaps else 0} s; regra da temporada: imagem real a cada ≤ 60–90 s).", "",
         "## Linguagem visual (a do 002/005–008, visual v2)",
         "- **A = satélite** (Blue Marble + relevo ETOPO/SRTM) para lugar e impacto; **B = relevo editorial** (navy) para dado e rótulo; **G = dado de satélite sobre o relevo** (focos INPE em brasa, IMERG laranja × azul, água OPERA em ciano); **doc = papel claro** para barras.",
         "- Câmera sempre em movimento até 2:00 (regra da temporada); trocas A↔B só no corte; cada evento amarrado à palavra (gatilho) na etapa 2. Legenda só LUGAR · DATA; créditos só na descrição.", "",
         "## Assinaturas e fio condutor",
         "1. **A onda do fogo** (b02–b08, b10, b12, b38–b39): os focos reais do INPE (satélite de referência) caindo no bloco 3D da Amazônia, com a LINHA DE MANAUS (3°S) e a LINHA DO EQUADOR; o calendário mês a mês (média 2003–2025 em cinza × 2026 em brasa). Mesma peça da Thumb A.",
         "2. **O rio que encolheu** (b01, b25, b27, b39): rio Branco em Boa Vista no satélite NASA HLS, junho × novembro, com a água medida pelo OPERA DSWx em ciano. Mesma peça da Thumb B.",
         "3. **O termômetro do Pacífico** (b09, b39): a faixa Niño 3.4 no globo + o valor do dia (peça da temporada, do 008).",
         "4. **O pico do fogo de 2024** (b31–b32): Landsat (NASA EO) e Sentinel-2 de Roraima em fevereiro de 2024; o zoom do b32 termina no quadro da Thumb C.", "",
         "## Peças novas (prioridade; simplifique de baixo para cima se faltar tempo)",
         "1. **Mapa de pontos do INPE** no bloco 3D (CSV bruto: `~/cache/tmp/el009/br_2026MM.csv` filtrado em AQUA_M-T + bioma Amazônia; a média mensal 2003–2025 a partir dos `ref_AAAA.zip`; agregados em `dados/focos-inpe.json` e `dados/focos-lat.json`; scripts em `dados/scripts/`). Exportar um JSON leve de pontos por mês (lat/lon arredondados a 0,1°) para o Remotion.",
         "2. **Rio Branco jun × nov** com a máscara OPERA (código em `embalagem/kit/previas.py b`; arquivos em `dl/fotos-candidatas/`). Trocar 18/06 por 03/06 ou 23/06 se houver data sem nuvem (pedido do crivo r3).",
         "3. **Barras/calendários** (nov÷set por ano; jan–mar por ano; meses RR × AM; totais jan–nov) a partir de `dados/focos-inpe.json`.",
         "4. **Camadas IMERG**: NORTE e AM já geradas (`dados/nasa/`); gerar RR/AP/PA na etapa 2 (`tools/nasa_chuva.py --bbox=… --anomalia --mascara`; o GES DISC recusou conexão em 02/12 à noite).",
         "5. Termômetro do Pacífico: reaproveitar a peça do 008 com `dados/scripts/oisst_calc.py` (gera `dados/oisst-009.json` no dia da voz).", "",
         "## Mídias reais e dados", "| arquivo | blocos | licença/crédito (descrição) | status |", "|---|---|---|---|"]
    lic = {HLS_JUN: ("NASA HLS via GIBS (domínio público)", "baixada"), HLS_NOV: ("NASA HLS via GIBS (domínio público)", "baixada"),
           DSWX: ("NASA/JPL OPERA DSWx-HLS via GIBS (domínio público)", "baixada"),
           S2: ("Contains modified Copernicus Sentinel data [2024], processed by Pierre Markuse — CC BY 2.0 (Wikimedia Commons)", "baixada (9930 px)"),
           EO_RR: ("NASA Earth Observatory / Landsat 9 (domínio público)", "baixada"), S3_RR: ("European Union, Copernicus Sentinel-3 imagery (atribuição)", "baixada; recortar rótulos/logos"),
           EO_26: ("NASA Earth Observatory / MODIS Aqua (domínio público)", "baixada"), MODIS_PA: ("NASA MODIS Aqua via GIBS/Worldview (domínio público)", "baixada"),
           F_RIO: ("Agência Brasil (CC BY) / Commons / Governo de RR — licença a conferir", "A BAIXAR (plano B: satélite HLS de 25/11)"),
           F_BV: ("Commons — licença a conferir", "A BAIXAR"), F_PA: ("Agência Brasil/Agência Gov (CC BY) ou Commons — licença a conferir", "A BAIXAR (plano B: NASA EO 12/10)"),
           F_AP: ("Commons — licença a conferir", "A BAIXAR"), F_LAV: ("Commons — licença a conferir", "A BAIXAR"),
           F_MAN: ("Commons/Agência Brasil — data e licença a conferir", "A BAIXAR"), F_BRIG: ("Ibama/Prevfogo ou CBMRR — licença a conferir", "A BAIXAR"),
           FOC: ("INPE, Programa Queimadas (dados abertos)", "gerado"), NA: ("NASA GPM IMERG (GES DISC), domínio público", "gerado (NORTE, AM)"),
           OI: ("NOAA OISST v2.1 (NCEI/PSL), domínio público", "A GERAR no dia da voz")}
    for a in arquivos:
        bs = ", ".join(b["id"] for b in out if any(m["arquivo"] == a for m in b["midias"]))
        cred, st = next((v for k, v in lic.items() if a.startswith(k)), ("", ""))
        L.append(f"| `{a}` | {bs} | {cred} | {st} |")
    L += ["", "## Plano por bloco", "| bloco | t est. | estilo | plano | camadas |", "|---|---|---|---|---|"]
    for b in out:
        L.append(f'| {b["id"]} | {int(b["t_est"]//60)}:{int(b["t_est"]%60):02d} | {b["estilo"]} | {b["plano"]} | {" · ".join(b["camadas"])} |')
    L += ["", "## Sensibilidade",
          "Sem vítimas, sem pessoas em sofrimento, sem animal morto (nada de botos/peixes), sem TV; fotos de fogo sem pessoas; terras indígenas só como área tracejada no mapa (nada de foto de comunidade); legendas neutras LUGAR · DATA."]
    (R / "STORYBOARD.md").write_text("\n".join(L) + "\n")
    print(len(out), "blocos;", f"{t:.0f} s;", eventos, "eventos;", len(arquivos), "mídias;", "reais em", tf, "gaps", gaps)

if __name__ == "__main__":
    main()
