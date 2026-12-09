# Storyboard do 011 (Em Relevo, temporada Super El Niño, E4: duas réguas e um mapa de chuva): plano por bloco
# -> shared/storyboard.json, shared/cenas.json e STORYBOARD.md. Etapa 1 (09/12/2026). Tempos ESTIMADOS (hook 3,3 pal/s, corpo 2,9 pal/s);
# a etapa 2 amarra cada evento à palavra no Whisper (build_cues do 006–010) e grava cues.json.
# Nada aqui é imagem gerada por IA: satélite Copernicus Sentinel-2 (Commons, "Attribution"); relevo/satélite NASA Blue Marble NG (GIBS);
# anomalia da água NOAA OISST (cálculo nosso, dados/reguas-011.json + glob do dia); chuva NASA GPM IMERG (dados/nasa/, nosso); índices
# NOAA CPC (dados/noaa/); fotos reais NOAA Photo Library (domínio público / CC BY 2.0), AEN-PR (CC0, do 008), Agência Brasil (CC BY 3.0 BR);
# documentos públicos (NWS PNS 26-05, boletim CPC 12/11/2026, Painel El Niño nº 6, artigos). Créditos SÓ na descrição; na tela só LUGAR · DATA.
# Estilos (visual v2 do 002/005–010): A = satélite (Blue Marble + relevo), B = relevo editorial (navy) para dado/rótulo,
# G = dado sobre o relevo (OISST em brasa; IMERG marrom × verde-água), doc = papel claro (réguas, tabelas, documento).
# ASSINATURA 1: AS DUAS RÉGUAS — duas réguas verticais lado a lado em papel claro (ONI à esquerda, RONI à direita), com as marcas de
#   1982/83, 1997, 2015, 2023 e 2026 (b06–b07, b16–b18, b24, b26, b33). 2026 sobe até o topo na da esquerda e para em 4º na da direita.
# ASSINATURA 2: O MAPA MARROM DO RS — IMERG out+nov 2026, diferença da média (marrom = abaixo, verde-água = acima), o RS em silhueta com
#   contorno (b02, b09–b10, b28, b36). É a imagem da Thumb C, no gradiente real e simétrico (condição do crivo r3).
# ASSINATURA 3: AS DUAS LEITURAS DO MESMO DIA — o Pacífico de 07/12/2026 em duas faixas (anomalia × anomalia − piso), b20–b22, b34. É a
#   imagem da Thumb A (embalagem/kit/previas_r2.py thumb_a), aqui com legenda e animação do desconto.
# ASSINATURA 4: O TERMÔMETRO DO PACÍFICO (temporada) — faixa Niño 3.4 no globo + valor do dia (b05).
# Sensibilidade: sem vítimas, sem pessoas em sofrimento, sem TV; enchente de 2023 de longe (satélite, rua alagada sem close); legenda LUGAR · DATA.
import json
from pathlib import Path
A = Path(__file__).parent; R = A.parent
bl = {b["id"]: b for b in json.load(open(A / "blocos.json"))}

