# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.012 · 12/12/2026 21:44 · `tools/lore_check.py prompts`
- Resultado: passa 4 · corrigir 5 · bloqueio 1
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Laurelin, Telperion
- Fichas recomendadas (entidade só de fundo, não bloqueia): Angainor (corrente), Ard-galen (planície devastada), Ered Engrin (Montanhas de Ferro), Tulkas, orcs

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I003 | 6 | corrigir | barad-dur, gandalf, orodruin, sauron | Barad-dûr deve aparecer como fortaleza colossal de muitas torres e ameias, com pináculos cruéis e coroa de ferro na torre mais alta: o prompt já descreve bem, mas o horizonte precisa mostrá-la envolta em sombra e nuvens, sem torre única fina; Gandalf: o prompt diz 'tall pointed blue hat with a wide brim', correto, mas 'his face not visible' e 'seen from behind' estão corretos; falta explicitar que é o Gandalf cinzento (capa cinza, cachecol prateado, botas pretas), o que já está; ok; Orodruin: falta a estrada em espiral e a fumaça no topo ('reeking head' envolto em nuvem); o prompt diz só 'smoking faintly', o que é aceitável mas deve dizer cume envolto em fumaça e nuvem; Chapéu azul com aba larga está correto, mas 'wide brim' pode levar a chapéu de filme; a ficha pede aba, sem especificar largura, então ajustar para 'brim' comum; 'Eye of red flame' com 'lidless' pode ser lido como olho gigante pousado no topo da torre entre chifres; o livro põe o Olho como 'flame of red, the flicker of a piercing Eye' sobre a torre, sem chifres, então deve ficar entre nuvens, fora da torre; 'Mordor under a red-smouldering sky' é livre, mas 'iron crown' com 'cruel pinnacles' está fiel; o prompt está bom nesse ponto |
| I004 | 6 | corrigir | elfes, guerre-colere, gwaihir, thangorodrim, valar | Estandartes brancos da hoste (Vanyar e Noldor) devem aparecer explicitamente como brancos, o que o prompt já faz, mas falta a referência aos Vanyar/Noldor de Valinor.; Ancalagon, o dragão negro alado caindo sobre os picos de Thangorodrim, que se partem; o prompt não o descreve.; Eärendil com o navio Vingilot de luz branca no céu, cercado por grandes aves; o prompt só menciona águias genericamente.; Picos de Thangorodrim descritos como três picos negros, com fumaça densa e escura saindo dos topos; o prompt diz 'three immense black smoking peaks', o que basta, mas falta o céu escurecido.; Águias descritas como 'great eagles' sem indicação de tamanho gigantesco e natural: a ficha pede águias de aparência natural, mas gigantescas, sem brilho ou cores fantasiosas; o prompt não as proíbe de brilhar.; Hoste de elfos 'radiant faceless figures of light' pode sugerir Valar em forma luminosa sem rosto, o que é aceitável, mas o prompt mistura elfos de armadura com figuras de luz sem separar Maiar/Valar dos Elfos.; Falta a negativa explícita contra sangue e corpos em destaque na cena de batalha, que a ficha de guerre-colere proíbe (o prompt diz 'no blood', então está coberto).;  Ausência de referência ao Máhanaxar não é problema aqui, mas a ficha de valar não exige sua presença nesta cena. |
| I010 | 8 | passa | gandalf | — |
| I014 | 9 | passa | istari, mithlond | — |
| I022 | 9 | bloqueio | gandalf, valinor | — |
| I029 | 9 | passa | elfes, gandalf, guerre-colere, thangorodrim, valar, valinor | — |
| I035 | 6 | corrigir | aule, tulkas | Aulë como figura de Vala artífice ligada à forja (forja, martelo, metal), ausente do prompt, que só mostra Tulkas; A narração diz 'Pas Aulë' (Aulë não é o guerreiro), mas o prompt mostra apenas Tulkas, sem contraste com Aulë, o que pode desalinhar a cena com o sentido do texto; Tulkas 'laughing' é fiel ao livro (ri na guerra), mas o prompt não cita a luta de mãos nuas, então a cena pode parecer genérica |
| I036 | 5 | corrigir | aule, utumno | Forja/hall sob montanhas como sala dos Anões (ok), mas a cena não situa Utumno: fortaleza subterrânea sob montanhas escuras no norte, luz só de estrelas, sem sol ou lua; Aulë com o martelo erguido e chorando (cena do martelo), não apenas cabisbaixo; Anões adormecidos/inertes diante de Aulë; O prompt pede 'the forge glowing' e luz de forja, o que pode sugerir fogo de forja sem contexto de Era das Estrelas; falta a ausência de sol e lua; A cena cita 'great forge hall' sem indicar que o livro situa os Anões no salão sob montanhas na Terra-média, não em Valinor (ok, mas precisa explicitar a escuridão); Aulë descrito apenas como 'powerful broad figure' sem marcar a Vala humilde e arrependida; a narração (N030) fala de aflição pela guerra, o que a cena deve mostrar |
| I039 | 9 | passa | morgoth, utumno | — |
| I046 | 8 | corrigir | angband, morgoth, silmarils, thangorodrim | Morgoth não aparece no prompt, mas a narração cita 'Melkor, devenu Morgoth' e 'règne depuis Angband': se a cena sugerir o senhor, deve ser só sombra ou coroa de ferro, sem rosto; Silmarils citados na narração: se mostrados, devem ser joias pequenas de luz própria, como estrelas, não gemas coloridas; Ard-galen é descrita como planície cinza e queimada, adequado à ficha de Angband; 'Ard-galen' e 'Ered Engrin' aparecem só como nomes; o gerador não os conhece, por isso a descrição visual do prompt precisa ficar; O prompt diz 'the great gate of Angband opening into a tunnel under the mountains', o que está correto, mas falta a ideia de portão de ferro escuro e de entrada subterrânea guardada; Não há referência a Morgoth no prompt, mas a narração menciona o reinado dele: o prompt não deve sugerir figura humana nem monstro com chifres |

