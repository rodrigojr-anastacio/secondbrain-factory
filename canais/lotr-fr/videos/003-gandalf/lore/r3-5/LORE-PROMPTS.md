# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.014 · 12/12/2026 21:37 · `tools/lore_check.py prompts`
- Resultado: passa 3 · corrigir 7 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Armenelos, Círdan, Elendil, Gil-galad, Havres Gris (Portos Cinzentos), Ilúvatar (luz vinda de além das estrelas), Meneltarma

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I070 | 8 | corrigir | ar-pharazon, morgoth, numenor, sauron | Sauron deve aparecer como figura nobre e bela na Segunda Era, sem rosto, mas a cena precisa deixar claro que ele vem sozinho, desarmado e sem batalha; Ar-Pharazôn sentado em trono no alto de um morro, com pavilhão e tendas azuis, douradas e brancas em volta, como campo de flores (já presente no prompt, manter); Frota númenórea com velas douradas e negras ao fundo, se a cena mostrar o exército; A narração diz 'à genoux' e 'vaincre par la peur'; o prompt diz 'humble himself', o que está ok, mas 'Seigneur des Ténèbres' sugere a figura de Morgoth e não de Sauron na Segunda Era; O prompt chama Sauron de 'tall figure of noble and fair bearing' sem deixar claro que é Sauron; o gerador pode lê-lo como qualquer nobre, o que é aceitável, mas o rótulo 'Sauron' precisa estar no texto da cena e não apenas na narração; 'Sauron ... in the Second Age' em inglês combinado com 'Seen from far behind' e 'no monster' está correto; nenhum elemento de filme aparece |
| I071 | 6 | corrigir | ar-pharazon, numenor, sauron | Ar-Pharazôn em Umbar: pavilhão e trono no alto de um morro, com tendas azuis, douradas e brancas em volta, como um campo de flores (o prompt mostra um navio, não a cena de Umbar); Sauron vindo sozinho e sem batalha, humilhando-se; o prompt o mostra a bordo, atrás do rei, sem a rendição descrita; Ilha de Númenor vista de cima como estrela de cinco pontas com a montanha central (Meneltarma) de cume aberto; o prompt diz 'star-shaped' mas não deixa claro que a montanha é o centro e que não há templo; Nuvem em forma de águia já está no prompt, ok; faltam as velas/bandeiras golden and black da frota (estão no prompt, ok); Narração diz que Sauron é levado 'comme otage' para Númenor: o prompt põe Sauron no convés do navio junto ao rei, o que contradiz a ordem de Ar-Pharazôn de levá-lo como refém depois da humilhação em Umbar; a cena deve ser a chegada ou a partida de Umbar, não a travessia já com Sauron acompanhando como guarda; Guardas com 'shining mail' e figura de Sauron 'constrained' são aceitáveis, mas a ideia de passagem de Sauron como 'walking as one constrained' sugere coerção física; o livro diz que ele assentiu como um constrangido, sem algema; 'Tall isolated mountain' sem nome do Meneltarma: aceitável, mas deve ser descrita como de cume aberto, sem construção |
| I072 | 7 | corrigir | numenor, sauron | Meneltarma: a montanha alta e íngreme isolada no centro da ilha, com cume aberto e sem templo, é a referência de Númenor; o prompt descreve apenas 'a lone tall steep mountain', sem dizer que é o Meneltarma, o que é aceitável, mas a ilha deve ser vista como contorno de estrela de cinco pontas, o que o prompt não menciona; Armenelos como cidade de pedra com torres: o prompt diz 'white-walled harbour city', o que está próximo, mas não indica que é a cidade no monte junto ao Meneltarma; Cena de Sauron no cais ao entardecer, com a cidade sendo ponto de partida da narrativa de N066, não está errada, mas a legenda 'royal fleet at anchor' sem a frota dourada e negra não é fiel; e o cenário de cais sugere uma cidade portuária genérica, não Armenelos, que fica no monte, não no porto |
| I077 | 7 | corrigir | manwe, taniquetil, valar | Veste azul e olhos de fogo azul do Manwë (o prompt diz sapphire-blue robes, ok, mas falta o cetro de safira já citado, presente; verificar olhos de fogo azul não descritos); Cume do Taniquetil: pico de neve eterna acima das nuvens, parte de cordilheira à beira do mar, com salões de Ilmarin acima da neve; Águias/falcões como mensageiros (presentes no prompt, ok); Ilúvatar aparece como luz vinda das estrelas: permitido pela ficha valar, mas o prompt deve deixar claro que não há figura nenhuma; Cena de Manwë sozinho no cume com 'lifting his hands' e 'single shaft of light' pode ler como gesto de súplica/ritual, sem contradizer o livro, mas evitar pose de Zeus ao erguer raio de luz como arma |
| I078 | 9 | passa | numenor, taniquetil, valar | — |
| I079 | 7 | corrigir | numenor, taniquetil, valar | abismo que se abre no mar entre Númenor e Valinor, com as águas escorrendo para dentro; frota de Númenor sendo tragada pelo abismo (mastros e velas douradas e negras); nuvem em forma de águia sobre o céu, antes da onda |
| I080 | 9 | passa | anneau-unique, barad-dur, derniere-alliance, elfes, sauron | — |
| I081 | 6 | corrigir | barad-dur, derniere-alliance, elfes, orodruin, sauron | Hoste de elfos e homens com estandartes diante da torre negra de Barad-dûr, numa planície de cinza; o prompt põe a hoste só 'a distância' e sem ligação clara com o cerco à torre; Rios de lava ou fumaça saindo do cume do Orodruin como referência de estado adormecido ('smouldering'), e estrada em espiral até a porta do Sammath Naur; o prompt não a descreve; Olho de chama vermelha acima da torre (Sauron presente na cena: ficha pede a presença do Olho ou sombra na Terceira Era); Isildur segurando o 'hilt-shard' em um prompt sem indicar que é um toco, o que pode gerar espada inteira; o prompt diz 'fragmento', o que está correto, mas convém reforçar que a lâmina está quebrada; Anel descrito como 'small plain gold ring' sem a ficha ser violada, porém a cena sugere Isildur no alto da encosta de Orodruin, quando o livro situa o corte do Anel diante da torre, durante o cerco (inconsistência de local); Sauron não aparece como figura nem como Olho na cena, mas a narração cita sua queda; sem proibição, mas o prompt não deve mostrar Sauron lutando com Gil-galad e Elendil |
| I083 | 9 | passa | elfes, valinor | — |
| I084 | 6 | corrigir | istari, valar | Chegadas separadas em momentos diferentes, cada Istari desembarcando sozinho (o prompt já mostra barcos separados, o que está certo); Cores dos Istari: Saruman de branco com cabelo negro, dois Azuis em sea-blue, Radagast em castanho-terra, Gandalf cinza com cajado e o menor; Saruman deve chegar primeiro e sozinho; Chegada por mar do Oeste aos Portos Cinzentos, com litoral de terras élficas; Gandalf com cajado e visivelmente o menor e mais velho na aparência; 'Five small grey ships' sugere que todos os cinco chegam de navios iguais e cinzentos; a ficha deixa a forma dos navios livre, mas a cor cinza uniforme induz à ideia de um mesmo grupo, e as cores dos Istari não aparecem; 'Each alone, each with one small cloaked old traveller' está correto quanto à solidão, mas não distingue as cores nem a ordem de chegada (Saruman primeiro); Ausência de cajado e de qualquer marca visual de Gandalf ou dos Azuis deixa a cena genérica |

