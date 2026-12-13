# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.013 · 12/12/2026 21:37 · `tools/lore_check.py prompts`
- Resultado: passa 4 · corrigir 5 · bloqueio 1
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Thangorodrim (três picos negros fumegantes)
- Fichas recomendadas (entidade só de fundo, não bloqueia): Ezellohar, Laurelin, Pelóri, Telperion, Valmar

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I003 | 7 | corrigir | barad-dur, gandalf, orodruin, sauron | Barad-dûr deve aparecer como fortaleza colossal de muitas torres com pináculos cruéis e coroa de ferro na torre mais alta; o prompt diz só 'tall dark tower' com 'iron pinnacles', falta a massa colossal e de múltiplas torres; Orodruin: o prompt diz 'cone smoking faintly' mas falta o cone alto e largo sobre planície de cinza com o topo envolto em fumaça e nuvem; Gandalf cinzento: o prompt descreve chapéu azul, capa cinza, cachecol prateado, barba e botas, o que está correto, mas o cajado e a silhueta devem ficar visíveis sem cair em detalhe de filme; 'a tall dark tower' sem coroa de ferro colossal pode sugerir a torre fina e única do filme; o Olho não deve parecer pousado no topo da torre entre chifres; 'Eye... high above it, among dark clouds' está adequado porque o Olho é só presença, sem corpo nem face; 'a small old man' e 'immense black boots' estão de acordo com o Hobbit; sem problema; Narração cita 'ne jamais opposer sa puissance à celle de Sauron', mas a cena mostra Gandalf de costas diante de Mordor, sem contradição com o livro (Gandalf 'contemplando' Mordor é coerente com a situação de Círdan/Conselho), mas a cena não deve sugerir confronto direto |
| I004 | 5 | bloqueio | elfes, guerre-colere, gwaihir, valar | Ancalagon, dragão alado negro, caindo sobre os picos do Thangorodrim, que se partem; Navio luminoso de Eärendil (Vingilot) no céu, cercado de grandes aves; Estandartes brancos dos Vanyar e Noldor, com marcha em direção ao norte; Valar apenas como luz/silhueta sem rosto; Os elfos aparecem de armadura pálida, mas sem indicar Vanyar/Noldor; ok, porém 'tall elves' sem dizer altos e esguios sem barba está parcial; 'Great eagles' sem indicar que são águias de tamanho gigantesco, lembrando o resgate de Gwaihir; a Guerra da Cólera não cita Gwaihir, então as águias devem ser aves do céu (Thorondor e as aves de Eärendil); 'Radiant faceless figures of light' pode ser lido como Valar em forma humana; ficha permite apenas luz/silhueta; Falta o dragão Ancalagon, que é o evento central descrito na ficha da Guerra, e o prompt não o mostra |
| I005 | 9 | passa | beleriand, ered-luin | — |
| I006 | 6 | corrigir | numenor | Ilha vista de cima com contorno de estrela de cinco pontas (a ficha exige a forma; o prompt não a menciona); Meneltarma como montanha alta e íngreme isolada no centro, com cume aberto e sem templo (o prompt descreve só 'uma montanha isolada', sem cume aberto nem ausência de construção); Ilha vista de longe sem forma definida pode virar ilha redonda genérica; o prompt não deixa claro o contorno em estrela; A narração fala de 'tours blanches' e 'rois', mas o prompt só mostra cidade de torres douradas, sem contradição grave; porém 'golden roofs' e 'gardens' são livres e não devem ser crava dos como detalhe de filme |
| I007 | 9 | passa | gwaihir, numenor | — |
| I008 | 8 | corrigir | valar, valinor | Valmar com cúpulas de prata e sinos, portões dourados (descrito, mas poderia reforçar a cor prateada das cúpulas); Duas Árvores vivas com luz prateada (Telperion) e dourada (Laurelin) como fonte de luz, sem Sol no céu; O prompt diz 'seated in a great ring of thrones' sem indicar o Máhanaxar como círculo de tronos ao ar livre; está ok, mas a frase 'luminous silhouettes of radiance' é aceitável. Ponto de atenção: a cena menciona 'the Two Trees' e 'soft silver and golden light' sem deixar claro que são as Árvores vivas, o que pode levar a leitura de Sol presente; Narração diz 'Cet ordre, ce sont les Valar... ceux que Tolkien appelle parfois les dieux' e o prompt não traz panteão grego, mas o 'great ring of thrones' deve evitar colunas ou templos (não há no prompt, ok) |
| I010 | 7 | corrigir | gandalf | Chapéu azul alto e pontudo (o prompt não menciona o chapéu, só a mão e a manga); Cachecol prateado visível (aparece no prompt, mas sem a cor/forma do livro; ok) — nada além disso; A capa aparece em tom 'grey woollen' sem indicar cinza do Cinzento; compatível, mas o prompt não fixa o contexto (Cinzento ou Branco), o que deixa o gerador livre para o figurino de filme |
| I124 | 9 | passa | gandalf, mithlond, narya | — |
| I127 | 8 | passa | gwaihir, hobbits, orodruin | — |
| I129 | 7 | corrigir | anneau-unique, galadriel, gandalf, hobbits | Anel de ouro liso, sem pedra e sem gravação visível, sobre a palma estendida do hobbit: é o objeto da oferta que a narração descreve e o prompt não o mostra |

