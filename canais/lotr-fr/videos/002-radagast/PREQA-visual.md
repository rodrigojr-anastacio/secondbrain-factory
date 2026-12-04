# Pré-QA visual automático

- Alvo: `canais/lotr-fr/videos/002-radagast/preqa` · 91 quadros · modelo `claude-sonnet-5-5` · custo US$ 0.225 · `tools/preqa_visual.py`
- Resultado: **sem bloqueante** · bloqueante 0 · alto 10 · médio 20 · baixo 26
- Confira cada item no quadro (o modelo erra para os dois lados): falso positivo → anote e siga; defeito real → corrija e refaça os stills do trecho.

| Tempo | Quadro | Severidade | Categoria | Problema |
|---|---|---|---|---|
| 0:05 | Q02 `150.png` | medio | valor_errado | O carimbo "ÉCHEC" já aparece na linha de RADAGAST no HUD "LA MISSION" (t=0:05), parcialmente fora da linha/sobre o fim dela. Pode ser o estado final do HUD, mas se a animação deveria começar sem resultado, é um valor revelado cedo. Confirmar. |
| 0:28 | Q08 `853.png` | medio | texto_encavalado | A placa de capítulo "LE DOSSIER" no canto superior esquerdo se sobrepõe à folhagem e à coluna, e o "R" final fica sobre a hera, com leitura prejudicada. A legenda inferior também cai sobre o pergaminho claro com contraste fraco. |
| 1:00 | Q14 `1802.png` | medio | elemento_fora | O carimbo "ÉCHEC" cobre a linha da tabela e a legenda fica colada na moldura dourada inferior. A tabela deixa um grande vazio embaixo. Pode ser estilo do HUD "LA MISSION", mas a composição está desequilibrada. |
| 1:42 | Q19 `3072.png` | alto | legenda | A legenda inferior ('En face de chaque magicien... Saroumane :') fica sobre a moldura dourada de baixo e encosta na linha da borda. A segunda linha, 'Varda. Saroumane :', cruza a linha da moldura, o que prejudica a leitura. A frase também fica incompleta, mas isso pode ser só sincronia com a fala. |
| 2:16 | Q24 `4067.png` | medio | legenda | A legenda 'la colonne de Manwë est remplie, avec un échec.' fica colada na moldura dourada inferior e quase encosta nela. Além disso, repete o subtítulo 'la colonne de Manwë est remplie' que já está no topo do quadro. |
| 2:36 | Q27 `4689.png` | medio | texto_encavalado | A legenda 'Au commencement, Aulë le forgeron...' ocupa duas linhas e fica sobre a bigorna e os blocos de pedra no canto inferior. A leitura é aceitável, mas o contraste é fraco nesse trecho. O título 'LE PACTE' também fica sobre as estátuas de anões ao fundo, sem prejuízo grave. |
| 4:18 | Q39 `7738.png` | medio | texto_encavalado | A legenda 'Tolkien raconte au moins deux appels de ce genre. La troisième fois,' invade a moldura dourada inferior, e a palavra 'fois,' fica em cima da linha da moldura. Isso atrapalha a leitura no painel HUD. |
| 4:25 | Q40 `7947.png` | alto | texto_encavalado | A legenda 'Le prince elfe Maedhros est enchaîné par le poignet...' cobre a nota de rodapé 'Carte schématique originale...' no canto inferior esquerdo, que fica ilegível, e o texto fica no meio do desenho do mapa. |
| 4:25 | Q40 `7947.png` | alto | texto_cortado | O rótulo do mar à esquerda está cortado pela borda do quadro e mostra só 'AER' / 'A E R' (devia ser algo como 'BELEGAER'); o texto do rodapé também está parcialmente tapado. |
| 4:25 | Q40 `7947.png` | medio | fundo/faixa | Há uma faixa escura uniforme na borda direita (~7%, RGB 26,22,10) e o mapa termina de forma abrupta. Pode ser vinheta intencional, mas a borda parece chapada. Também há dúvida sobre a escala: o mapa é esquemático e Gondolin e Thangorodrim ficam em posições pouco fiéis ao livro, e 'ERIADOR' está no lugar errado, no leste de Beleriand. |
| 5:18 | Q47 `9544.png` | alto | fundo/faixa | Mapa esquemático com faixa verde-acinzentada chapada (mar) de cerca de 11% na borda esquerda e vinheta escura na direita. Pode ser estilo intencional do mapa, mas parece faixa de cor diferente do pergaminho. |
| 5:18 | Q47 `9544.png` | alto | texto_encavalado | Rótulos no topo do mapa ficam atrás da placa do título: 'DORTHONION' aparece sobreposto e cortado pela borda da placa 'SENTINELLES DE MANWË', e há outro rótulo ilegível atrás dela, à esquerda. |
| 5:18 | Q47 `9544.png` | medio | anacronismo | Geografia duvidosa no mapa: Eriador e Gondor aparecem no mesmo mapa da Primeira Era, com 'Belegaer' e 'Gondor' fora de lugar. Gondor só existe na Terceira Era e Eriador está mal posicionado. Pode ser erro de lore. |
| 5:58 | Q51 `10734.png` | alto | texto_encavalado | A legenda inferior ('Retenez le mécanisme...') está esmaecida e se sobrepõe à moldura dourada do cartão, com a linha da moldura passando atrás do texto. A leitura fica prejudicada pelo baixo contraste. |
| 6:29 | Q55 `11658.png` | alto | elemento_fora | A torre negra com chamas ao fundo remete ao Barad-dûr/Orthanc do filme, não à descrição do livro. Orthanc é uma torre de pedra negra lisa com quatro chifres, e aqui o pátio é cheio de cúpulas, fumaça verde e uma multidão. A multidão de costas na base do quadro, com o mago de braço erguido e roupa iridescente à esquerda, destoa do estilo e do lore. |
| 6:42 | Q57 `12060.png` | medio | texto_cortado | O rótulo 'RIAND' (Beleriand?) está cortado pela borda esquerda e fica ilegível. A legenda de crédito 'Carte schématique originale...' no canto inferior esquerdo está minúscula, sobreposta ao relevo e cortada, quase ilegível. |
| 6:42 | Q57 `12060.png` | medio | elemento_fora | A rota se desenha a partir do meio do mapa e termina em Rhosgobel, mas o título diz 'RHOSGOBEL → BREE' e Bree não aparece no quadro. A legenda também passa por cima de montanhas no rodapé. |
| 7:23 | Q63 `13301.png` | medio | anacronismo | Orthanc aparece como pilar de quatro pontas em pedra negra polida, com o vale de Isengard cheio de fornalhas e uma muralha circular. Isso é coerente com o livro, mas a torre tem aparência de cristal que lembra o filme; verificar contra a ficha de canon do portão de lore. |
| 7:37 | Q65 `13716.png` | medio | legenda | A legenda cobre o rótulo 'Premier Âge' e a segunda linha ('passe de bête en oiseau') invade a borda inferior do mapa, colidindo com as montanhas e o rótulo 'CONDOR'. A legibilidade fica reduzida. |
| 7:37 | Q65 `13716.png` | medio | texto_encavalado | O rótulo 'LOUPS' no mapa está cortado/sobreposto pelo marcador e quase ilegível (aparece como 'OUPS'). 'BELERIAND' está cortado pela borda esquerda e 'CONDOR' pela borda inferior. |
| 7:54 | Q67 `14223.png` | medio | outro | Orthanc aparece como torre facetada preta com topo em chifres e Gandalf no topo. A garra da águia está cortada no canto superior esquerdo, sobre o título 'NUIT DE LUNE'. Como o canal segue o livro, vale conferir a fidelidade de Orthanc (pedra negra lisa em quatro colunas). |
| 9:15 | Q76 `16658.png` | medio | elemento_fora | A torre escura com ameias pontiagudas e a arena circular lembram o Barad-dûr/Orthanc do filme. No livro, Orthanc é uma torre de pedra negra lisa em Isengard, com quatro chifres no topo. A cena tem muralha em arco, braseiros e uma multidão, o que não está no livro. Dúvida de lore para o portão do canal. |
| 9:22 | Q77 `16847.png` | medio | valor_errado | Na linha SAROUMANE aparecem dois ✗ (Manwë e Yavanna), mas a legenda diz apenas 'Échec'. A marcação dupla parece coerente, porém o ✗ em Manwë chegou antes de a narração terminar a frase. Pode ser animação sincronizada; confirmar o tempo. |
| 10:06 | Q81 `18180.png` | alto | valor_errado | Na tabela 'LA MISSION' a linha GANDALF está vazia nas colunas Manwë e Yavanna, enquanto as outras linhas já têm símbolos. A legenda já fala de Radagast, então a linha pode estar vazia por erro de dado ou por animação. |
| 10:06 | Q81 `18180.png` | medio | legenda | A legenda em duas linhas ('Hommes. Échec.') fica colada na moldura dourada inferior e quase toca a linha da borda. Há pouca margem. |
| 10:14 | Q82 `18416.png` | alto | valor_errado | A linha GANDALF continua sem nenhum valor nas colunas Manwë e Yavanna, enquanto Radagast já mostra ✗ e ✓. Isso parece dado faltando. |
| 10:30 | Q84 `18896.png` | medio | texto_cortado | A placa de capítulo 'L'IRONIE' no canto superior esquerdo fica sobre colunas e flores claras. O contraste é fraco e o texto dourado perde legibilidade. |
| 11:35 | Q90 `20843.png` | medio | texto_encavalado | O título "APRÈS L'ANNEAU · ÉPISODE 2" no canto superior esquerdo fica sob os ramos do salgueiro. A folhagem cruza o texto, em especial perto de "ÉPISODE 2", e prejudica um pouco a leitura. Não há corte pela borda. |
| 11:43 | Q91 `21086.png` | alto | glifo | O título "VOTRE VERDICT ?" aparece como "VOTRE VERDICII ?". O "CT" parece ter virado "II" ou um glifo quebrado. O erro é visível no texto de tela superior esquerdo. |
| 11:43 | Q91 `21086.png` | medio | texto_inventado | O pergaminho tem escrita cursiva ilegível inventada pela IA. Ela cobre quase toda a folha. O manuscrito está em segundo plano e é decorativo, mas o texto é falso. |

