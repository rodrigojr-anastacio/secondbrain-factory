# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.020 · 12/12/2026 21:35 · `tools/lore_check.py prompts`
- Resultado: passa 3 · corrigir 6 · bloqueio 1
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Bilbo Baggins
- Fichas recomendadas (entidade só de fundo, não bloqueia): Montanhas Sombrias (Misty Mountains), servos de Dol Guldur (vigias encapuzados)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I095 | 7 | corrigir | anduin, champs-aux-iris, mirkwood, saroumane | Rio muito largo: o prompt diz só 'a great river'; o Anduin precisa aparecer como rio amplo, de vale aberto.; Floresta escura descrita como Mirkwood: troncos enormes e retorcidos, hera, líquen, folhas escuras, sob copa fechada, luz esverdeada fraca.; Posição da floresta: pela ficha, Mirkwood fica a leste e os Campos de Lis também ficam na margem leste, então a floresta não está 'do outro lado do rio'. Deve aparecer atrás do pântano, a leste.; 'Dark forest on the far side' sugere floresta na margem oposta, o que contradiz a geografia da ficha anduin/champs-aux-iris.; Vestes brancas e cabelo/barba 'long white' são canônicos só antes de 3018 (a ficha de Saruman marca o branco liso como anterior à traição). A cena é sem data, então o prompt deve fixar que é antes de 3018, para não criar incoerência com as vestes multicoloridas de Orthanc. |
| I096 | 6 | corrigir | dol-guldur, mirkwood, sauron | Colina escura no sul da floresta sombria (Mirkwood): árvores escuras e teias, a fortaleza descrita como colina escura, sem ruína élfica clara.; Presença de Sauron só como sombra ou escuridão viva em Dol Guldur (Terceira Era), sem figura nem rosto.; 'Bright white light breaking over' a fortress é luz clara e triunfal, contrária à atmosfera de sombra e medo da ficha de Dol Guldur.; 'Dark fortress on a bare hill' sem floresta sombria de Mirkwood fica genérico; a colina nua (Amon Lanc) é aceitável, mas a floresta escura ao redor é obrigatória. |
| I097 | 7 | corrigir | barad-dur, gandalf, sauron | Gandalf não aparece no prompt, mas a narração o cita como contexto; não é obrigatório visível, então isso não bloqueia; 'a great lidless eye of red fire' em 'black tower' pode induzir o Olho entre chifres do filme se for lido como sobre o topo da torre; a ficha pede o Olho acima da torre, sem chifres, e isso já está parcialmente certo mas precisa ser explícito |
| I098 | 9 | passa | anneau-unique, hobbits, nains | — |
| I100 | 6 | bloqueio | hobbits | Bilbo Baggins é o personagem central da narração (N096) e não tem ficha; o prompt mostra apenas 'a small hobbit', sem identificá-lo como Bilbo; Túneis sob as Montanhas Sombrias: o prompt diz 'under the mountains' sem indicar as Montanhas Sombrias; Nenhum elemento proibido explícito; a ficha de hobbits é respeitada (altura, pés descalços e peludos, sem barba, sem close de rosto) |
| I101 | 8 | passa | anneau-unique | — |
| I102 | 6 | corrigir | bag-end, gandalf, hobbits | Gandalf de costas, de chapéu azul alto e pontudo, capa longa cinza e cajado, fechando as venezianas (a narração descreve essa ação e o prompt a omite); Frodo pequeno, de pés descalços e cabelo castanho encaracolado, presente na cena (a narração o cita e lhe entrega o Anel); Porta redonda verde com maçaneta de latão no centro, se a toca for mostrada a partir do corredor (obrigatório da ficha bag-end) |
| I103 | 9 | passa | anneau-unique, bag-end, gandalf, hobbits | — |
| I108 | 7 | corrigir | gandalf, nienna, valinor | Casa de Nienna isolada, com janelas olhando para fora das muralhas do mundo sobre mar escuro e estrelas (presente, mas sem a parede do mundo explícita); Olórin como figura de luz suave sem rosto, sem chapéu azul nem cajado (ok no prompt, mas falta indicar que ele ainda não é o velho de chapéu); Ambiente de Valinor reconhecível (Lórien/Irmo) ou ao menos a luz e geografia da região oeste de Valinor junto aos Salões de Mandos; Olórin como 'the Maia who would one day become Gandalf' pode levar o gerador a pintar o mago de chapéu/barba; o prompt deve apenas mostrá-lo como luz sem forma definida; Nienna 'a tall woman of sorrow in grey robes and hood' sugere figura humana de feição definida; aceitável só se sem rosto e sem traço de deusa grega; Nome 'Olórin' em inglês com 'Gandalf' no texto pode gerar identificação com a aparência de filme |
| I109 | 6 | corrigir | bag-end, hobbits | Narração fala de Frodo carregando o fardo e da paciência de Sam, mas o prompt mostra um hobbit solitário; a cena deveria mostrar Frodo com Sam ao lado, ambos hobbits de pés descalços e pelo castanho.; Hobbit sozinho na partida contradiz a narração (Frodo com Sam). Pela minha memória do livro (FotR I.3, não coberta pela ficha), Frodo deixa Bag End acompanhado de Sam, não sozinho.; Crepúsculo (dusk) não é confirmado pelo livro na partida; trate a luz como livre, sem assumir o horário. |

