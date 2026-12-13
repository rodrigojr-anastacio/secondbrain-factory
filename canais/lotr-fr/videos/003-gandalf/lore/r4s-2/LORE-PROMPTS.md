# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-sonnet-5-5` (API) · custo US$ 0.167 · 12/12/2026 21:39 · `tools/lore_check.py prompts`
- Resultado: passa 2 · corrigir 5 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Ard-galen / Anfauglith, Ezellohar, Noldor, Pelóri, Telperion e Laurelin (as Duas Árvores), Valmar, Vanyar, mallorn (árvores de Lothlórien)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I015 | 5 | corrigir | elfes, gandalf, istari, sauron | Gandalf: sobrancelhas espessas saindo além da aba do chapéu (não visíveis de costas, mas devem constar ou o rosto ficar oculto pela aba); Gandalf: aparência de homem velho mais baixo que os Elfos (a ficha pede que seja o menor e de aparência mais velha); Cena fiel ao cânone: Gandalf cinzento só chega aos Portos Cinzentos (Círdan), não a uma cidade de Homens; Cenário 'town of Men' contradiz a narração e o cânone: os Istari chegaram por mar, do Oeste, nos Portos Cinzentos, e Círdan (Elfo, com barba) os recebeu; não houve Elfos sem barba ouvindo Gandalf numa cidade de Homens; Elfos 'with no beard': Círdan, a figura canônica da chegada, tem barba (exceção prevista na ficha de elfes); Gandalf deve estar sozinho em sua chegada (ficha istari): a cena de mensageiros contra Sauron envolve a chegada separada, não uma reunião genérica; Narya não pode aparecer em destaque antes do fim; o prompt não mostra, mas Círdan não deve exibir anel vermelho brilhante |
| I018 | 8 | passa | gandalf, istari, mithlond | — |
| I022 | 7 | corrigir | gandalf, valinor | Valmar: cúpulas de prata, sinos e portões de ouro na planície; o prompt só dá "gates gleaming gold and silver"; Monte verde Ezellohar diante do portão oeste de Valmar: o prompt diz só "green rise", sem ligar ao portão; Campos dourados de trigo/jardins de Yavanna: a planície é só "fertile"; Pelóri descritas como muralha altíssima, com coroas de gelo branco; Pelóri "to the east": Valmar fica na planície a oeste das Pelóri, e a muralha corre entre a planície e o mar a leste, então a posição precisa de ajuste; Ausência de luz de Maia: Olórin como "radiant silver-white light" é invenção livre, mas não pode lembrar o Gandalf Branco, que só existe depois de Moria; sem risco se mantido sem feições |
| I026 | 5 | corrigir | cirdan, saroumane | Narração fala de Saroumane como 'o maior de sua ordem' (ordem dos Istari); cena não situa nada que remeta à chegada/ordem: sem ficha de contexto, mas o visual do prompt deveria ser coerente com a época; Cabelo e barba brancos com mechas negras perto dos lábios e das orelhas (já presente, mas a figura de costas não mostra; precisa ser legível de perfil); Vestes que cintilam e mudam de cor (3018) OU, se for a chegada (TA ~1000), cabelo negro e túnica branca; o prompt mistura ambas as épocas; Alto porte, anel no dedo (3018); Túnica branca lisa com barba longa toda branca (figurino do filme) em época indefinida: a ficha só admite branco antes da traição, e então com cabelo negro na chegada ou velho de cabelo branco como 'o Branco'; 'long white hair and beard' sem época induz ao visual do filme; Cena sem cajado ou época definida: risco de cajado de garras do filme |
| I029 | 7 | corrigir | elfes, gandalf, guerre-colere, thangorodrim, valar, valinor | Thangorodrim: planície devastada (Ard-galen/Anfauglith) à frente dos picos e rochedo/precipício na face; Thangorodrim: céu escurecido, 'dark and foul upon the northern sky', e a fumaça deve ser densa e escura; Valar/Maiar: luz sem rosto; o prompt os mistura aos elfos sem diferenciá-los como silhuetas de luz majestosas; Guerra da Cólera: estandartes brancos descritos, mas o texto não indica a presença de Ancalagon, das águias nem do navio luminoso de Eärendil (esses são do clímax; livres nesta cena de marcha); 'cold light of distant stars' e 'heavy sky' sugerem noite estrelada: a marcha do Silmarillion não descreve a hora; o céu deve ser escurecido pela fumaça de Thangorodrim, não um céu alpino limpo; Picos 'made of ash and slag' estão certos, mas sem a planície devastada o gerador tende a pôr terra verde ou neve nas montanhas; Risco de 'three immense peaks' virarem vulcão cônico ou cume nevado: precisa dizer negros, sem neve, sem lava, sem torre no topo |
| I035 | 6 | corrigir | aule, tulkas | aule: a narração contrasta Tulkas com Aulë ("Pas Aulë"), mas Aulë não aparece nem é sugerido; falta uma figura de Vala ferreiro ligada à forja, que não se alegra; tulkas: roupas e cenário não descritos (livre), mas falta ancorar o contexto do cap. 2 (Aulë e os Anões); Tulkas aparece sozinho, rindo, em luz dourada, sem a contraparte de Aulë; a cena não ilustra o contraste da narração (Aulë humilde/arrependido, Tulkas alegre) |
| I130 | 9 | passa | galadriel, hobbits | — |

