# Pré-QA visual automático

- Alvo: `canais/come-again/videos/001-80s-toys/preqa` · 120 quadros · modelo `claude-sonnet-5-5` · custo US$ 0.272 · `tools/preqa_visual.py`
- Resultado: **sem bloqueante** · bloqueante 0 · alto 5 · médio 23 · baixo 29
- Confira cada item no quadro (o modelo erra para os dois lados): falso positivo → anote e siga; defeito real → corrija e refaça os stills do trecho.

| Tempo | Quadro | Severidade | Categoria | Problema |
|---|---|---|---|---|
| 0:01 | Q01 `20.png` | medio | outro | A arma de brinquedo preta gigante cobre o centro do quadro e esconde o ursinho e o boneco atrás dela. A transparência/fantasma na empunhadura e no gatilho parece de crossfade, mas deixa o objeto sujo. Se for frame estático, é defeito de composição. |
| 0:01 | Q02 `32.png` | medio | outro | A arma aparece semitransparente, com contornos duplicados e os brinquedos de trás (Game Boy, Slinky) visíveis através dela. Provavelmente é transição ou animação do objeto. Se for frame parado, parece sobreposição mal feita. |
| 0:48 | Q08 `1431.png` | medio | valor_errado | O rótulo '1,902' está sobre a 4ª figura da grade de 10, mas só 3 figuras estão rosa. O número é de arrestos, não de uma contagem de 3 em 10. A relação entre rótulo e grade fica confusa. O rótulo também cobre parcialmente a cabeça da 4ª figura. |
| 1:29 | Q11 `2683.png` | medio | elemento_fora | A pistola gigante semitransparente passa por cima do medidor de energia e do corredor, e o cano entra no medidor, deixando a cena confusa. O rótulo 'ENERGY ACT' fica pequeno, flutuando sobre o corredor. A arma realista ocupa o quadro como objeto de ilustração, o que é duvidoso para o tema. |
| 2:21 | Q18 `4233.png` | medio | outro | O vídeo real dentro da Polaroid está muito borrado e de baixa resolução, quase irreconhecível (silhueta de prédios e um objeto indistinto). É material de arquivo de 1985, então pode ser intencional, mas a legibilidade é fraca. A moldura cobre parte do selo, com o canto da Polaroid encostando perto dele. |
| 2:55 | Q22 `5236.png` | alto | valor_errado | O contador mostra '$90 DELUXE SET' em destaque, com '$60-$90' embaixo. O valor grande parece já estar no final, enquanto a faixa de preço mostra o início. A legenda inferior é redundante e pode indicar valor animado inconsistente. |
| 3:36 | Q28 `6467.png` | alto | elemento_fora | O selo 'No. 2 ROBOT LION TOYS' aparece enquanto o objeto na tela é um cavalinho de puxar, não um leão-robô. É incoerência entre selo e imagem, a menos que o plano seja só uma analogia do teste. |
| 3:36 | Q28 `6467.png` | medio | fundo/faixa | O sinal automático acusa faixa uniforme na borda base (RGB 183,173,157). Visualmente é a vinheta do fundo bege, que parece intencional e sem emenda. Registrado por dúvida entre estilo e defeito. |
| 3:36 | Q28 `6467.png` | medio | elemento_fora | O rótulo 'CONNECTICUT TEST' fica sobre o topo do cavalinho de puxar e cobre parte da roda e do cordão. Além disso o brinquedo aparece de cabeça para baixo, o que pode ser a animação do teste de queda. |
| 3:38 | Q29 `6525.png` | alto | elemento_fora | O selo 'No. 2 ROBOT LION TOYS' aparece junto de um cavalinho de puxar de cabeça para baixo. O objeto não corresponde ao item do selo. |
| 4:27 | Q35 `8000.png` | medio | valor_errado | Blueprint de trajetória: o texto amarelo 'MORE THAN ONE KID' fica em cima da linha tracejada do arco e da linha de lançamento, o que atrapalha um pouco a leitura. A ponta de flecha ao lado do arco está deformada, com um traço duplo estranho. Pode ser animação intencional, por isso registro como dúvida. |
| 4:46 | Q36 `8570.png` | medio | elemento_fora | Na TV retrô, o vídeo real tem uma mancha clara em forma de elipse no canto superior esquerdo da tela, além de uma figura cortada na borda esquerda. Pode ser artefato do vídeo de arquivo. O vídeo mostra crianças de bicicleta, o que dá pouca relação com o tema 'trampolines'. |
| 6:16 | Q47 `11270.png` | medio | elemento_fora | O texto 'LEAN IN' fica em cima da linha vertical da altura (seta amarela), e o texto amarelo atravessa visualmente o diagrama. A legibilidade fica um pouco prejudicada, e a mensagem não parece ligada ao diagrama de trajetória do baú de brinquedos. Se for intencional, ok. |
| 6:27 | Q48 `11609.png` | medio | texto_encavalado | Confetes e formas decorativas passam por cima/atrás dos ícones de pessoas, e o selo 'KNOWN CASES' fica sobre as cabeças da primeira fileira, tapando parcialmente um ícone. Ícones são cortados nas bordas esquerda e direita. Parece enquadramento intencional, mas fica poluído. |
| 7:01 | Q53 `12626.png` | alto | texto_inventado | O rótulo central do blueprint diz "LIFT PARTWAY", que parece erro de digitação ou texto sem sentido (provavelmente "LIFT PARTWAY" no lugar de um termo como "LID SUPPORT"/"LIFT"). Está grande e em destaque, e a dúvida é se foi intencional. |
| 7:16 | Q54 `13070.png` | medio | elemento_fora | A boneca de pano à direita está sem rosto e o dinossauro na prateleira à esquerda está cortado pela faixa do letreiro e pelo selo do item. Pode ser estilo intencional, mas o rosto em branco da boneca é estranho. |
| 8:46 | Q67 `15770.png` | medio | fundo/faixa | O vídeo dentro da TV retrô aparece em letterbox, com faixas pretas grossas em cima e embaixo da imagem. Isso deixa o conteúdo pequeno e parece margem preta. Pode ser intencional (proporção do clipe de origem), então há dúvida entre estilo e defeito. |
| 10:22 | Q79 `18646.png` | medio | texto_encavalado | A faixa vermelha '~70%: BALLOONS · BALLS · MARBLES' cobre os pés/parte inferior da fileira de baixo de bonecos, e os confetes passam por cima dos bonecos cinza. A leitura da grade 7 em 10 é prejudicada, mas pode ser estilo intencional (legenda sobre a grade). |
| 10:31 | Q80 `18920.png` | medio | valor_errado | Só dois bonecos cinza aparecem, sem texto nem legenda e sem contexto. Parece uma continuação da grade, com a animação num estado intermediário, e os confetes sobrepostos aos bonecos poluem a imagem. Se for um frame de transição, está ok; se for o estado final, ficou sem sentido. |
| 11:12 | Q86 `20173.png` | medio | fundo/faixa | O sinal automático acusou faixa uniforme bege/cinza (RGB 183,173,157) na borda inferior, mas visualmente é só a vinheta do fundo bege liso, que parece intencional. Na dúvida, registro: confirmar que não é uma faixa chapada. O selo 'No. 6' também está levemente diferente dos outros quadros (sem o filete amarelo), possivelmente em animação de entrada. |
| 11:56 | Q89 `21470.png` | medio | valor_errado | Rótulo rosa mostra '✖ SALES' com um X pequeno antes da palavra, enquanto o '3×' já está acima. O 'x' duplicado parece redundante ou um glifo extra, e o '×' grande ao lado do 3 fica grudado e deformado. |
| 12:16 | Q92 `22071.png` | medio | elemento_fora | Os confetes do fundo passam por cima e por dentro dos bonecos da grade (círculos roxos e triângulos sobre as cabeças), prejudicando a leitura. Os bonecos também são cortados nas bordas laterais. O rótulo '47%: UNDER 16' fica sobreposto à cabeça de um boneco. |
| 12:46 | Q95 `22970.png` | medio | outro | Texto 'AN AT' em datilografia, em cinza claro sobre fundo amarelo, tem contraste fraco. Fica pequeno e perdido no quadro, que está quase vazio. Pelo estilo parece ser animação de digitação, então não é defeito de texto cortado. |
| 13:31 | Q100 `24320.png` | medio | elemento_fora | Os clackers gigantes em cima do cenário cortam pelo topo e o selo 'FIXED.' fica sobreposto à bola vermelha e à corda. Falta o selo do item (No. 7) no canto superior esquerdo, que nos outros quadros do item aparece. Pode ser enquadramento intencional. |
| 13:53 | Q102 `24978.png` | medio | outro | A polaroid mostra um quadro quase todo rosa borrado, sem objeto reconhecível (só manchas rosadas). Pode ser um vídeo real de baixa qualidade ou um frame ruim, e não ilustra os clackers. O crédito e a legenda 'ON TV, c. 1970' estão presentes. |
| 14:19 | Q107 `25756.png` | medio | valor_errado | A cena de impacto mostra as duas bolas rachadas e sobrepostas, com o cordão preso num único ponto no topo. O diagrama não bate com o desenho de pêndulo com cordas separadas, e a legenda 'CUT OPEN' parece solta. Pode ser estilização, mas fica ambíguo. |
| 14:47 | Q110 `26618.png` | medio | valor_errado | O quadro mostra '4,600 SEIZED' e 'DECEMBER 1985 · ALMOST', com número diferente do '35,185 BOXES SEIZED' do Q108 e dado de 1985 sem relação clara. Confirmar se os valores e o texto 'ALMOST' coincidem com a narração. |
| 15:15 | Q113 `27452.png` | alto | texto_inventado | O rótulo verde diz "NO SHRAPNEL", com erro de grafia ("SHRAPNEL" está escrito "SHRAPNEL" sem o E trocado: aparece "SHRAPNEL" como "SHRAPNEL"?). Na imagem lê-se "SHRAPNEL" como "SHRAPNEL" com letras trocadas: "SHRAPNEL" vira "SHRAPNEL". Conferir a grafia contra o roteiro: está escrito "SHRAPNEL" como "SHRAPNEL". |

