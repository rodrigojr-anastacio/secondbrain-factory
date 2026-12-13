# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.019 · 12/12/2026 21:34 · `tools/lore_check.py prompts`
- Resultado: passa 4 · corrigir 5 · bloqueio 1
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Pelóri (montanhas), Valmar
- Fichas recomendadas (entidade só de fundo, não bloqueia): Ilúvatar, Orodruin, mar sombrio exterior

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I073 | 9 | passa | ar-pharazon, numenor, sauron, valar | — |
| I074 | 8 | passa | numenor, sauron, valar | — |
| I075 | 8 | passa | ar-pharazon, numenor, sauron, valinor | — |
| I076 | 8 | passa | gwaihir, numenor, valar | — |
| I077 | 6 | corrigir | manwe, taniquetil, valar | Cume do Taniquetil com neve eterna, acima das nuvens, descrito como montanha alta de cordilheira à beira do mar (a ficha de taniquetil pede o pico, não só 'highest mountain'); Águias/falcões como mensageiros de Manwë (presentes no prompt, mas sem especificar que são mensageiros); Ilmarin/salões acima da neve, se o cume aparecer; Raio de luz vinda do alto pode ser lido como raio de Zeus; o prompt diz 'no lightning bolt' mas a coluna de luz precisa ser claramente um raio de luz branca, não um feixe elétrico; 'Standing alone' e 'lifting his hands' são livres, mas a cena não tem base no livro para mostrar Manwë sozinho: o texto diz que ele chamou Ilúvatar na montanha, com os Valar, e que estes deixaram o governo; a cena deve mostrar isso sem inventar ação isolada; Ilúvatar aparece na narração como 'Créateur' e no prompt como luz; a ficha valar proíbe Ilúvatar como figura, e o prompt só sugere luz vinda de além das estrelas, o que é adequado, mas precisa ficar explícito que é apenas luz; Cetro de safira e o estilo 'majestic tall figure' podem aproximar de rei medieval com coroa; a ficha proíbe coroa de ouro maciça, o que o prompt não tem, mas vale evitar elmo ou armadura |
| I078 | 5 | corrigir | numenor, taniquetil, valar | Onda verde e fria, coroada de espuma, subindo pela encosta da montanha central (Meneltarma), que o prompt omite apesar de estar na narração; Ilha vista como estrela de cinco pontas (a ficha exige o contorno, mesmo de longe); Cidade de pedra com torres (Armenelos ou os portos) visível na ilha, como a ficha pede; Montanha alta e íngreme isolada no centro da ilha, com cume aberto e sem templo; Nuvem em forma de águia sobre o mar, como sinal antes da Queda; 'Smoke rising to heaven' é acréscimo que o livro não traz (o texto fala de águas que descem ao abismo e de névoa); substituir por névoa e borrifo; O prompt não diz a forma da ilha, e uma ilha redonda genérica é proibida quando vista de cima |
| I079 | 7 | corrigir | numenor, taniquetil, valar | abismo que se abre no mar, sob a ilha (Akallabêth: 'a great chasm opened in the sea'); frota dos Númenóreans sendo tragada pelo abismo, com velas e bandeiras douradas e negras; cidade de pedra com torres (Armenelos) no monte junto ao Meneltarma, para situar a ilha |
| I080 | 6 | corrigir | barad-dur, derniere-alliance, elfes, sauron | Isildur (homem alto, com o fragmento do punho de Narsil e o Anel liso de ouro) não aparece; a cena não mostra o corte do Anel nem o toco da espada; Sauron como presença visível: o Olho de chama vermelha acima da torre, sem figura humana; Gil-galad e Elendil não aparecem (o prompt não os descreve; mas a narração os cita); Torre com 'cruel pinnacles like an iron crown' está ok, mas 'no single thin tower' e 'spur of dark mountains' são aceitos; nenhum proibido direto; Narração cita a queda de Gil-galad e Elendil e o corte do Anel; o prompt mostra só o cerco, o que é aceitável como cena de fundo, mas o prompt não deve sugerir batalha em andamento; Hoste 'camped' sem combate está correto; não há sangue nem close de rosto |
| I081 | 6 | corrigir | anneau-unique, barad-dur, derniere-alliance, elfes, orodruin, sauron | Barad-dûr precisa aparecer como fortaleza negra colossal, com muitas torres, pináculos cruéis e a coroa de ferro na torre mais alta; 'a black tower' é genérico e pode virar torre qualquer; Hoste de elfos e homens com estandartes diante da torre negra, que a ficha de derniere-alliance lista como obrigatória; a cena só mostra Isildur; Se a montanha é o Orodruin (a narração não o nomeia, mas o cenário fumegante sugere), faltam o cone vulcânico alto sobre planície de cinza, o topo envolto em fumaça e nuvem, e o fato de que a Torre fica longe, não na encosta |
| I083 | 7 | bloqueio | elfes, valinor | Valmar como cidade de cúpulas de prata e portões de ouro na planície, com o monte verde Ezellohar diante do portão oeste (ficha valinor, Obrigatório); Muralha das Pelóri com neve e cumes altíssimos, lado de fora negro e liso (ficha valinor, linha do tempo); Luz coerente: Árvores (Telperion prateada, Laurelin dourada) ou Sol/Lua, sem as Árvores vivas junto com Sol (ficha valinor, Obrigatório); Figuras de Elfos altos e esguios, pequenos e de costas, sem sinal de velhice (ficha elfes, Obrigatório); Tom 'banhado em luz prateada e dourada' sem indicar que é a luz das Árvores; ambiguidade pode levar a Sol e Árvores juntos, proibido pela ficha valinor; Ausência de referência a Eldamar/Tirion: o prompt não deixa claro que a cidade é Valmar e não uma cidade branca escalonada estilo Gondor, risco de confusão com Minas Tirith; Narração diz que 'ils avaient tenté de garder et d'isoler les Elfes': o prompt mostra Elfos vivendo em paz sem a ideia de isolamento; não contradiz, mas a cena fica genérica |

