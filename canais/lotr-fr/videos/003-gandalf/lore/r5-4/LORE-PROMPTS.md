# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.017 · 12/12/2026 21:44 · `tools/lore_check.py prompts`
- Resultado: passa 2 · corrigir 6 · bloqueio 1
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Armenelos
- Fichas recomendadas (entidade só de fundo, não bloqueia): Ilúvatar (luz vinda de além das estrelas), Meneltarma, guardas de armadura reluzente

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I049 | 7 | corrigir | earendil, guerre-colere, silmarils, valar | Vingilot com remos dourados e velas prateadas visíveis como lua; o prompt diz 'golden oars' e 'sails like the silver moon', então está coberto, mas falta a ideia de navio que parte rumo ao Oeste com as aves do céu ao redor; Eärendil com o Silmaril preso à testa visível, brilhando branco-dourado como estrela (presente no prompt, mas sem indicar que é luz própria); A narração trata da Guerra da Cólera: a hoste dos Valar sob estandartes brancos (Vanyar e Noldor) não aparece no prompt; 'sailing a dark western sea' pode ser lido como navio escuro; a ficha pede navio branco e luminoso; 'the Silmaril ... shining with white-gold light like a star' está correto, mas 'like a star' sozinho não diz que é luz própria; manter sem cor de joia; Cena mistura a viagem de Eärendil com a Guerra da Cólera sem marcar o momento: a narração (N045) fala da marcha da hoste após Eärendil implorar, então a imagem deve separar ou conectar os dois momentos de forma fiel ao texto |
| I054 | 6 | corrigir | beleriand, earendil, ered-luin, guerre-colere, thangorodrim | Ancalagon, o dragão alado negro, caindo sobre os três picos negros e fumegantes do Thangorodrim, que se partem (a ficha de guerre-colere diz que ele cai sobre as torres de Thangorodrim, não sobre a cordilheira das Ered Luin); Thangorodrim com três picos negros, altíssimos, de escória e cinza, com fumaça escura saindo dos topos; Navio de Eärendil (Vingilot) branco, de remos dourados e velas como lua prateada, com o Silmaril brilhando branco-dourado na testa do marinheiro; Céu escurecido por fumaça ao norte; 'broken peaks' sem nomear o Thangorodrim leva o gerador a montar picos genéricos ou a cordilheira de Ered Luin como alvo do dragão, o que contradiz o cânone; 'faint shining ship-light' contradiz o texto: a luz do Silmaril cresce ao chegar ao Oeste, então o brilho deve ser forte, não fraco; 'great white-flamed birds' sem referência a Thorondor e às águias de Eärendil deixa a cena vaga, mas não é proibido |
| I055 | 6 | corrigir | beleriand, beren, luthien, tol-morwen | Tol Morwen: ilhota isolada no mar com a grande pedra cinza de pé sobre um monte (a narração a nomeia e a ficha a torna obrigatória); Beleriand na queda: mar invadindo, Ered Luin rachadas com golfo, escala de paisagem; o prompt mostra só a floresta submersa; Lindon: faixa costeira entre montanhas azuis e o mar, como fecho da narração |
| I063 | 5 | bloqueio | ar-pharazon, gandalf, numenor, sauron | Armenelos descrita como cidade sobre o monte junto ao Meneltarma, com cidade de pedra e torres, não apenas um salão de mármore; Meneltarma como montanha alta e íngreme isolada no centro da ilha, cume aberto sem templo; Ar-Pharazôn com insígnias de ouro (o Dourado) e a frota golden and black se for mostrada; Sauron, se aparecer, em forma nobre e sem rosto, sem sugerir batalha; Trono em salão de mármore dentro de Armenelos: a ficha não descreve esse salão, e o prompt sugere arquitetura inventada; Sauron aparece no prompt apenas pela narração, sem presença visual necessária; se for mostrado, deve ser de longe e sem rosto; Narração cita Gandalf como comparação, mas a cena não mostra Gandalf; não deve ser representado |
| I065 | 6 | corrigir | ar-pharazon, numenor, sauron | Ar-Pharazôn ausente da cena: a frota é dele, mas o prompt não o mostra nem descreve sua majestade (insígnias douradas, pavilhão e trono sobre um morro em Umbar); Sauron apenas nomeado na narração; o prompt não mostra sua presença (figura de longe, encapuzada, sem rosto, ou sombra/Olho) nem deixa claro que ele se rende sem batalha; Frota: 'banners golden and black' e 'masts like a forest' estão corretos; falta a imagem de navios grandes de pedra/porto de Númenor como contexto ou horizonte, se desejado; O prompt sugere a frota cruzando para a costa sombria sem indicar que a cena é a chegada a Umbar; a narração fala em desembarque e marcha, o que pede a praia de Umbar e não o mar aberto; Nenhum elemento de filme foi induzido; o prompt respeita a regra de não mostrar rostos |
| I071 | 6 | corrigir | ar-pharazon, numenor, sauron | Ar-Pharazôn deve estar em pavilhão/trono no alto de um morro, com tendas azuis, douradas e brancas em volta (cena em Umbar), ou ao menos a cena deve indicar que ele desembarca em terra, não só no convés; Sauron deve aparecer sozinho e sem batalha, humilhado/assentindo, não apenas 'caminhando constrangido'; a ficha pede figura nobre e bela, de longe, encapuzada e sem rosto; A ilha de Númenor deve aparecer como estrela de cinco pontas com a montanha central (Meneltarma) de cume aberto, sem templo; o prompt diz 'estrela' e 'montanha isolada', o que está correto; Prompt diz 'ship sailing toward the west' com a ilha no horizonte: o livro situa a cena em Umbar (terra firme), não em viagem marítima; a narração diz que Ar-Pharazôn leva Sauron a Númenor como refém, o que pode ser mostrado no navio, mas o prompt mistura as duas coisas sem distinguir; 'Guards in shining mail' e 'golden insignia' são aceitáveis (livre), mas 'banners golden and black' só vale para a frota final, não para este momento; Sauron 'walking as one constrained' é leve mas aceitável; 'not a monster' está correto; evitar que pareça prisioneiro acorrentado |
| I072 | 9 | passa | numenor, sauron | — |
| I077 | 6 | corrigir | manwe, taniquetil, valar | Manwë descrito com veste azul e olhos de fogo azul (o prompt diz só 'sapphire-blue robes', o que cobre parcialmente; falta explicitar os olhos); Cenário de cume extremo: o prompt diz 'highest mountain' sem identificar o Taniquetil, com neve eterna acima das nuvens e pico de montanha costeira; Águias como mensageiras: presentes no prompt, mas sem indicar que estão ligadas a Manwë (ok, mas reforçar); 'sapphire sceptre' é fiel, mas 'standing alone' e 'lifting his hands toward a single shaft of light' sugere epifania de culto; a cena narrada é de Manwë chamando Ilúvatar, o que é aceitável, porém a luz deve vir de além das estrelas sem figura, como a ficha de valar exige; Falta indicação de que o cume é o Taniquetil à beira do mar, não montanha genérica (risco de confusão com Caradhras/Erebor); Narração diz que os Valar 'déposent leur gouvernement' e 'ne frappent pas': o prompt não mostra nenhum Vala em conselho; a cena está correta ao focar em Manwë sozinho, mas o prompt deve deixar claro que os demais Valar não aparecem (ou aparecem só como luz/silhueta sem rosto, se quiser o círculo do Máhanaxar) |
| I081 | 8 | passa | anneau-unique, barad-dur, derniere-alliance, elfes, orodruin, sauron | — |