## Cena I003 · corrigir (6/10)

O prompt acerta a figura do Gandalf cinzento (chapéu azul alto e pontudo, capa cinza, cachecol prateado, botas pretas, de costas, sem rosto) e a Barad-dûr com pináculos cruéis e coroa de ferro, além de manter o Olho sem corpo nem rosto. Deve-se evitar que o Olho pareça pousado no topo entre chifres, como no filme, e descrever Orodruin com cume envolto em fumaça e nuvem, conforme o livro.

**Falta do obrigatório:**
- Barad-dûr deve aparecer como fortaleza colossal de muitas torres e ameias, com pináculos cruéis e coroa de ferro na torre mais alta: o prompt já descreve bem, mas o horizonte precisa mostrá-la envolta em sombra e nuvens, sem torre única fina
- Gandalf: o prompt diz 'tall pointed blue hat with a wide brim', correto, mas 'his face not visible' e 'seen from behind' estão corretos; falta explicitar que é o Gandalf cinzento (capa cinza, cachecol prateado, botas pretas), o que já está; ok
- Orodruin: falta a estrada em espiral e a fumaça no topo ('reeking head' envolto em nuvem); o prompt diz só 'smoking faintly', o que é aceitável mas deve dizer cume envolto em fumaça e nuvem

**Induz ao proibido / contradiz o livro:**
- Chapéu azul com aba larga está correto, mas 'wide brim' pode levar a chapéu de filme; a ficha pede aba, sem especificar largura, então ajustar para 'brim' comum
- 'Eye of red flame' com 'lidless' pode ser lido como olho gigante pousado no topo da torre entre chifres; o livro põe o Olho como 'flame of red, the flicker of a piercing Eye' sobre a torre, sem chifres, então deve ficar entre nuvens, fora da torre
- 'Mordor under a red-smouldering sky' é livre, mas 'iron crown' com 'cruel pinnacles' está fiel; o prompt está bom nesse ponto