## Cena I070 · corrigir (8/10)

A cena está fiel ao capítulo Akallabêth: Sauron se humilha sem batalha diante de Ar-Pharazôn, em Umbar, sob pavilhão e tendas azuis, douradas e brancas, e o prompt respeita o rosto oculto e a ausência de chifres ou armadura espinhosa. A narração fala em 'Seigneur des Ténèbres' e 'à genoux', o que pode puxar para Morgoth ou para a idéia de derrota; a imagem deve deixar claro que é Sauron na forma bela da Segunda Era, sem Morgoth visível, pois a ficha de Morgoth proíbe mostrá-lo como figura humana comum.

**Falta do obrigatório:**
- Sauron deve aparecer como figura nobre e bela na Segunda Era, sem rosto, mas a cena precisa deixar claro que ele vem sozinho, desarmado e sem batalha
- Ar-Pharazôn sentado em trono no alto de um morro, com pavilhão e tendas azuis, douradas e brancas em volta, como campo de flores (já presente no prompt, manter)
- Frota númenórea com velas douradas e negras ao fundo, se a cena mostrar o exército

**Induz ao proibido / contradiz o livro:**
- A narração diz 'à genoux' e 'vaincre par la peur'; o prompt diz 'humble himself', o que está ok, mas 'Seigneur des Ténèbres' sugere a figura de Morgoth e não de Sauron na Segunda Era
- O prompt chama Sauron de 'tall figure of noble and fair bearing' sem deixar claro que é Sauron; o gerador pode lê-lo como qualquer nobre, o que é aceitável, mas o rótulo 'Sauron' precisa estar no texto da cena e não apenas na narração
- 'Sauron ... in the Second Age' em inglês combinado com 'Seen from far behind' e 'no monster' está correto; nenhum elemento de filme aparece