S2 = "dl/commons/copernicus-2023-11-20.jpg"          # Copernicus Sentinel-2 20/11/2023 (Commons, "Attribution"; "European Union, Copernicus Sentinel-2 imagery") — baixada (5551 px)
F_POA = "dl/fotos/porto-alegre-cheia-nov2023.jpg"    # A BAIXAR: Agência Brasil nov/2023, cheia do Guaíba/ilhas de Porto Alegre ou Eldorado do Sul, gente de longe/de costas, sem vítimas (CC BY 3.0 BR); plano B: recorte de perto do Sentinel
F_BOIA = "dl/boias/c2.jpg"                           # NOAA Photo Library Wea03361: boia TAO "NOAA TAO" no convés (domínio público) — baixada (1280 px)
F_BOIA2 = "dl/boias/c1.jpg"                          # Commons TAO-NOPP-mooring-afloat-september-1998 (domínio público), boia no mar — baixada (472 px: só inserto)
F_BOIA3 = "dl/boias/c6.jpg"                          # Commons "NOAA buoy (Wea04312)", boia TAO no Pacífico perto do Equador ao entardecer (CC BY 2.0, NOAA) — baixada (1280 px)
F_PIT = "../008-el-nino-pacifico-passou-1997-2015/dl/fotos-candidatas/01-pitanga-aereo-cheia-2.jpg"   # AEN-PR, Pitanga 05/11/2026 (CC0, LICENCAS.md do 008) — baixada
F_PIT2 = "../008-el-nino-pacifico-passou-1997-2015/dl/fotos-candidatas/06-pitanga-rio-cheio-ceu-cinza.jpg"  # idem — baixada
F_AM = "dl/fotos/amazonas-seca-2026.jpg"             # A BAIXAR: Agência Brasil/Agência Gov (CC BY), estiagem no Amazonas out–nov/2026 (rio baixo, barcos), data conferida; NUNCA Rio Negro 2023 (anedota da manada); plano B: GIBS MODIS
F_RS26 = "dl/fotos/rs-primavera-2026.jpg"            # A BAIXAR: Agência Brasil/Commons, Porto Alegre/Guaíba em nível normal out–nov/2026 (orla, dia comum), data conferida; plano B: Sentinel-2 nov/2026 do mesmo recorte (Copernicus Browser, nuvem < 20%)
DOC_PNS = "dl/docs/pns26-05_Relative_ONI.pdf"        # A BAIXAR: NWS PNS 26-05 (13/01/2026), documento público
DOC_CPC = "dados/noaa/ensodisc.html"                 # boletim CPC 12/11/2026 — baixado (render da página em papel claro, trechos grifados por cor, sem "documento grifado" de outro canal)
DOC_ART = "dl/docs/artigos-f7.png"                   # A GERAR: 1ª página dos dois artigos (ERL 2021 é CC BY; J. Climate 2024: só título/autores/revista, sem corpo)
PAINEL = "dl/docs/painel-el-nino-6.pdf"              # A BAIXAR: Painel El Niño nº 6 (gov.br/INPE), página da previsão dez–fev
NO = "dados/noaa/"; NA = "dados/nasa/"; RG = "dados/reguas-011.json"; OI = "dados/oisst-011-dia.json"   # OI: A GERAR no dia da voz (baixa_011.sh + reguas_011.py)

