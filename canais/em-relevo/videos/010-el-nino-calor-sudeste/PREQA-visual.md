# Pré-QA visual automático

- Alvo: `canais/em-relevo/videos/010-el-nino-calor-sudeste/preqa` · 167 quadros · modelo `claude-sonnet-5-5` · custo US$ 0.399 · `tools/preqa_visual.py`
- Resultado: **REPROVADO (há bloqueante)** · bloqueante 3 · alto 11 · médio 52 · baixo 37
- Confira cada item no quadro (o modelo erra para os dois lados): falso positivo → anote e siga; defeito real → corrija e refaça os stills do trecho.

| Tempo | Quadro | Severidade | Categoria | Problema |
|---|---|---|---|---|
| 0:08 | Q03 `226.png` | medio | elemento_fora | O cartão do termômetro (42,3 °C) ocupa uma área grande à direita e repete a data e o nome da cidade, que já aparecem no rótulo e na legenda. O rótulo 'RONDONÓPOLIS (MT)' está quase encostado na base do cartão. Há risco de poluição visual, mas não chega a encavalar texto. |
| 0:45 | Q15 `1348.png` | medio | moldura | Há uma linha vertical fina e mais clara na borda direita, no extremo do mar. Pode ser uma emenda ou borda do mapa 3D; na dúvida, conferir no render. |
| 0:45 | Q16 `1350.png` | medio | moldura | A mesma linha vertical clara aparece na borda direita, no mar. Pode ser emenda do terreno 3D; conferir no render. |
| 0:55 | Q17 `1650.png` | medio | texto_encavalado | Rótulos BRASÍLIA e GOIÂNIA ficam muito próximos, quase encostados (um logo abaixo do outro, com marcadores colados). Ainda dá para ler, mas fica apertado. O título 'VERÃO 1983' também fica por cima da linha de contorno, o que pode ser só estilo. |
| 1:02 | Q19 `1855.png` | medio | elemento_fora | Gráfico de barras ainda sem nenhuma barra nem valor: só há o título, a linha 'NORMAL ≈ 9–10' e o eixo. A metade superior do quadro fica vazia. Pode ser o início da animação, mas se a cena ficar parada assim há um problema. O fundo bege é intencional (cartão de dados), não é o defeito da faixa. |
| 1:43 | Q28 `3079.png` | medio | texto_encavalado | O rótulo "GOIÂNIA +1,3" no topo está cortado pela borda superior do quadro. Pode ser movimento de câmera em andamento, mas a leitura fica prejudicada. |
| 1:55 | Q31 `3450.png` | medio | texto_encavalado | A legenda "NOROESTE DE SP" tem contorno claro sobre a linha branca do mapa e fica pouco legível. Ela também repete a informação do cartão "LADO QUENTE", e o estilo é diferente dos demais rótulos. |
| 2:00 | Q32 `3606.png` | medio | valor_errado | A faixa superior diz "São Paulo +0,3 °C" em novembro e "estação inteira −0,7 °C". O rótulo "CAPITAL" não traz o valor. O mapa mostra a região de SP com azul em partes e laranja em outras, então os dados parecem divergir do contorno. Vale conferir. |
| 2:05 | Q34 `3750.png` | medio | outro | Quadro idêntico ao Q33 (mesmo t=2:05): tela estática, sem movimento de câmera nem elemento novo, contra a diretriz de dinamismo. Pode ser só a captura duplicada. Metade direita vazia. |
| 2:15 | Q35 `4050.png` | medio | outro | Aos 2:15 o quadro continua idêntico ao de 2:05, com 10 s de cartão estático sobre fundo liso. Fere a regra de 'algo novo a cada 2–3 s' e não mostra mapa 3D. Na dúvida entre estilo e defeito, registrado como médio. |
| 3:05 | Q47 `5550.png` | medio | texto_cortado | Na parte inferior há restos fantasmas e quase invisíveis da legenda ('...AS ND'). Parece crossfade ou saída da legenda, o que é aceitável, mas o texto residual fica sobre a imagem de satélite. Se não for transição, é defeito. |
| 3:25 | Q53 `6150.png` | medio | elemento_fora | A miniatura 'VÍDEO 008 · O PACÍFICO PASSOU DO LIMITE' (com 'ENCOSTOU') aparece no canto superior direito, sobre o mapa. A legenda quebra em duas linhas, com 'LIMITE' sozinho. A miniatura também cobre parte do mapa. Pode ser um card intencional, mas o texto da miniatura é de imagem e o quadro fica poluído, junto com a placa vermelha 'CÉU ABERTO E SOL'. |
| 3:28 | Q54 `6243.png` | medio | fundo/faixa | Fundo bege liso com gradiente. A metade inferior (~33%) e as laterais ficam vazias e o conteúdo se concentra no topo. Os sinais automáticos de faixa uniforme são provavelmente só o gradiente do cartão de dados, que é estilo B. Na dúvida, registro por causa da composição vazia, sem mapa 3D nem câmera em movimento, contra a diretriz do canal. |
| 3:52 | Q60 `6954.png` | medio | moldura | A foto real aparece emoldurada sobre fundo próprio desfocado, com faixas escuras no topo e na base (sinais automáticos de ~10%). Parece fundo desfocado intencional (foto com blur), não faixa preta de IA. Registrado com dúvida entre estilo e defeito. |
| 3:55 | Q61 `7050.png` | medio | elemento_fora | O cartão '37,7 °C' cobre a copa da palmeira e o canto superior direito da foto e invade a borda da imagem. A sobreposição é aceitável, mas o cartão ultrapassa a moldura da foto. |
| 4:02 | Q63 `7274.png` | medio | texto_encavalado | No cartão '4 °C DE DIFERENÇA', a linha 'MÁXIMAS DE SÃO PAULO' quebra e deixa 'PAULO' sozinho na linha de baixo, com quebra feia. O cartão também cobre parte do oceano e do litoral. |
| 4:05 | Q64 `7350.png` | medio | texto_encavalado | Mesma quebra de linha no cartão '4 °C DE DIFERENÇA': 'PAULO' fica órfão na segunda linha do subtítulo. |
| 4:06 | Q65 `7378.png` | medio | texto_encavalado | Na caixa '4 °C DE DIFERENÇA' o subtítulo quebra de forma feia: 'PAULO' sozinho na segunda linha, e o texto fica espremido na borda da caixa. |
| 4:06 | Q65 `7378.png` | medio | elemento_fora | A caixa central cobre o litoral e parte do mapa dos dois lados da divisória. O rótulo 'SP -0,7' fica colado no limite do painel direito. |
| 4:21 | Q68 `7838.png` | alto | valor_errado | No painel 2026 os valores aparecem trocados: P. ALEGRE 110% e SÃO PAULO 202%. No painel 2023 era P. Alegre 199% e SP 106%. Pode ser a inversão intencional do cenário, mas a barra e o rótulo de 2026 merecem conferência com o dado. Os cartões de barras também cobrem o rótulo do painel. |
| 4:25 | Q69 `7950.png` | medio | elemento_fora | O rótulo 'P. ALEGRE' fica colado na borda inferior e o marcador está quase fora do quadro. A linha tracejada termina no limite da tela. |
| 4:34 | Q71 `8212.png` | medio | texto_encavalado | No cartão '51% DA CHUVA' a legenda quebra e deixa '°C' sozinho na segunda linha. 'GOIÂNIA' fica colado ao topo do quadro. |
| 4:37 | Q73 `8324.png` | medio | fundo/faixa | Os três painéis ocupam só a faixa central. Sobram faixas navy chapadas no topo (17%) e na base (23%). Parece layout intencional de comparação lado a lado, mas a base vazia é grande e o enquadramento fica desbalanceado; vale confirmar se é estilo. |
| 4:37 | Q73 `8324.png` | medio | elemento_fora | O rótulo 'BH -3,3' no painel 2015 está quase apagado, com o valor ilegível. Pode ser animação de entrada ou saída, então registro como dúvida. |
| 4:45 | Q74 `8550.png` | medio | texto_encavalado | A placa 'TRÊS EL NIÑOS, A MESMA LINHA' fica sobre a borda inferior dos mapas e cobre um pedaço deles. Não atrapalha a leitura, mas a sobreposição ao mapa parece desleixada. |
| 4:47 | Q75 `8621.png` | medio | texto_encavalado | A placa 'TRÊS EL NIÑOS, A MESMA LINHA' fica sobre a borda inferior dos mapas e cobre um pedaço deles. Não atrapalha a leitura. |
| 5:02 | Q80 `9061.png` | alto | elemento_fora | Um cartão holográfico translúcido, com 'SET 1º' e 'SETEMBRO MAIS CHUVOSOS DESDE 1941', aparece sobre os carros à direita. O contraste é baixo e o texto é quase ilegível, com pouca separação do fundo. Pode ser uma animação de entrada, mas está fraco. |
| 5:20 | Q85 `9608.png` | medio | texto_encavalado | No cartão 'GUARDA-CHUVA', a legenda 'EM VEZ DE VENTILADOR · SÃO PAULO' quebra a linha deixando 'PAULO' sozinho na segunda linha (órfã). Fica legível, mas a quebra é feia. |
| 5:59 | Q95 `10777.png` | medio | fundo/faixa | A cena é quase toda um bloco laranja-avermelhado chapado, com manchas azuis. O terreno quase não aparece e o rótulo 'DO LADO QUENTE' fica sobre um fundo muito saturado. Pode ser estilo de anomalia, mas lembra faixa chapada de cor. |
| 6:12 | Q97 `11150.png` | medio | texto_encavalado | Os rótulos BRASÍLIA +0,7 e GOIÂNIA +1,3 ficam muito juntos e quase se tocam, com os alvos deslocados. A leitura continua possível, mas está apertada. O rótulo CUIABÁ está sem valor, ao contrário dos outros dois (possível valor ausente). |
| 6:25 | Q100 `11550.png` | medio | texto_encavalado | A caixa vermelha '+0,9 °C' encosta no canto da caixa ciano '+87% CHUVA' e no rótulo BELO HORIZONTE. O empilhamento está apertado, mas o texto continua legível. |
| 6:33 | Q101 `11800.png` | alto | texto_encavalado | A caixa 'NOV: +2,2 °C' encosta na ponta direita do rótulo BELO HORIZONTE e o cobre parcialmente. O rótulo e a caixa parecem fundidos, o que prejudica a leitura. |
| 6:35 | Q102 `11850.png` | alto | texto_encavalado | Mesmo problema de Q101: a caixa 'NOV: +2,2 °C' cola no rótulo BELO HORIZONTE e o sobrepõe na borda direita. |
| 6:45 | Q104 `12150.png` | medio | texto_cortado | No topo, perto do centro-direita, há um rótulo de cidade cortado pela borda superior, com o marcador e a placa quase todos fora do quadro. Pode ser enquadramento de câmera em movimento. O rótulo não dá para ler. |
| 7:05 | Q109 `12750.png` | medio | elemento_fora | A placa '5 · 44 VERÕES' e o título '44 VERÕES · 1982–2025...' repetem a informação de '44 VERÕES'. Fica redundante, mas não atrapalha a leitura. |
| 7:28 | Q114 `13450.png` | medio | elemento_fora | A caixa '16 DIAS' cobre o rótulo '30' do eixo Y e a parte esquerda do gráfico. Pode ser enquadramento intencional, mas esconde a escala. |
| 7:35 | Q115 `13650.png` | alto | texto_encavalado | A caixa 'SÃO PAULO 15' cobre parte do rótulo 'NORMAL ≈ 9–10 DIAS' (corta 'DIAS'), e a caixa grande de '18 DIAS' fica logo acima, em cima do eixo do 30. Elementos de tela sobrepostos. |
| 7:35 | Q115 `13650.png` | medio | valor_errado | O contador mostra '18 DIAS' enquanto em Q114 estava '16 DIAS'. É provável animação de contagem, mas o valor final deve ser conferido: as barras de El Niño dão média (3,6+18,3+18,7+31,6)/4 ≈ 18,1. |
| 7:36 | Q116 `13688.png` | alto | texto_encavalado | A caixa 'SÃO PAULO 15' continua cobrindo o rótulo 'NORMAL ≈ 9–10 DIAS', que fica cortado ('9–10 DIAS' ilegível). |
| 7:40 | Q117 `13801.png` | alto | valor_errado | A barra de 2024 (31,6) sumiu: há um vazio entre as barras de 2023 e 2025. Pode ser transição, mas o quadro está com dado faltando. |
| 7:55 | Q120 `14250.png` | alto | valor_errado | O painel 'CHUVA (% DO NORMAL)' está vazio, só com a linha NORMAL e o eixo, sem barras nem valores. Se não for animação de entrada, falta o dado. Além disso, a linha tracejada de normal no painel da esquerda aparece parcialmente escondida atrás das barras. |
| 7:56 | Q121 `14290.png` | medio | elemento_fora | A linha tracejada de referência "normal" no gráfico de dias de calor aparece só como um pedaço curto à esquerda das barras, atrás delas, sem rótulo. Fica solta e pouco compreensível, ao contrário do gráfico de chuva, que tem rótulo. |
| 8:01 | Q122 `14434.png` | medio | elemento_fora | Mesmo problema do Q121: o tracejado do gráfico de dias de calor aparece só parcialmente atrás das barras e sem rótulo. |
| 8:19 | Q126 `14972.png` | alto | texto_encavalado | A caixa de destaque "C. GRANDE: 0" cobre o rótulo do eixo Y (o "30" fica cortado, aparece só "3") e a parte esquerda do gráfico. Há também duas caixas de texto ao mesmo tempo (a do topo direito sobre 1983 e a grande), o que passa a impressão de HUD duplicado. |
| 8:25 | Q128 `15150.png` | medio | texto_encavalado | O rótulo "1998" fica parcialmente coberto pelo círculo de 2016 ao lado. O último dígito aparece cortado/sobreposto. |
| 8:25 | Q128 `15150.png` | medio | valor_errado | A caixa "1983: BH +58% · SP +29%" continua na tela enquanto o gráfico mostra todos os 4 anos, incluindo 2024. A legenda é de outro momento e a posição do ponto de 1983 (~130%) não bate com +58%/+29% sem explicação. Pode ser erro de dado ou só desatualização. |
| 8:35 | Q129 `15450.png` | medio | texto_encavalado | O rótulo '1998' encosta e é parcialmente coberto pela bolinha de 2016 ao lado; o último dígito '8' fica cortado/colado no círculo, o que prejudica a leitura. |
| 8:38 | Q130 `15528.png` | medio | texto_encavalado | '1998' continua sobreposto pela bolinha de 2016, com o último dígito cortado. O texto azul 'COM CHUVA: POUCO CALOR' quebra em duas linhas no canto direito e fica solto, longe do ponto de 1983. |
| 8:42 | Q131 `15671.png` | medio | valor_errado | O rótulo '18,4' sobre a barra de 2014 aparece cortado pela barra vizinha (a barra de 2015 invade o '4'). Além disso, o eixo marca 2014 numa barra que não bate com o rótulo, então a identificação do ano fica confusa. |
| 8:45 | Q132 `15750.png` | alto | texto_encavalado | A caixa 'SP 2014: 36 DIAS' cobre parte das barras e do eixo Y (marca '30' e o início do gráfico). O valor de 36 dias também não bate com o gráfico, onde a maior barra é 31,6 e a de 2014 tem cerca de 18,4. O rótulo '18,4' continua cortado pela barra vizinha. |
| 8:52 | Q133 `15954.png` | alto | texto_encavalado | Mesmo problema do Q132: a caixa 'SP 2014: 36 DIAS' cobre barras do gráfico e o eixo Y, e o '36 dias' não bate com a barra de 2014 (cerca de 18,4). O rótulo '18,4' segue cortado. |
| 8:55 | Q134 `16050.png` | medio | texto_encavalado | A placa de capítulo '6 • O VERÃO QUE COMEÇA' fica logo acima do título 'O VERÃO QUE COMEÇA · PREVISÃO OFICIAL', repetindo o texto e deixando os dois muito próximos. A composição está desbalanceada: o painel fica à esquerda e a metade direita e a base ficam vazias. A linha 'CENSIPAM' quebra sozinha no painel. |
| 8:56 | Q135 `16075.png` | medio | texto_encavalado | Mesma composição do Q134: título duplicado colado na placa de capítulo, metade direita vazia e 'CENSIPAM' órfão na quebra de linha. |
| 9:07 | Q137 `16398.png` | medio | texto_encavalado | No painel 'PAINEL EL NIÑO Nº 6', a lista de órgãos quebra a linha deixando 'CENSIPAM' sozinho, com um '·' sobrando no fim da linha anterior. A leitura fica fraca e o texto parece apertado. A tela está bem vazia, com os dois painéis soltos e sem alinhamento entre si (alturas e posições diferentes). |
| 9:23 | Q140 `16903.png` | medio | valor_errado | Manchas azul-acinzentadas semitransparentes (sobreposição de chuva) aparecem sobre o mapa de temperatura, mas a legenda continua só 'TEMPERATURA ACIMA DA MÉDIA'. O sentido da camada fica ambíguo e há dúvida se é transição intencional entre camadas ou defeito. As manchas se estendem para fora do contorno laranja, no sul. |
| 9:25 | Q141 `16950.png` | medio | valor_errado | As manchas azuladas continuam sobre o mapa de temperatura com a legenda de temperatura, sem legenda que explique a camada azul. Há dúvida se é estilo ou defeito. O quadro é praticamente idêntico ao Q140, o que sugere uma animação parada. |
| 9:28 | Q142 `17041.png` | medio | fundo/faixa | O quadro mostra só o fundo bege liso com o rótulo 'A OUTRA PISTA' no canto superior esquerdo, sem conteúdo nem movimento de câmera. A tela fica vazia por um trecho, contra a diretriz de dinamismo. Os sinais automáticos de faixa vêm do degradê do fundo, que é intencional. |
| 10:04 | Q149 `18117.png` | bloqueante | texto_cortado | A placa "2023: FAIXA NO RS" sai pela borda direita e o "S" final fica cortado. A placa está parcialmente fora do quadro. |
| 10:05 | Q150 `18150.png` | bloqueante | texto_cortado | A placa "2023: FAIXA NO RS" continua cortada na borda direita, com o "S" truncado. O quadro está parado, então não é animação de entrada. |
| 10:08 | Q151 `18253.png` | bloqueante | texto_cortado | A placa "2023: FAIXA NO RS" segue cortada na borda direita ("S" truncado). O defeito dura de 10:04 a 10:08 sem mudar. |
| 10:12 | Q152 `18347.png` | medio | outro | Composição desequilibrada: os dois cartões ficam no topo e mais de 60% do quadro, embaixo, fica vazio. O rótulo "PARA QUAL VERÃO..." quase encosta nos cartões. Pode ser um estado intermediário da animação; se não for, a cena parece incompleta. |
| 10:15 | Q153 `18450.png` | medio | outro | Composição desequilibrada: toda a metade inferior (cerca de 40% do quadro) está vazia, com o conteúdo concentrado no topo. O rótulo 'CUIABÁ' flutua sem ligação visível com os cartões. O fundo bege liso é estilo intencional, mas o espaço morto pode ser animação em andamento (dúvida). |
| 10:25 | Q154 `18750.png` | medio | outro | Rótulos 'CUIABÁ' e 'GOIÂNIA' empilhados no lado direito sem alinhamento, e GOIÂNIA em posição diferente da que aparece no Q155. Metade inferior continua vazia. Pode ser entrada animada (dúvida). |
| 10:55 | Q160 `19650.png` | medio | elemento_fora | Mapa de satélite sem rótulos, legenda ou título: os contornos brancos e a mancha colorida azul/laranja não têm identificação. Há um círculo branco minúsculo isolado no centro-direita que parece artefato. O mapa também aparece sem contexto depois de telas de cartões (dúvida se é intencional). |
| 11:05 | Q162 `19950.png` | medio | elemento_fora | O rótulo CUIABÁ está sobre a faixa de limite e quase encosta na borda esquerda do mapa. O ponto de Cuiabá cai fora do contorno realçado. Dúvida entre estilo e posicionamento errado do marcador. |
| 11:15 | Q163 `20250.png` | medio | valor_errado | A legenda 'CEP POR SMS PARA 40199' não parece uma informação real e confiável. O número 40199 precisa ser conferido, pois o código oficial da Defesa Civil para alertas é 40199. |

