# Pré-QA visual automático

- Alvo: `canais/dossie-es/videos/020-mafia-rusa/preqa` · 119 quadros · modelo `claude-sonnet-5-5` · custo US$ 0.284 · `tools/preqa_visual.py`
- Resultado: **sem bloqueante** · bloqueante 0 · alto 8 · médio 29 · baixo 37
- Confira cada item no quadro (o modelo erra para os dois lados): falso positivo → anote e siga; defeito real → corrija e refaça os stills do trecho.

| Tempo | Quadro | Severidade | Categoria | Problema |
|---|---|---|---|---|
| 0:32 | Q06 `946.png` | alto | elemento_fora | A placa de capítulo diz "DOSSIER · MAFIA ITALIANA · Nº 019", mas a imagem de fundo é um mosteiro-fortaleza russo (cúpulas bulbosas, cruzes ortodoxas, torres de pedra) e os quadros anteriores falam da Rússia. Lugar errado em relação ao tema do rótulo, ou rótulo errado. |
| 0:32 | Q07 `960.png` | alto | elemento_fora | O rótulo "DOSSIER · MAFIA ITALIANA · Nº 019" não combina com o fundo, que é um mosteiro russo ortodoxo. O carimbo "CLASIFICADO" fica sobre a torre e a cúpula e cobre parte do fundo. |
| 0:33 | Q08 `991.png` | alto | elemento_fora | O rótulo "MAFIA ITALIANA" continua sobre o mosteiro-fortaleza russo, sem relação com o tema. O carimbo "CLASIFICADO" cobre as cúpulas ao fundo. |
| 1:24 | Q14 `2535.png` | alto | elemento_fora | A placa de capítulo 'EL DECRETO' cobre os rostos de quase todos os homens à mesa; só sobram os dois das pontas. Pode ser intencional, mas esconde a cena de fundo. |
| 1:26 | Q15 `2580.png` | medio | elemento_fora | A placa 'EL DECRETO' continua cobrindo os rostos dos homens à mesa. O carimbo 'CLASIFICADO' invade a borda superior direita da placa e fica meio solto, sobrepondo a placa e o fundo. Pode ser estilo, mas a sobreposição está apertada. |
| 2:19 | Q22 `4166.png` | medio | elemento_fora | O carimbo vermelho 'CLASIFICADO' passa por cima do navio e do guindaste e vaza para fora do canto superior direito da placa do título. A legibilidade ainda é boa, mas a sobreposição parece desleixada. Pode ser animação de entrada do carimbo, então há dúvida entre estilo e defeito. |
| 2:22 | Q23 `4260.png` | medio | anacronismo | A legenda 'LUGAR Y FECHA / VANINO, 1948' está colada a um poste no canto superior esquerdo, com o texto muito perto das bordas da placa. Há dúvida: pode ser estilo intencional do canal. Além disso, os presos em uniformes acolchoados quadriculados lembram um campo nazista, e Vanino é um gulag soviético de 1948. |
| 3:05 | Q28 `5558.png` | medio | anacronismo | A placa diz 'Dossier · Mafia Italiana · Nº 019', mas a cena de fundo é um prédio soviético estilizado, com neve e carros dos anos 50. Há dúvida entre estilo e lugar errado: o fundo não combina com o tema de máfia italiana. O mesmo vale para o Q29. |
| 3:07 | Q29 `5603.png` | medio | elemento_fora | O carimbo 'CLASIFICADO' vermelho encosta na borda superior da placa e cobre parte da coluna e da fachada do prédio. A sobreposição parece intencional, mas está quase cortando o canto da placa, então vale conferir o posicionamento. |
| 3:12 | Q30 `5760.png` | medio | texto_inventado | O carimbo vermelho circular no canto inferior direito da folha tem letras falsas e ilegíveis escritas pela IA, e o corpo do documento também está borrado. Está discreto, mas é texto inventado visível. |
| 4:03 | Q36 `7287.png` | alto | elemento_fora | A placa de capítulo mostra 'DOSSIER · MAFIA ITALIANA · Nº 019', mas o contexto do canal é dossie-es. Parece subtítulo errado ou herdado de outro vídeo. Confirmar com o roteiro, pois o texto não bate com o tema do campo (gulag soviético, 'El Balde'). |
| 4:03 | Q36 `7287.png` | medio | anacronismo | Sentinela e guardas com chapéu ushanka e fuzil, cenário soviético. O cenário é de campo de prisioneiros, mas o título fala em máfia italiana. Há dúvida se o contexto da cena está coerente. |
| 4:04 | Q37 `7332.png` | alto | elemento_fora | A mesma placa 'DOSSIER · MAFIA ITALIANA · Nº 019' continua. O carimbo 'CLASIFICADO' sobrepõe a borda superior direita da placa e cobre parte dela, o que é aceitável como carimbo, mas o subtítulo segue suspeito. |
| 5:17 | Q46 `9511.png` | medio | fundo/faixa | Faixa marrom chapada na base (~13% do quadro) sob o mural azul. Pode ser a mesa/rodapé intencional do cenário, mas lê-se como faixa lisa; confirmar a intenção. |
| 5:22 | Q47 `9660.png` | medio | texto_encavalado | A placa "ENLACE EN LA DESCRIPCIÓN · COMENTARIO FIJADO" cobre quase todo o segundo pôster e parte do topo do laptop. O texto do segundo pôster fica ilegível. Pode ser intencional como chamada (CTA), mas há sobreposição forte. |
| 5:24 | Q48 `9710.png` | medio | texto_encavalado | A placa de capítulo "EXPEDIENTE 6 / LA CARTA" cobre os olhos e a testa do personagem, tapando o rosto. Também há dúvida de coerência: o rótulo diz "Mafia Italiana" sobre uma cena de campo/prisão soviético. |
| 5:25 | Q49 `9755.png` | medio | elemento_fora | A placa 'EXPEDIENTE 6' cobre o torso do personagem, e o carimbo 'CLASIFICADO' invade a placa e toca o rosto/janela. É a placa de capítulo do estilo do canal, então pode ser intencional. A dúvida é se o carimbo está parcialmente sobre a placa de forma desleixada. |
| 5:25 | Q49 `9755.png` | medio | anacronismo | A placa diz 'Dossier · Mafia Italiana', mas a cena ilustrada mostra um prédio de estilo soviético/russo, com janelas de inverno e uma caneca esmaltada, que não combina com o tema de máfia italiana. Pode ser imagem genérica do storyboard. |
| 6:20 | Q55 `11415.png` | medio | anacronismo | Placa 'Mafia Italiana' sobre um prédio e carros pretos que lembram o GAZ Volga soviético. O cenário parece russo/soviético, não siciliano. Possível lugar errado para o tema. |
| 6:22 | Q56 `11460.png` | medio | anacronismo | Mesma cena de Q55: carros tipo Volga soviético e prédio de arquitetura leste-europeia sob o título 'Mafia Italiana'. Lugar e época destoam do tema. |
| 7:13 | Q62 `12979.png` | alto | texto_encavalado | A placa de capítulo 'EXPEDIENTE 8 / LA CIRCULAR' cobre o rosto e o tronco do homem sentado à mesa, e o personagem fica quase todo escondido atrás da placa. Pode ser a composição intencional do cartão de capítulo; registro por dúvida de estilo. |
| 7:14 | Q63 `13024.png` | medio | texto_encavalado | A placa de capítulo cobre o rosto do homem e o carimbo 'CLASIFICADO' encosta na borda superior direita da placa. A composição de cartão de capítulo parece intencional; fica a dúvida sobre o personagem encoberto. |
| 7:52 | Q67 `14160.png` | medio | anacronismo | A locomotiva diesel de aspecto moderno (anos 60-70) pode destoar da época do trecho, e os letreiros em branco da plataforma ficam vazios. Dúvida entre estilo e defeito. |
| 8:02 | Q68 `14460.png` | medio | texto_inventado | As cédulas têm ornamentos e uma construção tipo arranha-céu estalinista, com texto/selos ilegíveis desenhados pela IA. Está discreto porque ficam só como motivo decorativo, sem letras legíveis; a dúvida é se passa como moeda soviética. |
| 8:13 | Q71 `14800.png` | medio | elemento_fora | A placa de capítulo 'EL GALÓN' cobre a parte de cima da cúpula e da fachada do Capitólio. O prédio é um marco real dos EUA que aparece sob o título 'Mafia Italiana'; dúvida se o lugar real é intencional. |
| 8:52 | Q76 `15960.png` | medio | anacronismo | Carros e roupas parecem dos anos 80, com aparelho de ar-condicionado na janela. Se o episódio for de época anterior, isso é anacronismo; caso contrário, é coerente com Cassо/anos 80-90. Confirmar a época da cena. |
| 9:55 | Q85 `17861.png` | medio | valor_errado | O mapa da Península Ibérica tem Portugal e Espanha enquadrados de forma apertada, com a Galícia e a Andaluzia cortadas nas bordas. A Galícia está separada do resto por linha de fronteira estranha. Sem rótulos de código, e a divisão da Galícia/Portugal parece incorreta. |
| 10:02 | Q88 `18060.png` | medio | texto_encavalado | A placa de capítulo cobre boa parte da cena da festa, e o carimbo CLASIFICADO se sobrepõe à cabeça do homem que brinda. Parece ser a animação de entrada do título, então só vale confirmar. |
| 10:12 | Q90 `18360.png` | medio | moldura | Faixa escura/preta na borda direita (~4% do quadro, junto à cabine telefônica), confirmada pelo sinal automático. Pode ser sombra da própria cena, mas parece moldura/letterbox de IA; recortar a borda. |
| 11:02 | Q97 `19860.png` | alto | texto_encavalado | No centro da imagem há blocos translúcidos retangulares com texto fantasma sobreposto (ex.: 'EXPE...', 'MAFIA IT...', letras grandes ilegíveis). Parecem restos de legenda ou título em fade, encavalados sobre a casa, e sujam a cena. Se for crossfade de título, verificar; senão, é defeito. |
| 11:02 | Q97 `19860.png` | medio | texto_inventado | Carimbo vermelho 'CLASIFICADO' inclinado no alto à direita, sobre o céu. Provável elemento de edição intencional, mas está com grafia espanhola e meio apagado, e pode estar sobreposto ao texto fantasma. Conferir se é intencional. |
| 12:04 | Q105 `21729.png` | medio | elemento_fora | A placa de capítulo 'LA LEY' cobre o rosto do personagem na mesa. Pode ser intencional (placa de capítulo do canal), mas esconde o foco da cena. |
| 12:06 | Q106 `21774.png` | medio | elemento_fora | Mesma placa 'LA LEY' sobre o rosto do personagem, agora com o carimbo 'CLASIFICADO' que invade a janela e sobrepõe a borda da placa. Possivelmente intencional, mas a composição fica carregada. |
| 12:12 | Q107 `21960.png` | medio | texto_inventado | O documento tem linhas de texto borradas e um selo com brasão inventado. Está desfocado, sem letras legíveis, mas ainda lembra texto falso da IA. Aceitável se for intencional. |
| 12:32 | Q109 `22560.png` | medio | fundo/faixa | Céu liso azul-acinzentado ocupa cerca de 18% do topo, detectado como faixa uniforme. Parece céu da cena e não faixa de erro, mas a emenda com o resto do quadro é pouco discernível. Dúvida entre estilo e defeito. |
| 12:52 | Q111 `23160.png` | medio | outro | Torso masculino nu em close, com duas estrelas azuis de oito pontas no peito. Anatomia simplificada, mamilos visíveis. Pode ser inadequado para a plataforma (nudez). Estrelas grandes e chapadas parecem mais adesivos do que tatuagens. |
| 12:53 | Q112 `23192.png` | medio | elemento_fora | A placa 'LA PIEL / EXPEDIENTE CERRADO' cobre o centro da fachada e os personagens. Provavelmente intencional como placa de capítulo, mas esconde a ação. |

