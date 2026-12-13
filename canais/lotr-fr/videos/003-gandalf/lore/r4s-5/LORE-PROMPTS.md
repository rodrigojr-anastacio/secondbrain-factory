# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-sonnet-5-5` (API) · custo US$ 0.177 · 12/12/2026 21:40 · `tools/lore_check.py prompts`
- Resultado: passa 1 · corrigir 5 · bloqueio 1
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Meneltarma
- Fichas recomendadas (entidade só de fundo, não bloqueia): Ilúvatar (luz vinda de além das estrelas), Meneltarma, Rómenna, Umbar

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I070 | 8 | passa | ar-pharazon, morgoth, numenor, sauron | — |
| I071 | 6 | corrigir | ar-pharazon, numenor, sauron | Ar-Pharazôn: a ficha pede insígnias de ouro e majestade, o que está descrito, mas a ilha de Númenor aparece só como contorno de estrela sem cidades de pedra com torres nem portos visíveis; Númenor: o Meneltarma precisa ser descrito como montanha alta e íngreme com cume aberto, sem construção; Sauron: a nobreza está descrita, mas é preciso deixar claro que ele vai de bom grado na aparência, sem correntes; Nuvem em forma de águia sobre Númenor: no livro a nuvem-águia aparece só na frota que ruma a Aman, depois que Sauron já corrompeu o rei, e não nesta cena do refém; é anacronismo; Ar-Pharazôn de pé no convés com Sauron atrás e Númenor no horizonte: o texto diz que ele leva Sauron a Númenor, então o navio deve voltar a leste para a ilha, e não navegar rumo ao oeste; 'walking as one constrained' pode ser lido como prisioneiro conduzido à força; a ficha pede que ele assinta (Akallabêth: 'assented as one constrained, yet in his secret thought received it gladly') |
| I072 | 6 | corrigir | numenor, sauron | Númenor: a montanha central deve ser descrita como o Meneltarma, alta, íngreme, isolada, com o cume aberto, plano e sem nenhuma construção; Númenor: cidade portuária de pedra com torres e grandes navios, descrita de forma concreta (o prompt só diz 'a few distant towers'); Frota real de Ar-Pharazôn com mastros como floresta e bandeiras douradas e negras (a ficha cita isso para a frota final; aqui é opcional, mas ajuda a identificar); 'White-walled harbour city' pode derivar para cidade mediterrânea real (Veneza, Mont-Saint-Michel) ou Atlântida clássica; é preciso ancorar em pedra, torres e grandes navios; 'Lone tall steep mountain' sem dizer que o cume é aberto e sem templo pode gerar um templo grego/romano no topo; 'Calm water ... green coast' sugere uma cena de Sauron sozinho no cais, de modo que ele parece livre. O livro diz que ele veio como cativo/refém humilhado a Ar-Pharazôn; a cena precisa de seu status e contexto (chegada humilde, sem batalha) |
| I077 | 7 | corrigir | manwe, taniquetil, valar | Olhos de fogo azul de Manwë (a figura está de costas, então basta uma pista sutil ou um brilho azulado); Montanha identificada como Taniquetil: cordilheira enorme (Pelóri) à beira do mar, pico branco de neve eterna; Salões de Ilmarin acima da neve, se o cume aparecer de perto; Águias descritas como mensageiras (grandes aves de asas fortes, em voo ao redor do cume); Vento e nuvens abaixo do cume; 'King of the Valar' e 'majestic tall figure' sem descrição de serenidade podem puxar o arquétipo de Zeus; é preciso afirmar a postura serena e pacífica; 'highest mountain' genérica: sem a ficha de Taniquetil descrita, vira um pico isolado ou o Olimpo; Cena 'alone' contradiz parcialmente as águias ao redor; o texto pede águias, então 'alone' deve valer só para os outros Valar, que depõem o governo, sem ninguém ao lado dele; A narração diz que os Valar depõem o governo, mas o prompt só mostra Manwë, o que está certo; o prompt não deve mostrar os outros Valar em armas nem em trono |
| I079 | 6 | bloqueio | numenor, taniquetil, valar | Contorno de estrela de cinco pontas da ilha, não visível ou sugerido no prompt; Abismo aberto no mar que engole a frota (grandes navios de velas douradas e negras), citado na narração mas ausente do prompt; Cidades de pedra com torres e tumbas dos Reis ao pé da montanha, também citadas na narração; Montanha descrita como alta, íngreme e isolada, mas sem cume aberto de santuário (pedra nua) com ênfase visual suficiente; 'a lone tall steep mountain ... at the centre of an island' vista 'from far away' sem outras referências pode virar ilha redonda genérica ou Atlântida clássica; Taniquetil e valar foram detectados pelo nome, mas a cena não os mostra: Taniquetil não aparece e os Valar só são citados no contexto (Ilúvatar muda a forma do mundo). Ilúvatar nunca deve ser figurado, e o prompt não o figura (correto) |
| I081 | 6 | corrigir | barad-dur, derniere-alliance, elfes, orodruin, sauron | Hoste de elfos e homens com armaduras e estandartes descrita visualmente (elfos altos e esguios, sem barba, pequenos na cena); Barad-dûr e o hoste estão fora de lugar: o prompt põe a torre 'além da planície' e a hoste 'abaixo', mas a ficha pede a hoste diante da torre negra; Orodruin: falta o fogo fraco 'smouldering' e a estrada em espiral ou a porta escura do Sammath Naur na encosta; Isildur como Dúnadan alto com o fragmento do punho de Narsil (aqui só 'hilt-shard of a broken sword' sem lâmina quebrada visível); Geografia incoerente com o livro: Barad-dûr fica longe, num contraforte ao norte, e o prompt a mostra imediatamente 'além da planície' como se fosse visível na mesma vista, com a hoste 'abaixo' na planície, o que sugere hoste junto ao Orodruin; Narração da cena diz que Isildur corta o Anel da mão de Sauron, mas a cena mostra Isildur em pé já com o Anel, o que é aceitável, porém nada indica que Sauron caiu; sem a sombra/ausência de Sauron a cena fica ambígua; Risco de 'colossal black fortress' sem torre única fina: o prompt está correto, mas 'wrapped in shadow' sem descrever o Olho pode induzir o Olho do filme se o gerador improvisar, então convém proibi-lo explicitamente |
| I084 | 5 | corrigir | cirdan, istari, mithlond, valar | Cores distintivas dos cinco (branco, castanho-terra, dois azul-mar, cinza), com o cinzento como o menor e mais velho, com cajado; Chegada em momentos diferentes e Saruman sozinho e primeiro (a cena mostra os cinco ao mesmo tempo); Destino: costa ocidental com os Portos Cinzentos (Mithlond) e Círdan, que viu os desembarques; o mar aberto sem terra é proibido; Forma de homens idosos, com corpos reais; Cinco navios cinzentos navegando juntos no mesmo quadro contradiz 'landings', 'different times' e 'came alone'; Todos os viajantes iguais e sem cor própria, sem distinguir Saruman de cabelo negro, Radagast, os Azuis e Gandalf; Mar aberto sem terra à vista é proibido para a chegada aos Portos; Navios todos cinzentos e viajantes de cor indistinta sugerem uniformidade, não as vestes branca, marrom, azul-mar e cinza |

