# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 60 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.027 · 12/12/2026 20:58 · `tools/lore_check.py prompts`
- Resultado: passa 5 · corrigir 15 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Beleriand, Grande Forêt Verte (Mirkwood), Havres Gris (Portos Cinzentos), Havres Gris / Mithlond, Istari (os Magos), Mirkwood, Númenor

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I001 | 7 | corrigir | gandalf, istari, sauron | Chapéu deve ser azul (o prompt diz 'tall pointed blue hat', ok), porém a cena não menciona o cachecol prateado sobre a barba longa e a capa longa cinza só aparece de costas, o que é aceitável; Narração cita os Havres: a cena deveria ser coerente com a ficha de Mithlond/istari, mas o prompt mostra apenas uma estrada de charneca, sem indicar que é a chegada aos Portos; Sauron não aparece visualmente; a narração o nomeia, mas não há sinal visível do Olho ou sombra na cena; Narração sugere que Gandalf chega com Sauron presente no mesmo plano sem indicação visual, o que pode levar a leitura de encontro; o prompt não cria contradição direta |
| I002 | 7 | corrigir | cirdan, gandalf, istari, mithlond, sauron | Gandalf sem o chapéu azul alto e pontudo, marca do Cinzento na ficha (Hobbit cap. 1 e SdA I.1); o prompt descreve só capa cinza e cajado; Gandalf sem sobrancelhas espessas e barba longa, traços que a ficha lista como obrigatórios e que podem ficar invisíveis de costas ou em perfil distante |
| I003 | 4 | corrigir | barad-dur, cirdan, gandalf, istari, mithlond, sauron | Gandalf cinzento deve ter chapéu azul alto e pontudo com aba (o prompt pede chapéu azul, ok), mas a cena não mostra o contexto de Gandalf como o mais jovem na aparência e o menor dos Istari; o prompt não ancora a cena nos Portos ou em outro lugar definido pelo texto (o prompt cria um cume de colina genérico); Gandalf de cinzento deve ter cajado e capa cinza, presentes, porém o prompt pede 'immense black boots' e isso está correto; falta indicar que é o único mago na cena (istari sozinho, chegada separada); Narração cita a chegada dos Istari por mar; a imagem não mostra porto nem mar, então a cena não corresponde ao texto; Imagem de colina com torre negra e olho vermelho sobre Gandalf sugere Gandalf em Mordor/Barad-dûr, mas o texto só cita os Istari e Sauron em termos gerais; o Olho visto de longe sobre nuvens de Barad-dûr é aceitável apenas como presença, não como encontro; Narração sugere que Gandalf recebeu ordem de não opor poder a Sauron (correto no UT), mas a cena não deve mostrar confronto nem olho de Sauron como ameaça direta a Gandalf |
| I004 | 5 | corrigir | earendil, guerre-colere, thangorodrim, thorondor, valar | Estandartes brancos da hoste, com Vanyar e Noldor visíveis em armadura élfica, sem rosto; Três picos negros de escória com fumaça escura no topo, se as montanhas forem Thangorodrim; Navio de chama branca de Eärendil e águias (Thorondor à frente) no céu; Batalha sugerida em escala de paisagem, com a terra partida; "Armoured figures" sem especificar élficos pode virar soldados humanos com armadura de filme; "Dark northern mountains" genéricas sugerem montanhas naturais, proibidas; na Guerra da Ira as montanhas são Thangorodrim; Nenhuma menção a fumaça ou escória, então o cenário pode sair como serra nevada ou rochosa cinza-clara, o que a ficha proíbe; Na narração a frase é genérica e não indica o evento; a cena fica ambígua entre a Guerra da Ira e outra batalha, então a imagem deve ancorá-la na Guerra da Ira; Ancalagon, o dragão negro, é obrigatório na ficha mas não aparece no prompt; não foi incluído aqui porque exigiria ficha própria, e a cena só fica completa se ele for tratado como central |
| I005 | 5 | corrigir |  | Narração fala da vitória do Mal três vezes e da quebra do mundo: a cena genérica de costa desmoronando não identifica nenhum dos episódios canônicos (ex.: Beleriand afundando na Guerra da Ira, ou a queda de Númenor).; Costa verde se partindo com mar invadindo por uma fenda sugere cataclismo genérico ou o fim de Númenor sem identificação; o prompt não é fiel ao texto e ao livro sem especificar o episódio. |
| I006 | 6 | corrigir | numenor | Ilha de Númenor vista de cima com contorno de estrela de cinco pontas; Montanha alta e íngreme isolada no centro da ilha (Meneltarma), com cume aberto, sem templo; Nuvens em forma de águia antes da onda; Cidade com torres brancas e jardins lembra a Atlântida clássica de Platão (anéis concêntricos), que a ficha proíbe; a cidade deve ser Armenelos, de pedra, junto ao monte; Ilha vista de longe sem contorno de estrela pode virar ilha redonda genérica, proibida pela ficha; Onda descrita apenas como 'mountainous green wave', sem subir pela montanha nem coroada de espuma explícita; a ficha pede onda verde e fria coroada de espuma subindo pela encosta |
| I007 | 7 | corrigir | numenor | Contorno de estrela de cinco pontas visível na ilha vista de cima (o prompt diz 'five-pointed star' mas a forma precisa ser clara); Cidade de pedra com torres (Armenelos) no monte junto ao Meneltarma; Ilha 'great island' sem indicar o contorno estrelado pode virar ilha redonda genérica; o prompt deve reforçar o formato de pentagrama; A narração diz 'avalée com ses tours blanches' e 'l'Atlantide', mas o prompt não deve sugerir anéis concêntricos de Platão; o prompt atual não induz isso, porém a referência à Atlântida pede cuidado para não virar cidade concêntrica |
| I008 | 8 | corrigir | valar, valinor | Círculo de tronos em conselho junto a um portão dourado de cidade (Máhanaxar/Valmar): o prompt mostra um anel de tronos num monte verde, mas não nomeia nem mostra a cidade dourada perto dos tronos; Planície fértil com campos e jardins, a oeste das muralhas das Pelóri (montanhas altíssimas e nevadas), que é o cenário obrigatório de Valinor; Ausência de Ezellohar e dos portões dourados de Valmar deixa o cenário genérico, abrindo espaço para um templo grego ou colunata de mármore (proibido); Luz dourada genérica sem indicar se são as Árvores (Telperion prateada e Laurelin dourada) ou Sol; o livro exige luz coerente com a época |
| I009 | 3 | corrigir | valar | Valar como luz/silhueta majestosa sem rosto, ou círculo de tronos ao ar livre perto de cidade dourada (Máhanaxar); Prompt não mostra nenhum elemento ligado aos Valar, só um livro genérico; a narração fala dos Valar e do texto que os descreve, o que pede identificação visual; ênfase em livro sem relação com os Valar deixa a cena desconectada da narração, mas não há proibido gravemente violado |
| I010 | 6 | corrigir | gandalf | chapéu azul alto e pontudo (visível como cor no Gandalf cinzento); contexto de Gandalf cinzento ou branco, indicado pela cor da manga/capa; cajado sem cor de filme; manga de lã cinza sem indicar figura cinzenta/azulada pode ser lida como chapéu/capa cinza de filme; prompt não fixa a identidade visual do personagem; a narração cita 'la main de Gandalf' como símbolo de Narya/do mago, mas a cena não mostra Narya nem deixa claro o anel; não há violação grave, apenas ambiguidade |
| I011 | 9 | passa | conseil-blanc, gandalf, saroumane | — |
| I012 | 5 | corrigir | gandalf, mithlond | Círdan alto e velho com barba longa e olhos brilhantes, figura de branco no cais ao lado do grande cavalo cinzento (o prompt mostra só uma figura cinza de costas, sem identificar quem é); Gandalf de pé ao lado do cavalo cinzento, com Narya de pedra vermelha visível na mão (na partida o texto mostra Gandalf de branco no cais); Porto élfico à beira de braço de mar longo e estreito (firth) com montanhas ao redor; o prompt não situa o porto no golfo de Lhûn; Gandalf de capa cinza e figura genérica sugere o figurino cinzento; na cena da partida ele aparece de branco, de pé ao lado do cavalo; Mar aberto e cais isolado sem terra à vista contradizem a ficha (porto em firth com montanhas); Mão fechada escondendo algo sugere o anel oculto, mas a ficha diz que Narya é usado abertamente nos Portos; a narração é sobre o que ele escondia até o fim, então o detalhe é coerente só se a pedra for mostrada na mão |
| I013 | 7 | passa |  | — |
| I014 | 4 | corrigir | istari, mithlond | Chegada separada dos Istari: Saruman sozinho e primeiro, cabelo negro, veste branca; depois os Azuis, de azul-mar, e por último Gandalf, o menor e mais velho na aparência, de cinza com cajado; Radagast de castanho-terra; Forma de homens idosos, com corpos reais, chegando do Oeste pelo mar; Porto em Mithlond: braço de mar longo e estreito (firth) entre montanhas, cais cinzento, navios cinzentos; Cena mostra um único navio cinzento com todos os Istari juntos, contradizendo os 'different times' e 'came alone' da ficha; Mar aberto sem terra em volta contraria a geografia do Golfo de Lhûn (montanhas ao redor); Narração menciona a Grande Forêt Verte, mas o prompt não a mostra; a sombra sobre Mirkwood é contexto e não precisa aparecer |
| I015 | 6 | corrigir | gandalf, sauron | Chapéu azul alto e pontudo com aba larga (o prompt diz 'tall pointed blue hat with a wide brim', correto, mas a capa e o chapéu devem ser lidos como cinza/azul conforme o livro); Cachecol prateado visível (presente no prompt, correto); Figura pequena, de costas, com cajado: presente; Narração fala de messagers enviados para contestar Sauron: a cena mostra Gandalf pregando a uma multidão de homens e elfos em praça, o que o livro não descreve (é livre), mas o prompt põe 'elves' sem base de cena e 'village square' sem lugar canônico; Sauron aparece na narração e não está representado: não há problema de figura, mas a cena deve evitar sugerir o Olho ou o Nécromante |
| I016 | 8 | passa | istari, sauron | — |
| I017 | 8 | passa | barad-dur, sauron | — |
| I018 | 4 | corrigir | istari | Corpo real de homem idoso, com peso e cansaço visíveis, e não uma aparição; Chegada por mar, em barco ou na água da praia, sozinho (a ficha diz que chegaram separados); Roupa cinzenta e cajado, para ser lido como Gandalf, o último a chegar, mais baixo e mais velho na aparência; Coluna de luz prateada descendo do céu: é a 'gloria' que o próprio texto nega ("Pas dans leur gloire") e uma manifestação de poder majestoso, proibida pela ficha istari ("forbidden to reveal themselves in forms of majesty"); A forma nasce da luz em vez de chegar em corpo de homem, o que contradiz "real and not feigned" e "in the shape of Men" |
| I019 | 5 | corrigir | gandalf | chapéu azul alto e pontudo com aba (o prompt descreve 'tall pointed blue hat' apenas de forma parcial e a cena não o mostra visível, pois o personagem está de costas e encapuzado); barba branca longa e sobrancelhas espessas (podem ficar ocultas, mas deve constar na descrição); a narração (N013) fala de 'corpos de homens' que passam fome, frio e podem ser feridos, mas o prompt cria uma cena noturna de chuva com Gandalf acampado sozinho, sem ligação visível com o texto; a cena não corresponde ao trecho narrado e não há base no livro para essa fogueira específica, então o detalhe é invenção sem âncora no texto; o prompt chama o personagem de 'old man with a long grey cloak' e 'cloak drawn tight', o que está coerente com o Cinzento, mas deixa a fogueira na chuva sem fonte textual |
| I021 | 9 | passa | gandalf, sauron | — |

