# Pré-QA visual automático

- Alvo: `canais/em-relevo/videos/009-el-nino-amazonia-seca-fogo/preqa` · 110 quadros · modelo `claude-sonnet-5-5` · custo US$ 0.253 · `tools/preqa_visual.py`
- Resultado: **sem bloqueante** · bloqueante 0 · alto 10 · médio 25 · baixo 23
- Confira cada item no quadro (o modelo erra para os dois lados): falso positivo → anote e siga; defeito real → corrija e refaça os stills do trecho.

| Tempo | Quadro | Severidade | Categoria | Problema |
|---|---|---|---|---|
| 0:19 | Q04 `584.png` | alto | valor_errado | O contador mostra 12.587 e em Q03 (t=0:15) mostrava 10.863, com o mesmo rótulo 'ACIMA DA LINHA DE MANAUS · MAIOR DESDE 2003'. O número animado pode estar errado ou ainda em crescimento. Conferir o valor final. |
| 0:19 | Q04 `584.png` | medio | elemento_fora | Os três carimbos 'RECORDE' cobrem os focos de fogo e as divisas dos estados. O carimbo do meio cobre o miolo da mancha de calor. O da direita encosta no limite do mar. Dúvida entre estilo e defeito. |
| 0:35 | Q07 `1050.png` | medio | texto_encavalado | Rótulos BOA VISTA, MACAPÁ e SANTARÉM sobre caixas escuras. A caixa de SANTARÉM encosta na linha de Manaus e na mancha de focos, e a caixa de BOA VISTA fica maior que o texto. Legibilidade ok, mas o acabamento é irregular. Santarém (2,4°S) fica acima da linha de 3°S, mas o pino está bem próximo dela. |
| 1:15 | Q13 `2250.png` | alto | valor_errado | Gráfico de barras sem rótulo de valor nem eixo Y. A última barra (2024) fica muito acima da linha 'NOV = SET', mas o título e o rodapé dizem '2003 a 2026', e o eixo X termina em 2024. O período não bate com os dados e a barra de 2026 parece faltar. |
| 1:16 | Q14 `2275.png` | alto | valor_errado | Mesmo gráfico de Q13, parado e idêntico: o rodapé diz '2003 a 2026', mas as barras terminam em 2024 (cerca de 22 barras). O quadro não tem movimento de câmera nem elemento novo. |
| 1:55 | Q20 `3450.png` | medio | fundo/faixa | O sinal automático acusou faixa uniforme azul RGB(34,105,175) na borda inferior (18%). Visualmente é o oceano Pacífico liso, que faz parte da cena. Na dúvida, o mar sem textura nem batimetria parece chapado, em contraste com o mapa 3D de relevo exigido pela bíblia do canal. |
| 2:02 | Q21 `3659.png` | medio | fundo/faixa | Faixas azuis uniformes na base e na borda esquerda (RGB 34,105,175). É oceano liso, provavelmente sem batimetria nem relevo, parecendo mapa chapado. A moldura branca de foco é intencional. |
| 2:05 | Q22 `3750.png` | medio | texto_encavalado | A caixa '+3,6 °C' cobre parte da moldura branca de foco, cuja borda direita passa por baixo da caixa. A sobreposição é pequena e não atrapalha a leitura. O oceano azul liso na base e na esquerda tem o mesmo aspecto chapado dos quadros anteriores. |
| 2:35 | Q27 `4650.png` | medio | texto_encavalado | Rótulos 'SECA: OUT-MAR' (vermelho), 'CHUVA VOLTA MAIS TARDE' e 'SECA: JUN-SET' em cores e estilos diferentes, sem relação clara com as linhas. 'CHUVA VOLTA MAIS TARDE' fica logo abaixo da linha de Manaus. A legibilidade é boa, mas a hierarquia é confusa. |
| 3:00 | Q31 `5396.png` | medio | fundo/faixa | Sinal automático acusa faixa uniforme azul (35,105,175) em 7% da borda inferior. É o oceano liso do mapa, então provavelmente faz parte da cena. Vale conferir se o mapa 3D não termina em borda chapada na base. |
| 3:05 | Q32 `5550.png` | alto | fundo/faixa | A máscara da anomalia de chuva tem borda retangular/pixelada, com degraus visíveis. Na base há um bloco retangular de floresta verde escura e nítida, com recorte reto, parecendo emenda. Parece falha de máscara ou de composição. |
| 4:02 | Q42 `7255.png` | medio | elemento_fora | Marca d'água/texto desfocado e ilegível (parece 'SAMSARA' ou similar) no centro do quadro, sobre os focos de calor. Pode ser resíduo de rótulo ou da fonte do dado. |
| 4:07 | Q44 `7398.png` | alto | texto_cortado | A caixa do número 14.582 quebra a legenda de forma estranha: 'PARÁ · NOVEMBRO ·' termina com um ponto-separador solto na primeira linha e 'MÉDIA: 8 MIL' cai na segunda. Além disso, a caixa fica sobre o litoral, cobrindo parte do mapa. |
| 4:19 | Q47 `7764.png` | medio | texto_encavalado | A legenda 'CHUVA EM MANAUS · AGOSTO' quebra a linha deixando o separador '·' pendurado no fim da primeira linha. O valor -95% sobre imagem de satélite de fumaça é aceitável, mas o quadro mostra a fumaça sem rótulo de localização. |
| 4:30 | Q49 `8101.png` | medio | elemento_fora | A caixa de dados (2.271 · AMAZONAS · OUTUBRO · MÉDIA: 1.620) fica encostada nas manchas de focos de calor e na linha de fronteira branca, que passa por trás do canto inferior da caixa. A legibilidade da caixa fica prejudicada. A quebra de linha deixa 'MÉDIA: 1.620' separado. Pode ser estilo, mas há dúvida. |
| 5:01 | Q55 `9036.png` | medio | valor_errado | A caixa mostra 'AMAPÁ · NOVEMBRO · 2,5× A MÉDIA · RECORDE', mas a imagem em volta é principalmente o Pará (foz do Amazonas, Marajó). A área do contorno branco é o Amapá, e a maior concentração de focos fica fora dele. Pode confundir o espectador. |
| 5:05 | Q57 `9157.png` | alto | texto_encavalado | Cartão de dado quase transparente no canto superior direito ("1.951 / AMAPÁ · NOVEMBRO · 5× A MÉDIA · RECORDE") com opacidade muito baixa sobre o mar azul. Está ilegível, parece fantasma de transição, e o texto quebra em linhas desalinhadas. |
| 5:12 | Q58 `9349.png` | medio | texto_cortado | O rótulo "MACAPÁ" é cortado pela borda direita do quadro, ficando "MACAPÁ" com a última letra no limite. Pode ser movimento de câmera, mas o texto de tela está encostando e cortando na borda. |
| 5:12 | Q58 `9349.png` | medio | texto_encavalado | "ATÉ QUANDO?" grande fica colado ao rótulo "SANTARÉM" e sobre os focos de calor laranja, com leitura prejudicada. Santarém também aparece em posição geográfica incoerente (junto de Macapá e Boa Vista), possível erro de localização do marcador. |
| 5:25 | Q61 `9750.png` | medio | valor_errado | Gráfico "AMAZONAS: CHUVA DEZ-MAI": o destaque vermelho 4474 está em agosto (A), que é seca, e não no período de chuva. Dúvida se o destaque está no mês errado. No Roraima, o destaque em março (637) e outubro (132) parece coerente com a legenda. |
| 5:29 | Q62 `9880.png` | medio | valor_errado | Quadro idêntico ao Q61, sem animação aparente: o gráfico está parado, o que vai contra a diretriz de câmera sempre em movimento. Mesma dúvida sobre o destaque 4474 em agosto sob o rótulo de chuva dez-mai. |
| 5:55 | Q66 `10650.png` | medio | valor_errado | Quadro quase vazio: só o título, a placa '12 CM' e uma linha de base, sem barra nem dado. Pode ser início de animação, mas o valor '12 CM' já aparece pronto enquanto o gráfico está vazio. Confirmar se é intencional. |
| 6:25 | Q72 `11550.png` | alto | texto_encavalado | Na placa '1.135', o texto 'FOCOS · RORAIMA · 1 SET-25 NOV' está truncado e confuso ('RORAIMA · 1' parece incompleto). Além disso, a etiqueta NORMANDIA invade a borda esquerda da placa. Há ainda um ponto de foco cortado na borda direita, mas isso é enquadramento normal. |
| 6:26 | Q73 `11586.png` | alto | texto_cortado | O cartão '1.135 FOCOS · RORAIMA · 1 SET-25 NOV' tem texto confuso: a legenda quebra em 'FOCOS ·' / 'RORAIMA · 1' / 'SET-25 NOV', então '1 SET' fica separado em duas linhas e a data parece truncada ('1' isolado). |
| 6:41 | Q76 `12022.png` | medio | texto_encavalado | A linha da fronteira do mapa passa por trás da caixa '15 OUT' e fica visível através dela; a caixa tem leve transparência e cobre parte do contorno do estado. |
| 6:50 | Q78 `12312.png` | medio | elemento_fora | A caixa vermelha 'DEZENAS DE MILHARES DE KM²' cobre a fronteira do estado à direita; o círculo vermelho de representação é pequeno em relação ao texto. O selo 'REPRESENTAÇÃO · NÃO É O CONTORNO REAL' está discreto, no canto inferior. |
| 8:05 | Q91 `14550.png` | medio | fundo/faixa | A máscara de anomalia tem borda serrilhada e em degraus, com corte reto contra a floresta verde escura. Parece pixelização da grade de dados; pode ser intencional, mas fica com aspecto de bloco chapado bege. |
| 8:21 | Q94 `15020.png` | medio | legenda | A legenda inferior 'CHUVA EM OUT-NOV 2026 · ANOMALIA · NASA GPM IMERG (LARANJA = ABAIXO)' está semitransparente e com contraste fraco sobre o fundo bege/marrom. Pode ser fade de entrada ou saída, mas se for estado fixo fica difícil de ler. |
| 8:40 | Q97 `15608.png` | medio | texto_cortado | Na caixa '303', a legenda 'RONDÔNIA · OUTUBRO · MÉDIA: 2.214' termina o primeiro trecho com um '·' solto no fim da linha, e 'MÉDIA' cai sozinha na segunda linha. Fica estranho, mas dá para ler. |
| 8:45 | Q98 `15750.png` | medio | texto_cortado | Mesmo problema da caixa '303': o '·' sobra no fim da primeira linha e 'MÉDIA: 2.214' fica isolada na segunda. |
| 9:15 | Q102 `16650.png` | alto | valor_errado | A caixa '+3,6 °C PACÍFICO · 28 NOV 2026' aparece sobre um mapa da Amazônia/Norte do Brasil, com focos de fogo e a 'Linha do Equador'. O dado do Pacífico não tem relação com a cena. Além disso, a data de 28 nov 2026 não combina com o contexto de set/out. A caixa cobre a costa e o fundo do mapa. |
| 9:17 | Q103 `16703.png` | alto | valor_errado | Repete a caixa '+3,6 °C PACÍFICO · 28 NOV 2026' sobre o mapa do Norte, com a mesma incoerência de dado e data. A caixa cobre parte da costa e dos focos. |
| 9:25 | Q104 `16950.png` | medio | texto_encavalado | As caixas '+3,6 °C' e '58%' ficam empilhadas, coladas uma na outra no canto direito. O texto 'DA CHUVA NO NORTE · OUT–NOV' quebra no fim da linha com '·'. A caixa de 58% tapa focos de fogo. Dá para ler, mas fica apertado. |
| 9:38 | Q106 `17332.png` | medio | elemento_fora | A linha vertical branca tracejada atravessa o texto 'AGO-SET 2027', prejudicando a leitura do número '2027'. |
| 9:49 | Q108 `17679.png` | medio | texto_encavalado | Na caixa 'PROIBIDA', o texto 'QUALQUER QUEIMADA EM RORAIMA ATÉ MEADOS DE JAN' quebra a linha deixando 'JAN' sozinho na última linha (viúva). Legibilidade fraca. Além disso, o contorno de Roraima e outros limites estão em branco chapado e há linha dupla no limite do Amapá/Pará (contorno duplicado). |

