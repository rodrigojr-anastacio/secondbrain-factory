# Portão de lore: prompts

- Cenas: `canais/lotr-fr/pesquisa/relancamento-2026-12-04/amostras-radagast/cenas.json` · canal `lotr-fr` · 14 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-opus-5-5` (API) · custo US$ 0.430 · 04/12/2026 12:05 · `tools/lore_check.py prompts`
- Resultado: passa 0 · corrigir 3 · bloqueio 2
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Ered Luin (Montanhas Azuis ao redor do golfo de Lhûn), Narya (Anel Vermelho), Valinor

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| 1 | 6 | corrigir | mirkwood, rhosgobel | Rhosgobel na borda oeste da floresta, com as terras abertas do vale do Anduin à vista (ficha rhosgobel); Descrição visual de Mirkwood: muralha escura de troncos enormes e retorcidos, hera, líquen, folhas escuras (ficha mirkwood); 'dark Mirkwood' sozinho não basta; Pássaros saindo pela porta aberta: sugere o interior cheio de bichos da casa do filme (proibido na ficha rhosgobel); Luz quente saindo da casa: insinua lareira acesa e alguém morando lá, o que contradiz a casa vazia ('Radagast was not there', FotR II, 3) |
| 2 | 6 | corrigir | mirkwood, radagast | Radagast: vestes castanho-terra ('earthen brown') dignas de um mago, não um manto qualquer; Mirkwood: troncos enormes e retorcidos com hera e líquen, folhas escuras, copa densa com luz esverdeada fraca e ar parado; Mirkwood: trilha élfica estreita com teias grossas e escuras entre as árvores, mas sem atravessar a trilha; Radagast: cena na borda da floresta, coerente com Rhosgobel perto das fronteiras de Mirkwood; 'worn brown tattered cloak' induz a aparência de mendigo ou bobo (proibido na ficha radagast: 'Simple' e 'Fool' são insultos de Saruman) e lembra o visual de filme; 'autumn' sem qualificação pode gerar folhagem colorida e clara, contrária ao obrigatório de folhas escuras e penumbra (ficha mirkwood) |
| 3 | 4 | bloqueio | cirdan, gandalf, istari, mithlond, radagast, saroumane | Chegadas separadas dos Istari, em momentos diferentes (ficha istari: Saruman primeiro e sozinho; Gandalf por último); Gandalf como o menor e de aparência mais velha, de cinza e com cajado (fichas istari/gandalf); Círdan com olhos brilhantes 'keen as stars' (ficha cirdan); Porto num firth longo e estreito com montanhas ao redor e paleta cinza/prateada melancólica (ficha mithlond); Navios élficos cinzentos ('grey ships'); o navio branco é o da partida de 3021; Os cinco magos desembarcando juntos do mesmo barco (proibido na ficha istari: 'landings', 'different times', 'came alone'); 'Pale towers' no porto: tende às torres brancas de Elostirion, que ficam nas Emyn Beraid, não em Mithlond (ficha mithlond); Navio branco da última partida transposto para a chegada c. TA 1000; Cores 'and so on' vagas, abrindo espaço para Magos Azuis em azul-elétrico ou outras cores |
| 4 | 5 | corrigir | gandalf, gwaihir, isengard, orthanc | Gandalf descrito como o Cinzento (capa cinza, chapéu azul alto e pontudo, barba branca, cajado) de pé no pináculo, entre os chifres de Orthanc; Fumaça e vapor de Isengard por baixo (à noite, iluminados de vermelho, azul ou verde venenoso), planície sem nada verde, poços e colunas com correntes (Isengard 3018); Águia de aparência natural, gigantesca, em tons de águia-real, capaz de carregar um homem; Pedra de Orthanc brilhando 'como molhada', com faces facetadas e arestas vivas; quatro pilares poligonais soldados num só bloco; plataforma estreita de pedra polida no topo; Muralha de Isengard como penhascos de rocha negra saindo do flanco da montanha; Bando de águias 'led by Gwaihir': no livro Gwaihir veio sozinho como mensageiro ('Gwaihir the Windlord... came unlooked-for to Orthanc'); 'One twisting spire': os pilares são soldados num corpo maciço, não um pináculo retorcido/esguio, o que puxa para o design do filme; 'Tiny figure' indefinida: sem descrição, o gerador pode pôr Gandalf de branco ou Saruman, proibido para o resgate de 3018 |
| 5 | 6 | bloqueio | manwe, taniquetil, yavanna | Yavanna: vestida de verde como cor dominante (a ficha exige; o prompt só diz 'luminous goddess crowned with flowers and ripe fruit'); Manwë: olhos de fogo azul e cetro de safira; Manwë: águias/falcões como mensageiros no céu (opcional, mas reforça a identidade); Taniquetil: a montanha mais alta do mundo, acima das nuvens, parte de uma cordilheira imensa (Pelóri) à beira do mar; 'goddess' + coroa de flores e frutos sem verde arrisca a deusa grega genérica (Deméter/Ceres) ou confusão com Vána (flores), proibidas na ficha de Yavanna; 'great tree in blossom' sob 'golden luminous light' pode virar uma das Duas Árvores luminosas (Laurelin); melhor deixar claro que é uma árvore comum, não brilhante; 'immense snowy peak' sem contexto pode virar montanha isolada na planície, proibida na ficha do Taniquetil |

## Cena 1 · corrigir (6/10)

A casa vazia no outono combina com a visita dos batedores de Elrond depois do Conselho (TA 3018). Uma cabana de madeira com telhado de colmo é escolha livre, já que a ficha diz que o livro não descreve a casa. Faltam a borda oeste com o vale do Anduin aberto e os traços canônicos de Mirkwood (troncos retorcidos, hera, líquen, folhas escuras), e a porta jorrando luz e pássaros puxa para o filme e para uma casa habitada.

**Falta do obrigatório:**
- Rhosgobel na borda oeste da floresta, com as terras abertas do vale do Anduin à vista (ficha rhosgobel)
- Descrição visual de Mirkwood: muralha escura de troncos enormes e retorcidos, hera, líquen, folhas escuras (ficha mirkwood); 'dark Mirkwood' sozinho não basta

**Induz ao proibido / contradiz o livro:**
- Pássaros saindo pela porta aberta: sugere o interior cheio de bichos da casa do filme (proibido na ficha rhosgobel)
- Luz quente saindo da casa: insinua lareira acesa e alguém morando lá, o que contradiz a casa vazia ('Radagast was not there', FotR II, 3)

Prompt original:
```
A small rustic wooden house with a mossy thatched roof, Rhosgobel, standing empty at the edge of the dark Mirkwood forest in autumn, front door ajar, warm late-afternoon light spilling out, flocks of birds flying out of the trees and the open door, fallen golden leaves, brooding ancient forest behind. Epic 19th-century romantic oil painting in the style of Thomas Cole and Albert Bierstadt, dramatic light, visible brushstrokes, no text, no frame, no border, no blood
```
Prompt corrigido sugerido:
```
A small, humble rustic wooden cottage with a weathered thatched roof and a low wattle fence around an overgrown herb garden, standing silent and deserted on the western eaves of a vast ancient forest in late autumn, door shut, windows dark and cold, no smoke from the chimney. Behind it rises the forest like a black and frowning wall: huge gnarled trunks with twisted branches, long dark leaves, thick ivy trailing over the roots and ground, grey lichen hanging from the boughs, deep gloom beneath the canopy. In front of and beside the cottage, open grassy lands slope westward toward a broad river valley under a pale, cool late-afternoon sky, with distant misty mountains on the far horizon. A few wild birds perch on the fence and in the edge trees, scattered fallen brown and russet leaves in the grass, a melancholy, abandoned mood. Epic 19th-century romantic oil painting in the style of Thomas Cole and Albert Bierstadt, dramatic light, visible brushstrokes, no people, no tree growing through the roof, no text, no frame, no border, no blood
```

## Cena 2 · corrigir (6/10)

A perífrase identifica Radagast corretamente, e o marrom e as aves estão de acordo com a ficha ('birds are especially his friends'). Porém, 'tattered' empurra para o mago maltrapilho de filme, e Mirkwood aparece só pelo nome, sem os troncos retorcidos, a hera, o líquen, a penumbra esverdeada e as teias fora da trilha que a ficha exige. Rosto, cajado e capuz são livres; a barba curta e castanha vem de nota tardia, citada pela ficha.

**Falta do obrigatório:**
- Radagast: vestes castanho-terra ('earthen brown') dignas de um mago, não um manto qualquer
- Mirkwood: troncos enormes e retorcidos com hera e líquen, folhas escuras, copa densa com luz esverdeada fraca e ar parado
- Mirkwood: trilha élfica estreita com teias grossas e escuras entre as árvores, mas sem atravessar a trilha
- Radagast: cena na borda da floresta, coerente com Rhosgobel perto das fronteiras de Mirkwood

**Induz ao proibido / contradiz o livro:**
- 'worn brown tattered cloak' induz a aparência de mendigo ou bobo (proibido na ficha radagast: 'Simple' e 'Fool' são insultos de Saruman) e lembra o visual de filme
- 'autumn' sem qualificação pode gerar folhagem colorida e clara, contrária ao obrigatório de folhas escuras e penumbra (ficha mirkwood)

Prompt original:
```
Full-body view from behind and slightly in profile of an old wizard in a worn brown tattered cloak with a wooden staff, face hidden by hood and hair, generic unrecognizable figure, surrounded by many birds (thrushes, sparrows, a hawk) perched on him and flying around, walking into the dark autumn Mirkwood forest along a narrow path. Epic 19th-century romantic oil painting in the style of Thomas Cole and Claude Lorrain, dramatic light, visible brushstrokes, no text, no frame, no border, no blood
```
Prompt corrigido sugerido:
```
Full-body view from behind and slightly in profile of an old wizard in dignified, long earthen-brown robes and a brown hooded cloak, simple but well-kept, holding a plain wooden staff, face mostly hidden by the hood, a short brown beard barely visible, generic unrecognizable figure. Many common wild birds (thrushes, sparrows, a hawk) are perched calmly on his shoulders and arm and flying around him. He stands at the edge of a vast ancient forest and walks onto a narrow elf-path leading into it. The forest rises like a black, frowning wall: huge gnarled trunks with twisted branches, thick ivy trailing over the trunks and along the ground, grey lichen, long dark leaves forming a dense canopy. Two great old trees lean together over the path like a gloomy arch. Beneath the canopy there is near darkness, with only faint greenish light and still air. Thick dark cobwebs stretch from tree to tree beside the path, but none cross it. Late season, with a few fallen dark-brown leaves on the ground and somber muted tones, never bright or colorful. Behind the wizard, a pale sky over the open grassland at the forest border. Epic 19th-century romantic oil painting in the style of Thomas Cole and Claude Lorrain, dramatic light, visible brushstrokes, no text, no frame, no border, no blood
```

## Cena 3 · bloqueio (4/10)

O Círdan alto, velho e de barba longa e o cenário de firth estão corretos, mas a ficha istari proíbe explicitamente os cinco chegando juntos: o texto fala de chegadas separadas, com Saruman primeiro e sozinho. Corrigi para a chegada de Gandalf, o último (cinzento, o menor, com cajado), recebido por Círdan, que lhe oferece Narya de pedra vermelha (cena de UT), em porto cinzento sem torres brancas e com navios cinzentos.

**Falta do obrigatório:**
- Chegadas separadas dos Istari, em momentos diferentes (ficha istari: Saruman primeiro e sozinho; Gandalf por último)
- Gandalf como o menor e de aparência mais velha, de cinza e com cajado (fichas istari/gandalf)
- Círdan com olhos brilhantes 'keen as stars' (ficha cirdan)
- Porto num firth longo e estreito com montanhas ao redor e paleta cinza/prateada melancólica (ficha mithlond)
- Navios élficos cinzentos ('grey ships'); o navio branco é o da partida de 3021

**Induz ao proibido / contradiz o livro:**
- Os cinco magos desembarcando juntos do mesmo barco (proibido na ficha istari: 'landings', 'different times', 'came alone')
- 'Pale towers' no porto: tende às torres brancas de Elostirion, que ficam nas Emyn Beraid, não em Mithlond (ficha mithlond)
- Navio branco da última partida transposto para a chegada c. TA 1000
- Cores 'and so on' vagas, abrindo espaço para Magos Azuis em azul-elétrico ou outras cores

**Sem ficha:** Narya (Anel Vermelho), Ered Luin (Montanhas Azuis ao redor do golfo de Lhûn)

Prompt original:
```
A white elven ship arriving at the Grey Havens (Mithlond), a Tolkien elven harbor of pale towers on a long fjord-like inlet; five tiny robed figures (wizards in blue, brown, white, grey and so on) disembarking onto the quay, where the tall ancient elf shipwright Cirdan with a long grey beard greets them; golden sunlight over a calm sea, figures small in a vast landscape. Epic 19th-century romantic oil painting in the style of Claude Lorrain and Bierstadt, visible brushstrokes, no text, no frame, no border
```
Prompt corrigido sugerido:
```
An elven grey ship moored at the Grey Havens, a quiet elven harbour of low grey stone quays, simple stone houses and storehouses at the head of a long, narrow firth of the sea, with dark blue-grey mountains rising on both sides of the inlet and other grey-hulled elven ships at anchor; a single robed figure has just stepped ashore alone: an old man, smaller and more aged-looking than one would expect, grey-haired and clad in plain ash-grey robes, leaning on a simple wooden staff; on the quay a very tall, ancient elf with a long grey beard and grey hair, his eyes bright and keen as stars, greets him and holds out a small gold ring set with a stone red as fire; no other wizards present; soft silver-grey evening light, pale mist over a calm grey sea, a melancholy, solemn mood, figures small in a vast landscape. Epic 19th-century romantic oil painting in the style of Claude Lorrain and Bierstadt, visible brushstrokes, generic faces, no white towers, no marble palaces, no text, no frame, no border
```

## Cena 4 · corrigir (5/10)

Acerta a noite de lua, a pedra negra, os quatro pilares fundidos com quatro chifres e o anel de Isengard (fichas orthanc/isengard). Erra ao pôr um bando de águias (a ficha gwaihir diz que Gwaihir veio só como mensageiro), ao usar 'twisting spire', que contraria o corpo maciço de quatro pilares, e ao omitir Gandalf o Cinzento e a fumaça de Isengard, obrigatórios no resgate. Lua cheia não consta do livro ('a night of moon'), então ficou como lua brilhante, sem afirmar a fase.

**Falta do obrigatório:**
- Gandalf descrito como o Cinzento (capa cinza, chapéu azul alto e pontudo, barba branca, cajado) de pé no pináculo, entre os chifres de Orthanc
- Fumaça e vapor de Isengard por baixo (à noite, iluminados de vermelho, azul ou verde venenoso), planície sem nada verde, poços e colunas com correntes (Isengard 3018)
- Águia de aparência natural, gigantesca, em tons de águia-real, capaz de carregar um homem
- Pedra de Orthanc brilhando 'como molhada', com faces facetadas e arestas vivas; quatro pilares poligonais soldados num só bloco; plataforma estreita de pedra polida no topo
- Muralha de Isengard como penhascos de rocha negra saindo do flanco da montanha

**Induz ao proibido / contradiz o livro:**
- Bando de águias 'led by Gwaihir': no livro Gwaihir veio sozinho como mensageiro ('Gwaihir the Windlord... came unlooked-for to Orthanc')
- 'One twisting spire': os pilares são soldados num corpo maciço, não um pináculo retorcido/esguio, o que puxa para o design do filme
- 'Tiny figure' indefinida: sem descrição, o gerador pode pôr Gandalf de branco ou Saruman, proibido para o resgate de 3018

Prompt original:
```
Giant eagles of Middle-earth led by the great eagle Gwaihir soaring around the summit of Orthanc, the black glossy tower Orthanc, clearly made of four distinct tall angular black stone pillars fused together into one twisting spire with four sharp horn-like peaks at the top, rising from the ring-shaped walls of Isengard, at night under a big full moon, clouds, epic low dramatic angle, a tiny figure atop the tower. Epic 19th-century romantic oil painting in the style of Thomas Cole and Caspar David Friedrich, dramatic moonlight, visible brushstrokes, no text, no frame, no border, no blood
```
Prompt corrigido sugerido:
```
A single gigantic eagle, Gwaihir the Windlord, a natural-looking golden eagle of immense size with dark brown and tawny-gold plumage, broad wings spread wide, no saddle or harness, swooping down out of a moonlit night sky toward the summit of a black stone tower. On the narrow platform of polished stone between the tower's four horns stands a lone old man, Gandalf the Grey: long grey cloak blowing in the wind, tall pointed blue hat with a brim, long white beard, wooden staff in hand, looking up at the approaching eagle. The tower, Orthanc, is a sheer peak of black rock gleaming as if wet: four mighty many-sided stone piers welded into one massive solid block with sharp, freshly chiselled-looking edges and many deep narrow windows. It rises straight and unbroken, not twisted, about five hundred feet, and near the summit it opens into exactly four sharp horns pointed like spear tips. Far below lies the vast circle of Isengard: a towering ring-wall of black rock like cliffs, jutting from the dark flank of a mountain and enclosing a shallow bowl-shaped plain about a mile across. Nothing green grows inside; there are dark paved roads lined with rows of marble, copper and iron pillars joined by heavy chains, low stone domes over shafts, and plumes of smoke and vapour rising from vents, lit from beneath with red, blue and venomous green glows. Late-summer night, a bright moon behind drifting clouds, epic low dramatic angle looking up at the tower and the eagle. Epic 19th-century romantic oil painting in the style of Thomas Cole and Caspar David Friedrich, dramatic moonlight, visible brushstrokes, generic face not resembling any actor, no text, no frame, no border, no blood
```

## Cena 5 · bloqueio (6/10)

Está certo o manto azul de Manwë, o pico nevado do Taniquetil e a ligação de Yavanna com frutos e árvores, sem raio nem armadura. Falta o verde dominante de Yavanna ('robed in green', Valaquenta), o cetro de safira e os olhos de fogo azul de Manwë, e o Taniquetil como o pico mais alto de uma cordilheira à beira do mar, acima das nuvens. Valinor não tem ficha; a geografia foi completada pela ficha do Taniquetil.

**Falta do obrigatório:**
- Yavanna: vestida de verde como cor dominante (a ficha exige; o prompt só diz 'luminous goddess crowned with flowers and ripe fruit')
- Manwë: olhos de fogo azul e cetro de safira
- Manwë: águias/falcões como mensageiros no céu (opcional, mas reforça a identidade)
- Taniquetil: a montanha mais alta do mundo, acima das nuvens, parte de uma cordilheira imensa (Pelóri) à beira do mar

**Induz ao proibido / contradiz o livro:**
- 'goddess' + coroa de flores e frutos sem verde arrisca a deusa grega genérica (Deméter/Ceres) ou confusão com Vána (flores), proibidas na ficha de Yavanna
- 'great tree in blossom' sob 'golden luminous light' pode virar uma das Duas Árvores luminosas (Laurelin); melhor deixar claro que é uma árvore comum, não brilhante
- 'immense snowy peak' sem contexto pode virar montanha isolada na planície, proibida na ficha do Taniquetil

**Sem ficha:** Valinor

Prompt original:
```
Valinor, sacred scene: Yavanna, a tall luminous goddess of growth crowned with flowers and ripe fruit, standing on a green hill with a great tree in blossom, and beside her Manwe, lord of the winds, a majestic radiant figure in blue robes before the immense snowy peak of Taniquetil under a wind-swept sky; divine figures large and glowing, serene faces not resembling any real person. Sacred romantic 19th-century oil painting in the style of Thomas Cole and Claude Lorrain, golden luminous light, visible brushstrokes, no text, no frame, no border
```
Prompt corrigido sugerido:
```
Valinor, sacred scene of the Blessed Realm: Yavanna, a very tall serene woman robed in flowing deep green garments, green as the dominant colour of her figure, wearing a simple circlet of leaves and golden wheat ears, ripe fruit and sheaves of grain at her feet, one hand resting on the trunk of a great ordinary green tree in white blossom (a natural tree, not glowing), standing on a grassy hill among orchards, young saplings and flowering meadows; beside her Manwë, a majestic and peaceful kingly figure in rich blue robes and mantle, his eyes shining with a clear blue fire, holding a slender sceptre of deep blue sapphire, calm benevolent bearing, no armour, no helmet, no lightning, no heavy gold crown; behind them, far in the distance, the vast wall of the Pelóri mountain range rising along the edge of the sea, and above all the others the immense white peak of Taniquetil, the highest mountain of the world, clad in everlasting snow, its summit soaring above the clouds where faint pale halls glimmer, wind-swept sky with streaming clouds and great eagles and hawks circling high around the pinnacle; divine figures large and softly glowing, serene generic faces not resembling any real person. Sacred romantic 19th-century oil painting in the style of Thomas Cole and Claude Lorrain, warm luminous light, visible brushstrokes, no glowing silver or golden magical trees, no Greek temples, no text, no frame, no border
```
