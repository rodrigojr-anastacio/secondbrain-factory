# Pré-QA visual automático

- Alvo: `canais/dossie-es/videos/019-ndrangheta/preqa` · 107 quadros · modelo `claude-sonnet-5-5` · custo US$ 0.259 · `tools/preqa_visual.py`
- Resultado: **sem bloqueante** · bloqueante 0 · alto 5 · médio 30 · baixo 28
- Confira cada item no quadro (o modelo erra para os dois lados): falso positivo → anote e siga; defeito real → corrija e refaça os stills do trecho.

| Tempo | Quadro | Severidade | Categoria | Problema |
|---|---|---|---|---|
| 0:22 | Q04 `660.png` | medio | anacronismo | A bandeira verde, branca e vermelha da Itália aparece atrás dos personagens. Pode ser intencional por ser dossiê da máfia italiana, mas a bandeira é um item sensível do checklist. Os uniformes escuros com insígnias vermelhas nos ombros e na gola também merecem conferência (Carabinieri?). |
| 0:29 | Q06 `876.png` | medio | fundo/faixa | Os sinais automáticos acusam faixas uniformes nas bordas esquerda (11%) e direita (25%), RGB(47,65,78). Visualmente é o mar liso em degradê atrás do mapa e parece fazer parte da cena. Conferir se não é faixa chapada de fundo ou emenda do mapa 3D; o lado direito tem 25% de área plana, o que é muito. |
| 0:29 | Q06 `876.png` | medio | valor_errado | Os rótulos estão posicionados de forma imprecisa. O ponto de Bogotá fica na borda da costa do Pacífico/Colômbia, mais a oeste do que deveria. O ponto de Montevidéu está dentro do mar, na foz do Rio da Prata. Conferir as coordenadas. |
| 0:36 | Q08 `1073.png` | medio | texto_encavalado | A placa de capítulo 'EXPEDIENTE 1 / LA CUENTA' cobre o centro da cena, e o carimbo 'CLASIFICADO' encosta no canto superior direito da placa. A leitura está ok, mas o carimbo ultrapassa a borda da placa e a sobreposição é apertada. Provavelmente intencional. |
| 0:59 | Q11 `1759.png` | medio | fundo/faixa | Sinal automático de faixa uniforme na borda direita (~10%, RGB 46,65,80): é só o mar liso do mapa, sem listra nem emenda visível. Não parece defeito, mas vale conferir se o mapa não foi cortado à direita (a costa da Calábria termina bem antes da borda). |
| 0:59 | Q11 `1759.png` | medio | valor_errado | Mapa com pontos mal posicionados: Nicotera, Gioia Tauro e Aspromonte ficam sobre ou muito perto da costa, e Nicotera/Gioia Tauro aparecem na água. Os rótulos ficam amontoados e quase se tocam. A posição exata pode ser aproximada, mas confira. |
| 2:32 | Q22 `4560.png` | medio | texto_inventado | Duas placas em branco no canto superior direito (acima do prédio de tijolos) e uma placa vazia na fachada. Estão sem texto, mas parecem placeholders; confirmar se é intencional ou se um rótulo do código deveria ir por cima. |
| 3:32 | Q29 `6360.png` | medio | anacronismo | Um Fiat 500 aparece à direita, modelo de 1957 a 1975. Pode ser anacronismo se a cena for anterior a 1957. Dúvida de época. |
| 3:36 | Q30 `6495.png` | medio | anacronismo | Um carro de estilo anos 80 aparece no canto inferior esquerdo, ao lado da palmeira. Pode destoar da época da narrativa. Dúvida. |
| 4:27 | Q37 `8019.png` | medio | fundo/faixa | Fundo quase preto com as três capas de 'Expedientes Secretos' no centro. Os sinais automáticos de faixa escura nas bordas vêm da vinheta escura intencional, então não há faixa bloqueante. Em dúvida entre estilo e defeito: as margens escuras ocupam bastante área do quadro. |
| 4:32 | Q38 `8160.png` | medio | fundo/faixa | O pôster fica pequeno no canto superior esquerdo e deixa cerca de dois terços do quadro vazios, com fundo azul-escuro liso à direita e rodapé marrom chapado embaixo. Pode ser uma composição de espaço reservado para texto ou animação, mas, como está, o quadro parece desequilibrado ou incompleto. |
| 4:44 | Q41 `8516.png` | medio | anacronismo | Cena de Calabria com carros pretos de formato sedan antigo e luzes azuis de polícia modernas; mistura de épocas duvidosa, pode ser estilo. Texto 'CALABRIA,' termina em vírgula (provável animação de digitação, não é defeito). |
| 5:12 | Q44 `9360.png` | medio | valor_errado | Notas de 100 dólares com retrato e números '100' legíveis, pequenos detalhes de texto/valor inventado pela IA; no contexto de dinheiro em armazém é aceitável mas vale conferir. Balança com visor vazio. |
| 5:22 | Q45 `9660.png` | medio | anacronismo | Avião a jato moderno estilo 737 com caminhão e jipe militares; época pode não bater com o contexto da máfia dos anos 80/90. Sem marcações ou bandeiras visíveis. Sinais automáticos de faixa na borda topo/base (12%) são só céu e asfalto lisos, parte da cena, não faixa de moldura. |
| 5:46 | Q48 `10382.png` | medio | texto_inventado | Cena de banquete com guirlandas de papel picado (estilo mexicano) em um salão italiano, elemento cultural deslocado; placa de capítulo sobreposta cobre o centro da imagem, o que é intencional. |
| 6:32 | Q53 `11760.png` | medio | outro | Imagem com dupla exposição: fachada de tribunal sobreposta a uma encosta com plantação e montanha, com aspecto de crossfade. Se for transição entre cenas, não é defeito. Se estiver parada, vira mistura confusa. Por isso registro como dúvida. |
| 6:42 | Q54 `12060.png` | medio | anacronismo | O fundo é uma cena urbana contemporânea (pessoas com celular e mochila, ônibus articulado, prédios modernos, montanhas), em estilo mais realista e colorido que o graphic novel do canal. Pode ser intencional, como abertura em tempo presente, mas há dúvida de coerência de estilo. |
| 6:43 | Q55 `12101.png` | medio | anacronismo | Mesmo fundo urbano contemporâneo do Q54, em estilo diferente do canal (celular, mochila, ônibus moderno). Pode ser um zoom lento, sem problema. A dúvida é só de estilo. |
| 7:02 | Q57 `12660.png` | medio | elemento_fora | Caixa de legenda/placa bege vazia no canto inferior esquerdo (com filete vermelho à esquerda), sem texto. Pode ser placa de nome no início da animação de entrada, mas se ficar assim no render é uma placa chapada sem conteúdo sobre a imagem. |
| 7:32 | Q60 `13560.png` | medio | texto_encavalado | A placa de capítulo 'LAS MESAS / Expediente 8' cobre o rosto e o tronco do policial no centro e fica por cima da van. Pode ser composição intencional, mas encobre o personagem. Também há inconsistência de idioma: 'Mafia Italiana' e 'Nº 019' em placa em espanhol, o que é aceitável no estilo es. |
| 7:33 | Q61 `13600.png` | medio | texto_encavalado | A mesma placa de capítulo cobre a cabeça do policial central e boa parte da van. O quadro está na sequência imediata de Q60 (1 s depois), então a placa permanece estática. Dúvida entre enquadramento intencional e sobreposição. |
| 8:41 | Q68 `15620.png` | medio | elemento_fora | Placa de capítulo 'EL HOTEL' com selo 'CLASIFICADO' e cabeçalho 'EXPEDIENTE 9'. O selo vermelho invade a borda superior da placa e o 'EXPEDIENTE 9' fica encostado nela. Provavelmente é o estilo intencional do canal, mas vale conferir se a sobreposição foi planejada e se o texto no fundo não atrapalha. |
| 8:42 | Q69 `15660.png` | medio | anacronismo | A legenda de lugar e data diz 'MONTEVIDEO, 2017', mas a cena mostra um homem de trench coat com maleta de couro e uma recepção de hotel com estética dos anos 1940-50. Pode ser estilo intencional, mas há dúvida sobre a época (2017 contra visual retrô). |
| 9:32 | Q74 `17160.png` | medio | texto_inventado | As notas de 100 dólares trazem texto/numeração inventados pela IA nos cantos ("100", rabiscos ilegíveis perto de "50"/"$0" no topo). O display da balança está vazio. Os maços são pequenos e discretos, então o risco é baixo, mas vale conferir. |
| 10:02 | Q78 `18060.png` | alto | outro | Dupla exposição/overlay semitransparente de uma cena de rua com prédios e carro sobre o retrato do homem (camisa, braço e fundo). Parece um crossfade preso ou camada sobreposta por engano. A barra branca com faixa vermelha no canto inferior esquerdo está vazia, sem texto (placa/lower third sem conteúdo). |
| 10:22 | Q80 `18660.png` | medio | elemento_fora | O rótulo "MONTEVIDEO" está translúcido/apagado, com contraste fraco, e o ponto vermelho está minúsculo e deslocado do rótulo. Pode ser animação de entrada em andamento; se não for, falta legibilidade. A posição do ponto também parece errada (rótulo no interior do continente, sobre a Argentina/Uruguai). |
| 10:22 | Q81 `18664.png` | medio | valor_errado | Mapa da América do Sul com localização duvidosa dos pontos: São Paulo está no interior, longe da costa, Montevidéu está colocado no litoral mas muito ao sul do mapa, e Bogotá está um pouco deslocada. Conferir o posicionamento dos marcadores. |
| 10:42 | Q84 `19260.png` | medio | anacronismo | A bandeira à esquerda parece a italiana, o que é coerente com o tema da máfia italiana. Mas ela está parcialmente cortada pela borda e o desenho é ambíguo. Conferir se a bandeira foi pedida e se está correta. |
| 11:44 | Q92 `21105.png` | alto | valor_errado | Mapa da América do Sul com rótulos em lugares errados: o ponto de MONTEVIDEO está na costa do sul do Brasil/Uruguai mas muito deslocado, e o rótulo fica sobre o território da Argentina/Chile; BOGOTÁ está no litoral noroeste e fora do interior colombiano; SÃO PAULO está dentro da costa leste, mas o ponto aparece deslocado para o interior. Posições imprecisas de cidades. |
| 12:02 | Q95 `21660.png` | medio | texto_inventado | A placa grande em branco pendurada sobre a porta do restaurante está vazia, sem texto. Pode ser intencional (o rótulo vai pelo código), mas se nada for sobreposto fica uma placa vazia estranha. |
| 12:11 | Q96 `21936.png` | alto | valor_errado | Mapa-múndi: o ponto de MÉXICO está sobre o Golfo do México/costa leste, e o ponto de COLOMBIA fica no Pacífico, fora do território colombiano (no mar, a oeste do Panamá/Equador). ITALIA está sobre o Mediterrâneo, ao sul da Itália, não no território. Marcadores fora dos países. |
| 12:12 | Q97 `21960.png` | alto | valor_errado | Marcadores do mapa mal posicionados: o ponto ITALIA fica no Mediterrâneo, ao sul da Itália, e não sobre o território. O ponto COLOMBIA fica no litoral do Pacífico, na borda noroeste do continente. Há ainda três pontos vermelhos pequenos sem rótulo (Canadá/EUA e Atlântico), que parecem sobra. |
| 12:52 | Q102 `23160.png` | medio | fundo/faixa | Os sinais automáticos indicam faixa uniforme no topo (11%, RGB 67,85,99) e na base (6%). Visualmente o topo é céu azul liso e a base é o piso do pátio, ambos parte da cena. Parece falso positivo, mas convém conferir se não há letterbox. |
| 13:09 | Q104 `23658.png` | alto | valor_errado | Mapa com geografia errada: o marcador COLOMBIA cai na Venezuela, no norte da América do Sul, e não na Colômbia. O ponto GIOIA TAURO está sobre o mar, entre a Sicília e a Grécia, e não na costa da Calábria. A África aparece desproporcionalmente grande em relação à Europa. |
| 13:20 | Q106 `24007.png` | medio | valor_errado | O ponto vermelho de 'CALABRIA' fica na costa leste da ponta da bota, mais para a Calábria/golfo de Squillace. Está aceitável, mas o rótulo 'SICILIA' sem acento e com o pino na ponta oeste/centro da ilha é discutível. Pode ser estilo ou grafia italiana intencional; vale confirmar. |

