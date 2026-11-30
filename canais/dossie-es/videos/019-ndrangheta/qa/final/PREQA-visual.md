# Pré-QA visual automático

- Alvo: `canais/dossie-es/videos/019-ndrangheta/out/video.mp4` · 80 quadros (1 a cada 10 s) · modelo `claude-sonnet-5-5` · custo US$ 0.268 · `tools/preqa_visual.py`
- Resultado: **sem bloqueante** · bloqueante 0 · alto 6 · médio 17 · baixo 22
- Confira cada item no quadro (o modelo erra para os dois lados): falso positivo → anote e siga; defeito real → corrija e refaça os stills do trecho.

| Tempo | Quadro | Severidade | Categoria | Problema |
|---|---|---|---|---|
| 0:05 | Q01 `f0001.jpg` | medio | anacronismo | Montevidéu 2019 está desenhada como telhado com prédios de estilo europeu do leste/São Petersburgo (telhados de chapa, chaminés). Pode não parecer Montevidéu. O rótulo 'Cárcel Central' não bate com um prédio residencial comum. |
| 0:15 | Q02 `f0002.jpg` | medio | anacronismo | Carros dos anos 40/50 numa rua de Montevidéu, sem relação clara com a época do vídeo (2019 no Q01). Pode ser flashback intencional; confirmar. A placa pendurada no alto à esquerda está em branco, o que é aceitável. |
| 1:15 | Q08 `f0008.jpg` | alto | anacronismo | A bandeira da Itália (verde, branco, vermelho) aparece em um escritório de estilo anos 70. Há ainda mapa da Europa com contornos aproximados e sem rótulos, o que pode estar errado. Verificar se a bandeira cabe no contexto. |
| 2:25 | Q15 `f0015.jpg` | medio | texto_inventado | As cédulas em primeiro plano trazem inscrições falsas e ilegíveis na parte superior (texto de pseudo-letras no topo das notas) e retratos inventados. Como é plano de objeto, o texto fica pequeno, mas visível. |
| 2:45 | Q17 `f0017.jpg` | alto | texto_cortado | A placa 'LUGAR Y FECHA' mostra 'GIOIA TAURO, 197', com o ano truncado (falta o último dígito) e a grafia estranha ('GIOIA'). Pode ser animação de digitação, mas no still parece cortado. Confirmar se o texto termina completo. |
| 4:25 | Q27 `f0027.jpg` | medio | texto_inventado | Nas capas das revistas, os textos pequenos (subtítulos, caixas de nota, 'DOSSIER EN MINUTOS') ficam ilegíveis ou borrados, e a capa #3 aparece cortada, com '#3' parcialmente escondido. Em parte é composição intencional de mockup; vale conferir se o texto pequeno foi gerado pela IA ou veio do código. |
| 4:35 | Q28 `f0028.jpg` | medio | elemento_fora | O carimbo 'DE REGALO' cobre o rosto e o corpo da figura no segundo pôster, atrapalhando a leitura. A composição está deslocada para a esquerda, com a metade direita do quadro vazia, e uma faixa marrom chapada ocupa a base (~13%). Pode ser mesa ou estilo intencional; na dúvida, registro como médio. |
| 5:45 | Q35 `f0035.jpg` | medio | elemento_fora | A placa de capítulo 'EXPEDIENTE 6 / EL BRINDIS' com carimbo 'CLASIFICADO' cobre boa parte da cena e esconde os convivas do centro da mesa. Pode ser estilo intencional de placa de capítulo, mas o carimbo vermelho invade a borda direita da placa. Também há dúvida se a placa pertence à cena ou se está duplicada com o rótulo. |
| 6:25 | Q39 `f0039.jpg` | medio | texto_inventado | Duas placas de estrada em branco à direita (uma grande, cortada pela borda, e uma pequena). Estão sem texto, mas parecem placas vazias da IA; talvez seja preciso rótulo ou remoção. |
| 6:25 | Q39 `f0039.jpg` | medio | anacronismo | Os carros pretos com giroflex azul e sirenes parecem modelos de época incerta. Não se sabe se combinam com a época da narrativa. Dúvida entre estilo e anacronismo. |
| 6:35 | Q40 `f0040.jpg` | alto | anacronismo | As picapes verde-oliva são modelos dos anos 80, estilo Chevrolet C/K. Os homens usam coletes táticos. Se a cena for dos anos 50–70 ou da Itália, é anacronismo claro; confirmar com a época do roteiro. |
| 6:45 | Q41 `f0041.jpg` | medio | anacronismo | Legenda diz Colômbia, 2013, mas a banca de jornal tem vendedor de boina e casaco de época antiga. Revistas e jornais estão em branco. Dúvida entre estilo e anacronismo. |
| 7:35 | Q46 `f0046.jpg` | alto | anacronismo | Legenda diz São Paulo, 2014, mas a sala tem oficiais de uniforme e terno de meados do século XX. Há uma lousa com mapa do Brasil. O mapa tem fotos em branco e o litoral parece com formato duvidoso. |
| 7:35 | Q46 `f0046.jpg` | medio | texto_encavalado | Duas placas de texto na tela ao mesmo tempo: 'Lugar y fecha São Paulo, 2014' no topo e 'Monte Pollino' embaixo. Ficam em cantos opostos e não se tocam, mas competem pela atenção. |
| 7:45 | Q47 `f0047.jpg` | alto | elemento_fora | Placa de texto (legenda de lugar) no canto inferior esquerdo aparece como caixa bege vazia, sem nenhum texto. Parece placeholder ou texto não renderizado. |
| 7:45 | Q47 `f0047.jpg` | medio | anacronismo | Caminhões de estilo anos 40/50 em frente a um galpão industrial moderno. Se a cena for contemporânea, há dúvida de época; pode ser estilo intencional. |
| 7:55 | Q48 `f0048.jpg` | medio | anacronismo | Refeitório com roupas e penteados dos anos 50, sem contexto de época visível. Placas de cardápio acima do balcão ficam em branco. Dúvida se é estilo intencional. |
| 9:05 | Q55 `f0055.jpg` | medio | anacronismo | O carro compacto de hatchback (estilo anos 80/90) ao fundo e a jaqueta/penteado podem destoar da época do trecho. Se a cena for anterior aos anos 80, é anacronismo; se não, ignorar. |
| 9:45 | Q59 `f0059.jpg` | medio | anacronismo | Viatura preta com giroflex vermelho e prédios modernos de Copacabana. A época do trecho não está clara, então o carro antigo pode destoar do ano 2019 mostrado em Q60. Verificar se é flashback ou erro de época. |
| 10:05 | Q61 `f0061.jpg` | alto | texto_cortado | A placa de legenda no canto inferior esquerdo mostra só "PATR", palavra truncada. Se não for animação de digitação, o texto está incompleto. Também não deu para ver se há sobreposição com a cadeira. Conferir o frame final da placa. |
| 11:45 | Q71 `f0071.jpg` | medio | fundo/faixa | O sinal automático acusou faixas uniformes nas bordas esquerda (14%) e direita (30%), mas é o oceano liso azul-ardósia ao redor do mapa, que faz parte da cena. Na dúvida entre estilo e defeito, confira se o mar não tem emenda ou degradê estranho. O mapa da América do Sul também corta o topo (América Central) e a ponta sul do Chile, o que pode ser enquadramento aceitável. |
| 12:35 | Q76 `f0076.jpg` | medio | fundo/faixa | O sinal automático acusa faixa uniforme escura (RGB 29,38,40) na borda direita, cerca de 4% do quadro. Visualmente parece a moldura da porta escura da própria cena, então pode ser falso positivo. Confirmar se não é faixa chapada de moldura ou letterbox. |
| 12:35 | Q76 `f0076.jpg` | medio | elemento_fora | A placa de capítulo cobre quase todo o centro da cena e o carimbo 'CLASIFICADO' invade a cabeça dos personagens ao fundo. A sobreposição é intencional como cartela, mas o carimbo vermelho tapa parte da silhueta e perde legibilidade. Há dúvida entre estilo e defeito. |