## Cena I001 · corrigir (7/10)

O prompt acerta o figurino cinzento de Gandalf (chapéu azul alto e pontudo, capa cinza, botas enormes, cajado, de costas e sem rosto), conforme a ficha. Falta descrever o cachecol prateado e a barba branca visíveis, e a narração fala em Sauron e nos Havres sem que a imagem os mostre, o que deixa a cena sem coerência com a narração.

**Falta do obrigatório:**
- Chapéu deve ser azul (o prompt diz 'tall pointed blue hat', ok), porém a cena não menciona o cachecol prateado sobre a barba longa e a capa longa cinza só aparece de costas, o que é aceitável
- Narração cita os Havres: a cena deveria ser coerente com a ficha de Mithlond/istari, mas o prompt mostra apenas uma estrada de charneca, sem indicar que é a chegada aos Portos
- Sauron não aparece visualmente; a narração o nomeia, mas não há sinal visível do Olho ou sombra na cena

**Induz ao proibido / contradiz o livro:**
- Narração sugere que Gandalf chega com Sauron presente no mesmo plano sem indicação visual, o que pode levar a leitura de encontro; o prompt não cria contradição direta

**Sem ficha:** Havres Gris (Portos Cinzentos) (fundo)

Prompt original:
```
Gandalf the Grey, an old man with a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard and immense black boots, leaning on a wooden staff, seen small and from behind, face not visible, walking alone on a long empty road across wild grey moorland at dusk, vast stormy sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gandalf the Grey, an old man seen small and from behind, face not visible, long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf over a long white beard falling below the waist, immense black boots, leaning on a wooden staff, walking alone along a long empty road that winds down toward a grey sea harbour under a dusk sky, distant pale grey towers and a faint shore of white stone at the edge of the water, vast stormy sky with a narrow band of light on the horizon; faint red glint far above in the clouds only as a small flicker, no visible eye; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I002 · corrigir (7/10)

Acerta o essencial: Círdan alto, velho, de cinzento e barba prateada, visto de costas, sem rosto; chegada solitária de Gandalf, que concorda com 'chegadas separadas' de Istari; porto cinzento, sem mármore nem sol de meio-dia. Falta descrever o chapéu azul de Gandalf, que a ficha exige no Cinzento; a cena, porém, é a chegada por mar (UT: 'grey-clad'), então o chapéu deve aparecer como traço visível, não como cor de figurino.

**Falta do obrigatório:**
- Gandalf sem o chapéu azul alto e pontudo, marca do Cinzento na ficha (Hobbit cap. 1 e SdA I.1); o prompt descreve só capa cinza e cajado
- Gandalf sem sobrancelhas espessas e barba longa, traços que a ficha lista como obrigatórios e que podem ficar invisíveis de costas ou em perfil distante

Prompt original:
```
Círdan the Shipwright, a very tall and very old Elf lord in grey robes with a long silver beard, seen from behind or in far profile, face not visible, standing on a grey stone quay of a quiet harbour between grey hills at dawn, watching a small grey-cloaked old man with a staff walk up from a grey ship; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Círdan the Shipwright, a very tall and very old Elf lord in long grey robes with a long silver beard, seen from behind or in far profile, face not visible, standing on a grey stone quay of a quiet harbour at the Grey Havens (Mithlond): a long narrow firth between grey mountains, pale grey mist over still water, dawn light. A small old wanderer in a long grey cloak, with a tall pointed blue hat, a silver scarf and a staff, seen from behind at a distance, face not visible, walks up the quay from a pale grey ship moored at the stone steps; no close-up of any face; romantic 19th-century oil painting, muted grey and silver palette, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I003 · corrigir (4/10)