## Cena I095 · corrigir (7/10)

Acerta o essencial: juncos e íris amarelas (Campos de Lis), vigias encapuzados e Saruman visto de costas, sem rosto, o que respeita a ficha de Saruman. Erra na geografia (floresta do outro lado do rio, quando Mirkwood fica a leste do Anduin e os Campos de Lis na mesma margem) e não descreve o rio como muito largo nem a floresta como Mirkwood.

**Falta do obrigatório:**
- Rio muito largo: o prompt diz só 'a great river'; o Anduin precisa aparecer como rio amplo, de vale aberto.
- Floresta escura descrita como Mirkwood: troncos enormes e retorcidos, hera, líquen, folhas escuras, sob copa fechada, luz esverdeada fraca.
- Posição da floresta: pela ficha, Mirkwood fica a leste e os Campos de Lis também ficam na margem leste, então a floresta não está 'do outro lado do rio'. Deve aparecer atrás do pântano, a leste.

**Induz ao proibido / contradiz o livro:**
- 'Dark forest on the far side' sugere floresta na margem oposta, o que contradiz a geografia da ficha anduin/champs-aux-iris.
- Vestes brancas e cabelo/barba 'long white' são canônicos só antes de 3018 (a ficha de Saruman marca o branco liso como anterior à traição). A cena é sem data, então o prompt deve fixar que é antes de 3018, para não criar incoerência com as vestes multicoloridas de Orthanc.

**Sem ficha:** servos de Dol Guldur (vigias encapuzados) (fundo)

