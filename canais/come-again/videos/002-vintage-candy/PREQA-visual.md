# Pré-QA visual automático

- Alvo: `canais/come-again/videos/002-vintage-candy/preqa` · 102 quadros · modelo `claude-sonnet-5-5` · custo US$ 0.344 · `tools/preqa_visual.py`
- Resultado: **sem bloqueante** · bloqueante 0 · alto 4 · médio 19 · baixo 29
- Confira cada item no quadro (o modelo erra para os dois lados): falso positivo → anote e siga; defeito real → corrija e refaça os stills do trecho.

| Tempo | Quadro | Severidade | Categoria | Problema |
|---|---|---|---|---|
| 0:42 | Q05 `1260.png` | alto | texto_encavalado | O rótulo ciano 'CHEMIST AT WORK' na base da TV fica cortado e coberto pela tarja de crédito 'Source: U.S. Department of Agriculture…'. Só se lê 'CHEMIS' e o resto some atrás do crédito. Os dois elementos se sobrepõem. |
| 0:52 | Q06 `1560.png` | medio | texto_inventado | A ilustração tem muitas etiquetas em branco nos potes, na caixa registradora e no pote grande. Não há letra falsa, então é só um possível espaço para rótulo no código. Se o plano não receber rótulos, as etiquetas vazias ficam estranhas. |
| 1:52 | Q12 `3360.png` | medio | texto_encavalado | A palavra "LEAD." fica parcialmente coberta pela fita de perigo amarela e preta no canto inferior direito, e o doce quebrado encosta no título "NEXT UP ?". A leitura continua possível, mas há dúvida se a sobreposição é intencional. O canto superior esquerdo, que deveria ficar livre para o selo, está vazio nesse quadro, o que provavelmente é intencional. |
| 2:22 | Q15 `4260.png` | medio | texto_cortado | O documento real (FDA Notices of Judgment) corta nas bordas inferior e laterais do quadro, e a tarja de crédito "Source:" cobre as últimas linhas do texto ("Candy Co., a corporation, Charleston"). Provavelmente é enquadramento intencional de DocGrifo, mas o crédito atrapalha a leitura e não há grifo visível. |
| 2:52 | Q18 `5160.png` | medio | texto_cortado | O carimbo 'SEIZED · DEC 19…' sai pela borda direita e fica cortado (provavelmente animação de entrada). Se ficar assim no quadro final, o ano/data não aparece. O texto do documento também é cortado no topo e na base, o que é aceitável. O rótulo 'PENNY PRIZE BOXES' sobrepõe a primeira linha do documento. |
| 4:12 | Q26 `7560.png` | medio | fundo/faixa | Documento de 1907 ocupa só o centro. À esquerda há um bloco escuro chapado (~380 px) e à direita o papel muda para bege liso, com faixa amarela chapada atrás do texto. Parece enquadramento ou fundo mal preenchido. Se não for intencional (documento em DocGrifo com grifo), é defeito. |
| 4:32 | Q28 `8160.png` | medio | outro | O vídeo real na TV mostra um close borrado e pouco legível, em preto e branco (dedos/mãos), sem relação clara com o tema de doce de Halloween. Dúvida entre material de arquivo intencional e cena errada. |
| 5:32 | Q34 `9960.png` | medio | texto_encavalado | O selo "WARNING PRIZE INSIDE?" no canto superior direito do cartão tem o texto apertado e o triângulo de aviso encostado na palavra WARNING. Os anos "1950-1966" quebram com hífen solto no fim da primeira linha. Pode ser estilo, mas a legibilidade é fraca. |
| 6:22 | Q39 `11460.png` | medio | outro | O vídeo real na TV é uma faixa estreita (letterbox) com tarjas pretas grandes em cima e embaixo, e mostra só um close de dedos, difícil de entender. O crédito "Source: Harmon Foundation..." no canto inferior direito está com contraste muito baixo, quase ilegível, e fica por cima da base da TV. |
| 9:02 | Q55 `16260.png` | medio | elemento_fora | Há um cursor/barra rosa solto sobre a cabeça do robô à esquerda, sem texto associado, parecendo um resíduo da animação de digitação. Também há um prédio de capitólio ao fundo, possível lugar real (Nebraska), mas é compatível com o contexto do caso ND/NE. |
| 9:22 | Q57 `16860.png` | alto | texto_encavalado | Na base da TV, a etiqueta azul ('WIR… STORY', parcialmente coberta) fica sobreposta pela tarja de crédito 'Source: Encyclopaedia Britannica Films, 1950'. O texto da etiqueta fica cortado e ilegível. |
| 10:02 | Q61 `18060.png` | medio | fundo/faixa | Foto emoldurada sobre fundo escuro liso, com faixa uniforme na borda inferior (detecção automática, 6%). Parece ser o fundo intencional do componente de foto com moldura, não um defeito. Fica a dúvida se o espaço vazio embaixo e nas laterais é estilo ou margem. O selo 'ILLUSTRATION' está presente. |
| 11:02 | Q67 `19860.png` | alto | elemento_fora | O blueprint 'DROP 01 / DROP TEST / WEIGHT / DROP HEIGHT' não combina com o item Tonka-Flavored Chocolate (toxicidade de cumarina). O rótulo amarelo 'TOXIC PROPERTIES' ainda cobre a área à direita e parece dado vazado de outro elemento sobre um diagrama de teste de queda, mecanismo que não faz sentido para chocolate. |
| 11:12 | Q68 `20160.png` | medio | anacronismo | A ilustração mostra a bandeira dos EUA e o Capitólio ao fundo, com brinquedos em primeiro plano, numa sala de audiência de brinquedos. O tema é chocolate com tonka, então o brinquedo destoa do item. O medalhão dourado atrás da mesa está vazio, sem texto, o que é aceitável. Há dúvida se é estilo ou erro de reaproveitamento de still. |
| 11:22 | Q69 `20460.png` | medio | texto_cortado | A datilografia mostra 'OVETA CU' com o cursor, sem o início legível, e o quadro fica quase todo vazio e escuro. Parece animação de digitação (não é defeito), mas o texto começa em 'OVETA' em vez de uma palavra completa, como se estivesse cortado à esquerda. Pode ser nome 'Oveta Culp' e a primeira letra pode ter sumido. |
| 11:32 | Q70 `20760.png` | medio | elemento_fora | Gaiola de rato/hamster ilustrada no meio de um item de chocolate com tonka. É coerente com testes em animais, mas fica sem rótulo ou crédito 'Illustration' visível, ao contrário de Q68. Verificar se o crédito é exigido. |
| 11:42 | Q71 `21060.png` | alto | elemento_fora | O selo do item diz 'RED-DYED POPCORN', mas o vídeo real é de uma criança, Bianca Baker, do KSNN da NASA. Fica fora de contexto para pipoca com corante vermelho. O rosto de uma criança real aparece em moldura de TV, o que a bíblia visual evita para stills de IA. É vídeo real de domínio público, então é risco editorial e não bloqueante. |
| 12:12 | Q74 `21960.png` | medio | outro | A placa real 'GENE SNYDER U.S. COURTHOUSE AND CUSTOMHOUSE' aparece na TV retrô, e o crédito diz 'U.S. GSA (public domain)'. O conteúdo é pouco relacionado ao tema (pipoca tingida/FDA, 1955), pois mostra um tribunal em Louisville dos anos 2000. Há dúvida se é B-roll intencional. Também há uma mancha clara translúcida no canto superior esquerdo do vídeo, sobre as folhas. |
| 13:02 | Q79 `23460.png` | medio | anacronismo | A ilustração do tribunal traz uma bandeira dos EUA e uma bandeira azul com franja dourada. O estilo é de IA, sem texto inventado. A bandeira azul genérica pode ser lida como bandeira estadual ou federal sem identificação. O texto 'AUGUST' está em animação de digitação, o que não é defeito. |
| 14:32 | Q88 `26160.png` | medio | outro | Texto datilografado 'DATA DO NOT PER' em bege claro sobre fundo amarelo vivo: contraste muito fraco e legibilidade ruim. Os outros quadros de datilografia usam fundo escuro, então pode ser troca de estilo intencional ou erro de fundo. A frase está no meio da animação de digitação, o que não é defeito. |
| 15:12 | Q92 `27360.png` | medio | elemento_fora | A ilustração de IA tem três placas de preço em branco na vitrine (uma na prateleira dos cupcakes e duas na de baixo). Parecem etiquetas vazias, sem texto. Pode ser intencional para receber rótulo no código. Se ficarem assim, ficam parecendo placeholder. |
| 16:02 | Q97 `28860.png` | medio | anacronismo | A bandeira no mastro à esquerda é inventada, com listras vermelhas e brancas e sem o campo de estrelas. Não corresponde a nenhuma bandeira real, e o contexto é uma agência dos EUA (FDA). Pode passar por bandeira errada. Dúvida entre estilo e defeito. |
| 16:32 | Q100 `29760.png` | medio | elemento_fora | Os dois cartões têm o check verde ✓ para 'CANCER IN RATS' e 'LAW: ZERO TOLERANCE'. O check sobre 'câncer em ratos' passa a ideia de algo positivo ou aprovado, o que confunde semanticamente. Confirmar se é intencional (check = fato confirmado). |