Prompt original:
```
Gandalf the Grey, a small old man seen from behind, standing on a bare hilltop, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible; he faces a far horizon of ash-grey plains and dark ridges of Mordor under a red-smouldering sky, with the cone of Orodruin smoking faintly in the distance; far away on the horizon Barad-dûr, an immense black fortress of many towers and battlements, its topmost tower crowned with cruel pinnacles like an iron crown, and high above it, among dark clouds, a great lidless Eye of red flame, seen only as a distant glowing presence, no body, no figure, no face; romantic 19th-century oil painting, dramatic chiaroscuro light, no close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gandalf the Grey, a small old man seen from behind, standing on a bare hilltop, his tall pointed blue hat clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible; he faces a far horizon of ash-grey plains and dark ridges of Mordor under a red-smouldering sky, with the great cone of Orodruin rising far away, its reeking head swathed in dark smoke and cloud, a faint red glow in its smouldering crater; far away on the horizon Barad-dûr, an immense black fortress of many towers and battlements, its topmost tower crowned with cruel pinnacles like an iron crown, the whole fortress wrapped in shadow and dark clouds; high above it, among the clouds, a flame of red light flickering like a piercing Eye, seen only as a distant glowing presence, no body, no horns, no figure, no face; romantic 19th-century oil painting, dramatic chiaroscuro light, no close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I004 · corrigir (6/10)

A cena acerta o estilo da Guerra da Ira: hoste branca em escala de paisagem, sem rostos em close, e os picos de Thangorodrim negros e fumegantes. Falta descrever Ancalagon e o Vingilot de Eärendil, que são o núcleo visual do desfecho, e esclarecer que as águias são de tamanho natural gigantesco, sem cores fantasiosas.

**Falta do obrigatório:**
- Estandartes brancos da hoste (Vanyar e Noldor) devem aparecer explicitamente como brancos, o que o prompt já faz, mas falta a referência aos Vanyar/Noldor de Valinor.
- Ancalagon, o dragão negro alado caindo sobre os picos de Thangorodrim, que se partem; o prompt não o descreve.
- Eärendil com o navio Vingilot de luz branca no céu, cercado por grandes aves; o prompt só menciona águias genericamente.
- Picos de Thangorodrim descritos como três picos negros, com fumaça densa e escura saindo dos topos; o prompt diz 'three immense black smoking peaks', o que basta, mas falta o céu escurecido.

**Induz ao proibido / contradiz o livro:**
- Águias descritas como 'great eagles' sem indicação de tamanho gigantesco e natural: a ficha pede águias de aparência natural, mas gigantescas, sem brilho ou cores fantasiosas; o prompt não as proíbe de brilhar.
- Hoste de elfos 'radiant faceless figures of light' pode sugerir Valar em forma luminosa sem rosto, o que é aceitável, mas o prompt mistura elfos de armadura com figuras de luz sem separar Maiar/Valar dos Elfos.
- Falta a negativa explícita contra sangue e corpos em destaque na cena de batalha, que a ficha de guerre-colere proíbe (o prompt diz 'no blood', então está coberto).
-  Ausência de referência ao Máhanaxar não é problema aqui, mas a ficha de valar não exige sua presença nesta cena.

Prompt original:
```
The host of the Valar in the War of Wrath: far away, a vast army of tall elves in pale armour marching under white banners toward the three immense black smoking peaks of Thangorodrim in the north, radiant faceless figures of light among them, great eagles in the dark sky, battle only suggested at the scale of a landscape; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The host of the Valar in the War of Wrath, far away across a bleak northern plain: a vast army of tall, slender Elves of Valinor, Vanyar and Noldor, in pale armour, marching beneath white banners toward the three immense black peaks of Thangorodrim, their summits wreathed in dark, dense smoke that rises into a darkened northern sky; among the host, radiant figures of pure light with no visible faces, suggesting the Valar; high above, the bright white ship Vingilot of Eärendil shining in the dark air, surrounded by great eagles of natural brown and gold plumage, as large as ships' sails; in the far sky a huge black winged dragon, Ancalagon, falling toward the peaks, which are breaking apart; battle only suggested at the scale of a landscape, no bodies, no blood; no close-up of any face; romantic 19th-century oil painting, dramatic light, no text, no letters, no frame, no film or actor likeness
```

## Cena I010 · passa (8/10)

A cena mostra apenas a mão e a manga de capa cinza com cajado e cachecol prateado, o que é coerente com a ficha de Gandalf (capa longa cinza, cachecol prateado, cajado) e não mostra rosto nem chapéu, evitando o chapéu cinza proibido. O prompt não descreve o chapéu azul nem a barba, mas como a cena não os mostra, não há falta de obrigatório visível; o elemento pode ser lido como Gandalf Cinzento sem induzir erro.

## Cena I014 · passa (9/10)

Está certo: porto élfico à beira de um firth longo e estreito, colinas e montanhas cinzentas, crepúsculo de outono, uma única figura idosa de cinza com cajado, vista de costas e pequena, chegada separada e sem outros passageiros, como pede a ficha dos Istari. Não há nada proibido: nenhum grupo desembarcando junto, nenhum poder majestoso, nenhum visual de filme. A figura não é nomeada, então fica como Istari genérico, o que é compatível com a narração; se for lida como Gandalf, também é coerente com a ficha (cinza, cajado, o último a chegar). O navio cinza de velas cinzas é detalhe livre, mas o cais deve continuar de pedra cinzenta, sem mármore branco.

## Cena I022 · bloqueio (9/10)

Cena fiel à ficha de Valinor: Anos das Árvores sem Sol nem Lua, Telperion prateada e Laurelin dourada, Pelóri a leste, Valmar com portões de ouro e cúpulas prateadas, e o monte Ezellohar diante do portão oeste. Como a cena mostra Olórin antes de ser enviado, a figura de luz sem rosto está correta e não usa o figurino cinzento ou branco de Gandalf. Telperion e Laurelin não têm ficha própria, mas são elementos centrais da imagem.

**Sem ficha:** Telperion, Laurelin

Prompt original:
```
A towering Maia spirit shown only as a figure of radiant silver-white light without visible face or features, standing on a green rise above the fertile plains of Valinor in the Years of the Trees; beyond him the silver-leaved Tree Telperion glows silver and the golden-flowered Tree Laurelin glows gold, their light mingling over the land; distant white-capped mountains of the Pelori wall to the east, the gates of Valmar gleaming gold and silver far off; starry sky, no Sun and no Moon in the sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A towering Maia spirit shown only as a figure of radiant silver-white light without visible face or features, standing on a green rise above the fertile plains of Valinor in the Years of the Trees; beyond him the silver-leaved Tree Telperion glows silver and the golden-flowered Tree Laurelin glows gold, their light mingling over the land; distant white-capped mountains of the Pelori wall to the east, the gates of Valmar gleaming gold and silver far off; starry sky, no Sun and no Moon in the sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I029 · passa (9/10)