O figurino de Gandalf (chapéu azul alto e pontudo, capa cinza, cachecol prateado, barba branca, botas pretas enormes, cajado, de costas) está fiel à ficha. A cena, porém, não mostra a chegada por mar nos Portos Cinzentos que a narração descreve e não ancora Gandalf como o último dos Istari; o Olho de Sauron sobre a torre é aceitável só como presença distante, como a ficha de Sauron permite.

**Falta do obrigatório:**
- Gandalf cinzento deve ter chapéu azul alto e pontudo com aba (o prompt pede chapéu azul, ok), mas a cena não mostra o contexto de Gandalf como o mais jovem na aparência e o menor dos Istari; o prompt não ancora a cena nos Portos ou em outro lugar definido pelo texto (o prompt cria um cume de colina genérico)
- Gandalf de cinzento deve ter cajado e capa cinza, presentes, porém o prompt pede 'immense black boots' e isso está correto; falta indicar que é o único mago na cena (istari sozinho, chegada separada)
- Narração cita a chegada dos Istari por mar; a imagem não mostra porto nem mar, então a cena não corresponde ao texto

**Induz ao proibido / contradiz o livro:**
- Imagem de colina com torre negra e olho vermelho sobre Gandalf sugere Gandalf em Mordor/Barad-dûr, mas o texto só cita os Istari e Sauron em termos gerais; o Olho visto de longe sobre nuvens de Barad-dûr é aceitável apenas como presença, não como encontro
- Narração sugere que Gandalf recebeu ordem de não opor poder a Sauron (correto no UT), mas a cena não deve mostrar confronto nem olho de Sauron como ameaça direta a Gandalf