## Cena I003 · corrigir (7/10)

A cena respeita o estilo do canal, Gandalf de costas com chapéu azul, capa cinza, cachecol e botas conforme a ficha, e o Olho sem corpo nem face. Falta descrever Barad-dûr como fortaleza colossal de muitas torres com coroa de ferro, e Orodruin como cone alto e largo com topo em fumaça, em vez de um detalhe vago.

**Falta do obrigatório:**
- Barad-dûr deve aparecer como fortaleza colossal de muitas torres com pináculos cruéis e coroa de ferro na torre mais alta; o prompt diz só 'tall dark tower' com 'iron pinnacles', falta a massa colossal e de múltiplas torres
- Orodruin: o prompt diz 'cone smoking faintly' mas falta o cone alto e largo sobre planície de cinza com o topo envolto em fumaça e nuvem
- Gandalf cinzento: o prompt descreve chapéu azul, capa cinza, cachecol prateado, barba e botas, o que está correto, mas o cajado e a silhueta devem ficar visíveis sem cair em detalhe de filme

**Induz ao proibido / contradiz o livro:**
- 'a tall dark tower' sem coroa de ferro colossal pode sugerir a torre fina e única do filme; o Olho não deve parecer pousado no topo da torre entre chifres
- 'Eye... high above it, among dark clouds' está adequado porque o Olho é só presença, sem corpo nem face
- 'a small old man' e 'immense black boots' estão de acordo com o Hobbit; sem problema
- Narração cita 'ne jamais opposer sa puissance à celle de Sauron', mas a cena mostra Gandalf de costas diante de Mordor, sem contradição com o livro (Gandalf 'contemplando' Mordor é coerente com a situação de Círdan/Conselho), mas a cena não deve sugerir confronto direto