# id: (estilo, transição, plano principal, camadas/overlays, mídias [(arquivo, palavra-gatilho, formato)])
S = {
# ---------------- HOOK (chão do Sul) ----------------
"b01": ("A", "", "Abre no SATÉLITE Sentinel-2 de 20/11/2023, recorte de perto do baixo Jacuí e da borda de Porto Alegre, push-in lento 4 s (água barrenta em ciano suave só no fim, por máscara); na palavra 'cidade', corte seco para a FOTO de chão da cheia de nov/2023 (gente de longe).",
        ["cartão PORTO ALEGRE · 20 NOV 2023"],
        [(S2, "Porto Alegre", "tela cheia 4 s, push-in"), (F_POA, "cidade", "tela cheia 2,5 s")]),
"b02": ("G", "voo: a câmera sobe do Jacuí até ver o RS inteiro (whoosh)", "ASSINATURA 2 (estreia): o RS em silhueta sobre o relevo claro; a camada IMERG out+nov/2026 se pinta (marrom no centro e no sul, verde-água na faixa norte); na palavra '2023', a camada de 2023 cruza 2 s (quase todo verde-água) e volta.",
        ["cartão RIO GRANDE DO SUL · OUT–NOV 2026", "na palavra 'Pacífico': termômetro pequeno +2,73 no canto (régua tradicional)", "fichas 2026: 81% · 2023: 194% DO NORMAL"],
        [(NA + "imerg-RS-2026-anomalia-camada.png", "Rio Grande do Sul", "camada"), (NA + "imerg-RS-2023-anomalia-camada.png", "2023", "camada 2 s")]),
"b03": ("doc", "corte seco com 0,5 s sem trilha", "ASSINATURA 1 em prévia: duas réguas verticais em papel claro, sem números; a marca de 2026 sobe até o topo da esquerda e para abaixo de outra marca na direita (1 s cada).",
        ["selo NOAA", "na palavra 'você': dois chips O MAIOR DA HISTÓRIA? · A MAIOR CHUVA NO SUL?"], []),
"b04": ("A", "", "Câmera gira devagar do Pacífico (Blue Marble claro) até o Sul do Brasil, sem corte.",
        ["pergunta: É OU NÃO É O MAIOR?", "na palavra 'duas': as duas réguas piscam 1 s", "na palavra 'mapa': silhueta do RS marrom aparece 1 s e some (o loop)"], []),
# ---------------- 1 · O TERMÔMETRO ANTIGO ----------------
"b05": ("A", "voo longo para oeste até o Pacífico", "FOTO real da boia TAO da NOAA no convés (2 s), depois ASSINATURA 4: o globo no Pacífico; a caixa Niño 3.4 se desenha em branco e pulsa em brasa (OISST do dia).",
        ["aba 1 · O TERMÔMETRO ANTIGO", "termômetro grande +3,80 °C · 01 DEZ 2026 (atualizar no dia)", "chips 1982 2,76 · 1997 2,58 · 2015 3,29 (diário)"],
        [(F_BOIA, "mede a água", "inserto 2 s"), (OI, "três vírgula oitenta", "valor do dia")]),
"b06": ("doc", "o globo encolhe para o canto", "ASSINATURA 1 (régua da esquerda): régua ONI em papel claro, 0 a 3; a média de três meses se forma de três termômetros pequenos que viram um ponto; a marca 2026 sobe até 2,73.",
        ["rótulo ONI · RÉGUA TRADICIONAL DA NOAA", "marca 2026 · SET–NOV: 2,73", "selo DESDE 1950"], [(NO + "oni.ascii.txt", "dois vírgula setenta e três", "valor")]),
"b07": ("doc", "", "Na mesma régua, as marcas antigas acendem uma a uma abaixo de 2026 (2015, 1997, 1982); 2023 aparece em cinza mais baixo.",
        ["marcas 2015 2,59 · 1997 2,37 · 1982 2,14", "selo O MAIOR DESDE 1950 (RÉGUA TRADICIONAL)"], [(NO + "oni.ascii.txt", "dois mil e quinze", "valores")]),
"b08": ("A", "corte para o satélite claro", "Câmera desce do Pacífico ao Sul do Brasil em Blue Marble claro; calendário pequeno com OUT–NOV em destaque.",
        ["chip PRIMAVERA: OUT–NOV", "pergunta FOI?"], [(F_POA, "primavera chuvosa", "inserto 2,5 s, outro recorte (lembra o hook)")]),
# ---------------- 2 · TRÊS PRIMAVERAS NO SUL ----------------
"b09": ("G", "", "ASSINATURA 2 inteira: o RS em silhueta com a camada IMERG out+nov/2026 no gradiente real e simétrico; legenda simples marrom = abaixo da média · verde-água = acima; a câmera passa do sul para a faixa norte.",
        ["aba 2 · TRÊS PRIMAVERAS NO SUL", "selo CHUVA · OUT–NOV 2026 × MÉDIA 2001–2020 · NASA", "legenda ABAIXO / ACIMA DA MÉDIA"], [(NA + "imerg-RS-2026-anomalia-camada.png", "marrom", "camada")]),
"b10": ("doc", "o mapa vira canto", "Três barras horizontais em papel claro, uma por primavera (2015 · 2023 · 2026), crescendo até a % do normal, com a linha tracejada NORMAL = 100%; na palavra '2023', inserto do Sentinel-2 de 20/11/2023 2 s.",
        ["barras RS: 2015 156% · 2023 194% · 2026 81%", "linha NORMAL 100%"], [(NA + "imerg-RS-2026.json", "oitenta e um", "valores"), (S2, "dois mil e vinte e três", "inserto 2 s, outro recorte")]),
"b11": ("doc", "", "As barras ganham uma segunda linha: Santa Catarina.",
        ["barras SC: 2015 148% · 2023 223% · 2026 126%"], [(NA + "imerg-SC-2026.json", "Santa Catarina", "valores")]),
"b12": ("G", "volta ao mapa: os três estados do Sul", "Os três estados (IMERG SUL out+nov/2026): o PR em verde-água forte; pino no centro-sul do PR (máximo de 2026) e pino fantasma no Alto Uruguai (máximo de 2023); terceira linha de barras PR; inserto da foto AEN de Pitanga.",
        ["barras PR: 2015 154% · 2023 158% · 2026 172%", "pino CENTRO DA CHUVA 2026", "pino CENTRO DA CHUVA 2023 (ALTO URUGUAI)", "cartão PITANGA (PR) · 05 NOV 2026"], [(NA + "imerg-SUL-2026-anomalia-camada.png", "Paraná", "camada"), (F_PIT, "Paraná", "inserto 2,5 s")]),
"b13": ("B", "", "Relevo editorial navy do Sul; miniaturas dos vídeos 008 e 010 entram no canto (cards).",
        ["card 008 (o Pacífico que passou 1997 e 2015)", "card 010 (o calor que parou antes de São Paulo)"], [(F_PIT2, "Paraná alagado", "inserto 1,5 s")]),
"b14": ("G", "voo longo para o norte (sem corte)", "Câmera sobe até o Amazonas; camada IMERG AM out+nov/2026 em marrom; FOTO da estiagem 2026 no Amazonas.",
        ["ficha AMAZONAS 2026: 65% · 2015: 66%", "cartão AMAZONAS · OUT 2026 (data conferida)"], [(NA + "imerg-AM-2026-anomalia-camada.png", "Amazonas", "camada"), (F_AM, "seca", "inserto 2,5 s")]),
"b15": ("G", "volta ao Sul", "Os três estados de novo, 2026: o PR verde-água, o RS marrom; as duas réguas aparecem pequenas no canto, a da direita pisca.",
        ["chips PARANÁ: MAIS CHUVOSA DAS TRÊS · RS: ABAIXO DO NORMAL", "na palavra 'oficialmente': régua RONI pisca"], [(NA + "imerg-SUL-2026-anomalia-camada.png", "Paraná", "camada")]),
# ---------------- 3 · A RÉGUA DA NOAA ----------------
"b16": ("doc", "corte com flash branco curto", "DOCUMENTO: a página do NWS PNS 26-05 (13/01/2026) em papel claro, push-in no trecho 'effective February 1, 2026' (realce por cor, sem marca-texto amarelo); depois a régua da direita (RONI) entra ao lado da ONI.",
        ["aba 3 · A RÉGUA DA NOAA", "cartão NOAA · 1º FEV 2026", "rótulo RONI · ÍNDICE RELATIVO", "fórmula visual CAIXA DO PACÍFICO − FAIXA TROPICAL"], [(DOC_PNS, "fevereiro", "documento 3 s")]),
"b17": ("doc", "", "ASSINATURA 1 completa: as duas réguas lado a lado; a marca 2026 desliza da esquerda (2,73) para a direita (2,15), com um traço ligando as duas.",
        ["2,73 → 2,15 · SET–NOV 2026"], [(NO + "RONI.ascii.txt", "dois vírgula quinze", "valor")]),
"b18": ("doc", "", "Na régua da direita, as marcas antigas acendem ACIMA de 2026 (1983 2,40 · 1997 2,28 · 2015 2,25); 2026 ganha o selo 4º; na meia oração da Austrália, selo pequeno BoM.",
        ["marcas 1983 2,40 · 1997 2,28 · 2015 2,25", "selo 2026: 4º DESDE 1950 · POR ENQUANTO", "selo AUSTRÁLIA (BoM) · 24 NOV: ABAIXO DE 1982-83"], [(NO + "RONI.ascii.txt", "dois vírgula quarenta", "valores")]),
"b19": ("A", "a câmera sai das réguas para o globo inteiro", "CTA ponte: o globo claro gira mostrando a faixa tropical inteira (20°S–20°N) levemente laranja; botão de inscrição 2 s.",
        ["botão INSCREVA-SE (2 s)", "faixa 20°S–20°N desenhada"], []),
# ---------------- 4 · O PISO DOS TRÓPICOS ----------------
"b20": ("G", "", "ASSINATURA 3: o Pacífico de 07/12/2026 em duas faixas (Blue Marble claro + OISST ≥ 2 °C em brasa); a de cima como é; na palavra 'descontando', a de baixo perde o piso e a mancha encolhe para o leste (animação de 2 s); inserto da boia TAO no Pacífico ao entardecer.",
        ["aba 4 · O PISO DOS TRÓPICOS", "rótulos COMO É · MENOS O PISO DOS TRÓPICOS", "cartão PACÍFICO · 07 DEZ 2026"], [(OI, "sete de dezembro", "anomalia global do dia"), (F_BOIA3, "Pacífico", "inserto 2 s")]),
"b21": ("doc", "", "Escada de cinco degraus em papel claro, um por El Niño (1982, 1997, 2015, 2023, 2026), subindo com o valor do piso; o de 2026 em laranja.",
        ["degraus 1982 +0,22 · 1997 +0,50 · 2015 +0,79 · 2023 +0,94 · 2026 +1,53 °C", "selo PISO = MÉDIA 20°S–20°N · CÁLCULO NOSSO · NOAA"], [(RG, "piso", "valores")]),
"b22": ("doc", "", "Barra empilhada de 2026: embaixo o piso (cinza, 1,53), em cima o El Niño (laranja) até 3,8; ao lado, a barra de 1982 com piso fino.",
        ["barra 2026: PISO + EL NIÑO", "barra 1982: PISO FINO"], [(RG, "piso", "valores")]),
"b23": ("doc", "", "DOCUMENTOS: título, autores e revista dos dois artigos (2021 ERL, 2024 J. Climate) entram como fichas; depois, ilustração simples do contraste: Pacífico laranja × resto da faixa tropical, com as nuvens de chuva tropical (ícones) seguindo o contraste.",
        ["fichas VAN OLDENBORGH ET AL. 2021 · ERL", "L'HEUREUX ET AL. 2024 · J. CLIMATE", "rótulo A CHUVA TROPICAL SEGUE O CONTRASTE"], [(DOC_ART, "estudos", "fichas 3 s")]),
"b24": ("doc", "", "As duas réguas com a marca de 2023: 1,99 na esquerda (quase na faixa MUITO FORTE), 1,42 na direita (faixa MODERADO); faixas de cor ao lado das réguas.",
        ["2023: 1,99 → 1,42", "faixas MODERADO 1,0–1,5 · FORTE 1,5–2,0 · MUITO FORTE ≥ 2,0"], [(NO + "RONI.ascii.txt", "um vírgula quarenta e dois", "valores")]),
# ---------------- 5 · SUPER? ----------------
"b25": ("doc", "corte seco com 0,5 s sem trilha", "DOCUMENTO: o boletim CPC de 12/11/2026 em papel claro; a câmera desce pelo texto; uma lupa procura 'super' e não acha (0 resultados); realce em 'strong-to-very strong' e '79%'.",
        ["aba 5 · SUPER?", "cartão BOLETIM NOAA · 12 NOV 2026", "chip 'SUPER': 0 VEZES", "chip FORTE A MUITO FORTE · > 79% ATÉ MARÇO"], [(DOC_CPC, "boletim", "documento 4 s")]),
"b26": ("doc", "", "Régua RONI com a linha HISTÓRICO em 2,5 acima de todas as marcas; 2026 em 2,15 abaixo; chip de probabilidade.",
        ["linha HISTÓRICO: 2,5", "chip ~60% (OUT–DEZ / NOV–JAN) · NOAA 12/11"], [(DOC_CPC, "histórico", "trecho realçado 2 s")]),
"b27": ("doc", "", "Gráfico de linhas diárias (nossa conta relativa) 1982, 1997, 2015 e 2026, de outubro a fevereiro; 2026 cruza a de 1997; a seta da régua oficial 2,15 → 2,5.",
        ["picos 1982 2,57 · 2015 2,50 · 2026 2,33 · 1997 2,13", "selo CONTA NOSSA (SEM AJUSTE OFICIAL)", "seta 2,15 → 2,5"], [(RG, "conta diária", "séries")]),
# ---------------- 6 · O QUE O NÚMERO NÃO DIZ ----------------
"b28": ("G", "voo de volta ao Sul", "Tela dividida: à esquerda o Sentinel-2 de 20/11/2023 (cheia) com as fichas 2023 (1,99 · 1,42 · 194%); à direita o RS marrom de 2026 (2,73 · 2,15 · 81%); se a etapa 2 achar, foto do Guaíba em nível normal em 2026.",
        ["aba 6 · O QUE O NÚMERO NÃO DIZ", "fichas 2023: 1,99 · 1,42 · CHUVA 194%", "fichas 2026: 2,73 · 2,15 · CHUVA 81%"], [(S2, "dois mil e vinte e três", "metade da tela"), (NA + "imerg-RS-2026-anomalia-camada.png", "dois mil e vinte e seis", "metade da tela"), (F_RS26, "abaixo do normal", "inserto 2 s (opcional)")]),
"b29": ("doc", "", "Trecho do boletim CPC realçado: 'higher, though not guaranteed' com a tradução em legenda.",
        ["MAIS PROVÁVEIS, MAS NÃO GARANTIDOS · NOAA 12/11"], [(DOC_CPC, "garantidos", "trecho 3 s")]),
"b30": ("G", "", "Os três estados do Sul em três mapas IMERG out+nov (2015 · 2023 · 2026), lado a lado, mesma escala; um pino no máximo de cada ano acende em sequência (sul do RS → Alto Uruguai → centro-sul do PR).",
        ["rótulos 2015 · 2023 · 2026", "pinos SUL DO RS · ALTO URUGUAI · CENTRO-SUL DO PR"], [(NA + "imerg-SUL-2015-anomalia-camada.png", "dois mil e quinze", "camada"), (NA + "imerg-SUL-2023-anomalia-camada.png", "Alto Uruguai", "camada"), (NA + "imerg-SUL-2026-anomalia-camada.png", "Paraná", "camada")]),
"b31": ("A", "", "FOTO AEN de Pitanga (rio cheio, céu cinza) e, na palavra 'outra', o RS marrom; chip para 'você'.",
        ["chip O TAMANHO NÃO DIZ ONDE"], [(F_PIT2, "encharcar", "tela cheia 2,5 s")]),
"b32": ("doc", "", "DOCUMENTO: a página da previsão dez–fev do Painel El Niño nº 6 em papel claro, push-in no mapa de chuva; chip de probabilidade.",
        ["cartão PAINEL EL NIÑO · BOLETIM 6 · NOV 2026", "chip DEZ–FEV: NORMAL A ACIMA NO SUL E SUDESTE · ABAIXO NO NORTE", "selo PROBABILIDADE PARA A ESTAÇÃO"], [(PAINEL, "Painel", "documento 3 s")]),
# ---------------- A RESPOSTA ----------------
"b33": ("doc", "corte seco com 0,5 s sem trilha", "As duas réguas, completas, lado a lado: à esquerda 2026 no topo (2,73); à direita 2026 em 4º (2,15) com a linha de 1983 (2,40) e a linha HISTÓRICO (2,5) acima; chip 60%.",
        ["aba A RESPOSTA", "TRADICIONAL: SIM · 2,73", "OFICIAL: AINDA NÃO · 2,15 × 2,40", "chip ~60% DE VIRAR (NOAA, NOV)"], []),
"b34": ("G", "", "ASSINATURA 3 de novo: as duas faixas do Pacífico do mesmo dia; rótulos curtos.",
        ["rótulos PACÍFICO + PISO · SÓ O DESTAQUE DO PACÍFICO"], [(OI, "piso", "anomalia do dia")]),
"b35": ("G", "voo do Pacífico ao Sul do Brasil (sem corte)", "Pagamento do loop: o globo gira do Pacífico para o Brasil e para no mapa de chuva (IMERG) do Sul; ícones das três fontes: satélite da NASA, estações do INMET, Painel El Niño.",
        ["chip O TAMANHO: PERGUNTA SOBRE O PACÍFICO", "chip A CHUVA: NO MAPA DA CHUVA", "ícones SATÉLITE · ESTAÇÕES INMET · PAINEL EL NIÑO"], [(NA + "imerg-SUL-2026-anomalia-camada.png", "mapa da chuva", "camada")]),
"b36": ("A", "", "Fecho: tela dividida RS 2023 (Sentinel) × PR 2026 (foto AEN Pitanga); depois ícone de SMS 40199 sobre o mapa do Sul; tela final com os vídeos 008 e 010.",
        ["chips RS: 2023 > 2026 · PR: 2026 > 2023", "ficha CEP POR SMS PARA 40199", "tela final com 008 e 010"], [(S2, "Rio Grande do Sul", "reuso 2 s"), (F_PIT, "Paraná", "reuso 2 s")]),
}

