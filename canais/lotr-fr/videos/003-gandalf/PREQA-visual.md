# Pré-QA visual automático

- Alvo: `canais/lotr-fr/videos/003-gandalf/preqa` · 169 quadros · modelo `claude-sonnet-5-5` · custo US$ 0.404 · `tools/preqa_visual.py`
- Resultado: **sem bloqueante** · bloqueante 0 · alto 10 · médio 41 · baixo 56
- Confira cada item no quadro (o modelo erra para os dois lados): falso positivo → anote e siga; defeito real → corrija e refaça os stills do trecho.

| Tempo | Quadro | Severidade | Categoria | Problema |
|---|---|---|---|---|
| 0:11 | Q03 `323.png` | medio | elemento_fora | Gandalf aparece de costas com o chapéu cortado pelo topo do quadro, e o rótulo "EXPRÈS" fica colado na aba do chapéu, quase tocando a figura. A legibilidade do rótulo é prejudicada. Pode ser enquadramento normal, mas a sobreposição é desconfortável. |
| 0:46 | Q11 `1371.png` | medio | valor_errado | Cartão 'VICTOIRES PAR LA FORCE' mostra o contador '3 / 3' e os três ✓ já completos, enquanto a legenda diz 'jusqu'à la main de Gandalf' e a coluna 'LE PRIX' ainda está com '?'. Pode ser estado final intencional do HUD, mas vale conferir se o contador não começa já no valor final. Os sinais de faixa preta nas bordas são só a vinheta escura do cartão, sem problema. |
| 1:13 | Q15 `2187.png` | alto | texto_encavalado | Mapa: legenda de duas linhas ('Vers l'an mille de cet âge…') sobreposta a ícones de montanhas e à textura do mapa, na parte de baixo. Uma nota minúscula quase ilegível ('…originale · pas à l'échelle') fica no canto inferior direito, colidindo com as montanhas e com a legenda. |
| 1:13 | Q15 `2187.png` | medio | texto_cortado | Rótulo '(A)ER' cortado pela borda esquerda do quadro. Pode ser um mapa em movimento (panorâmica), mas o texto fica incompleto. |
| 1:24 | Q17 `2508.png` | medio | elemento_fora | Cena de mensageiros mostra figuras élficas e uma cidade com arquitetura medieval europeia, estandarte vermelho e ponte de arcos; dúvida se condiz com o portão de lore (identidade do lugar genérica). Também o título 'MESSAGERS' sobre o galho/árvore tem pouco contraste na parte esquerda. |
| 1:54 | Q21 `3409.png` | alto | anacronismo | Navios de mastros e velame do tipo veleiro dos séculos XVII–XIX no fundo do fiorde, e cidade de casas com telhados europeus; fora do estilo dos barcos élficos/Terra-média, com leve risco de anacronismo para os fãs criteriosos. |
| 2:46 | Q26 `4968.png` | medio | outro | Legenda de duas linhas sobre o cais escuro, com contraste e legibilidade um pouco fracos na linha de baixo; o título 'OLÓRIN' também é pequeno. Possível problema de estilo. |
| 3:00 | Q27 `5397.png` | medio | anacronismo | Título 'SAROUMANE' sobre a cena: o personagem é um mago de branco de costas com cajado, o que é coerente. Mas a paisagem não é identificável como Isengard ou outro lugar da lore. Dúvida de fidelidade. |
| 3:14 | Q28 `5812.png` | medio | anacronismo | Cidade de Valimar com cúpulas de estilo bizantino/islâmico e sinos nas torres, o que pode ser lido como anacronismo/arquitetura fora do livro. Dúvida entre estilo e defeito. |
| 4:15 | Q35 `7642.png` | alto | fundo/faixa | O mapa esquemático tem o fundo desigual. Há um bloco chapado azul-acinzentado no canto superior esquerdo, com borda reta cortando o topo, e a lateral direita escurece em degradê. Os sinais automáticos acusaram faixas uniformes nas bordas. Parece o mapa não preencher o quadro, deixando emendas visíveis. |
| 4:15 | Q35 `7642.png` | alto | texto_encavalado | Os rótulos 'UTUMNO' (atrás da placa do título, no topo) e 'CUIVIÉNEN' (à direita) estão sobrepostos aos marcadores e com contorno borrado. O 'UTUMNO' fica parcialmente escondido atrás da placa 'CUIVIÉNEN · UTUMNO', o que dá texto duplicado e encavalado. |
| 4:15 | Q35 `7642.png` | medio | outro | A cobertura do mapa é pobre. O mapa é muito esquemático e vazio, com um círculo e traços de montanhas soltos. Parece amador diante das pinturas do restante do vídeo. Pode ser estilo intencional de mapa, mas é dúvida. |
| 4:20 | Q36 `7798.png` | medio | anacronismo | Manwë aparece com o cajado de safira azul e capa azul, de costas, e os tronos dos Valar ficam em semicírculo. O portão dourado e as cúpulas lembram arquitetura bizantina ou islâmica, o que pode destoar do Valinor do livro. Dúvida de lore. |
| 4:27 | Q37 `8015.png` | alto | texto_encavalado | Na animação de digitação da citação, a terceira linha 'Que' aparece recuada e com alinhamento estranho em relação às duas primeiras, que estão centralizadas. Se isso persistir após a revelação, o texto fica mal composto. Pode ser só efeito da digitação, então há dúvida. |
| 5:18 | Q42 `9541.png` | alto | fundo/faixa | Faixa lisa e escura na borda direita (cerca de 6% do quadro, RGB 26,22,10) e na borda inferior do mapa. Parece vinheta ou fundo que não cobre o quadro inteiro, e a borda do mapa fica cortada de modo brusco. |
| 5:18 | Q42 `9541.png` | medio | outro | Mapa esquemático e pobre: a costa é uma forma simples, as montanhas são fileiras de triângulos retas e a legenda no canto inferior direito ('schématique originale – pas à l'échelle') está quase ilegível. O rótulo 'LE GRAND GOLFE' encosta no marcador e o golfo não tem forma de golfo. Pode ser estilo, mas parece amador. |
| 6:24 | Q50 `11506.png` | medio | legenda | A legenda fica logo abaixo da moldura do cartão, quase encostada na linha inferior. Está legível, mas apertada. |
| 7:08 | Q55 `12826.png` | medio | texto_encavalado | O título 'LA GUERRE DE LA COLÈRE' fica sobre nuvens e raios claros, com contraste fraco. A parte central do texto perde legibilidade. |
| 7:13 | Q56 `12989.png` | medio | texto_encavalado | O título 'LES DRAGONS' se sobrepõe às águias no canto superior esquerdo. As asas e o corpo de uma águia passam sobre as letras 'LES' e atrapalham a leitura. |
| 7:49 | Q61 `14081.png` | alto | fundo/faixa | Mapa 'Beleriand sous la mer': o lado esquerdo (o mar, Belegaer) é uma área lisa e chapada cor verde-acinzentado (RGB 158,162,141), ocupando ~12% ou mais do quadro, sem textura nem relevo, em contraste com a terra texturizada à direita. Pode ser estilo de mapa antigo, mas parece faixa de fundo sem nada. |
| 7:49 | Q61 `14081.png` | medio | elemento_fora | Mapa com pouca informação e movimento não visível: o rótulo 'GONDOR / pas à l'échelle' no canto inferior direito fica cortado/sobreposto à borda e quase ilegível. A legenda também cobre parte do mapa. Montanhas em linhas de triângulos parecem esquemáticas e amadoras. |
| 8:31 | Q66 `15321.png` | medio | elemento_fora | Dragão alado no meio da erupção e águias no canto superior esquerdo. Há um navio ou estrutura etérea no canto superior esquerdo, nas nuvens, de leitura confusa. A legenda sobrepõe a tropa com estandartes brancos e perde um pouco de contraste na área clara. |
| 8:56 | Q69 `16083.png` | alto | fundo/faixa | Mapa de fundo verde-acinzentado chapado, com faixa escura degradê na base atrás da legenda (cerca de 20% do quadro, com borda reta bem definida em y≈430). Parece uma faixa de cor diferente e não uma vinheta suave. O mapa em si é muito vazio e esquemático. |
| 8:56 | Q69 `16083.png` | medio | elemento_fora | Na ilha, o rótulo 'MENELTARMA' fica sobreposto ao ícone de montanha e ao marcador, ficando apertado. A ilha em forma de estrela está ao lado de um continente cortado no canto superior direito, com símbolos de montanha cortados pela borda. O enquadramento do mapa parece pouco cuidado. |
| 9:27 | Q73 `17016.png` | medio | legenda | A legenda 'Il rassemble une flotte immense, débarque en Terre du Milieu, et marche sur lui.' fica sobre o mar agitado e claro, com contraste fraco e leitura difícil, principalmente no meio da primeira linha. Dúvida entre estilo e defeito. |
| 10:15 | Q78 `18447.png` | medio | elemento_fora | O rótulo 'OTAGE' se sobrepõe ao emblema de sol dourado da bandeira no canto superior esquerdo, e o ícone atrapalha a leitura. A legenda também fica sobre o manto claro do rei, com contraste reduzido. |
| 10:43 | Q81 `19277.png` | medio | outro | A cidade com cúpula gigante e fumaça lembra uma Armenelos genérica, com arquitetura greco-romana. Pode contradizer a ficha de lore do canal, então vale conferir contra a ficha de Armenelos. Não é defeito técnico. |
| 10:52 | Q82 `19550.png` | medio | outro | O mapa é esquemático, com uma ilha em forma de estrela e um grande bloco escuro à direita, e fica amador. Pode ser estilo intencional do mapa do canal, mas há dúvida. A faixa escura inferior da legenda é um bloco chapado, provavelmente intencional. |
| 11:36 | Q87 `20871.png` | alto | legenda | A legenda 'La flotte est engloutie. Et Númenor sombre, avec ses jardins, ses tours,' está quase invisível: texto claro e esmaecido sobre espuma e névoa clara, sem contraste. Pode ser fade-in da legenda, mas no quadro a leitura fica muito comprometida. |
| 12:15 | Q91 `22061.png` | medio | anacronismo | Isildur aparece de armadura pesada com capa, bem de costas, sem rosto, e Barad-dûr ao fundo com torre alta: aceitável. Dúvida: o anel é mostrado na mão (a espada Narsil só cortou o dedo); a bandeira branca à direita com estrela parece genérica. Detalhe de lore a conferir. |
| 12:23 | Q92 `22279.png` | medio | elemento_fora | A mão com o anel é enorme e anatomicamente estranha (dedos muito grossos, polegar desproporcional) e o fundo é uma paisagem serena/ruína clássica, que não combina com a legenda 'changé de main' sobre Isildur. Possível dúvida de estilo; pode soar gerada por IA. |
| 12:32 | Q93 `22545.png` | medio | texto_encavalado | Título 'LES ERREURS D'AUTREFOIS' em cima do livro aberto, com a legenda logo abaixo; legibilidade do título fica um pouco comprometida pelas páginas claras do livro atrás. Também o livro tem ilustração, sem texto inventado visível. |
| 13:38 | Q99 `24551.png` | medio | anacronismo | Gandalf aparece com o chapéu azul pontudo de mago e Círdan com cabelo longo e solto, sem barba visível (está de costas). O chapéu é aceitável, mas o porto com casas de pedra e a proa de dragão/cisne lembram o estilo viking. Isso pode contrariar o lore élfico; é dúvida de estilo. |
| 13:57 | Q101 `25103.png` | medio | anacronismo | A arquitetura à esquerda tem colunatas e arcos de estilo clássico/romano, e há cipreste e navios nórdicos. Pode destoar do cais élfico de Mithlond. É dúvida de estilo/lore. |
| 15:18 | Q111 `27551.png` | medio | legenda | Não há legenda no quadro, só o rótulo '2851' no canto superior esquerdo. Pode ser pausa na narração ou legenda ausente; vale confirmar. |
| 15:56 | Q114 `28687.png` | medio | fundo/faixa | Sinal automático de faixa escura (26,22,10) na borda direita, ~7%. Pode ser a vinheta intencional do mapa, mas o escurecimento é chapado e vai até a borda. Conferir se não é faixa de fundo. Marca d'água 'cartographique originale' quase ilegível no canto inferior direito. |
| 16:08 | Q115 `29041.png` | medio | texto_encavalado | A legenda 'Gandalf est clair...' fica colada na moldura dourada inferior e sobrepõe a linha da moldura. Os circunflexos de 'bientôt' e 'même' parecem estranhos, deslocados e encavalados com a letra. O texto continua legível. |
| 16:08 | Q115 `29041.png` | medio | valor_errado | A placa diz 'QUATRE-VINGT-DIX ANS' com o contador em 2940. Os dois valores não combinam (2940 é um ano, não 90 anos). Conferir se o rótulo e o valor estão corretos. |
| 16:41 | Q119 `30020.png` | medio | fundo/faixa | Sinal automático de faixa escura (26,22,10) na borda direita, ~7%. Provavelmente a vinheta do mapa, mas conferir se não há faixa chapada. Legenda quebra 'Barad-/dûr' em duas linhas, o que prejudica a leitura. |
| 17:25 | Q124 `31344.png` | medio | elemento_fora | A mão enorme em close ocupa o quadro e tem anatomia estranha, com dedos longos e demais. A legenda fica sobre a pele clara da palma, com baixo contraste. Em outro ponto, o close de uma mão idosa vai contra a regra de rostos pequenos da bíblia, mas isso não é um rosto, então é dúvida de estilo. |
| 17:35 | Q125 `31647.png` | medio | texto_encavalado | A legenda 'Gandalf ferme les rideaux...' fica sobre o chão e o pé do Frodon, com baixo contraste. O título 'LE PIÈGE' fica no centro por cima de Gandalf e Frodon. Pode ser uma placa de capítulo intencional, mas a leitura da legenda é fraca. |
| 17:57 | Q128 `32312.png` | alto | texto_encavalado | O rótulo 'NE ME TENTEZ PAS' no canto superior esquerdo fica por cima do chapéu e da cabeça do Gandalf e da janela redonda. O chapéu corta as letras 'Z PAS' e atrapalha a leitura. |
| 18:34 | Q132 `33408.png` | medio | moldura | Os sinais automáticos acusam faixa preta nas quatro bordas (3–6%), mas o cartão de citação tem fundo escuro com vinheta e moldura dourada intencionais. Provavelmente é estilo; vale confirmar que não é margem preta indevida. |
| 20:12 | Q142 `36362.png` | medio | valor_errado | No cartão-resumo, a linha 'UTUMNO' lista como preço 'monde redessiné · Elfes arrachés', e 'SAROUMANE = L'ANCIENNE MÉTHODE' está bem justaposto à última linha da tabela, quase tocando o separador; ainda há dúvida sobre se o placar '3 / 3' deveria estar completo já neste ponto, pois a legenda ainda cita a 'Colère' e 'Ar-Pharazôn' (os itens já aparecem todos marcados antes da narração terminar). |
| 21:40 | Q152 `39000.png` | medio | anacronismo | A cena de 'Intendant · pas roi' mostra um rei dourado de costas, de coroa e com os braços nus, num trono, diante de uma paisagem costeira mediterrânea com vilas. Parece mais Númenor/Ar-Pharazôn do que o trono de Minas Tirith. Como o título é 'Intendant · pas roi', dá dúvida de lore (talvez intencional como contraste com Ar-Pharazôn, mas o 'sem rosto' fica ambíguo). |
| 21:53 | Q154 `39387.png` | medio | elemento_fora | O título de capítulo 'LES HAVRES GRIS' fica sobre os galhos e folhas da árvore no canto superior esquerdo, com legibilidade reduzida. Também há dúvida de lore: o hobbit descalço, de colete, à esquerda parece Frodo/Bilbo, e os cabelos longos do segundo Gandalf (de branco) à direita podem confundir a leitura da cena. |
| 22:34 | Q159 `40612.png` | medio | anacronismo | A cena mostra o acampamento de Isildur/Última Aliança, com tendas, estandartes, trono dourado e uma cidade com aqueduto. Há dúvida de fidelidade ao livro: arquitetura de cidade mediterrânea com aqueduto romano e trono sob dossel, enquanto o texto do livro fala do campo de batalha em Mordor/Gondor. Não há texto inventado visível. |
| 23:03 | Q162 `41492.png` | medio | elemento_fora | Cena de inundação de Beleriand: o rótulo de capítulo "UNE ERREUR" aparece no canto superior esquerdo sobre o céu claro e com contraste reduzido. Há também pequenos pontos brancos (partículas) espalhados pela imagem. Se forem atmosfera intencional, está ok; vale conferir a legibilidade do rótulo. |
| 23:35 | Q166 `42464.png` | medio | texto_encavalado | O título grande "APRÈS L'ANNEAU · PROCHAIN ÉPISODE" fica sobre a figura de Galadriel e a pintura, e a legenda fica logo abaixo. A legibilidade é boa, mas o título cobre a silhueta da personagem. Pode ser estilo de cartão final; confirmar. |
| 23:41 | Q167 `42630.png` | medio | outro | A legenda de duas linhas ("Elle aussi a hésité.") quebra com a palavra "hésité." sozinha na segunda linha. Ela fica por cima da vegetação e da barra de baixo com contraste mediano. Não corta, mas o contraste é fraco. |
| 23:58 | Q169 `43132.png` | medio | encavalado | O título 'VOTRE VERDICT ?' no canto superior esquerdo fica sobre a ponta do chapéu azul do mago, e o texto dourado perde contraste na área escura. É legível e pode ser intencional (placa de capítulo). O sublinhado dourado também encosta na aba do chapéu. |

56 item(ns) de severidade baixa só no PREQA-visual.json (use --incluir-baixo para listar).

## Sinais automáticos (PIL, sem IA)

- Q11 (0:46): faixa preta na borda topo: 4% do quadro
- Q11 (0:46): faixa preta na borda base: 6% do quadro
- Q11 (0:46): faixa preta na borda esquerda: 3% do quadro
- Q11 (0:46): faixa preta na borda direita: 3% do quadro
- Q18 (1:30): faixa preta na borda topo: 4% do quadro
- Q18 (1:30): faixa preta na borda base: 6% do quadro
- Q18 (1:30): faixa preta na borda esquerda: 3% do quadro
- Q18 (1:30): faixa preta na borda direita: 3% do quadro
- Q23 (2:09): faixa preta na borda topo: 4% do quadro
- Q23 (2:09): faixa preta na borda base: 6% do quadro
- Q23 (2:09): faixa preta na borda esquerda: 3% do quadro
- Q23 (2:09): faixa preta na borda direita: 3% do quadro
- Q31 (3:40): faixa preta na borda topo: 4% do quadro
- Q31 (3:40): faixa preta na borda base: 6% do quadro
- Q31 (3:40): faixa preta na borda esquerda: 3% do quadro
- Q31 (3:40): faixa preta na borda direita: 3% do quadro
- Q35 (4:15): faixa uniforme na borda topo: 4% do quadro, cor RGB(49,47,49)
- Q35 (4:15): faixa uniforme na borda esquerda: 8% do quadro, cor RGB(86,89,91)
- Q35 (4:15): faixa uniforme na borda direita: 4% do quadro, cor RGB(24,24,29)
- Q37 (4:27): faixa preta na borda topo: 4% do quadro
- Q37 (4:27): faixa preta na borda base: 6% do quadro
- Q37 (4:27): faixa preta na borda esquerda: 3% do quadro
- Q42 (5:18): faixa uniforme na borda direita: 6% do quadro, cor RGB(26,22,10)
- Q47 (5:53): faixa preta na borda topo: 4% do quadro
- Q47 (5:53): faixa preta na borda base: 6% do quadro
- Q47 (5:53): faixa preta na borda esquerda: 3% do quadro
- Q47 (5:53): faixa preta na borda direita: 3% do quadro
- Q50 (6:24): faixa preta na borda topo: 4% do quadro
- Q50 (6:24): faixa preta na borda base: 6% do quadro
- Q50 (6:24): faixa preta na borda esquerda: 3% do quadro
- Q50 (6:24): faixa preta na borda direita: 3% do quadro
- Q58 (7:25): faixa preta na borda direita: 12% do quadro
- Q59 (7:33): faixa preta na borda topo: 4% do quadro
- Q59 (7:33): faixa preta na borda base: 6% do quadro
- Q59 (7:33): faixa preta na borda esquerda: 3% do quadro
- Q59 (7:33): faixa preta na borda direita: 3% do quadro
- Q61 (7:49): faixa uniforme na borda esquerda: 12% do quadro, cor RGB(158,162,141)
- Q67 (8:44): faixa preta na borda topo: 4% do quadro
- Q67 (8:44): faixa preta na borda base: 6% do quadro
- Q67 (8:44): faixa preta na borda esquerda: 3% do quadro
- Q67 (8:44): faixa preta na borda direita: 3% do quadro
- Q75 (9:42): faixa preta na borda topo: 4% do quadro
- Q75 (9:42): faixa preta na borda base: 6% do quadro
- Q75 (9:42): faixa preta na borda esquerda: 3% do quadro
- Q75 (9:42): faixa preta na borda direita: 3% do quadro
- Q85 (11:17): faixa preta na borda topo: 4% do quadro
- Q85 (11:17): faixa preta na borda base: 6% do quadro
- Q85 (11:17): faixa preta na borda esquerda: 3% do quadro
- Q85 (11:17): faixa preta na borda direita: 3% do quadro
- Q89 (12:01): faixa preta na borda topo: 4% do quadro
- Q89 (12:01): faixa preta na borda base: 6% do quadro
- Q89 (12:01): faixa preta na borda esquerda: 3% do quadro
- Q89 (12:01): faixa preta na borda direita: 3% do quadro
- Q92 (12:23): faixa preta na borda base: 3% do quadro
- Q94 (12:41): faixa preta na borda topo: 4% do quadro
- Q94 (12:41): faixa preta na borda base: 6% do quadro
- Q94 (12:41): faixa preta na borda esquerda: 3% do quadro
- Q94 (12:41): faixa preta na borda direita: 3% do quadro
- Q97 (13:18): faixa preta na borda topo: 4% do quadro
- Q97 (13:18): faixa preta na borda base: 6% do quadro
- Q97 (13:18): faixa preta na borda esquerda: 3% do quadro
- Q102 (14:07): faixa preta na borda topo: 4% do quadro
- Q102 (14:07): faixa preta na borda base: 6% do quadro
- Q102 (14:07): faixa preta na borda esquerda: 3% do quadro
- Q102 (14:07): faixa preta na borda direita: 3% do quadro
- Q108 (14:58): faixa preta na borda topo: 4% do quadro
- Q108 (14:58): faixa preta na borda base: 7% do quadro
- Q108 (14:58): faixa preta na borda esquerda: 3% do quadro
- Q108 (14:58): faixa preta na borda direita: 3% do quadro
- Q114 (15:56): faixa uniforme na borda direita: 7% do quadro, cor RGB(26,22,10)
- Q115 (16:08): faixa preta na borda topo: 4% do quadro
- Q115 (16:08): faixa preta na borda base: 7% do quadro
- Q115 (16:08): faixa preta na borda esquerda: 3% do quadro
- Q115 (16:08): faixa preta na borda direita: 3% do quadro
- Q117 (16:24): faixa preta na borda topo: 4% do quadro
- Q117 (16:24): faixa preta na borda base: 6% do quadro
- Q117 (16:24): faixa preta na borda esquerda: 3% do quadro
- Q117 (16:24): faixa preta na borda direita: 3% do quadro
- Q119 (16:41): faixa uniforme na borda direita: 7% do quadro, cor RGB(26,22,10)
- Q123 (17:14): faixa preta na borda base: 6% do quadro
- Q123 (17:14): faixa preta na borda esquerda: 3% do quadro
- Q123 (17:14): faixa preta na borda direita: 3% do quadro
- Q127 (17:50): faixa preta na borda topo: 4% do quadro
- Q127 (17:50): faixa preta na borda base: 6% do quadro
- Q127 (17:50): faixa preta na borda esquerda: 3% do quadro
- Q127 (17:50): faixa preta na borda direita: 3% do quadro
- Q132 (18:34): faixa preta na borda topo: 4% do quadro
- Q132 (18:34): faixa preta na borda base: 6% do quadro
- Q132 (18:34): faixa preta na borda esquerda: 3% do quadro
- Q132 (18:34): faixa preta na borda direita: 3% do quadro
- Q140 (19:52): faixa preta na borda topo: 4% do quadro
- Q140 (19:52): faixa preta na borda base: 6% do quadro
- Q140 (19:52): faixa preta na borda esquerda: 3% do quadro
- Q140 (19:52): faixa preta na borda direita: 3% do quadro
- Q142 (20:12): faixa preta na borda topo: 4% do quadro
- Q142 (20:12): faixa preta na borda base: 6% do quadro
- Q142 (20:12): faixa preta na borda esquerda: 3% do quadro
- Q142 (20:12): faixa preta na borda direita: 3% do quadro
- Q150 (21:22): faixa preta na borda topo: 4% do quadro
- Q150 (21:22): faixa preta na borda base: 6% do quadro
- Q150 (21:22): faixa preta na borda esquerda: 3% do quadro
- Q150 (21:22): faixa preta na borda direita: 3% do quadro
- Q158 (22:25): faixa preta na borda topo: 4% do quadro
- Q158 (22:25): faixa preta na borda base: 6% do quadro
- Q158 (22:25): faixa preta na borda esquerda: 3% do quadro
- Q158 (22:25): faixa preta na borda direita: 3% do quadro
- Q161 (22:56): faixa preta na borda topo: 4% do quadro
- Q161 (22:56): faixa preta na borda base: 6% do quadro
- Q161 (22:56): faixa preta na borda esquerda: 3% do quadro
- Q161 (22:56): faixa preta na borda direita: 3% do quadro

## Quadros

Q01=0:02, Q02=0:06, Q03=0:11, Q04=0:14, Q05=0:17, Q06=0:21, Q07=0:25, Q08=0:30, Q09=0:35, Q10=0:40, Q11=0:46, Q12=0:50, Q13=0:57, Q14=1:04, Q15=1:13, Q16=1:17, Q17=1:24, Q18=1:30, Q19=1:36, Q20=1:45, Q21=1:54, Q22=2:01, Q23=2:09, Q24=2:20, Q25=2:33, Q26=2:46, Q27=3:00, Q28=3:14, Q29=3:25, Q30=3:33, Q31=3:40, Q32=3:47, Q33=3:58, Q34=4:06, Q35=4:15, Q36=4:20, Q37=4:27, Q38=4:34, Q39=4:41, Q40=4:51, Q41=5:02, Q42=5:18, Q43=5:24, Q44=5:31, Q45=5:39, Q46=5:46, Q47=5:53, Q48=6:01, Q49=6:09, Q50=6:24, Q51=6:31, Q52=6:42, Q53=6:53, Q54=7:02, Q55=7:08, Q56=7:13, Q57=7:18, Q58=7:25, Q59=7:33, Q60=7:39, Q61=7:49, Q62=7:56, Q63=8:07, Q64=8:19, Q65=8:26, Q66=8:31, Q67=8:44, Q68=8:49, Q69=8:56, Q70=8:59, Q71=9:04, Q72=9:13, Q73=9:27, Q74=9:35, Q75=9:42, Q76=9:53, Q77=10:05, Q78=10:15, Q79=10:25, Q80=10:35, Q81=10:43, Q82=10:52, Q83=10:56, Q84=11:06, Q85=11:17, Q86=11:26, Q87=11:36, Q88=11:45, Q89=12:01, Q90=12:08, Q91=12:15, Q92=12:23, Q93=12:32, Q94=12:41, Q95=12:50, Q96=13:00, Q97=13:18, Q98=13:28, Q99=13:38, Q100=13:47, Q101=13:57, Q102=14:07, Q103=14:16, Q104=14:26, Q105=14:36, Q106=14:43, Q107=14:49, Q108=14:58, Q109=15:04, Q110=15:11, Q111=15:18, Q112=15:28, Q113=15:40, Q114=15:56, Q115=16:08, Q116=16:16, Q117=16:24, Q118=16:30, Q119=16:41, Q120=16:46, Q121=16:56, Q122=17:05, Q123=17:14, Q124=17:25, Q125=17:35, Q126=17:43, Q127=17:50, Q128=17:57, Q129=18:05, Q130=18:12, Q131=18:23, Q132=18:34, Q133=18:43, Q134=18:53, Q135=19:05, Q136=19:17, Q137=19:25, Q138=19:31, Q139=19:41, Q140=19:52, Q141=19:59, Q142=20:12, Q143=20:20, Q144=20:30, Q145=20:41, Q146=20:50, Q147=20:56, Q148=21:03, Q149=21:12, Q150=21:22, Q151=21:31, Q152=21:40, Q153=21:47, Q154=21:53, Q155=22:01, Q156=22:08, Q157=22:16, Q158=22:25, Q159=22:34, Q160=22:43, Q161=22:56, Q162=23:03, Q163=23:12, Q164=23:20, Q165=23:28, Q166=23:35, Q167=23:41, Q168=23:47, Q169=23:58