37 item(ns) de severidade baixa só no PREQA-visual.json (use --incluir-baixo para listar).

## Sinais automáticos (PIL, sem IA)

- Q09 (0:21): faixa uniforme na borda topo: 4% do quadro, cor RGB(231,232,235)
- Q19 (1:02): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q19 (1:02): faixa uniforme na borda base: 20% do quadro, cor RGB(236,226,204)
- Q19 (1:02): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q19 (1:02): faixa uniforme na borda direita: 22% do quadro, cor RGB(236,225,204)
- Q20 (1:05): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q20 (1:05): faixa uniforme na borda base: 16% do quadro, cor RGB(236,226,204)
- Q20 (1:05): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q20 (1:05): faixa uniforme na borda direita: 22% do quadro, cor RGB(236,225,204)
- Q21 (1:12): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q21 (1:12): faixa uniforme na borda base: 16% do quadro, cor RGB(236,226,204)
- Q21 (1:12): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q21 (1:12): faixa uniforme na borda direita: 22% do quadro, cor RGB(236,225,204)
- Q33 (2:05): faixa uniforme na borda topo: 12% do quadro, cor RGB(39,54,87)
- Q33 (2:05): faixa uniforme na borda base: 28% do quadro, cor RGB(33,46,74)
- Q33 (2:05): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(38,52,84)
- Q33 (2:05): faixa uniforme na borda direita: 33% do quadro, cor RGB(33,46,74)
- Q34 (2:05): faixa uniforme na borda topo: 12% do quadro, cor RGB(39,54,87)
- Q34 (2:05): faixa uniforme na borda base: 28% do quadro, cor RGB(33,46,74)
- Q34 (2:05): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(38,52,84)
- Q34 (2:05): faixa uniforme na borda direita: 33% do quadro, cor RGB(33,46,74)
- Q35 (2:15): faixa uniforme na borda topo: 12% do quadro, cor RGB(39,54,87)
- Q35 (2:15): faixa uniforme na borda base: 28% do quadro, cor RGB(33,46,74)
- Q35 (2:15): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(38,52,84)
- Q35 (2:15): faixa uniforme na borda direita: 33% do quadro, cor RGB(33,46,74)
- Q36 (2:16): faixa uniforme na borda topo: 12% do quadro, cor RGB(39,54,87)
- Q36 (2:16): faixa uniforme na borda base: 28% do quadro, cor RGB(33,46,74)
- Q36 (2:16): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(38,52,84)
- Q36 (2:16): faixa uniforme na borda direita: 10% do quadro, cor RGB(33,46,74)
- Q54 (3:28): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q54 (3:28): faixa uniforme na borda base: 33% do quadro, cor RGB(236,226,204)
- Q54 (3:28): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q54 (3:28): faixa uniforme na borda direita: 7% do quadro, cor RGB(236,225,204)
- Q55 (3:34): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q55 (3:34): faixa uniforme na borda base: 33% do quadro, cor RGB(236,226,204)
- Q55 (3:34): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q55 (3:34): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,204)
- Q56 (3:35): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q56 (3:35): faixa uniforme na borda base: 33% do quadro, cor RGB(236,226,204)
- Q56 (3:35): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q56 (3:35): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,204)
- Q60 (3:52): faixa uniforme na borda topo: 10% do quadro, cor RGB(47,62,71)
- Q60 (3:52): faixa uniforme na borda base: 11% do quadro, cor RGB(50,41,25)
- Q61 (3:55): faixa uniforme na borda topo: 7% do quadro, cor RGB(47,62,71)
- Q61 (3:55): faixa uniforme na borda base: 8% do quadro, cor RGB(50,41,25)
- Q62 (3:59): faixa uniforme na borda topo: 7% do quadro, cor RGB(47,62,71)
- Q62 (3:59): faixa uniforme na borda base: 7% do quadro, cor RGB(49,41,24)
- Q73 (4:37): faixa uniforme na borda topo: 17% do quadro, cor RGB(31,42,68)
- Q73 (4:37): faixa uniforme na borda base: 23% do quadro, cor RGB(31,42,68)
- Q74 (4:45): faixa uniforme na borda topo: 17% do quadro, cor RGB(31,42,68)
- Q74 (4:45): faixa uniforme na borda base: 9% do quadro, cor RGB(31,42,68)
- Q75 (4:47): faixa uniforme na borda topo: 17% do quadro, cor RGB(31,42,68)
- Q75 (4:47): faixa uniforme na borda base: 9% do quadro, cor RGB(31,42,68)
- Q109 (7:05): faixa uniforme na borda topo: 4% do quadro, cor RGB(244,237,224)
- Q109 (7:05): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q109 (7:05): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,204)
- Q110 (7:06): faixa uniforme na borda topo: 4% do quadro, cor RGB(244,237,224)
- Q110 (7:06): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q110 (7:06): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,204)
- Q111 (7:15): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q111 (7:15): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q111 (7:15): faixa uniforme na borda esquerda: 4% do quadro, cor RGB(242,235,220)
- Q111 (7:15): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,204)
- Q112 (7:23): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q112 (7:23): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q112 (7:23): faixa uniforme na borda esquerda: 4% do quadro, cor RGB(242,235,220)
- Q112 (7:23): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,204)
- Q113 (7:25): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q113 (7:25): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q113 (7:25): faixa uniforme na borda esquerda: 4% do quadro, cor RGB(242,235,220)
- Q113 (7:25): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,204)
- Q114 (7:28): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q114 (7:28): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q114 (7:28): faixa uniforme na borda direita: 5% do quadro, cor RGB(236,225,204)
- Q115 (7:35): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q115 (7:35): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q115 (7:35): faixa uniforme na borda direita: 5% do quadro, cor RGB(236,225,204)
- Q116 (7:36): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q116 (7:36): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q116 (7:36): faixa uniforme na borda direita: 5% do quadro, cor RGB(236,225,204)
- Q117 (7:40): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q117 (7:40): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q117 (7:40): faixa uniforme na borda esquerda: 4% do quadro, cor RGB(242,235,220)
- Q117 (7:40): faixa uniforme na borda direita: 5% do quadro, cor RGB(236,225,204)
- Q118 (7:45): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q118 (7:45): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q118 (7:45): faixa uniforme na borda esquerda: 4% do quadro, cor RGB(242,235,220)
- Q118 (7:45): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,204)
- Q119 (7:52): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q119 (7:52): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q119 (7:52): faixa uniforme na borda esquerda: 4% do quadro, cor RGB(242,235,220)
- Q119 (7:52): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,204)
- Q120 (7:55): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q120 (7:55): faixa uniforme na borda base: 22% do quadro, cor RGB(236,226,204)
- Q120 (7:55): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q120 (7:55): faixa uniforme na borda direita: 8% do quadro, cor RGB(236,225,204)
- Q121 (7:56): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q121 (7:56): faixa uniforme na borda base: 22% do quadro, cor RGB(236,226,204)
- Q121 (7:56): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q121 (7:56): faixa uniforme na borda direita: 8% do quadro, cor RGB(236,225,204)
- Q122 (8:01): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q122 (8:01): faixa uniforme na borda base: 22% do quadro, cor RGB(236,226,204)
- Q122 (8:01): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q122 (8:01): faixa uniforme na borda direita: 8% do quadro, cor RGB(236,225,204)
- Q123 (8:04): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q123 (8:04): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q123 (8:04): faixa uniforme na borda esquerda: 4% do quadro, cor RGB(242,235,220)
- Q123 (8:04): faixa uniforme na borda direita: 5% do quadro, cor RGB(236,225,204)
- Q124 (8:05): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q124 (8:05): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q124 (8:05): faixa uniforme na borda esquerda: 4% do quadro, cor RGB(242,235,220)
- Q124 (8:05): faixa uniforme na borda direita: 5% do quadro, cor RGB(236,225,204)
- Q125 (8:15): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q125 (8:15): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q125 (8:15): faixa uniforme na borda esquerda: 4% do quadro, cor RGB(242,235,220)
- Q125 (8:15): faixa uniforme na borda direita: 5% do quadro, cor RGB(236,225,204)
- Q126 (8:19): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q126 (8:19): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q126 (8:19): faixa uniforme na borda esquerda: 4% do quadro, cor RGB(242,235,220)
- Q126 (8:19): faixa uniforme na borda direita: 5% do quadro, cor RGB(236,225,204)
- Q127 (8:24): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q127 (8:24): faixa uniforme na borda base: 11% do quadro, cor RGB(236,226,204)
- Q127 (8:24): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q127 (8:24): faixa uniforme na borda direita: 10% do quadro, cor RGB(236,225,204)
- Q128 (8:25): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q128 (8:25): faixa uniforme na borda base: 11% do quadro, cor RGB(236,226,204)
- Q128 (8:25): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q128 (8:25): faixa uniforme na borda direita: 10% do quadro, cor RGB(236,225,204)
- Q129 (8:35): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q129 (8:35): faixa uniforme na borda base: 11% do quadro, cor RGB(236,226,204)
- Q129 (8:35): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q129 (8:35): faixa uniforme na borda direita: 10% do quadro, cor RGB(236,225,204)
- Q130 (8:38): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q130 (8:38): faixa uniforme na borda base: 11% do quadro, cor RGB(236,226,204)
- Q130 (8:38): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q130 (8:38): faixa uniforme na borda direita: 9% do quadro, cor RGB(236,225,204)
- Q131 (8:42): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q131 (8:42): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q131 (8:42): faixa uniforme na borda esquerda: 4% do quadro, cor RGB(242,235,220)
- Q131 (8:42): faixa uniforme na borda direita: 5% do quadro, cor RGB(236,225,204)
- Q132 (8:45): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q132 (8:45): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q132 (8:45): faixa uniforme na borda esquerda: 4% do quadro, cor RGB(242,235,220)
- Q132 (8:45): faixa uniforme na borda direita: 5% do quadro, cor RGB(236,225,204)
- Q133 (8:52): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q133 (8:52): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q133 (8:52): faixa uniforme na borda esquerda: 4% do quadro, cor RGB(242,235,220)
- Q133 (8:52): faixa uniforme na borda direita: 5% do quadro, cor RGB(236,225,204)
- Q134 (8:55): faixa uniforme na borda topo: 4% do quadro, cor RGB(244,237,224)
- Q134 (8:55): faixa uniforme na borda base: 24% do quadro, cor RGB(236,226,204)
- Q134 (8:55): faixa uniforme na borda direita: 33% do quadro, cor RGB(236,225,204)
- Q135 (8:56): faixa uniforme na borda topo: 4% do quadro, cor RGB(244,237,224)
- Q135 (8:56): faixa uniforme na borda base: 24% do quadro, cor RGB(236,226,204)
- Q135 (8:56): faixa uniforme na borda direita: 33% do quadro, cor RGB(236,225,204)
- Q136 (9:05): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q136 (9:05): faixa uniforme na borda base: 24% do quadro, cor RGB(236,226,204)
- Q136 (9:05): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q136 (9:05): faixa uniforme na borda direita: 12% do quadro, cor RGB(236,225,204)
- Q137 (9:07): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q137 (9:07): faixa uniforme na borda base: 24% do quadro, cor RGB(236,226,204)
- Q137 (9:07): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q137 (9:07): faixa uniforme na borda direita: 12% do quadro, cor RGB(236,225,204)
- Q142 (9:28): faixa uniforme na borda topo: 13% do quadro, cor RGB(244,237,224)
- Q142 (9:28): faixa uniforme na borda base: 33% do quadro, cor RGB(236,226,204)
- Q142 (9:28): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q142 (9:28): faixa uniforme na borda direita: 33% do quadro, cor RGB(236,225,204)
- Q143 (9:35): faixa uniforme na borda topo: 13% do quadro, cor RGB(244,237,224)
- Q143 (9:35): faixa uniforme na borda base: 33% do quadro, cor RGB(236,226,204)
- Q143 (9:35): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q143 (9:35): faixa uniforme na borda direita: 16% do quadro, cor RGB(236,225,204)
- Q144 (9:44): faixa uniforme na borda topo: 13% do quadro, cor RGB(244,237,224)
- Q144 (9:44): faixa uniforme na borda base: 24% do quadro, cor RGB(236,226,204)
- Q144 (9:44): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q144 (9:44): faixa uniforme na borda direita: 10% do quadro, cor RGB(236,225,204)
- Q145 (9:45): faixa uniforme na borda topo: 13% do quadro, cor RGB(244,237,224)
- Q145 (9:45): faixa uniforme na borda base: 7% do quadro, cor RGB(236,226,204)
- Q145 (9:45): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q145 (9:45): faixa uniforme na borda direita: 10% do quadro, cor RGB(236,225,204)
- Q152 (10:12): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q152 (10:12): faixa uniforme na borda base: 33% do quadro, cor RGB(236,226,204)
- Q152 (10:12): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q152 (10:12): faixa uniforme na borda direita: 9% do quadro, cor RGB(236,225,204)
- Q153 (10:15): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q153 (10:15): faixa uniforme na borda base: 33% do quadro, cor RGB(236,226,204)
- Q153 (10:15): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q153 (10:15): faixa uniforme na borda direita: 9% do quadro, cor RGB(236,225,204)
- Q154 (10:25): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q154 (10:25): faixa uniforme na borda base: 23% do quadro, cor RGB(236,226,204)
- Q154 (10:25): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q154 (10:25): faixa uniforme na borda direita: 9% do quadro, cor RGB(236,225,204)
- Q155 (10:28): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q155 (10:28): faixa uniforme na borda base: 26% do quadro, cor RGB(236,226,204)
- Q155 (10:28): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q155 (10:28): faixa uniforme na borda direita: 9% do quadro, cor RGB(236,225,204)
- Q156 (10:33): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q156 (10:33): faixa uniforme na borda base: 33% do quadro, cor RGB(236,226,204)
- Q156 (10:33): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q156 (10:33): faixa uniforme na borda direita: 7% do quadro, cor RGB(236,225,204)
- Q157 (10:35): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q157 (10:35): faixa uniforme na borda base: 20% do quadro, cor RGB(236,226,204)
- Q157 (10:35): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q157 (10:35): faixa uniforme na borda direita: 7% do quadro, cor RGB(236,225,204)
- Q158 (10:45): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q158 (10:45): faixa uniforme na borda base: 20% do quadro, cor RGB(236,226,204)
- Q158 (10:45): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q158 (10:45): faixa uniforme na borda direita: 7% do quadro, cor RGB(236,225,204)
- Q159 (10:50): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q159 (10:50): faixa uniforme na borda base: 20% do quadro, cor RGB(236,226,204)
- Q159 (10:50): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q159 (10:50): faixa uniforme na borda direita: 7% do quadro, cor RGB(236,225,204)
- Q165 (11:23): faixa uniforme na borda topo: 18% do quadro, cor RGB(39,54,87)
- Q165 (11:23): faixa uniforme na borda base: 27% do quadro, cor RGB(33,46,74)
- Q165 (11:23): faixa uniforme na borda esquerda: 12% do quadro, cor RGB(38,52,84)
- Q165 (11:23): faixa uniforme na borda direita: 8% do quadro, cor RGB(33,46,74)
- Q166 (11:25): faixa uniforme na borda topo: 18% do quadro, cor RGB(39,54,87)
- Q166 (11:25): faixa uniforme na borda base: 27% do quadro, cor RGB(33,46,74)
- Q166 (11:25): faixa uniforme na borda esquerda: 12% do quadro, cor RGB(38,52,84)
- Q166 (11:25): faixa uniforme na borda direita: 8% do quadro, cor RGB(33,46,74)
- Q167 (11:29): faixa uniforme na borda topo: 18% do quadro, cor RGB(39,54,87)
- Q167 (11:29): faixa uniforme na borda base: 27% do quadro, cor RGB(33,46,74)
- Q167 (11:29): faixa uniforme na borda esquerda: 12% do quadro, cor RGB(38,52,84)
- Q167 (11:29): faixa uniforme na borda direita: 8% do quadro, cor RGB(33,46,74)