28 item(ns) de severidade baixa só no PREQA-visual.json (use --incluir-baixo para listar).

## Sinais automáticos (PIL, sem IA)

- Q06 (0:29): faixa uniforme na borda esquerda: 11% do quadro, cor RGB(47,65,78)
- Q06 (0:29): faixa uniforme na borda direita: 25% do quadro, cor RGB(46,64,78)
- Q11 (0:59): faixa uniforme na borda direita: 10% do quadro, cor RGB(46,65,80)
- Q24 (2:44): faixa uniforme na borda topo: 4% do quadro, cor RGB(30,36,38)
- Q25 (2:52): faixa uniforme na borda topo: 19% do quadro, cor RGB(66,84,94)
- Q27 (3:12): faixa uniforme na borda topo: 7% do quadro, cor RGB(67,84,94)
- Q37 (4:27): faixa uniforme na borda topo: 21% do quadro, cor RGB(19,17,15)
- Q37 (4:27): faixa uniforme na borda base: 13% do quadro, cor RGB(14,13,12)
- Q37 (4:27): faixa uniforme na borda esquerda: 19% do quadro, cor RGB(14,13,12)
- Q37 (4:27): faixa uniforme na borda direita: 19% do quadro, cor RGB(14,13,12)
- Q38 (4:32): faixa uniforme na borda base: 14% do quadro, cor RGB(44,33,23)
- Q38 (4:32): faixa uniforme na borda esquerda: 4% do quadro, cor RGB(27,31,37)
- Q38 (4:32): faixa uniforme na borda direita: 33% do quadro, cor RGB(27,31,37)
- Q45 (5:22): faixa uniforme na borda topo: 12% do quadro, cor RGB(71,86,98)
- Q45 (5:22): faixa uniforme na borda base: 12% do quadro, cor RGB(74,78,78)
- Q80 (10:22): faixa uniforme na borda esquerda: 11% do quadro, cor RGB(47,65,78)
- Q80 (10:22): faixa uniforme na borda direita: 24% do quadro, cor RGB(46,64,78)
- Q81 (10:22): faixa uniforme na borda esquerda: 11% do quadro, cor RGB(47,65,78)
- Q81 (10:22): faixa uniforme na borda direita: 24% do quadro, cor RGB(46,64,78)
- Q83 (10:36): faixa uniforme na borda direita: 10% do quadro, cor RGB(46,65,80)
- Q92 (11:44): faixa uniforme na borda esquerda: 11% do quadro, cor RGB(47,65,78)
- Q92 (11:44): faixa uniforme na borda direita: 24% do quadro, cor RGB(46,64,78)
- Q93 (11:48): faixa uniforme na borda topo: 11% do quadro, cor RGB(43,51,58)
- Q94 (11:52): faixa uniforme na borda esquerda: 3% do quadro, cor RGB(56,64,71)
- Q102 (12:52): faixa uniforme na borda topo: 11% do quadro, cor RGB(67,85,99)
- Q102 (12:52): faixa uniforme na borda base: 6% do quadro, cor RGB(70,74,75)