**Sem ficha:** Havres Gris / Mithlond (fundo)

Prompt original:
```
Gandalf the Grey, an old man with a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard and immense black boots, leaning on a wooden staff, seen small and from behind, face not visible, a tiny figure on a hilltop facing a far horizon of black jagged mountains under a red-glowing sky; a great lidless eye of red fire seen only as a distant glowing presence in dark clouds above a black tower, no body, no figure; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A tiny solitary figure seen from behind and small in the frame, an old man in a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard, immense black boots, leaning on a wooden staff, standing on a grey stone quay at the edge of a long grey firth at dusk, a white ship moored behind him, grey shores and low dark hills in the distance, cold silver-grey light; far away on the horizon, above dark distant clouds over a black mountain fortress with pinnacles and an iron crown, a faint red glow of a single distant eye, very small and remote; no close-up of any face, no figure of the eye, no body; romantic 19th-century oil painting, muted palette, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I004 · corrigir (5/10)

Acerta ao mostrar uma hoste de figuras de luz sem rosto, em escala de paisagem, o que respeita a ficha valar e a ficha guerre-colere. Falta o que identifica a Guerra da Ira: estandartes brancos, Vanyar e Noldor, e as montanhas como os três picos de Thangorodrim com fumaça, além de Eärendil e as águias no céu.

**Falta do obrigatório:**
- Estandartes brancos da hoste, com Vanyar e Noldor visíveis em armadura élfica, sem rosto
- Três picos negros de escória com fumaça escura no topo, se as montanhas forem Thangorodrim
- Navio de chama branca de Eärendil e águias (Thorondor à frente) no céu
- Batalha sugerida em escala de paisagem, com a terra partida

**Induz ao proibido / contradiz o livro:**
- "Armoured figures" sem especificar élficos pode virar soldados humanos com armadura de filme
- "Dark northern mountains" genéricas sugerem montanhas naturais, proibidas; na Guerra da Ira as montanhas são Thangorodrim
- Nenhuma menção a fumaça ou escória, então o cenário pode sair como serra nevada ou rochosa cinza-clara, o que a ficha proíbe
- Na narração a frase é genérica e não indica o evento; a cena fica ambígua entre a Guerra da Ira e outra batalha, então a imagem deve ancorá-la na Guerra da Ira
- Ancalagon, o dragão negro, é obrigatório na ficha mas não aparece no prompt; não foi incluído aqui porque exigiria ficha própria, e a cena só fica completa se ele for tratado como central

Prompt original:
```
An immense host of radiant armoured figures made of light descending upon dark northern mountains under starlight, the land trembling, seen from very far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, wide panoramic landscape, no text, no letters, no frame, no blood, no visible faces, no film or actor likeness. Far away, a vast host descends from the starlit northern sky: radiant unclad figures of white light without faces, and beneath them a long line of Elven warriors in pale armour marching under white banners. On the northern horizon rise three black peaks of piled ash and slag, the threefold towers of Thangorodrim, with thick dark smoke pouring from their tops against a darkened sky. The plain below is cracked and broken, the land trembling. High above, a single ship of white flame sails through the stars, with great eagles circling around it, the eagle king at their head.
```

## Cena I005 · corrigir (5/10)

O prompt está dentro do estilo do canal (sem rosto, sem texto, sem moldura, pintura romântica) e a ideia de mundo que se quebra é coerente com a narração. Falta, porém, dizer qual dos eventos canônicos é mostrado, pois o gerador não conhece o livro e a cena fica vaga.

**Falta do obrigatório:**
- Narração fala da vitória do Mal três vezes e da quebra do mundo: a cena genérica de costa desmoronando não identifica nenhum dos episódios canônicos (ex.: Beleriand afundando na Guerra da Ira, ou a queda de Númenor).

**Induz ao proibido / contradiz o livro:**
- Costa verde se partindo com mar invadindo por uma fenda sugere cataclismo genérico ou o fim de Númenor sem identificação; o prompt não é fiel ao texto e ao livro sem especificar o episódio.

**Sem ficha:** Beleriand (fundo), Númenor (fundo)

Prompt original:
```
A vast green land breaking apart: cliffs collapsing and the sea rushing in through a great rift, seen from high above under a stormy twilight; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting of the drowning of Beleriand at the end of the War of Wrath: a vast green coastal land breaking apart, cliffs collapsing and the sea rushing in through a great rift, seen from high above under a stormy twilight, distant jagged mountain peaks in the haze; no close-up of any face; no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I006 · corrigir (6/10)