Prompt original:
```
A wide marshland of tall reeds and yellow irises on the bank of a great river at dusk, a dark forest on the far side, a few cloaked watchers searching among the pools, and far away on a low rise Saruman the White, a tall old wizard in white robes with long white hair and beard, seen from behind or in far profile, face not visible, watching; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A wide marshland of tall reeds and clumps of yellow irises on the eastern bank of a very broad river, the Anduin, at dusk, its far western shore lost in distant dim mountains; a few cloaked watchers in dark hooded cloaks searching among the shallow pools and reed channels; behind the marsh to the east, a dark dense forest of huge gnarled trunks, twisted branches, ivy and lichen hanging down, leaves dark and long, almost no light under the canopy; on a low rise above the marsh, seen from behind or in far profile with the face not visible, Saruman the White, a tall old wizard in plain white robes with long white hair and beard, standing still and watching; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I096 · corrigir (6/10)

Está certo a colina escura cercada de floresta e a fuga da escuridão, que lembra a presença de Sauron como sombra. O prompt, porém, mostra luz branca estourando sobre a fortaleza, o que contraria o tom de medo do livro (a expulsão de 2941 é um alívio silencioso, não um espetáculo), e não descreve as covas nem a floresta de Mirkwood como o livro a mostra.

**Falta do obrigatório:**
- Colina escura no sul da floresta sombria (Mirkwood): árvores escuras e teias, a fortaleza descrita como colina escura, sem ruína élfica clara.
- Presença de Sauron só como sombra ou escuridão viva em Dol Guldur (Terceira Era), sem figura nem rosto.

**Induz ao proibido / contradiz o livro:**
- 'Bright white light breaking over' a fortress é luz clara e triunfal, contrária à atmosfera de sombra e medo da ficha de Dol Guldur.
- 'Dark fortress on a bare hill' sem floresta sombria de Mirkwood fica genérico; a colina nua (Amon Lanc) é aceitável, mas a floresta escura ao redor é obrigatória.

Prompt original:
```
A great burst of white light breaking over a dark fortress on a bare hill rising out of a dense dark forest, the darkness fleeing from the hill eastward like smoke, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A dark hill rising bare above a dense forest of gnarled, ivy-choked dark trees in the southern Mirkwood, its stone fortress half-hidden in the shadow of the hill with low dark entrances and pits, a black cloud hanging over the fir trees at its base; at the hour of dawn a pale, cold light barely touches the stone top while the shadow lifts from the hill and drifts eastward like smoke over the trees, the dark presence fading away into the sky, faint and without any figure or face; seen from far away, a lone traveler's path winding through the trees; romantic 19th-century oil painting, muted greens, blacks and grey-blue, no text, no letters, no frame, no blood, no film or actor likeness, no face shown
```

## Cena I097 · corrigir (7/10)

Barad-dûr está bem descrita, com a coroa de ferro, os pináculos e a torre negra, o que é fiel ao capítulo 'Mount Doom'. Falta deixar claro que o Olho aparece entre as nuvens, sem cair sobre a torre, e que não há chifres; a cena também não mostra a relação de Gandalf com o que a narração diz, mas isso é contexto e não obrigatório visível.

**Falta do obrigatório:**
- Gandalf não aparece no prompt, mas a narração o cita como contexto; não é obrigatório visível, então isso não bloqueia

**Induz ao proibido / contradiz o livro:**
- 'a great lidless eye of red fire' em 'black tower' pode induzir o Olho entre chifres do filme se for lido como sobre o topo da torre; a ficha pede o Olho acima da torre, sem chifres, e isso já está parcialmente certo mas precisa ser explícito

Prompt original:
```
Barad-dûr, an immense black fortress of many towers and battlements on a spur of dark mountains, its topmost tower crowned with cruel pinnacles like an iron crown, under ash-grey skies (no single thin tower), being raised again, iron scaffolds and fires all around; a great lidless eye of red fire seen only as a distant glowing presence in dark clouds above a black tower, no body, no figure; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Barad-dûr, an immense black fortress of many towers and battlements on a spur of dark mountains, its topmost tower crowned with cruel pinnacles like an iron crown, rising blacker than the shadows around it under ash-grey skies, being raised again, with iron scaffolds and smoke rising from fires all around the walls; far above the fortress, in dark clouds, a great lidless eye of red fire glows as a distant presence, no horns, no body, no figure; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I098 · passa (9/10)

Certo: o hobbit é pequeno, descalço, com pés grandes cobertos de pelo castanho encaracolado, visto de costas e sem rosto, como pede a ficha hobbits; o anel é de ouro liso, sem gravação, como pede a ficha anneau-unique. A narração menciona os anões, mas a cena não os mostra, o que é coerente com o texto. Sem problemas de cânone; a ficha hobbits cobre Bilbo como membro da espécie, então não é preciso ficha própria para ele.

## Cena I100 · bloqueio (6/10)

A figura respeita a ficha de hobbits: pequena, descalça, pés peludos, de costas, sem close de rosto. Falta a identificação de Bilbo Baggins, personagem central da cena sem ficha no índice, e o cenário das Montanhas Sombrias, que a narração nomeia.