## Cena I015 · corrigir (5/10)

O figurino de Gandalf está correto conforme a ficha (chapéu azul, capa cinza, cachecol prateado, barba branca, botas enormes), assim como os Elfos altos e sem idade. Porém o cenário 'town of Men' contradiz a ficha istari: a narração fala dos mensageiros enviados contra Sauron, e a chegada foi por mar nos Portos Cinzentos, diante de Círdan (barbado). A correção move a cena para o cais dos Portos Cinzentos, com Gandalf baixo e velho, de costas, e Círdan barbado entre Elfos altos.

**Falta do obrigatório:**
- Gandalf: sobrancelhas espessas saindo além da aba do chapéu (não visíveis de costas, mas devem constar ou o rosto ficar oculto pela aba)
- Gandalf: aparência de homem velho mais baixo que os Elfos (a ficha pede que seja o menor e de aparência mais velha)
- Cena fiel ao cânone: Gandalf cinzento só chega aos Portos Cinzentos (Círdan), não a uma cidade de Homens

**Induz ao proibido / contradiz o livro:**
- Cenário 'town of Men' contradiz a narração e o cânone: os Istari chegaram por mar, do Oeste, nos Portos Cinzentos, e Círdan (Elfo, com barba) os recebeu; não houve Elfos sem barba ouvindo Gandalf numa cidade de Homens
- Elfos 'with no beard': Círdan, a figura canônica da chegada, tem barba (exceção prevista na ficha de elfes)
- Gandalf deve estar sozinho em sua chegada (ficha istari): a cena de mensageiros contra Sauron envolve a chegada separada, não uma reunião genérica
- Narya não pode aparecer em destaque antes do fim; o prompt não mostra, mas Círdan não deve exibir anel vermelho brilhante