37 item(ns) de severidade baixa só no PREQA-visual.json (use --incluir-baixo para listar).

## Sinais automáticos (PIL, sem IA)

- Q06 (0:32): faixa uniforme na borda topo: 11% do quadro, cor RGB(33,40,45)
- Q07 (0:32): faixa uniforme na borda topo: 11% do quadro, cor RGB(33,40,45)
- Q08 (0:33): faixa uniforme na borda topo: 12% do quadro, cor RGB(34,41,46)
- Q21 (2:17): faixa uniforme na borda topo: 14% do quadro, cor RGB(35,44,50)
- Q33 (3:42): faixa uniforme na borda topo: 19% do quadro, cor RGB(55,72,83)
- Q36 (4:03): faixa uniforme na borda topo: 3% do quadro, cor RGB(36,44,51)
- Q44 (5:09): faixa uniforme na borda topo: 21% do quadro, cor RGB(19,17,15)
- Q44 (5:09): faixa uniforme na borda base: 13% do quadro, cor RGB(14,13,12)
- Q44 (5:09): faixa uniforme na borda esquerda: 19% do quadro, cor RGB(14,13,12)
- Q44 (5:09): faixa uniforme na borda direita: 19% do quadro, cor RGB(14,13,12)
- Q45 (5:12): faixa uniforme na borda topo: 10% do quadro, cor RGB(19,17,15)
- Q45 (5:12): faixa uniforme na borda base: 6% do quadro, cor RGB(14,13,12)
- Q45 (5:12): faixa uniforme na borda esquerda: 18% do quadro, cor RGB(14,13,12)
- Q45 (5:12): faixa uniforme na borda direita: 24% do quadro, cor RGB(14,13,12)
- Q46 (5:17): faixa uniforme na borda base: 13% do quadro, cor RGB(44,32,23)
- Q46 (5:17): faixa uniforme na borda esquerda: 3% do quadro, cor RGB(26,31,37)
- Q46 (5:17): faixa uniforme na borda direita: 33% do quadro, cor RGB(27,31,37)
- Q47 (5:22): faixa uniforme na borda topo: 5% do quadro, cor RGB(16,19,26)
- Q47 (5:22): faixa uniforme na borda base: 14% do quadro, cor RGB(20,16,15)
- Q47 (5:22): faixa uniforme na borda esquerda: 3% do quadro, cor RGB(13,16,21)
- Q78 (9:11): faixa uniforme na borda topo: 11% do quadro, cor RGB(24,31,36)
- Q78 (9:11): faixa uniforme na borda base: 11% do quadro, cor RGB(19,23,26)
- Q79 (9:12): faixa uniforme na borda topo: 14% do quadro, cor RGB(24,30,36)
- Q79 (9:12): faixa uniforme na borda base: 9% do quadro, cor RGB(20,24,27)
- Q80 (9:12): faixa uniforme na borda topo: 13% do quadro, cor RGB(23,30,36)
- Q80 (9:12): faixa uniforme na borda base: 9% do quadro, cor RGB(20,24,27)
- Q90 (10:12): faixa preta na borda direita: 4% do quadro
- Q109 (12:32): faixa uniforme na borda topo: 18% do quadro, cor RGB(63,80,89)