26 item(ns) de severidade baixa só no PREQA-visual.json (use --incluir-baixo para listar).

## Sinais automáticos (PIL, sem IA)

- Q02 (0:05): faixa preta na borda topo: 5% do quadro
- Q02 (0:05): faixa preta na borda base: 5% do quadro
- Q05 (0:13): faixa preta na borda topo: 5% do quadro
- Q05 (0:13): faixa preta na borda base: 5% do quadro
- Q10 (0:42): faixa preta na borda topo: 5% do quadro
- Q10 (0:42): faixa preta na borda base: 5% do quadro
- Q11 (0:47): faixa preta na borda topo: 5% do quadro
- Q11 (0:47): faixa preta na borda base: 5% do quadro
- Q14 (1:00): faixa preta na borda topo: 5% do quadro
- Q14 (1:00): faixa preta na borda base: 5% do quadro
- Q17 (1:24): faixa preta na borda topo: 5% do quadro
- Q17 (1:24): faixa preta na borda base: 5% do quadro
- Q19 (1:42): faixa preta na borda topo: 5% do quadro
- Q19 (1:42): faixa preta na borda base: 5% do quadro
- Q20 (1:52): faixa preta na borda topo: 5% do quadro
- Q20 (1:52): faixa preta na borda base: 5% do quadro
- Q24 (2:16): faixa preta na borda topo: 5% do quadro
- Q24 (2:16): faixa preta na borda base: 5% do quadro
- Q25 (2:21): faixa preta na borda topo: 5% do quadro
- Q25 (2:21): faixa preta na borda base: 5% do quadro
- Q32 (3:12): faixa preta na borda topo: 5% do quadro
- Q32 (3:12): faixa preta na borda base: 5% do quadro
- Q37 (4:01): faixa uniforme na borda topo: 4% do quadro, cor RGB(18,14,11)
- Q37 (4:01): faixa uniforme na borda base: 4% do quadro, cor RGB(19,15,11)
- Q39 (4:18): faixa preta na borda topo: 5% do quadro
- Q39 (4:18): faixa preta na borda base: 5% do quadro
- Q40 (4:25): faixa uniforme na borda direita: 7% do quadro, cor RGB(26,22,10)
- Q43 (4:38): faixa preta na borda topo: 5% do quadro
- Q43 (4:38): faixa preta na borda base: 5% do quadro
- Q47 (5:18): faixa uniforme na borda esquerda: 11% do quadro, cor RGB(158,162,141)
- Q47 (5:18): faixa uniforme na borda direita: 3% do quadro, cor RGB(26,22,10)
- Q51 (5:58): faixa preta na borda topo: 5% do quadro
- Q51 (5:58): faixa preta na borda base: 5% do quadro
- Q57 (6:42): faixa uniforme na borda direita: 6% do quadro, cor RGB(26,22,10)
- Q61 (7:05): faixa preta na borda topo: 5% do quadro
- Q61 (7:05): faixa preta na borda base: 5% do quadro
- Q64 (7:30): faixa preta na borda topo: 5% do quadro
- Q64 (7:30): faixa preta na borda base: 5% do quadro
- Q65 (7:37): faixa uniforme na borda direita: 7% do quadro, cor RGB(26,22,10)
- Q68 (8:03): faixa preta na borda topo: 5% do quadro
- Q68 (8:03): faixa preta na borda base: 5% do quadro
- Q70 (8:30): faixa preta na borda topo: 5% do quadro
- Q70 (8:30): faixa preta na borda base: 5% do quadro
- Q71 (8:41): faixa preta na borda topo: 5% do quadro
- Q71 (8:41): faixa preta na borda base: 5% do quadro
- Q73 (8:54): faixa preta na borda topo: 5% do quadro
- Q73 (8:54): faixa preta na borda base: 5% do quadro
- Q75 (9:10): faixa preta na borda topo: 5% do quadro
- Q75 (9:10): faixa preta na borda base: 5% do quadro
- Q77 (9:22): faixa preta na borda topo: 5% do quadro
- Q77 (9:22): faixa preta na borda base: 5% do quadro
- Q81 (10:06): faixa preta na borda topo: 5% do quadro
- Q81 (10:06): faixa preta na borda base: 5% do quadro
- Q82 (10:14): faixa preta na borda topo: 5% do quadro
- Q82 (10:14): faixa preta na borda base: 5% do quadro

