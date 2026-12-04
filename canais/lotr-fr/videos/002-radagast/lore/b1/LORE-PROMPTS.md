# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/002-radagast/cenas.json` · canal `lotr-fr` · 34 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-opus-5-5` (API) · custo US$ 0.705 · 04/12/2026 17:37 · `tools/lore_check.py prompts`
- Resultado: passa 0 · corrigir 10 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Montanhas Nebulosas (extremo sul, ao fundo de Isengard)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I003 | 7 | corrigir | manwe, radagast, yavanna | Manwë: cetro de safira e majestade serena de rei-pacificador (ficha manwe); Yavanna: mulher alta, com o verde como cor dominante, ligada a plantas e árvores (só 'green-robed figure' está fraco); Estilo do canal: pintura a óleo romântica do séc. XIX, sem texto, sem moldura; 'long grey-brown beard': a ficha radagast prefere barba curta e castanha e diz que a barba longa (de filme) nunca deve ser obrigatória; 'vast faint presences in the clouds' pode gerar um Manwë de corpo feito de nuvem ou tempestade ameaçadora (proibido na ficha manwe) |
| I004 | 7 | corrigir | gandalf, gwaihir, isengard, orthanc | Isengard em 3018: plumas de fumaça e vapor saindo de poços, iluminadas por baixo em vermelho, azul ou verde venenoso; nada verde na planície; muralha circular de rocha negra, alta como penhascos, saindo do flanco da montanha (ficha isengard; ficha gwaihir: 'fumaça de Isengard por baixo'); Orthanc: pedra de faces facetadas com arestas vivas, brilhando 'como molhada'; plataforma estreita de pedra polida entre os quatro chifres (ficha orthanc); Gandalf o Cinzento: velho de barba branca longa, chapéu azul alto e pontudo, capa cinza, cajado (ficha gandalf; o prompt diz só 'grey-cloaked figure'); Escala da águia: muito maior que o passageiro, sem sela ou arreios (ficha gwaihir); Estilo do canal: pintura a óleo romântica do séc. XIX, sem texto, sem moldura |
| I007 | 4 | corrigir | istari, mithlond | Cores dos Istari não descritas: branco (Saruman, com cabelo negro na chegada), castanho-terra (Radagast), azul-mar (os dois Azuis), cinza (Gandalf, o menor, com cajado); Forma de homens idosos (nunca jovens); Chegada por mar, do Oeste, nos Portos Cinzentos: o prompt mostra uma estrada costeira e nenhum navio; Mithlond: braço de mar longo e estreito (firth) com montanhas ao redor, navios cinzentos, paleta cinza-prateada; Os cinco presentes na mesma cena ao mesmo tempo: a ficha istari exige chegadas separadas em momentos diferentes ('different times', 'Saruman came first and he came alone'); Estrada genérica com 'harbour hills' sem firth nem porto élfico pode virar costa qualquer, sem identidade de Mithlond |
| I008 | 7 | corrigir | mirkwood, radagast | estilo do canal não declarado (pintura a óleo romântica do séc. XIX, sem texto, sem moldura, sem sangue); cenário de borda da floresta (Grand'Peur/Mirkwood) não caracterizado; barba longa grisalho-castanha cravada; a ficha prefere barba curta e castanha e evita a barba longa de filme |
| I009 | 7 | corrigir | manwe, taniquetil | Taniquetil como o pico mais alto de uma cordilheira imensa (as Pelóri) à beira do mar, não montanha isolada; Salões de Ilmarin acima da neve eterna, já que o cume aparece de perto; Vento e nuvens como domínio de Manwë (ar em movimento); Majestade serena de rei pacificador explícita (nada de pose colérica); Estilo do canal: pintura a óleo romântica do séc. XIX, sem texto, sem moldura |
| I012 | 7 | corrigir | istari, radagast, yavanna | Radagast sem a associação visível com aves e bichos (ficha radagast: 'birds are especially his friends'); Estilo do canal não declarado (pintura a óleo romântica do séc. XIX, sem texto, sem moldura); Tom de veste de Radagast pouco preciso: 'earthen brown' (castanho-terra); Risco de o gerador pôr as Duas Árvores luminosas no fundo de uma cena de Yavanna; o envio de Aiwendil é na Terceira Era (c. TA 1000), sem as Árvores, com Sol no céu (ficha yavanna, coerência temporal); 'Old wizard' sem negativas abre espaço para o Radagast de filme (chapéu com ninho, sujeira, trenó de coelhos) |
| I013 | 6 | corrigir | radagast, saroumane, valinor | Valinor sem nenhum traço identificável: faltam as Pelóri nevadas, os campos dourados de trigo e o ouro e a prata de Valmar (ficha valinor); Luz coerente com a época: a partida dos Istari (c. TA 1000) é na Era do Sol, com as Duas Árvores já mortas; a luz deve ser solar; 'tall pillars' num 'golden hall' tende a gerar colunata de mármore ou templo grego, proibido na ficha valinor; 'long grey-brown beard' em Radagast: a ficha prefere barba curta e castanha e veta a barba longa de filme como padrão |
| I014 | 7 | corrigir | mirkwood, radagast | estilo do canal ausente (pintura a óleo romântica do séc. XIX) e negativas (sem texto, sem moldura, sem sangue); cenário de borda de floresta pouco definido (a ficha associa Radagast à mata e às margens da Grande Floresta); 'long grey-brown beard': a ficha marca a barba como livre, mas prefere barba curta e castanha e veta a barba longa de filme como traço; a barba longa empurra para a figura do filme; 'wounded songbird' sem a negativa 'sem sangue' pode gerar ferimento visível |
| I015 | 7 | corrigir | radagast | estilo do canal não declarado (pintura a óleo romântica do séc. XIX, sem texto, sem moldura, sem sangue); cenário de borda de floresta (bordas da Grand'Peur) pouco caracterizado; barba longa grisalha-castanha cravada, que puxa para o visual do filme; a ficha prefere barba curta e castanha (livre, mas nunca a barba longa de filme como regra) |
| I017 | 7 | corrigir | aule, nains | Aulë como figura grande e solene de Vala, claramente muito maior que os Anões (a ficha aule proíbe que pareça um anão; 'powerful broad figure' ao lado de figuras atarracadas pode virar um anão); Ligação explícita com o ofício: martelo, bigorna, metal e pedra (ficha aule, Obrigatório); Estilo do canal ausente: pintura a óleo romântica do séc. XIX, sem texto, sem moldura |

## Cena I003 · corrigir (7/10)

Radagast está certo: vestes castanho-terra, aves, borda de floresta, figura pequena e de costas. Manwë de azul com águia e Yavanna de verde com trigo estão corretos, e não há Duas Árvores na cena da Terceira Era, o que é coerente. Faltam o cetro de safira e a serenidade de Manwë, deixando claro que as figuras são luminosas e não feitas de nuvem de tempestade. Também é preciso trocar a barba longa por uma barba curta e castanha e incluir o estilo e as negativas do canal.

**Falta do obrigatório:**
- Manwë: cetro de safira e majestade serena de rei-pacificador (ficha manwe)
- Yavanna: mulher alta, com o verde como cor dominante, ligada a plantas e árvores (só 'green-robed figure' está fraco)
- Estilo do canal: pintura a óleo romântica do séc. XIX, sem texto, sem moldura

**Induz ao proibido / contradiz o livro:**
- 'long grey-brown beard': a ficha radagast prefere barba curta e castanha e diz que a barba longa (de filme) nunca deve ser obrigatória
- 'vast faint presences in the clouds' pode gerar um Manwë de corpo feito de nuvem ou tempestade ameaçadora (proibido na ficha manwe)

Prompt original:
```
Radagast the Brown, an old wizard in earth-brown robes and a brown hood, long grey-brown beard, wooden staff, seen small and from behind or in hooded profile, face not visible, standing at the edge of an ancient forest at dusk with small birds on his staff, looking up at the sky where two vast faint presences appear in the clouds: on the left a blue-robed figure with an eagle, on the right a green-robed figure among golden wheat; no close-up of any face
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the style of Thomas Cole and Albert Bierstadt, dramatic golden dusk light. Radagast the Brown, an old wizard in the shape of an aged man, wearing earthen-brown robes and a brown hood, with a short brown beard and a plain wooden staff where small songbirds perch. He is seen small and from behind, in hooded profile with his face not visible, standing at the edge of a vast ancient forest of huge oaks and beeches with mossy roots and herbs at his feet. He looks up at a wide glowing sky. High among soft luminous clouds appear two vast, faint, translucent majestic figures, serene and benevolent, not stormy or threatening. On the left is a tall regal figure in deep blue robes holding a slender sapphire sceptre, a great eagle soaring beside him, his calm presence ruling the winds. On the right is a tall woman robed in rich green, surrounded by leaves, vines and fields of golden wheat, her gentle presence tied to the growing earth. The sun is setting in the sky, with no glowing trees. No close-up of any face, faces generic and indistinct, no text, no frame, no blood.
```

## Cena I004 · corrigir (7/10)

Acerta o essencial: noite de lua (ficha gwaihir), águia natural marrom/dourada sem traços de grifo, Orthanc negra com quatro pilares fundidos e quatro chifres, Gandalf ainda de cinza. Falta descrever o Isengard de 3018 (vapores coloridos subindo de poços, planície sem verde, muralha de rocha), o acabamento facetado de Orthanc, o chapéu azul e a barba de Gandalf, a escala da águia sem arreios e o estilo de pintura a óleo do canal.

**Falta do obrigatório:**
- Isengard em 3018: plumas de fumaça e vapor saindo de poços, iluminadas por baixo em vermelho, azul ou verde venenoso; nada verde na planície; muralha circular de rocha negra, alta como penhascos, saindo do flanco da montanha (ficha isengard; ficha gwaihir: 'fumaça de Isengard por baixo')
- Orthanc: pedra de faces facetadas com arestas vivas, brilhando 'como molhada'; plataforma estreita de pedra polida entre os quatro chifres (ficha orthanc)
- Gandalf o Cinzento: velho de barba branca longa, chapéu azul alto e pontudo, capa cinza, cajado (ficha gandalf; o prompt diz só 'grey-cloaked figure')
- Escala da águia: muito maior que o passageiro, sem sela ou arreios (ficha gwaihir)
- Estilo do canal: pintura a óleo romântica do séc. XIX, sem texto, sem moldura

**Sem ficha:** Montanhas Nebulosas (extremo sul, ao fundo de Isengard) (fundo)

Prompt original:
```
On a moonlit night, a Great Eagle of the North, a gigantic real eagle with brown and golden plumage, two wings and two taloned legs only (not a griffin) flies away from the summit of Orthanc, a tall tower of gleaming black stone made of four mighty fused piers rising from a rocky ring, with four sharp horn-like pinnacles at the summit (not a smooth prism, not a spiky film tower), carrying a tiny grey-cloaked figure on its back; full moon, silver clouds, the dark ring of Isengard far below; no close-up of any face
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Albert Bierstadt, dramatic moonlight, no text, no frame, no blood. On a night of full moon with silver-edged clouds, a gigantic natural Great Eagle of the North, a real golden eagle in form with brown and golden plumage, exactly two broad wings and two taloned legs (not a griffin, no dragon traits, no glowing or metallic feathers), far larger than its rider, with no saddle, reins or harness, flies away from the summit of Orthanc, carrying on its back a tiny old man seen small and from behind: long grey cloak, tall pointed blue hat with a brim, long white beard blowing in the wind, a wooden staff in hand. Orthanc is a tall tower of hard black stone that gleams as if wet, made of four mighty many-sided piers with sharp, freshly chiselled-looking edges welded into one body, opening near the summit into exactly four sharp spear-point horns around a narrow floor of polished stone (not a smooth cylinder or single prism, not a slender spiky crown of many claws). Far below, the great ring of Isengard: a circular wall of black rock like towering cliffs springing from the dark flank of the southernmost mountains, enclosing a shallow bowl-shaped plain with no green thing in it, dark paved roads and lines of pillars converging on the tower, and plumes of smoke and vapour rising from many shafts, lit from beneath with red, blue and venomous green light. Small distant figures only; no close-up of any face.
```

## Cena I007 · corrigir (4/10)

A ideia de figuras pequenas e isoladas respeita o estilo e sugere a separação, mas cinco viajantes simultâneos na mesma estrada contradizem a ficha istari (chegadas em tempos diferentes, Saruman primeiro e sozinho) e o prompt não descreve cores, idade nem o desembarque por mar. Corrigi para a chegada de Saruman, só, num navio cinzento em Mithlond, com o firth e as montanhas da ficha.

**Falta do obrigatório:**
- Cores dos Istari não descritas: branco (Saruman, com cabelo negro na chegada), castanho-terra (Radagast), azul-mar (os dois Azuis), cinza (Gandalf, o menor, com cajado)
- Forma de homens idosos (nunca jovens)
- Chegada por mar, do Oeste, nos Portos Cinzentos: o prompt mostra uma estrada costeira e nenhum navio
- Mithlond: braço de mar longo e estreito (firth) com montanhas ao redor, navios cinzentos, paleta cinza-prateada

**Induz ao proibido / contradiz o livro:**
- Os cinco presentes na mesma cena ao mesmo tempo: a ficha istari exige chegadas separadas em momentos diferentes ('different times', 'Saruman came first and he came alone')
- Estrada genérica com 'harbour hills' sem firth nem porto élfico pode virar costa qualquer, sem identidade de Mithlond

Prompt original:
```
Five cloaked wanderers on a long misty coastal road at dusk, each walking alone and far apart from the others, tiny silhouettes, grey sea and grey harbour hills in the distance; no close-up of any face
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt: dusk in late autumn at an elven haven at the head of a long, narrow grey firth enclosed by dark mountains on both sides; low quays and plain buildings of grey stone, no marble palaces, no colonnades, no white towers; a single tall grey ship with a pale sail has just moored at a stone quay, having come from the open sea in the far west where a last band of silver light lies on the water. A single small solitary figure stands on the quay, seen from behind and slightly in profile: a man of noble bearing, aged in body yet unbent, with raven-black hair, clad in a long white robe and cloak, alone, with no one else arriving with him. Muted palette of greys, silvers and cold blues, soft mist over the water, melancholy tranquil atmosphere, no display of magic or power. Small distant figure, no close-up of any face, no text, no frame, no blood.
```

## Cena I008 · corrigir (7/10)

Vestes castanho-terra, cajado, animais e aves e o rosto oculto estão de acordo com a ficha radagast. Faltam o estilo e as negativas do canal, e a barba longa deve virar barba curta castanha, que é a preferência da ficha. A clareira ensolarada pode ser mantida se ficar na BORDA da floresta, com a muralha escura, retorcida e coberta de hera de Mirkwood ao fundo, conforme a ficha mirkwood, e não no interior claro da mata, que é proibido na Terceira Era tardia.

**Falta do obrigatório:**
- estilo do canal não declarado (pintura a óleo romântica do séc. XIX, sem texto, sem moldura, sem sangue)
- cenário de borda da floresta (Grand'Peur/Mirkwood) não caracterizado

**Induz ao proibido / contradiz o livro:**
- barba longa grisalho-castanha cravada; a ficha prefere barba curta e castanha e evita a barba longa de filme

Prompt original:
```
Radagast the Brown, an old wizard in earth-brown robes and a brown hood, long grey-brown beard, wooden staff, seen small and from behind or in hooded profile, face not visible, walking through a sunlit forest glade surrounded by deer, foxes, hares and many small birds, golden autumn light; no close-up of any face
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Albert Bierstadt, dramatic natural light. Radagast the Brown, an old wizard in plain earthen-brown robes and a brown hood, short brown beard, simple wooden staff, seen small in the composition, from behind or in hooded profile, face not visible, walking through a sunlit grassy glade at the very edge of a vast ancient forest. Behind him the forest rises like a black and frowning wall: huge gnarled trunks, twisted branches, dark long leaves, ivy trailing along the ground, deep shadow beneath the canopy. Around the wizard there are deer, foxes, hares and many small wild birds, some perched on his staff and shoulders, all calm and unafraid. Golden autumn light falls across the glade, with a warm haze and dust motes in the sunbeams. Dignified, gentle and wise mood, not ragged or comical. No text, no frame, no blood, no sled, no rabbits pulling anything, no bird nest on the head, no close-up of any face, generic features that do not resemble any actor.
```

## Cena I009 · corrigir (7/10)

O prompt acerta o essencial da ficha manwe: veste azul, cetro de safira, águias como mensageiros, nada de raio ou Zeus, figura de costas e distante. Porém 'the highest mountain' é o Taniquetil (perífrase) e a ficha taniquetil exige que ele seja o pico mais alto das Pelóri, à beira do mar, com os salões de Ilmarin no cume. Também faltam o vento e as nuvens do domínio de Manwë e a declaração de estilo do canal.

**Falta do obrigatório:**
- Taniquetil como o pico mais alto de uma cordilheira imensa (as Pelóri) à beira do mar, não montanha isolada
- Salões de Ilmarin acima da neve eterna, já que o cume aparece de perto
- Vento e nuvens como domínio de Manwë (ar em movimento)
- Majestade serena de rei pacificador explícita (nada de pose colérica)
- Estilo do canal: pintura a óleo romântica do séc. XIX, sem texto, sem moldura

Prompt original:
```
Manwë, King of the Valar, a majestic tall figure in sapphire-blue robes holding a sapphire sceptre, eagles around him, seen far away from behind (no lightning bolt, not Zeus), standing on the snowy summit of the highest mountain above the clouds, under a vast sky; no close-up of any face
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Albert Bierstadt, dramatic light. On the uttermost snowy pinnacle of Taniquetil, the highest peak of a colossal chain of white mountains that rises straight from the margin of a vast western sea, far above a sea of clouds, stands Manwë, King of the Valar: a tall, serene, majestic figure seen small and far away from behind, in flowing sapphire-blue robes and a deep blue mantle stirred by a strong high wind, holding a slender sceptre of sapphire that glints with blue light. Calm, peaceful kingly bearing, no crown of gold, no armour, no weapon. Behind him, above the everlasting snow, rise the luminous pale halls of Ilmarin, simple and lofty, not a Greek temple with columns. Great eagles and hawks wheel on the wind around him and fly to and from the halls. Wisps of cloud stream past the summit; far below the snowy ridges of the range run along the coast, the sea glimmering beneath; vast open sky with soft radiant light. No lightning bolt, no thunder, no Zeus or Jupiter pose, no stormy or angry sky-figure; no close-up of any face, no recognizable actor likeness; no text, no frame, no blood.
```

## Cena I012 · corrigir (7/10)

Yavanna alta, de verde e ligada a trigo e árvores está correta (ficha yavanna), e Radagast como servo dela de marrom é fiel ao UT ('Curumo was obliged to take Aiwendil to please Yavanna'). Faltam aves junto a Radagast, a cor 'earthen brown', o estilo do canal e negativas contra as Duas Árvores (já mortas na Terceira Era) e contra os elementos de filme de Radagast. Pela minha memória do livro, Aiwendil ainda era um Maia em Valinor; a forma de velho mago aqui é uma antecipação visual aceitável.

**Falta do obrigatório:**
- Radagast sem a associação visível com aves e bichos (ficha radagast: 'birds are especially his friends')
- Estilo do canal não declarado (pintura a óleo romântica do séc. XIX, sem texto, sem moldura)
- Tom de veste de Radagast pouco preciso: 'earthen brown' (castanho-terra)

**Induz ao proibido / contradiz o livro:**
- Risco de o gerador pôr as Duas Árvores luminosas no fundo de uma cena de Yavanna; o envio de Aiwendil é na Terceira Era (c. TA 1000), sem as Árvores, com Sol no céu (ficha yavanna, coerência temporal)
- 'Old wizard' sem negativas abre espaço para o Radagast de filme (chapéu com ninho, sujeira, trenó de coelhos)

Prompt original:
```
Yavanna, Queen of the Earth, a tall figure robed in green, seen far away from behind among plants (no crown of flowers like a fairy), standing in a golden field of wheat at the edge of tall trees; far before her a small brown-robed old wizard bows his head; no close-up of any face
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Albert Bierstadt, dramatic warm golden light. Yavanna, Queen of the Earth, a tall woman robed in flowing deep green, seen far away from behind, standing waist-deep in a vast golden field of ripe wheat at the edge of towering ancient trees with moss on their trunks and roots; vines and wild grasses around her feet, her green robe the dominant color of the scene; a simple plain head or a modest circlet of wheat ears, no fairy flower crown. Far before her, small in the middle distance, a humble old wizard in earthen-brown robes bows his head toward her, holding a plain wooden staff, a short brown beard, small birds perched on his shoulder and fluttering around him, a hare and a deer at the edge of the field. A single sun in a clear high sky; no glowing silver or golden trees, no two luminous trees. All figures small, from behind or in lowered profile, no close-up of any face, no recognizable actor features. No sled, no rabbits pulling anything, no bird nest in hat, no dirt or droppings on the wizard, no hammer or forge, no white Greek goddess robes, no cornucopia. No text, no frame, no blood.
```

## Cena I013 · corrigir (6/10)

Acerta Saruman todo de branco e com cabelo negro antes da chegada ('raven hair', UT, ficha saroumane), Radagast em castanho-terra seguindo-o (Curumo obrigado a levar Aiwendil para agradar a Yavanna, UT) e os rostos ocultos. Erra ao deixar Valinor genérica, com pilares que puxam para templo grego, e ao dar a Radagast uma barba longa. Também falta fixar a luz solar da época (pela memória do UT, o conselho dos Valar ocorre na Era do Sol).

**Falta do obrigatório:**
- Valinor sem nenhum traço identificável: faltam as Pelóri nevadas, os campos dourados de trigo e o ouro e a prata de Valmar (ficha valinor)
- Luz coerente com a época: a partida dos Istari (c. TA 1000) é na Era do Sol, com as Duas Árvores já mortas; a luz deve ser solar

**Induz ao proibido / contradiz o livro:**
- 'tall pillars' num 'golden hall' tende a gerar colunata de mármore ou templo grego, proibido na ficha valinor
- 'long grey-brown beard' em Radagast: a ficha prefere barba curta e castanha e veta a barba longa de filme como padrão

Prompt original:
```
In a luminous golden hall of Valinor, Saruman, a tall old wizard in white robes with long dark hair and beard, seen from behind or far away, face not visible walks ahead with a cold stiff posture while, a few steps behind, Radagast the Brown, an old wizard in earth-brown robes and a brown hood, long grey-brown beard, wooden staff, seen small and from behind or in hooded profile, face not visible follows him; both seen from behind, tall pillars and soft golden light; no close-up of any face
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Albert Bierstadt. In a high open hall of Valinor, built of pale gold and silver with slender carved arches and no marble columns, two figures walk away from the viewer toward a wide sunlit opening. Ahead strides Saruman: a tall, noble figure in plain pure white robes, with long raven-black hair falling over his shoulders, a wooden staff in hand, and a cold, stiff, proud posture. He is seen from behind and small in the frame, his face not visible. A few steps behind him follows Radagast: an old wizard in earthen-brown robes with a brown hood and a short brown beard, carrying a plain wooden staff, seen small, from behind or in hooded profile, his face not visible. A small common songbird flutters near his shoulder. Through the opening stretches a fertile plain of golden wheat fields and gardens, with distant silver domes gleaming. Far behind rises the immense wall of sheer mountains crowned with white ice and snow. Warm natural sunlight streams in with soft golden haze and dramatic light, under a clear daytime sky. No glowing trees, no Greek temple, no colonnade, no close-up of any face, no text, no frame, no blood.
```

## Cena I014 · corrigir (7/10)

Acerta no essencial da ficha radagast: vestes castanho-terra, mago velho, amizade com as aves ('birds are especially his friends'), rosto oculto e nenhum elemento de filme (trenó, ninho no chapéu, ouriço). Falta o estilo do canal com suas negativas, e a barba longa deve virar barba curta castanha, como a ficha prefere. Também convém situar a cena numa borda de mata antiga, sem a escuridão de Mirkwood, que não é nomeada aqui.

**Falta do obrigatório:**
- estilo do canal ausente (pintura a óleo romântica do séc. XIX) e negativas (sem texto, sem moldura, sem sangue)
- cenário de borda de floresta pouco definido (a ficha associa Radagast à mata e às margens da Grande Floresta)

**Induz ao proibido / contradiz o livro:**
- 'long grey-brown beard': a ficha marca a barba como livre, mas prefere barba curta e castanha e veta a barba longa de filme como traço; a barba longa empurra para a figura do filme
- 'wounded songbird' sem a negativa 'sem sangue' pode gerar ferimento visível

Prompt original:
```
Radagast the Brown, an old wizard in earth-brown robes and a brown hood, long grey-brown beard, wooden staff, seen small and from behind or in hooded profile, face not visible, kneeling in green moss among young saplings, gently holding a small wounded songbird in his cupped hands, seen from behind over his shoulder; no close-up of any face
```
Prompt corrigido sugerido:
```
19th-century romantic oil painting in the manner of Thomas Cole and Albert Bierstadt, warm dappled light: Radagast the Brown, an old wizard in long earthen-brown woollen robes and a brown hood, short brown beard, plain wooden staff laid on the ground beside him, seen small and from behind over his shoulder, face not visible, kneeling in soft green moss among young saplings at the sunlit edge of an old oak and beech wood, golden shafts of light falling through the leaves, gently cupping a small brown songbird in his hands as it recovers, other small birds perched on nearby branches watching calmly; no close-up of any face, no blood, no text, no frame, no sled, no rabbits, no hedgehog, no bird nest on his head
```

## Cena I015 · corrigir (7/10)

Acerta o essencial da ficha radagast: vestes castanho-terra, aves e bichos, figura pequena de costas, nada de trenó, coelhos ou ninho no chapéu. Porém crava 'long grey-brown beard' (a ficha recomenda barba curta castanha e evitar a barba longa de filme), não situa a mata como borda de uma grande floresta antiga (Rhosgobel, perto da Grand'Peur) e omite o estilo e as negativas do canal. Caminhar a pé é aceitável aqui, pois não se trata da viagem a cavalo de 3018.

**Falta do obrigatório:**
- estilo do canal não declarado (pintura a óleo romântica do séc. XIX, sem texto, sem moldura, sem sangue)
- cenário de borda de floresta (bordas da Grand'Peur) pouco caracterizado

**Induz ao proibido / contradiz o livro:**
- barba longa grisalha-castanha cravada, que puxa para o visual do filme; a ficha prefere barba curta e castanha (livre, mas nunca a barba longa de filme como regra)

Prompt original:
```
Radagast the Brown, an old wizard in earth-brown robes and a brown hood, long grey-brown beard, wooden staff, seen small and from behind or in hooded profile, face not visible, walking deep into an ancient green forest, birds flying ahead of him and a deer watching from the ferns, shafts of sunlight; no close-up of any face
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Albert Bierstadt: Radagast the Brown, an old wizard in plain earthen-brown robes and a brown hood, short brown beard, simple wooden staff, dignified and calm, not ragged or comical, seen small and from behind or in hooded profile, face not visible, walking from open meadow into the edge of a vast ancient forest of huge oaks and beeches, the deeper woods dark and dense behind, ferns and wild herbs at his feet, small songbirds flying ahead of him and perching near his shoulder, a deer watching from the ferns, golden shafts of sunlight through the canopy, warm dramatic light; no sled, no rabbits, no bird nest on the head, no close-up of any face, no text, no frame, no blood
```

## Cena I017 · corrigir (7/10)

A cena está fiel ao Silmarillion cap. 2 e às fichas aule e nains: salão sob as montanhas, na escuridão da Terra-média, Sete Pais baixos, robustos, barbudos e ainda inertes, Aulë de costas e de avental. Porém o nome 'Aulë the Smith' não diz nada ao gerador, e a figura precisa ser descrita como um Vala imponente, bem maior que os Anões, com martelo e bigorna. Além disso, faltam o estilo e as negativas do canal. O clima de luz apenas da forja, sem sol, respeita o 'in the darkness of Middle-earth'.

**Falta do obrigatório:**
- Aulë como figura grande e solene de Vala, claramente muito maior que os Anões (a ficha aule proíbe que pareça um anão; 'powerful broad figure' ao lado de figuras atarracadas pode virar um anão)
- Ligação explícita com o ofício: martelo, bigorna, metal e pedra (ficha aule, Obrigatório)
- Estilo do canal ausente: pintura a óleo romântica do séc. XIX, sem texto, sem moldura

Prompt original:
```
Aulë the Smith, a powerful broad figure in a dark leather apron seen from behind, working in a vast hall under the mountains lit by a forge, before him seven stocky bearded stone-like figures lying asleep on stone slabs; no close-up of any face
```
Prompt corrigido sugerido:
```
19th-century romantic oil painting in the manner of Thomas Cole and Albert Bierstadt, dramatic chiaroscuro: a vast primeval hall carved deep beneath the mountains, rough-hewn grey stone pillars and vaulted rock ceiling vanishing into darkness, no daylight at all, lit only by the deep orange glow of a great forge and scattered embers. In the foreground, seen from behind, a towering, solemn, majestic figure far taller than a man, broad-shouldered like a master craftsman, sleeves rolled up, wearing a dark leather apron, no helmet and no armour, a great smith's hammer resting in one hand beside a massive iron anvil, with tongs, ingots of iron and copper and blocks of worked stone around. Before him, small in comparison, seven short, stocky, broad, long-bearded dwarf figures lie motionless as if asleep on carved stone slabs, their forms still half stone-like and newly shaped, plain earthy garments, no pointed hats. Quiet, reverent, melancholic atmosphere of secret creation. Small figures only, no close-up of any face, faces not visible, no text, no frame, no blood.
```