## Cena I049 · corrigir (7/10)

O prompt acerta o navio branco de remos dourados, a Silmaril branco-dourada na testa e a ausência de close, conforme as fichas earendil e silmarils. Falta, porém, o obrigatório da guerre-colere (hoste com estandartes brancos, aves e luz no céu) e o adjetivo 'dark' sobre o mar pode induzir a um tom sombrio que a ficha não pede.

**Falta do obrigatório:**
- Vingilot com remos dourados e velas prateadas visíveis como lua; o prompt diz 'golden oars' e 'sails like the silver moon', então está coberto, mas falta a ideia de navio que parte rumo ao Oeste com as aves do céu ao redor
- Eärendil com o Silmaril preso à testa visível, brilhando branco-dourado como estrela (presente no prompt, mas sem indicar que é luz própria)
- A narração trata da Guerra da Cólera: a hoste dos Valar sob estandartes brancos (Vanyar e Noldor) não aparece no prompt

**Induz ao proibido / contradiz o livro:**
- 'sailing a dark western sea' pode ser lido como navio escuro; a ficha pede navio branco e luminoso
- 'the Silmaril ... shining with white-gold light like a star' está correto, mas 'like a star' sozinho não diz que é luz própria; manter sem cor de joia
- Cena mistura a viagem de Eärendil com a Guerra da Cólera sem marcar o momento: a narração (N045) fala da marcha da hoste após Eärendil implorar, então a imagem deve separar ou conectar os dois momentos de forma fiel ao texto

