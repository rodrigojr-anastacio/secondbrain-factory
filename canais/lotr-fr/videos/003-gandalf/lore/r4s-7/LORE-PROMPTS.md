# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-sonnet-5-5` (API) · custo US$ 0.198 · 12/12/2026 21:40 · `tools/lore_check.py prompts`
- Resultado: passa 0 · corrigir 6 · bloqueio 1
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Bilbo Baggins
- Fichas recomendadas (entidade só de fundo, não bloqueia): Ered Lithui, Montanhas Sombrias (Misty Mountains), Mordor

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I097 | 7 | corrigir | barad-dur, gandalf, sauron | Barad-dûr: a ficha pede a fortaleza também como colossal, com pináculos cruéis e coroa de ferro; o prompt faz isso, mas a coroa de ferro é só comparação e a cena não a mostra como forma concreta; Olho de Sauron: a ficha pede um Olho de chama vermelha acima da torre, e o prompt o põe em nuvens 'far above', sem ligação clara com a torre; O Olho é descrito como 'great lidless eye', e 'lidless' mais 'great' tende a gerar o olho gigante pousado no topo da torre, que é o desenho do filme; falta dizer que não é um olho sólido sobre a torre nem fica entre chifres; A narração diz 'Sauron a changé d'adresse', mas o prompt sugere uma reconstrução em andamento ('being raised again, with iron scaffolds'). Andaimes de ferro são invenção do prompt. O livro não descreve a reconstrução assim, então é livre, mas pode gerar uma obra em construção artificial em vez da fortaleza já erguida e ameaçadora; A narração menciona Gandalf, mas o prompt não o mostra. Isso é aceitável, pois a cena é sobre Sauron; não induz proibido |
| I100 | 7 | bloqueio | hobbits | Rosto bondoso e proporção gorducha de hobbit não indicados (só 'small'); pés peludos estão cobertos, mas a robustez não; Escuridão total dos túneis: o livro diz que Bilbo andava no escuro absoluto, sem luz visível; 'faint distant light far ahead at the end of the passage' contradiz o livro: Bilbo está perdido na escuridão total, tateando a parede, sem luz à frente até ver o brilho da Sting ou a saída; a luz no fim sugere cena de saída/filme; Casaco verde e colete amarelo: em 2941 Bilbo saiu de casa às pressas e usava roupas de viagem emprestadas dos anões (capuz e capa verde-escuro); colete amarelo e casaco verde brilhante são do Condado, aceitável como cor mas não cravar 'bright'; Falta Sting: em 2941 nos túneis Bilbo tinha a espada élfica (que brilha azul quando há orcs por perto) e, antes de Gollum, a espada ainda não brilhava; cena de 'perdido' fica fiel sem luz |
| I102 | 7 | corrigir | bag-end, gandalf, hobbits | Gandalf: barba branca longa (até a cintura) e sobrancelhas espessas além da aba, não descritas; botas pretas enormes não aparecem; Hobbit: pés grandes cobertos de pelo castanho encaracolado (o prompt diz só 'bare feet'); sem barba; Jardim lá fora: fora da sala escura, mas o prompt não indica o jardim nem a luz da manhã nas frestas, que fica só em 'thread of daylight'; Toca: o prompt não pede teto baixo e arredondado, só paredes com painéis; A porta redonda verde no 'far end of the room' mistura o estúdio com o corredor de entrada; no livro a sala é um escritório em Bag End e a porta fica no hall, o que ainda é aceitável como fundo, mas a colocação precisa ser lógica; Gandalf 'closes the shutters' de dentro da sala: a ficha diz que as venezianas são fechadas por fora (closed the shutters outside the window) e as cortinas puxadas por dentro; o prompt já mostra venezianas fechadas por fora, mas faz Gandalf fechá-las de dentro, o que se contradiz; Nenhum chapéu cinza nem Narya aparecem; nada proibido de filme |
| I109 | 7 | corrigir | bag-end, hobbits | Porta de Bag End: o prompt a coloca num morro redondo ao lado da estrada, sem descrever janelas redondas e o aconchego de toca; a porta precisa estar de frente e visível, não atrás dos hobbits como cenário solto; Roupas em cores vivas (amarelo e verde) típicas dos hobbits do Condado, em vez de roupa indefinida; Rosto bondoso e proporção gorducha: com os rostos virados, o corpo robusto e rechonchudo precisa ser descrito; A cena reúne Frodo e Sam saindo de Bag End no Condado, mas a narração (N104) trata da piedade e da paciência diante do fardo do Anel, ou seja, de Frodo carregando o Anel (Orodruin/viagem). Isso não contradiz o livro de forma direta, mas a mochila 'pesada' de Frodo e a paisagem outonal podem sugerir a partida de Bag End em setembro; o livro tem Frodo partindo com Sam no outono, o que é aceitável.; A porta 'em morro gramado' atrás deles sugere que Bag End fica à beira da estrada rural; no livro a toca fica em Bagshot Row/Bag End, no alto da Colina, com um jardim, o que não é proibido mas deve ser claro. |
| I111 | 6 | corrigir | isengard, istari, orthanc, saroumane, sauron | Isengard: muralha circular de rocha negra saindo da montanha, planície em forma de tigela ao redor de Orthanc (o prompt diz só 'rocky ring' e 'plain'); Orthanc: janela com balcão de grades de ferro acima da porta; Saruman: vestes que cintilam e mudam de cor, não branco liso (ficha: 3018 'of many colours'); Orthanc: as arestas vivas devem vir com o brilho 'como molhada'; Saruman em 'white robes that shimmer' de pé no topo: a ficha dá o branco liso só antes da traição, e a narração ('le Blanc', chefe dos Istari) fala do período anterior. Nesse período Isengard ainda era verde, mas o prompt descreve um anel rochoso numa planície árida, o que é incoerente; Isengard sem muralha circular e sem coerência de época: o 'rocky ring' é vago e pode virar um cenário genérico; Risco de torre do filme: pináculo esguio com coroa de garras, se os quatro chifres não forem bem especificados |
| I112 | 5 | corrigir | istari, orthanc, palantir, saroumane, sauron | Orthanc: pedra negra brilhante "como molhada", quatro pilares facetados fundidos, quatro chifres no topo; "black tower" sozinho viraria a torre do filme ou uma torre qualquer; Saruman: cabelo e barba brancos com mechas negras perto dos lábios e das orelhas, alto porte; a veste é só "branca", sem a cintilação de muitas cores; Anel no dedo (Saruman em 3018); Veste branca lisa e barba toda branca, como o figurino do filme (ficha saroumane, proibido); Cena situada sem data: a narração fala de 2851 e do estudo sobre Sauron, mas o prompt crava só o branco liso, sem a cintilação de muitas cores de 3018; "Black tower" genérica pode induzir ao design de pináculo do filme ou a Barad-dûr (proibido na ficha orthanc) |
| I116 | 6 | corrigir | anduin, dol-guldur, mirkwood, saroumane | Dol Guldur: colina escura com fortaleza e covas/subterrâneos, nuvem negra sobre a colina; o prompt só dá uma silhueta vaga e escreve o nome entre parênteses; Mirkwood no sul: abetos escuros, colina pedregosa (ficha mirkwood, trecho de Dol Guldur); Mirkwood: teias grossas entre as árvores, mas nunca atravessando a trilha; Coerência com a narração: N112 diz que Saruman procurava o Anel perto do Anduin, e o prompt não mostra nem pode mostrar Saruman; a imagem deve apenas sugerir a proximidade entre Dol Guldur e o rio, sem figura de Saruman; O nome "Dol Guldur" escrito entre parênteses no prompt pode virar texto na imagem, o que contradiz a regra de nenhum texto; Dol Guldur está no sul da floresta, não na margem de frente para o rio; o ponto de vista precisa deixar claro que o rio corre ao longo da floresta e que a colina fica mais ao sul, não em outro lugar |

