# Pré-QA visual automático

- Alvo: `canais/dossie-es/videos/022-cinco-familias/preqa` · 84 quadros · modelo `claude-sonnet-5-5` · custo US$ 0.192 · `tools/preqa_visual.py`
- Resultado: **REPROVADO (há bloqueante)** · bloqueante 1 · alto 2 · médio 17 · baixo 21
- Confira cada item no quadro (o modelo erra para os dois lados): falso positivo → anote e siga; defeito real → corrija e refaça os stills do trecho.

| Tempo | Quadro | Severidade | Categoria | Problema |
|---|---|---|---|---|
| 0:31 | Q04 `930.png` | medio | outro | A sobreposição (crossfade) entre a mesa com dinheiro, contrato e caneta e a obra com guindastes deixa a cena confusa, com as camadas bem misturadas. Se for só um frame de transição, não é defeito. Se for a cena fixa, a legibilidade é fraca. Na dúvida, registro. O texto do contrato está em borrões ilegíveis, que são aceitáveis. |
| 1:31 | Q10 `2730.png` | medio | elemento_fora | A torre do relógio parece um marco real de Boston, o que pode ser um lugar real onde se esperava um fictício. Os arranha-céus modernos de vidro e concreto também podem destoar da época. Confirmar contra o roteiro. |
| 3:21 | Q21 `6030.png` | medio | anacronismo | O carro visto pela janela traseira tem aparência de sedã dos anos 80 (faróis retangulares). Pode destoar da época do canal. Registro como dúvida entre estilo e defeito. |
| 3:31 | Q22 `6330.png` | medio | anacronismo | O carro preto parece um sedã de luxo dos anos 80 (grade tipo BMW/Jaguar, faróis duplos, rodas BBS), o que destoa se o trecho for ambientado nos anos 50-70. Não dá para confirmar a época só pelo quadro. Há também um emblema ou ornamento de capô e uma placa em branco na frente, sem texto legível. |
| 4:01 | Q25 `7230.png` | medio | elemento_fora | A placa de capítulo (EXPEDIENTE 4 / LA ACUSACIÓN) e o carimbo CLASIFICADO cobrem o rosto do agente da direita e parte do rosto do homem algemado. Há dúvida se é estilo: o texto está legível, mas a placa é semitransparente e deixa as figuras aparecerem por trás, o que atrapalha um pouco a leitura. |
| 5:11 | Q32 `9330.png` | alto | texto_inventado | As capas das revistas 'Expedientes Secretos' têm texto miúdo ilegível e inventado pela IA: subtítulos, 'HISTORIAS REALES DE ESPIONAJE QUE NO ESTÁN EN EL CANAL' parcialmente coberto, e caixas de texto minúsculas nas capas #1 e #3. Parte do título da capa #2 é cortada pela capa vizinha. |
| 5:11 | Q32 `9330.png` | medio | tela_preta | O fundo é quase preto (RGB ~14,13,12) com vinheta, e as capas ocupam só o centro. Pode ser vinheta intencional num quadro de encerramento/CTA, mas se não for transição vale conferir. Sinais automáticos de faixas escuras nas quatro bordas. |
| 5:21 | Q33 `9630.png` | bloqueante | fundo/faixa | Faixa marrom chapada (RGB 44,32,23) ocupa cerca de 13% da base do quadro, abaixo da parede azul-ardósia. Parece uma mesa, mas corta o fundo de forma abrupta e não combina com ele. Pode ser estilo intencional de mesa/prateleira; se não for, é defeito. |
| 5:21 | Q33 `9630.png` | medio | elemento_fora | O carimbo "DE REGALO" cobre boa parte do segundo pôster e a figura central. Parece intencional, mas tapa o conteúdo. O pôster da esquerda tem o rótulo "PÓSTER", e os outros dois itens não têm rótulo. |
| 6:31 | Q40 `11730.png` | medio | texto_cortado | A placa "LUGAR Y FECHA" mostra só a letra "M" no campo do local. Provavelmente é uma animação de digitação em andamento (não é defeito nesse caso). Se o quadro for estático, o texto está incompleto. |
| 7:21 | Q45 `13230.png` | medio | elemento_fora | A placa de capítulo ('EXPEDIENTE 7 / LOS CIEN AÑOS') cobre quase todos os personagens da cena. O carimbo 'CLASIFICADO' cobre a cabeça de uma figura no canto superior direito da placa. Provavelmente é o título intencional do capítulo, mas é preciso confirmar se a cobertura e a sobreposição do carimbo são desejadas. |
| 8:21 | Q51 `15030.png` | medio | elemento_fora | O botão 'SUSCRÍBETE' com sino, no canto superior direito, tem o texto miúdo 'DOSSIER EN MINUTOS' sobreposto à borda inferior do cartão. A legibilidade é fraca e o texto parece cortado ou encavalado. Pode ser um CTA intencional do canal; a dúvida é só o acabamento do micro-texto. |
| 9:41 | Q59 `17430.png` | medio | fundo/faixa | Fachada repetitiva de janelas idênticas, com faixa vermelha chapada no topo e sem profundidade. Parece textura/padrão gerado, não cena. Na dúvida entre estilo e defeito, registrado como médio. |
| 9:51 | Q60 `17730.png` | alto | anacronismo | Os carros estacionados no fundo à direita parecem sedãs dos anos 80 ou 90, o que destoa da época dos irmãos Gambino em ternos dos anos 50 e 60. |
| 10:11 | Q62 `18330.png` | medio | anacronismo | Os carros à direita parecem modelos dos anos 80. Na dúvida sobre a época da cena, fica como médio. |
| 10:31 | Q64 `18930.png` | medio | anacronismo | Os caminhões de carga e as roupas parecem dos anos 80 ou 90. A época real do trecho é incerta, então registrado como dúvida. |
| 10:51 | Q66 `19530.png` | medio | elemento_fora | A placa de capítulo ('EXPEDIENTE 10 / EL PESCADO') cobre boa parte da cena, e o carimbo 'CLASIFICADO' invade a borda superior direita da placa. O carimbo parece intencional, mas está colado na borda; confirmar se a sobreposição é desejada. |
| 11:51 | Q72 `21330.png` | medio | anacronismo | Empilhadeira moderna com cabine e gaiola de proteção, num cenário de armazém dos anos 50/60. As empilhadeiras já existiam, mas o modelo parece posterior à época do dossiê. Dúvida entre estilo e defeito. |
| 12:21 | Q75 `22230.png` | medio | anacronismo | O caminhão de lixo tem cabine e design modernos, dos anos 90/2000, e destoa da época dos anos 50-70 do resto do vídeo. Na dúvida entre estilo e defeito, ficou como médio, pois o contexto da cena não está claro. |
| 13:41 | Q83 `24630.png` | medio | anacronismo | Manhattan à noite com as Torres Gêmeas e o Empire State, de cima. Se a cena for pré-2001 está correta. Se o trecho for pós-11/9 ou atual, as torres seriam anacrônicas. Confirmar pelo contexto da narração. Também há uma ponte na margem direita e prédios que parecem inventados na geografia, com Midtown e Downtown muito misturados. |