LIC = {S2: ("Copernicus Sentinel-2 (European Union), Commons, \"Attribution\"", "baixada"), "dl/boias/c2": ("NOAA Photo Library (Wea03361), domínio público", "baixada"),
       "dl/boias/c1": ("NOAA/TAO, Commons, domínio público", "baixada"), "dl/boias/c6": ("NOAA Photo Library (Wea04312), Commons, CC BY 2.0", "baixada"),
       "../008-": ("AEN-PR (Agência Estadual de Notícias), CC0 (LICENCAS.md do 008)", "baixada"),
       NO: ("NOAA CPC (ONI, RONI, boletim), domínio público", "baixado"), NA: ("NASA GPM IMERG (GES DISC), domínio público; cálculo nosso", "gerado"),
       RG: ("NOAA OISST v2.1 (NCEI/PSL), cálculo nosso", "gerado"), OI: ("NOAA OISST v2.1 (NCEI/PSL), domínio público", "A GERAR no dia da voz"),
       DOC_PNS: ("NOAA/NWS PNS 26-05, documento público", "A BAIXAR"), DOC_ART: ("van Oldenborgh et al. 2021 (ERL, CC BY); L'Heureux et al. 2024 (J. Climate): só título/autores", "A GERAR"),
       PAINEL: ("Painel El Niño nº 6 (INMET/INPE/ANA/Cemaden/SGB/Sedec/Censipam), documento público", "A BAIXAR"),
       "dl/fotos/": ("Agência Brasil (CC BY 3.0 BR) / Commons — licença a conferir por arquivo", "A BAIXAR (plano B no comentário do arquivo)")}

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
            cenas.append({"bloco": i, "tipo": "foto" if a.startswith(("dl/", "../")) else "dado", "arquivo": a, "gatilho": g, "formato": f})
        t += d
    json.dump({"_doc": "Etapa 1: plano por bloco (tempos estimados). A etapa 2 converte em cues.json amarrado ao Whisper.",
               "duracao_est_s": round(t, 1), "blocos": out}, open(A / "storyboard.json", "w"), ensure_ascii=False, indent=1)
    json.dump({"_doc": "Lista plana de planos/mídias (nenhuma imagem de IA; dados NOAA/NASA, satélite Copernicus Sentinel-2, fotos NOAA/AEN/Agência Brasil com licença conferida, documentos públicos).", "cenas": cenas},
              open(A / "cenas.json", "w"), ensure_ascii=False, indent=1)
    for f in ("storyboard.json", "cenas.json"):
        (R / f).write_text((A / f).read_text())
    arquivos = sorted({m["arquivo"] for b in out for m in b["midias"]})
    reais = [a for a in arquivos if a.startswith(("dl/", "../"))]
    est = {k: sum(b["dur_est"] for b in out if b["estilo"] == k) for k in ("A", "B", "G", "doc")}
    eventos = sum(1 + len(b["camadas"]) + len(b["midias"]) for b in out)
    tf = [b["t_est"] for b in out if any(m["arquivo"].startswith(("dl/", "../", "dados/noaa/ensodisc")) for m in b["midias"])]
    gaps = [round(y - x) for x, y in zip(tf, tf[1:])]
    L = ["# Storyboard: Em Relevo 011 (Super El Niño: duas réguas e um mapa de chuva)", "",
         f"Etapa 1 (09/12/2026). Fonte: `shared/storyboard.py` → `shared/storyboard.json`, `shared/cenas.json` (cópias na raiz; regenere com `python3 shared/storyboard.py`). "
         f"Duração estimada **~{int(t//60)}:{int(t%60):02d}**; {len(out)} blocos; ~{eventos} eventos visuais (~{eventos/(t/60):.0f}/min, alvo 2–4 s por evento); "
         f"tempo por estilo: A {est['A']:.0f} s · B {est['B']:.0f} s · G {est['G']:.0f} s · doc {est['doc']:.0f} s. **Zero imagem de IA**; {len(arquivos)} mídias/dados distintos, {len(reais)} imagens reais (satélite + fotos + documentos); custo de imagem US$ 0.",
         f"Imagem real (foto, satélite ou documento real) nos tempos ~{', '.join(f'{int(x//60)}:{int(x%60):02d}' for x in tf)} (maior intervalo ~{max(gaps) if gaps else 0} s; regra da temporada: imagem real a cada ≤ 60–90 s).", "",
         "## Linguagem visual (a do 002/005–010, visual v2)",
         "- **A = satélite** (Blue Marble + relevo; Sentinel-2) para lugar e impacto; **B = relevo editorial** (navy); **G = dado sobre o relevo** (OISST em brasa; IMERG marrom × verde-água, gradiente real e simétrico da `tools/nasa_chuva.py --anomalia`); **doc = papel claro** para as réguas, barras, escada do piso e documentos.",
         "- Câmera sempre em movimento até 2:00 (regra da temporada); trocas só no corte; cada evento amarrado à palavra (gatilho) na etapa 2. Legenda só LUGAR · DATA; créditos só na descrição.", "",
         "## Assinaturas e fio condutor (é ou não é o maior?)",
         "1. **As duas réguas** (b03, b06–b07, b15–b18, b24, b26, b33): ONI × RONI lado a lado em papel claro, com as marcas de cada El Niño. 2026 no topo da esquerda e em 4º na direita. Peça nova, código puro.",
         "2. **O mapa marrom do RS** (b02, b09–b10, b28, b36): IMERG out+nov 2026, diferença da média, o RS em silhueta (malha IBGE `~/cache/nasa/ibge-ufs.geojson`). É a imagem da Thumb C — **na arte final e no vídeo, gradiente real e simétrico, não a prévia saturada** (condição do crivo r3).",
         "3. **As duas leituras do mesmo dia** (b20–b22, b34): o Pacífico de 07/12/2026 (ou do dia da voz) em duas faixas, como é × menos o piso. É a imagem da Thumb A (`embalagem/kit/previas_r2.py thumb_a`), aqui animada.",
         "4. **O termômetro do Pacífico** (b05): peça da temporada (008–010) com o valor do dia.", "",
         "## Peças novas (prioridade; simplifique de baixo para cima se faltar tempo)",
         "1. **As duas réguas** (Remotion, papel claro): duas escalas 0–3 com marcas animadas (valores de `dados/noaa/oni.ascii.txt` e `RONI.ascii.txt`), faixas MODERADO/FORTE/MUITO FORTE e a linha HISTÓRICO 2,5.",
         "2. **RS/Sul/AM IMERG** já gerados em `dados/nasa/` (camadas georreferenciadas `.png` + `.pgw`); compor sobre o relevo claro com contorno IBGE.",
         "3. **Duas faixas do Pacífico** do dia da voz (`dados/scripts/baixa_011.sh <dia>` + glob do dia; código da `previas_r2.py`).",
         "4. **Escada do piso** e **barras % do normal** (papel claro) a partir de `dados/reguas-011.json` e `dados/nasa/imerg-*.json`.",
         "5. **Documentos**: baixar PNS 26-05, Painel nº 6; renderizar `dados/noaa/ensodisc.html` em papel claro com realce por cor (sem marca-texto amarelo, que é padrão de outro canal).", "",
         "## Mídias reais e dados", "| arquivo | blocos | licença/crédito (descrição) | status |", "|---|---|---|---|"]
    for a in arquivos:
        bs = ", ".join(b["id"] for b in out if any(m["arquivo"] == a for m in b["midias"]))
        cred, st = next((v for k, v in LIC.items() if a.startswith(k)), ("", ""))
        L.append(f"| `{a}` | {bs} | {cred} | {st} |")
    L += ["", "## Plano por bloco", "| bloco | t est. | estilo | plano | camadas |", "|---|---|---|---|---|"]
    for b in out:
        L.append(f'| {b["id"]} | {int(b["t_est"]//60)}:{int(b["t_est"]%60):02d} | {b["estilo"]} | {b["plano"]} | {" · ".join(b["camadas"])} |')
    L += ["", "## Sensibilidade",
          "Sem vítimas, sem pessoas em sofrimento, sem TV; a cheia de 2023 de longe (satélite; foto de chão com gente de longe ou de costas); legendas neutras LUGAR · DATA; nada de Rio Negro 2023 nem RS 2024 (anedotas da manada); foto do Amazonas só de 2026 e com data conferida."]
    (R / "STORYBOARD.md").write_text("\n".join(L) + "\n")
    print(len(out), "blocos;", f"{t:.0f} s;", eventos, "eventos;", len(arquivos), "mídias;", "reais em", tf, "gaps", gaps)

if __name__ == "__main__":
    main()