## Cena I070 · passa (8/10)

O prompt segue as fichas de Ar-Pharazôn e Sauron: Sauron sozinho, desarmado, nobre, encapuzado e sem rosto, humilhando-se sem batalha; Ar-Pharazôn dourado diante do pavilhão e do trono no alto do morro, com tendas azuis, douradas e brancas como um campo de flores. Não há duelo, correntes nem armadura de espinhos. Umbar, o local da cena segundo o Akallabêth, não tem ficha, mas aparece só como cenário não nomeado (central=false). Morgoth veio da detecção por nome, mas não aparece na cena.

**Sem ficha:** Umbar (fundo)

## Cena I071 · corrigir (6/10)

A ficha de Ar-Pharazôn e a de Sauron pedem rei dourado majestoso e Sauron nobre, encapuzado, sem rosto e sem armadura de espinhos, e o prompt cumpre isso. Os erros são a nuvem-águia, que pertence ao episódio da frota contra Aman, e o rumo ao oeste, quando o refém é levado de Umbar para Númenor. Faltam ainda o Meneltarma com cume aberto e as cidades de pedra com torres de Númenor.

**Falta do obrigatório:**
- Ar-Pharazôn: a ficha pede insígnias de ouro e majestade, o que está descrito, mas a ilha de Númenor aparece só como contorno de estrela sem cidades de pedra com torres nem portos visíveis
- Númenor: o Meneltarma precisa ser descrito como montanha alta e íngreme com cume aberto, sem construção
- Sauron: a nobreza está descrita, mas é preciso deixar claro que ele vai de bom grado na aparência, sem correntes

