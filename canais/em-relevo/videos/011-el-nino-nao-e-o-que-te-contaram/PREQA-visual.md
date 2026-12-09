# Pré-QA visual automático

- Alvo: `canais/em-relevo/videos/011-el-nino-nao-e-o-que-te-contaram/preqa` · 108 quadros · modelo `claude-sonnet-5-5` · custo US$ 0.413 · `tools/preqa_visual.py`
- Resultado: **REPROVADO (há bloqueante)** · bloqueante 2 · alto 23 · médio 38 · baixo 26
- Confira cada item no quadro (o modelo erra para os dois lados): falso positivo → anote e siga; defeito real → corrija e refaça os stills do trecho.

| Tempo | Quadro | Severidade | Categoria | Problema |
|---|---|---|---|---|
| 0:32 | Q06 `960.png` | alto | texto_encavalado | A caixa de legenda 'A MAIOR CHUVA NO SUL?' cobre a parte de baixo da régua RONI, incluindo a marca de 1,5 e boa parte do tubo. A caixa 'O MAIOR DA HISTÓRIA?' também cobre a parte inferior da régua ONI. Os dois blocos escondem a escala e atrapalham a leitura. |
| 0:32 | Q06 `960.png` | medio | valor_errado | A régua ONI marca cerca de 2,75 e a RONI cerca de 2,15, com um traço cinza em cerca de 2,4. Os números não têm rótulo, então não dá para saber o que cada traço representa. Já em Q03 o ONI era +2,73. Se o valor ainda estiver subindo na animação, vale conferir se o valor final bate. |
| 0:38 | Q07 `1140.png` | bloqueante | fundo/faixa | Faixas navy chapadas no topo e na base do quadro (cerca de 4% cada, RGB ~12,35,71), como letterbox em volta do mapa de calor. Não é vinheta, e sim barra sólida que quebra a continuidade do fundo. |
| 0:38 | Q07 `1140.png` | medio | outro | O mapa de calor do Pacífico aparece muito pixelado, com células grandes e visíveis, e sem rótulo, legenda ou contexto geográfico. Pode ser o estilo do dado, mas a legibilidade e a qualidade ficam fracas em tela cheia. |
| 0:50 | Q09 `1500.png` | alto | fundo/faixa | Faixas chapadas navy no topo (~4%) e na base (~10%) emolduram o mapa de calor, que não ocupa o quadro inteiro. Há um pixel quadrado escuro isolado à direita (~x1220,y375) que parece artefato. |
| 0:56 | Q10 `1680.png` | alto | fundo/faixa | Faixas navy chapadas no topo (~8%) e na base (~6%) em volta do mapa; a margem muda de tamanho entre os quadros. A legenda inferior fica sobre a faixa da base. |
| 1:02 | Q11 `1860.png` | alto | elemento_fora | O cartão do termômetro corta o texto 'NIÑO 3.4 · ACIMA DO NORMAL · 01 DEZ ...' na borda direita, deixando a data incompleta. O cartão também invade a faixa da base. |
| 1:02 | Q11 `1860.png` | medio | fundo/faixa | Faixas navy no topo e na base com altura diferente da do Q10. As bordas do mapa 'respiram', e a legenda inferior se sobrepõe à faixa. |
| 1:08 | Q12 `2040.png` | alto | texto_cortado | O cartão '+3,80 °C' tem o subtítulo 'NIÑO 3.4 · ACIMA DO NORMAL · 01 DEZ ...' cortado pela borda direita do cartão. A data fica incompleta. |
| 1:08 | Q12 `2040.png` | alto | valor_errado | A legenda de anos mostra 1997: +2,58, 2015: +3,29 e 1982: +2,76, enquanto o Q16 mostra 2015 · 2,59 na régua ONI. Os valores são de métricas diferentes (Niño 3.4 versus ONI) e podem confundir. Além disso, 1997 aparece menor que 1982, o que é estranho para o pico histórico. Convém conferir os dados. |
| 1:08 | Q12 `2040.png` | medio | fundo/faixa | Faixas navy finas no topo e na base do mapa. A legenda de cores no canto superior direito usa uma cor azul-clara para 2015 e outra para 1997 que se confundem com o oceano. |
| 1:14 | Q13 `2220.png` | medio | texto_encavalado | O título 'ONI · MÉDIA DE 3 MESES...' fica quase colado ao subtítulo 'ONI · RÉGUA TRADICIONAL' e parece sobreposto. Os dois são redundantes e desalinhados. |
| 1:14 | Q13 `2220.png` | medio | outro | A composição está desequilibrada: a régua fica no centro-esquerda e um terço direito do quadro está vazio. Há uma linha fina cinza na borda inferior. A escala 1–3 sem a unidade °C é fraca. |
| 1:26 | Q15 `2580.png` | medio | texto_encavalado | O título 'ONI · MÉDIA DE 3 MESES...' fica colado ao subtítulo 'ONI · RÉGUA TRADICIONAL'. O rótulo 'O MAIOR DESDE 1950' no canto superior direito está solto. |
| 1:32 | Q16 `2760.png` | medio | texto_encavalado | Os rótulos '2026 · 2,73' e '2015 · 2,59' ficam muito próximos, quase encostados. O título 'ONI · A RÉGUA TRADICIONAL' repete o subtítulo logo abaixo. |
| 1:32 | Q16 `2760.png` | medio | valor_errado | Na régua o marcador de 2015 está em 2,59, mas no Q12 o valor de 2015 aparece como +3,29. A diferença vem de métricas distintas e pode parecer inconsistente ao espectador. |
| 1:38 | Q17 `2940.png` | alto | texto_encavalado | O título 'ONI · A RÉGUA TRADICIONAL' aparece duplicado: um no canto superior esquerdo (grande) e outro menor acima da régua. É um HUD/título duplicado. Além disso, a composição ocupa só a metade esquerda e deixa a direita vazia. |
| 1:44 | Q18 `3120.png` | alto | texto_encavalado | Mesmo título duplicado: 'ONI · A RÉGUA TRADICIONAL' no canto superior esquerdo e de novo acima da régua. A metade direita do quadro fica vazia. |
| 1:50 | Q19 `3300.png` | bloqueante | fundo/faixa | Faixa chapada azul-marinho (RGB 12,35,71) na borda direita, cerca de 10% da largura (x>1150). O mapa satélite não preenche o quadro inteiro. |
| 2:08 | Q22 `3840.png` | medio | texto_encavalado | A placa de capítulo '2 · TRÊS PRIMAVERAS NO SUL' no canto superior esquerdo fica colada ao rótulo da fonte 'CHUVA OUT-NOV 2026 × MÉDIA...' e as duas quase se tocam. A legibilidade é boa, mas o espaçamento é apertado. |
| 2:56 | Q30 `5280.png` | medio | elemento_fora | A linha tracejada 'NORMAL = 100%' e o rótulo sumiram, ao contrário de Q25–Q29 e Q31. O selo 'NASA GPM IMERG · CÁLCULO NOSSO' no topo direito está esmaecido, em cinza. Parece uma transição, mas a referência dos 100% faltando deixa as barras sem base de comparação. Se não for transição, é defeito. |
| 3:02 | Q31 `5460.png` | medio | elemento_fora | O selo de fonte 'NASA GPM IMERG · CÁLCULO NOSSO' do topo direito sumiu. A linha 'NORMAL = 100%' voltou, mas as barras 2026 de RS e SC passam dela sem ficar claras. O rótulo 'PARANÁ' fica abaixo da barra 2026, deslocado em relação ao grupo, que ainda está em construção. |
| 3:14 | Q33 `5820.png` | medio | texto_encavalado | Os rótulos '2026 CENTRO DA CHUVA' e '2023 ALTO URUGUAI' ficam muito próximos e a caixa do Alto Uruguai cobre a divisa entre SC e RS. A leitura é possível, mas o conjunto fica apertado. |
| 3:20 | Q34 `6000.png` | medio | elemento_fora | O recorte do canal no canto superior direito mostra 'ENCOSTOU' sobre um mapa de calor do Pacífico. A legenda tem '1997 e 2015 · NO CANAL' com quebra de linha ruim, e a palavra 'ENCOSTOU' cobre parte da imagem. Estilo possivelmente intencional, mas a legenda quebra de forma estranha ('· NO CANAL' sozinho na segunda linha). |
| 3:44 | Q38 `6720.png` | medio | valor_errado | Há dúvida sobre o dado: o rótulo diz '2026: 65% da chuva normal', mas o mapa de anomalia no Amazonas tem em sua maior parte tom bege/marrom e manchas verde-escuras. A legenda inferior tem o selo amarelo à esquerda, o que parece intencional. |
| 4:08 | Q42 `7440.png` | alto | texto_encavalado | O rótulo do subtítulo de capítulo 'NWS · PUBLIC I…' no canto superior esquerdo fica cortado/escondido atrás da folha do documento, e o texto fica incompleto. |
| 4:08 | Q42 `7440.png` | medio | texto_cortado | O documento é cortado pela borda inferior da tela, com texto pela metade na última linha. Pode ser enquadramento normal de scroll, mas há dúvida. |
| 4:08 | Q42 `7440.png` | medio | texto_encavalado | A caixa de destaque rosa cobre a linha 'Subject: Public Information Statement...' e deixa o texto da primeira linha pouco legível, quase apagado. |
| 4:14 | Q43 `7620.png` | medio | texto_encavalado | A primeira linha do 'Subject:' fica quase ilegível sob o destaque rosa; o texto é cortado pela caixa. |
| 4:20 | Q44 `7800.png` | alto | valor_errado | A régua 'ONI' mostra 2026 · 2,73 no topo, mas a escala começa em 1 e a marca está sobre a barra com valor aparentemente deslocado: o traço laranja aparece em ~2,73 enquanto o eixo '3' está bem acima. A régua RONI está vazia, o que é aceitável nesse momento. |
| 4:26 | Q45 `7980.png` | alto | valor_errado | O marcador 'RONI 2026 · 2,15' está posicionado sobre a marca '2' da régua (~2,0), não em 2,15. A curva vermelha também termina antes de tocar o marcador. Valor posicionado errado. |
| 4:38 | Q47 `8340.png` | medio | valor_errado | A linha de 1983 · 2,40 na RONI está na altura ~2,4, o que é consistente; porém há dúvida se a escala 1–3 com marcas de 2 em 2 está correta, pois os ticks intermediários não estão rotulados. |
| 4:44 | Q48 `8520.png` | alto | valor_errado | Na régua RONI, os marcadores não batem com os rótulos: 1983 · 2,40 e 1997 · 2,28 ficam próximos de 2,4 e 2,3, mas o traço de 2015 está em ~1,7 com rótulo '2,25', claramente fora da escala. Os rótulos de 2015 ficam desalinhados com a linha. |
| 5:02 | Q51 `9060.png` | alto | moldura | O mapa de satélite não preenche o quadro: faixas navy chapadas em cima e embaixo (~10% cada) e uma faixa à esquerda (~2%). Parece moldura/letterbox sem intenção. O mapa ainda aparece cortado na borda direita. |
| 5:08 | Q52 `9240.png` | medio | moldura | Faixas navy chapadas em cima (~8%) e embaixo (~6%) em volta do mapa, com linha tracejada branca nas bordas do mapa. Pode ser um enquadramento intencional, mas ainda parece letterbox. |
| 5:08 | Q52 `9240.png` | medio | legenda | A legenda 'FAIXA TROPICAL INTEIRA · 20°S–20°N · EM VOLTA DO PLANETA' fica sobre a borda inferior do mapa e a faixa navy, com baixo contraste (texto cinza sobre fundo escuro semitransparente). A caixa da legenda começa um pouco cortada à esquerda. |
| 5:14 | Q53 `9420.png` | medio | moldura | Faixas navy chapadas em cima (~7%) e embaixo (~6%) com linha tracejada branca nas bordas do mapa. Mesma dúvida de letterbox x estilo intencional. |
| 5:20 | Q54 `9600.png` | medio | outro | A comparação 'COMO É' em cima e embaixo mostra o mesmo mapa duplicado sem rótulo no painel inferior, o que confunde. Provavelmente é o início da transição para o painel 'MENOS O PISO DOS TRÓPICOS'. |
| 5:26 | Q55 `9780.png` | medio | outro | Os dois painéis ainda estão idênticos e o painel inferior está sem título. A comparação não aparece, só mapa duplicado, possivelmente um frame de transição. |
| 6:14 | Q63 `11220.png` | alto | valor_errado | A barra de 2026 ainda não apareceu, mas o rótulo '+3,80' e o ano '2026' já estão visíveis, flutuando sobre a linha de base sem barra. O valor é exibido antes de crescer e o rótulo se sobrepõe à linha. |
| 6:56 | Q70 `12480.png` | alto | valor_errado | A marca '2023 · 1,99' na régua ONI aparece em torno de 1,4 (dentro da faixa Moderado), muito abaixo do 2 da escala. Valor animado começou errado, em posição incompatível com o número. |
| 6:56 | Q70 `12480.png` | medio | texto_encavalado | Os títulos 'ONI · RÉGUA TRADICIONAL' e 'RONI · RÉGUA OFICIAL' ficam colados abaixo do título '2023: A MESMA ONDA, DUAS LEITURAS', quase encostando nele (y≈100 e y≈124). Leitura apertada. |
| 7:02 | Q71 `12660.png` | alto | valor_errado | Na régua RONI, a marca '2023 · 1,42' está na base (valor 1), não em 1,42. O rótulo '1,42' quase sai da borda direita. Na régua ONI, a linha de 1,99 cobre o número '2' do eixo. Possível mostrador ainda animando, mas a posição está claramente errada. |
| 7:02 | Q71 `12660.png` | medio | elemento_fora | O selo 'QUASE MUITO FORTE' fica colado na borda inferior (≈ y 636–697) e perto do rótulo '2023 · 1,42', apertado e perto de ser cortado. Não está claro a qual régua ele se refere. |
| 7:26 | Q75 `13380.png` | medio | texto_encavalado | A linha tracejada vermelha de 'HISTÓRICO ≥ 2,5' corta os rótulos 'MUITO FORTE' das duas réguas (ONI e RONI), com o texto riscado e de leitura prejudicada. |
| 7:32 | Q76 `13560.png` | alto | texto_encavalado | O cartão '~60% DE CHANCE…' cobre boa parte da régua ONI, escondendo o rótulo 'MUITO FORTE' e as marcas do eixo (2). A linha tracejada 'MUITO FORTE' continua cortando os rótulos da régua RONI. |
| 7:50 | Q79 `14100.png` | alto | texto_encavalado | O cartão '2,15 → 2,5' cobre o fim da linha tracejada e o rótulo '2,5', além de parte da curva de 1982 por volta de fev. O rótulo '2,5' fica meio escondido atrás do cartão. |
| 7:56 | Q80 `14280.png` | alto | texto_encavalado | O cartão '2,15 → 2,5' está sobre o rótulo '2,5' da linha tracejada e sobre a curva de 1982 (pico em fev), e o rótulo fica cortado atrás da caixa. |
| 8:02 | Q81 `14460.png` | alto | texto_encavalado | No canto superior esquerdo, a placa do ano (provavelmente '2023') está parcialmente escondida atrás da faixa vermelha '6 · O QUE O NÚMERO NÃO DIZ'. Só aparece um pedaço da placa teal, e o texto fica ilegível. |
| 8:02 | Q81 `14460.png` | medio | texto_cortado | Na borda esquerda do painel, o rótulo do satélite ('Flooded area') aparece cortado pela borda, e o crédito minúsculo da imagem no rodapé fica ilegível. Pode ser aceitável como enquadramento do mapa. |
| 8:08 | Q82 `14640.png` | medio | texto_cortado | O rótulo 'Flooded area' do mapa satélite fica cortado na borda esquerda e aparece só como 'ed a'. É um texto de mapa embutido que o movimento de câmera deixou ilegível. |
| 8:38 | Q87 `15540.png` | medio | elemento_fora | A legenda 'CHUVA OUT-NOV × MÉDIA · MESMA ESCALA · NASA' atravessa as divisões dos painéis 2015 e 2023 e cobre parte do mapa. O texto é cortado pelo traço branco divisor entre os painéis, na altura de 'ESCALA'. |
| 8:44 | Q88 `15720.png` | medio | elemento_fora | A legenda de rodapé cruza a linha divisória entre os painéis. Os rótulos 'SUL DO RS' e 'ALTO URUGUAI' ficam sobre o mapa e a borda do estado, e o de 'ALTO URUGUAI' encosta na linha do contorno. A legibilidade é boa, mas há sobreposição. |
| 9:26 | Q95 `16980.png` | alto | valor_errado | O marcador laranja '2026 · 2,73' está sobre a marca do 2 da régua ONI, em torno de 2,0, e não perto de 2,73. No Q96 o mesmo marcador aparece perto de 2,7. O valor animado está claramente errado nesse quadro, ou a régua se desloca durante a animação. |
| 9:38 | Q97 `17340.png` | medio | texto_encavalado | A linha tracejada vermelha 'HISTÓRICO ≥ 2,5' cruza a régua ONI e a régua RONI e passa por cima do rótulo '1983 · 2,40', que fica muito perto. A caixa 'OFICIAL: AINDA NÃO' está entre as réguas, sem cobrir os valores, mas o conjunto fica apertado. |
| 9:44 | Q98 `17520.png` | alto | texto_encavalado | A caixa '~60% DE VIRAR' cobre parte da régua ONI à esquerda e da régua RONI à direita. A marca '2' da escala RONI fica atrás da caixa e é cortada. O rótulo da régua perde legibilidade. |
| 9:50 | Q99 `17700.png` | alto | elemento_fora | Os dois painéis (cima e baixo) mostram praticamente a mesma imagem. O rótulo 'PACÍFICO + PISO' aparece só no painel de cima e o de baixo não tem legenda. Parece um quadro duplicado ou a comparação ainda não carregada. |
| 10:02 | Q101 `18060.png` | medio | moldura | Faixas azul-marinho chapadas no topo e na base (~8% cada), em formato letterbox. Podem ser intencionais por causa da legenda, mas cortam o mapa. |
| 10:02 | Q101 `18060.png` | medio | legenda | A legenda 'O TAMANHO DO EL NIÑO: PERGUNTA SOBRE O PACÍFICO' é amarela sobre mapa laranja e fica com contraste fraco. Também parece texto de roteiro/título, não fala. |
| 10:14 | Q103 `18420.png` | medio | elemento_fora | A legenda tem 'PAINEL EL NIÑO' em laranja, mas nenhum elemento laranja aparece no mapa. O texto do rótulo ('A CHUVA: NO MAPA DA CHUVA') também parece um placeholder. |
| 10:20 | Q104 `18600.png` | medio | valor_errado | O painel esquerdo 'RS · 2023' usa mapa de chuva com o recorte do RS, mas o '194% DO NORMAL' fica colado no canto inferior esquerdo e sobre a borda do quadro. O painel direito (PR · 2026) não tem valor. A comparação fica assimétrica. |
| 10:26 | Q105 `18780.png` | medio | texto_encavalado | A caixa 'SMS 40199' cobre o topo do RS e parte do PR no centro do mapa. A segunda linha do subtítulo quebra deixando 'CIVIL' sozinha, o que é uma quebra feia. Pode ser intencional como CTA sobre o mapa, por isso a severidade é média. |
| 10:32 | Q106 `18960.png` | medio | texto_encavalado | A caixa 'SMS 40199' continua cobrindo o topo do RS e parte do PR. 'CIVIL' fica órfã na segunda linha do subtítulo. |