Prompt original:
```
Seen from far behind the host of Númenor, Sauron in the Second Age, a tall figure of noble and fair bearing in rich dark robes with the hood up, no face visible, seen small and far away, alone and unarmed, not a monster, no spiked armour, no horns, approaching on foot to humble himself before Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from behind or far away, face not visible, seated on a throne before his pavilion at the top of a hill, tents of blue, gold and white spread around the hill like a field of tall flowers; the Númenórean host in the distance, no battle, no chains, no duel; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Seen from far behind, a vast host of Númenórean soldiers in the distance, their ships like a forest of masts on the shore; on a hill, a tall pavilion and a throne, Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seated seen from behind and far away, face not visible; tents of blue, gold and white spread around the hill like a field of tall flowers. Approaching alone on foot across the open ground, unarmed, a tall figure of noble and fair bearing in rich dark robes with the hood up, Sauron in the Second Age, no face visible, seen small and far away, not a monster, no spiked armour, no horns, humbling himself before the king; no battle, no chains, no duel; no close-up of any face; romantic 19th-century oil painting, muted golden dusk light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I071 · corrigir (6/10)

Certo: Ar-Pharazôn dourado com insígnias, Sauron de longe, encapuzado e sem rosto, ilha em estrela com montanha central e nuvem de águia, sem close de rosto. Errado: a cena não mostra Umbar (morro, pavilhão e tendas) e coloca Sauron a bordo como se já fosse refém em marcha, sem a humilhação sem batalha; a ficha exige essa cena e a ausência de coerção física.

**Falta do obrigatório:**
- Ar-Pharazôn em Umbar: pavilhão e trono no alto de um morro, com tendas azuis, douradas e brancas em volta, como um campo de flores (o prompt mostra um navio, não a cena de Umbar)
- Sauron vindo sozinho e sem batalha, humilhando-se; o prompt o mostra a bordo, atrás do rei, sem a rendição descrita
- Ilha de Númenor vista de cima como estrela de cinco pontas com a montanha central (Meneltarma) de cume aberto; o prompt diz 'star-shaped' mas não deixa claro que a montanha é o centro e que não há templo
- Nuvem em forma de águia já está no prompt, ok; faltam as velas/bandeiras golden and black da frota (estão no prompt, ok)

**Induz ao proibido / contradiz o livro:**
- Narração diz que Sauron é levado 'comme otage' para Númenor: o prompt põe Sauron no convés do navio junto ao rei, o que contradiz a ordem de Ar-Pharazôn de levá-lo como refém depois da humilhação em Umbar; a cena deve ser a chegada ou a partida de Umbar, não a travessia já com Sauron acompanhando como guarda
- Guardas com 'shining mail' e figura de Sauron 'constrained' são aceitáveis, mas a ideia de passagem de Sauron como 'walking as one constrained' sugere coerção física; o livro diz que ele assentiu como um constrangido, sem algema
- 'Tall isolated mountain' sem nome do Meneltarma: aceitável, mas deve ser descrita como de cume aberto, sem construção

**Sem ficha:** Meneltarma (fundo), Armenelos (fundo)

Prompt original:
```
Romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness. Foreground: Ar-Pharazôn the Golden, a tall human king of great stature and majesty in rich robes with gold insignia and a golden crown, standing on the deck of a great Númenórean ship with golden and black banners, flanked by guards in shining mail. Behind him, a figure of Sauron, tall and noble in dark robes with the hood up, no face visible, seen small and far away, not a monster and without spiked armour, walking as one constrained. Ship sailing across a grey-green sea toward the west, the island of Númenor visible on the horizon as a star-shaped outline, with a tall isolated mountain at its centre, under a cloud shaped like an eagle. No close-up of any face.
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness. Foreground, on a high hill above the coast of Umbar: Ar-Pharazôn the Golden, a tall human king of great stature and majesty in rich robes with gold insignia and a golden crown, seated on a throne under a golden pavilion at the crest of the hill. Around the hill, a vast host's tents in blue, gold and white spread like a field of tall flowers, guards in shining mail standing near the throne. Small and far below on the plain, a figure of Sauron, tall and noble in dark robes with the hood up, no face visible, seen from behind, not a monster and without spiked armour, standing alone and unarmed, bowing as one who yields without battle. No battle, no chains. Beyond the coast, a grey-green sea toward the west, with the island of Númenor on the horizon as a five-pointed star-shaped outline, a tall steep mountain at its centre with an open summit, and a fleet of ships with golden and black banners, under a cloud shaped like an eagle. No close-up of any face.
```

## Cena I072 · corrigir (7/10)

A cena acerta ao mostrar Sauron de costas, encapuzado, sem rosto, em forma nobre e não monstruosa, conforme a ficha sauron, e ao usar a ilha de Númenor e uma montanha alta isolada. Falha ao não indicar o contorno de estrela de cinco pontas, ao não identificar o Meneltarma e Armenelos no monte, e ao usar a frota sem a descrição de bandeiras douradas e negras; também não há ação de N066 (a aceitação do pedido de Morgoth/Ar-Pharazôn) que justifique a cena no cais, então a cena deve ser fiel ao momento narrado.

**Falta do obrigatório:**
- Meneltarma: a montanha alta e íngreme isolada no centro da ilha, com cume aberto e sem templo, é a referência de Númenor; o prompt descreve apenas 'a lone tall steep mountain', sem dizer que é o Meneltarma, o que é aceitável, mas a ilha deve ser vista como contorno de estrela de cinco pontas, o que o prompt não menciona
- Armenelos como cidade de pedra com torres: o prompt diz 'white-walled harbour city', o que está próximo, mas não indica que é a cidade no monte junto ao Meneltarma

**Induz ao proibido / contradiz o livro:**
- Cena de Sauron no cais ao entardecer, com a cidade sendo ponto de partida da narrativa de N066, não está errada, mas a legenda 'royal fleet at anchor' sem a frota dourada e negra não é fiel; e o cenário de cais sugere uma cidade portuária genérica, não Armenelos, que fica no monte, não no porto

Prompt original:
```
Sauron in the Second Age, a tall figure of noble and fair bearing in dark flowing robes with the hood raised, no face visible, seen small and far away and not monstrous, not armoured, standing on a stone quay of a white-walled harbour city of Númenor at dusk, seen from behind, looking across calm water toward the green coast of Númenor with a lone tall steep mountain rising on the horizon; a few distant towers and a royal fleet at anchor, soft golden light of sunset; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Sauron in the Second Age, a tall figure of noble and fair bearing in dark flowing robes with the hood raised, no face visible, seen small and far away and not monstrous, not armoured, standing on a stone quay below a white-walled city of Númenor, seen from behind, looking across calm water toward the island of Númenor seen from above as a five-pointed star-shaped coastline with a central plain; a single tall, steep, isolated mountain rising in the middle of the island with an open unroofed summit and no temple, and on a hill beside it a fair city of white stone with towers; a royal fleet at anchor with masts like a forest and golden and black banners; soft golden light of sunset over calm sea; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I077 · corrigir (7/10)