**Induz ao proibido / contradiz o livro:**
- Nuvem em forma de águia sobre Númenor: no livro a nuvem-águia aparece só na frota que ruma a Aman, depois que Sauron já corrompeu o rei, e não nesta cena do refém; é anacronismo
- Ar-Pharazôn de pé no convés com Sauron atrás e Númenor no horizonte: o texto diz que ele leva Sauron a Númenor, então o navio deve voltar a leste para a ilha, e não navegar rumo ao oeste
- 'walking as one constrained' pode ser lido como prisioneiro conduzido à força; a ficha pede que ele assinta (Akallabêth: 'assented as one constrained, yet in his secret thought received it gladly')

Prompt original:
```
Romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness. Foreground: Ar-Pharazôn the Golden, a tall human king of great stature and majesty in rich robes with gold insignia and a golden crown, standing on the deck of a great Númenórean ship with golden and black banners, flanked by guards in shining mail. Behind him, a figure of Sauron, tall and noble in dark robes with the hood up, no face visible, seen small and far away, not a monster and without spiked armour, walking as one constrained. Ship sailing across a grey-green sea toward the west, the island of Númenor visible on the horizon as a star-shaped outline, with a tall isolated mountain at its centre, under a cloud shaped like an eagle. No close-up of any face.
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness. Foreground: Ar-Pharazôn the Golden, a tall human king of great stature and majesty in rich robes with gold insignia and a golden crown, seen small from behind or in distant profile, standing on the deck of a great Númenórean ship with golden and black banners, flanked by guards in shining mail without horns. A little behind him, Sauron, a tall noble figure in dark robes with the hood up, no face visible, seen small and far away, not a monster and without spiked armour, no chains, walking calmly and obediently beside the guards as one who yields, with a hidden stillness. The ship sails across a grey-green sea toward the east, returning home; on the horizon rises the island of Númenor, a five-pointed star-shaped landmass with a single tall, steep, isolated mountain at its centre with an open bare summit and no temple or building on top, and white stone harbour towns with slender towers along the coast. Calm clear evening sky, soft golden light on the sails, no eagle-shaped cloud. No close-up of any face.
```

## Cena I072 · corrigir (6/10)

Sauron está certo (figura nobre, encapuzada, de costas, pequena, sem rosto, sem armadura), em linha com a ficha. Já Númenor está vaga: falta descrever o Meneltarma com o cume aberto e sem templo, e as cidades de pedra com torres e grandes navios. Também convém situar Sauron como alguém que fingiu se render (Akallabêth), e não como visitante livre.

**Falta do obrigatório:**
- Númenor: a montanha central deve ser descrita como o Meneltarma, alta, íngreme, isolada, com o cume aberto, plano e sem nenhuma construção
- Númenor: cidade portuária de pedra com torres e grandes navios, descrita de forma concreta (o prompt só diz 'a few distant towers')
- Frota real de Ar-Pharazôn com mastros como floresta e bandeiras douradas e negras (a ficha cita isso para a frota final; aqui é opcional, mas ajuda a identificar)

**Induz ao proibido / contradiz o livro:**
- 'White-walled harbour city' pode derivar para cidade mediterrânea real (Veneza, Mont-Saint-Michel) ou Atlântida clássica; é preciso ancorar em pedra, torres e grandes navios
- 'Lone tall steep mountain' sem dizer que o cume é aberto e sem templo pode gerar um templo grego/romano no topo
- 'Calm water ... green coast' sugere uma cena de Sauron sozinho no cais, de modo que ele parece livre. O livro diz que ele veio como cativo/refém humilhado a Ar-Pharazôn; a cena precisa de seu status e contexto (chegada humilde, sem batalha)

