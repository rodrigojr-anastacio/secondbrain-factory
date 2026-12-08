# Pré-QA visual automático

- Alvo: `canais/dossie-es/videos/023-provenzano/preqa` · 72 quadros · modelo `claude-sonnet-5-5` · custo US$ 0.173 · `tools/preqa_visual.py`
- Resultado: **sem bloqueante** · bloqueante 0 · alto 2 · médio 14 · baixo 23
- Confira cada item no quadro (o modelo erra para os dois lados): falso positivo → anote e siga; defeito real → corrija e refaça os stills do trecho.

| Tempo | Quadro | Severidade | Categoria | Problema |
|---|---|---|---|---|
| 0:35 | Q04 `1050.png` | medio | elemento_fora | A placa de capítulo 'EXPEDIENTE 1 / EL INFORME' cobre quase toda a parte central do quadro, inclusive as mãos e a máquina de escrever. Provavelmente é intencional, mas o personagem fica bem escondido. O mapa na parede também tem linhas de regiões inventadas e sem rótulo, discretas. |
| 1:45 | Q11 `3150.png` | medio | elemento_fora | A placa de capítulo 'EL MÉDICO' cobre quase todo o torso do médico e parte das enfermeiras. O selo 'CLASIFICADO' invade o rosto/chapéu da enfermeira à direita. Pode ser intencional (placa de capítulo), mas a sobreposição está pesada. A placa está bem legível e sem cortes. |
| 3:05 | Q19 `5550.png` | medio | fundo/faixa | O sinal automático indicou faixas uniformes nas bordas esquerda (3%) e direita (6%), mas o fundo é liso azul-ardósia e as faixas não são visíveis no quadro. Provável falso positivo, a conferir no render. |
| 3:05 | Q19 `5550.png` | medio | elemento_fora | Caixa de legenda (lower third) vazia no canto inferior esquerdo, com tarja vermelha e sem texto, sobre o paletó. Pode ser quadro tirado antes da animação de entrada. Se o texto não aparecer depois, é placeholder. |
| 3:15 | Q20 `5850.png` | medio | elemento_fora | Caixa de legenda vazia no canto inferior esquerdo, sem texto. Pode ser início da animação de entrada, mas é preciso conferir se o nome aparece. |
| 4:05 | Q25 `7350.png` | medio | outro | Crossfade entre duas cenas: retrato de homem sem rosto sobre a cozinha rústica. O rosto vazio e liso parece intencional (anonimização), mas na dúvida vale conferir se não é falha de geração. |
| 4:25 | Q27 `7950.png` | medio | fundo/faixa | Faixa marrom chapada na base (cerca de 13% do quadro), que parece uma mesa ou prateleira. O fundo azul-escuro tem listras verticais discretas. Se for cenário intencional do pôster, está ok. Em dúvida entre estilo e defeito. |
| 4:25 | Q27 `7950.png` | medio | elemento_fora | O carimbo 'DE REGALO' está sobreposto ao pôster e cobre parte das torres e do texto. A composição fica desbalanceada, com o lado direito vazio. A legenda 'PÓSTER' é pequena e de legibilidade fraca. |
| 4:35 | Q28 `8250.png` | alto | texto_encavalado | Sobreposição de carimbos translúcidos 'EXPEDIENTE', 'EL ESTABLO', número 'Nº 023' e uma marca vermelha tipo 'CLASIFICADO' sobre a janela e a bandeira. O texto fica fraco e sobreposto, com legibilidade ruim. Pode ser transição entre cenas, mas o texto 'EL ESTABLO' está sobre a imagem sem fundo. |
| 5:05 | Q31 `9150.png` | medio | texto_inventado | A plaqueta de legenda diz 'CNEL. MICHELE RICCIO', com abreviatura estranha de coronel em italiano ('Cnel.' é espanhol). Confirmar o rótulo. O mapa no fundo não tem texto inventado. |
| 5:25 | Q33 `9750.png` | medio | anacronismo | Bandeira tricolor verde-branco-vermelho (Itália) à esquerda, com aspecto de bandeira real. Pode ser intencional se o tribunal for italiano; confirmar se o contexto exige bandeira nacional. A bandeira aparece cortada pela borda, o que é enquadramento normal. |
| 7:25 | Q45 `13350.png` | medio | texto_encavalado | A placa de capítulo (EXPEDIENTE 8 / LAS SILLAS) cobre o rosto do homem até quase os olhos, e o carimbo CLASIFICADO fica sobre a testa e os óculos dele. A leitura do texto está ok, mas a composição é discutível. Pode ser intencional, pois é o estilo de placa de capítulo do canal. |
| 8:15 | Q50 `14850.png` | alto | texto_encavalado | O cartão de título 'LAS CUATRO PÁGINAS' (com 'EXPEDIENTE 9' e 'DOSSIER · PROVENZANO · Nº 023') está semitransparente e sobreposto às páginas manuscritas e ao carimbo 'CLASIFICADO'. A leitura fica comprometida: o título se mistura com a escrita borrada e o fundo, e o carimbo fica cortado/atrás da placa. Pode ser uma animação de entrada, mas no quadro parado parece encavalado. |
| 8:55 | Q54 `16050.png` | medio | texto_inventado | O papel traz datas borradas (1946, 1996, 1979, 1959, 1946, 1949) e iniciais ilegíveis (E.V., J.K., F.H. etc.) escritas pela IA. Estão desfocadas de propósito, mas se os valores precisarem estar certos, devem vir do código. Há dúvida entre estilo e defeito. |
| 9:05 | Q55 `16350.png` | medio | anacronismo | Os carros dos carabinieri têm design de station wagon dos anos 90/2000 com luzes azuis. Para 2007 é plausível, mas os veículos têm placas e faixas vermelhas com detalhes pequenos, possivelmente inventados. A legenda 'GIARDINELLO, 2007' parece uma placa de lugar/data feita pelo código e está legível. |
| 9:35 | Q58 `17250.png` | medio | anacronismo | Cena marcada "Palermo, 2023" com carabinieri e viatura Alfa Romeo; a viatura é preta com faixa vermelha, enquanto as reais são azuis/brancas. Os uniformes têm faixa branca cruzada, estilo cerimonial. Possível erro de lugar/uniforme, mas pode ser licença estilística. |