Está certo: Manwë com veste azul, cetro de safira, águias e sem rosto em close, conforme a ficha manwe. Falta descrever o cume do Taniquetil (neve eterna, acima das nuvens, beira do mar) e deixar claro que a luz é de Ilúvatar sem figura, pois a cena trata do momento em que os Valar entregam o governo ao Criador (Akallabêth). A cena é fiel ao texto, mas o prompt precisa de fundo concreto para o gerador não cair em montanha genérica.

**Falta do obrigatório:**
- Veste azul e olhos de fogo azul do Manwë (o prompt diz sapphire-blue robes, ok, mas falta o cetro de safira já citado, presente; verificar olhos de fogo azul não descritos)
- Cume do Taniquetil: pico de neve eterna acima das nuvens, parte de cordilheira à beira do mar, com salões de Ilmarin acima da neve
- Águias/falcões como mensageiros (presentes no prompt, ok)

**Induz ao proibido / contradiz o livro:**
- Ilúvatar aparece como luz vinda das estrelas: permitido pela ficha valar, mas o prompt deve deixar claro que não há figura nenhuma
- Cena de Manwë sozinho no cume com 'lifting his hands' e 'single shaft of light' pode ler como gesto de súplica/ritual, sem contradizer o livro, mas evitar pose de Zeus ao erguer raio de luz como arma