**Sem ficha:** Meneltarma (fundo), Rómenna (fundo)

Prompt original:
```
Sauron in the Second Age, a tall figure of noble and fair bearing in dark flowing robes with the hood raised, no face visible, seen small and far away and not monstrous, not armoured, standing on a stone quay of a white-walled harbour city of Númenor at dusk, seen from behind, looking across calm water toward the green coast of Númenor with a lone tall steep mountain rising on the horizon; a few distant towers and a royal fleet at anchor, soft golden light of sunset; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Sauron in the Second Age, a tall figure of noble and fair bearing in dark flowing robes with the hood raised, no face visible, seen small and far away from behind, not monstrous, not armoured, standing with bowed, humble posture on a stone quay of a Númenórean harbour city at dusk, a few Númenórean guards in dark cloaks standing at a respectful distance behind him; before him calm water and the green coast of the star-shaped island of Númenor, with a lone, very tall, steep-sided mountain rising isolated in the centre of the island on the horizon, its summit bare, flat and open, with no temple, no columns and no building of any kind on top; the harbour city built of pale grey stone with tall slender towers and quays, a great royal fleet at anchor with tall masts like a forest and golden and black banners and heavy sails furled, soft golden light of sunset; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness, no Greek or Roman temple, no real-world city
```

## Cena I077 · corrigir (7/10)

O prompt acerta no azul, no cetro de safira, nas águias, na ausência de raio, na luz de Ilúvatar sem figura e na ausência de rostos (fichas manwe e valar). Falta ancorar o cenário como Taniquetil (cordilheira à beira-mar, neve eterna, Ilmarin) e dar serenidade pacífica ao gesto; o 'highest mountain' genérico arrisca virar um Olimpo ou um cume qualquer.

**Falta do obrigatório:**
- Olhos de fogo azul de Manwë (a figura está de costas, então basta uma pista sutil ou um brilho azulado)
- Montanha identificada como Taniquetil: cordilheira enorme (Pelóri) à beira do mar, pico branco de neve eterna
- Salões de Ilmarin acima da neve, se o cume aparecer de perto
- Águias descritas como mensageiras (grandes aves de asas fortes, em voo ao redor do cume)
- Vento e nuvens abaixo do cume

**Induz ao proibido / contradiz o livro:**
- 'King of the Valar' e 'majestic tall figure' sem descrição de serenidade podem puxar o arquétipo de Zeus; é preciso afirmar a postura serena e pacífica
- 'highest mountain' genérica: sem a ficha de Taniquetil descrita, vira um pico isolado ou o Olimpo
- Cena 'alone' contradiz parcialmente as águias ao redor; o texto pede águias, então 'alone' deve valer só para os outros Valar, que depõem o governo, sem ninguém ao lado dele
- A narração diz que os Valar depõem o governo, mas o prompt só mostra Manwë, o que está certo; o prompt não deve mostrar os outros Valar em armas nem em trono

**Sem ficha:** Ilúvatar (luz vinda de além das estrelas) (fundo)