## Cena I097 · corrigir (7/10)

A ficha de Barad-dûr pede fortaleza negra, colossal, de muitas torres, com pináculos cruéis e coroa de ferro na torre mais alta, e o prompt cobre isso. O risco está no Olho: pela ficha de Sauron, na Terceira Era ele é só presença, chama vermelha entre as nuvens, sem olho gigante pousado na torre e sem chifres. Convém descrevê-lo como um fulgor de fogo vermelho em fenda (a 'flame of red, the flicker of a piercing Eye' de RotK VI.3), sem a forma de olho sólido grande, e fechar o prompt contra a torre fina de chifres do filme.

**Falta do obrigatório:**
- Barad-dûr: a ficha pede a fortaleza também como colossal, com pináculos cruéis e coroa de ferro; o prompt faz isso, mas a coroa de ferro é só comparação e a cena não a mostra como forma concreta
- Olho de Sauron: a ficha pede um Olho de chama vermelha acima da torre, e o prompt o põe em nuvens 'far above', sem ligação clara com a torre

**Induz ao proibido / contradiz o livro:**
- O Olho é descrito como 'great lidless eye', e 'lidless' mais 'great' tende a gerar o olho gigante pousado no topo da torre, que é o desenho do filme; falta dizer que não é um olho sólido sobre a torre nem fica entre chifres
- A narração diz 'Sauron a changé d'adresse', mas o prompt sugere uma reconstrução em andamento ('being raised again, with iron scaffolds'). Andaimes de ferro são invenção do prompt. O livro não descreve a reconstrução assim, então é livre, mas pode gerar uma obra em construção artificial em vez da fortaleza já erguida e ameaçadora
- A narração menciona Gandalf, mas o prompt não o mostra. Isso é aceitável, pois a cena é sobre Sauron; não induz proibido

