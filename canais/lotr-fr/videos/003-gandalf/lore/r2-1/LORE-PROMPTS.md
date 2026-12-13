# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.016 · 12/12/2026 21:32 · `tools/lore_check.py prompts`
- Resultado: passa 3 · corrigir 7 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Armenelos, Mindolluin, Mordor

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I001 | 9 | passa | cirdan, gandalf, istari, mithlond, sauron | — |
| I002 | 8 | passa | cirdan, elfes, gandalf, istari, mithlond, sauron | — |
| I003 | 7 | corrigir | gandalf, sauron | Chapéu deve ser azul (o prompt diz 'blue', está correto), mas a barba e o cachecol estão corretos; falta explicitar Gandalf cinzento (capa cinza, sem chapéu cinza) — está presente; Olho de Sauron deve aparecer apenas como presença de chama vermelha acima de torre negra, sem corpo nem figura — está presente, mas a torre deve ser Barad-dûr descrita como torre de pinázios e coroa de ferro para não virar outra torre qualquer; O prompt diz 'black tower' sem identificar Barad-dûr; o gerador pode criar torre genérica ou a torre do filme com chifres; A narração cita Sauron diante de Mordor, mas a cena não mostra Mordor de forma identificável (montanhas negras serrilhadas são genéricas) |
| I004 | 6 | corrigir | earendil, elfes, guerre-colere, gwaihir, thangorodrim, thorondor, valar | Navio branco de Eärendil (Vingilot) no céu, com remos dourados e velas como lua prateada, e Eärendil na proa com o Silmaril brilhando branco-dourado na testa, conforme a ficha earendil e o obrigatório de guerre-colere.; Ancalagon, o dragão alado negro, caindo sobre os picos do Thangorodrim, obrigatório na ficha guerre-colere; a cena mostra só os picos e a hoste.; Águias como o bando de Thorondor, Rei das Águias, de aparência natural e gigantescas; o prompt diz apenas 'great eagles' sem escala.; Gwaihir é personagem da Terceira Era (ficha gwaihir); na Guerra da Cólera as águias são de Thorondor, ancestral de Gwaihir, então a entidade correta é thorondor e não gwaihir.; O prompt não traz proibidos explícitos, mas 'pale armour' e 'radiant figures' precisam ficar sem rosto e sem armadura de rosto visível, o que já está atendido.; Coerência com o texto: a cena é a hoste dos Valar marchando ao norte, que o Silmarillion cap. 24 descreve com estandartes brancos, Vanyar e Noldor; a cena está fiel nesse ponto. |
| I005 | 8 | corrigir | beleriand, ered-luin | Ered Luin rachadas com um golfo entrando (o prompt mostra a brecha, mas não diz que é a cordilheira dividida; ok, mas falta destacar a cadeia como Ered Luin); Mar entrando do norte e do oeste (o prompt mostra mar vindo por uma brecha só); Cena de Beleriand como terra intacta com cidade indefinida não aparece, mas 'forests and hills' sem especificar floresta de faias/carvalhos deixa aberto; nada proibido direto |
| I006 | 7 | corrigir | numenor | Abismo que se abre no mar e engole a frota (a Queda não aparece, só a onda); Nuvens em forma de águia antes da catástrofe |
| I007 | 7 | corrigir | numenor | Cidade no monte junto ao Meneltarma descrita como Armenelos, cidade de pedra branca e dourada (a ficha pede cidade de pedra com torres); o prompt diz só 'stone city with towers on a hill', o que é genérico mas aceitável; Montanha isolada com cume aberto e sem construção: o prompt diz 'bare open summit', o que está certo, mas não fala em montanha alta e íngreme; Onda verde e fria coroada de espuma subindo pela montanha, com nuvens em forma de águia antes da Queda; o prompt traz 'whirlpool abyss' e 'storm' em vez da onda do texto; 'Whirlpool' sugere redemoinho circular tipo Atlântida de Platão e foge do abismo que se abre no mar, descrito no Silmarillion; 'Island shaped like a five-pointed star' está correto, mas o prompt não garante que a ilha seja vista como estrela de cinco pontas de cima; 'Sinking into a vast whirlpool abyss' vira imagem genérica de afundamento, não a fenda que engole a frota |
| I008 | 8 | corrigir | valar, valinor | Círculo de tronos de conselho (Máhanaxar) perto dos portões dourados de Valmar, descrito como a ficha pede; Valmar com cúpulas de prata e sinos (a ficha pede dourado/prateado; o prompt já tem as cúpulas, falta marcar os sinos); Monte verde Ezellohar diante do portão oeste, não mencionado no prompt; Prompt diz 'silver domes' e 'golden gates' sem indicar que Valmar não é cidade branca; ok, mas 'seen from far away' e 'wall of the Pelóri' sem a fenda: a muralha deve ser montanhas altíssimas com neve e lado de fora negro e liso, não um muro escalonado; Ausência de indicação de luz coerente com a época: o prompt pede 'golden light' sem dizer se é Árvores (luz prateada e dourada de Telperion e Laurelin) ou Sol; a ficha pede luz coerente com a era |
| I009 | 9 | passa |  | — |
| I010 | 7 | corrigir | gandalf | Chapéu alto e pontudo azul (o prompt não menciona o chapéu, mas não o proíbe; deve aparecer ou ao menos não ser cinza); Cachecol prateado visível (o prompt cita a ponta de um cachecol prateado, o que está correto); Capa longa cinza (presente); Mão sem nenhuma indicação de Narya ou de época: aceitável, mas a cena pede a figura de Gandalf sem identificar o Cinzento; o prompt não diz de qual fase (Cinzento ou Branco) se trata, e a manga cinza sozinha pode ser lida como Gandalf cinzento sem o chapéu azul |