Prompt original:
```
Manwë, King of the Valar, a majestic tall figure in sapphire-blue robes holding a sapphire sceptre, eagles around him, seen far away from behind (no lightning bolt, not Zeus), standing alone on the snowy summit of the highest mountain above the clouds, lifting his hands toward a single shaft of pure white light coming down from beyond the stars (no figure in the light); no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Manwë, Lord of the Breath of Arda, a tall serene king seen small and far away from behind, wearing long flowing sapphire-blue robes and holding a sceptre of sapphire, standing alone on the snowy summit of Taniquetil, the highest peak of a vast range of white mountains (the Pelóri) rising at the edge of the sea, high above the clouds in everlasting snow; a few great eagles and hawks wheel in the thin wind around the pinnacle as his messengers; far below, the sea and drifting clouds lit by cold starlight; behind him, only a hint of pale airy halls of white stone above the snow; he lifts his open hands in a calm, peaceful gesture of petition toward a single shaft of pure white light descending from beyond the stars (no figure in the light, no god shape); no lightning bolt, no thunder, no Greek temple, not Zeus, no armour, no helmet, no sword, no golden crown, no stormy or wrathful sky; no close-up of any face; romantic 19th-century oil painting in the manner of Bierstadt and Thomas Cole, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I079 · bloqueio (6/10)

A ficha numenor pede a onda 'green and cold and plumed with foam' subindo o Meneltarma, que o prompt traz, e o cume aberto sem edifício também está certo. Faltam o abismo no mar engolindo a frota de velas douradas e negras e as torres e tumbas ao pé da montanha, de que a narração fala. A ficha taniquetil e a ficha valar não se aplicam à cena. Meneltarma não tem ficha própria no índice, mas está descrita dentro da ficha numenor, então listei em sem_ficha com central=true sem bloquear, pois o essencial visível está coberto pela ficha de Númenor.

**Falta do obrigatório:**
- Contorno de estrela de cinco pontas da ilha, não visível ou sugerido no prompt
- Abismo aberto no mar que engole a frota (grandes navios de velas douradas e negras), citado na narração mas ausente do prompt
- Cidades de pedra com torres e tumbas dos Reis ao pé da montanha, também citadas na narração
- Montanha descrita como alta, íngreme e isolada, mas sem cume aberto de santuário (pedra nua) com ênfase visual suficiente

**Induz ao proibido / contradiz o livro:**
- 'a lone tall steep mountain ... at the centre of an island' vista 'from far away' sem outras referências pode virar ilha redonda genérica ou Atlântida clássica
- Taniquetil e valar foram detectados pelo nome, mas a cena não os mostra: Taniquetil não aparece e os Valar só são citados no contexto (Ilúvatar muda a forma do mundo). Ilúvatar nunca deve ser figurado, e o prompt não o figura (correto)

**Sem ficha:** Meneltarma

Prompt original:
```
The Meneltarma, a lone tall steep mountain with a bare open summit and no building, at the centre of an island, as a huge wave, green and cold and plumed with foam, climbs its slopes under a dark storm sky, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, seen from a great distance and from a low sea-level viewpoint: the island of Númenor sinking under a dark, churning storm sky. At the centre rises the Meneltarma, a single tall, steep, isolated mountain of bare grey rock with a flat, open, bare summit and absolutely no building, temple, columns or roof on top. A huge wave, green and cold and plumed with white foam, climbs the mountain's slopes, swallowing the green island, its stone cities with slender towers and the pale tombs of the Kings at the mountain's foot. In the foreground sea a vast whirlpool-like chasm has opened, and a great fleet of tall ships with golden and black sails and masts like a forest is being dragged down into it, tiny and far away. Heavy dark clouds, a faint eagle-shaped cloud with spread wings in the sky. Tiny distant figures only, no faces, no drowned bodies in focus. No Greek or Roman temple, no concentric rings of Atlantis, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I081 · corrigir (6/10)

O prompt acerta no Orodruin (cone cinza largo com fumaça), no Anel liso, no fragmento do punho e na torre com pináculos cruéis e coroa de ferro, tudo conforme as fichas. Falta descrever o hoste de elfos e homens (ficha derniere-alliance), situar o Orodruin como a ficha pede (fogo adormecido, estrada) e vetar o Olho entre chifres e a armadura de espinhos do filme.

**Falta do obrigatório:**
- Hoste de elfos e homens com armaduras e estandartes descrita visualmente (elfos altos e esguios, sem barba, pequenos na cena)
- Barad-dûr e o hoste estão fora de lugar: o prompt põe a torre 'além da planície' e a hoste 'abaixo', mas a ficha pede a hoste diante da torre negra
- Orodruin: falta o fogo fraco 'smouldering' e a estrada em espiral ou a porta escura do Sammath Naur na encosta
- Isildur como Dúnadan alto com o fragmento do punho de Narsil (aqui só 'hilt-shard of a broken sword' sem lâmina quebrada visível)

**Induz ao proibido / contradiz o livro:**
- Geografia incoerente com o livro: Barad-dûr fica longe, num contraforte ao norte, e o prompt a mostra imediatamente 'além da planície' como se fosse visível na mesma vista, com a hoste 'abaixo' na planície, o que sugere hoste junto ao Orodruin
- Narração da cena diz que Isildur corta o Anel da mão de Sauron, mas a cena mostra Isildur em pé já com o Anel, o que é aceitável, porém nada indica que Sauron caiu; sem a sombra/ausência de Sauron a cena fica ambígua
- Risco de 'colossal black fortress' sem torre única fina: o prompt está correto, mas 'wrapped in shadow' sem descrever o Olho pode induzir o Olho do filme se o gerador improvisar, então convém proibi-lo explicitamente

