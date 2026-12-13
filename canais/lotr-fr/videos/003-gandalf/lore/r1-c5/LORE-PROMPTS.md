# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 60 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.019 · 12/12/2026 21:27 · `tools/lore_check.py prompts`
- Resultado: passa 2 · corrigir 7 · bloqueio 1
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Rio Anduin
- Fichas recomendadas (entidade só de fundo, não bloqueia): Mindolluin, Mirkwood (Grande Floresta Verde / Grand'Peur), Scadufax (cavalo cinzento de Gandalf)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I116 | 4 | bloqueio | dol-guldur, gandalf, sauron | Dol Guldur: colina escura no sul da floresta sombria, com fortaleza e covas/subterrâneos; o prompt mostra só uma floresta genérica, sem colina nem fortaleza; Gandalf: a cena da narração não o mostra, mas o texto nomeia-o; se entrar na imagem, deve ser cinzento de chapéu azul alto e pontudo, de costas e pequeno, ou não aparecer; Sauron: presença apenas (sombra ou Olho de chama vermelha), sem forma; o prompt não mostra nada dele, o que é aceitável como presença sugerida; Ambiguidade de localização: 'dark forest close on the eastern bank' pode ser lido como Mirkwood, mas o texto fala de Dol Guldur 'trop près du fleuve', ou seja, a colina deve aparecer, não só a floresta; Rio Anduin não é nomeado no texto nem na ficha de Dol Guldur; o prompt não cita Anduin, então a cena fica sem identidade geográfica clara |
| I117 | 7 | corrigir | denethor, gandalf, minas-tirith | Esporão de rocha com a borda afiada voltada para leste (a ficha: 'its edge sharp as a ship keel facing east'), sem o qual a cena não reproduz o desenho da cidade; Esporão cortando todos os níveis, inclusive o primeiro: o livro diz que ele divide todos os círculos exceto o primeiro |
| I118 | 8 | corrigir | denethor, gandalf, minas-tirith | Denethor sem o bastão branco com castão dourado na mão (obrigatório visível da ficha denethor); o prompt só descreve a cadeira e o trono; Denethor sem a indicação de perfil distante ou de costas com rosto em sombra, exigida pela ficha para o canal |
| I119 | 6 | corrigir | denethor, gandalf, minas-tirith | Denethor sentado na cadeira de pedra negra sem adornos ao pé do trono vazio, com o bastão branco de castão dourado (o prompt diz só 'stone chair' e 'white staff', sem o trono vazio nem o castão nas indicações exatas); Gandalf não aparece no prompt: a narração cita Gandalf responder, mas a ficha exige figura cinzenta com chapéu azul alto e pontudo, capa cinza, cajado, barba branca, para que o gerador o identifique; Ambiente de Minas Tirith (Salão dos Reis, sete níveis e Mindolluin) não descrito, exigido pela ficha minas-tirith quando a cena se passa na cidade; Prompt diz 'proud old man of noble bearing' e 'long carved face', o que pode levar a close de rosto; a ficha pede rosto em sombra e perfil distante, o que o prompt já tem, mas 'carved face' sugere feição marcada e deve sair |
| I120 | 8 | passa | gandalf | — |
| I122 | 6 | corrigir | minas-tirith | Sete níveis de muralha de pedra branca encostados no Mindolluin, com a montanha escura atrás; Esporão de rocha em forma de quilha de navio apontando para leste; Torre branca alta no alto da cidade; Árvore branca morta com galhos quebrados, como descrita no Pátio da Fonte; O prompt descreve um pátio genérico sem cidade nem montanha atrás, que pode ser lido como qualquer castelo ou cidade (a ficha proíbe cidade em planície sem montanha) |
| I123 | 5 | corrigir | cirdan, gandalf, hobbits, mithlond, narya | Círdan ausente: a ficha de Mithlond exige, na cena da partida, Círdan alto, velho, de barba longa e olhos brilhantes, recebendo a comitiva no cais; Narya não aparece: a narração pede o anel levado abertamente, e a ficha exige a pedra vermelha visível na mão de Gandalf; Momento errado: a ficha descreve a partida no crepúsculo de outono ('In the twilight of autumn'), não no amanhecer; 'at dawn' (amanhecer) contraria a partida no crepúsculo/fim de tarde de outono descrita no livro; use dusk ou twilight |
| I124 | 6 | corrigir | narya | Narya só deve aparecer à vista na mão de Gandalf na cena dos Portos Cinzentos (3021) em diante; a cena dawn-by-the-sea sem contexto não deixa claro quem usa o anel nem o momento; Entrega original de Círdan a Gandalf de cinza nos Portos (c. TA 1000), se a cena for esse momento: Círdan alto, velho, barbado, entregando o anel; O prompt mostra um anel de pedra vermelha 'worn openly' sem situar o momento; se a cena for antes de 3021 (ex.: O Hobbit ou O Senhor dos Anéis antes dos Portos), contradiz a ficha, que diz que o anel ficava oculto até a partida; 'glowing softly' sugere brilho do anel; o livro só diz que a pedra era vermelha como fogo, sem brilho ou chamas, então evitar luz emanando do anel; 'an old man's hand in a white sleeve' não identifica quem é; sem a mão de Gandalf de branco na partida ou de cinza na entrega, a cena pode ser lida como outro personagem |
| I125 | 9 | passa | anneau-unique, gandalf, hobbits | — |
| I126 | 7 | corrigir | anneau-unique, gwaihir, hobbits, orodruin | Porta escura do Sammath Naur na parte alta do cone, no fim da estrada em espiral (ficha orodruin); Base de cinza da planície de Gorgoroth em volta do cone (ficha orodruin); Águias de aparência natural, grandes e distantes, como Gwaihir e os Grandes Águias (ficha gwaihir); o prompt já as traz, mas sem indicar que são de porte gigantesco; Nada proibido explícito. O prompt está fiel à ficha orodruin: cone, espiral, fogo, fumaça e rios de lava batem com o livro; A narração fala do Anel e das mãos mais fracas (Frodo e Sam); a imagem não mostra o Anel nem os hobbits, o que é livre, mas o prompt não deve sugerir cena de Gollum ou de ponte sobre lava |

## Cena I116 · bloqueio (4/10)

O rio, o entardecer e a névoa são neutros e não violam nada. Falta a colina escura de Dol Guldur (ficha dol-guldur: colina escura, fortaleza e subterrâneos) e a cena não deixa claro que a floresta é Mirkwood do sul; a narração fala de Sauron, que a ficha permite apenas como sombra ou Olho, e não de cena com Gandalf presente.

**Falta do obrigatório:**
- Dol Guldur: colina escura no sul da floresta sombria, com fortaleza e covas/subterrâneos; o prompt mostra só uma floresta genérica, sem colina nem fortaleza
- Gandalf: a cena da narração não o mostra, mas o texto nomeia-o; se entrar na imagem, deve ser cinzento de chapéu azul alto e pontudo, de costas e pequeno, ou não aparecer
- Sauron: presença apenas (sombra ou Olho de chama vermelha), sem forma; o prompt não mostra nada dele, o que é aceitável como presença sugerida

**Induz ao proibido / contradiz o livro:**
- Ambiguidade de localização: 'dark forest close on the eastern bank' pode ser lido como Mirkwood, mas o texto fala de Dol Guldur 'trop près du fleuve', ou seja, a colina deve aparecer, não só a floresta
- Rio Anduin não é nomeado no texto nem na ficha de Dol Guldur; o prompt não cita Anduin, então a cena fica sem identidade geográfica clara

**Sem ficha:** Rio Anduin, Mirkwood (Grande Floresta Verde / Grand'Peur) (fundo)

Prompt original:
```
A wide river flowing past reed beds at dusk, a dark forest close on the eastern bank, mist on the water; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A wide river (the Anduin) flowing past reed beds at dusk, on its eastern bank a dark hill rising bare above the dark trees of southern Mirkwood, a crumbling dark fortress with barred windows on its crest and pits opening at its foot, a faint shadow over the hilltop, mist on the water; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I117 · corrigir (7/10)

Certo: sete níveis de pedra clara encostados no Mindolluin, torre branca no topo e a proibição de rosto, texto e moldura. Errado: o esporão aparece como quilha de navio, mas não é dito que aponta para leste nem que deixa o primeiro círculo intacto (ficha minas-tirith). Denethor e Gandalf são citados na narração, mas não aparecem na imagem; isso é aceitável para um plano de estabelecimento, desde que a cena não sugira que estão visíveis.

**Falta do obrigatório:**
- Esporão de rocha com a borda afiada voltada para leste (a ficha: 'its edge sharp as a ship keel facing east'), sem o qual a cena não reproduz o desenho da cidade

**Induz ao proibido / contradiz o livro:**
- Esporão cortando todos os níveis, inclusive o primeiro: o livro diz que ele divide todos os círculos exceto o primeiro

**Sem ficha:** Mindolluin (fundo)

Prompt original:
```
Minas Tirith, a white stone city of seven walled tiers built against the flank of a great dark mountain (Mindolluin), with a huge spur of rock like a ship's keel cutting through all the tiers and the white citadel tower at the top (not a real-world castle or abbey), at dusk with a dark sky rolling in from the east; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Minas Tirith, a white stone city of seven walled tiers built against the flank of the dark mountain Mindolluin, with a huge spur of rock rising from the mountain like the keel of a ship, its sharp edge pointing east and cutting through the inner circles of the city while leaving the outermost first wall intact, and the white citadel tower at the top (not a real-world castle or abbey), at dusk with a dark sky rolling in from the east; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I118 · corrigir (8/10)

Está certo: o salão com monólitos de mármore negro, abóbada de ouro fosco, trono vazio sob dossel em forma de elmo coroado e a cadeira de pedra negra no degrau mais baixo seguem a ficha minas-tirith e o capítulo V.1. Gandalf como mago branco, de costas e pequeno, respeita a ficha gandalf após Moria. Falta descrever o bastão branco com castão dourado de Denethor e colocar o seu rosto em sombra, como pede a ficha denethor.

**Falta do obrigatório:**
- Denethor sem o bastão branco com castão dourado na mão (obrigatório visível da ficha denethor); o prompt só descreve a cadeira e o trono
- Denethor sem a indicação de perfil distante ou de costas com rosto em sombra, exigida pela ficha para o canal

Prompt original:
```
A great hall with monoliths of black marble, dull gold vaulting, and an empty high throne on a dais of many steps under a marble canopy shaped like a crowned helm; on the lowest step an old lord sits in a stone chair, black and unadorned, and Gandalf the White, an old man in gleaming white robes with snow-white hair and a white cloak, holding a staff, seen small and from behind, face not visible stands before him; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A great hall of Minas Tirith with monoliths of black marble rising to great capitals, dull gold vaulting far above in shadow, and an empty high throne on a dais of many steps under a marble canopy shaped like a crowned helm; on the lowest step an old lord sits in a plain stone chair, black and unadorned, his face in shadow and turned away, holding a white rod with a golden knob across his lap; before him stands Gandalf the White, an old man in gleaming white robes with snow-white hair and a white cloak, leaning on a staff, seen small and from behind, face not visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I119 · corrigir (6/10)

O prompt acerta o perfil distante de Denethor, a cadeira negra e o bastão branco, mas omite o trono vazio e o ambiente de Minas Tirith. Falta Gandalf visível (chapéu azul, capa cinza, barba branca), que a narração nomeia como interlocutor, e a expressão 'carved face' deve ser retirada para não sugerir close.

**Falta do obrigatório:**
- Denethor sentado na cadeira de pedra negra sem adornos ao pé do trono vazio, com o bastão branco de castão dourado (o prompt diz só 'stone chair' e 'white staff', sem o trono vazio nem o castão nas indicações exatas)
- Gandalf não aparece no prompt: a narração cita Gandalf responder, mas a ficha exige figura cinzenta com chapéu azul alto e pontudo, capa cinza, cajado, barba branca, para que o gerador o identifique
- Ambiente de Minas Tirith (Salão dos Reis, sete níveis e Mindolluin) não descrito, exigido pela ficha minas-tirith quando a cena se passa na cidade

**Induz ao proibido / contradiz o livro:**
- Prompt diz 'proud old man of noble bearing' e 'long carved face', o que pode levar a close de rosto; a ficha pede rosto em sombra e perfil distante, o que o prompt já tem, mas 'carved face' sugere feição marcada e deve sair

Prompt original:
```
Denethor, Steward of Gondor, a proud old man of noble bearing with a long carved face in shadow, seated in a black unadorned stone chair, seen in far profile, holding a white staff with a golden knob; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Denethor, Steward of Gondor, an old man of proud, kingly bearing with dark shadowed features, seated in a black unadorned stone chair on the lowest step of an empty throne dais, seen in far profile from behind, holding a white staff with a golden knob; in the foreground, a tall old wizard in a long grey cloak, a tall pointed blue hat, a long white beard and a silver scarf, leaning on a staff, seen from behind; inside the Hall of Kings of Minas Tirith, black marble columns rising to a dull gold vaulted ceiling, a high marble throne under a canopy shaped like a crowned helm, pale light from a high window; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I120 · passa (8/10)

O prompt descreve o Gandalf Branco como a ficha pede: vestes brancas reluzentes, cabelo branco como neve, cajado, visto de costas e pequeno, sem close de rosto. Não há chapéu cinza nem traço de Ian McKellen. A narração (N116) não nomeia lugar nem o senhor sentado, então o salão e a figura sentada são livres; se a cena for Denethor em Minas Tirith, a ficha dele e a da cidade precisarão entrar antes de gerar.

## Cena I122 · corrigir (6/10)

Acertou o Pátio da Fonte, a fonte e a árvore branca morta, que são o núcleo da ficha. Falta a identidade da cidade: sem o Mindolluin, as sete muralhas, o esporão em quilha e a torre branca, o gerador pode produzir qualquer pátio de pedra. A cena deve ser corrigida para mostrar Minas Tirith, sem inventar detalhes fora da ficha.

**Falta do obrigatório:**
- Sete níveis de muralha de pedra branca encostados no Mindolluin, com a montanha escura atrás
- Esporão de rocha em forma de quilha de navio apontando para leste
- Torre branca alta no alto da cidade
- Árvore branca morta com galhos quebrados, como descrita no Pátio da Fonte

**Induz ao proibido / contradiz o livro:**
- O prompt descreve um pátio genérico sem cidade nem montanha atrás, que pode ser lido como qualquer castelo ou cidade (a ficha proíbe cidade em planície sem montanha)

Prompt original:
```
A courtyard of white stone at dawn with a fountain and a withered dead white tree in the middle, a pale light rising on the horizon; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Inside the Citadel of the white walled city of Gondor, the Court of the Fountain at dawn: a paved courtyard of pale white stone, a fountain in the middle whose thin water falls back into a clear basin from a dead white tree with barren, broken, grey withered branches. Behind, the terraces of seven walls of pale stone climb the dark mass of Mount Mindolluin, its outthrust rock spur shaped like a ship's keel pointing east, with a tall white tower rising above the city. Pale light rising on the horizon, cold grey-gold dawn. Small figures seen only from behind, no close-up of any face; romantic 19th-century oil painting, painterly, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I123 · corrigir (5/10)

Acertos: navio branco no cais, Gandalf de branco de pé ao lado de um cavalo cinzento (não montado), Frodo de costas com pés peludos e descalços, e rostos fora de quadro. Erros: o cenário é amanhecer quando o livro pede crepúsculo de outono, falta Círdan no cais e falta a pedra vermelha de Narya na mão de Gandalf, que é o ponto central da narração.

**Falta do obrigatório:**
- Círdan ausente: a ficha de Mithlond exige, na cena da partida, Círdan alto, velho, de barba longa e olhos brilhantes, recebendo a comitiva no cais
- Narya não aparece: a narração pede o anel levado abertamente, e a ficha exige a pedra vermelha visível na mão de Gandalf
- Momento errado: a ficha descreve a partida no crepúsculo de outono ('In the twilight of autumn'), não no amanhecer

**Induz ao proibido / contradiz o livro:**
- 'at dawn' (amanhecer) contraria a partida no crepúsculo/fim de tarde de outono descrita no livro; use dusk ou twilight

**Sem ficha:** Scadufax (cavalo cinzento de Gandalf) (fundo)

Prompt original:
```
The Grey Havens at dawn: a white ship at a grey stone quay in a gulf between grey hills, a great grey horse on the quay and beside it Gandalf the White, an old man in gleaming white robes with snow-white hair and a white cloak, holding a staff, seen small and from behind, face not visible, waiting; Frodo, a small hobbit about three and a half feet tall with curly brown hair and bare hairy feet, plain waistcoat and breeches, seen from behind, walks toward him; all small; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The Grey Havens at twilight of late autumn: a white ship moored at a grey stone quay on the long grey firth of the Gulf of Lhun, grey hills and dark mountains rising around the water, pale grey sky with the last dim light of dusk. On the quay stands a great grey horse, and beside it Gandalf the White, a tall old wizard standing not mounted, in gleaming white robes and a white cloak, snow-white hair, holding a staff in one hand and on the other hand a ring with a red stone catching the fading light, seen small and from behind, face not visible. Beside them Cirdan, very tall, old, with a long grey beard and grey hair, seen from behind or in profile, face in shadow, his keen star-bright eyes suggested only by a faint glint. Frodo, a small hobbit about three and a half feet tall with curly brown hair, bare hairy feet, plain waistcoat and breeches, seen from behind, walks toward them along the stones. All figures small in the wide landscape; no close-up of any face; soft muted palette of grey, silver and white with a touch of red from the ring; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness.Gandalf the White
```

## Cena I124 · corrigir (6/10)

Acerta a pedra vermelha como fogo e a ausência de rosto, que respeita o estilo do canal. Erra ao mostrar o anel aberto e brilhando sem situar a cena: a ficha diz que Narya ficou oculto até os Portos Cinzentos em 3021 e que não é fonte de luz ou chamas. A narração (Narya le Grand, pedra vermelha) não contradiz a ficha.

**Falta do obrigatório:**
- Narya só deve aparecer à vista na mão de Gandalf na cena dos Portos Cinzentos (3021) em diante; a cena dawn-by-the-sea sem contexto não deixa claro quem usa o anel nem o momento
- Entrega original de Círdan a Gandalf de cinza nos Portos (c. TA 1000), se a cena for esse momento: Círdan alto, velho, barbado, entregando o anel

**Induz ao proibido / contradiz o livro:**
- O prompt mostra um anel de pedra vermelha 'worn openly' sem situar o momento; se a cena for antes de 3021 (ex.: O Hobbit ou O Senhor dos Anéis antes dos Portos), contradiz a ficha, que diz que o anel ficava oculto até a partida
- 'glowing softly' sugere brilho do anel; o livro só diz que a pedra era vermelha como fogo, sem brilho ou chamas, então evitar luz emanando do anel
- 'an old man's hand in a white sleeve' não identifica quem é; sem a mão de Gandalf de branco na partida ou de cinza na entrega, a cena pode ser lida como outro personagem

Prompt original:
```
Narya, the Ring of Fire: an old man's hand in a white sleeve wearing a gold ring set with a stone red as fire, worn openly, glowing softly in the dawn light by the sea, only the hand visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Narya, the Third Ring, Ring of Fire: the hand of Gandalf, old and sun-browned, in the grey traveling sleeve of the Grey Havens, bare-fingered except for a plain gold ring whose single setting holds a deep red ruby the colour of fire, the stone catching the pale dawn light from the sea; the ring worn openly for the first time, the hand resting on a grey stone quay at the Grey Havens, white ships and grey water behind, misty low sky over the sea; only the hand and sleeve visible, no close-up of any face, figures small or absent; no glow or flame emanating from the ring; romantic 19th-century oil painting, dramatic soft dawn light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I125 · passa (9/10)

Gandalf está fiel à ficha: manto longo cinza, chapéu alto e pontudo azul (não cinza), cachecol prateado, barba branca longa, botas pretas enormes e cajado, tudo visto de costas, sem rosto. Os hobbits aparecem pequenos, sem barba e sem rosto visível, o que respeita a ficha; o anel só é nomeado na narração e não aparece na imagem, então não precisa de descrição. O prompt é passável como está.

## Cena I126 · corrigir (7/10)

O cone vulcânico, a estrada em espiral, a fumaça e os rios de fogo estão corretos e batem com a ficha orodruin (RotK VI.2-3). Falta a porta escura do Sammath Naur na encosta alta, que é o ponto da destruição do Anel, e a planície de cinza de Gorgoroth na base. As águias já estão no prompt e a ficha gwaihir cobre o caso, mas convém deixá-las gigantescas e distantes, sem traço de fênix ou dragão.

**Falta do obrigatório:**
- Porta escura do Sammath Naur na parte alta do cone, no fim da estrada em espiral (ficha orodruin)
- Base de cinza da planície de Gorgoroth em volta do cone (ficha orodruin)
- Águias de aparência natural, grandes e distantes, como Gwaihir e os Grandes Águias (ficha gwaihir); o prompt já as traz, mas sem indicar que são de porte gigantesco

**Induz ao proibido / contradiz o livro:**
- Nada proibido explícito. O prompt está fiel à ficha orodruin: cone, espiral, fogo, fumaça e rios de lava batem com o livro
- A narração fala do Anel e das mãos mais fracas (Frodo e Sam); a imagem não mostra o Anel nem os hobbits, o que é livre, mas o prompt não deve sugerir cena de Gollum ou de ponte sobre lava

Prompt original:
```
A grey volcanic cone with a winding road spiralling up its sides, erupting with fire and smoke against a dark sky, rivers of fire on its slopes, great eagles flying in the distance; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A grey volcanic cone of Orodruin, Mount Doom, rising high and broad over an ash-grey plain of Gorgoroth, its reeking summit wreathed in dark smoke and low cloud, a winding road cut in spirals up its flanks to a dark door in the upper cone, the door of Sammath Naur, the Mountain of Fire; rivers of molten rock pouring from fissures in its slopes, glowing red and orange, smouldering ash drifting in the air; under a dark brooding sky, a vast shadow hanging over the land; in the far distance, great brown and golden eagles of natural appearance, enormous in scale, flying high over the ash plain; the figures tiny, seen from behind or in profile, no close-up of any face; romantic 19th-century oil painting, dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```