22 item(ns) de severidade baixa só no PREQA-visual.json (use --incluir-baixo para listar).

## Sinais automáticos (PIL, sem IA)

- Q01 (0:05): faixa uniforme na borda topo: 5% do quadro, cor RGB(44,59,69)
- Q19 (3:05): faixa uniforme na borda topo: 22% do quadro, cor RGB(60,77,84)
- Q19 (3:05): faixa uniforme na borda base: 3% do quadro, cor RGB(44,56,60)
- Q20 (3:15): faixa uniforme na borda topo: 6% do quadro, cor RGB(61,83,93)
- Q25 (4:05): faixa uniforme na borda topo: 9% do quadro, cor RGB(66,80,86)
- Q27 (4:25): faixa uniforme na borda topo: 21% do quadro, cor RGB(18,18,14)
- Q27 (4:25): faixa uniforme na borda base: 13% do quadro, cor RGB(13,14,11)
- Q27 (4:25): faixa uniforme na borda esquerda: 19% do quadro, cor RGB(13,14,11)
- Q27 (4:25): faixa uniforme na borda direita: 19% do quadro, cor RGB(13,14,11)
- Q28 (4:35): faixa uniforme na borda base: 13% do quadro, cor RGB(42,33,23)
- Q28 (4:35): faixa uniforme na borda esquerda: 3% do quadro, cor RGB(26,32,36)
- Q28 (4:35): faixa uniforme na borda direita: 33% do quadro, cor RGB(26,32,36)
- Q56 (9:15): faixa uniforme na borda topo: 7% do quadro, cor RGB(60,80,89)
- Q64 (10:35): faixa uniforme na borda topo: 33% do quadro, cor RGB(46,60,67)
- Q71 (11:45): faixa uniforme na borda esquerda: 14% do quadro, cor RGB(46,66,78)
- Q71 (11:45): faixa uniforme na borda direita: 30% do quadro, cor RGB(46,65,78)
- Q76 (12:35): faixa uniforme na borda direita: 4% do quadro, cor RGB(29,38,40)