## Cena I073 · passa (9/10)

Ar-Pharazôn está descrito como rei alto e orgulhoso, de ouro e coroa dourada, sem rosto visível, como pede a ficha. Sauron aparece encapuzado, de longe e sem monstruosidade, conforme a forma nobre da Segunda Era; não há batalha nem armadura de filme. A cena em Armenelos é coerente com a ficha de Númenor, que localiza a cidade no monte junto ao Meneltarma, e a narração sobre os Valar é só verbal, sem figuração. O prompt não precisa de correção.

## Cena I074 · passa (8/10)

Está certo: o templo é circular na base, com paredes de grande espessura, sobre a colina no meio de Armenelos, como diz a ficha de Númenor (Akallabêth). Não mostra rosto nem figura de Sauron, e o templo fica na cidade, não no cume do Meneltarma, então não cai no proibido. Detalhes que o livro não traz (cúpula prateada, fumaça negra, telhados dourados) são livres, mas a cúpula se aproxima de um templo romano; se quiser ficar mais fiel, use um volume maciço sem cúpula.

## Cena I075 · passa (8/10)

A frota com mastros como floresta sobre montanhas, velas como nuvem sombria e bandeiras douradas e negras segue fielmente The Silmarillion, Akallabêth (ficha numenor). A cena não mostra Ar-Pharazôn nem Sauron, e não induz nenhum proibido: sem rostos, sem batalha, sem elementos de filme. O vermelho do céu é livre, e a rota a oeste em direção a Aman é coerente com o texto.

## Cena I076 · passa (8/10)

Está certo: as nuvens em forma de águia com as asas abertas ao norte e ao sul seguem a ficha de Númenor (The Silmarillion, Akallabêth), e a cidade de pedra sobre a colina junto a uma montanha alta e íngreme corresponde a Armenelos ao pé do Meneltarma. Gwaihir foi detectado pelo nome, mas não aparece na cena, então não entra; "les Aigles des Seigneurs de l'Ouest" é perífrase dos Valar, que também não se veem, e o "roi" da narração é Ar-Pharazôn, que a cena não mostra. Raios sob as asas e pôr do sol vermelho não estão no texto, mas são atmosfera livre e não contradizem o livro.

## Cena I077 · corrigir (6/10)

O prompt acerta a veste azul, o cetro de safira, a ausência de rosto em close e a negativa contra Zeus, todos alinhados à ficha manwe. Falta, porém, situar a cena no Taniquetil como o livro descreve (cume de neve eterna acima das nuvens, à beira do mar) e explicitar que Manwë chama Ilúvatar junto aos Valar, cujo governo é deixado de lado, em vez de um homem sozinho.