26 item(ns) de severidade baixa só no PREQA-visual.json (use --incluir-baixo para listar).

## Sinais automáticos (PIL, sem IA)

- Q05 (0:26): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q05 (0:26): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q05 (0:26): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q05 (0:26): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,203)
- Q06 (0:32): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q06 (0:32): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q06 (0:32): faixa uniforme na borda esquerda: 4% do quadro, cor RGB(242,235,220)
- Q06 (0:32): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,203)
- Q07 (0:38): faixa uniforme na borda topo: 4% do quadro, cor RGB(12,35,71)
- Q07 (0:38): faixa uniforme na borda base: 4% do quadro, cor RGB(12,34,69)
- Q09 (0:50): faixa uniforme na borda topo: 4% do quadro, cor RGB(12,35,71)
- Q09 (0:50): faixa uniforme na borda base: 10% do quadro, cor RGB(12,34,69)
- Q10 (0:56): faixa uniforme na borda topo: 8% do quadro, cor RGB(12,35,71)
- Q10 (0:56): faixa uniforme na borda base: 6% do quadro, cor RGB(12,34,69)
- Q11 (1:02): faixa uniforme na borda topo: 6% do quadro, cor RGB(12,35,71)
- Q11 (1:02): faixa uniforme na borda base: 6% do quadro, cor RGB(12,34,69)
- Q12 (1:08): faixa uniforme na borda topo: 4% do quadro, cor RGB(12,35,71)
- Q12 (1:08): faixa uniforme na borda base: 4% do quadro, cor RGB(12,34,69)
- Q13 (1:14): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q13 (1:14): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q13 (1:14): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q13 (1:14): faixa uniforme na borda direita: 33% do quadro, cor RGB(236,225,203)
- Q14 (1:20): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q14 (1:20): faixa uniforme na borda base: 5% do quadro, cor RGB(226,215,195)
- Q14 (1:20): faixa uniforme na borda direita: 33% do quadro, cor RGB(236,225,203)
- Q15 (1:26): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q15 (1:26): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q15 (1:26): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q15 (1:26): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,203)
- Q16 (1:32): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q16 (1:32): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q16 (1:32): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q16 (1:32): faixa uniforme na borda direita: 33% do quadro, cor RGB(236,225,203)
- Q17 (1:38): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q17 (1:38): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q17 (1:38): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q17 (1:38): faixa uniforme na borda direita: 33% do quadro, cor RGB(236,225,203)
- Q18 (1:44): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q18 (1:44): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q18 (1:44): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q18 (1:44): faixa uniforme na borda direita: 33% do quadro, cor RGB(236,225,203)
- Q19 (1:50): faixa uniforme na borda direita: 10% do quadro, cor RGB(12,35,71)
- Q25 (2:26): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q25 (2:26): faixa uniforme na borda base: 14% do quadro, cor RGB(226,215,195)
- Q25 (2:26): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q25 (2:26): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,203)
- Q26 (2:32): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q26 (2:32): faixa uniforme na borda base: 14% do quadro, cor RGB(226,215,195)
- Q26 (2:32): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q26 (2:32): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,203)
- Q27 (2:38): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q27 (2:38): faixa uniforme na borda base: 14% do quadro, cor RGB(226,215,195)
- Q27 (2:38): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q27 (2:38): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,203)
- Q28 (2:44): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q28 (2:44): faixa uniforme na borda base: 14% do quadro, cor RGB(226,215,195)
- Q28 (2:44): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q28 (2:44): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,203)
- Q29 (2:50): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q29 (2:50): faixa uniforme na borda base: 14% do quadro, cor RGB(226,215,195)
- Q29 (2:50): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q29 (2:50): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,203)
- Q30 (2:56): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q30 (2:56): faixa uniforme na borda base: 25% do quadro, cor RGB(226,215,195)
- Q30 (2:56): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q30 (2:56): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,203)
- Q31 (3:02): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q31 (3:02): faixa uniforme na borda base: 14% do quadro, cor RGB(226,215,195)
- Q31 (3:02): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q31 (3:02): faixa uniforme na borda direita: 12% do quadro, cor RGB(236,225,203)
- Q42 (4:08): faixa uniforme na borda topo: 4% do quadro, cor RGB(249,246,241)
- Q42 (4:08): faixa uniforme na borda direita: 10% do quadro, cor RGB(236,225,204)
- Q44 (4:20): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q44 (4:20): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q44 (4:20): faixa uniforme na borda direita: 14% do quadro, cor RGB(236,225,203)
- Q45 (4:26): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q45 (4:26): faixa uniforme na borda base: 7% do quadro, cor RGB(226,215,195)
- Q45 (4:26): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q45 (4:26): faixa uniforme na borda direita: 3% do quadro, cor RGB(236,225,203)
- Q46 (4:32): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q46 (4:32): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q46 (4:32): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q46 (4:32): faixa uniforme na borda direita: 17% do quadro, cor RGB(236,225,203)
- Q47 (4:38): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q47 (4:38): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q47 (4:38): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q47 (4:38): faixa uniforme na borda direita: 7% do quadro, cor RGB(236,225,203)
- Q48 (4:44): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q48 (4:44): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q48 (4:44): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q48 (4:44): faixa uniforme na borda direita: 7% do quadro, cor RGB(236,225,203)
- Q49 (4:50): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q49 (4:50): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q49 (4:50): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q49 (4:50): faixa uniforme na borda direita: 3% do quadro, cor RGB(236,225,203)
- Q50 (4:56): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q50 (4:56): faixa uniforme na borda base: 8% do quadro, cor RGB(226,215,195)
- Q50 (4:56): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q50 (4:56): faixa uniforme na borda direita: 3% do quadro, cor RGB(236,225,203)
- Q51 (5:02): faixa uniforme na borda topo: 10% do quadro, cor RGB(12,35,71)
- Q51 (5:02): faixa uniforme na borda base: 10% do quadro, cor RGB(12,34,69)
- Q52 (5:08): faixa uniforme na borda topo: 8% do quadro, cor RGB(12,35,71)
- Q52 (5:08): faixa uniforme na borda base: 6% do quadro, cor RGB(12,34,69)
- Q53 (5:14): faixa uniforme na borda topo: 7% do quadro, cor RGB(12,35,71)
- Q53 (5:14): faixa uniforme na borda base: 6% do quadro, cor RGB(12,34,69)
- Q57 (5:38): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q57 (5:38): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q57 (5:38): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q57 (5:38): faixa uniforme na borda direita: 11% do quadro, cor RGB(236,225,203)
- Q58 (5:44): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q58 (5:44): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q58 (5:44): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q58 (5:44): faixa uniforme na borda direita: 11% do quadro, cor RGB(236,225,203)
- Q59 (5:50): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q59 (5:50): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q59 (5:50): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q59 (5:50): faixa uniforme na borda direita: 11% do quadro, cor RGB(236,225,203)
- Q60 (5:56): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q60 (5:56): faixa uniforme na borda base: 9% do quadro, cor RGB(226,215,195)
- Q60 (5:56): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q60 (5:56): faixa uniforme na borda direita: 11% do quadro, cor RGB(236,225,203)
- Q61 (6:02): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q61 (6:02): faixa uniforme na borda base: 9% do quadro, cor RGB(226,215,195)
- Q61 (6:02): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q61 (6:02): faixa uniforme na borda direita: 11% do quadro, cor RGB(236,225,203)
- Q62 (6:08): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q62 (6:08): faixa uniforme na borda base: 9% do quadro, cor RGB(226,215,195)
- Q62 (6:08): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q62 (6:08): faixa uniforme na borda direita: 11% do quadro, cor RGB(236,225,203)
- Q63 (6:14): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q63 (6:14): faixa uniforme na borda base: 8% do quadro, cor RGB(226,215,195)
- Q63 (6:14): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q63 (6:14): faixa uniforme na borda direita: 16% do quadro, cor RGB(236,225,203)
- Q64 (6:20): faixa uniforme na borda topo: 5% do quadro, cor RGB(244,237,224)
- Q64 (6:20): faixa uniforme na borda base: 8% do quadro, cor RGB(226,215,195)
- Q64 (6:20): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q64 (6:20): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,203)
- Q65 (6:26): faixa uniforme na borda topo: 13% do quadro, cor RGB(39,54,87)
- Q65 (6:26): faixa uniforme na borda base: 33% do quadro, cor RGB(32,44,71)
- Q65 (6:26): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(38,52,84)
- Q65 (6:26): faixa uniforme na borda direita: 33% do quadro, cor RGB(33,45,74)
- Q66 (6:32): faixa uniforme na borda topo: 13% do quadro, cor RGB(39,54,87)
- Q66 (6:32): faixa uniforme na borda base: 33% do quadro, cor RGB(32,44,71)
- Q66 (6:32): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(38,52,84)
- Q66 (6:32): faixa uniforme na borda direita: 33% do quadro, cor RGB(33,45,74)
- Q67 (6:38): faixa uniforme na borda topo: 13% do quadro, cor RGB(39,54,87)
- Q67 (6:38): faixa uniforme na borda base: 33% do quadro, cor RGB(32,44,71)
- Q67 (6:38): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(38,52,84)
- Q67 (6:38): faixa uniforme na borda direita: 9% do quadro, cor RGB(33,45,74)
- Q68 (6:44): faixa uniforme na borda topo: 13% do quadro, cor RGB(39,54,87)
- Q68 (6:44): faixa uniforme na borda base: 18% do quadro, cor RGB(31,42,68)
- Q68 (6:44): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(38,52,84)
- Q68 (6:44): faixa uniforme na borda direita: 9% do quadro, cor RGB(33,46,74)
- Q69 (6:50): faixa uniforme na borda topo: 13% do quadro, cor RGB(39,54,87)
- Q69 (6:50): faixa uniforme na borda base: 18% do quadro, cor RGB(32,44,71)
- Q69 (6:50): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(38,52,84)
- Q69 (6:50): faixa uniforme na borda direita: 9% do quadro, cor RGB(33,45,74)
- Q70 (6:56): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q70 (6:56): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q70 (6:56): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q70 (6:56): faixa uniforme na borda direita: 15% do quadro, cor RGB(236,225,203)
- Q71 (7:02): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q71 (7:02): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q71 (7:02): faixa uniforme na borda direita: 3% do quadro, cor RGB(236,225,203)
- Q72 (7:08): faixa uniforme na borda topo: 4% do quadro, cor RGB(244,237,224)
- Q72 (7:08): faixa uniforme na borda base: 24% do quadro, cor RGB(226,215,195)
- Q72 (7:08): faixa uniforme na borda direita: 11% do quadro, cor RGB(236,225,203)
- Q73 (7:14): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q73 (7:14): faixa uniforme na borda base: 12% do quadro, cor RGB(226,215,195)
- Q73 (7:14): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q74 (7:20): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q74 (7:20): faixa uniforme na borda base: 12% do quadro, cor RGB(226,215,195)
- Q74 (7:20): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q75 (7:26): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q75 (7:26): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q75 (7:26): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q75 (7:26): faixa uniforme na borda direita: 3% do quadro, cor RGB(236,225,203)
- Q76 (7:32): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q76 (7:32): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q76 (7:32): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q76 (7:32): faixa uniforme na borda direita: 3% do quadro, cor RGB(236,225,203)
- Q77 (7:38): faixa uniforme na borda topo: 5% do quadro, cor RGB(244,237,224)
- Q77 (7:38): faixa uniforme na borda base: 17% do quadro, cor RGB(226,215,195)
- Q77 (7:38): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q77 (7:38): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,203)
- Q78 (7:44): faixa uniforme na borda topo: 5% do quadro, cor RGB(244,237,224)
- Q78 (7:44): faixa uniforme na borda base: 17% do quadro, cor RGB(226,215,195)
- Q78 (7:44): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q78 (7:44): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,203)
- Q79 (7:50): faixa uniforme na borda topo: 5% do quadro, cor RGB(244,237,224)
- Q79 (7:50): faixa uniforme na borda base: 17% do quadro, cor RGB(226,215,195)
- Q79 (7:50): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q79 (7:50): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,203)
- Q80 (7:56): faixa uniforme na borda topo: 5% do quadro, cor RGB(244,237,224)
- Q80 (7:56): faixa uniforme na borda base: 17% do quadro, cor RGB(226,215,195)
- Q80 (7:56): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q80 (7:56): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,203)
- Q85 (8:26): faixa uniforme na borda topo: 13% do quadro, cor RGB(244,237,224)
- Q85 (8:26): faixa uniforme na borda base: 24% do quadro, cor RGB(226,215,195)
- Q85 (8:26): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q85 (8:26): faixa uniforme na borda direita: 11% do quadro, cor RGB(236,225,203)
- Q86 (8:32): faixa uniforme na borda topo: 13% do quadro, cor RGB(244,237,224)
- Q86 (8:32): faixa uniforme na borda base: 19% do quadro, cor RGB(226,215,195)
- Q86 (8:32): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q86 (8:32): faixa uniforme na borda direita: 11% do quadro, cor RGB(236,225,203)
- Q89 (8:50): faixa uniforme na borda topo: 23% do quadro, cor RGB(202,206,209)
- Q91 (9:02): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q91 (9:02): faixa uniforme na borda base: 24% do quadro, cor RGB(226,215,195)
- Q91 (9:02): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q91 (9:02): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,203)
- Q92 (9:08): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q92 (9:08): faixa uniforme na borda base: 24% do quadro, cor RGB(226,215,195)
- Q92 (9:08): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q92 (9:08): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,203)
- Q93 (9:14): faixa uniforme na borda topo: 6% do quadro, cor RGB(244,237,224)
- Q93 (9:14): faixa uniforme na borda base: 9% do quadro, cor RGB(226,215,195)
- Q93 (9:14): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q93 (9:14): faixa uniforme na borda direita: 4% do quadro, cor RGB(236,225,203)
- Q94 (9:20): faixa uniforme na borda topo: 4% do quadro, cor RGB(244,237,224)
- Q94 (9:20): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q94 (9:20): faixa uniforme na borda direita: 33% do quadro, cor RGB(236,225,203)
- Q95 (9:26): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q95 (9:26): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q95 (9:26): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q95 (9:26): faixa uniforme na borda direita: 33% do quadro, cor RGB(236,225,203)
- Q96 (9:32): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q96 (9:32): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q96 (9:32): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q96 (9:32): faixa uniforme na borda direita: 17% do quadro, cor RGB(236,225,203)
- Q97 (9:38): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q97 (9:38): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q97 (9:38): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q97 (9:38): faixa uniforme na borda direita: 3% do quadro, cor RGB(236,225,203)
- Q98 (9:44): faixa uniforme na borda topo: 12% do quadro, cor RGB(244,237,224)
- Q98 (9:44): faixa uniforme na borda base: 13% do quadro, cor RGB(226,215,195)
- Q98 (9:44): faixa uniforme na borda esquerda: 5% do quadro, cor RGB(242,235,220)
- Q98 (9:44): faixa uniforme na borda direita: 3% do quadro, cor RGB(236,225,203)
- Q101 (10:02): faixa uniforme na borda topo: 8% do quadro, cor RGB(12,35,71)
- Q101 (10:02): faixa uniforme na borda base: 8% do quadro, cor RGB(12,34,69)
- Q108 (10:44): faixa uniforme na borda topo: 11% do quadro, cor RGB(39,54,87)
- Q108 (10:44): faixa uniforme na borda base: 11% do quadro, cor RGB(32,44,71)
- Q108 (10:44): faixa uniforme na borda esquerda: 8% do quadro, cor RGB(38,52,84)
- Q108 (10:44): faixa uniforme na borda direita: 6% do quadro, cor RGB(33,45,74)