**Falta do obrigatório:**
- Bilbo Baggins é o personagem central da narração (N096) e não tem ficha; o prompt mostra apenas 'a small hobbit', sem identificá-lo como Bilbo
- Túneis sob as Montanhas Sombrias: o prompt diz 'under the mountains' sem indicar as Montanhas Sombrias

**Induz ao proibido / contradiz o livro:**
- Nenhum elemento proibido explícito; a ficha de hobbits é respeitada (altura, pés descalços e peludos, sem barba, sem close de rosto)

**Sem ficha:** Bilbo Baggins, Montanhas Sombrias (Misty Mountains) (fundo)

Prompt original:
```
A tiny silhouette of a small hobbit about three feet tall with curly brown hair and large bare feet covered in curly brown hair, walking through a vast dark stone tunnel under the mountains toward a faint distant light, seen from behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Bilbo Baggins, a small hobbit about three feet tall with curly brown hair, bare feet covered in curly brown hair, no beard, dressed in simple muted country clothes of the Shire, a small pack on his back, seen from behind as a small figure in profile silhouette; he walks alone through a vast dark tunnel of rough grey stone carved deep inside the Misty Mountains, roots and rock ledges along the damp floor, a faint distant light far ahead at the end of the passage; no close-up of any face; romantic 19th-century oil painting, dramatic chiaroscuro, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I101 · passa (8/10)

Certo: o anel é de ouro liso, sem pedra e sem gravação visível, como manda a ficha do Um Anel, e a cena mostra só a mão, sem rosto. A figura do 'velho' não é nomeada; o manto cinzento combina com Gandalf (ficha gandalf), mas a cena não diz quem é, e isso é aceitável. Se a intenção for Gandalf em Bag End, vale nomeá-lo no prompt, já que o texto de Bilbo se passa num túnel, não numa mão.

## Cena I102 · corrigir (6/10)

Acerta a sala de toca de hobbit por dia, com venezianas fechadas por fora, cortinas puxadas e luz em frestas, como pede a ficha bag-end. Falta a presença de Gandalf e de Frodo, que a narração coloca na ação de fechar as cortinas e entregar o Anel; a cena fica vazia e não mostra o que o texto descreve. Não há nada proibido: não há noite nem lareira forte, nem tetos de castelo.

**Falta do obrigatório:**
- Gandalf de costas, de chapéu azul alto e pontudo, capa longa cinza e cajado, fechando as venezianas (a narração descreve essa ação e o prompt a omite)
- Frodo pequeno, de pés descalços e cabelo castanho encaracolado, presente na cena (a narração o cita e lhe entrega o Anel)
- Porta redonda verde com maçaneta de latão no centro, se a toca for mostrada a partir do corredor (obrigatório da ficha bag-end)

Prompt original:
```
A cosy hobbit study inside a hill by day: panelled wooden walls, a round window with its shutters closed from outside and the curtains drawn, thin lines of sunlight at the edges, an armchair, a pipe on a table; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A cosy hobbit study inside a hill by morning: panelled wooden walls of warm honey-coloured wood, a round window with its wooden shutters closed from outside and heavy cream curtains drawn, thin lines of pale sunlight cutting through the edges of the shutters, an armchair, a pipe and a small round table; at the far end of the room a tube-shaped hall with a perfectly round green door with a shiny yellow brass knob in the exact middle; in the middle distance, seen from behind, an old wizard in a tall pointed blue hat, a long grey cloak and a silver scarf, leaning on a staff while he closes the shutters, and beside him a small hobbit with bare feet and curly brown hair; no close-up of any face; romantic 19th-century oil painting, dramatic chiaroscuro, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I103 · passa (9/10)

Está certo: cena diurna com persianas fechadas e cortinas puxadas, como no SdA I.2; Gandalf com chapéu azul alto e pontudo, capa cinza, cachecol prateado, barba branca e botas pretas, sem rosto visível; Frodo pequeno, descalço, de pés peludos, sem barba; anel de ouro liso sem gravação, conforme a ficha. A porta redonda verde da toca não aparece no plano, o que não reprova a cena, pois o estudo é um interior. Nenhum detalhe de filme foi detectado.