## Cena I001 · passa (9/10)

O prompt acerta o figurino do Gandalf cinzento do Hobbit e de SdA I (chapéu azul alto e pontudo com aba, capa cinza, cachecol prateado, barba branca, botas pretas enormes, cajado), sem rosto e sem Narya, conforme a ficha gandalf. A narração cita o Círdan ("o vieux seigneur des Havres") e os Havres, mas só como contexto e sem os mostrar; por isso a cena não contradiz a ficha, e o cenário de charneca no crepúsculo é livre. Não há elementos de filme.

## Cena I002 · passa (8/10)

O prompt está fiel às fichas: Círdan alto, velho, de barba longa e sem rosto visível; Gandalf pequeno, cinzento, com chapéu azul pontudo, capa cinza como cinza, cajado e chegada sozinho de um navio cinzento, em porto de firth cercado de colinas cinzentas (Mithlond). Ponto a checar na narração, não no prompt: 'le plus grand des cinq mages' não aparece nas fichas, que dizem o contrário (Gandalf é o menor e mais velho na aparência, TA c. 1000, Istari); a frase deve ser tratada como interpretação e não como fato do livro.

## Cena I003 · corrigir (7/10)

Acerta o figurino cinzento de Gandalf (chapéu azul alto e pontudo, capa cinza, cachecol prateado, barba longa, botas enormes) e mantém o rosto oculto e o Olho sem corpo, conforme a ficha de Sauron. Falta descrever Barad-dûr com as características do livro (torre de pinázio e coroa de ferro, de onde se vê a chama vermelha do Olho) e evitar a torre genérica; Mordor deve ser descrita como terra de cinzas e montanhas de Orodruin ao fundo, sem nomes de filme.

**Falta do obrigatório:**
- Chapéu deve ser azul (o prompt diz 'blue', está correto), mas a barba e o cachecol estão corretos; falta explicitar Gandalf cinzento (capa cinza, sem chapéu cinza) — está presente
- Olho de Sauron deve aparecer apenas como presença de chama vermelha acima de torre negra, sem corpo nem figura — está presente, mas a torre deve ser Barad-dûr descrita como torre de pinázios e coroa de ferro para não virar outra torre qualquer

**Induz ao proibido / contradiz o livro:**
- O prompt diz 'black tower' sem identificar Barad-dûr; o gerador pode criar torre genérica ou a torre do filme com chifres
- A narração cita Sauron diante de Mordor, mas a cena não mostra Mordor de forma identificável (montanhas negras serrilhadas são genéricas)

**Sem ficha:** Mordor (fundo), Mindolluin (fundo)