Acerta ao mostrar a onda verde coroada de espuma, a tempestade e a ausência de rostos, em estilo de pintura romântica. Erra ao não mostrar a ilha em forma de estrela de cinco pontas, o Meneltarma no centro e a cidade de Armenelos junto ao monte, e ao sugerir torres brancas à maneira da Atlântida de Platão, que a ficha proíbe.

**Falta do obrigatório:**
- Ilha de Númenor vista de cima com contorno de estrela de cinco pontas
- Montanha alta e íngreme isolada no centro da ilha (Meneltarma), com cume aberto, sem templo
- Nuvens em forma de águia antes da onda

**Induz ao proibido / contradiz o livro:**
- Cidade com torres brancas e jardins lembra a Atlântida clássica de Platão (anéis concêntricos), que a ficha proíbe; a cidade deve ser Armenelos, de pedra, junto ao monte
- Ilha vista de longe sem contorno de estrela pode virar ilha redonda genérica, proibida pela ficha
- Onda descrita apenas como 'mountainous green wave', sem subir pela montanha nem coroada de espuma explícita; a ficha pede onda verde e fria coroada de espuma subindo pela encosta

Prompt original:
```
A mountainous green wave crowned with foam rising over a coastal city of tall white towers and gardens, the towers about to be swallowed, dark storm sky, seen from far away, no people visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, seen from high above over the Sea: the island of Númenor shaped like a five-pointed star outline, a single tall steep mountain rising at its centre with an open unroofed summit, the city of Armenelos built of grey and pale stone with great towers and harbour quays on a hill beside the mountain, tall masts of ships forming a forest along the harbour, a sky of dark storm clouds with one cloud shaped like a great eagle with spread wings above the island, a mounting green cold wave crowned with white foam climbing up the flanks of the mountain and sweeping over the lower land, deep chasm opening in the dark sea, no people visible, no close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I007 · corrigir (7/10)

Está certo: a ilha em forma de estrela de cinco pontas, a montanha isolada no centro (Meneltarma), o abismo no mar sob a tempestade e a ausência de rostos seguem a ficha. Falta descrever a cidade de pedra com torres no monte junto à montanha e deixar explícito que o cume do Meneltarma é aberto, sem templo, e que a onda verde coroada de espuma sobe pela montanha.

**Falta do obrigatório:**
- Contorno de estrela de cinco pontas visível na ilha vista de cima (o prompt diz 'five-pointed star' mas a forma precisa ser clara)
- Cidade de pedra com torres (Armenelos) no monte junto ao Meneltarma

**Induz ao proibido / contradiz o livro:**
- Ilha 'great island' sem indicar o contorno estrelado pode virar ilha redonda genérica; o prompt deve reforçar o formato de pentagrama
- A narração diz 'avalée com ses tours blanches' e 'l'Atlantide', mas o prompt não deve sugerir anéis concêntricos de Platão; o prompt atual não induz isso, porém a referência à Atlântida pede cuidado para não virar cidade concêntrica

Prompt original:
```
Númenor, a great island shaped like a five-pointed star in the middle of a vast ocean, green and fertile, with a tall lone sacred mountain, the Meneltarma, rising at its centre, seen from very high above, sinking into a vast whirlpool abyss opening in the dark sea under a storm; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Númenor seen from very high above, a great green and fertile island in the shape of a clear five-pointed star (pentangle) in the middle of a vast dark ocean, with a central tall, steep, isolated mountain, the Meneltarma, rising at its centre with a bare open summit and no temple or building on top; on a hill beside the mountain, a white stone city with tall towers, Armenelos, and a harbour with great ships; above, storm clouds shaped like great eagles; at the centre of the sea a vast whirlpool abyss opens in the dark water under the storm, drawing the island's edge down into it, a green cold wave crowned with foam climbing the flanks of the mountain; no close-up of any face, figures tiny or absent; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I008 · corrigir (8/10)

Acertos: silhuetas de luz sem rosto, círculo de tronos ao ar livre e a menção a Valinor respeitam a ficha de valar. Falta descrever a cidade de Valmar com portões dourados e o monte Ezellohar, além das Pelóri ao fundo; sem isso o gerador tende ao panteão grego.

**Falta do obrigatório:**
- Círculo de tronos em conselho junto a um portão dourado de cidade (Máhanaxar/Valmar): o prompt mostra um anel de tronos num monte verde, mas não nomeia nem mostra a cidade dourada perto dos tronos
- Planície fértil com campos e jardins, a oeste das muralhas das Pelóri (montanhas altíssimas e nevadas), que é o cenário obrigatório de Valinor

**Induz ao proibido / contradiz o livro:**
- Ausência de Ezellohar e dos portões dourados de Valmar deixa o cenário genérico, abrindo espaço para um templo grego ou colunata de mármore (proibido)
- Luz dourada genérica sem indicar se são as Árvores (Telperion prateada e Laurelin dourada) ou Sol; o livro exige luz coerente com a época