Prompt original:
```
Eärendil the Mariner at the prow of Vingilot, his white-timbered ship with golden oars and sails like the silver moon, the Silmaril bound upon his brow shining with white-gold light like a star, sailing a dark western sea, seen from far behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Eärendil the Mariner standing at the prow of Vingilot, his white-timbered ship with golden oars and sails pale as the silver moon, the Silmaril bound upon his brow shining with a white-gold light of its own like a star, great white birds of heaven gathered about the ship, sailing a western sea under a pale twilight sky toward the distant shores of Valinor; seen from far behind, small figure, back turned, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I054 · corrigir (6/10)

O Beleriand afundando, a costa nova e as Ered Luin partidas pelo golfo estão corretos e seguem a ficha. O erro está no dragão: Ancalagon, o Negro, cai sobre o Thangorodrim, ao norte, e não sobre picos genéricos das Ered Luin; o navio de Eärendil precisa ser descrito com as cores e o Silmaril da ficha.

**Falta do obrigatório:**
- Ancalagon, o dragão alado negro, caindo sobre os três picos negros e fumegantes do Thangorodrim, que se partem (a ficha de guerre-colere diz que ele cai sobre as torres de Thangorodrim, não sobre a cordilheira das Ered Luin)
- Thangorodrim com três picos negros, altíssimos, de escória e cinza, com fumaça escura saindo dos topos
- Navio de Eärendil (Vingilot) branco, de remos dourados e velas como lua prateada, com o Silmaril brilhando branco-dourado na testa do marinheiro
- Céu escurecido por fumaça ao norte

**Induz ao proibido / contradiz o livro:**
- 'broken peaks' sem nomear o Thangorodrim leva o gerador a montar picos genéricos ou a cordilheira de Ered Luin como alvo do dragão, o que contradiz o cânone
- 'faint shining ship-light' contradiz o texto: a luz do Silmaril cresce ao chegar ao Oeste, então o brilho deve ser forte, não fraco
- 'great white-flamed birds' sem referência a Thorondor e às águias de Eärendil deixa a cena vaga, mas não é proibido

Prompt original:
```
Seen from high above, the Great Sea pouring inland through a great gap broken in the long, tall, blue-hazed chain of the Ered Luin mountains, snow on their peaks, the chain split apart at its southern end; green forested plains and rolling hills of Beleriand, beech and oak woods and rivers, sinking beneath the waves in tumbling white foam; in the dark sky above, a few great white-flamed birds and a faint shining ship-light, and far off the shattered black silhouette of a towering winged dragon falling onto broken peaks; no close-up of any face, no figures in foreground, no blood, no bodies; romantic 19th-century oil painting, dramatic light, no text, no letters, no frame, no film or actor likeness
```
Prompt corrigido sugerido:
```
Seen from high above, the Great Sea pouring inland through a great gap broken in the long, tall, blue-hazed chain of the Ered Luin mountains, snow on their peaks, the chain split apart at its southern end; green forested plains and rolling hills of Beleriand, beech and oak woods and rivers, sinking beneath the waves in tumbling white foam; in the dark smoke-stained sky above, a few great birds with white-flaming wings, and a bright white ship with golden oars and pale timbers, shining with a white-gold light; far to the north, three towering black peaks of Thangorodrim, ash-grey and slag-black, dark smoke pouring from their tops, and a huge black winged dragon falling from the sky onto them, the peaks breaking apart; no close-up of any face, no figures in foreground, no blood, no bodies; romantic 19th-century oil painting, dramatic light, no text, no letters, no frame, no film or actor likeness
```

## Cena I055 · corrigir (6/10)

Acerta a floresta submersa de faias e carvalhos (Doriath/Neldoreth), o estilo e as negativas (sem rosto, sem texto, sem moldura, sem sangue). Falta o obrigatório visível da ficha de Beleriand e de Tol Morwen, que a própria narração cita: a ilhota com a pedra cinza e a costa nova com as Ered Luin rachadas e o Lindon. Beren e Lúthien são só nomeados, não mostrados, e não precisam aparecer.

**Falta do obrigatório:**
- Tol Morwen: ilhota isolada no mar com a grande pedra cinza de pé sobre um monte (a narração a nomeia e a ficha a torna obrigatória)
- Beleriand na queda: mar invadindo, Ered Luin rachadas com golfo, escala de paisagem; o prompt mostra só a floresta submersa
- Lindon: faixa costeira entre montanhas azuis e o mar, como fecho da narração

Prompt original:
```
The drowned forest of Doriath: huge ancient beech and oak trunks and roots standing on the sea floor under clear green water, light rays coming down from the surface; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Vast drowned forest of Doriath on the floor of a deep sea: huge ancient beech and oak trunks, thick roots and fallen branches standing on the sea bed under clear green water, shafts of light descending from the surface, shoals of pale fish drifting between the trunks. In the middle distance, rising above the waves, a single small rocky island, Tol Morwen, with a great grey standing stone on a grassy mound, alone in open water far from any coast, its stone with no legible letters or runes. On the far horizon, a broken line of blue mountains, the Ered Luin, split by a wide gap through which the sea pours in, and a narrow strip of coastal land, Lindon, along the shore. Wide landscape scale, romantic 19th-century oil painting, dramatic light, no figures in close-up, no faces, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I063 · bloqueio (5/10)