**Falta do obrigatório:**
- Cume do Taniquetil com neve eterna, acima das nuvens, descrito como montanha alta de cordilheira à beira do mar (a ficha de taniquetil pede o pico, não só 'highest mountain')
- Águias/falcões como mensageiros de Manwë (presentes no prompt, mas sem especificar que são mensageiros)
- Ilmarin/salões acima da neve, se o cume aparecer

**Induz ao proibido / contradiz o livro:**
- Raio de luz vinda do alto pode ser lido como raio de Zeus; o prompt diz 'no lightning bolt' mas a coluna de luz precisa ser claramente um raio de luz branca, não um feixe elétrico
- 'Standing alone' e 'lifting his hands' são livres, mas a cena não tem base no livro para mostrar Manwë sozinho: o texto diz que ele chamou Ilúvatar na montanha, com os Valar, e que estes deixaram o governo; a cena deve mostrar isso sem inventar ação isolada
- Ilúvatar aparece na narração como 'Créateur' e no prompt como luz; a ficha valar proíbe Ilúvatar como figura, e o prompt só sugere luz vinda de além das estrelas, o que é adequado, mas precisa ficar explícito que é apenas luz
- Cetro de safira e o estilo 'majestic tall figure' podem aproximar de rei medieval com coroa; a ficha proíbe coroa de ouro maciça, o que o prompt não tem, mas vale evitar elmo ou armadura

**Sem ficha:** Ilúvatar (fundo)

Prompt original:
```
Manwë, King of the Valar, a majestic tall figure in sapphire-blue robes holding a sapphire sceptre, eagles around him, seen far away from behind (no lightning bolt, not Zeus), standing alone on the snowy summit of the highest mountain above the clouds, lifting his hands toward a single shaft of pure white light coming down from beyond the stars (no figure in the light); no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Manwë, Lord of the Breath of Arda, a tall majestic figure seen from behind in sapphire-blue robes, holding a sapphire sceptre, with hawks and eagles circling around him, standing on the everlasting snow of the highest peak of Taniquetil, a white mountain rising above the clouds beside a vast sea-facing mountain range, his arms raised toward a single shaft of pure white light descending from beyond the stars (the light is only light, no figure inside it); calm, peaceful, kingly bearing, no weapons, no crown, no armour, no lightning bolt, not Zeus; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I078 · corrigir (5/10)

O prompt acerta o essencial: o abismo no mar que engole a frota, as cataratas e o plano distante sem close de rosto. Falta o que a ficha de Númenor torna obrigatório: a onda verde e fria coroada de espuma subindo o Meneltarma, a ilha em estrela de cinco pontas, a montanha central sem templo e as torres de pedra. Taniquetil e Valar não aparecem na cena; a 'montagne sacrée' da narração é o Meneltarma, não o Taniquetil, e os Valar não estão presentes.

**Falta do obrigatório:**
- Onda verde e fria, coroada de espuma, subindo pela encosta da montanha central (Meneltarma), que o prompt omite apesar de estar na narração
- Ilha vista como estrela de cinco pontas (a ficha exige o contorno, mesmo de longe)
- Cidade de pedra com torres (Armenelos ou os portos) visível na ilha, como a ficha pede
- Montanha alta e íngreme isolada no centro da ilha, com cume aberto e sem templo
- Nuvem em forma de águia sobre o mar, como sinal antes da Queda

**Induz ao proibido / contradiz o livro:**
- 'Smoke rising to heaven' é acréscimo que o livro não traz (o texto fala de águas que descem ao abismo e de névoa); substituir por névoa e borrifo
- O prompt não diz a forma da ilha, e uma ilha redonda genérica é proibida quando vista de cima

Prompt original:
```
A great chasm opening in the middle of the ocean between an island and a far western shore, the fleet of Númenor tilting and falling into it, waters roaring down as cataracts with smoke rising to heaven, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Oil painting in the romantic 19th-century style, no text, no letters, no frame, no blood, no close-up of any face, no likeness of any actor or film. Seen from far away across the open sea at the height of the disaster: a vast dark chasm splits the grey-green ocean between a distant island and a far western shore, and the waters pour down into it as great white cataracts. The island is shaped like a five-pointed star, with tall pale stone towers and a city of white stone along its shores, and at its centre rises one steep, bare mountain with an open summit and no building upon it. The great fleet of Númenor, masts like a forest and sails like a brooding cloud, with golden and black banners, tilts and slides toward the abyss. A huge green-cold wave crowned with white foam climbs the flank of the central mountain. Above the scene a cloud shaped like a spread eagle hangs over the northern and southern sky, and mist and spray rise into the heavens.
```

## Cena I079 · corrigir (7/10)

Acerto: o Meneltarma aparece como montanha alta e isolada, com cume aberto e sem construção, e a onda verde e fria coroada de espuma segue a ficha de Númenor. Falta o que o texto da Queda exige visível: o abismo no mar e a frota sendo engolida; a narração também cita a flotte, e a ficha pede isso. Ilúvatar é só nomeado na narração e não deve ser figurado; a cena não o mostra, o que está correto.

**Falta do obrigatório:**
- abismo que se abre no mar, sob a ilha (Akallabêth: 'a great chasm opened in the sea')
- frota dos Númenóreans sendo tragada pelo abismo, com velas e bandeiras douradas e negras
- cidade de pedra com torres (Armenelos) no monte junto ao Meneltarma, para situar a ilha

**Sem ficha:** Ilúvatar (fundo)

Prompt original:
```
The Meneltarma, a lone tall steep mountain with a bare open summit and no building, at the centre of an island, as a huge wave, green and cold and plumed with foam, climbs its slopes under a dark storm sky, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The Meneltarma, a lone tall steep mountain with a bare open summit and no building, rising at the centre of an island of Númenor, its slopes cut by stone roads; below, on a hill near its foot, the white towers of Armenelos. Across the sea a great chasm opens in the water, dark and yawning, its edges pulling the waves inward; a fleet of great ships with masts like a forest and sails of gold and black is being drawn down into the abyss. A huge wave, green and cold and plumed with foam, climbs the slopes of the mountain under a dark storm sky with cloud shaped like an eagle, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I080 · corrigir (6/10)