Prompt original:
```
Isildur, a tall man in dark armour seen from behind on a slope of Orodruin, the fire-mountain, its tall broad ash-grey cone rising over a grey plain of ashes, its summit wrapped in smoke and cloud; in his right hand the hilt-shard of a broken sword, in his left a small plain gold ring with no markings or stones; far beyond across the grey ash-plain, a colossal black fortress of many towers and cruel pinnacles crowned by an iron crown on its tallest tower, wrapped in shadow and clouds; on the plain below, a distant host of Elves and Men with banners; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Isildur, a tall Dúnadan man in dark armour seen from behind, standing on a lower ashen slope of Orodruin, the fire-mountain: a tall broad ash-grey cone rising from a vast grey plain of ashes, its summit swathed in smoke and cloud, its fires dimmed and smouldering, a faint red glow in cracks on its flanks, a winding road climbing the cone toward a dark door high on its side; in his right hand he holds the jagged hilt-shard of a broken sword with only a short stump of blade, in his left hand a small plain smooth gold ring with no markings or stones, glinting; far away across the grey ash-plain to the north, a colossal black fortress of many towers and cruel pinnacles, crowned by an iron crown on its tallest tower, wrapped in heavy shadow and dark clouds, no giant eye perched on it and no horned frame; in the middle distance on the plain, a small host of tall slender beardless Elves and Men in bright armour with many banners, tiny and far from the viewer, no battle, no duel; no close-up of any face, faces generic and turned away; romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, dramatic light, no text, no letters, no frame, no blood, no severed hand, no film or actor likeness
```

## Cena I084 · corrigir (5/10)

A ficha dos Istari exige chegadas separadas, com Saruman primeiro e sozinho, e as cores das vestes. O prompt junta os cinco no mesmo mar e na mesma hora, sem cores e sem costa. A narração diz 'chegam separados', então o quadro deve mostrar uma única chegada, a de Saruman, e sugerir as demais pela ideia de solidão. Mithlond tem ficha e dá a costa de destino, e Círdan é testemunha (não é central).

**Falta do obrigatório:**
- Cores distintivas dos cinco (branco, castanho-terra, dois azul-mar, cinza), com o cinzento como o menor e mais velho, com cajado
- Chegada em momentos diferentes e Saruman sozinho e primeiro (a cena mostra os cinco ao mesmo tempo)
- Destino: costa ocidental com os Portos Cinzentos (Mithlond) e Círdan, que viu os desembarques; o mar aberto sem terra é proibido
- Forma de homens idosos, com corpos reais

**Induz ao proibido / contradiz o livro:**
- Cinco navios cinzentos navegando juntos no mesmo quadro contradiz 'landings', 'different times' e 'came alone'
- Todos os viajantes iguais e sem cor própria, sem distinguir Saruman de cabelo negro, Radagast, os Azuis e Gandalf
- Mar aberto sem terra à vista é proibido para a chegada aos Portos
- Navios todos cinzentos e viajantes de cor indistinta sugerem uniformidade, não as vestes branca, marrom, azul-mar e cinza

Prompt original:
```
The five wizards coming from the West: five small grey ships sailing east across a wide calm sea at dawn, far apart from one another at different distances, each alone, each with one small cloaked old traveller; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A lone small grey elven ship gliding up the long narrow grey firth of the Gulf of Lhûn toward the Grey Havens at dawn, low blue-grey hills on both shores, a modest elven harbour of low grey stone houses and quays far ahead, pale silver and grey palette, calm water and soft misty light; on the deck a single small old man seen from behind, in a white robe with black raven hair, standing alone, no other ships and no other travellers in the scene; a tall grey-bearded elf stands far off on the quay watching, tiny; the sea behind stretches empty to the west where the only other trace is a faint line of light on the horizon; romantic 19th-century oil painting, no close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness, no lightning or crowns or displays of power
```