## Cena I108 · corrigir (7/10)

A cena está fiel no essencial: Nienna sozinha, de costas, junto à janela, sem close de rosto, e Olórin como luz silenciosa, como manda a ficha. O prompt precisa, porém, de descrever a casa com janelas voltadas para fora das muralhas do mundo e de evitar que Olórin pareça já o Gandalf de chapéu, e a cena deve citar Valinor (ficha de Valinor, região oeste junto aos Salões de Mandos) para o cenário ficar visualmente coerente.

**Falta do obrigatório:**
- Casa de Nienna isolada, com janelas olhando para fora das muralhas do mundo sobre mar escuro e estrelas (presente, mas sem a parede do mundo explícita)
- Olórin como figura de luz suave sem rosto, sem chapéu azul nem cajado (ok no prompt, mas falta indicar que ele ainda não é o velho de chapéu)
- Ambiente de Valinor reconhecível (Lórien/Irmo) ou ao menos a luz e geografia da região oeste de Valinor junto aos Salões de Mandos

**Induz ao proibido / contradiz o livro:**
- Olórin como 'the Maia who would one day become Gandalf' pode levar o gerador a pintar o mago de chapéu/barba; o prompt deve apenas mostrá-lo como luz sem forma definida
- Nienna 'a tall woman of sorrow in grey robes and hood' sugere figura humana de feição definida; aceitável só se sem rosto e sem traço de deusa grega
- Nome 'Olórin' em inglês com 'Gandalf' no texto pode gerar identificação com a aparência de filme

Prompt original:
```
Nienna, a tall woman of sorrow in grey robes and hood, seen from behind at a window of her lonely house that looks outward from the walls of the world onto dark seas and stars, and beside her Olórin, the Maia who would one day become Gandalf, shown only as a tall figure of soft silver-grey light, listening; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A tall woman in plain grey mourning robes and a grey hood, seen from behind, standing at a window of a solitary stone house set apart at the western edge of Valinor, its window opening outward beyond the great walls of the world onto a dark sea under a field of pale stars; beside her, a tall figure made only of soft silver-grey light, without face, hat or staff, listening, the Maia Olórin before he became Gandalf; no close-up of any face; quiet pale light, muted grey and silver palette; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I109 · corrigir (6/10)

Certo: a porta redonda verde com maçaneta de latão no centro, cravada na colina, segue a ficha bag-end, e os hobbits de pequena estatura, pés grandes e peludos e sem rosto em close seguem a ficha hobbits. Errado: a narração trata de Frodo e Sam, mas o prompt mostra um hobbit sozinho, o que contradiz a cena de partida (memória do livro, não coberta pela ficha).

**Falta do obrigatório:**
- Narração fala de Frodo carregando o fardo e da paciência de Sam, mas o prompt mostra um hobbit solitário; a cena deveria mostrar Frodo com Sam ao lado, ambos hobbits de pés descalços e pelo castanho.

**Induz ao proibido / contradiz o livro:**
- Hobbit sozinho na partida contradiz a narração (Frodo com Sam). Pela minha memória do livro (FotR I.3, não coberta pela ficha), Frodo deixa Bag End acompanhado de Sam, não sozinho.
- Crepúsculo (dusk) não é confirmado pelo livro na partida; trate a luz como livre, sem assumir o horário.

Prompt original:
```
a small hobbit about three feet tall with curly brown hair and large bare feet covered in curly brown hair, setting out alone along a green lane at autumn dusk with a heavy pack on his back, behind him a perfectly round green door with a brass knob in the middle set in a hill; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting of two small hobbits, about three feet tall, seen from behind in three-quarter view, walking together down a green lane in the Shire, Frodo in front with a heavy brown pack on his back, Sam beside him with a small bundle, both with large bare feet covered in curly brown hair and no shoes, no beards, faces turned away and not visible. Behind them, set into a grassy round hill, a perfectly round green door with a shiny brass knob in the exact middle. Soft autumn light, golden and muted, hedgerows and rolling green fields, no close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness.
```