O prompt acerta a fortaleza de Barad-dûr (muitas torres, pináculos e coroa de ferro) e a hoste de elfos e homens com estandartes diante do cerco, conforme a ficha. Falta descrever o obrigatório visível de Sauron (Olho de chama vermelha acima da torre) e a presença de Isildur ou ao menos a referência ao fragmento de Narsil, que a narração cita. O Orodruin não é mencionado no prompt, então não entra como entidade central.

**Falta do obrigatório:**
- Isildur (homem alto, com o fragmento do punho de Narsil e o Anel liso de ouro) não aparece; a cena não mostra o corte do Anel nem o toco da espada
- Sauron como presença visível: o Olho de chama vermelha acima da torre, sem figura humana
- Gil-galad e Elendil não aparecem (o prompt não os descreve; mas a narração os cita)

**Induz ao proibido / contradiz o livro:**
- Torre com 'cruel pinnacles like an iron crown' está ok, mas 'no single thin tower' e 'spur of dark mountains' são aceitos; nenhum proibido direto
- Narração cita a queda de Gil-galad e Elendil e o corte do Anel; o prompt mostra só o cerco, o que é aceitável como cena de fundo, mas o prompt não deve sugerir batalha em andamento
- Hoste 'camped' sem combate está correto; não há sangue nem close de rosto

**Sem ficha:** Orodruin (fundo)