Acerta ao mostrar Ar-Pharazôn de costas ou de longe, sem rosto, e ao usar o Meneltarma no cenário e a ideia de raiva contida. Erra ao situar o trono num salão de mármore fechado, quando o livro fala de uma cidade no monte junto ao Meneltarma; também não há fonte para o salão, que é invenção da cena. A narração remete a Gandalf, que não deve aparecer na imagem.

**Falta do obrigatório:**
- Armenelos descrita como cidade sobre o monte junto ao Meneltarma, com cidade de pedra e torres, não apenas um salão de mármore
- Meneltarma como montanha alta e íngreme isolada no centro da ilha, cume aberto sem templo
- Ar-Pharazôn com insígnias de ouro (o Dourado) e a frota golden and black se for mostrada
- Sauron, se aparecer, em forma nobre e sem rosto, sem sugerir batalha

**Induz ao proibido / contradiz o livro:**
- Trono em salão de mármore dentro de Armenelos: a ficha não descreve esse salão, e o prompt sugere arquitetura inventada
- Sauron aparece no prompt apenas pela narração, sem presença visual necessária; se for mostrado, deve ser de longe e sem rosto
- Narração cita Gandalf como comparação, mas a cena não mostra Gandalf; não deve ser representado

**Sem ficha:** Armenelos, Meneltarma (fundo)