23 item(ns) de severidade baixa só no PREQA-visual.json (use --incluir-baixo para listar).

## Sinais automáticos (PIL, sem IA)

- Q13 (1:15): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q13 (1:15): faixa uniforme na borda base: 8% do quadro, cor RGB(236,226,204)
- Q13 (1:15): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q13 (1:15): faixa uniforme na borda direita: 8% do quadro, cor RGB(236,225,204)
- Q14 (1:16): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q14 (1:16): faixa uniforme na borda base: 8% do quadro, cor RGB(236,226,204)
- Q14 (1:16): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q14 (1:16): faixa uniforme na borda direita: 8% do quadro, cor RGB(236,225,204)
- Q20 (1:55): faixa uniforme na borda base: 18% do quadro, cor RGB(34,105,175)
- Q21 (2:02): faixa uniforme na borda base: 14% do quadro, cor RGB(34,105,175)
- Q21 (2:02): faixa uniforme na borda esquerda: 4% do quadro, cor RGB(34,104,175)
- Q22 (2:05): faixa uniforme na borda base: 13% do quadro, cor RGB(34,105,175)
- Q22 (2:05): faixa uniforme na borda esquerda: 7% do quadro, cor RGB(34,104,174)
- Q31 (3:00): faixa uniforme na borda base: 7% do quadro, cor RGB(35,105,175)
- Q37 (3:35): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q37 (3:35): faixa uniforme na borda base: 8% do quadro, cor RGB(236,226,204)
- Q37 (3:35): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q37 (3:35): faixa uniforme na borda direita: 29% do quadro, cor RGB(236,225,204)
- Q38 (3:38): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q38 (3:38): faixa uniforme na borda base: 8% do quadro, cor RGB(236,226,204)
- Q38 (3:38): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q38 (3:38): faixa uniforme na borda direita: 29% do quadro, cor RGB(236,225,204)
- Q39 (3:45): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q39 (3:45): faixa uniforme na borda base: 8% do quadro, cor RGB(236,226,204)
- Q39 (3:45): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q39 (3:45): faixa uniforme na borda direita: 29% do quadro, cor RGB(236,225,204)
- Q61 (5:25): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q61 (5:25): faixa uniforme na borda base: 20% do quadro, cor RGB(236,226,204)
- Q61 (5:25): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q61 (5:25): faixa uniforme na borda direita: 5% do quadro, cor RGB(236,225,204)
- Q62 (5:29): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q62 (5:29): faixa uniforme na borda base: 20% do quadro, cor RGB(236,226,204)
- Q62 (5:29): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q62 (5:29): faixa uniforme na borda direita: 5% do quadro, cor RGB(236,225,204)
- Q66 (5:55): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q66 (5:55): faixa uniforme na borda base: 23% do quadro, cor RGB(236,226,204)
- Q66 (5:55): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q66 (5:55): faixa uniforme na borda direita: 9% do quadro, cor RGB(236,225,204)
- Q67 (5:58): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q67 (5:58): faixa uniforme na borda base: 19% do quadro, cor RGB(236,226,204)
- Q67 (5:58): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q67 (5:58): faixa uniforme na borda direita: 33% do quadro, cor RGB(236,225,204)
- Q68 (6:05): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q68 (6:05): faixa uniforme na borda base: 18% do quadro, cor RGB(236,226,204)
- Q68 (6:05): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q68 (6:05): faixa uniforme na borda direita: 9% do quadro, cor RGB(236,225,204)
- Q69 (6:11): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q69 (6:11): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q69 (6:11): faixa uniforme na borda esquerda: 3% do quadro, cor RGB(242,235,220)
- Q69 (6:11): faixa uniforme na borda direita: 6% do quadro, cor RGB(236,225,204)
- Q70 (6:15): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q70 (6:15): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q70 (6:15): faixa uniforme na borda direita: 5% do quadro, cor RGB(236,225,204)
- Q71 (6:17): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q71 (6:17): faixa uniforme na borda base: 4% do quadro, cor RGB(236,226,204)
- Q71 (6:17): faixa uniforme na borda direita: 5% do quadro, cor RGB(236,225,204)
- Q81 (7:05): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q81 (7:05): faixa uniforme na borda base: 20% do quadro, cor RGB(236,226,204)
- Q81 (7:05): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q81 (7:05): faixa uniforme na borda direita: 8% do quadro, cor RGB(236,225,204)
- Q82 (7:08): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q82 (7:08): faixa uniforme na borda base: 20% do quadro, cor RGB(236,226,204)
- Q82 (7:08): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q82 (7:08): faixa uniforme na borda direita: 8% do quadro, cor RGB(236,225,204)
- Q85 (7:25): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q85 (7:25): faixa uniforme na borda base: 20% do quadro, cor RGB(236,226,204)
- Q85 (7:25): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q85 (7:25): faixa uniforme na borda direita: 8% do quadro, cor RGB(236,225,204)
- Q86 (7:29): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q86 (7:29): faixa uniforme na borda base: 20% do quadro, cor RGB(236,226,204)
- Q86 (7:29): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q86 (7:29): faixa uniforme na borda direita: 8% do quadro, cor RGB(236,225,204)
- Q87 (7:35): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q87 (7:35): faixa uniforme na borda base: 20% do quadro, cor RGB(236,226,204)
- Q87 (7:35): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q87 (7:35): faixa uniforme na borda direita: 8% do quadro, cor RGB(236,225,204)
- Q109 (9:55): faixa uniforme na borda topo: 18% do quadro, cor RGB(39,54,87)
- Q109 (9:55): faixa uniforme na borda base: 27% do quadro, cor RGB(33,46,74)
- Q109 (9:55): faixa uniforme na borda esquerda: 12% do quadro, cor RGB(38,52,84)
- Q109 (9:55): faixa uniforme na borda direita: 8% do quadro, cor RGB(33,46,74)
- Q110 (9:57): faixa uniforme na borda topo: 18% do quadro, cor RGB(39,54,87)
- Q110 (9:57): faixa uniforme na borda base: 27% do quadro, cor RGB(33,46,74)
- Q110 (9:57): faixa uniforme na borda esquerda: 12% do quadro, cor RGB(38,52,84)
- Q110 (9:57): faixa uniforme na borda direita: 8% do quadro, cor RGB(33,46,74)