Prompt original:
```
Gandalf seen from behind, a small old figure with a tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible; standing on a stone-paved open space in a town of Men in Middle-earth, listening to a few tall, slender Elves with no beards and no sign of age, grave and beautiful, seen from behind or in profile, faces turned away or far; evening light, figures small in the composition relative to the landscape; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gandalf seen from behind, a small old figure, clearly shorter than the Elves around him, with a tall pointed blue hat with a wide brim pulled low so that his bushy eyebrows and face stay hidden in shadow, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible; he has just come ashore alone at the quay of the Grey Havens, a harbour of pale stone and white-timbered houses at the head of a long firth, with grey sea behind and low green hills; before him a few tall, slender Elves with no sign of age, grave and beautiful, in simple long robes, seen from behind or in profile, faces turned away or far, among them one old bearded Elf-lord in a long grey-blue cloak (Círdan the Shipwright) speaking with him; a single tall-masted white ship in the distance on the water; no ring displayed, no glowing jewels; calm evening light, golden and grey, figures small in the composition relative to the sea and sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I018 · passa (8/10)

Gandalf Cinzento está fiel à ficha: chapéu azul pontudo, capa cinza, cachecol prateado, barba branca, botas pretas, cajado e corpo mortal e cansado (UT, Istari). Mithlond bate com a ficha: firth estreito entre montanhas, crepúsculo de outono, casas baixas de pedra cinzenta, grey ships e paleta prateada. Chegada solitária por mar é compatível com 'landings' e 'different times'. Falta só a sobrancelha espessa, mas isso não bloqueia. O prompt não crava elementos de filme e respeita o estilo do canal.

## Cena I022 · corrigir (7/10)

A cena está bem no tempo (Anos das Árvores, sem Sol nem Lua) e evita o Gandalf velho, coerente com a narração. Mas a ficha de Valinor pede Valmar com cúpulas de prata e sinos, Ezellohar diante do portão oeste e a muralha das Pelóri; as Pelóri estão no lado errado. Telperion/Laurelin estão descritas na ficha de Valinor, e Olórin como Maia não tem ficha própria além de Gandalf (uso a memória do livro: os Maiar são espíritos sem forma fixa).

**Falta do obrigatório:**
- Valmar: cúpulas de prata, sinos e portões de ouro na planície; o prompt só dá "gates gleaming gold and silver"
- Monte verde Ezellohar diante do portão oeste de Valmar: o prompt diz só "green rise", sem ligar ao portão
- Campos dourados de trigo/jardins de Yavanna: a planície é só "fertile"
- Pelóri descritas como muralha altíssima, com coroas de gelo branco

**Induz ao proibido / contradiz o livro:**
- Pelóri "to the east": Valmar fica na planície a oeste das Pelóri, e a muralha corre entre a planície e o mar a leste, então a posição precisa de ajuste
- Ausência de luz de Maia: Olórin como "radiant silver-white light" é invenção livre, mas não pode lembrar o Gandalf Branco, que só existe depois de Moria; sem risco se mantido sem feições

**Sem ficha:** Telperion e Laurelin (as Duas Árvores) (fundo), Valmar (fundo), Pelóri (fundo), Ezellohar (fundo)

Prompt original:
```
A towering Maia spirit shown only as a figure of radiant silver-white light without visible face or features, standing on a green rise above the fertile plains of Valinor in the Years of the Trees; beyond him the silver-leaved Tree Telperion glows silver and the golden-flowered Tree Laurelin glows gold, their light mingling over the land; distant white-capped mountains of the Pelori wall to the east, the gates of Valmar gleaming gold and silver far off; starry sky, no Sun and no Moon in the sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A towering Maia spirit shown only as a figure of radiant silver-white light without visible face or features, standing on Ezellohar, a green mound before the western gate of the city of Valmar, above the fertile plains of Valinor in the Years of the Trees; behind him the silver-leaved Tree Telperion, with dark green leaves shining silver beneath, glows silver, and the Tree Laurelin, with clusters of yellow flame-like flowers, glows gold, their light mingling over the land; Valmar of many bells stands on the plain with golden gates and silver domes gleaming in the mingled lights; golden fields of tall wheat and green pastures spread around it; far to the east, beyond the plain, a towering wall of the Pelori mountains, sheer and immense, crowned with white ice, rises against a starry sky; no Sun and no Moon in the sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I026 · corrigir (5/10)

A ficha de Saruman diz que o 'Saruman the White' pleno é velho de cabelo e barba brancos com mechas negras, mas que na chegada (TA ~1000, tema da narração sobre Círdan e a ordem) ele tem 'raven hair' e veste branco com porte nobre. A narração fala do início da missão dos Istari, então o prompt deve mostrar o Saruman recém-chegado, de cabelo negro, de branco, em vez do ancião de barba branca do filme. Corrigi para isso, de costas e pequeno.