**Sem ficha:** Mordor (fundo), Ered Lithui (fundo)

Prompt original:
```
Barad-dûr, an immense black fortress of many towers and battlements on a spur of dark mountains, its topmost tower crowned with cruel pinnacles like an iron crown, rising blacker than the shadows around it under ash-grey skies, being raised again, with iron scaffolds and smoke rising from fires all around the walls; far above the fortress, in dark clouds, a great lidless eye of red fire glows as a distant presence, no horns, no body, no figure; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Barad-dûr, an immense black fortress of iron and basalt, many towers and battlements piled on a spur of dark mountains in Mordor, vaster than any castle, its topmost tower crowned with cruel jagged pinnacles shaped like a spiked iron crown, rising blacker than the vast shadows around it under heavy ash-grey skies; the fortress stands mighty and rebuilt, with a few small iron cranes and thin smoke rising from forges and fires along the lower walls; far above and behind the tower, in the dark clouds, a faint distant stab of red flame, the flicker of a piercing Eye, a slit of glowing fire seen only as a presence in the clouds, not a large solid eyeball resting on the tower, no horns, no thin single spire, no body, no figure; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I100 · bloqueio (7/10)

A ficha dos hobbits é respeitada (pequeno, descalço com pelo encaracolado, sem barba, sem close). O erro é a luz distante no fim do túnel: no livro Bilbo está perdido no escuro, tateando a parede de pedra, com a espada élfica na mão e o anel ainda no bolso (ele o encontra ali). Bilbo e a ficha de Bilbo individual não existem no índice, mas ele é coberto pela ficha dos hobbits (a ficha cita só Frodo/Sam, então uso memória do livro para Bilbo).

**Falta do obrigatório:**
- Rosto bondoso e proporção gorducha de hobbit não indicados (só 'small'); pés peludos estão cobertos, mas a robustez não
- Escuridão total dos túneis: o livro diz que Bilbo andava no escuro absoluto, sem luz visível

**Induz ao proibido / contradiz o livro:**
- 'faint distant light far ahead at the end of the passage' contradiz o livro: Bilbo está perdido na escuridão total, tateando a parede, sem luz à frente até ver o brilho da Sting ou a saída; a luz no fim sugere cena de saída/filme
- Casaco verde e colete amarelo: em 2941 Bilbo saiu de casa às pressas e usava roupas de viagem emprestadas dos anões (capuz e capa verde-escuro); colete amarelo e casaco verde brilhante são do Condado, aceitável como cor mas não cravar 'bright'
- Falta Sting: em 2941 nos túneis Bilbo tinha a espada élfica (que brilha azul quando há orcs por perto) e, antes de Gollum, a espada ainda não brilhava; cena de 'perdido' fica fiel sem luz

**Sem ficha:** Montanhas Sombrias (Misty Mountains) (fundo), Bilbo Baggins

Prompt original:
```
Bilbo Baggins, a small hobbit about three feet tall with curly brown hair, bare feet covered in curly brown hair, no beard, in a bright green coat and yellow waistcoat, a small pack on his back, seen from behind as a small figure in profile silhouette; he walks alone through a vast dark tunnel of rough grey stone carved deep inside the Misty Mountains, rock ledges along the damp floor, a faint distant light far ahead at the end of the passage; no close-up of any face; romantic 19th-century oil painting, dramatic chiaroscuro, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Bilbo Baggins, a small hobbit about three feet tall, plump and sturdy like a child in height, with curly brown hair and a good-natured round face kept hidden, no beard, big bare feet thickly covered in curly brown hair, wearing a travel-worn dark green hooded jacket and a dull yellow waistcoat, a small pack on his back, seen from behind as a small figure in profile silhouette; he gropes alone along the damp wall of a vast pitch-dark tunnel of rough grey stone deep inside the Misty Mountains, one hand on the rock, a short elvish blade in the other hand giving off only the faintest pale glint, uneven rock ledges and puddles on the floor, the darkness around him nearly total with no light ahead, a sense of being lost; no close-up of any face; romantic 19th-century oil painting, dramatic chiaroscuro, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I102 · corrigir (7/10)

