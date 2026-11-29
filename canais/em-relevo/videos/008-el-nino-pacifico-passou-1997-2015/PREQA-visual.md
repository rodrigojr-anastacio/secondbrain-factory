# Pré-QA visual automático

- Alvo: `canais/em-relevo/videos/008-el-nino-pacifico-passou-1997-2015/preqa` · 119 quadros · modelo `claude-sonnet-5-5` · custo US$ 0.284 · `tools/preqa_visual.py`
- Resultado: **sem bloqueante** · bloqueante 0 · alto 7 · médio 29 · baixo 22
- Confira cada item no quadro (o modelo erra para os dois lados): falso positivo → anote e siga; defeito real → corrija e refaça os stills do trecho.

| Tempo | Quadro | Severidade | Categoria | Problema |
|---|---|---|---|---|
| 0:11 | Q03 `330.png` | alto | texto_encavalado | O texto 'A 10 MIL KM DE PITANGA' no topo, sobre a América Central, está esmaecido, com baixo contraste e metade apagado contra o terreno verde. Fica quase ilegível e parece uma entrada em andamento ou uma camada mal composta. |
| 0:21 | Q05 `630.png` | alto | fundo/faixa | O fundo é bege chapado (sinais automáticos de faixas nas quatro bordas) e só há uma ficha '1982 / 2,47' à esquerda. O resto do quadro fica vazio, sem mapa nem satélite. Pode ser fundo de HUD intencional, mas destoa do padrão satélite/navy do canal. Se for início de animação, confirmar. |
| 0:26 | Q06 `780.png` | alto | texto_encavalado | O texto fantasma '2026: 3,5' em rosa desbotado fica atrás e acima da ficha '2015', cortado pela borda da ficha e sobreposto a ela. Atrapalha a leitura e parece um elemento fora de lugar. |
| 0:26 | Q06 `780.png` | medio | fundo/faixa | Fundo bege liso em vez de mapa de satélite. Provável cena de HUD, mas diverge do estilo A/B descrito (satélite ou relevo navy). Dúvida entre estilo e defeito. |
| 0:31 | Q07 `930.png` | medio | texto_encavalado | A legenda 'O PACÍFICO PASSOU 1997 E 2015...' fica sobre a faixa amarela de calor e sobre a costa. O contraste é fraco em 'PASSOU' e no começo da linha. As bordas pretas ajudam, mas a legibilidade é média. |
| 0:36 | Q08 `1080.png` | medio | texto_encavalado | A mesma legenda fica sobre a área amarela e a costa andina, com legibilidade reduzida. O contorno branco do Brasil quase encosta no texto à direita. |
| 0:46 | Q10 `1380.png` | medio | fundo/faixa | O fundo é um gradiente azul-claro liso (RGB ~230,242,253) que ocupa boa parte da esquerda, sem oceano nem relevo. Pode ser intencional (fundo editorial claro, sem Pacífico). Mas destoa do mar azul saturado de Q09 e Q13, e o contraste com o mapa bege chapado é fraco. Na dúvida entre estilo e defeito, registro como médio. |
| 0:56 | Q12 `1680.png` | alto | valor_errado | O Brasil aparece menor que a mancha de calor, e o rótulo diz 8,5 mi km² para o Brasil inteiro e 14,3 mi km² para a mancha. A mancha lateral parece pequena demais para a comparação. Além disso, a mancha vermelha é cortada em duas partes pelo Brasil, que foi sobreposto. Conferir se a escala e o dado batem. |
| 1:01 | Q13 `1830.png` | medio | texto_encavalado | O rótulo 'FAIXA NIÑO 3.4 · 5°S-5°N · 170°O–120°O' quebra a linha com '120°O' sozinho na segunda linha, sobre a mancha laranja. A legibilidade é fraca, sem fundo ou contorno. O texto fica perto da placa do capítulo. |
| 1:11 | Q15 `2130.png` | medio | valor_errado | O gráfico começa vazio, sem linhas, o que é normal para animação inicial. Porém o eixo Y está com espaçamento irregular, com '+0,5' colado em '1 OUT' no canto inferior esquerdo, e o rótulo '27 NOV' fica perto da borda direita. A moldura do gráfico vaza pela borda direita do quadro. |
| 1:16 | Q16 `2280.png` | medio | elemento_fora | O painel do gráfico se estende além da borda direita do quadro, cortando a moldura. Os rótulos '1997' e '1982' ficam muito perto da borda. A legenda inferior 'NIÑO 3.4 · 1 OUT–27 NOV · NOAA OISST' repete o título do gráfico (HUD duplicado) e sobrepõe o canto inferior da moldura. |
| 1:26 | Q18 `2580.png` | medio | valor_errado | Rótulo 'PICO 2015 3,29' no canto esquerdo com marca vermelha borrada ao lado do número, fora do eixo; o rótulo é minúsculo e fica espremido sobre o eixo Y. Linha de 2015 também aparece com o valor do pico (3,29) acima de +3 mas a linha chega a ~3,3, o que parece correto. Na dúvida entre animação e defeito: o traço vermelho é provavelmente a linha 2026 começando a ser desenhada. |
| 1:36 | Q20 `2880.png` | medio | texto_encavalado | A caixa vermelha '56 DE 58 DIAS ACIMA DO PICO DE 2015' no canto inferior direito cobre parte do rótulo '27 NOV' do eixo X e fica colada à legenda de fonte; sobreposição leve, mas a legibilidade do eixo fica prejudicada. |
| 2:01 | Q25 `3630.png` | medio | valor_errado | Os ✓ nas réguas 2 e 3, ainda não ativadas, aparecem esmaecidos em rosa. A régua 1 mostra um ✓ grande e vermelho, e um check parece estranho para uma ficha que só tem valor. Em dúvida entre estilo e defeito. |
| 2:06 | Q26 `3780.png` | medio | valor_errado | Quadro idêntico ao Q25 após 5 s, sem nenhuma animação nem avanço de ficha. Fica estático, contra a diretriz de algo novo a cada 2–3 s. Os ✓ esmaecidos nas réguas 2 e 3 também são estranhos. |
| 3:01 | Q37 `5430.png` | alto | valor_errado | A caixa HUD mostra "+6,5 °C" para Costa do Peru e Equador (Niño 1+2), mas os quadros Q39 e Q40 trazem o pico semanal de 2026 como 5,7 °C. Os dois valores se contradizem. Pode ser medida diferente (pico diário x semanal), mas precisa ser conferida. |
| 3:01 | Q37 `5430.png` | medio | elemento_fora | A legenda inferior "COSTA DO PERU E EQUADOR · 27 NOV 2026" repete o mesmo local e data do cartão central, que traz "COSTA DO PERU E EQUADOR (NIÑO 1+2) · 27 NOV 2026". A informação fica duplicada na tela. Além disso, a caixa cobre parte do contorno branco do mapa. |
| 3:11 | Q39 `5730.png` | medio | valor_errado | A linha de 2015 está vazia, sem barra nem número, enquanto 1997 está esmaesecido e 2026 já tem barra cheia. Provavelmente é animação em curso, mas as barras aparecem fora de ordem. O painel está translúcido e deixa o mapa e o contorno branco aparecerem por trás do texto, o que prejudica a leitura. |
| 3:31 | Q43 `6330.png` | medio | texto_encavalado | O texto 'ONDE O MAR ESQUENTA, O AR SOBE' fica sobre o mapa verde e sobre a linha branca da fronteira, que cruza as letras perto de 'O AR'. Há pouco contraste e a leitura fica fraca. |
| 3:36 | Q44 `6480.png` | medio | texto_encavalado | A linha branca da fronteira passa por trás do título 'ONDE O MAR ESQUENTA, O AR SOBE' (em 'AR SOBE') e atrapalha a leitura. |
| 4:26 | Q54 `7980.png` | medio | valor_errado | Gráfico RONI quase vazio: só título, rodapé '2026: TRIMESTRE AGO–OUT' e a etiqueta 'NOAA/CPC · RONI' no canto inferior direito, praticamente invisível (bege sobre bege). Pode ser início de animação de entrada; se for o estado estático, fica vazio e a fonte ilegível. |
| 4:36 | Q56 `8280.png` | medio | valor_errado | A barra de 1997-98 mostra 1,42, valor que parece incoerente com o pico RONI desse El Niño (normalmente bem acima disso). Conferir contra os dados da NOAA/CPC. |
| 5:01 | Q61 `9030.png` | medio | texto_encavalado | A linha tracejada de referência '2,5 · MAIOR DESDE 1950' atravessa os números 2,40, 2,28 e 2,25 no topo das barras e prejudica a leitura deles. |
| 5:06 | Q62 `9180.png` | medio | texto_encavalado | A linha tracejada de 2,5 continua cortando os rótulos 2,40, 2,28 e 2,25; os números ficam riscados. |
| 6:06 | Q74 `10980.png` | alto | moldura | Faixa preta vertical na borda esquerda da foto da estrada alagada (cerca de 15 px), que some nos quadros seguintes. A foto não preenche o quadro. |
| 6:16 | Q76 `11280.png` | medio | legenda | A legenda 'SOLO ENCHARCADO = MAIS ENXURRADA' fica sobre a água laranja, com contorno branco e baixo contraste, e pode ficar difícil de ler. Ela está no meio do quadro, em posição diferente das legendas dos outros quadros. |
| 7:16 | Q88 `13080.png` | medio | texto_cortado | A legenda 'INMET · NOV-JAN: SUL COM MAIS CHANCE DE CHUVA ACIMA' no canto inferior direito termina em 'ACIMA' e parece incompleta (provavelmente falta 'DA MÉDIA'). Se não estiver em animação de digitação, o texto está truncado. A caixa também fica colada na borda direita. |
| 7:31 | Q91 `13530.png` | alto | texto_encavalado | O rótulo '78%' (parte inferior, sul do mapa) está colado e sobreposto à legenda 'BRASIL · CHUVA 1 OUT–25 NOV 2026 × MÉDIA 2001–2020'; a caixa invade a faixa da legenda e o texto fica apertado, quase tocando. |
| 7:51 | Q95 `14130.png` | medio | legenda | A legenda inferior (fonte 'INMET · PAINEL EL NIÑO · 29 OUT 2026 · SIMPLIFICADO: ESTADOS CITADOS') aparece quase invisível, só 'OUT 2026 · SIMPLIFICADO: ESTADOS CITADOS' meio legível, em baixo contraste sobre o mapa. Provavelmente está em fade-in (animação de entrada), mas se for estático é ilegível. |
| 8:01 | Q97 `14430.png` | medio | elemento_fora | A legenda 'INMET · PAINEL EL NIÑO · 29 OUT 2026 · SIMPLIFICADO: ESTADOS CITADOS' fica colada na base, e a região azul (Sul/Centro-Oeste) é cortada pela borda inferior. Pode ser enquadramento normal de câmera, mas o azul é cortado exatamente no ponto de interesse. |
| 8:11 | Q99 `14730.png` | medio | texto_encavalado | O título 'TEMPERATURA ACIMA DO NORMAL EM QUASE TODO O PAÍS' está sobre o mapa vermelho com contorno escuro fino. A legibilidade é só razoável e o texto cruza as linhas de limite dos estados. A quebra deixa 'O PAÍS' sozinho na segunda linha. |
| 9:11 | Q111 `16530.png` | medio | fundo/faixa | Fundo claro (azul-claro/branco) com mapa bege chapado, diferente do estilo satélite real dos demais quadros. Há faixa clara de 4% na base. Pode ser o estilo B/comparação intencional, mas o contraste com o restante e o mapa chapado (que o Rodrigo rejeitou) justificam conferir. |
| 9:16 | Q112 `16680.png` | medio | fundo/faixa | Mesmo fundo claro e mapa bege chapado do Q111, com o contorno tracejado de 2015. A faixa de 4% na base é gradiente do fundo. Confirmar se é estilo editorial intencional. O contorno tracejado branco tem baixo contraste sobre o fundo claro à esquerda. |
| 9:41 | Q117 `17430.png` | medio | moldura | A miniatura do vídeo anterior ('El Niño 2026 · NO CANAL') tem faixas pretas chapadas no topo e na base da imagem, dentro da moldura branca. Pode ser a miniatura real em letterbox, então fica a dúvida entre estilo e defeito; vale conferir se a faixa preta era para estar ali. |
| 9:46 | Q118 `17580.png` | medio | moldura | Mesma miniatura com faixas pretas chapadas acima e abaixo da arte, dentro da moldura branca. Dúvida entre letterbox da miniatura original e defeito. |
| 9:51 | Q119 `17730.png` | medio | moldura | Mesma miniatura com faixas pretas chapadas acima e abaixo da arte, dentro da moldura branca. Dúvida entre letterbox da miniatura original e defeito. |