Prompt original:
```
Gandalf the Grey, a small old man seen from behind, standing on a bare hilltop, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible; he faces a far horizon of ash-grey plains and dark ridges of Mordor under a red-smouldering sky, with the cone of Orodruin smoking faintly in the distance; far away on the horizon the tower of Barad-dur, a tall dark tower with a cruel crown of iron pinnacles, and high above it, among dark clouds, a great lidless Eye of red flame, seen only as a distant glowing presence, no body, no figure, no face; romantic 19th-century oil painting, dramatic chiaroscuro light, no close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gandalf the Grey, a small old man seen from behind and in profile, standing on a bare hilltop, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible; he faces a far horizon of ash-grey plains of Gorgoroth and dark ridges of Mordor under a red-smouldering sky; far on the horizon rises the great fortress of Barad-dur, a colossal black fortress of many towers and battlements, with cruel pinnacles and an iron crown on its topmost tower, wrapped in dark shadow and clouds; to the east, the high broad cone of Orodruin, its ashen flanks rising to a head wrapped in smoke and cloud, faintly smouldering; high above Barad-dur, among dark clouds, a great lidless Eye of red flame, seen only as a distant glowing presence, no body, no figure, no face; romantic 19th-century oil painting, dramatic chiaroscuro light, no close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I004 · bloqueio (5/10)

O prompt acerta a hoste em marcha com estandartes, a escala de paisagem e a ausência de rostos. Falta o elemento central do capítulo: Ancalagon the Black caindo sobre os picos do Thangorodrim, que o prompt substitui por 'three immense black smoking peaks' sem a queda nem a ruína; a narração (Trois fois, le monde s'est brisé) pede a ruptura do mundo, e a ficha pede Beleriand destruída. Thangorodrim não tem ficha no índice, mas aparece descrito pelos picos; a cena já o mostra, por isso fica em sem_ficha como central.

**Falta do obrigatório:**
- Ancalagon, dragão alado negro, caindo sobre os picos do Thangorodrim, que se partem
- Navio luminoso de Eärendil (Vingilot) no céu, cercado de grandes aves
- Estandartes brancos dos Vanyar e Noldor, com marcha em direção ao norte
- Valar apenas como luz/silhueta sem rosto

**Induz ao proibido / contradiz o livro:**
- Os elfos aparecem de armadura pálida, mas sem indicar Vanyar/Noldor; ok, porém 'tall elves' sem dizer altos e esguios sem barba está parcial
- 'Great eagles' sem indicar que são águias de tamanho gigantesco, lembrando o resgate de Gwaihir; a Guerra da Cólera não cita Gwaihir, então as águias devem ser aves do céu (Thorondor e as aves de Eärendil)
- 'Radiant faceless figures of light' pode ser lido como Valar em forma humana; ficha permite apenas luz/silhueta
- Falta o dragão Ancalagon, que é o evento central descrito na ficha da Guerra, e o prompt não o mostra

**Sem ficha:** Thangorodrim (três picos negros fumegantes)

Prompt original:
```
The host of the Valar in the War of Wrath: far away, a vast army of tall elves in pale armour marching under white banners toward three immense black smoking peaks in the north, radiant faceless figures of light among them, great eagles in the dark sky, battle only suggested at the scale of a landscape; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The host of the Valar in the War of Wrath, seen from far away across a wide northern landscape: a vast army of tall, slender Elves of the Vanyar and Noldor in pale armour, marching under white banners toward three immense black smoking peaks, the Thangorodrim, whose towers are breaking apart; a huge black winged dragon, Ancalagon, falling from the dark sky onto the peaks, great eagles circling around him; a shining white ship with a radiant flame, Vingilot, high in the sky; the Valar present only as radiant faceless figures of light and silhouettes; battle only suggested at the scale of a landscape, Beleriand breaking apart below; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I005 · passa (9/10)

O prompt acerta a queda de Beleriand: a cadeia das Ered Luin rachada por um golfo do mar vindo do sul, terra de florestas, rios e colinas invadida pelo mar do norte e do oeste, sem cidades nem corpos. A cena é coerente com o momento da Guerra da Ira, que o texto dá como a origem da ruptura. Não há elementos de filme nem proibidos.

## Cena I006 · corrigir (6/10)

Acertos: onda verde e espumosa, cidade de pedra com torres e montanha isolada alinham-se à ficha, e não há rostos nem templo. Falta a forma de estrela de cinco pontas da ilha e a descrição do Meneltarma como cume aberto sem construção, além de não mostrar a Queda (abismo ou nuvem em forma de águia) apesar de a narração mencionar a engolição pelo mar.

**Falta do obrigatório:**
- Ilha vista de cima com contorno de estrela de cinco pontas (a ficha exige a forma; o prompt não a menciona)
- Meneltarma como montanha alta e íngreme isolada no centro, com cume aberto e sem templo (o prompt descreve só 'uma montanha isolada', sem cume aberto nem ausência de construção)

**Induz ao proibido / contradiz o livro:**
- Ilha vista de longe sem forma definida pode virar ilha redonda genérica; o prompt não deixa claro o contorno em estrela
- A narração fala de 'tours blanches' e 'rois', mas o prompt só mostra cidade de torres douradas, sem contradição grave; porém 'golden roofs' e 'gardens' são livres e não devem ser crava dos como detalhe de filme