**Sem ficha:** Ilúvatar (luz vinda de além das estrelas) (fundo)

Prompt original:
```
Manwë, King of the Valar, a majestic tall figure in sapphire-blue robes holding a sapphire sceptre, eagles around him, seen far away from behind (no lightning bolt, not Zeus), standing alone on the snowy summit of the highest mountain above the clouds, lifting his hands toward a single shaft of pure white light coming down from beyond the stars (no figure in the light); no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Manwë, King of the Valar, a tall majestic figure seen from far away and from behind, robes of sapphire blue, holding a sapphire sceptre, a few swift eagles circling around him, standing alone on the snowy summit of Taniquetil, the highest mountain of the world, a white peak of everlasting snow rising above the clouds, a vast mountain range falling toward a distant sea; he lifts his hands toward a single shaft of pure white light descending from beyond the stars, no figure within the light; no close-up of any face; no lightning bolt, not Zeus; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I078 · passa (9/10)

Está certo: a ilha em estrela de cinco pontas, a montanha íngreme e isolada com cume aberto e sem construção (Meneltarma), a frota com mastros como floresta e velas como nuvem, as águias de nuvem, o abismo que engole o mar e a onda verde e fria coroada de espuma seguem a ficha de Númenor. Taniquetil foi detectado pelo nome, mas a cena não o mostra: a 'montanha sagrada' da narração é o Meneltarma, e o prompt não deve trazer o pico branco de Aman. Os Valar não aparecem, então não há risco de panteão ou rostos.

## Cena I079 · corrigir (7/10)

O prompt acerta a montanha isolada e sem construção no cume (Meneltarma, descrita na ficha de Númenor), e a onda verde e fria coroada de espuma. Falta o que a ficha marca como obrigatório na Queda: o abismo no mar e a frota sendo engolida, além da nuvem-águia; e Taniquetil não aparece na cena, então não deve entrar.

**Falta do obrigatório:**
- abismo que se abre no mar entre Númenor e Valinor, com as águas escorrendo para dentro
- frota de Númenor sendo tragada pelo abismo (mastros e velas douradas e negras)
- nuvem em forma de águia sobre o céu, antes da onda

Prompt original:
```
The Meneltarma, a lone tall steep mountain with a bare open summit and no building, at the centre of an island, as a huge wave, green and cold and plumed with foam, climbs its slopes under a dark storm sky, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The Meneltarma, a lone tall steep mountain with a bare open summit and no building, rising at the centre of an island in the Great Sea, seen from far away across dark water; a vast chasm yawns open in the sea beside the island, its black walls falling away, and the waters pour down into the abyss; a fleet of great ships with tall masts and golden and black sails is being drawn down into the gulf, their hulls tilting; above, a dark storm cloud shaped like a great eagle with spread wings; a huge wave, green and cold and plumed with foam, climbs the slopes of the mountain under the stormy sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I080 · passa (9/10)