## Quadros

Q01=0:02, Q02=0:05, Q03=0:08, Q04=0:11, Q05=0:13, Q06=0:17, Q07=0:22, Q08=0:28, Q09=0:35, Q10=0:42, Q11=0:47, Q12=0:51, Q13=0:56, Q14=1:00, Q15=1:07, Q16=1:15, Q17=1:24, Q18=1:30, Q19=1:42, Q20=1:52, Q21=1:55, Q22=2:01, Q23=2:08, Q24=2:16, Q25=2:21, Q26=2:29, Q27=2:36, Q28=2:43, Q29=2:50, Q30=3:00, Q31=3:07, Q32=3:12, Q33=3:19, Q34=3:27, Q35=3:38, Q36=3:51, Q37=4:01, Q38=4:08, Q39=4:18, Q40=4:25, Q41=4:29, Q42=4:34, Q43=4:38, Q44=4:42, Q45=4:52, Q46=5:04, Q47=5:18, Q48=5:31, Q49=5:41, Q50=5:50, Q51=5:58, Q52=6:07, Q53=6:14, Q54=6:21, Q55=6:29, Q56=6:36, Q57=6:42, Q58=6:46, Q59=6:51, Q60=6:57, Q61=7:05, Q62=7:15, Q63=7:23, Q64=7:30, Q65=7:37, Q66=7:45, Q67=7:54, Q68=8:03, Q69=8:16, Q70=8:30, Q71=8:41, Q72=8:49, Q73=8:54, Q74=9:03, Q75=9:10, Q76=9:15, Q77=9:22, Q78=9:29, Q79=9:41, Q80=9:54, Q81=10:06, Q82=10:14, Q83=10:20, Q84=10:30, Q85=10:42, Q86=10:53, Q87=11:04, Q88=11:16, Q89=11:27, Q90=11:35, Q91=11:43
