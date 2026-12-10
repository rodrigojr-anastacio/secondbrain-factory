# Pré-QA visual automático

- Alvo: `canais/sensitive-en/videos/001-notice-everything/preqa` · 120 quadros · modelo `claude-sonnet-5-5` · custo US$ 0.271 · `tools/preqa_visual.py`
- Resultado: **sem bloqueante** · bloqueante 0 · alto 5 · médio 23 · baixo 30
- Confira cada item no quadro (o modelo erra para os dois lados): falso positivo → anote e siga; defeito real → corrija e refaça os stills do trecho.

| Tempo | Quadro | Severidade | Categoria | Problema |
|---|---|---|---|---|
| 0:04 | Q03 `132.png` | alto | elemento_fora | Plano real de duas mulheres num café, em foto realista com blazer vermelho vivo e branco. Foge do estilo ilustrado da bíblia (paleta sem vermelho vivo, traço D2). Pode ser um 'plano real' previsto no design system, mas a saturação do vermelho destoa e a dúvida precisa ser confirmada. |
| 0:04 | Q03 `132.png` | medio | texto_inventado | Marca d'água ou texto pequeno e ilegível, parecido com 'half a note', sobre a borda da mesa, no centro-baixo do quadro. Parece resíduo do stock e deve ser removido. |
| 0:19 | Q05 `580.png` | medio | elemento_fora | A Mira aparece cortada do pescoço para cima, só com casaco e bolsa. Pode ser enquadramento intencional. O casaco por cima do cardigã na chuva é variação permitida, mas o corte deixa o quadro estranho, com o corpo ocupando o centro. |
| 0:26 | Q06 `787.png` | medio | tela_preta | Quadro quase preto, com bokeh de chuva e luzes vermelhas e brancas saturadas (vermelho vivo fora da paleta). Pode ser transição ou plano intencional. A legenda 'the café is gone,' tem contraste muito baixo, quase ilegível, na parte inferior. |
| 2:31 | Q15 `4530.png` | medio | outro | Colagem de quatro fotos de Mira. A foto inferior esquerda corta parte do rosto da segunda pessoa, e as fotos se sobrepõem ao canto da xícara e do abajur. Pode ser intencional como montagem. Na dúvida entre estilo e defeito, registro como médio. |
| 3:39 | Q21 `6562.png` | medio | elemento_fora | Foto realista de stock (ressonância magnética, pessoas reais) em canal de ilustração D2 da Mira. A quebra de estilo parece intencional, para citar o estudo, mas a dúvida é estilo ou defeito. A citação 'Jagiellowicz et al., 2011' fica pequena, no canto inferior esquerdo, e tem pouco contraste. Está perto da legenda 'sensitivity to subtleties.', mas sem sobrepor. |
| 4:01 | Q22 `7230.png` | medio | legenda | A legenda 'And here's the part' fica sobre as fotos na mesa, com contraste muito baixo e quase ilegível. O quadro parece estar em crossfade com outra cena, com sobreposições translúcidas visíveis (plantas e molduras fantasma). Se não for transição, é defeito. |
| 5:01 | Q28 `9030.png` | alto | legenda | Legenda 'The cup at your' quase invisível: texto cinza-claro de baixo contraste sobre o cardigã e a mão, ilegível na parte inferior do quadro. |
| 5:04 | Q29 `9129.png` | alto | legenda | Legenda 'a different cupboard' praticamente ilegível: texto cinza sobre a prateleira escura e o fundo bege, contraste muito baixo. |
| 5:04 | Q29 `9129.png` | medio | outro | Cena de prateleira com tom bege/lavado e granulado forte, sem a paleta escura da bíblia (fundo bege quase claro, quase branco). Pode ser plano real intencional, mas destoa do low-key do canal; dúvida entre estilo e defeito. |
| 5:31 | Q32 `9930.png` | alto | legenda | Legenda no rodapé (aprox. 'now it ends out in') quase invisível sobre o tapete e as botas escuras, impossível de ler. |
| 6:01 | Q33 `10830.png` | medio | outro | Dupla exposição: um fantasma translúcido da Mira (rosto e corpo) aparece à esquerda sobre o sofá e a janela, além de linhas finas claras cruzando o rosto e o peito. Pode ser um crossfade entre duas cenas capturado no meio. Se for um quadro estático, é defeito; confirmar o frame. |
| 7:34 | Q42 `13612.png` | medio | legenda | A legenda 'a radio picking up' no rodapé é quase invisível: texto minúsculo, cinza sobre a mão/fundo, contraste muito baixo. Fica ilegível. Os sinais de faixa nas bordas são só o fundo liso desfocado e a vinheta, não defeito. |
| 9:09 | Q50 `16473.png` | medio | elemento_fora | Foto realista de orquídea (sapatinho-de-vênus) com legenda 'Tulips, in the middle.', e a imagem não é tulipa. Possível erro de imagem versus fala. Estilo fotográfico difere da ilustração do canal (dúvida: inserção intencional de plano real). Bordas escuras são vinheta do fundo, não defeito. |
| 10:01 | Q54 `18030.png` | medio | outro | Mira aparece com vestido de renda/floral longo e sandálias de salto no quarto, fora da roupa fixa (camiseta creme, calça cinza, botinas). O cardigã mostarda está presente, mas o vestido não consta nas variações permitidas. Pode ser dúvida de estilo/roteiro (cena de alegria), mas foge do design system. Rosto cortado pelo topo do quadro. |
| 10:46 | Q59 `19380.png` | medio | fundo/faixa | Sinal automático de faixas uniformes nas bordas esquerda (8%) e direita (6%). Na imagem aparecem como escurecimento/vinheta nas laterais de uma foto granulada de caneca de chá. Pode ser vinheta intencional, mas a faixa direita parece chapada. Conferir se não é moldura escura. |
| 11:16 | Q61 `20280.png` | medio | outro | Foto realista de cervos, sem o traço ilustrado D2 da bíblia visual. Pode ser plano real intencional do canal, mas vale confirmar o estilo. |
| 11:18 | Q62 `20329.png` | medio | outro | Foto realista de cervos, sem o traço ilustrado D2. Possível plano real intencional; confirmar. Há um cervo atrás com a cabeça cortada de forma estranha, à esquerda da cabeça principal, sem importância. |
| 12:30 | Q67 `22511.png` | medio | outro | Plano real muito escuro e desfocado (mãos no notebook e celular), com bordas quase pretas. Luminância baixa, mas não é tela preta. Na dúvida entre estilo low-key e defeito, registro por legibilidade fraca do plano. |
| 13:05 | Q70 `23539.png` | medio | outro | Plano real colorizado em sépia/bege dessaturado, com céu bege liso, fora da paleta escura e fria do canal. Na dúvida entre estilo e defeito, registro. Também há cartazes com texto ilegível ao fundo, mas pequenos e reais. |
| 14:03 | Q75 `25300.png` | medio | outro | Plano real (foto) de máquina de espresso muito desbotado, com névoa bege e granulação forte; os ícones do painel parecem texto/símbolos ilegíveis. Pode destoar do estilo ilustrado do canal e do tom escuro e low-key da bíblia; confirmar se é um plano real intencional. |
| 18:16 | Q96 `32880.png` | medio | legenda | A legenda 'Maybe her mother.' fica sobre as cartas e papéis claros do tampo da mesa, com baixo contraste (texto claro sobre papel bege). A leitura fica difícil. |
| 18:22 | Q97 `33073.png` | medio | elemento_fora | Dois relógios digitais "AM 1:00" aparecem juntos: um grande no alto à direita flutuando no escuro e outro na tela do laptop. Parece HUD duplicado, e o relógio grande fica sem apoio (sem objeto físico). Os sinais automáticos de faixa escura nas bordas (topo 17%, base 8%, direita 10%) provavelmente são vinheta escura intencional, mas a faixa do topo é larga e merece conferência. |
| 19:31 | Q102 `35130.png` | medio | texto_inventado | Na tela do tablet, o texto manuscrito ao lado dos checkboxes é ilegível, com letras falsas ("Circle" borrado). Está desfocado, então é pouco evidente. A faixa à direita é a mão/braço em primeiro plano, não é defeito. |
| 19:34 | Q103 `35212.png` | medio | texto_inventado | Mesmo texto manuscrito ilegível/inventado na tela do tablet ao lado dos checkboxes, desfocado. A citação "Greven et al., 2019 · Neuroscience & Biobehavioral Reviews" no canto inferior esquerdo está pequena e com baixo contraste sobre a mão, mas legível. |
| 21:31 | Q113 `38730.png` | medio | legenda | Legenda 'a family visit.' muito pequena e de baixo contraste sobre o cardigã/calça, difícil de ler. |
| 21:38 | Q114 `38930.png` | alto | outro | Foto realista de homem de costas com camisa xadrez numa floresta, fora do estilo ilustrado D2 do canal (traço fino, Mira). Parece imagem de banco/foto; a legenda 'A dark room.' não combina com a cena de floresta. |
| 21:38 | Q114 `38930.png` | medio | legenda | Legenda 'A dark room.' quase ilegível: texto escuro sobre fundo escuro, contraste muito baixo na parte inferior. |