Prompt original:
```
Gandalf the Grey, a small old man seen from behind, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible, a tiny figure on a hilltop facing a far horizon of black jagged mountains under a red-glowing sky; a great lidless eye of red fire seen only as a distant glowing presence in dark clouds above a black tower, no body, no figure; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gandalf the Grey, a small old man seen from behind, standing on a bare hilltop, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible; he faces a far horizon of ash-grey plains and dark ridges of Mordor under a red-smouldering sky, with the cone of Orodruin smoking faintly in the distance; far away on the horizon the tower of Barad-dur, a tall dark tower with a cruel crown of iron pinnacles, and high above it, among dark clouds, a great lidless Eye of red flame, seen only as a distant glowing presence, no body, no figure, no face; romantic 19th-century oil painting, dramatic chiaroscuro light, no close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I004 · corrigir (6/10)

Acertos: hoste élfica em armadura clara sob estandartes brancos marchando ao norte, Valar como luz sem rosto, três picos negros fumegantes de Thangorodrim, céu escuro e batalha sugerida em escala de paisagem, sem close nem texto. Faltam o navio branco de Eärendil com o Silmaril, o dragão Ancalagon caindo sobre os picos (obrigatórios de guerre-colere e earendil) e a escala gigantesca das águias, que pela ficha são de Thorondor e não de Gwaihir.

**Falta do obrigatório:**
- Navio branco de Eärendil (Vingilot) no céu, com remos dourados e velas como lua prateada, e Eärendil na proa com o Silmaril brilhando branco-dourado na testa, conforme a ficha earendil e o obrigatório de guerre-colere.
- Ancalagon, o dragão alado negro, caindo sobre os picos do Thangorodrim, obrigatório na ficha guerre-colere; a cena mostra só os picos e a hoste.
- Águias como o bando de Thorondor, Rei das Águias, de aparência natural e gigantescas; o prompt diz apenas 'great eagles' sem escala.

**Induz ao proibido / contradiz o livro:**
- Gwaihir é personagem da Terceira Era (ficha gwaihir); na Guerra da Cólera as águias são de Thorondor, ancestral de Gwaihir, então a entidade correta é thorondor e não gwaihir.
- O prompt não traz proibidos explícitos, mas 'pale armour' e 'radiant figures' precisam ficar sem rosto e sem armadura de rosto visível, o que já está atendido.
- Coerência com o texto: a cena é a hoste dos Valar marchando ao norte, que o Silmarillion cap. 24 descreve com estandartes brancos, Vanyar e Noldor; a cena está fiel nesse ponto.

Prompt original:
```
The host of the Valar in the War of Wrath: far away, a vast army of tall elves in pale armour marching under white banners toward three immense black smoking peaks in the north, radiant faceless figures of light among them, great eagles in the dark sky, battle only suggested at the scale of a landscape; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The host of the Valar in the War of Wrath: far away, a vast army of tall elves in pale silver armour marching under white banners toward three immense black peaks in the far north, the central one tallest, all three wreathed in thick dark smoke rising into a darkened northern sky; radiant faceless figures of light, the Valar, walking among the host; high above, a small white ship with golden oars and sails pale as the moon, a faint white-gold light burning at its prow; a great black winged dragon, Ancalagon, falling from the sky onto the peaks; enormous golden-brown eagles of Thorondor circling in the dark air; battle only suggested at the scale of a landscape; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I005 · corrigir (8/10)

Acerta a escala de paisagem, a cadeia azul partida por uma grande brecha e o mar invadindo a terra verde, como pede a ficha beleriand. Falta explicitar que é a cadeia de Ered Luin (montanhas azuis longas, não um pico isolado) e que o mar entra do norte e do oeste; o cenário também não deve virar cidade reconhecível.

**Falta do obrigatório:**
- Ered Luin rachadas com um golfo entrando (o prompt mostra a brecha, mas não diz que é a cordilheira dividida; ok, mas falta destacar a cadeia como Ered Luin)
- Mar entrando do norte e do oeste (o prompt mostra mar vindo por uma brecha só)

**Induz ao proibido / contradiz o livro:**
- Cena de Beleriand como terra intacta com cidade indefinida não aparece, mas 'forests and hills' sem especificar floresta de faias/carvalhos deixa aberto; nada proibido direto