Prompt original:
```
The siege of the Last Alliance: a great host of elves and men with tall banners camped on an ash plain before Barad-dûr, an immense black fortress of many towers and battlements on a spur of dark mountains, its topmost tower crowned with cruel pinnacles like an iron crown, under ash-grey skies (no single thin tower), seen from far away, no fighting shown; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The siege of the Last Alliance: a great host of elves and men with tall banners camped on an ash-grey plain before Barad-dûr, an immense black fortress of many towers and battlements on a spur of dark mountains, its topmost tower crowned with cruel pinnacles like an iron crown, wrapped in shadow and clouds; high above the tower a small, distant flicker of red flame, the piercing Eye of Sauron, no other figure of Sauron shown; at the edge of the camp a tall man in grey with a broken sword-hilt in hand, seen from behind, a plain gold ring; ash-grey skies, seen from far away, no fighting shown; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I081 · corrigir (6/10)

Acerta o essencial: Isildur de costas, sem rosto, com o toco do punho de Narsil e o Anel liso de ouro, sem sangue, e a narração bate com a ficha (o corte ocorre após o cerco). Falta descrever visualmente Barad-dûr e a hoste da Última Aliança, que a ficha trata como obrigatórios, e a montanha precisa ser o Orodruin com a sua forma, não só 'fumegante'.

**Falta do obrigatório:**
- Barad-dûr precisa aparecer como fortaleza negra colossal, com muitas torres, pináculos cruéis e a coroa de ferro na torre mais alta; 'a black tower' é genérico e pode virar torre qualquer
- Hoste de elfos e homens com estandartes diante da torre negra, que a ficha de derniere-alliance lista como obrigatória; a cena só mostra Isildur
- Se a montanha é o Orodruin (a narração não o nomeia, mas o cenário fumegante sugere), faltam o cone vulcânico alto sobre planície de cinza, o topo envolto em fumaça e nuvem, e o fato de que a Torre fica longe, não na encosta

Prompt original:
```
Isildur, a tall man in dark armour seen from behind on the slope of a smoking mountain, holding the hilt-shard of a broken sword in one hand and looking down at a small plain gold ring in his other hand, a black tower far in the background; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Isildur, a tall man in dark armour seen from behind on a slope of Orodruin, the fire-mountain, its tall broad ash-grey cone rising over a grey plain of ashes, its summit wrapped in smoke and cloud; in his right hand the hilt-shard of a broken sword, in his left a small plain gold ring with no markings or stones; far beyond across the grey ash-plain, a colossal black fortress of many towers and cruel pinnacles crowned by an iron crown on its tallest tower, wrapped in shadow and clouds; on the plain below, a distant host of Elves and Men with banners; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I083 · bloqueio (7/10)

O prompt acerta ao situar Valinor atrás da muralha das Pelóri, com Valmar de cúpulas prateadas na planície e Elfos sem close de rosto, conforme as fichas. Falta indicar a luz das Árvores (sem Sol), o monte Ezellohar e a ausência de cidades brancas escalonadas, além de fixar a altura e a neve das Pelóri. A narração fala de isolamento dos Elfes, o que pode ser ilustrado com as Pelóri como barreira.

**Falta do obrigatório:**
- Valmar como cidade de cúpulas de prata e portões de ouro na planície, com o monte verde Ezellohar diante do portão oeste (ficha valinor, Obrigatório)
- Muralha das Pelóri com neve e cumes altíssimos, lado de fora negro e liso (ficha valinor, linha do tempo)
- Luz coerente: Árvores (Telperion prateada, Laurelin dourada) ou Sol/Lua, sem as Árvores vivas junto com Sol (ficha valinor, Obrigatório)
- Figuras de Elfos altos e esguios, pequenos e de costas, sem sinal de velhice (ficha elfes, Obrigatório)

**Induz ao proibido / contradiz o livro:**
- Tom 'banhado em luz prateada e dourada' sem indicar que é a luz das Árvores; ambiguidade pode levar a Sol e Árvores juntos, proibido pela ficha valinor
- Ausência de referência a Eldamar/Tirion: o prompt não deixa claro que a cidade é Valmar e não uma cidade branca escalonada estilo Gondor, risco de confusão com Minas Tirith
- Narração diz que 'ils avaient tenté de garder et d'isoler les Elfes': o prompt mostra Elfos vivendo em paz sem a ideia de isolamento; não contradiz, mas a cena fica genérica

**Sem ficha:** Pelóri (montanhas), Valmar, mar sombrio exterior (fundo)

Prompt original:
```
Elves dwelling in Valinor, a radiant land behind the immense snowy wall of the Pelóri mountains, bathed in silver and golden light, the city of Valmar with silver domes on the plain, the dark sea outside the wall, seen from far above; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Elves dwelling in Valinor, the Blessed Realm, behind the immense snow-crowned wall of the Pelóri mountains, sheer and dreadful peaks with crowns of white ice, their outer face dark and smooth; in the plain within, the city of Valmar with silver domes and golden gates, a green mound Ezellohar before its western gate; the light of the Two Trees, Telperion's silver and Laurelin's golden glow, no sun in the sky; tall slender Elves seen small from far above and from behind, no face visible, no close-up; the dark sea beyond the mountain wall; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