## Quadros

Q01=0:00, Q02=0:02, Q03=0:12, Q04=0:22, Q05=0:24, Q06=0:32, Q07=0:32, Q08=0:33, Q09=0:42, Q10=0:52, Q11=1:02, Q12=1:12, Q13=1:22, Q14=1:24, Q15=1:26, Q16=1:32, Q17=1:42, Q18=1:52, Q19=2:02, Q20=2:12, Q21=2:17, Q22=2:19, Q23=2:22, Q24=2:32, Q25=2:42, Q26=2:52, Q27=3:02, Q28=3:05, Q29=3:07, Q30=3:12, Q31=3:22, Q32=3:32, Q33=3:42, Q34=3:52, Q35=4:02, Q36=4:03, Q37=4:04, Q38=4:12, Q39=4:22, Q40=4:32, Q41=4:42, Q42=4:52, Q43=5:02, Q44=5:09, Q45=5:12, Q46=5:17, Q47=5:22, Q48=5:24, Q49=5:25, Q50=5:32, Q51=5:42, Q52=5:52, Q53=6:02, Q54=6:12, Q55=6:20, Q56=6:22, Q57=6:32, Q58=6:42, Q59=6:52, Q60=7:02, Q61=7:12, Q62=7:13, Q63=7:14, Q64=7:22, Q65=7:32, Q66=7:42, Q67=7:52, Q68=8:02, Q69=8:08, Q70=8:12, Q71=8:13, Q72=8:15, Q73=8:22, Q74=8:32, Q75=8:42, Q76=8:52, Q77=9:02, Q78=9:11, Q79=9:12, Q80=9:12, Q81=9:22, Q82=9:32, Q83=9:42, Q84=9:52, Q85=9:55, Q86=9:59, Q87=10:01, Q88=10:02, Q89=10:09, Q90=10:12, Q91=10:22, Q92=10:32, Q93=10:42, Q94=10:52, Q95=10:59, Q96=11:01, Q97=11:02, Q98=11:12, Q99=11:22, Q100=11:32, Q101=11:33, Q102=11:42, Q103=11:52, Q104=12:02, Q105=12:04, Q106=12:06, Q107=12:12, Q108=12:22, Q109=12:32, Q110=12:42, Q111=12:52, Q112=12:53, Q113=12:55, Q114=13:02, Q115=13:12, Q116=13:22, Q117=13:32, Q118=13:42, Q119=13:46