Certo: a hoste de Valinor com estandartes brancos (Vanyar e Noldor), os Valar só como luz sem rosto e os três picos de cinza e fumaça do Thangorodrim seguem a ficha guerre-colere, a ficha valar e a ficha thangorodrim, sem close de rosto. Gandalf aparece só na narração e não na imagem, por isso não há obrigatório visual a cumprir; a queda de Ancalagon sobre os picos é obrigatório da ficha guerre-colere, mas a cena mostra a marcha antes da batalha, então não é exigida aqui.

## Cena I035 · corrigir (6/10)

Tulkas está bem descrito conforme a ficha: figura enorme, cabelo e barba dourados, pele avermelhada, sem armas, a pé, de costas e sem rosto. A narração, porém, contrapõe Tulkas (guerreiro que se alegra) a Aulë (que não), e o prompt ignora Aulë, que é uma entidade da ficha citada na narração.

**Falta do obrigatório:**
- Aulë como figura de Vala artífice ligada à forja (forja, martelo, metal), ausente do prompt, que só mostra Tulkas

**Induz ao proibido / contradiz o livro:**
- A narração diz 'Pas Aulë' (Aulë não é o guerreiro), mas o prompt mostra apenas Tulkas, sem contraste com Aulë, o que pode desalinhar a cena com o sentido do texto
- Tulkas 'laughing' é fiel ao livro (ri na guerra), mas o prompt não cita a luta de mãos nuas, então a cena pode parecer genérica