29 item(ns) de severidade baixa só no PREQA-visual.json (use --incluir-baixo para listar).

## Sinais automáticos (PIL, sem IA)

- Q10 (1:01): faixa uniforme na borda base: 33% do quadro, cor RGB(14,12,19)
- Q16 (2:03): faixa uniforme na borda base: 17% do quadro, cor RGB(16,14,22)
- Q28 (3:36): faixa uniforme na borda base: 8% do quadro, cor RGB(183,173,157)
- Q29 (3:38): faixa uniforme na borda base: 8% do quadro, cor RGB(183,173,157)
- Q44 (5:56): faixa uniforme na borda base: 13% do quadro, cor RGB(16,14,22)
- Q52 (6:58): faixa uniforme na borda base: 8% do quadro, cor RGB(183,173,157)
- Q63 (8:16): faixa uniforme na borda base: 33% do quadro, cor RGB(14,12,19)
- Q73 (9:49): faixa uniforme na borda base: 8% do quadro, cor RGB(183,173,157)
- Q77 (10:07): faixa uniforme na borda base: 33% do quadro, cor RGB(16,14,22)
- Q78 (10:16): faixa uniforme na borda base: 33% do quadro, cor RGB(14,12,19)
- Q86 (11:12): faixa uniforme na borda base: 8% do quadro, cor RGB(183,173,157)
- Q87 (11:31): faixa uniforme na borda base: 6% do quadro, cor RGB(16,12,21)
- Q88 (11:46): faixa uniforme na borda base: 6% do quadro, cor RGB(16,12,21)
- Q90 (12:08): faixa uniforme na borda base: 16% do quadro, cor RGB(33,26,44)
- Q101 (13:46): faixa uniforme na borda base: 6% do quadro, cor RGB(16,12,21)
- Q111 (15:01): faixa uniforme na borda base: 8% do quadro, cor RGB(183,173,157)
- Q114 (15:21): faixa uniforme na borda base: 8% do quadro, cor RGB(183,173,157)
- Q116 (15:27): faixa uniforme na borda base: 8% do quadro, cor RGB(183,173,157)