Prompt original:
```
The drowning of Beleriand: a range of tall blue mountains split open by a great gap and the sea rushing in through it, flooding a vast green land of forests and hills, cliffs collapsing, seen from high above under a stormy twilight; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The drowning of Beleriand: a long range of tall blue mountains, the Ered Luin, its walls broken by a great gap towards the south through which a gulf of the sea pours in, flooding a vast green land of beech and oak forests, rivers and rolling hills, with the sea coming from the north and west; cliffs collapsing into the surging water, seen from high above under a stormy twilight, distant snow on the peaks; no cities, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no bodies, no film or actor likeness
```

## Cena I006 · corrigir (7/10)

Está certo: a onda verde e fria coroada de espuma e a montanha isolada de cume aberto, sem templo, seguem a ficha numenor (Meneltarma). Falta o que a ficha marca como obrigatório na Queda: o abismo no mar e as nuvens-águia. A cidade de torres brancas corresponde a Armenelos, mas 'telhados dourados' e 'jardins' são detalhes livres e não estão na ficha.

**Falta do obrigatório:**
- Abismo que se abre no mar e engole a frota (a Queda não aparece, só a onda)
- Nuvens em forma de águia antes da catástrofe

Prompt original:
```
A mountainous green wave crowned with foam rising over a harbour city of tall pale stone towers with golden roofs and gardens, behind it a lone tall steep mountain with a bare open summit, dark storm sky, seen from far away, no people visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A green, cold, foam-crowned mountainous wave rising high over the sea, its crest plumed with white foam, towering over a harbour city of tall pale stone towers and terraces on a hill, with a lone tall steep mountain with a bare open summit behind the city, its top unroofed and empty, no temple built on it; above, a dark storm sky with large cloud shapes like great eagles with outspread wings, spread north and south; in the foreground the sea is torn open by a dark chasm into which the waters pour down, a few distant ships tipping toward the abyss; seen from far away, no people visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I007 · corrigir (7/10)

Acerta a ilha em forma de estrela, o Meneltarma central com cume aberto e sem templo e a cidade junto ao monte, que é Armenelos. Erra ao usar 'whirlpool', que lembra a Atlântida de Platão proibida na ficha, em vez do abismo aberto no mar sob a onda verde coroada de espuma; a narração (Atlântida com tours brancas) pede que a cena fique fiel ao texto de Tolkien.

**Falta do obrigatório:**
- Cidade no monte junto ao Meneltarma descrita como Armenelos, cidade de pedra branca e dourada (a ficha pede cidade de pedra com torres); o prompt diz só 'stone city with towers on a hill', o que é genérico mas aceitável
- Montanha isolada com cume aberto e sem construção: o prompt diz 'bare open summit', o que está certo, mas não fala em montanha alta e íngreme
- Onda verde e fria coroada de espuma subindo pela montanha, com nuvens em forma de águia antes da Queda; o prompt traz 'whirlpool abyss' e 'storm' em vez da onda do texto

**Induz ao proibido / contradiz o livro:**
- 'Whirlpool' sugere redemoinho circular tipo Atlântida de Platão e foge do abismo que se abre no mar, descrito no Silmarillion
- 'Island shaped like a five-pointed star' está correto, mas o prompt não garante que a ilha seja vista como estrela de cinco pontas de cima
- 'Sinking into a vast whirlpool abyss' vira imagem genérica de afundamento, não a fenda que engole a frota

**Sem ficha:** Armenelos (fundo)

Prompt original:
```
Númenor, a great island shaped like a five-pointed star in the middle of a vast ocean, green and fertile, with a tall lone sacred mountain, the Meneltarma, rising at its centre, its bare open summit with no building; beside the mountain a stone city with towers on a hill; seen from very high above, the whole island sinking into a vast whirlpool abyss opening in the dark sea under a storm; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Númenor, a great island shaped like a five-pointed star in the middle of a vast ocean, green and fertile, seen from very high above; at its centre rises a tall, steep, lone mountain, the Meneltarma, with a bare open summit and no building or temple on it; at its foot and on a hill beside it, the stone city of Armenelos, white and golden stone with towers and tombs of kings; in the sky above the island, cloud shapes like great eagles spread to north and south; far out to the west, a great chasm opens in the dark sea, and a green cold wave crowned with white foam rises high over the land, climbing the flanks of the mountain, while tall ships with golden and black sails are drawn down toward the abyss; no close-up of any face, no human figure in detail; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I008 · corrigir (8/10)