O prompt acerta o obrigatório da ficha de Barad-dûr: fortaleza negra e colossal, de muitas torres, com pináculos cruéis e coroa de ferro na torre mais alta, e evita a torre fina única do filme. A hoste de elfos e homens com estandartes diante da torre sobre a planície de cinza segue a ficha da Última Aliança, sem sangue nem duelo. Sauron não aparece, o que está certo, pois a cena é da Segunda Era e a ficha proíbe mostrá-lo lutando. A narração cita Gil-galad, Elendil e Isildur, que já estão cobertos pela ficha derniere-alliance e não precisam de imagem nesta cena.

## Cena I081 · corrigir (6/10)

Acerta o Orodruin com cone cinzento e fumaça no cume e a torre negra de Barad-dûr com pináculos e coroa de ferro, além de manter Isildur de costas e sem rosto. Erra o local: a ficha de Barad-dûr e a da Última Aliança situam o corte do Anel no cerco à torre, e Orodruin fica longe; falta também a hoste de elfos e homens ligada à torre e o Olho sobre ela. Gil-galad e Elendil são citados na narração e não têm ficha, mas são personagens de fundo e não bloqueiam.

**Falta do obrigatório:**
- Hoste de elfos e homens com estandartes diante da torre negra de Barad-dûr, numa planície de cinza; o prompt põe a hoste só 'a distância' e sem ligação clara com o cerco à torre
- Rios de lava ou fumaça saindo do cume do Orodruin como referência de estado adormecido ('smouldering'), e estrada em espiral até a porta do Sammath Naur; o prompt não a descreve
- Olho de chama vermelha acima da torre (Sauron presente na cena: ficha pede a presença do Olho ou sombra na Terceira Era)

**Induz ao proibido / contradiz o livro:**
- Isildur segurando o 'hilt-shard' em um prompt sem indicar que é um toco, o que pode gerar espada inteira; o prompt diz 'fragmento', o que está correto, mas convém reforçar que a lâmina está quebrada
- Anel descrito como 'small plain gold ring' sem a ficha ser violada, porém a cena sugere Isildur no alto da encosta de Orodruin, quando o livro situa o corte do Anel diante da torre, durante o cerco (inconsistência de local)
- Sauron não aparece como figura nem como Olho na cena, mas a narração cita sua queda; sem proibição, mas o prompt não deve mostrar Sauron lutando com Gil-galad e Elendil

**Sem ficha:** Gil-galad (fundo), Elendil (fundo)