O prompt acerta a manhã, a sala escura, as cortinas, o chapéu azul, a capa cinza, o cachecol prateado e a porta verde com maçaneta de latão no centro (fichas bag-end e gandalf). Falta descrever a barba branca, as sobrancelhas, as botas e os pés peludos do hobbit, e há contradição na ação: o livro diz que Gandalf fecha as venezianas por fora e puxa as cortinas por dentro. A cena correta é Gandalf puxando as cortinas, com as venezianas já fechadas, e Frodo ao lado.

**Falta do obrigatório:**
- Gandalf: barba branca longa (até a cintura) e sobrancelhas espessas além da aba, não descritas; botas pretas enormes não aparecem
- Hobbit: pés grandes cobertos de pelo castanho encaracolado (o prompt diz só 'bare feet'); sem barba
- Jardim lá fora: fora da sala escura, mas o prompt não indica o jardim nem a luz da manhã nas frestas, que fica só em 'thread of daylight'
- Toca: o prompt não pede teto baixo e arredondado, só paredes com painéis

**Induz ao proibido / contradiz o livro:**
- A porta redonda verde no 'far end of the room' mistura o estúdio com o corredor de entrada; no livro a sala é um escritório em Bag End e a porta fica no hall, o que ainda é aceitável como fundo, mas a colocação precisa ser lógica
- Gandalf 'closes the shutters' de dentro da sala: a ficha diz que as venezianas são fechadas por fora (closed the shutters outside the window) e as cortinas puxadas por dentro; o prompt já mostra venezianas fechadas por fora, mas faz Gandalf fechá-las de dentro, o que se contradiz
- Nenhum chapéu cinza nem Narya aparecem; nada proibido de filme