## Quadros

Q01=0:05, Q02=0:08, Q03=0:15, Q04=0:19, Q05=0:25, Q06=0:29, Q07=0:35, Q08=0:45, Q09=0:50, Q10=0:55, Q11=1:02, Q12=1:05, Q13=1:15, Q14=1:16, Q15=1:25, Q16=1:30, Q17=1:35, Q18=1:42, Q19=1:45, Q20=1:55, Q21=2:02, Q22=2:05, Q23=2:15, Q24=2:17, Q25=2:25, Q26=2:32, Q27=2:35, Q28=2:45, Q29=2:49, Q30=2:55, Q31=3:00, Q32=3:05, Q33=3:08, Q34=3:15, Q35=3:25, Q36=3:27, Q37=3:35, Q38=3:38, Q39=3:45, Q40=3:54, Q41=3:55, Q42=4:02, Q43=4:05, Q44=4:07, Q45=4:11, Q46=4:15, Q47=4:19, Q48=4:25, Q49=4:30, Q50=4:35, Q51=4:43, Q52=4:45, Q53=4:55, Q54=4:57, Q55=5:01, Q56=5:05, Q57=5:05, Q58=5:12, Q59=5:15, Q60=5:20, Q61=5:25, Q62=5:29, Q63=5:35, Q64=5:41, Q65=5:45, Q66=5:55, Q67=5:58, Q68=6:05, Q69=6:11, Q70=6:15, Q71=6:17, Q72=6:25, Q73=6:26, Q74=6:33, Q75=6:35, Q76=6:41, Q77=6:45, Q78=6:50, Q79=6:55, Q80=7:01, Q81=7:05, Q82=7:08, Q83=7:15, Q84=7:18, Q85=7:25, Q86=7:29, Q87=7:35, Q88=7:45, Q89=7:48, Q90=7:55, Q91=8:05, Q92=8:07, Q93=8:15, Q94=8:21, Q95=8:25, Q96=8:35, Q97=8:40, Q98=8:45, Q99=8:55, Q100=8:59, Q101=9:05, Q102=9:15, Q103=9:17, Q104=9:25, Q105=9:35, Q106=9:38, Q107=9:45, Q108=9:49, Q109=9:55, Q110=9:57