Prompt original:
```
Isildur, a tall man in dark armour seen from behind on a slope of Orodruin, the fire-mountain, its tall broad ash-grey cone rising over a grey plain of ashes, its summit wrapped in smoke and cloud; in his right hand the hilt-shard of a broken sword, in his left a small plain gold ring with no markings or stones; far beyond across the grey ash-plain, a colossal black fortress of many towers and cruel pinnacles crowned by an iron crown on its tallest tower, wrapped in shadow and clouds; on the plain below, a distant host of Elves and Men with banners; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Isildur, a tall man in dark armour seen from behind on a grey ash-plain before a colossal black fortress, Barad-dûr, its many towers and cruel pinnacles crowned by an iron crown on its tallest tower, wrapped in shadow and clouds; above the tower a small red flicker of a piercing Eye through the clouds; in his right hand the hilt-shard of a broken sword, the blade snapped short, in his left a small plain gold ring with no markings or stones; in the middle distance a host of tall Elves and Men with banners, ranks drawn up on the grey ash-plain; far to the side, the cone of Orodruin, a tall broad ash-grey volcano with its summit wrapped in smoke and cloud and a faint red glow in its fissures; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I083 · passa (9/10)

O prompt segue a ficha de Valinor: Pelóri com cumes de gelo branco e face externa escura e lisa, Valmar com cúpulas de prata e portões de ouro na planície, o monte verde Ezellohar diante do portão oeste e a luz das Duas Árvores sem Sol no céu, coerente com os Anos das Árvores. A ficha de Elfos é respeitada com figuras altas e esguias, pequenas, de costas e sem rosto visível. Nada de Tirion como cidade branca escalonada, nada de Minas Tirith e nada de elementos de filme.

## Cena I084 · corrigir (6/10)

Acertos: chegadas separadas pelo mar, figuras idosas de costas ou de perfil encapuzado, sem close de rosto, e nenhum poder majestoso. Falhas: a cena não mostra o litoral dos Portos Cinzentos nem as cores canônicas de cada Istari, e os cinco navios cinzentos iguais sugerem um grupo uniforme. Os Valar não aparecem visualmente, o que está correto, pois a narração apenas os cita como origem.

**Falta do obrigatório:**
- Chegadas separadas em momentos diferentes, cada Istari desembarcando sozinho (o prompt já mostra barcos separados, o que está certo)
- Cores dos Istari: Saruman de branco com cabelo negro, dois Azuis em sea-blue, Radagast em castanho-terra, Gandalf cinza com cajado e o menor
- Saruman deve chegar primeiro e sozinho
- Chegada por mar do Oeste aos Portos Cinzentos, com litoral de terras élficas
- Gandalf com cajado e visivelmente o menor e mais velho na aparência

**Induz ao proibido / contradiz o livro:**
- 'Five small grey ships' sugere que todos os cinco chegam de navios iguais e cinzentos; a ficha deixa a forma dos navios livre, mas a cor cinza uniforme induz à ideia de um mesmo grupo, e as cores dos Istari não aparecem
- 'Each alone, each with one small cloaked old traveller' está correto quanto à solidão, mas não distingue as cores nem a ordem de chegada (Saruman primeiro)
- Ausência de cajado e de qualquer marca visual de Gandalf ou dos Azuis deixa a cena genérica

**Sem ficha:** Círdan (fundo), Havres Gris (Portos Cinzentos) (fundo)

Prompt original:
```
The five wizards coming from the West: five small grey ships sailing east across a wide calm sea at dawn, far apart from one another at different distances, each alone, each with one small cloaked old traveller; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Five separate moments of arrival along a western shore at dawn, seen from a low grassy cliff above a wide calm grey-blue sea: at different points along the coast and at different distances, five small lone boats or figures arrive one at a time, never together. First, far out on the water, a single slender white-robed figure with dark hair steps from a small boat onto the pale sand, seen from behind. Further along, a robed figure in sea-blue cloth stands alone on a rocky spit. Later, another sea-blue figure lands at a distant cove. Near the shore, a stooped figure in earthen brown cloak stands among grass and birds, seen in profile with hood up. Last and smallest, a grey-cloaked old traveller leaning on a long staff climbs a dune alone, the least tall of them, with a faint red glow of a ring on his hand. Far beyond the coast, faint pale towers of the Grey Havens glimmer under a rising sun, and a distant, luminous silhouette of the Valar, unclad and without face, rests high above the horizon among light clouds. No close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
