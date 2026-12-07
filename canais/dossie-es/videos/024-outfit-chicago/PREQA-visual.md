# Pré-QA visual automático

- Alvo: `canais/dossie-es/videos/024-outfit-chicago/preqa` · 105 quadros · modelo `claude-sonnet-5-5` · custo US$ 0.254 · `tools/preqa_visual.py`
- Resultado: **sem bloqueante** · bloqueante 0 · alto 5 · médio 22 · baixo 37
- Confira cada item no quadro (o modelo erra para os dois lados): falso positivo → anote e siga; defeito real → corrija e refaça os stills do trecho.

| Tempo | Quadro | Severidade | Categoria | Problema |
|---|---|---|---|---|
| 0:34 | Q06 `1030.png` | medio | elemento_fora | A placa de capítulo 'EXPEDIENTE 1 / EL FUNERAL' cobre o rosto do segundo homem em primeiro plano (só o terno aparece, sem cabeça). Pode ser enquadramento, mas parece um corte estranho. Também há uma placa vazia cortada na borda esquerda. |
| 1:40 | Q14 `3015.png` | medio | anacronismo | Figurantes de fantasia (gladiador romano, mosqueteiro com pluma, dama de época, soldado de uniforme) andam pelo estúdio. Faz sentido num set de cinema dos anos 30, mas o uniforme do soldado e o elmo romano podem ser lidos como anacronismo. Registro por dúvida entre estilo e defeito. |
| 3:49 | Q28 `6869.png` | medio | elemento_fora | A placa de capítulo 'EL CAPITÁN' cobre boa parte da cena de fundo (sala de audiência), escondendo juízes e câmera. O selo 'CLASIFICADO' invade a borda superior da placa e se sobrepõe ao fundo. Pode ser estilo intencional de placa de capítulo, mas vale checar a composição. |
| 3:50 | Q29 `6915.png` | medio | elemento_fora | A placa 'EL CAPITÁN' e o selo 'CLASIFICADO' cobrem os rostos dos juízes no fundo. O selo vermelho sobrepõe um dos juízes, e as cabeças ficam cortadas pela placa. Provável crossfade/zoom da Q28, mas a sobreposição prejudica a composição. |
| 4:00 | Q30 `7215.png` | alto | anacronismo | Bandeira dos EUA no canto superior direito com listras vermelhas e brancas, cortada pela borda. Parece correta, mas a bandeira é um item do checklist. Confirmar que não aparece com estrelas erradas ou outro erro, pois a parte visível não mostra o campo azul. |
| 4:50 | Q35 `8715.png` | medio | elemento_fora | As capas de revista (Expedientes Secretos #2, #1, #3) ficam sobre fundo escuro com vinheta e deixam grandes margens vazias. Os sinais de faixa nas bordas parecem vir dessa vinheta intencional, mas vale confirmar que não é bloco chapado. A capa #2 também é cortada pela capa #1 (sobreposição normal). |
| 4:53 | Q36 `8800.png` | medio | elemento_fora | O carimbo 'CLASIFICADO' cobre trechos das capas #2 e #3 e fica cortado/sobreposto ao título 'EXPEDIENTES SECRETOS' e às ilustrações. Provavelmente é intencional, mas a sobreposição prejudica a leitura de #2 e #3. A faixa escura nas bordas é vinheta. |
| 5:00 | Q37 `9000.png` | medio | fundo/faixa | Há uma faixa marrom chapada na base, como uma mesa ou prateleira, ocupando cerca de 13% do quadro, e o lado direito é um grande vazio azul-ardósia. Pode ser cenário intencional de parede com mesa, mas a faixa é chapada e dura. Na dúvida entre estilo e defeito. |
| 5:00 | Q38 `9015.png` | medio | fundo/faixa | Mesma composição do Q37: faixa marrom chapada na base e metade direita vazia. Duvida entre estilo e defeito. |
| 5:05 | Q39 `9150.png` | medio | elemento_fora | A placa 'ENLACE EN LA DESCRIPCIÓN · COMENTARIO FIJADO' cobre o pôster e o segundo cartaz, e as setas vermelhas descem sobre o laptop. A sobreposição é pesada, mas o texto principal fica legível. O pôster à esquerda é cortado na borda superior. |
| 5:07 | Q40 `9200.png` | medio | texto_encavalado | A placa 'EXPEDIENTE 5 / EL MERCEDES' e o carimbo 'CLASIFICADO' cobrem a cabeça e o ombro do personagem. O carimbo invade a aba da pasta, mas ambos os textos continuam legíveis. Provavelmente é estilo de placa de capítulo. |
| 5:10 | Q42 `9315.png` | medio | anacronismo | O carro é um Mercedes 300 SL de portas asa de gaivota, compatível com Chicago em 1960. A dúvida é a estética: o canto superior esquerdo tem uma etiqueta 'LUGAR Y FECHA' sobre o galho da árvore, que é o estilo do canal. Nenhum defeito claro. |
| 6:11 | Q49 `11138.png` | medio | texto_encavalado | O carimbo vermelho "CLASIFICADO" fica em ângulo, sobreposto à borda superior direita da placa de capítulo e cortado pela moldura da placa. Parece intencional como carimbo, mas a leitura fica um pouco apertada. Há dúvida entre estilo e defeito. |
| 6:30 | Q51 `11715.png` | alto | legenda | A plaquinha de nome no canto inferior esquerdo mostra só "SAN", sem o nome completo. Se não for animação de digitação, é nome truncado. Ela também cobre parte do braço e da poltrona. |
| 7:23 | Q57 `13293.png` | medio | texto_encavalado | O carimbo vermelho 'CLASIFICADO' está sobreposto ao canto superior direito da placa e cobre parte do rosto de um personagem ao fundo. Provavelmente é intencional como carimbo, mas a leitura do conjunto fica um pouco apertada. |
| 8:30 | Q64 `15315.png` | medio | texto_encavalado | No botão 'SUSCRÍBETE' no canto superior direito, o texto encosta na borda direita do botão vermelho, quase cortado. O rótulo 'DOSSIER EN MINUTOS' logo abaixo é minúsculo, fica sobre o fundo e tem legibilidade fraca. |
| 9:50 | Q75 `17715.png` | medio | anacronismo | Ao fundo à direita há máquinas caça-níquel e cadeiras de cassino atrás da coletiva de imprensa. Faz sentido se a cena for em Las Vegas. Dúvida: o contexto da cena não está claro, e as máquinas ficam cortadas pela borda. |
| 9:57 | Q76 `17896.png` | medio | elemento_fora | A placa de capítulo ('EXPEDIENTE 9', 'EL TESTIMONIO', carimbo 'CLASIFICADO') cobre boa parte do prédio. Provavelmente é o cartão de capítulo intencional do canal, mas o carimbo vermelho 'CLASIFICADO' invade a borda da placa e a faixa 'EXPEDIENTE 9' fica colada na borda superior. Confirmar se o layout é o aprovado. |
| 11:00 | Q84 `19815.png` | medio | anacronismo | O carro à direita, de linhas quadradas e faróis duplos redondos, parece de fim dos anos 70 ou 80, e o homem usa colarinho aberto de estilo anos 70. Se o trecho é anterior, é anacronismo; o contexto não permite confirmar. |
| 11:40 | Q88 `21015.png` | medio | texto_inventado | As capas dos dois livros têm linhas de texto borradas, simuladas, e um brasão genérico. O texto não é legível, mas lembra rótulo falso da IA; tudo bem se o desfoque for intencional. |
| 12:00 | Q90 `21615.png` | alto | anacronismo | Cena de Chicago com carros de aparência dos anos 80/90 (sedã angular em primeiro plano e outro ao fundo) e trem elevado moderno; se o dossiê é dos anos 70, a época está errada. Dúvida de época, mas o carro parece claramente mais recente. |
| 12:01 | Q91 `21640.png` | alto | anacronismo | Mesmo fundo de Q90: sedã de formas anos 80/90 e trem elevado moderno destoam da época provável do caso. |
| 12:30 | Q94 `22515.png` | alto | anacronismo | Sedã preto no canto inferior esquerdo parece Ford Crown Victoria dos anos 90/2000, com logo oval da Ford visível na grade. Prédio de vidro moderno com luzes de teto de escritório. Anacronismo claro para um dossiê de época. |
| 13:10 | Q98 `23715.png` | medio | anacronismo | Pela janela se vê um arranha-céu parecido com a Willis/Sears Tower. Se a cena for de um julgamento dos anos 50-60 ou do Outfit antigo, é anacronismo. Não dá para confirmar a época pelo quadro. |
| 13:20 | Q100 `24015.png` | medio | texto_inventado | Caderno aberto com cabeçalhos e colunas em caligrafia ilegível, com pseudo-texto e números borrados ("R 30") escritos pela IA. Está desfocado e é só ambientação, mas lembra texto falso; confirmar se o desfoque é intencional. |
| 14:00 | Q104 `25215.png` | medio | anacronismo | Skyline de Chicago com a Willis Tower à esquerda e o John Hancock à direita, construídos nos anos 70. Só é problema se a cena for de uma época anterior. O sinal automático de faixa na base (8%) é a água lisa do lago, que faz parte da cena, e não um defeito. |
| 14:01 | Q105 `25226.png` | medio | fundo/faixa | O sinal automático acusa faixa uniforme de cor RGB(34,47,56) na borda inferior (~8%). No quadro, a base é água azul-escura com ondulações em tinta, que parece parte da cena (lago diante do skyline), sem emenda ou borda reta visível. Em dúvida entre estilo e defeito, registro como médio: vale conferir se a parte inferior não ficou chapada ou sem textura. |

37 item(ns) de severidade baixa só no PREQA-visual.json (use --incluir-baixo para listar).

## Sinais automáticos (PIL, sem IA)

- Q20 (2:40): faixa uniforme na borda base: 4% do quadro, cor RGB(31,35,36)
- Q21 (2:40): faixa uniforme na borda base: 4% do quadro, cor RGB(32,35,36)
- Q23 (3:00): faixa uniforme na borda topo: 6% do quadro, cor RGB(69,84,93)
- Q35 (4:50): faixa uniforme na borda topo: 22% do quadro, cor RGB(19,17,15)
- Q35 (4:50): faixa uniforme na borda base: 13% do quadro, cor RGB(14,13,12)
- Q35 (4:50): faixa uniforme na borda esquerda: 19% do quadro, cor RGB(14,13,12)
- Q35 (4:50): faixa uniforme na borda direita: 19% do quadro, cor RGB(14,13,12)
- Q36 (4:53): faixa uniforme na borda topo: 21% do quadro, cor RGB(19,17,15)
- Q36 (4:53): faixa uniforme na borda base: 13% do quadro, cor RGB(14,13,12)
- Q36 (4:53): faixa uniforme na borda esquerda: 19% do quadro, cor RGB(14,13,12)
- Q36 (4:53): faixa uniforme na borda direita: 19% do quadro, cor RGB(14,13,12)
- Q37 (5:00): faixa uniforme na borda base: 13% do quadro, cor RGB(44,32,23)
- Q37 (5:00): faixa uniforme na borda esquerda: 3% do quadro, cor RGB(27,31,37)
- Q37 (5:00): faixa uniforme na borda direita: 33% do quadro, cor RGB(27,31,37)
- Q38 (5:00): faixa uniforme na borda base: 13% do quadro, cor RGB(44,32,23)
- Q38 (5:00): faixa uniforme na borda esquerda: 3% do quadro, cor RGB(27,31,37)
- Q38 (5:00): faixa uniforme na borda direita: 33% do quadro, cor RGB(27,31,38)
- Q39 (5:05): faixa uniforme na borda topo: 4% do quadro, cor RGB(16,19,26)
- Q39 (5:05): faixa uniforme na borda base: 14% do quadro, cor RGB(20,16,15)
- Q39 (5:05): faixa uniforme na borda esquerda: 3% do quadro, cor RGB(13,16,21)
- Q61 (8:00): faixa uniforme na borda base: 7% do quadro, cor RGB(51,59,66)
- Q82 (10:50): faixa uniforme na borda topo: 16% do quadro, cor RGB(54,68,79)
- Q87 (11:30): faixa uniforme na borda base: 8% do quadro, cor RGB(54,63,69)
- Q104 (14:00): faixa uniforme na borda base: 8% do quadro, cor RGB(33,46,55)
- Q105 (14:01): faixa uniforme na borda base: 8% do quadro, cor RGB(34,47,56)

## Quadros

Q01=0:00, Q02=0:01, Q03=0:10, Q04=0:20, Q05=0:30, Q06=0:34, Q07=0:40, Q08=0:50, Q09=1:00, Q10=1:10, Q11=1:20, Q12=1:30, Q13=1:30, Q14=1:40, Q15=1:50, Q16=2:00, Q17=2:10, Q18=2:20, Q19=2:30, Q20=2:40, Q21=2:40, Q22=2:50, Q23=3:00, Q24=3:10, Q25=3:20, Q26=3:30, Q27=3:40, Q28=3:49, Q29=3:50, Q30=4:00, Q31=4:10, Q32=4:20, Q33=4:30, Q34=4:40, Q35=4:50, Q36=4:53, Q37=5:00, Q38=5:00, Q39=5:05, Q40=5:07, Q41=5:07, Q42=5:10, Q43=5:20, Q44=5:30, Q45=5:40, Q46=5:50, Q47=6:00, Q48=6:10, Q49=6:11, Q50=6:20, Q51=6:30, Q52=6:40, Q53=6:50, Q54=7:00, Q55=7:10, Q56=7:20, Q57=7:23, Q58=7:30, Q59=7:40, Q60=7:50, Q61=8:00, Q62=8:10, Q63=8:20, Q64=8:30, Q65=8:34, Q66=8:37, Q67=8:40, Q68=8:40, Q69=8:50, Q70=9:00, Q71=9:10, Q72=9:20, Q73=9:30, Q74=9:40, Q75=9:50, Q76=9:57, Q77=10:00, Q78=10:10, Q79=10:20, Q80=10:30, Q81=10:40, Q82=10:50, Q83=10:55, Q84=11:00, Q85=11:10, Q86=11:20, Q87=11:30, Q88=11:40, Q89=11:50, Q90=12:00, Q91=12:01, Q92=12:10, Q93=12:20, Q94=12:30, Q95=12:40, Q96=12:50, Q97=13:00, Q98=13:10, Q99=13:15, Q100=13:20, Q101=13:30, Q102=13:40, Q103=13:50, Q104=14:00, Q105=14:01