Prompt original:
```
Tulkas the Valiant, a huge strong figure on foot with golden hair and golden beard and ruddy skin, unarmed, laughing with his head thrown back, seen from behind against golden light, faceless, no horse, no weapon; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Two contrasting figures in a romantic 19th-century oil painting: in the foreground, a huge strong figure of Tulkas the Valiant on foot, seen from behind, golden hair and golden beard, ruddy skin, bare hands, unarmed, laughing with head thrown back against a golden light; in the background, small and turned away, a broad-shouldered Vala Aulë the Smith in a dim underground forge-hall under mountains, a great hammer lowered at his side, glowing embers and an anvil, sober and not aggressive; no close-up of any face, faceless figures, no horse, no sword or spear, no armour; no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I036 · corrigir (5/10)

A ficha de aule permite figura ampla de trabalhador sem rosto, avental e sem elmo, o que está certo; o prompt não cita martelo erguido nem Anões inertes, que são o obrigatório da cena do Silmarillion. A narração trata de Utumno, mas a imagem não mostra a fortaleza subterrânea no norte sob estrelas, nem a guerra com terra tremendo e luzes de fogo ao longe, então a cena fica sem identidade de Utumno.

**Falta do obrigatório:**
- Forja/hall sob montanhas como sala dos Anões (ok), mas a cena não situa Utumno: fortaleza subterrânea sob montanhas escuras no norte, luz só de estrelas, sem sol ou lua
- Aulë com o martelo erguido e chorando (cena do martelo), não apenas cabisbaixo
- Anões adormecidos/inertes diante de Aulë

**Induz ao proibido / contradiz o livro:**
- O prompt pede 'the forge glowing' e luz de forja, o que pode sugerir fogo de forja sem contexto de Era das Estrelas; falta a ausência de sol e lua
- A cena cita 'great forge hall' sem indicar que o livro situa os Anões no salão sob montanhas na Terra-média, não em Valinor (ok, mas precisa explicitar a escuridão)
- Aulë descrito apenas como 'powerful broad figure' sem marcar a Vala humilde e arrependida; a narração (N030) fala de aflição pela guerra, o que a cena deve mostrar

Prompt original:
```
Aulë the Smith, a powerful broad figure in a dark leather apron seen from behind, standing still with his head bowed in a great forge hall under the mountains, the forge glowing; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A broad, powerful Vala figure, Aulë the Smith, seen from behind in a dark leather apron with sleeves rolled up, head bowed in sorrow, one great hammer lowered in his hand, standing in a vast subterranean hall carved under dark mountains in the far north of Middle-earth; the hall lit only by starlight falling through broken, unroofed vault openings, no sun and no moon in the sky; in the distance beyond the hall, the glow of great distant fires rising from the north; faint sleeping dwarf-figures lying still on the stone floor before him, unmoving; stone columns, anvil and tools; romantic 19th-century oil painting, dramatic chiaroscuro, no close-up of any face, no text, no letters, no frame, no blood, no armour, no weapons of war, no film or actor likeness
```

## Cena I039 · passa (9/10)

O prompt respeita a ficha de Utumno: fortaleza subterrânea sob montanhas do norte, luz só de estrelas, portões quebrados e salões destelhados, e Morgoth acorrentado pela Angainor. Morgoth aparece apenas como silhueta sem rosto, com a coroa de ferro e o escudo negro, conforme a ficha de Morgoth. Tulkas não aparece como figura nomeada, e a corrente é só citada, então o prompt fica dentro do canal.

**Sem ficha:** Angainor (corrente) (fundo), Tulkas (fundo)

## Cena I046 · corrigir (8/10)

O prompt acerta os três picos negros de cinza e escória com fumaça no topo, a planície devastada à frente e a ausência de castelo ou lava, conforme a ficha de Thangorodrim. Falta descrever o portão de Angband como entrada de ferro escura no sopé, e a narração cita Morgoth e os Silmarils sem que o prompt os mostre, o que é aceitável desde que não sejam representados de forma proibida.

**Falta do obrigatório:**
- Morgoth não aparece no prompt, mas a narração cita 'Melkor, devenu Morgoth' e 'règne depuis Angband': se a cena sugerir o senhor, deve ser só sombra ou coroa de ferro, sem rosto
- Silmarils citados na narração: se mostrados, devem ser joias pequenas de luz própria, como estrelas, não gemas coloridas
- Ard-galen é descrita como planície cinza e queimada, adequado à ficha de Angband

**Induz ao proibido / contradiz o livro:**
- 'Ard-galen' e 'Ered Engrin' aparecem só como nomes; o gerador não os conhece, por isso a descrição visual do prompt precisa ficar
- O prompt diz 'the great gate of Angband opening into a tunnel under the mountains', o que está correto, mas falta a ideia de portão de ferro escuro e de entrada subterrânea guardada
- Não há referência a Morgoth no prompt, mas a narração menciona o reinado dele: o prompt não deve sugerir figura humana nem monstro com chifres

**Sem ficha:** Ered Engrin (Montanhas de Ferro) (fundo), Ard-galen (planície devastada) (fundo), orcs (fundo)

Prompt original:
```
The three immense jagged black peaks of Thangorodrim, built of ash and slag and black volcanic refuse, their summits wreathed in thick dark smoke, rising above a dark iron-grey mountain wall of the Ered Engrin in the far north; at the foot of the peaks the great gate of Angband opening into a tunnel under the mountains; in the foreground a desolate, blighted plain of grey ash and scorched refuse (Ard-galen) stretches toward the mountains under a darkened northern sky; tiny hunched figures of orcs only at the foot of the rock, seen from afar; no lava flow, no castle, no tower, no close-up of any face; romantic 19th-century oil painting, dramatic low light, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Three immense jagged black peaks of Thangorodrim, built of ash, slag and black volcanic refuse, their summits wreathed in thick dark smoke that rises into a darkened northern sky; the peaks stand against a dark iron-grey mountain wall of the Ered Engrin (Iron Mountains) in the far north; at the foot of the peaks a great gate of dark forged iron set into the rock, an opening leading into a tunnel beneath the mountains, the entrance flanked by heaps of black refuse; in the foreground a desolate, blighted plain of grey ash and scorched refuse (Ard-galen) stretches toward the mountains, bare of grass or trees; tiny hunched figures of orcs only at the foot of the rock, seen from afar; no lava flow, no castle, no tower, no snow, no visible face or figure of Morgoth, no Eye, no Silmarils visible; romantic 19th-century oil painting, dramatic low light, no text, no letters, no frame, no blood, no film or actor likeness
```