29 item(ns) de severidade baixa só no PREQA-visual.json (use --incluir-baixo para listar).

## Sinais automáticos (PIL, sem IA)

- Q01 (0:02): faixa uniforme na borda topo: 25% do quadro, cor RGB(17,15,23)
- Q01 (0:02): faixa uniforme na borda base: 16% do quadro, cor RGB(17,14,23)
- Q01 (0:02): faixa uniforme na borda esquerda: 24% do quadro, cor RGB(17,14,23)
- Q01 (0:02): faixa uniforme na borda direita: 33% do quadro, cor RGB(17,15,23)
- Q17 (2:42): faixa uniforme na borda base: 8% do quadro, cor RGB(183,174,157)
- Q21 (3:22): faixa uniforme na borda base: 33% do quadro, cor RGB(14,12,19)
- Q24 (3:52): faixa uniforme na borda base: 33% do quadro, cor RGB(14,12,19)
- Q29 (4:42): faixa uniforme na borda base: 8% do quadro, cor RGB(183,174,157)
- Q40 (6:32): faixa uniforme na borda base: 33% do quadro, cor RGB(14,12,19)
- Q43 (7:02): faixa uniforme na borda base: 8% do quadro, cor RGB(183,174,157)
- Q54 (8:52): faixa uniforme na borda base: 8% do quadro, cor RGB(183,174,157)
- Q61 (10:02): faixa uniforme na borda base: 6% do quadro, cor RGB(16,12,21)
- Q63 (10:22): faixa uniforme na borda base: 7% do quadro, cor RGB(183,174,157)
- Q69 (11:22): faixa uniforme na borda base: 33% do quadro, cor RGB(14,12,19)
- Q76 (12:32): faixa uniforme na borda base: 33% do quadro, cor RGB(14,12,19)
- Q80 (13:12): faixa uniforme na borda base: 8% do quadro, cor RGB(183,174,157)
- Q81 (13:22): faixa uniforme na borda base: 16% do quadro, cor RGB(17,14,23)
- Q84 (13:52): faixa uniforme na borda base: 33% do quadro, cor RGB(14,12,19)
- Q86 (14:12): faixa uniforme na borda base: 33% do quadro, cor RGB(14,12,19)
- Q94 (15:32): faixa uniforme na borda base: 8% do quadro, cor RGB(183,174,157)