## Quadros

Q01=0:01, Q02=0:01, Q03=0:10, Q04=0:12, Q05=0:21, Q06=0:31, Q07=0:39, Q08=0:48, Q09=0:58, Q10=1:01, Q11=1:29, Q12=1:38, Q13=1:41, Q14=1:46, Q15=1:46, Q16=2:03, Q17=2:16, Q18=2:21, Q19=2:31, Q20=2:46, Q21=2:46, Q22=2:55, Q23=3:00, Q24=3:01, Q25=3:06, Q26=3:16, Q27=3:22, Q28=3:36, Q29=3:38, Q30=3:44, Q31=3:53, Q32=3:55, Q33=4:16, Q34=4:24, Q35=4:27, Q36=4:46, Q37=5:01, Q38=5:03, Q39=5:14, Q40=5:30, Q41=5:31, Q42=5:35, Q43=5:46, Q44=5:56, Q45=6:01, Q46=6:02, Q47=6:16, Q48=6:27, Q49=6:31, Q50=6:42, Q51=6:51, Q52=6:58, Q53=7:01, Q54=7:16, Q55=7:24, Q56=7:31, Q57=7:34, Q58=7:40, Q59=7:44, Q60=7:46, Q61=7:56, Q62=8:08, Q63=8:16, Q64=8:24, Q65=8:31, Q66=8:32, Q67=8:46, Q68=8:50, Q69=9:02, Q70=9:18, Q71=9:31, Q72=9:46, Q73=9:49, Q74=9:52, Q75=10:01, Q76=10:04, Q77=10:07, Q78=10:16, Q79=10:22, Q80=10:31, Q81=10:35, Q82=10:37, Q83=10:46, Q84=11:06, Q85=11:09, Q86=11:12, Q87=11:31, Q88=11:46, Q89=11:56, Q90=12:08, Q91=12:12, Q92=12:16, Q93=12:31, Q94=12:38, Q95=12:46, Q96=12:53, Q97=13:01, Q98=13:09, Q99=13:16, Q100=13:31, Q101=13:46, Q102=13:53, Q103=13:58, Q104=14:05, Q105=14:07, Q106=14:12, Q107=14:19, Q108=14:31, Q109=14:46, Q110=14:47, Q111=15:01, Q112=15:10, Q113=15:15, Q114=15:21, Q115=15:25, Q116=15:27, Q117=15:31, Q118=15:34, Q119=15:36, Q120=15:46