**Falta do obrigatório:**
- Narração fala de Saroumane como 'o maior de sua ordem' (ordem dos Istari); cena não situa nada que remeta à chegada/ordem: sem ficha de contexto, mas o visual do prompt deveria ser coerente com a época
- Cabelo e barba brancos com mechas negras perto dos lábios e das orelhas (já presente, mas a figura de costas não mostra; precisa ser legível de perfil)
- Vestes que cintilam e mudam de cor (3018) OU, se for a chegada (TA ~1000), cabelo negro e túnica branca; o prompt mistura ambas as épocas
- Alto porte, anel no dedo (3018)

**Induz ao proibido / contradiz o livro:**
- Túnica branca lisa com barba longa toda branca (figurino do filme) em época indefinida: a ficha só admite branco antes da traição, e então com cabelo negro na chegada ou velho de cabelo branco como 'o Branco'; 'long white hair and beard' sem época induz ao visual do filme
- Cena sem cajado ou época definida: risco de cajado de garras do filme

Prompt original:
```
Saruman the White, a tall old wizard in white robes, long white hair and beard with a few black strands, standing alone on a high rocky ledge at dusk looking out over a wide valley, small figure seen from behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Saruman at the time of his arrival in Middle-earth, a tall figure of noble bearing with raven-black hair falling to his shoulders, clad in a plain white robe and cloak, standing alone on a high rocky ledge at dusk and looking out over a wide darkening valley, small figure seen from behind or in distant profile; he holds a simple wooden staff; no close-up of any face; romantic 19th-century oil painting in the manner of Bierstadt and Thomas Cole, warm last light on the horizon, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I029 · corrigir (7/10)

O prompt acerta nos estandartes brancos, Vanyar e Noldor em armaduras, figuras pequenas e de costas, formas de luz sem rosto e os três picos de cinza e escória com fumaça (fichas guerre-colere, elfes e thangorodrim). Falta a planície devastada à frente, o rochedo na face e o céu escurecido pela fumaça, e convém descrever a luz dos Valar como silhuetas majestosas sem rosto, para evitar neve nos picos e vulcão cônico. A ficha diz que a marcha 'little is said in any tale', então o resto da paisagem é livre.

**Falta do obrigatório:**
- Thangorodrim: planície devastada (Ard-galen/Anfauglith) à frente dos picos e rochedo/precipício na face
- Thangorodrim: céu escurecido, 'dark and foul upon the northern sky', e a fumaça deve ser densa e escura
- Valar/Maiar: luz sem rosto; o prompt os mistura aos elfos sem diferenciá-los como silhuetas de luz majestosas
- Guerra da Cólera: estandartes brancos descritos, mas o texto não indica a presença de Ancalagon, das águias nem do navio luminoso de Eärendil (esses são do clímax; livres nesta cena de marcha)

**Induz ao proibido / contradiz o livro:**
- 'cold light of distant stars' e 'heavy sky' sugerem noite estrelada: a marcha do Silmarillion não descreve a hora; o céu deve ser escurecido pela fumaça de Thangorodrim, não um céu alpino limpo
- Picos 'made of ash and slag' estão certos, mas sem a planície devastada o gerador tende a pôr terra verde ou neve nas montanhas
- Risco de 'three immense peaks' virarem vulcão cônico ou cume nevado: precisa dizer negros, sem neve, sem lava, sem torre no topo

**Sem ficha:** Vanyar (fundo), Noldor (fundo), Ard-galen / Anfauglith (fundo)

Prompt original:
```
The host of the Valar marching to war across a wide northern land under the cold light of distant stars: a long column of elves of Valinor, the Vanyar and the Noldor, tall and grave, in white and silver armour, seen small and from far away, many of them walking with their backs to the viewer, under great white banners rippling in the wind; among them radiant shapes of pure light without any visible form, faceless, glowing white; in the distance the three immense black peaks of Thangorodrim, made of ash and slag, smoke pouring from their tops under a heavy sky; a sense of an army of gods descending on the world; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The host of the Valar marching north to war across a wide, barren, ash-grey plain (the devastated plain before Angband), under a sky darkened by smoke: a long column of the elves of Valinor, the Vanyar and the Noldor, tall and slender, grave, beardless, in white and silver armour, seen small and from far away, many of them walking with their backs to the viewer, under great white banners rippling in the wind; among them a few towering radiant silhouettes of pure white light, majestic and without any visible form, faceless, glowing, the Maiar and Valar as light only; in the far distance the three immense black peaks of Thangorodrim, artificial mountains made of ash and slag, jagged and sheer, with a bare precipice on the face of the nearest peak, no snow, no lava, no tower or castle on top, thick dark foul smoke pouring from their summits and spreading across the northern sky; a sense of an army of gods descending on the world; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I035 · corrigir (6/10)