30 item(ns) de severidade baixa só no PREQA-visual.json (use --incluir-baixo para listar).

## Sinais automáticos (PIL, sem IA)

- Q12 (1:59): faixa uniforme na borda base: 4% do quadro, cor RGB(74,65,55)
- Q21 (3:39): faixa uniforme na borda esquerda: 3% do quadro, cor RGB(109,98,80)
- Q27 (4:48): faixa uniforme na borda topo: 33% do quadro, cor RGB(21,26,38)
- Q27 (4:48): faixa uniforme na borda base: 33% do quadro, cor RGB(22,27,37)
- Q27 (4:48): faixa uniforme na borda esquerda: 28% do quadro, cor RGB(22,28,39)
- Q27 (4:48): faixa uniforme na borda direita: 28% do quadro, cor RGB(21,26,37)
- Q29 (5:04): faixa uniforme na borda esquerda: 8% do quadro, cor RGB(100,93,78)
- Q29 (5:04): faixa uniforme na borda direita: 9% do quadro, cor RGB(91,84,69)
- Q31 (5:23): faixa uniforme na borda base: 8% do quadro, cor RGB(75,66,54)
- Q35 (6:23): faixa uniforme na borda topo: 33% do quadro, cor RGB(21,26,38)
- Q35 (6:23): faixa uniforme na borda base: 33% do quadro, cor RGB(22,27,37)
- Q35 (6:23): faixa uniforme na borda esquerda: 30% do quadro, cor RGB(22,28,39)
- Q35 (6:23): faixa uniforme na borda direita: 30% do quadro, cor RGB(21,26,37)
- Q40 (7:16): faixa uniforme na borda direita: 7% do quadro, cor RGB(16,21,24)
- Q42 (7:34): faixa uniforme na borda topo: 14% do quadro, cor RGB(66,62,53)
- Q42 (7:34): faixa uniforme na borda base: 5% do quadro, cor RGB(58,51,45)
- Q42 (7:34): faixa uniforme na borda esquerda: 9% do quadro, cor RGB(65,58,49)
- Q42 (7:34): faixa uniforme na borda direita: 11% do quadro, cor RGB(60,56,49)
- Q45 (8:11): faixa uniforme na borda topo: 33% do quadro, cor RGB(21,26,38)
- Q45 (8:11): faixa uniforme na borda base: 33% do quadro, cor RGB(22,27,37)
- Q45 (8:11): faixa uniforme na borda esquerda: 33% do quadro, cor RGB(22,28,39)
- Q45 (8:11): faixa uniforme na borda direita: 33% do quadro, cor RGB(21,26,37)
- Q50 (9:09): faixa uniforme na borda topo: 4% do quadro, cor RGB(24,30,34)
- Q50 (9:09): faixa uniforme na borda base: 8% do quadro, cor RGB(24,29,33)
- Q50 (9:09): faixa uniforme na borda esquerda: 15% do quadro, cor RGB(23,28,34)
- Q50 (9:09): faixa uniforme na borda direita: 12% do quadro, cor RGB(22,28,33)
- Q51 (9:16): faixa uniforme na borda topo: 4% do quadro, cor RGB(24,30,34)
- Q51 (9:16): faixa uniforme na borda base: 8% do quadro, cor RGB(24,29,33)
- Q51 (9:16): faixa uniforme na borda esquerda: 14% do quadro, cor RGB(22,28,34)
- Q51 (9:16): faixa uniforme na borda direita: 12% do quadro, cor RGB(22,28,33)
- Q56 (10:21): faixa uniforme na borda topo: 33% do quadro, cor RGB(21,26,38)
- Q56 (10:21): faixa uniforme na borda base: 33% do quadro, cor RGB(22,27,37)
- Q56 (10:21): faixa uniforme na borda esquerda: 33% do quadro, cor RGB(22,28,39)
- Q56 (10:21): faixa uniforme na borda direita: 33% do quadro, cor RGB(21,26,37)
- Q59 (10:46): faixa uniforme na borda esquerda: 8% do quadro, cor RGB(50,42,38)
- Q59 (10:46): faixa uniforme na borda direita: 6% do quadro, cor RGB(37,34,33)
- Q65 (12:12): faixa uniforme na borda topo: 33% do quadro, cor RGB(21,26,38)
- Q65 (12:12): faixa uniforme na borda base: 33% do quadro, cor RGB(22,27,37)
- Q65 (12:12): faixa uniforme na borda esquerda: 28% do quadro, cor RGB(22,28,39)
- Q65 (12:12): faixa uniforme na borda direita: 28% do quadro, cor RGB(21,26,37)
- Q67 (12:30): faixa uniforme na borda topo: 26% do quadro, cor RGB(30,31,35)
- Q67 (12:30): faixa uniforme na borda esquerda: 20% do quadro, cor RGB(22,28,34)
- Q67 (12:30): faixa uniforme na borda direita: 19% do quadro, cor RGB(38,37,40)
- Q68 (12:31): faixa uniforme na borda topo: 14% do quadro, cor RGB(30,31,35)
- Q68 (12:31): faixa uniforme na borda esquerda: 17% do quadro, cor RGB(22,28,34)
- Q68 (12:31): faixa uniforme na borda direita: 20% do quadro, cor RGB(39,38,40)
- Q74 (14:00): faixa uniforme na borda topo: 33% do quadro, cor RGB(21,26,38)
- Q74 (14:00): faixa uniforme na borda base: 33% do quadro, cor RGB(22,27,37)
- Q74 (14:00): faixa uniforme na borda esquerda: 29% do quadro, cor RGB(22,28,39)
- Q74 (14:00): faixa uniforme na borda direita: 29% do quadro, cor RGB(21,26,37)
- Q75 (14:03): faixa uniforme na borda base: 7% do quadro, cor RGB(76,71,59)
- Q75 (14:03): faixa uniforme na borda direita: 12% do quadro, cor RGB(75,71,59)
- Q80 (15:31): faixa uniforme na borda topo: 33% do quadro, cor RGB(21,26,38)
- Q80 (15:31): faixa uniforme na borda base: 33% do quadro, cor RGB(22,27,37)
- Q80 (15:31): faixa uniforme na borda esquerda: 33% do quadro, cor RGB(22,28,39)
- Q80 (15:31): faixa uniforme na borda direita: 33% do quadro, cor RGB(21,26,37)
- Q81 (15:31): faixa uniforme na borda topo: 33% do quadro, cor RGB(21,26,38)
- Q81 (15:31): faixa uniforme na borda base: 33% do quadro, cor RGB(22,27,37)
- Q81 (15:31): faixa uniforme na borda esquerda: 33% do quadro, cor RGB(22,28,39)
- Q81 (15:31): faixa uniforme na borda direita: 33% do quadro, cor RGB(21,26,37)
- Q83 (15:45): faixa uniforme na borda esquerda: 24% do quadro, cor RGB(22,28,34)
- Q84 (15:46): faixa uniforme na borda esquerda: 23% do quadro, cor RGB(22,28,34)
- Q87 (16:38): faixa uniforme na borda topo: 8% do quadro, cor RGB(23,29,34)
- Q88 (16:46): faixa uniforme na borda topo: 33% do quadro, cor RGB(21,26,38)
- Q88 (16:46): faixa uniforme na borda base: 33% do quadro, cor RGB(22,27,37)
- Q88 (16:46): faixa uniforme na borda esquerda: 31% do quadro, cor RGB(22,28,39)
- Q88 (16:46): faixa uniforme na borda direita: 31% do quadro, cor RGB(21,26,37)
- Q89 (16:47): faixa uniforme na borda topo: 33% do quadro, cor RGB(21,26,38)
- Q89 (16:47): faixa uniforme na borda base: 33% do quadro, cor RGB(22,27,37)
- Q89 (16:47): faixa uniforme na borda esquerda: 31% do quadro, cor RGB(22,28,39)
- Q89 (16:47): faixa uniforme na borda direita: 31% do quadro, cor RGB(21,26,37)
- Q97 (18:22): faixa uniforme na borda topo: 17% do quadro, cor RGB(23,29,34)
- Q97 (18:22): faixa uniforme na borda base: 8% do quadro, cor RGB(22,28,33)
- Q97 (18:22): faixa uniforme na borda direita: 10% do quadro, cor RGB(22,28,33)
- Q102 (19:31): faixa uniforme na borda direita: 8% do quadro, cor RGB(45,36,34)
- Q103 (19:34): faixa uniforme na borda direita: 7% do quadro, cor RGB(45,36,34)
- Q106 (20:02): faixa uniforme na borda topo: 33% do quadro, cor RGB(21,26,38)
- Q106 (20:02): faixa uniforme na borda base: 33% do quadro, cor RGB(22,27,37)
- Q106 (20:02): faixa uniforme na borda esquerda: 33% do quadro, cor RGB(22,28,39)
- Q106 (20:02): faixa uniforme na borda direita: 33% do quadro, cor RGB(21,26,37)
- Q108 (20:16): faixa uniforme na borda topo: 24% do quadro, cor RGB(56,43,36)
- Q109 (20:16): faixa uniforme na borda topo: 23% do quadro, cor RGB(56,43,36)