Prompt original:
```
the Valar, vast majestic figures made of light, faceless and featureless, like towering silhouettes of radiance, seated in a great ring of thrones on a green hill under golden light in the Blessed Realm, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Vast majestic figures of pure light, faceless and featureless, towering silhouettes of radiance, seated in a great ring of thrones of council on a green mound (Ezellohar) before a city gate of hammered gold, in the Blessed Realm of Valinor; the city of Valmar behind them with silver domes and bell towers gleaming; a broad fertile plain of golden wheat and green fields stretching to a range of sheer, dreadful mountains with crowns of white ice (the Pelóri) on the horizon; light of the two Trees, silver from Telperion and gold from Laurelin, mingling in the sky; seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no Greek temple, no marble columns, no film or actor likeness
```

## Cena I009 · corrigir (3/10)

O prompt é neutro e não viola proibidos (sem rosto, sem panteão grego, sem texto legível). Porém a narração é sobre os Valar e o Máhanaxar, e a imagem de um livro antigo não mostra nada do obrigatório da ficha valar: silhueta majestosa sem rosto ou círculo de tronos junto a portões dourados.

**Falta do obrigatório:**
- Valar como luz/silhueta majestosa sem rosto, ou círculo de tronos ao ar livre perto de cidade dourada (Máhanaxar)

**Induz ao proibido / contradiz o livro:**
- Prompt não mostra nenhum elemento ligado aos Valar, só um livro genérico; a narração fala dos Valar e do texto que os descreve, o que pede identificação visual; ênfase em livro sem relação com os Valar deixa a cena desconectada da narração, mas não há proibido gravemente violado

Prompt original:
```
An old leather-bound book lying open on a dark wooden desk by candlelight, thick yellowed pages, a ribbon bookmark, no readable letters; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Open ancient book on a dark wooden desk, but beyond it, through a tall window, a vast open-air council of luminous majestic silhouettes seated on a ring of thrones on a high plateau at dusk, golden gates of a shining white city glowing in the distance, no faces visible, figures without features, a faint light from beyond the stars above; thick yellowed pages, ribbon bookmark, no readable letters; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I010 · corrigir (6/10)

A cena é discreta e respeita o proibido: só mão e manga, sem rosto nem ator. Porém a ficha exige que Gandalf cinzento tenha chapéu azul alto e pontudo e capa longa cinza, e o prompt não deixa isso visível; a manga de lã cinza é compatível com a capa, mas falta o chapéu azul como marca reconhecível do personagem.

**Falta do obrigatório:**
- chapéu azul alto e pontudo (visível como cor no Gandalf cinzento)
- contexto de Gandalf cinzento ou branco, indicado pela cor da manga/capa
- cajado sem cor de filme

**Induz ao proibido / contradiz o livro:**
- manga de lã cinza sem indicar figura cinzenta/azulada pode ser lida como chapéu/capa cinza de filme; prompt não fixa a identidade visual do personagem
- a narração cita 'la main de Gandalf' como símbolo de Narya/do mago, mas a cena não mostra Narya nem deixa claro o anel; não há violação grave, apenas ambiguidade

Prompt original:
```
An old man's hand in a grey wool sleeve closed into a loose fist resting on the knob of a wooden staff, only the hand and sleeve visible, nothing visible in the hand, warm firelight; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
An old man's hand in a long grey woollen cloak sleeve closed into a loose fist resting on the knob of a gnarled plain wooden staff, only the hand and sleeve visible at the lower edge of the canvas, a silver-threaded scarf end and the hem of a grey cloak falling beside it, a tall pointed blue hat brim just visible at the upper edge in deep shadow, nothing visible in the hand, warm firelight; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I011 · passa (9/10)

Cena fiel à ficha do Conselho Branco: Gandalf cinzento com chapéu azul alto e pontudo, capa cinza, cachecol prateado, barba branca e botas pretas, de costas e pequeno; Saruman de branco à cabeceira, chefe do conselho, como pede a ficha; elfos nobres em sombra cobrem os membros élficos sem nomeá-los. A narração (Gandalf pedindo ataque e sendo vencido) combina com o conselho, e não há rostos em close nem elementos de filme.

## Cena I012 · corrigir (5/10)

O prompt acerta o tom crepuscular, o navio branco atracado no cais e a figura de costas, sem close de rosto. Falta identificar Gandalf (de branco, de pé ao lado do cavalo cinzento) e Círdan com barba longa, e descrever o firth com montanhas em volta, conforme a ficha mithlond. A mão fechada precisa mostrar a pedra vermelha de Narya para casar com a narração.

**Falta do obrigatório:**
- Círdan alto e velho com barba longa e olhos brilhantes, figura de branco no cais ao lado do grande cavalo cinzento (o prompt mostra só uma figura cinza de costas, sem identificar quem é)
- Gandalf de pé ao lado do cavalo cinzento, com Narya de pedra vermelha visível na mão (na partida o texto mostra Gandalf de branco no cais)
- Porto élfico à beira de braço de mar longo e estreito (firth) com montanhas ao redor; o prompt não situa o porto no golfo de Lhûn

**Induz ao proibido / contradiz o livro:**
- Gandalf de capa cinza e figura genérica sugere o figurino cinzento; na cena da partida ele aparece de branco, de pé ao lado do cavalo
- Mar aberto e cais isolado sem terra à vista contradizem a ficha (porto em firth com montanhas)
- Mão fechada escondendo algo sugere o anel oculto, mas a ficha diz que Narya é usado abertamente nos Portos; a narração é sobre o que ele escondia até o fim, então o detalhe é coerente só se a pedra for mostrada na mão