Prompt original:
```
A cosy hobbit study inside a hill by morning: panelled wooden walls of warm honey-coloured wood, a round window with its wooden shutters closed from outside and heavy cream curtains drawn, the room dark and silent, only the faintest thread of daylight at the edges of the shutters, an armchair, a pipe and a small round table; at the far end of the room a tube-shaped hall with a perfectly round green door with a shiny yellow brass knob in the exact middle; in the middle distance, seen from behind, an old wizard in a tall pointed blue hat, a long grey cloak and a silver scarf, leaning on a staff while he closes the shutters, and beside him a small hobbit with bare feet and curly brown hair; no close-up of any face; romantic 19th-century oil painting, dramatic chiaroscuro, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A cosy hobbit study inside a hill on a spring morning: low rounded ceiling, panelled walls of warm honey-coloured wood, a round window whose wooden shutters have been closed from outside, so only the faintest thin threads of daylight show at the edges, while an old wizard draws heavy cream curtains across it; the room is dark and silent, with an armchair, a clay pipe and a small round table; at the far end a tube-shaped hall like a snug tunnel with panelled walls, ending in a perfectly round green door with a shiny yellow brass knob in the exact middle; in the middle distance, seen from behind or in profile, an old wizard, a head taller than the hobbit, in a tall pointed blue hat with a wide brim, a long grey cloak, a silver scarf over a long white beard hanging to his waist, bushy eyebrows jutting beyond the brim, huge black boots, leaning on a plain wooden staff; beside him a small hobbit the size of a child, plump, beardless, with curly brown hair, bare large feet covered in thick curling brown hair, in a simple green waistcoat; no close-up of any face, faces generic and turned away; romantic 19th-century oil painting, dramatic chiaroscuro, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I109 · corrigir (7/10)

O prompt acerta o essencial das fichas: hobbits pequenos, descalços com pelo castanho encaracolado, sem barba, rostos escondidos, e a porta redonda verde com maçaneta de latão no centro. Falta fixar a toca como Bag End (porta de frente com janelas redondas, jardim e a colina) e dar roupas verdes e amarelas, o corpo rechonchudo e a cena em tom contemplativo. A ficha dos hobbits cobre o fim da guerra, que não é o caso, então a cena fica no Condado, na partida.

**Falta do obrigatório:**
- Porta de Bag End: o prompt a coloca num morro redondo ao lado da estrada, sem descrever janelas redondas e o aconchego de toca; a porta precisa estar de frente e visível, não atrás dos hobbits como cenário solto
- Roupas em cores vivas (amarelo e verde) típicas dos hobbits do Condado, em vez de roupa indefinida
- Rosto bondoso e proporção gorducha: com os rostos virados, o corpo robusto e rechonchudo precisa ser descrito

**Induz ao proibido / contradiz o livro:**
- A cena reúne Frodo e Sam saindo de Bag End no Condado, mas a narração (N104) trata da piedade e da paciência diante do fardo do Anel, ou seja, de Frodo carregando o Anel (Orodruin/viagem). Isso não contradiz o livro de forma direta, mas a mochila 'pesada' de Frodo e a paisagem outonal podem sugerir a partida de Bag End em setembro; o livro tem Frodo partindo com Sam no outono, o que é aceitável.
- A porta 'em morro gramado' atrás deles sugere que Bag End fica à beira da estrada rural; no livro a toca fica em Bagshot Row/Bag End, no alto da Colina, com um jardim, o que não é proibido mas deve ser claro.

Prompt original:
```
Romantic 19th-century oil painting of two small hobbits, about three feet tall, seen from behind in three-quarter view, walking together down a green lane in the Shire, Frodo in front with a heavy brown pack on his back, Sam beside him with a small bundle, both with large bare feet covered in curly brown hair and no shoes, no beards, faces turned away and not visible. Behind them, set into a grassy round hill, a perfectly round green door with a shiny brass knob in the exact middle. Soft autumn light, golden and muted, hedgerows and rolling green fields, no close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness.
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Claude Lorrain: two small plump hobbits, only about three feet tall (child-height), seen from behind in three-quarter view, walking side by side down a winding green lane in the Shire away from their home. Frodo walks in front with a heavy brown pack on his back, Sam beside him carrying a small bundle. They wear simple traveller's clothes in muted yellow and green, with large bare feet covered in thick curly brown hair, no shoes, no beards, no pointed ears, faces turned away and not visible. Behind them, set into the side of a grassy round hill, a perfectly round green door like a porthole with a shiny yellow brass knob in the exact middle, flanked by small round windows, a cozy hobbit-hole with a little flower garden and a hedge in front. Soft golden autumn light, muted tones, hedgerows and rolling green fields, a quiet and thoughtful mood. No close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness.
```

## Cena I111 · corrigir (6/10)

Orthanc está bem descrita (quatro pilares, quatro chifres, plataforma polida, 27 degraus a leste, janelas), mas Isengard está vaga e a época do Saruman está ambígua: o branco liso contradiz o 'muitas cores' de 3018, e o livro só põe Saruman no topo para observar as estrelas. A cena deve fixar uma época: Saruman branco antes da traição, com Isengard ainda verde, ou 3018 com vestes cambiantes e planície de pilares. Corrigi para 3018, com o brilho multicolor, que combina com 'o mais sábio' e 'estudou Sauron'.

**Falta do obrigatório:**
- Isengard: muralha circular de rocha negra saindo da montanha, planície em forma de tigela ao redor de Orthanc (o prompt diz só 'rocky ring' e 'plain')
- Orthanc: janela com balcão de grades de ferro acima da porta
- Saruman: vestes que cintilam e mudam de cor, não branco liso (ficha: 3018 'of many colours')
- Orthanc: as arestas vivas devem vir com o brilho 'como molhada'

**Induz ao proibido / contradiz o livro:**
- Saruman em 'white robes that shimmer' de pé no topo: a ficha dá o branco liso só antes da traição, e a narração ('le Blanc', chefe dos Istari) fala do período anterior. Nesse período Isengard ainda era verde, mas o prompt descreve um anel rochoso numa planície árida, o que é incoerente
- Isengard sem muralha circular e sem coerência de época: o 'rocky ring' é vago e pode virar um cenário genérico
- Risco de torre do filme: pináculo esguio com coroa de garras, se os quatro chifres não forem bem especificados

Prompt original:
```
Orthanc, a tall tower of gleaming black stone, its many faces sharply edged as if newly chiselled, made of four mighty piers of many-sided stone fused into one body, opening near the summit into four sharp horn-like pinnacles, with a narrow platform of polished stone between the horns, a broad flight of twenty-seven stairs climbing to a high door in the angle of two piers on the eastern side, tall deep windows like little eyes, rising from a rocky ring at the centre of a plain, at dusk; on the top platform a tall old man in a long cloak of white robes that shimmer, seen small from afar and in profile or from behind, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Orthanc, a tall tower of gleaming black stone that shines as if wet, its many faces sharply edged as if newly chiselled, made of four mighty piers of many-sided stone fused into one body, opening near the summit into four sharp spear-pointed horns, with a narrow platform of polished stone between the horns, a broad flight of twenty-seven wide black stairs climbing to a high door in the angle of two piers on the eastern side, with a small iron-railed balcony window above the door, tall deep windows like little eyes, rising from the centre of Isengard: a vast shallow bowl-shaped plain a mile across, enclosed by a great circular ring-wall of dark rock like towering cliffs that juts out from the mountainside, the plain bare of any green, with dark paved roads converging on the tower, long lines of marble, copper and iron pillars joined by heavy chains, and low stone domes of pits with faint vapour, at dusk; on the top platform between the horns, a tall old man with long face, high forehead and white hair, in a great cloak whose colour cannot be told, shimmering and shifting between white and other hues as he moves, seen small from afar and in profile or from behind, no close-up of any face, gazing at the first stars; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I112 · corrigir (5/10)

