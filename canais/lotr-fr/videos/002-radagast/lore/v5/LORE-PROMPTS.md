# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/002-radagast/cenas.json` · canal `lotr-fr` · 34 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.021 · 04/12/2026 18:03 · `tools/lore_check.py prompts`
- Resultado: passa 2 · corrigir 5 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Carcharoth, Mirkwood (Grand'Peur) ao fundo, multidão de homens rudes e morenos (Dunlendings/homens de Isengard)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I003 | 8 | corrigir | radagast | Radagast a cavalo não se aplica aqui, mas o cenário de borda de Mirkwood não é nomeado; a cena não falta obrigatório central; Gigantesca águia dourado-castanha com envergadura de muitos homens pode lembrar as águias de filme; o livro dá as águias como amigas, mas sem descrição de cor ou tamanho, e a cena cria uma águia de proporções fantásticas |
| I013 | 9 | passa | radagast, saroumane, valinor | — |
| I029 | 8 | corrigir | fingon, gwaihir, maedhros, manwe, thangorodrim, thorondor | Maedhros, a figura minúscula na face do precipício, só aparece como 'tiny dark shape' sem identidade; a ficha pede preso pelo pulso DIREITO a uma faixa de aço na rocha, e isso não está no prompt; Thorondor deve ser descrito como águia que pega o elfo nas garras, e o prompt já o faz, mas convém reforçar que a ave é a mensageira de Manwë (ver ficha); A lista de entidades inclui 'gwaihir', que não aparece na cena: a ave é Thorondor (Primeira Era), e Gwaihir é de outra era; não usar as duas como se fossem a mesma figura; A figura do precipício é ambígua; sem a indicação de Maedhros, o gerador pode pôr um elfo qualquer ou um orc pendurado |
| I030 | 9 | passa | fingon, gwaihir, maedhros, thangorodrim, thorondor | — |
| I032 | 7 | corrigir | angband, beren, luthien, thangorodrim | Carcharoth ao fundo, na ficha de beren (obrigatório: "Carcharoth ao fundo"); o prompt proíbe qualquer lobo ou besta, o que conflita com a ficha. Pode ficar pequeno e distante, na penumbra do portão, sem detalhe de focinho ou dentes |
| I034 | 8 | corrigir | angband, beren, gwaihir, luthien, thangorodrim, thorondor | — |
| I037 | 7 | corrigir | isengard, saroumane | Ao usar a pedra de Orthanc/torre central: a torre deve ser Orthanc (negra, de pedra, isolada no centro), o que o prompt já faz, mas falta marcar que a cena é de 3018 (vestes de muitas cores), o que está correto; Muralha de rocha negra com um único portão no sul: o prompt diz 'single great arch in the southern wall', correto; falta apenas indicar que as colunas são de mármore, cobre e ferro com correntes, o que já está; Planície toda 'sem verde' e poços que dominam a planície: o livro diz que dentro não há nada verde em 3018, o que é fiel; porém a descrição 'stone-domed pits breathing plumes' deve ser lida como poços com cúpulas de pedra, não fornalhas a céu aberto, e a torre deve ficar em primeiro plano como Orthanc; Cena em crepúsculo com vapor vermelho, azul e verde: o livro diz que as plumas são lit à noite; a cena em dusk é aceitável mas o livro associa a cor noturna, então o prompt deve indicar ao anoitecer com a luz de baixo; Saruman descrito com manto de muitas cores e cabelo branco com mechas negras, figura de costas e de perfil, sem close: fiel ao texto de 3018 (Conselho/Orthanc), sem o figurino de filme; Multidão de homens 'rough, swarthy' não tem ficha; é fundo, não bloqueia |

## Cena I003 · corrigir (8/10)

Acerta: Radagast de costas e encapuzado, vestes castanho-terra, cercado de aves, ervas e animais, em borda de floresta, sem rosto e sem elementos de filme (trenó, ouriço, ninho). Falta apenas amarrar a floresta à borda de Mirkwood, que a ficha cita como seu lugar, e a águia deve ser de tamanho natural, não colossal, pois o livro não dá essa dimensão.

**Falta do obrigatório:**
- Radagast a cavalo não se aplica aqui, mas o cenário de borda de Mirkwood não é nomeado; a cena não falta obrigatório central

**Induz ao proibido / contradiz o livro:**
- Gigantesca águia dourado-castanha com envergadura de muitos homens pode lembrar as águias de filme; o livro dá as águias como amigas, mas sem descrição de cor ou tamanho, e a cena cria uma águia de proporções fantásticas

**Sem ficha:** Mirkwood (Grand'Peur) ao fundo (fundo)

Prompt original:
```
Romantic 19th-century oil painting in the style of Thomas Cole and Albert Bierstadt, dramatic golden dusk light. Radagast the Brown, an old wizard in the shape of an aged man, wearing earthen-brown robes and a brown hood, with a short brown beard and a plain wooden staff, a few small common songbirds around him. He is seen small and from behind, in hooded profile with his face not visible, standing at the edge of a vast ancient forest of huge oaks and beeches with mossy roots, ferns and healing herbs at his feet, a hare and a deer half-hidden among the trunks. He looks up at a wide glowing sky with the real setting sun low on the horizon, no glowing trees. High above, a single enormous golden-brown eagle of natural appearance glides across the sky, its wingspan many times a man's height, exactly two wings, no saddle, no harness, no glowing or fantastical colors, no text, no frame, no blood. No close-up of any face, faces generic and indistinct.
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the style of Thomas Cole and Albert Bierstadt, dramatic golden dusk light. Radagast the Brown, an old wizard in the shape of an aged man, wearing earthen-brown robes and a brown hood, with a short brown beard and a plain wooden staff, a few small common songbirds around him. He is seen small and from behind, in hooded profile with his face not visible, standing at the edge of a vast ancient forest of huge oaks and beeches with mossy roots, the dark edge of Mirkwood's forest behind him, ferns and healing herbs at his feet, a hare and a deer half-hidden among the trunks. He looks up at a wide glowing sky with the real setting sun low on the horizon, no glowing trees. High above, a single large golden-brown eagle of natural size glides across the sky, exactly two wings, no saddle, no harness, no glowing or fantastical colors, no text, no frame, no blood. No close-up of any face, faces generic and indistinct.
```

## Cena I013 · passa (9/10)

Cena fiel ao canon: Curumo aparece de branco e cabelo negro, antes da traição (ficha saroumane), e Aiwendil de castanho-terra com barba curta e sem rosto visível (ficha radagast). Valmar dourada e prateada, o monte verde Ezellohar diante do portão oeste, a planície de trigo e as Pelóri com neve seguem a ficha valinor, e Sol e Lua são coerentes com o período após o Escurecimento, sem as Duas Árvores. O salão de arcos dourados e prateados é arquitetura livre, sem ficha.

## Cena I029 · corrigir (8/10)

Acerta o núcleo: Fingon sozinho com arco e harpa às costas, Thangorodrim com três picos negros de cinza e escória, fumaça escura no céu do norte, Thorondor em escala gigante com plumagem natural, sem sela nem luz própria, e Manwë só invocado na oração, como no livro. Falta identificar o pendurado como Maedhros preso pelo pulso direito, e a lista de entidades traz Gwaihir por engano, pois a cena mostra Thorondor.

**Falta do obrigatório:**
- Maedhros, a figura minúscula na face do precipício, só aparece como 'tiny dark shape' sem identidade; a ficha pede preso pelo pulso DIREITO a uma faixa de aço na rocha, e isso não está no prompt
- Thorondor deve ser descrito como águia que pega o elfo nas garras, e o prompt já o faz, mas convém reforçar que a ave é a mensageira de Manwë (ver ficha)

**Induz ao proibido / contradiz o livro:**
- A lista de entidades inclui 'gwaihir', que não aparece na cena: a ave é Thorondor (Primeira Era), e Gwaihir é de outra era; não usar as duas como se fossem a mesma figura
- A figura do precipício é ambígua; sem a indicação de Maedhros, o gerador pode pôr um elfo qualquer ou um orc pendurado

Prompt original:
```
Romantic 19th-century oil painting: Fingon seen from behind, a tall adult Noldor elf prince alone, with long dark hair, a dark-blue cloak and a small harp slung at his back, standing on the grey ash plain at the foot of the northern mountains; he has just loosed an arrow that arcs up into the dark sky, and he lowers his bow while lifting his face and one open hand toward the heavens in prayer to the Lord of the Breath of Arda. Before him stretches a devastated grey plain of ash and cinder, and beyond it rise the three immense black peaks of Thangorodrim, made of ash and slag, with thick dark smoke pouring from their tops across a dim, foul northern sky; on the nearest peak a sheer dark precipice face, with only a tiny dark shape hanging high on the cliff suggested far away. High above, a colossal natural golden-brown eagle, Thorondor, King of Eagles, with enormous outstretched wings spanning about thirty fathoms (some fifty-five metres), many times larger than the tiny elf, descends out of a break in the clouds with powerful talons reaching down to seize the elf and carry him up; ordinary eagle plumage, matte feathers, not luminous, no saddle, no helmet, no reins, no fantastic colours. A soft, pale grey-gold light falls from the cloud break onto the ash plain only, leaving the eagle's feathers dark and natural, with no glow. Faces never seen in close-up; no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting: Fingon seen from behind, a tall adult Noldor elf prince alone, with long dark hair, a dark-blue cloak and a small harp slung at his back, standing on the grey ash plain at the foot of the northern mountains; he has just loosed an arrow that arcs up into the dark sky, and he lowers his bow while lifting his face and one open hand toward the heavens in prayer to Manwë, Lord of the Breath of Arda. Before him stretches a devastated grey plain of ash and cinder, and beyond it rise the three immense black peaks of Thangorodrim, made of ash and slag, with thick dark smoke pouring from their tops across a dim, foul northern sky; on the nearest peak a sheer dark precipice face, and high on that cliff a tiny dark figure of Maedhros, the tall Noldor elf, hanging from the rock by his right wrist caught in a dark steel band, far away and small. High above, a colossal natural golden-brown eagle, Thorondor, King of Eagles, with enormous outstretched wings spanning about thirty fathoms (some fifty-five metres), many times larger than the tiny elf, descends out of a break in the clouds with powerful talons reaching down to seize the elf and carry him up; ordinary eagle plumage, matte feathers, not luminous, no saddle, no helmet, no reins, no fantastic colours. A soft, pale grey-gold light falls from the cloud break onto the ash plain only, leaving the eagle's feathers dark and natural, with no glow. Faces never seen in close-up; no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I030 · passa (9/10)

A cena está fiel ao resgate de Maedhros (The Silmarillion, cap. 13): Thorondor com envergadura de 30 braças e plumagem de águia-real, Thangorodrim com três picos negros de cinza e escória, fumaça escura no topo e sem neve, Maedhros pendurado pelo pulso direito numa faixa de aço e Fingon sozinho com a harpa. Gwaihir aparece na lista de entidades, mas não é mostrado nem nomeado no prompt, então foi removido; nenhum elemento de filme ou gore explícito foi induzido.

## Cena I032 · corrigir (7/10)

Está certo: Beren caído com o braço ferido escondido, sem sangue; Lúthien de cabelo escuro e manto feito do próprio cabelo, sem joia nas mãos; Thangorodrim com três picos negros de cinza e fumaça, céu escuro ao norte, portão de Angband sob as montanhas. Falta o Carcharoth ao fundo, que a ficha de Beren lista como obrigatório, e o prompt o exclui expressamente; a correção mantém a cena sem o lobo em primeiro plano.

**Falta do obrigatório:**
- Carcharoth ao fundo, na ficha de beren (obrigatório: "Carcharoth ao fundo"); o prompt proíbe qualquer lobo ou besta, o que conflita com a ficha. Pode ficar pequeno e distante, na penumbra do portão, sem detalhe de focinho ou dentes

Prompt original:
```
Romantic 19th-century oil painting, night scene seen from far away: at the edge of a blasted, ash-grey plain of scorched earth and filth stretching before a colossal black iron gate set in a vast tunnel mouth beneath the Iron Mountains, three towering black peaks of piled ash and slag rise above the gate, jagged and desolate with a sheer cliff face, thick dark smoke pouring from their tops against a foul, darkened northern sky, faint red firelight glowing from the gate. In the foreground a weary adult mortal man with dark brown hair, plain ragged hunter's clothes and a torn sleeve, lies fallen on the scorched ground, his right arm folded under his dark cloak with the hand out of frame, suffering and exhaustion in his posture, rounded human ears, no blood; beside him kneels a slender elf-maiden with long dark hair as dark as the shadows of twilight, wrapped in a heavy dark shadowy cloak made of her own hair, seen from behind or in distant profile no jewel held in her hands. No close-up of any face, faces generic, no armor, no weapons, no horns, no demon wings, no text, no letters, no frame, no blood, no film or actor likeness No wolf or beast in the scene.
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, night scene seen from far away: at the edge of a blasted, ash-grey plain of scorched earth and filth (Ard-galen) stretching before a colossal black iron gate set in a vast tunnel mouth beneath the Iron Mountains, three towering black peaks of piled ash and slag (Thangorodrim) rise above the gate, jagged and desolate with a sheer cliff face, thick dark smoke pouring from their tops against a foul, darkened northern sky, faint red firelight glowing from the gate. In the foreground a weary adult mortal man with dark brown hair, plain ragged hunter's clothes and a torn sleeve, lies fallen on the scorched ground, his right arm folded under his dark cloak with the hand out of frame, suffering and exhaustion in his posture, rounded human ears, no blood; beside him kneels a slender elf-maiden with long dark hair as dark as the shadows of twilight, wrapped in a heavy dark shadowy cloak made of her own hair, seen from behind or in distant profile, no jewel held in her hands. Far in the gloom at the gate threshold, a huge dark wolf-shaped beast, Carcharoth, small and distant, half-hidden in smoke. No close-up of any face, faces generic, no armor, no weapons, no horns, no demon wings, no text, no letters, no frame, no blood, no film or actor likeness.
```

## Cena I034 · corrigir (8/10)

Está certo: Thorondor com envergadura de 30 braças e aparência de águia natural, Thangorodrim com três picos de cinza e fumaça, Beren mortal de cabelo escuro com o ferimento sugerido sem sangue, Lúthien de cabelo escuro, vestido azul e manto de flores douradas. Gwaihir está na lista de entidades sem aparecer na cena (quem voa é Thorondor, que é ancestral dele); a cena mostra o portão de Angband, que não estava listada. O lobo "lying on the threshold" contradiz o texto, em que Carcharoth "stood now in wrath upon the threshold of Angband"; corrigido no prompt.

**Sem ficha:** Carcharoth (fundo)

Prompt original:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, First Age of Middle-earth, dark stormy light: the vast eagle Thorondor, King of Eagles, of natural golden-brown golden-eagle plumage, his outstretched wings spanning about thirty fathoms and dwarfing everything below, swoops down through the clouds and in his huge talons lifts two tiny figures from a blasted, ash-grey, scorched plain (Ard-galen) toward the high air. Below, at the southern foot of the Iron Mountains, a great iron-dark gateway opens like a tunnel mouth under black cliffs, lit by dull red firelight from within, with a few tiny orc silhouettes at its threshold and, in the far distance, the dark shape of a huge wolf lying on the threshold; above rise the three tall black peaks of Thangorodrim, towers of ash and slag, with dense dark smoke pouring from their summits across a darkened northern sky, a sheer cliff on their face, and only faint red glows in the smoke, no rivers of lava, no snow. The two figures are very small and seen from far away: Beren, a dark-haired mortal man (not an elf, no pointed ears) in a ragged traveller's cloak, weary and limp, his right arm hidden under his cloak with a torn sleeve, the hand out of frame, no blood; and Lúthien, a slender elf-woman with long dark hair like twilight shadows, in a sky-blue gown and a mantle embroidered with small golden flowers, lifted beside him, her face turned away. Each eagle has only two wings and two taloned legs, natural eagle anatomy, not griffins, no saddle or harness, no luminous feathers. No close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, First Age of Middle-earth, dark stormy light: the vast eagle Thorondor, King of Eagles, of natural golden-brown golden-eagle plumage, his outstretched wings spanning about thirty fathoms and dwarfing everything below, swoops down through the clouds and in his huge talons lifts two tiny figures from a blasted, ash-grey, scorched plain (Ard-galen) toward the high air. Below, at the southern foot of the Iron Mountains, a great iron-dark gateway opens like a tunnel mouth under black cliffs, lit by dull red firelight from within, with a few tiny orc silhouettes at its threshold and, in the far distance, the dark shape of a huge wolf standing in wrath upon the threshold; above rise the three tall black peaks of Thangorodrim, towers of ash and slag, with dense dark smoke pouring from their summits across a darkened northern sky, a sheer cliff on their face, and only faint red glows in the smoke, no rivers of lava, no snow. The two figures are very small and seen from far away: Beren, a dark-haired mortal man (not an elf, no pointed ears) in a ragged traveller's cloak, weary and limp, his right arm hidden under his cloak with a torn sleeve, the hand out of frame, no blood; and Lúthien, a slender elf-woman with long dark hair like twilight shadows, in a sky-blue gown and a mantle embroidered with small golden flowers, lifted beside him, her face turned away. The eagle has only two wings and two taloned legs, natural eagle anatomy, not griffins, no saddle or harness, no luminous feathers. No close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I037 · corrigir (7/10)

O prompt está quase todo fiel à ficha de isengard (muralha de rocha negra, arco único no sul, planície sem verde, colunas de mármore, cobre e ferro com correntes, poços com cúpulas) e à ficha de saroumane (rosto longo, testa alta, mechas negras, manto de muitas cores, anel, cajado simples, sem close). Falta reforçar que a cena é de 3018 e que a Orthanc está no centro como torre isolada, e tirar a ambiguidade de 'faces of the crowd' e de 'dusk' sem a luz noturna do vapor.

**Falta do obrigatório:**
- Ao usar a pedra de Orthanc/torre central: a torre deve ser Orthanc (negra, de pedra, isolada no centro), o que o prompt já faz, mas falta marcar que a cena é de 3018 (vestes de muitas cores), o que está correto
- Muralha de rocha negra com um único portão no sul: o prompt diz 'single great arch in the southern wall', correto; falta apenas indicar que as colunas são de mármore, cobre e ferro com correntes, o que já está

**Induz ao proibido / contradiz o livro:**
- Planície toda 'sem verde' e poços que dominam a planície: o livro diz que dentro não há nada verde em 3018, o que é fiel; porém a descrição 'stone-domed pits breathing plumes' deve ser lida como poços com cúpulas de pedra, não fornalhas a céu aberto, e a torre deve ficar em primeiro plano como Orthanc
- Cena em crepúsculo com vapor vermelho, azul e verde: o livro diz que as plumas são lit à noite; a cena em dusk é aceitável mas o livro associa a cor noturna, então o prompt deve indicar ao anoitecer com a luz de baixo
- Saruman descrito com manto de muitas cores e cabelo branco com mechas negras, figura de costas e de perfil, sem close: fiel ao texto de 3018 (Conselho/Orthanc), sem o figurino de filme
- Multidão de homens 'rough, swarthy' não tem ficha; é fundo, não bloqueia

**Sem ficha:** multidão de homens rudes e morenos (Dunlendings/homens de Isengard) (fundo)

Prompt original:
```
Saruman, a tall old wizard with an upright, commanding bearing, seen from behind and slightly in profile, face mostly in shadow, only the edge of a long face with a high forehead suggested, white hair and a white beard with a few strands of black showing near the ears and by the lips, wearing a great long cloak woven of all colours that shimmers and changes hue as he moves, flashes of red, blue, violet, green and gold, not a plain smooth silver-white robe, a plain ring faintly glinting on one raised hand, a simple wooden staff in the other; he stands on a low block of dark stone speaking to a crowd of rough, swarthy men in plain cloaks, their faces small and indistinct, turned toward him, inside the great circle of Isengard at dusk: a vast shallow bowl-shaped plain with no green at all, paved with dark stone slabs, long lines of pillars of marble, copper and iron joined by heavy chains, stone-domed pits breathing plumes of vapour lit from beneath with red, blue and venomous green light, behind them a towering circular ring-wall of black rock like sheer cliffs rising from the flank of the mountain, with a single great arch in the southern wall leading into a long dark tunnel, and in the far centre a tall tower of dark stone rising from the plain; warm torchlight and eerie coloured vapour glow against deep shadow; no close-up of any face; romantic 19th-century oil painting in the manner of Claude Lorrain and Thomas Cole, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Saruman, a tall old wizard with an upright, commanding bearing, seen from behind and in slight profile, face mostly in shadow, only the edge of a long face with a high forehead suggested, white hair and white beard with a few strands of black showing near the ears and lips, wearing a great long cloak woven of all colours that shimmers and changes hue as he moves, flashes of red, blue, violet, green and gold, not a plain smooth white robe, a plain ring faintly glinting on one raised hand, a simple wooden staff in the other; he stands on a low block of dark stone speaking to a crowd of small, indistinct rough men in plain cloaks, their faces turned away from the viewer, inside the great circle of Isengard at dusk: a vast shallow bowl-shaped plain with no green at all, paved with dark stone slabs, long lines of pillars of marble, copper and iron joined by heavy chains, stone-domed pits breathing plumes of vapour, lit faintly from beneath with red and green light, behind them a towering circular ring-wall of black rock like sheer cliffs rising from the flank of the mountain, with a single great arch in the southern wall leading into a long dark tunnel, and in the far centre the tall isolated tower of Orthanc, dark stone, rising from the plain; warm torchlight and eerie coloured vapour glow against deep shadow; no close-up of any face; romantic 19th-century oil painting in the manner of Claude Lorrain and Thomas Cole, no text, no letters, no frame, no blood, no film or actor likeness
```