A ficha de Tulkas está bem respeitada: cabelo e barba dourados, pele ruddy, a pé, sem arma, de costas e sem rosto. Mas a narração diz "Tulkas s'en réjouit. Pas Aulë", e o prompt mostra só Tulkas. Falta Aulë, ao menos como figura sóbria e pensativa junto à forja, sem aparência de Tulkas e sem armadura. Corrigi para uma composição dupla, com Tulkas de costas rindo ao fundo e Aulë em primeiro plano, de costas ou perfil, sério.

**Falta do obrigatório:**
- aule: a narração contrasta Tulkas com Aulë ("Pas Aulë"), mas Aulë não aparece nem é sugerido; falta uma figura de Vala ferreiro ligada à forja, que não se alegra
- tulkas: roupas e cenário não descritos (livre), mas falta ancorar o contexto do cap. 2 (Aulë e os Anões)

**Induz ao proibido / contradiz o livro:**
- Tulkas aparece sozinho, rindo, em luz dourada, sem a contraparte de Aulë; a cena não ilustra o contraste da narração (Aulë humilde/arrependido, Tulkas alegre)

Prompt original:
```
Tulkas the Valiant, a huge strong figure on foot with golden hair and golden beard and ruddy skin, unarmed, laughing with his head thrown back, seen from behind against golden light, faceless, no horse, no weapon; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Two great figures of the Valar in a vast hall of the Blessed Realm, romantic 19th-century oil painting. In the golden-lit background, Tulkas the Valiant, a huge strong figure on foot with golden hair and golden beard and ruddy skin, unarmed, laughing with his head thrown back, seen from behind, faceless, no horse, no weapon. In the shadowed foreground beside a great anvil and a forge with glowing embers, Aulë the Smith, a broad solemn craftsman-Vala in a rolled-sleeve work apron, bareheaded, no helmet, no armor, seen in profile or from behind with bowed head, grave and troubled, hands resting on a smith's hammer lowered at his side; stone and metal tools around him. Warm gold light against the dark forge. Both are tall majestic figures, not dwarves and not tree-like. No close-up of any face; no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I130 · passa (9/10)

O prompt segue a ficha de galadriel: bacia de prata larga e rasa, pedestal baixo esculpido como árvore ramificada, jarro de prata, vale verde fundo com longa escadaria, noite, mulher muito alta vestida toda de branco com cabelo de ouro profundo, de costas, e mallorns de casca prateada com folhas douradas. Não há Frodo nem Sam na imagem, então a ficha hobbits não se aplica, e nada induz ao proibido (sem sombria verde-azulada, sem rosto, sem pedestal alto). Os mallorns estão descritos na ficha de galadriel, então não precisam de ficha própria. A cena fica um pouco abstrata em relação à narração (que só anuncia o próximo episódio), mas é coerente com o tema.

**Sem ficha:** mallorn (árvores de Lothlórien) (fundo)