Boa escolha de enquadramento (de costas, sem rosto, estúdio com livros e anéis, coerente com o estudo de Sauron), mas a ficha de Saruman pede cabelo branco com mechas negras e veste que cintila, não branco liso. "Black tower" não descreve Orthanc (quatro pilares de pedra negra facetada, brilhante como molhada); o estúdio dentro da torre é livre. Também falta o anel no dedo; o palantír é opcional, mas o globo de cristal escuro com coração de fogo é fiel à ficha se aparecer.

**Falta do obrigatório:**
- Orthanc: pedra negra brilhante "como molhada", quatro pilares facetados fundidos, quatro chifres no topo; "black tower" sozinho viraria a torre do filme ou uma torre qualquer
- Saruman: cabelo e barba brancos com mechas negras perto dos lábios e das orelhas, alto porte; a veste é só "branca", sem a cintilação de muitas cores
- Anel no dedo (Saruman em 3018)

**Induz ao proibido / contradiz o livro:**
- Veste branca lisa e barba toda branca, como o figurino do filme (ficha saroumane, proibido)
- Cena situada sem data: a narração fala de 2851 e do estudo sobre Sauron, mas o prompt crava só o branco liso, sem a cintilação de muitas cores de 3018
- "Black tower" genérica pode induzir ao design de pináculo do filme ou a Barad-dûr (proibido na ficha orthanc)