23 item(ns) de severidade baixa só no PREQA-visual.json (use --incluir-baixo para listar).

## Sinais automáticos (PIL, sem IA)

- Q19 (3:05): faixa uniforme na borda esquerda: 3% do quadro, cor RGB(69,76,80)
- Q19 (3:05): faixa uniforme na borda direita: 6% do quadro, cor RGB(68,76,79)
- Q23 (3:45): faixa uniforme na borda topo: 8% do quadro, cor RGB(60,74,83)
- Q26 (4:15): faixa uniforme na borda base: 6% do quadro, cor RGB(25,32,38)
- Q27 (4:25): faixa uniforme na borda base: 13% do quadro, cor RGB(44,33,23)
- Q27 (4:25): faixa uniforme na borda esquerda: 3% do quadro, cor RGB(27,31,37)
- Q27 (4:25): faixa uniforme na borda direita: 32% do quadro, cor RGB(27,31,37)
- Q38 (6:15): faixa uniforme na borda topo: 5% do quadro, cor RGB(59,74,79)
- Q49 (8:05): faixa uniforme na borda topo: 7% do quadro, cor RGB(58,72,87)
- Q50 (8:15): faixa uniforme na borda base: 8% do quadro, cor RGB(56,64,66)
- Q53 (8:45): faixa uniforme na borda topo: 13% do quadro, cor RGB(68,82,92)
- Q71 (11:45): faixa uniforme na borda topo: 13% do quadro, cor RGB(68,83,92)

## Quadros

Q01=0:05, Q02=0:15, Q03=0:25, Q04=0:35, Q05=0:45, Q06=0:55, Q07=1:05, Q08=1:15, Q09=1:25, Q10=1:35, Q11=1:45, Q12=1:55, Q13=2:05, Q14=2:15, Q15=2:25, Q16=2:35, Q17=2:45, Q18=2:55, Q19=3:05, Q20=3:15, Q21=3:25, Q22=3:35, Q23=3:45, Q24=3:55, Q25=4:05, Q26=4:15, Q27=4:25, Q28=4:35, Q29=4:45, Q30=4:55, Q31=5:05, Q32=5:15, Q33=5:25, Q34=5:35, Q35=5:45, Q36=5:55, Q37=6:05, Q38=6:15, Q39=6:25, Q40=6:35, Q41=6:45, Q42=6:55, Q43=7:05, Q44=7:15, Q45=7:25, Q46=7:35, Q47=7:45, Q48=7:55, Q49=8:05, Q50=8:15, Q51=8:25, Q52=8:35, Q53=8:45, Q54=8:55, Q55=9:05, Q56=9:15, Q57=9:25, Q58=9:35, Q59=9:45, Q60=9:55, Q61=10:05, Q62=10:15, Q63=10:25, Q64=10:35, Q65=10:45, Q66=10:55, Q67=11:05, Q68=11:15, Q69=11:25, Q70=11:35, Q71=11:45, Q72=11:55