Prompt original:
```
A tall white ship with grey sails moored at a grey stone quay at sunset, a small old figure in a grey cloak seen from behind walking toward it, one hand closed at his side; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A tall white ship with grey sails moored at a grey stone quay of an elven haven on a long narrow firth, grey mountains rising on both shores under dusk light of late autumn; on the quay a tall old figure with a long grey beard and keen starlike eyes, robed in white, stands with his back turned beside a great grey horse; beside him a small old figure in white robes, seen from behind, walking toward the ship, one hand raised open showing a small red stone glowing like fire; grey sea and pale sky, melancholic palette; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I013 · passa (7/10)

A cena é genérica (livro de crônicas numa biblioteca de pedra) e não mostra nem nomeia entidades de Tolkien com ficha; a narração fala dos Apêndices de O Senhor dos Anéis e da Cronologia do Terceiro Âge, o que o prompt sugere de forma vaga, sem contradizer o livro. Estilo respeitado: sem texto legível, sem rosto em close, sem moldura. Como não há entidade central a descrever, o prompt está aceitável, mas poderia mostrar algo mais ligado aos Apêndices.

## Cena I014 · corrigir (4/10)

O prompt acerta a paleta cinza e a luz de amanhecer para Mithlond, mas mostra só um navio e nenhum Istari, então não ilustra a chegada que a narração descreve. A ficha exige chegadas separadas, com Saruman primeiro e sozinho, e o mar aberto sem terra à vista contradiz o firth cercado de montanhas.

**Falta do obrigatório:**
- Chegada separada dos Istari: Saruman sozinho e primeiro, cabelo negro, veste branca; depois os Azuis, de azul-mar, e por último Gandalf, o menor e mais velho na aparência, de cinza com cajado; Radagast de castanho-terra
- Forma de homens idosos, com corpos reais, chegando do Oeste pelo mar
- Porto em Mithlond: braço de mar longo e estreito (firth) entre montanhas, cais cinzento, navios cinzentos

**Induz ao proibido / contradiz o livro:**
- Cena mostra um único navio cinzento com todos os Istari juntos, contradizendo os 'different times' e 'came alone' da ficha
- Mar aberto sem terra em volta contraria a geografia do Golfo de Lhûn (montanhas ao redor)
- Narração menciona a Grande Forêt Verte, mas o prompt não a mostra; a sombra sobre Mirkwood é contexto e não precisa aparecer

**Sem ficha:** Grande Forêt Verte (Mirkwood) (fundo), Mirkwood (fundo)

Prompt original:
```
A single grey ship with grey sails gliding into a quiet harbour at the head of a long gulf between grey hills at dawn, mist on the water, a grey stone quay; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Dawn at Mithlond, the Grey Havens, at the head of a long narrow firth of the Gulf of Lhûn, enclosed by grey hills and mountains; a grey stone quay with low grey stone houses. Alone on the water first, a single grey-sailed ship approaches the quay with its prow turned toward the land, mist lying low on the water; on the quay, far off and small, a tall figure in long white robes with black hair stands with a staff, seen from behind. In the distance, later, a second small figure in sea-blue robes steps onto the stones, then another in earthen brown, then, last of all, an old grey-clad figure leaning on a staff, shorter than the others, seen from behind and in profile. Muted silver and grey palette, cold dawn light breaking through the mist, melancholy tone; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I015 · corrigir (6/10)

Gandalf está bem descrito conforme a ficha: chapéu azul pontudo, capa longa, cachecol prateado, barba branca, figura pequena de costas sem rosto, sem close, respeitando o estilo do canal. O prompt não cita Sauron visualmente, e a narração (Tolkien, sobre mensageiros contra Sauron) é livre; a cena é de união, não de batalha, o que é fiel. Ajuste sugerido: tirar 'village square' e 'elves' sem referência e deixar a cena de Gandalf entre figuras genéricas de povos livres.

**Falta do obrigatório:**
- Chapéu azul alto e pontudo com aba larga (o prompt diz 'tall pointed blue hat with a wide brim', correto, mas a capa e o chapéu devem ser lidos como cinza/azul conforme o livro)
- Cachecol prateado visível (presente no prompt, correto)
- Figura pequena, de costas, com cajado: presente

**Induz ao proibido / contradiz o livro:**
- Narração fala de messagers enviados para contestar Sauron: a cena mostra Gandalf pregando a uma multidão de homens e elfos em praça, o que o livro não descreve (é livre), mas o prompt põe 'elves' sem base de cena e 'village square' sem lugar canônico
- Sauron aparece na narração e não está representado: não há problema de figura, mas a cena deve evitar sugerir o Olho ou o Nécromante

**Sem ficha:** Istari (os Magos) (fundo)