Prompt original:
```
Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from behind or far away, face not visible, seated on a high throne at the end of a vast pale marble hall in Armenelos, seen from the far end of the hall; through tall windows behind the throne the lone steep Meneltarma and the sea, his posture tense with anger; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from far behind, face not visible, seated on a high throne set on a hill before the city of Armenelos, its white stone towers and terraces climbing the slopes; behind him rises the lone steep mountain Meneltarma, bare summit open to the sky, and beyond it the wide Great Sea under a heavy sky; his posture tense with anger, his figure small against the scale of the land; warm golden light falling from the west; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I065 · corrigir (6/10)

Acerta nos navios de Númenor com mastros como floresta e velas como nuvem sombria, citados na ficha de Númenor (Akallabêth), e no estilo do canal. Falha por não mostrar Ar-Pharazôn nem Sauron, que são o foco da narração, e por deixar a cena no mar quando a ficha descreve a chegada a Umbar, com o pavilhão e o trono no morro e as tendas azuis, douradas e brancas.

**Falta do obrigatório:**
- Ar-Pharazôn ausente da cena: a frota é dele, mas o prompt não o mostra nem descreve sua majestade (insígnias douradas, pavilhão e trono sobre um morro em Umbar)
- Sauron apenas nomeado na narração; o prompt não mostra sua presença (figura de longe, encapuzada, sem rosto, ou sombra/Olho) nem deixa claro que ele se rende sem batalha
- Frota: 'banners golden and black' e 'masts like a forest' estão corretos; falta a imagem de navios grandes de pedra/porto de Númenor como contexto ou horizonte, se desejado

**Induz ao proibido / contradiz o livro:**
- O prompt sugere a frota cruzando para a costa sombria sem indicar que a cena é a chegada a Umbar; a narração fala em desembarque e marcha, o que pede a praia de Umbar e não o mar aberto
- Nenhum elemento de filme foi induzido; o prompt respeita a regra de não mostrar rostos

Prompt original:
```
A vast fleet of Ar-Pharazôn, tall Númenórean ships whose masts look like a forest, banners golden and black, sails like a brooding cloud, crossing the sea eastward toward a dark coast of Middle-earth, hundreds of ships to the horizon; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Along the dark shore of Umbar, a great Númenórean host lands from a fleet of tall ships whose masts rise like a forest and whose sails hang like a brooding cloud, banners of gold and black; on a high hill above the shore stands a pavilion and a golden throne, with the tents of the army spread around it in blue, gold and white like a field of tall flowers; at the foot of the hill, far off and small, a lone cloaked figure, seen from behind with no face visible, walks up toward the throne without any army facing him, no battle, no weapons drawn; the sky is heavy with clouds and the light is golden at the horizon; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no close-up of any face, no film or actor likeness
```

## Cena I071 · corrigir (6/10)

A cena acerta a estrela de cinco pontas com montanha central de Númenor e a figura de Sauron encapuzada, sem rosto e de longe, conforme a ficha. Falha ao situar a cena no navio rumo ao oeste, quando a fonte mostra Ar-Pharazôn em Umbar, num pavilhão no morro, e Sauron se apresentando sem batalha; a condução a Númenor é posterior e não deve ser a imagem principal.

**Falta do obrigatório:**
- Ar-Pharazôn deve estar em pavilhão/trono no alto de um morro, com tendas azuis, douradas e brancas em volta (cena em Umbar), ou ao menos a cena deve indicar que ele desembarca em terra, não só no convés
- Sauron deve aparecer sozinho e sem batalha, humilhado/assentindo, não apenas 'caminhando constrangido'; a ficha pede figura nobre e bela, de longe, encapuzada e sem rosto
- A ilha de Númenor deve aparecer como estrela de cinco pontas com a montanha central (Meneltarma) de cume aberto, sem templo; o prompt diz 'estrela' e 'montanha isolada', o que está correto

**Induz ao proibido / contradiz o livro:**
- Prompt diz 'ship sailing toward the west' com a ilha no horizonte: o livro situa a cena em Umbar (terra firme), não em viagem marítima; a narração diz que Ar-Pharazôn leva Sauron a Númenor como refém, o que pode ser mostrado no navio, mas o prompt mistura as duas coisas sem distinguir
- 'Guards in shining mail' e 'golden insignia' são aceitáveis (livre), mas 'banners golden and black' só vale para a frota final, não para este momento
- Sauron 'walking as one constrained' é leve mas aceitável; 'not a monster' está correto; evitar que pareça prisioneiro acorrentado

**Sem ficha:** Meneltarma (fundo), guardas de armadura reluzente (fundo)

Prompt original:
```
Romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness. Foreground: Ar-Pharazôn the Golden, a tall human king of great stature and majesty in rich robes with gold insignia and a golden crown, standing on the deck of a great Númenórean ship with golden and black banners, flanked by guards in shining mail. Behind him, a figure of Sauron, tall and noble in dark robes with the hood up, no face visible, seen small and far away, not a monster and without spiked armour, walking as one constrained. Ship sailing across a grey-green sea toward the west, the island of Númenor visible on the horizon as a star-shaped outline, with a tall isolated mountain at its centre. No close-up of any face.
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness. Foreground, on a hill above a coastal plain: Ar-Pharazôn the Golden, a tall human king of great stature and majesty in rich robes with gold insignia and a golden crown, seated on a throne under a pavilion at the top of the hill. Around the hill, a vast camp of tents in blue, gold and white, spread like a field of tall flowers, with golden and black banners. Below, on the open ground before the king, a tall noble figure of Sauron in dark fair robes with the hood up, no face visible, seen small and far away, standing alone and unarmed, bowing as one constrained, not a monster and without spiked armour, no battle. Distant background, a great grey-green sea with a ship at anchor and the island of Númenor on the horizon as a five-pointed star-shaped outline, with a tall isolated steep mountain at its centre. No close-up of any face.
```

## Cena I072 · passa (9/10)

Acertos: Sauron aparece como figura nobre e bela da Segunda Era, de longe, encapuzado, de costas e sem rosto, como pede a ficha; a montanha isolada e alta no horizonte corresponde ao Meneltarma, e o prompt não cria templo no cume. Não há elementos proibidos (sem armadura, sem Olho com chifres, sem monstro, sem Atlântida). Ponto de atenção: o prompt diz 'harbour city' sem nomear Armenelos (que fica num monte junto ao Meneltarma, não no porto) ou Rómenna; isso não reprova a cena, mas o prompt poderia ficar mais fiel se a cidade fosse descrita como cidade de pedra branca com torres sobre colina perto da montanha. Ar-Pharazôn não aparece na cena e o texto N066 não exige sua presença.

## Cena I077 · corrigir (6/10)

Acerta a veste azul, o cetro de safira, a aves em volta, a ausência de raio (não-Zeus) e a luz sem figura, como manda a ficha de valar. Falha em situar o cume como Taniquetil, de neve eterna à beira do mar, e em explicitar os olhos de fogo azul; a cena narrada (Manwë chama Ilúvatar e os Valar abdicam do governo) pede essa identificação para não virar montanha genérica.

**Falta do obrigatório:**
- Manwë descrito com veste azul e olhos de fogo azul (o prompt diz só 'sapphire-blue robes', o que cobre parcialmente; falta explicitar os olhos)
- Cenário de cume extremo: o prompt diz 'highest mountain' sem identificar o Taniquetil, com neve eterna acima das nuvens e pico de montanha costeira
- Águias como mensageiras: presentes no prompt, mas sem indicar que estão ligadas a Manwë (ok, mas reforçar)

**Induz ao proibido / contradiz o livro:**
- 'sapphire sceptre' é fiel, mas 'standing alone' e 'lifting his hands toward a single shaft of light' sugere epifania de culto; a cena narrada é de Manwë chamando Ilúvatar, o que é aceitável, porém a luz deve vir de além das estrelas sem figura, como a ficha de valar exige
- Falta indicação de que o cume é o Taniquetil à beira do mar, não montanha genérica (risco de confusão com Caradhras/Erebor)
- Narração diz que os Valar 'déposent leur gouvernement' e 'ne frappent pas': o prompt não mostra nenhum Vala em conselho; a cena está correta ao focar em Manwë sozinho, mas o prompt deve deixar claro que os demais Valar não aparecem (ou aparecem só como luz/silhueta sem rosto, se quiser o círculo do Máhanaxar)

**Sem ficha:** Ilúvatar (luz vinda de além das estrelas) (fundo)

Prompt original:
```
Manwë, King of the Valar, a majestic tall figure in sapphire-blue robes holding a sapphire sceptre, eagles around him, seen far away from behind (no lightning bolt, not Zeus), standing alone on the snowy summit of the highest mountain above the clouds, lifting his hands toward a single shaft of pure white light coming down from beyond the stars (no figure in the light); no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Manwë Súlimo, Lord of the Breath of Arda, a tall majestic figure in sapphire-blue robes, eyes of blue fire seen from far away, holding a sapphire sceptre, seen from behind at a distance, standing alone on the snowy summit of Taniquetil, the highest mountain of the world, above the clouds, its everlasting white snow and pinnacle rising from a great mountain range at the edge of the sea; a few eagles circling around him; he lifts his hands toward a single shaft of pure white light descending from beyond the stars, no figure within the light; no lightning bolt, not Zeus, no close-up of any face; romantic 19th-century oil painting, dramatic luminous sky, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I081 · passa (8/10)

O prompt acerta o obrigatório: o Orodruin com cone alto e largo e topo envolto em fumaça, a fortaleza negra de muitas torres com pináculos e coroa de ferro (Barad-dûr), a hoste de elfos e homens com estandartes, Isildur de costas e alto, com o fragmento do punho de Narsil e o anel liso de ouro sem marcas. Sauron não aparece, o que é fiel. Ponto de atenção: o Orodruin e Barad-dûr ficam longe um do outro (Barad-dûr num contraforte ao norte), então a distância dita 'far beyond' deve ser mantida. Nenhum detalhe de filme foi detectado.