Prompt original:
```
Saruman the White, a tall old wizard in white robes with long white hair and beard, seen from behind or in far profile, face not visible, seen from behind in a high stone study in a black tower, full of books, scrolls and diagrams of rings by lamplight; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Saruman, a tall old wizard with a long face and high forehead, seen from behind and slightly in far profile, face hidden in shadow, standing in a high stone study inside the tower of Orthanc: a chamber of dark, smooth, polished black stone with sharp-edged faceted walls and tall deep narrow windows like little eyes, looking out toward a ring-shaped wall of stone far below. His long hair and beard are white with a few strands of black near the ears; he wears a great robe that looks white at first glance but shimmers with changing hues of many colours as he moves; a ring glints on one finger. The room is full of books, scrolls and diagrams of rings on tables, lit by warm lamplight, with a dark crystal globe with a glowing heart of fire resting on a stand in a corner. No close-up of any face; romantic 19th-century oil painting in the style of Thomas Cole and Bierstadt, dramatic chiaroscuro, no text, no letters, no frame, no blood, no film or actor likeness, no staff with a clawed head
```

## Cena I116 · corrigir (6/10)

O trecho do Anduin está fiel à ficha (rio muito largo, vale aberto, Mirkwood a leste, Montanhas Sombrias a oeste ao longe) e a floresta segue The Hobbit. Falta descrever Dol Guldur com o obrigatório visível (colina escura, fortaleza e covas, nuvem negra, abetos do sul) em vez de só citar o nome. Pelo texto das Cartas e dos Contos Inacabados (memória, fora da ficha), a busca do Anel por Saruman ocorre na região dos Campos de Lis, ao norte, mas a narração só pede a proximidade, então a cena fica fiel.

**Falta do obrigatório:**
- Dol Guldur: colina escura com fortaleza e covas/subterrâneos, nuvem negra sobre a colina; o prompt só dá uma silhueta vaga e escreve o nome entre parênteses
- Mirkwood no sul: abetos escuros, colina pedregosa (ficha mirkwood, trecho de Dol Guldur)
- Mirkwood: teias grossas entre as árvores, mas nunca atravessando a trilha

**Induz ao proibido / contradiz o livro:**
- Coerência com a narração: N112 diz que Saruman procurava o Anel perto do Anduin, e o prompt não mostra nem pode mostrar Saruman; a imagem deve apenas sugerir a proximidade entre Dol Guldur e o rio, sem figura de Saruman
- O nome "Dol Guldur" escrito entre parênteses no prompt pode virar texto na imagem, o que contradiz a regra de nenhum texto
- Dol Guldur está no sul da floresta, não na margem de frente para o rio; o ponto de vista precisa deixar claro que o rio corre ao longo da floresta e que a colina fica mais ao sul, não em outro lugar

**Sem ficha:** Montanhas Sombrias (Misty Mountains) (fundo)

Prompt original:
```
Wide open valley with the Great River Anduin flowing broad and slow from north to south, its water very wide between low banks, reed beds and small islands along the shore, mist rising from the water at dusk, pale fading light on the surface; on the far eastern bank a dense, dark forest of Mirkwood, gnarled and twisted trunks, ivy and lichen hanging from them, black leaves, deep gloom and dark green shadow under the canopy, a narrow path of dark earth at its edge; on the western horizon, far away, the sharp grey peaks of the Misty Mountains under a darkening sky; far to the south-east on the forest edge the faint silhouette of a dark hill (Dol Guldur), no figures, no close-up of any face; romantic 19th-century oil painting, dramatic soft light, Ken Burns ready composition, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Wide open valley with the Great River Anduin flowing very broad and slow from north to south, its water immensely wide between low banks, reed beds and small islands along the shore, thin mist rising from the water at dusk, pale fading light on the surface; on the far eastern bank a dense, dark forest, a black frowning wall of gnarled and twisted huge trunks, ivy and lichen hanging from them, a few blackened leaves, deep gloom and dark green shadow under the canopy, a narrow path of dark earth at its edge; far to the south along the same eastern shore the forest turns to dark close-packed firs with a lone bare, stony, black hill rising above them, crowned by a brooding dark fortress of rough stone with a low black cloud over it and shadowed cave mouths at its foot, ominous and menacing, not elegant, no pale elven ruin, no curved stairways; on the western horizon, far away, the sharp grey peaks of the Misty Mountains under a darkening sky; no figures, no close-up of any face; romantic 19th-century oil painting, dramatic soft light, Ken Burns ready composition, no text, no letters, no frame, no blood, no film or actor likeness
```