## Quadros

Q01=0:02, Q02=0:05, Q03=0:08, Q04=0:11, Q05=0:14, Q06=0:15, Q07=0:17, Q08=0:18, Q09=0:21, Q10=0:25, Q11=0:27, Q12=0:30, Q13=0:35, Q14=0:41, Q15=0:45, Q16=0:45, Q17=0:55, Q18=0:57, Q19=1:02, Q20=1:05, Q21=1:12, Q22=1:15, Q23=1:17, Q24=1:25, Q25=1:28, Q26=1:32, Q27=1:35, Q28=1:43, Q29=1:45, Q30=1:47, Q31=1:55, Q32=2:00, Q33=2:05, Q34=2:05, Q35=2:15, Q36=2:16, Q37=2:20, Q38=2:25, Q39=2:33, Q40=2:35, Q41=2:37, Q42=2:45, Q43=2:48, Q44=2:52, Q45=2:55, Q46=3:03, Q47=3:05, Q48=3:07, Q49=3:11, Q50=3:14, Q51=3:15, Q52=3:24, Q53=3:25, Q54=3:28, Q55=3:34, Q56=3:35, Q57=3:38, Q58=3:45, Q59=3:48, Q60=3:52, Q61=3:55, Q62=3:59, Q63=4:02, Q64=4:05, Q65=4:06, Q66=4:09, Q67=4:15, Q68=4:21, Q69=4:25, Q70=4:26, Q71=4:34, Q72=4:35, Q73=4:37, Q74=4:45, Q75=4:47, Q76=4:51, Q77=4:55, Q78=4:58, Q79=5:00, Q80=5:02, Q81=5:05, Q82=5:05, Q83=5:15, Q84=5:16, Q85=5:20, Q86=5:25, Q87=5:33, Q88=5:35, Q89=5:37, Q90=5:45, Q91=5:45, Q92=5:49, Q93=5:55, Q94=5:56, Q95=5:59, Q96=6:05, Q97=6:12, Q98=6:15, Q99=6:16, Q100=6:25, Q101=6:33, Q102=6:35, Q103=6:39, Q104=6:45, Q105=6:54, Q106=6:55, Q107=6:59, Q108=7:03, Q109=7:05, Q110=7:06, Q111=7:15, Q112=7:23, Q113=7:25, Q114=7:28, Q115=7:35, Q116=7:36, Q117=7:40, Q118=7:45, Q119=7:52, Q120=7:55, Q121=7:56, Q122=8:01, Q123=8:04, Q124=8:05, Q125=8:15, Q126=8:19, Q127=8:24, Q128=8:25, Q129=8:35, Q130=8:38, Q131=8:42, Q132=8:45, Q133=8:52, Q134=8:55, Q135=8:56, Q136=9:05, Q137=9:07, Q138=9:11, Q139=9:15, Q140=9:23, Q141=9:25, Q142=9:28, Q143=9:35, Q144=9:44, Q145=9:45, Q146=9:49, Q147=9:55, Q148=10:00, Q149=10:04, Q150=10:05, Q151=10:08, Q152=10:12, Q153=10:15, Q154=10:25, Q155=10:28, Q156=10:33, Q157=10:35, Q158=10:45, Q159=10:50, Q160=10:55, Q161=10:55, Q162=11:05, Q163=11:15, Q164=11:17, Q165=11:23, Q166=11:25, Q167=11:29