22 item(ns) de severidade baixa só no PREQA-visual.json (use --incluir-baixo para listar).

## Sinais automáticos (PIL, sem IA)

- Q05 (0:21): faixa uniforme na borda topo: 26% do quadro, cor RGB(215,209,197)
- Q05 (0:21): faixa uniforme na borda base: 28% do quadro, cor RGB(209,199,181)
- Q05 (0:21): faixa uniforme na borda esquerda: 10% do quadro, cor RGB(213,207,193)
- Q05 (0:21): faixa uniforme na borda direita: 33% do quadro, cor RGB(209,199,180)
- Q06 (0:26): faixa uniforme na borda topo: 19% do quadro, cor RGB(244,237,224)
- Q06 (0:26): faixa uniforme na borda base: 6% do quadro, cor RGB(236,226,204)
- Q06 (0:26): faixa uniforme na borda esquerda: 10% do quadro, cor RGB(242,235,220)
- Q06 (0:26): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,204)
- Q10 (0:46): faixa uniforme na borda esquerda: 29% do quadro, cor RGB(230,242,253)
- Q13 (1:01): faixa uniforme na borda base: 8% do quadro, cor RGB(34,104,174)
- Q14 (1:06): faixa uniforme na borda base: 6% do quadro, cor RGB(35,105,175)
- Q15 (1:11): faixa uniforme na borda topo: 13% do quadro, cor RGB(231,225,212)
- Q15 (1:11): faixa uniforme na borda base: 12% do quadro, cor RGB(224,214,194)
- Q15 (1:11): faixa uniforme na borda esquerda: 7% do quadro, cor RGB(229,222,208)
- Q15 (1:11): faixa uniforme na borda direita: 12% do quadro, cor RGB(228,220,205)
- Q16 (1:16): faixa uniforme na borda topo: 13% do quadro, cor RGB(244,237,224)
- Q16 (1:16): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q16 (1:16): faixa uniforme na borda direita: 8% do quadro, cor RGB(241,232,217)
- Q17 (1:21): faixa uniforme na borda topo: 13% do quadro, cor RGB(244,237,224)
- Q17 (1:21): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q17 (1:21): faixa uniforme na borda direita: 8% do quadro, cor RGB(241,232,217)
- Q18 (1:26): faixa uniforme na borda topo: 13% do quadro, cor RGB(244,237,224)
- Q18 (1:26): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q18 (1:26): faixa uniforme na borda direita: 8% do quadro, cor RGB(241,232,217)
- Q19 (1:31): faixa uniforme na borda topo: 13% do quadro, cor RGB(244,237,224)
- Q19 (1:31): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q19 (1:31): faixa uniforme na borda direita: 6% do quadro, cor RGB(241,232,217)
- Q20 (1:36): faixa uniforme na borda topo: 13% do quadro, cor RGB(244,237,224)
- Q20 (1:36): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q20 (1:36): faixa uniforme na borda direita: 4% do quadro, cor RGB(241,232,217)
- Q21 (1:41): faixa uniforme na borda topo: 15% do quadro, cor RGB(244,237,224)
- Q21 (1:41): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q21 (1:41): faixa uniforme na borda esquerda: 11% do quadro, cor RGB(242,235,220)
- Q21 (1:41): faixa uniforme na borda direita: 11% do quadro, cor RGB(236,225,204)
- Q22 (1:46): faixa uniforme na borda topo: 15% do quadro, cor RGB(244,237,224)
- Q22 (1:46): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q22 (1:46): faixa uniforme na borda esquerda: 10% do quadro, cor RGB(242,235,220)
- Q22 (1:46): faixa uniforme na borda direita: 11% do quadro, cor RGB(236,225,204)
- Q23 (1:51): faixa uniforme na borda topo: 15% do quadro, cor RGB(244,237,224)
- Q23 (1:51): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q23 (1:51): faixa uniforme na borda esquerda: 10% do quadro, cor RGB(242,235,220)
- Q23 (1:51): faixa uniforme na borda direita: 11% do quadro, cor RGB(236,225,204)
- Q24 (1:56): faixa uniforme na borda topo: 11% do quadro, cor RGB(244,237,224)
- Q24 (1:56): faixa uniforme na borda base: 16% do quadro, cor RGB(236,226,204)
- Q24 (1:56): faixa uniforme na borda esquerda: 18% do quadro, cor RGB(242,235,220)
- Q24 (1:56): faixa uniforme na borda direita: 18% do quadro, cor RGB(236,225,204)
- Q25 (2:01): faixa uniforme na borda topo: 11% do quadro, cor RGB(244,237,224)
- Q25 (2:01): faixa uniforme na borda base: 16% do quadro, cor RGB(236,226,204)
- Q25 (2:01): faixa uniforme na borda esquerda: 18% do quadro, cor RGB(242,235,220)
- Q25 (2:01): faixa uniforme na borda direita: 18% do quadro, cor RGB(236,225,204)
- Q26 (2:06): faixa uniforme na borda topo: 11% do quadro, cor RGB(244,237,224)
- Q26 (2:06): faixa uniforme na borda base: 16% do quadro, cor RGB(236,226,204)
- Q26 (2:06): faixa uniforme na borda esquerda: 18% do quadro, cor RGB(242,235,220)
- Q26 (2:06): faixa uniforme na borda direita: 18% do quadro, cor RGB(236,225,204)
- Q29 (2:21): faixa uniforme na borda base: 4% do quadro, cor RGB(240,243,245)
- Q30 (2:26): faixa uniforme na borda base: 4% do quadro, cor RGB(240,244,246)
- Q31 (2:31): faixa uniforme na borda base: 4% do quadro, cor RGB(241,245,247)
- Q32 (2:36): faixa uniforme na borda base: 4% do quadro, cor RGB(241,245,248)
- Q49 (4:01): faixa uniforme na borda base: 9% do quadro, cor RGB(34,104,175)
- Q49 (4:01): faixa uniforme na borda esquerda: 4% do quadro, cor RGB(34,104,174)
- Q50 (4:06): faixa uniforme na borda base: 7% do quadro, cor RGB(34,104,175)
- Q51 (4:11): faixa uniforme na borda base: 5% do quadro, cor RGB(35,104,174)
- Q52 (4:16): faixa uniforme na borda base: 18% do quadro, cor RGB(34,105,175)
- Q53 (4:21): faixa uniforme na borda base: 9% do quadro, cor RGB(34,105,175)
- Q53 (4:21): faixa uniforme na borda esquerda: 30% do quadro, cor RGB(34,105,176)
- Q54 (4:26): faixa uniforme na borda topo: 17% do quadro, cor RGB(244,237,224)
- Q54 (4:26): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q54 (4:26): faixa uniforme na borda esquerda: 16% do quadro, cor RGB(242,235,220)
- Q54 (4:26): faixa uniforme na borda direita: 21% do quadro, cor RGB(236,225,204)
- Q55 (4:31): faixa uniforme na borda topo: 17% do quadro, cor RGB(244,237,224)
- Q55 (4:31): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q55 (4:31): faixa uniforme na borda esquerda: 16% do quadro, cor RGB(242,235,220)
- Q55 (4:31): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,204)
- Q56 (4:36): faixa uniforme na borda topo: 17% do quadro, cor RGB(244,237,224)
- Q56 (4:36): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q56 (4:36): faixa uniforme na borda esquerda: 16% do quadro, cor RGB(242,235,220)
- Q56 (4:36): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,204)
- Q57 (4:41): faixa uniforme na borda topo: 17% do quadro, cor RGB(244,237,224)
- Q57 (4:41): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q57 (4:41): faixa uniforme na borda esquerda: 16% do quadro, cor RGB(242,235,220)
- Q57 (4:41): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,204)
- Q58 (4:46): faixa uniforme na borda topo: 17% do quadro, cor RGB(244,237,224)
- Q58 (4:46): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q58 (4:46): faixa uniforme na borda esquerda: 16% do quadro, cor RGB(242,235,220)
- Q58 (4:46): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,204)
- Q59 (4:51): faixa uniforme na borda topo: 17% do quadro, cor RGB(244,237,224)
- Q59 (4:51): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q59 (4:51): faixa uniforme na borda esquerda: 10% do quadro, cor RGB(242,235,220)
- Q59 (4:51): faixa uniforme na borda direita: 26% do quadro, cor RGB(236,225,204)
- Q60 (4:56): faixa uniforme na borda topo: 17% do quadro, cor RGB(244,237,224)
- Q60 (4:56): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q60 (4:56): faixa uniforme na borda esquerda: 10% do quadro, cor RGB(242,235,220)
- Q60 (4:56): faixa uniforme na borda direita: 10% do quadro, cor RGB(236,225,204)
- Q61 (5:01): faixa uniforme na borda topo: 17% do quadro, cor RGB(244,237,224)
- Q61 (5:01): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q61 (5:01): faixa uniforme na borda esquerda: 10% do quadro, cor RGB(242,235,220)
- Q61 (5:01): faixa uniforme na borda direita: 10% do quadro, cor RGB(236,225,204)
- Q62 (5:06): faixa uniforme na borda topo: 17% do quadro, cor RGB(244,237,224)
- Q62 (5:06): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q62 (5:06): faixa uniforme na borda esquerda: 10% do quadro, cor RGB(242,235,220)
- Q62 (5:06): faixa uniforme na borda direita: 10% do quadro, cor RGB(236,225,204)
- Q63 (5:11): faixa uniforme na borda esquerda: 12% do quadro, cor RGB(12,35,71)
- Q64 (5:16): faixa uniforme na borda esquerda: 11% do quadro, cor RGB(12,35,71)
- Q65 (5:21): faixa uniforme na borda esquerda: 9% do quadro, cor RGB(12,35,71)
- Q65 (5:21): faixa uniforme na borda direita: 9% do quadro, cor RGB(12,35,71)
- Q66 (5:26): faixa uniforme na borda esquerda: 8% do quadro, cor RGB(12,35,71)
- Q66 (5:26): faixa uniforme na borda direita: 8% do quadro, cor RGB(12,35,71)
- Q69 (5:41): faixa uniforme na borda esquerda: 3% do quadro, cor RGB(12,35,71)
- Q69 (5:41): faixa uniforme na borda direita: 3% do quadro, cor RGB(12,35,71)
- Q89 (7:21): faixa uniforme na borda direita: 14% do quadro, cor RGB(12,35,71)
- Q90 (7:26): faixa uniforme na borda direita: 14% do quadro, cor RGB(12,35,71)
- Q91 (7:31): faixa uniforme na borda direita: 14% do quadro, cor RGB(12,35,71)
- Q92 (7:36): faixa uniforme na borda topo: 4% do quadro, cor RGB(244,237,224)
- Q92 (7:36): faixa uniforme na borda base: 6% do quadro, cor RGB(236,226,204)
- Q92 (7:36): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,204)
- Q93 (7:41): faixa uniforme na borda topo: 13% do quadro, cor RGB(244,237,224)
- Q93 (7:41): faixa uniforme na borda base: 6% do quadro, cor RGB(236,226,204)
- Q93 (7:41): faixa uniforme na borda esquerda: 9% do quadro, cor RGB(242,235,220)
- Q93 (7:41): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,204)
- Q94 (7:46): faixa uniforme na borda topo: 13% do quadro, cor RGB(244,237,224)
- Q94 (7:46): faixa uniforme na borda base: 6% do quadro, cor RGB(236,226,204)
- Q94 (7:46): faixa uniforme na borda esquerda: 9% do quadro, cor RGB(242,235,220)
- Q94 (7:46): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,204)
- Q95 (7:51): faixa uniforme na borda esquerda: 4% do quadro, cor RGB(12,35,71)
- Q95 (7:51): faixa uniforme na borda direita: 5% do quadro, cor RGB(12,35,71)
- Q96 (7:56): faixa uniforme na borda esquerda: 3% do quadro, cor RGB(12,35,71)
- Q108 (8:56): faixa uniforme na borda esquerda: 14% do quadro, cor RGB(12,35,71)
- Q108 (8:56): faixa uniforme na borda direita: 14% do quadro, cor RGB(12,35,71)
- Q109 (9:01): faixa uniforme na borda esquerda: 13% do quadro, cor RGB(12,35,71)
- Q109 (9:01): faixa uniforme na borda direita: 13% do quadro, cor RGB(12,35,71)
- Q110 (9:06): faixa uniforme na borda esquerda: 13% do quadro, cor RGB(12,35,71)
- Q110 (9:06): faixa uniforme na borda direita: 13% do quadro, cor RGB(12,35,71)
- Q111 (9:11): faixa uniforme na borda base: 4% do quadro, cor RGB(240,244,245)
- Q112 (9:16): faixa uniforme na borda base: 4% do quadro, cor RGB(241,244,246)
- Q113 (9:21): faixa uniforme na borda base: 4% do quadro, cor RGB(241,245,248)
- Q114 (9:26): faixa uniforme na borda topo: 10% do quadro, cor RGB(39,54,87)
- Q114 (9:26): faixa uniforme na borda base: 19% do quadro, cor RGB(33,46,74)
- Q114 (9:26): faixa uniforme na borda esquerda: 14% do quadro, cor RGB(38,52,84)
- Q114 (9:26): faixa uniforme na borda direita: 16% do quadro, cor RGB(33,46,74)
- Q115 (9:31): faixa uniforme na borda topo: 10% do quadro, cor RGB(39,54,87)
- Q115 (9:31): faixa uniforme na borda base: 19% do quadro, cor RGB(33,46,74)
- Q115 (9:31): faixa uniforme na borda esquerda: 14% do quadro, cor RGB(38,52,84)
- Q115 (9:31): faixa uniforme na borda direita: 16% do quadro, cor RGB(33,46,74)
- Q116 (9:36): faixa uniforme na borda topo: 10% do quadro, cor RGB(39,54,87)
- Q116 (9:36): faixa uniforme na borda base: 19% do quadro, cor RGB(33,46,74)
- Q116 (9:36): faixa uniforme na borda esquerda: 14% do quadro, cor RGB(38,52,84)
- Q116 (9:36): faixa uniforme na borda direita: 16% do quadro, cor RGB(33,46,74)
- Q117 (9:41): faixa uniforme na borda topo: 18% do quadro, cor RGB(39,54,87)
- Q117 (9:41): faixa uniforme na borda base: 12% do quadro, cor RGB(33,46,74)
- Q117 (9:41): faixa uniforme na borda esquerda: 12% do quadro, cor RGB(38,52,84)
- Q117 (9:41): faixa uniforme na borda direita: 8% do quadro, cor RGB(33,46,74)
- Q118 (9:46): faixa uniforme na borda topo: 18% do quadro, cor RGB(39,54,87)
- Q118 (9:46): faixa uniforme na borda base: 12% do quadro, cor RGB(33,46,74)
- Q118 (9:46): faixa uniforme na borda esquerda: 12% do quadro, cor RGB(38,52,84)
- Q118 (9:46): faixa uniforme na borda direita: 8% do quadro, cor RGB(33,46,74)
- Q119 (9:51): faixa uniforme na borda topo: 18% do quadro, cor RGB(39,54,87)
- Q119 (9:51): faixa uniforme na borda base: 12% do quadro, cor RGB(33,46,74)
- Q119 (9:51): faixa uniforme na borda esquerda: 12% do quadro, cor RGB(38,52,84)
- Q119 (9:51): faixa uniforme na borda direita: 8% do quadro, cor RGB(33,46,74)