Prompt original:
```
Gandalf the Grey, an old man with a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard and immense black boots, leaning on a wooden staff, seen small and from behind, face not visible, standing in a village square among a small crowd of men and elves who listen to him, evening light, all figures small; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gandalf the Grey, seen small and from behind, face not visible, an old man leaning on a wooden staff, long grey cloak, tall pointed blue hat with a wide brim, silver scarf, long white beard visible at the side, immense black boots, standing before a small gathering of men and elves in an open green valley at dusk, low golden evening light, all figures small and distant; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I016 · passa (8/10)

A cena é um objeto sem figura, o que evita qualquer representação de Sauron ou dos Istari, e respeita as negativas de rosto e de filme. O cajado de madeira fica ligado aos Istari (ficha istari, 'leaning on a staff'), e a espada fechada não sugere nenhuma forma proibida. Como a narração é uma proibição e não mostra ação, o prompt apenas sugere o tema sem violar nada.

## Cena I017 · passa (8/10)

O prompt descreve a fortaleza negra e colossal de Barad-dûr com ameias e torres, e mostra o Olho de chama vermelha só como presença entre nuvens, sem corpo nem rosto, o que respeita a ficha de Sauron na Terceira Era. Falta apenas citar explicitamente a 'coroa de ferro' e os pináculos cruéis do topo, que são obrigatórios na ficha de Barad-dûr; a 'torre de ferro e pedra' do prompt cobre parcialmente isso.

## Cena I018 · corrigir (4/10)

Está certo o velho de costas, com cajado, na praia cinzenta ao amanhecer, e a ausência de rosto. Está errado a coluna de luz que desce do céu e forma o velho: a narração diz que eles vieram em corpos de homens reais, "pas dans leur gloire", e a ficha istari proíbe a exibição de forma majestosa. A correção é mostrar um homem idoso, cansado e encharcado, que desembarca sozinho de um pequeno barco na praia, sem nenhuma luz no céu.

**Falta do obrigatório:**
- Corpo real de homem idoso, com peso e cansaço visíveis, e não uma aparição
- Chegada por mar, em barco ou na água da praia, sozinho (a ficha diz que chegaram separados)
- Roupa cinzenta e cajado, para ser lido como Gandalf, o último a chegar, mais baixo e mais velho na aparência

**Induz ao proibido / contradiz o livro:**
- Coluna de luz prateada descendo do céu: é a 'gloria' que o próprio texto nega ("Pas dans leur gloire") e uma manifestação de poder majestoso, proibida pela ficha istari ("forbidden to reveal themselves in forms of majesty")
- A forma nasce da luz em vez de chegar em corpo de homem, o que contradiz "real and not feigned" e "in the shape of Men"

Prompt original:
```
On a grey seashore at dawn, a pillar of soft silver light coming down from the sky and taking the shape of a small old man with a staff, seen from behind, waves around his feet; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A lone old man in a grey travelling cloak, stooped and weary, leaning on a plain wooden staff, stepping out of a small wooden sea-boat onto a grey pebble shore at dawn, the cloak soaked and clinging to his legs, shallow waves washing around his boots, a pale grey-blue sky with a thin band of pink light on the horizon, a distant pale harbour with grey stone quays, seen from behind at a three-quarter angle, no close-up of any face, figure small in the wide landscape, romantic 19th-century oil painting, soft muted colours, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I019 · corrigir (5/10)

A ficha de Gandalf (Cinzento, TA 2941) exige chapéu azul alto e pontudo, capa cinza, cachecol prateado, barba branca longa e botas pretas enormes; o prompt cita quase tudo, mas não garante que o chapéu azul fique visível e não há relação de cena com a narração N013, que fala de corpos humanos reais e não de Gandalf. A cena é invenção sem texto de base, então o prompt deve ser reescrito para uma imagem fiel ao trecho ou ao menos sem prometer um momento específico do livro.

**Falta do obrigatório:**
- chapéu azul alto e pontudo com aba (o prompt descreve 'tall pointed blue hat' apenas de forma parcial e a cena não o mostra visível, pois o personagem está de costas e encapuzado)
- barba branca longa e sobrancelhas espessas (podem ficar ocultas, mas deve constar na descrição)

**Induz ao proibido / contradiz o livro:**
- a narração (N013) fala de 'corpos de homens' que passam fome, frio e podem ser feridos, mas o prompt cria uma cena noturna de chuva com Gandalf acampado sozinho, sem ligação visível com o texto; a cena não corresponde ao trecho narrado e não há base no livro para essa fogueira específica, então o detalhe é invenção sem âncora no texto
- o prompt chama o personagem de 'old man with a long grey cloak' e 'cloak drawn tight', o que está coerente com o Cinzento, mas deixa a fogueira na chuva sem fonte textual

Prompt original:
```
Gandalf the Grey, an old man with a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard and immense black boots, leaning on a wooden staff, seen small and from behind, face not visible, sitting hunched by a small campfire in the rain in a wild rocky land at night, his cloak drawn tight against the cold; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gandalf the Grey, seen small and from behind in a wild rocky land at night, an old man in a long grey cloak with a silver scarf, a tall pointed blue hat with a wide brim, long white beard falling below the waist visible at the side, immense black boots, leaning on a wooden staff, standing or sitting hunched by a small campfire in cold rain, cloak drawn tight against the cold, face not visible; no close-up of any face; romantic 19th-century oil painting, dramatic moonlight through clouds, wet stones and dark heath, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I021 · passa (9/10)

O Gandalf está bem descrito conforme a ficha: chapéu azul alto e pontudo, capa longa cinza, cachecol prateado, barba branca longa, botas pretas enormes e cajado, visto de costas e pequeno, sem rosto, o que respeita o estilo do canal. A cena ilustra bem a ideia da narração (conselho e encorajamento, sem fazer o trabalho pelos outros). Sauron é só nomeado na narração e não aparece no prompt, o que não gera conflito com a ficha; o salão é genérico e não contradiz o livro.