Acerta o conselho dos Valar sem rosto, a silhueta de luz e a cidade dourada junto à muralha das Pelóri, como a ficha de valar pede. Falta o círculo de tronos explícito como Máhanaxar, o monte Ezellohar diante do portão oeste e a luz coerente com as Árvores (Telperion e Laurelin), além de deixar claro que as montanhas são altíssimas, com neve e lado de fora liso. A narração (N004) não pede cena específica, então o prompt segue a ficha valinor.

**Falta do obrigatório:**
- Círculo de tronos de conselho (Máhanaxar) perto dos portões dourados de Valmar, descrito como a ficha pede
- Valmar com cúpulas de prata e sinos (a ficha pede dourado/prateado; o prompt já tem as cúpulas, falta marcar os sinos)
- Monte verde Ezellohar diante do portão oeste, não mencionado no prompt

**Induz ao proibido / contradiz o livro:**
- Prompt diz 'silver domes' e 'golden gates' sem indicar que Valmar não é cidade branca; ok, mas 'seen from far away' e 'wall of the Pelóri' sem a fenda: a muralha deve ser montanhas altíssimas com neve e lado de fora negro e liso, não um muro escalonado
- Ausência de indicação de luz coerente com a época: o prompt pede 'golden light' sem dizer se é Árvores (luz prateada e dourada de Telperion e Laurelin) ou Sol; a ficha pede luz coerente com a era

Prompt original:
```
the Valar, vast majestic figures made of light, faceless and featureless, like towering silhouettes of radiance, seated in a great ring of thrones of council in the open air near the golden gates of Valmar, a city of silver domes and bells, on a wide fertile plain below the immense snowy wall of the Pelóri mountains, golden light, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The Valar, vast majestic figures made of light, faceless and featureless, luminous silhouettes of radiance without any visible face, seated in a great ring of thrones of council in the open air, the Máhanaxar, near the golden gates of Valmar, a city of silver domes and many bells on a wide fertile plain of golden wheat fields and gardens; in front of the western gate a green grassy mound, Ezellohar; behind them the immense sheer mountain wall of the Pelóri, its peaks crowned with white ice and snow; soft silver and golden light of the Two Trees, Telperion silver and Laurelin gold, glowing over the plain; seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I009 · passa (9/10)

A cena mostra apenas um livro antigo sobre uma mesa, sem nomear personagens, lugares ou objetos de Tolkien, portanto não há entidade canônica a verificar. O prompt respeita o estilo do canal (pintura romântica, sem texto, sem rostos, sem sangue) e não induz nada proibido.

## Cena I010 · corrigir (7/10)

Acerta ao evitar close de rosto e ao usar a capa longa cinza e o cachecol prateado da ficha. Falta o chapéu alto e pontudo azul, que é o marcador visual que distingue o Gandalf cinzento do livro, e o prompt não deixa claro que a figura é Gandalf; sem entidade nomeada, a cena pode ser lida como qualquer velho.

**Falta do obrigatório:**
- Chapéu alto e pontudo azul (o prompt não menciona o chapéu, mas não o proíbe; deve aparecer ou ao menos não ser cinza)
- Cachecol prateado visível (o prompt cita a ponta de um cachecol prateado, o que está correto)
- Capa longa cinza (presente)

**Induz ao proibido / contradiz o livro:**
- Mão sem nenhuma indicação de Narya ou de época: aceitável, mas a cena pede a figura de Gandalf sem identificar o Cinzento; o prompt não diz de qual fase (Cinzento ou Branco) se trata, e a manga cinza sozinha pode ser lida como Gandalf cinzento sem o chapéu azul

Prompt original:
```
An old man's hand in a long grey woollen cloak sleeve closed into a loose fist resting on the knob of a plain wooden staff, the end of a silver scarf hanging beside it, nothing visible in the hand, warm firelight, only the hand and sleeve visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
An old man's hand in a long grey woollen cloak sleeve, the sleeve of a tall pointed blue hat's wearer visible at the edge of the frame, closed into a loose fist resting on the knob of a plain wooden staff, the end of a silver scarf hanging beside it, nothing visible in the hand, warm firelight, only the hand and sleeve visible, the tall blue pointed hat brim just visible at the top of the frame; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