## Quadros

Q01=0:02, Q02=0:12, Q03=0:22, Q04=0:32, Q05=0:42, Q06=0:52, Q07=1:02, Q08=1:12, Q09=1:22, Q10=1:32, Q11=1:42, Q12=1:52, Q13=2:02, Q14=2:12, Q15=2:22, Q16=2:32, Q17=2:42, Q18=2:52, Q19=3:02, Q20=3:12, Q21=3:22, Q22=3:32, Q23=3:42, Q24=3:52, Q25=4:02, Q26=4:12, Q27=4:22, Q28=4:32, Q29=4:42, Q30=4:52, Q31=5:02, Q32=5:12, Q33=5:22, Q34=5:32, Q35=5:42, Q36=5:52, Q37=6:02, Q38=6:12, Q39=6:22, Q40=6:32, Q41=6:42, Q42=6:52, Q43=7:02, Q44=7:12, Q45=7:22, Q46=7:32, Q47=7:42, Q48=7:52, Q49=8:02, Q50=8:12, Q51=8:22, Q52=8:32, Q53=8:42, Q54=8:52, Q55=9:02, Q56=9:12, Q57=9:22, Q58=9:32, Q59=9:42, Q60=9:52, Q61=10:02, Q62=10:12, Q63=10:22, Q64=10:32, Q65=10:42, Q66=10:52, Q67=11:02, Q68=11:12, Q69=11:22, Q70=11:32, Q71=11:42, Q72=11:52, Q73=12:02, Q74=12:12, Q75=12:22, Q76=12:32, Q77=12:42, Q78=12:52, Q79=13:02, Q80=13:12, Q81=13:22, Q82=13:32, Q83=13:42, Q84=13:52, Q85=14:02, Q86=14:12, Q87=14:22, Q88=14:32, Q89=14:42, Q90=14:52, Q91=15:02, Q92=15:12, Q93=15:22, Q94=15:32, Q95=15:42, Q96=15:52, Q97=16:02, Q98=16:12, Q99=16:22, Q100=16:32, Q101=16:42, Q102=16:52