## Quadros

Q01=0:01, Q02=0:01, Q03=0:04, Q04=0:16, Q05=0:19, Q06=0:26, Q07=0:46, Q08=1:01, Q09=1:16, Q10=1:31, Q11=1:33, Q12=1:59, Q13=2:01, Q14=2:16, Q15=2:31, Q16=2:46, Q17=3:00, Q18=3:01, Q19=3:16, Q20=3:31, Q21=3:39, Q22=4:01, Q23=4:12, Q24=4:16, Q25=4:31, Q26=4:46, Q27=4:48, Q28=5:01, Q29=5:04, Q30=5:16, Q31=5:23, Q32=5:31, Q33=6:01, Q34=6:16, Q35=6:23, Q36=6:27, Q37=6:31, Q38=6:46, Q39=7:01, Q40=7:16, Q41=7:31, Q42=7:34, Q43=7:46, Q44=8:01, Q45=8:11, Q46=8:16, Q47=8:31, Q48=8:46, Q49=9:01, Q50=9:09, Q51=9:16, Q52=9:31, Q53=9:42, Q54=10:01, Q55=10:16, Q56=10:21, Q57=10:25, Q58=10:31, Q59=10:46, Q60=11:01, Q61=11:16, Q62=11:18, Q63=11:31, Q64=12:01, Q65=12:12, Q66=12:16, Q67=12:30, Q68=12:31, Q69=13:01, Q70=13:05, Q71=13:16, Q72=13:31, Q73=13:46, Q74=14:00, Q75=14:03, Q76=14:16, Q77=14:31, Q78=14:46, Q79=15:01, Q80=15:31, Q81=15:31, Q82=15:35, Q83=15:45, Q84=15:46, Q85=16:16, Q86=16:31, Q87=16:38, Q88=16:46, Q89=16:47, Q90=16:55, Q91=17:01, Q92=17:16, Q93=17:31, Q94=17:46, Q95=18:02, Q96=18:16, Q97=18:22, Q98=18:31, Q99=18:38, Q100=18:46, Q101=19:16, Q102=19:31, Q103=19:34, Q104=19:41, Q105=19:46, Q106=20:02, Q107=20:06, Q108=20:16, Q109=20:16, Q110=20:31, Q111=21:01, Q112=21:16, Q113=21:31, Q114=21:38, Q115=21:46, Q116=22:01, Q117=22:16, Q118=22:28, Q119=22:31, Q120=22:37