## Quadros

Q01=0:02, Q02=0:02, Q03=0:12, Q04=0:22, Q05=0:27, Q06=0:29, Q07=0:32, Q08=0:36, Q09=0:42, Q10=0:52, Q11=0:59, Q12=1:02, Q13=1:12, Q14=1:22, Q15=1:32, Q16=1:40, Q17=1:42, Q18=1:52, Q19=2:02, Q20=2:12, Q21=2:22, Q22=2:32, Q23=2:42, Q24=2:44, Q25=2:52, Q26=3:02, Q27=3:12, Q28=3:22, Q29=3:32, Q30=3:36, Q31=3:42, Q32=3:52, Q33=4:02, Q34=4:11, Q35=4:12, Q36=4:22, Q37=4:27, Q38=4:32, Q39=4:42, Q40=4:42, Q41=4:44, Q42=4:52, Q43=5:02, Q44=5:12, Q45=5:22, Q46=5:32, Q47=5:42, Q48=5:46, Q49=5:52, Q50=6:02, Q51=6:12, Q52=6:22, Q53=6:32, Q54=6:42, Q55=6:43, Q56=6:52, Q57=7:02, Q58=7:12, Q59=7:22, Q60=7:32, Q61=7:33, Q62=7:42, Q63=7:52, Q64=8:02, Q65=8:12, Q66=8:22, Q67=8:32, Q68=8:41, Q69=8:42, Q70=8:52, Q71=9:02, Q72=9:12, Q73=9:22, Q74=9:32, Q75=9:42, Q76=9:52, Q77=9:52, Q78=10:02, Q79=10:12, Q80=10:22, Q81=10:22, Q82=10:32, Q83=10:36, Q84=10:42, Q85=10:44, Q86=10:52, Q87=11:02, Q88=11:12, Q89=11:22, Q90=11:32, Q91=11:42, Q92=11:44, Q93=11:48, Q94=11:52, Q95=12:02, Q96=12:11, Q97=12:12, Q98=12:22, Q99=12:32, Q100=12:36, Q101=12:42, Q102=12:52, Q103=13:02, Q104=13:09, Q105=13:12, Q106=13:20, Q107=13:22