## Quadros

Q01=0:05, Q02=0:15, Q03=0:25, Q04=0:35, Q05=0:45, Q06=0:55, Q07=1:05, Q08=1:15, Q09=1:25, Q10=1:35, Q11=1:45, Q12=1:55, Q13=2:05, Q14=2:15, Q15=2:25, Q16=2:35, Q17=2:45, Q18=2:55, Q19=3:05, Q20=3:15, Q21=3:25, Q22=3:35, Q23=3:45, Q24=3:55, Q25=4:05, Q26=4:15, Q27=4:25, Q28=4:35, Q29=4:45, Q30=4:55, Q31=5:05, Q32=5:15, Q33=5:25, Q34=5:35, Q35=5:45, Q36=5:55, Q37=6:05, Q38=6:15, Q39=6:25, Q40=6:35, Q41=6:45, Q42=6:55, Q43=7:05, Q44=7:15, Q45=7:25, Q46=7:35, Q47=7:45, Q48=7:55, Q49=8:05, Q50=8:15, Q51=8:25, Q52=8:35, Q53=8:45, Q54=8:55, Q55=9:05, Q56=9:15, Q57=9:25, Q58=9:35, Q59=9:45, Q60=9:55, Q61=10:05, Q62=10:15, Q63=10:25, Q64=10:35, Q65=10:45, Q66=10:55, Q67=11:05, Q68=11:15, Q69=11:25, Q70=11:35, Q71=11:45, Q72=11:55, Q73=12:05, Q74=12:15, Q75=12:25, Q76=12:35, Q77=12:45, Q78=12:55, Q79=13:05, Q80=13:15