## Quadros

Q01=0:01, Q02=0:06, Q03=0:11, Q04=0:16, Q05=0:21, Q06=0:26, Q07=0:31, Q08=0:36, Q09=0:41, Q10=0:46, Q11=0:51, Q12=0:56, Q13=1:01, Q14=1:06, Q15=1:11, Q16=1:16, Q17=1:21, Q18=1:26, Q19=1:31, Q20=1:36, Q21=1:41, Q22=1:46, Q23=1:51, Q24=1:56, Q25=2:01, Q26=2:06, Q27=2:11, Q28=2:16, Q29=2:21, Q30=2:26, Q31=2:31, Q32=2:36, Q33=2:41, Q34=2:46, Q35=2:51, Q36=2:56, Q37=3:01, Q38=3:06, Q39=3:11, Q40=3:16, Q41=3:21, Q42=3:26, Q43=3:31, Q44=3:36, Q45=3:41, Q46=3:46, Q47=3:51, Q48=3:56, Q49=4:01, Q50=4:06, Q51=4:11, Q52=4:16, Q53=4:21, Q54=4:26, Q55=4:31, Q56=4:36, Q57=4:41, Q58=4:46, Q59=4:51, Q60=4:56, Q61=5:01, Q62=5:06, Q63=5:11, Q64=5:16, Q65=5:21, Q66=5:26, Q67=5:31, Q68=5:36, Q69=5:41, Q70=5:46, Q71=5:51, Q72=5:56, Q73=6:01, Q74=6:06, Q75=6:11, Q76=6:16, Q77=6:21, Q78=6:26, Q79=6:31, Q80=6:36, Q81=6:41, Q82=6:46, Q83=6:51, Q84=6:56, Q85=7:01, Q86=7:06, Q87=7:11, Q88=7:16, Q89=7:21, Q90=7:26, Q91=7:31, Q92=7:36, Q93=7:41, Q94=7:46, Q95=7:51, Q96=7:56, Q97=8:01, Q98=8:06, Q99=8:11, Q100=8:16, Q101=8:21, Q102=8:26, Q103=8:31, Q104=8:36, Q105=8:41, Q106=8:46, Q107=8:51, Q108=8:56, Q109=9:01, Q110=9:06, Q111=9:11, Q112=9:16, Q113=9:21, Q114=9:26, Q115=9:31, Q116=9:36, Q117=9:41, Q118=9:46, Q119=9:51