## Quadros

Q01=0:02, Q02=0:08, Q03=0:14, Q04=0:20, Q05=0:26, Q06=0:32, Q07=0:38, Q08=0:44, Q09=0:50, Q10=0:56, Q11=1:02, Q12=1:08, Q13=1:14, Q14=1:20, Q15=1:26, Q16=1:32, Q17=1:38, Q18=1:44, Q19=1:50, Q20=1:56, Q21=2:02, Q22=2:08, Q23=2:14, Q24=2:20, Q25=2:26, Q26=2:32, Q27=2:38, Q28=2:44, Q29=2:50, Q30=2:56, Q31=3:02, Q32=3:08, Q33=3:14, Q34=3:20, Q35=3:26, Q36=3:32, Q37=3:38, Q38=3:44, Q39=3:50, Q40=3:56, Q41=4:02, Q42=4:08, Q43=4:14, Q44=4:20, Q45=4:26, Q46=4:32, Q47=4:38, Q48=4:44, Q49=4:50, Q50=4:56, Q51=5:02, Q52=5:08, Q53=5:14, Q54=5:20, Q55=5:26, Q56=5:32, Q57=5:38, Q58=5:44, Q59=5:50, Q60=5:56, Q61=6:02, Q62=6:08, Q63=6:14, Q64=6:20, Q65=6:26, Q66=6:32, Q67=6:38, Q68=6:44, Q69=6:50, Q70=6:56, Q71=7:02, Q72=7:08, Q73=7:14, Q74=7:20, Q75=7:26, Q76=7:32, Q77=7:38, Q78=7:44, Q79=7:50, Q80=7:56, Q81=8:02, Q82=8:08, Q83=8:14, Q84=8:20, Q85=8:26, Q86=8:32, Q87=8:38, Q88=8:44, Q89=8:50, Q90=8:56, Q91=9:02, Q92=9:08, Q93=9:14, Q94=9:20, Q95=9:26, Q96=9:32, Q97=9:38, Q98=9:44, Q99=9:50, Q100=9:56, Q101=10:02, Q102=10:08, Q103=10:14, Q104=10:20, Q105=10:26, Q106=10:32, Q107=10:38, Q108=10:44