21 item(ns) de severidade baixa só no PREQA-visual.json (use --incluir-baixo para listar).

## Sinais automáticos (PIL, sem IA)

- Q01 (0:01): faixa uniforme na borda topo: 7% do quadro, cor RGB(54,70,84)
- Q32 (5:11): faixa uniforme na borda topo: 21% do quadro, cor RGB(19,17,15)
- Q32 (5:11): faixa uniforme na borda base: 13% do quadro, cor RGB(14,13,12)
- Q32 (5:11): faixa uniforme na borda esquerda: 19% do quadro, cor RGB(14,13,12)
- Q32 (5:11): faixa uniforme na borda direita: 19% do quadro, cor RGB(14,13,12)
- Q33 (5:21): faixa uniforme na borda base: 13% do quadro, cor RGB(44,32,23)

## Quadros

Q01=0:01, Q02=0:11, Q03=0:21, Q04=0:31, Q05=0:41, Q06=0:51, Q07=1:01, Q08=1:11, Q09=1:21, Q10=1:31, Q11=1:41, Q12=1:51, Q13=2:01, Q14=2:11, Q15=2:21, Q16=2:31, Q17=2:41, Q18=2:51, Q19=3:01, Q20=3:11, Q21=3:21, Q22=3:31, Q23=3:41, Q24=3:51, Q25=4:01, Q26=4:11, Q27=4:21, Q28=4:31, Q29=4:41, Q30=4:51, Q31=5:01, Q32=5:11, Q33=5:21, Q34=5:31, Q35=5:41, Q36=5:51, Q37=6:01, Q38=6:11, Q39=6:21, Q40=6:31, Q41=6:41, Q42=6:51, Q43=7:01, Q44=7:11, Q45=7:21, Q46=7:31, Q47=7:41, Q48=7:51, Q49=8:01, Q50=8:11, Q51=8:21, Q52=8:31, Q53=8:41, Q54=8:51, Q55=9:01, Q56=9:11, Q57=9:21, Q58=9:31, Q59=9:41, Q60=9:51, Q61=10:01, Q62=10:11, Q63=10:21, Q64=10:31, Q65=10:41, Q66=10:51, Q67=11:01, Q68=11:11, Q69=11:21, Q70=11:31, Q71=11:41, Q72=11:51, Q73=12:01, Q74=12:11, Q75=12:21, Q76=12:31, Q77=12:41, Q78=12:51, Q79=13:01, Q80=13:11, Q81=13:21, Q82=13:31, Q83=13:41, Q84=13:51