Prompt original:
```
A mountainous green wave crowned with foam rising over a harbour city of tall pale stone towers with golden roofs and gardens, behind it a lone tall steep mountain with a bare open summit, dark storm sky, seen from far away, no people visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Seen from high above and far away, a five-pointed star-shaped island of pale green and grey land floating in a deep blue sea, its central mass rising to one tall, steep, bare mountain with an open unroofed summit and no building on top; at the mountain's foot a harbour city of tall pale stone towers and terraces, with white-stone quays and great masts of ships in the harbour; a huge mounting green wave crowned with white foam climbing toward the mountain's flank, and above it a cloud shaped like an eagle with spread wings over a dark storm sky; no people visible, no close-up of any face; romantic 19th-century oil painting, dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I007 · passa (9/10)

A cena segue a ficha de Númenor: ilha em estrela de cinco pontas vista de cima, Meneltarma isolado com cume aberto e sem templo, Armenelos ao pé do monte com torres e túmulos de reis, nuvens em forma de águia, abismo a oeste e onda verde e fria coroada de espuma subindo pela montanha, com frota de velas douradas e negras. Não há templo no cume, não há Atlântida platônica e não há rostos em close, então nada do proibido aparece. Gwaihir é citado na detecção por nome, mas a cena só mostra nuvens em forma de águia, o que é fiel ao texto e não exige a ficha de Gwaihir.

## Cena I008 · corrigir (8/10)

O prompt está fiel à ficha valar: Valar sem rosto, em círculo de tronos ao ar livre junto aos portões dourados de Valmar, com a planície, o monte Ezellohar e as Pelóri com neve ao fundo, e luz das Duas Árvores. Falta explicitar que Valmar tem cúpulas prateadas e sinos e que as Árvores são a única fonte de luz, sem Sol, para não sugerir a época pós-Escurecimento; 'Ezellohar' e 'Pelóri' precisam de descrição visual (monte verde diante do portão, muralha de picos brancos).

**Falta do obrigatório:**
- Valmar com cúpulas de prata e sinos, portões dourados (descrito, mas poderia reforçar a cor prateada das cúpulas)
- Duas Árvores vivas com luz prateada (Telperion) e dourada (Laurelin) como fonte de luz, sem Sol no céu

**Induz ao proibido / contradiz o livro:**
- O prompt diz 'seated in a great ring of thrones' sem indicar o Máhanaxar como círculo de tronos ao ar livre; está ok, mas a frase 'luminous silhouettes of radiance' é aceitável. Ponto de atenção: a cena menciona 'the Two Trees' e 'soft silver and golden light' sem deixar claro que são as Árvores vivas, o que pode levar a leitura de Sol presente
- Narração diz 'Cet ordre, ce sont les Valar... ceux que Tolkien appelle parfois les dieux' e o prompt não traz panteão grego, mas o 'great ring of thrones' deve evitar colunas ou templos (não há no prompt, ok)

**Sem ficha:** Telperion (fundo), Laurelin (fundo), Ezellohar (fundo), Pelóri (fundo), Valmar (fundo)

Prompt original:
```
The Valar, vast majestic figures made of light, faceless and featureless, luminous silhouettes of radiance without any visible face, seated in a great ring of thrones of council in the open air, the Máhanaxar, near the golden gates of Valmar, a city of silver domes and many bells on a wide fertile plain of golden wheat fields and gardens; in front of the western gate a green grassy mound, Ezellohar; behind them the immense sheer mountain wall of the Pelóri, its peaks crowned with white ice and snow; soft silver and golden light of the Two Trees, Telperion silver and Laurelin gold, glowing over the plain; seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The Valar, vast majestic figures made of light, faceless and featureless, luminous silhouettes of radiance without any visible face, seated in a great ring of thrones of council in the open air, the Máhanaxar, near the golden gates of Valmar, a city of silver domes and many bells on a wide fertile plain of golden wheat fields and gardens; in front of the western gate a green grassy mound, Ezellohar; behind them the immense sheer mountain wall of the Pelóri, its peaks crowned with white ice and snow; soft silver light of the Tree Telperion and golden light of the Tree Laurelin, the two living Trees glowing over the plain as the only light in the sky, no sun; seen from far away; no close-up of any face; no Greek temple, no columns; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I010 · corrigir (7/10)

