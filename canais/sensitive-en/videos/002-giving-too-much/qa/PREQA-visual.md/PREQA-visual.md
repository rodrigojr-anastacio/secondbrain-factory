# Pré-QA visual automático

- Alvo: `canais/sensitive-en/videos/002-giving-too-much/out/video.mp4` · 51 quadros (1 a cada 25 s) · modelo `claude-sonnet-5-5` · custo US$ 0.170 · `tools/preqa_visual.py`
- Resultado: **sem bloqueante** · bloqueante 0 · alto 1 · médio 11 · baixo 13
- Confira cada item no quadro (o modelo erra para os dois lados): falso positivo → anote e siga; defeito real → corrija e refaça os stills do trecho.

| Tempo | Quadro | Severidade | Categoria | Problema |
|---|---|---|---|---|
| 1:28 | Q04 `f0004.jpg` | medio | fundo/faixa | Os sinais automáticos acusam faixas uniformes nas bordas (topo 4%, base 8%, esquerda 6%). Visualmente parecem vinheta e desfoque do close de livros, sem faixa chapada clara. Na dúvida entre estilo e defeito, vale conferir as bordas no render. O quadro também está em sépia, fora da paleta de ilustração do canal, e pode ser plano real intencional. |
| 2:42 | Q07 `f0007.jpg` | medio | outro | A cena é uma dupla exposição: a Mira com o celular sobreposta a uma geladeira e a um escritório, com transparência pesada. Se for crossfade de transição, não é defeito. Se ficar parada, fica confusa e suja. Há um bilhete com coração e xícara desenhados, mas sem texto inventado. |
| 5:38 | Q14 `f0014.jpg` | medio | texto_inventado | O caderno aberto tem linhas de caligrafia cursiva ilegível, escrita falsa pela IA, na página esquerda e no topo da página direita. Está bem visível, mas é textura de escrita e não um letreiro legível. Em caso de dúvida entre estilo e defeito, fica como médio. |
| 9:48 | Q24 `f0024.jpg` | medio | outro | Provável plano real (foto/vídeo de stock), dessaturado e com tom sépia, usado como 'plano real' do canal. Dúvida entre estilo e defeito: a bíblia prevê planos reais, mas a pessoa e a sala (sofá cinza, estante dourada) destoam do universo ilustrado de Mira. |
| 11:02 | Q27 `f0027.jpg` | medio | fundo/faixa | O sinal automático acusa faixa escura uniforme RGB(19,19,18) na borda inferior (~6%). Visualmente é a prateleira de madeira escura e a base da cena, então provavelmente é parte da imagem. Dúvida: confirmar que não é margem preta de IA. |
| 12:42 | Q31 `f0031.jpg` | medio | legenda | A legenda 'you feel the care,' está com contraste muito baixo, em cinza claro sobre o tampo da mesa esverdeado e escuro, e fica quase ilegível. Isso difere das outras legendas. |
| 13:58 | Q34 `f0034.jpg` | medio | outro | A personagem central está em tons de cinza dessaturados, e o cardigã não aparece em mostarda. Pode ser um efeito intencional de isolamento, mas contraria a regra do design system de que o cardigã é sempre ocre #C9962E. Confirmar se foi proposital. |
| 16:02 | Q39 `f0039.jpg` | alto | legenda | A legenda no rodapé está quase ilegível: texto fraco e transparente sobre as pernas e o caminho da personagem, na altura de y≈645. Parece uma legenda em fade ou borrada, sem contraste com o fundo claro de névoa. |
| 16:52 | Q41 `f0041.jpg` | medio | outro | A Mira está com calça larga marrom-acinzentada, bolsa e corda, o que é plausível, mas a cena é de resgate em um lago com um barco de remo e um homem barbado de roupa musgo. Não é um defeito claro, só uma dúvida de estilo: o cenário é mais 'aventura' que o tom do canal. |
| 18:58 | Q46 `f0046.jpg` | medio | legenda | A legenda 'back to you."' fica por cima da borda da tigela e da colher, na parte de baixo do quadro. A leitura fica prejudicada pelo fundo claro da tigela e a aspa final encosta na tigela. |
| 19:48 | Q48 `f0048.jpg` | medio | texto_inventado | As páginas do caderno aberto têm linhas de escrita cursiva falsa e ilegível, que a IA inventou. É bem visível na página esquerda, com texto repetido tipo 'Gardalaberon'. O ideal é deixar as linhas sem escrita ou borradas. |
| 20:12 | Q49 `f0049.jpg` | medio | outro | Quadro é uma foto/vídeo realista de mulher de preto com fones, fora do estilo ilustrado D2 da bíblia (traço fino, Mira de cardigã mostarda). Pode ser plano real intencional, mas a personagem e a paleta sépia dessaturada fogem do padrão; confirmar se é plano real previsto. |

13 item(ns) de severidade baixa só no PREQA-visual.json (use --incluir-baixo para listar).

## Sinais automáticos (PIL, sem IA)

- Q04 (1:28): faixa uniforme na borda topo: 4% do quadro, cor RGB(88,81,67)
- Q04 (1:28): faixa uniforme na borda base: 8% do quadro, cor RGB(46,42,35)
- Q04 (1:28): faixa uniforme na borda esquerda: 6% do quadro, cor RGB(94,87,71)
- Q24 (9:48): faixa uniforme na borda base: 4% do quadro, cor RGB(22,24,22)
- Q24 (9:48): faixa uniforme na borda esquerda: 6% do quadro, cor RGB(53,50,44)
- Q27 (11:02): faixa uniforme na borda base: 6% do quadro, cor RGB(19,19,18)
- Q30 (12:18): faixa uniforme na borda topo: 32% do quadro, cor RGB(20,27,37)
- Q30 (12:18): faixa uniforme na borda base: 22% do quadro, cor RGB(12,18,24)
- Q30 (12:18): faixa uniforme na borda esquerda: 33% do quadro, cor RGB(20,28,37)
- Q30 (12:18): faixa uniforme na borda direita: 33% do quadro, cor RGB(19,26,34)
- Q49 (20:12): faixa uniforme na borda topo: 13% do quadro, cor RGB(107,101,83)
- Q49 (20:12): faixa uniforme na borda base: 5% do quadro, cor RGB(35,37,34)
- Q49 (20:12): faixa uniforme na borda direita: 12% do quadro, cor RGB(95,89,74)

## Quadros

Q01=0:12, Q02=0:38, Q03=1:02, Q04=1:28, Q05=1:52, Q06=2:18, Q07=2:42, Q08=3:08, Q09=3:32, Q10=3:58, Q11=4:22, Q12=4:48, Q13=5:12, Q14=5:38, Q15=6:02, Q16=6:28, Q17=6:52, Q18=7:18, Q19=7:42, Q20=8:08, Q21=8:32, Q22=8:58, Q23=9:22, Q24=9:48, Q25=10:12, Q26=10:38, Q27=11:02, Q28=11:28, Q29=11:52, Q30=12:18, Q31=12:42, Q32=13:08, Q33=13:32, Q34=13:58, Q35=14:22, Q36=14:48, Q37=15:12, Q38=15:38, Q39=16:02, Q40=16:28, Q41=16:52, Q42=17:18, Q43=17:42, Q44=18:08, Q45=18:32, Q46=18:58, Q47=19:22, Q48=19:48, Q49=20:12, Q50=20:38, Q51=21:02