Acertos: a manga de capa cinza e o cajado simples com cachecol prateado batem com a ficha de Gandalf o Cinzento (Hobbit, cap. 1). Falta indicar a ficha como Gandalf, já que a cena nomeia Gandalf por perífrase ('an old man's hand'); e o prompt não impõe o chapéu azul de aba, obrigatório para reconhecer o personagem, nem proíbe o cajado retorcido de filme.

**Falta do obrigatório:**
- Chapéu azul alto e pontudo (o prompt não menciona o chapéu, só a mão e a manga)
- Cachecol prateado visível (aparece no prompt, mas sem a cor/forma do livro; ok) — nada além disso

**Induz ao proibido / contradiz o livro:**
- A capa aparece em tom 'grey woollen' sem indicar cinza do Cinzento; compatível, mas o prompt não fixa o contexto (Cinzento ou Branco), o que deixa o gerador livre para o figurino de filme

Prompt original:
```
An old man's hand in a long grey woollen cloak sleeve closed into a loose fist resting on the knob of a plain wooden staff, the end of a silver scarf hanging beside it, nothing visible in the hand, warm firelight, only the hand and sleeve visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
An old man's hand in a long grey woollen cloak sleeve, closed into a loose fist resting on the knob of a plain straight wooden staff, a silver scarf hanging beside it, the tall pointed blue hat's brim visible at the edge of the frame, nothing visible in the hand, warm firelight, only the hand and sleeve visible; no close-up of any face; no twisted staff; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I124 · passa (9/10)

A cena está fiel à ficha: o Gandalf de branco com a mão à vista e o anel de pedra vermelha no dedo é o momento da partida, quando ele usa Narya abertamente (RotK, VI, 9). O cenário cumpre a ficha de Mithlond: firth longo e estreito entre montanhas, cais de pedra cinzenta, navio branco atracado, crepúsculo de outono e o grande cavalo cinzento de pé ao lado da figura de branco, sem Gandalf montado. O prompt evita rostos e não traz chamas, cidade de mármore nem céu de meio-dia. A ficha não nomeia o cavalo, então ele é tratado como descrição livre, sem ficha separada.

## Cena I127 · passa (8/10)

Acertos: os hobbits seguem a ficha (pequenos, descalços, pés peludos, sem barba, cabelo castanho encaracolado, rostos ocultos, Frodo com a mão ferida contra o peito e Sam ao lado), e Orodruin aparece como cone alto de cinza com topo envolto em fumaça e fendas com brilho vermelho, sem o cume pontiagudo nem a passarela do filme. A descrição das águias como grandes águias-reais douradas e marrons, sem sela nem arreios, está de acordo com a ficha de Gwaihir. Ponto de atenção: o prompt não nomeia Gwaihir, Landroval e Meneldor, e a ficha pede o trio no Morannon, não nesta cena; a cena está fiel como está. A estrada em espiral até a porta do Sammath Naur não aparece, mas não é obrigatória para esta imagem.

## Cena I129 · corrigir (7/10)

A Galadriel está fiel à ficha: muito alta, de branco, cabelo de ouro profundo, de costas, com a bacia de prata sobre pedestal ramificado, o jarro e o vale verde à noite sob mallorns de troncos cinza-prata. O hobbit está correto (pequeno, pés grandes descalços, cabelo castanho encaracolado, sem rosto em close). Falta, porém, o Anel: a narração trata da oferta do Anel, e o prompt só mostra uma mão aberta, então o gerador não saberá o que é oferecido. Gandalf aparece só na narração como contraste, sem precisar estar na imagem.

**Falta do obrigatório:**
- Anel de ouro liso, sem pedra e sem gravação visível, sobre a palma estendida do hobbit: é o objeto da oferta que a narração descreve e o prompt não o mostra

Prompt original:
```
Galadriel, very tall, clad wholly in flowing white, hair of deep gold, seen from behind beside a wide and shallow silver basin on a low pedestal carved like a branching tree, a silver ewer beside it, in a deep green hollow at night under tall mallorn trees with smooth silver-grey trunks and golden leaves catching cold moonlight, a small hobbit with bare large feet and curly brown hair, seen from behind, holding out his open hand toward her; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Galadriel, very tall, clad wholly in flowing white, hair of deep gold, seen from behind beside a wide and shallow silver basin on a low pedestal carved like a branching tree, a silver ewer beside it, in a deep green hollow at night under tall mallorn trees with smooth silver-grey trunks and golden leaves catching cold moonlight, a small hobbit with bare large feet and curly brown hair, seen from behind, holding out his open palm toward her with a plain plain gold ring lying on it, the ring smooth with no stone and no visible markings; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
