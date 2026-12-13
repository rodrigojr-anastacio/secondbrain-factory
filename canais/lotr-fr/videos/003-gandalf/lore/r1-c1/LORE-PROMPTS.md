# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 60 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.018 · 12/12/2026 21:16 · `tools/lore_check.py prompts`
- Resultado: passa 2 · corrigir 7 · bloqueio 1
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Meneltarma
- Fichas recomendadas (entidade só de fundo, não bloqueia): Armenelos, Ilúvatar, Meneltarma, Sauron

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I073 | 4 | corrigir | ar-pharazon, numenor, valar | Pavilhão e trono de Ar-Pharazôn no alto de um morro em Umbar, com tendas azuis, douradas e brancas em volta como um campo de flores, ausentes do prompt; Sauron vindo sozinho e sem batalha; o prompt o coloca como conselheiro encapuzado sussurrando, sem marcar que se humilha e entra como refém; Cena não se passa no trono de Númenor: a narração fala de três anos após a chegada em Umbar, mas o prompt situa em 'golden throne hall' sem indicar Umbar ou o contexto de refém; Salão de trono dourado genérico sugere palácio de fantasia, não a geografia de Umbar nem Armenelos descrita na ficha de Númenor; Narração cita 'la terre des dieux pourrait être conquise' (Aman), mas o prompt não mostra o mar nem Aman; a cena não deve sugerir Sauron em batalha ou acorrentado |
| I074 | 6 | corrigir | ar-pharazon, numenor, sauron, valar, valinor | Armenelos, a cidade do monte, deve aparecer como cidade dourada de pedra com torres, conforme a ficha numenor, e não branca; O templo de Sauron deve ser descrito como construção circular na base, de paredes muito grossas, conforme o Akallabêth citado na ficha numenor; 'White city' contradiz 'Armenelos the Golden' (ficha numenor); a cor dourada é a canônica; 'Dark domed temple' com cúpula evoca o templo romano (Panteão), proibido pela ficha; o texto não fala de cúpula, só de base circular e muros espessos; O prompt não indica Númenor nem a época (Segunda Era, antes da Queda), e a narração fala de Sauron como conselheiro do rei: a cena deve deixar claro que é Armenelos em Númenor |
| I075 | 6 | corrigir | ar-pharazon, numenor, sauron, valinor | Ar-Pharazôn não aparece no prompt: a frota é de Númenor, mas o prompt não diz de quem é a armada nem mostra o rei (pode ser só a frota, desde que o texto diga); Cor do céu e luz: 'red sky' é coerente com o clima, mas a ficha não pede, então é livre; porém falta o elemento de Aman ao fundo (as Pelóri altas e a planície de Valinor) para ancorar 'cap à l'ouest, vers Aman'; Bandeiras douradas e negras (golden and black), como o livro diz para a frota final; Prompt diz 'sails of gold and black' sem indicar bandeiras; aceitável, mas a cena pode sugerir batalha se não marcar a viagem pacífica; Narração diz 'vencer os deuses' (intenção); o prompt não deve mostrar combate nem Sauron, o que está correto |
| I076 | 5 | corrigir | gwaihir, numenor, valar | Montanha alta e íngreme isolada no centro da ilha (Meneltarma), com cume aberto e sem templo; Cidade de pedra branca com torres no monte junto à montanha (Armenelos), no lugar de 'small towns'; Navios grandes no porto, para a frota de Númenor; Nuvens em forma de águia com as asas abertas de norte a sul, como a Queda descreve; 'Small towns below' contradiz a ficha: Númenor tem grandes cidades de pedra com torres, não vilarejos; 'Green island' e forma redonda não casam com a ilha em estrela de cinco pontas vista de cima; a ficha pede o contorno de estrela se a ilha aparecer inteira; Narração: 'le roi' é Ar-Pharazôn (ficha ar-pharazon), mas a cena não o mostra; não é preciso incluí-lo, e não cabe colocá-lo em pose de herói; Nuvens-águia citadas no texto ligam-se aos Valar (Seigneurs de l'Ouest), não a Gwaihir: não usar a ficha gwaihir para estas nuvens |
| I077 | 9 | passa | manwe, taniquetil, valar | — |
| I078 | 4 | corrigir | numenor, taniquetil, valar | Ilha de Númenor com contorno de estrela de cinco pontas, que é a forma canônica vista de cima; Meneltarma: montanha alta e íngreme no centro da ilha, com cume aberto e sem templo, que é o alvo da onda; Armenelos, cidade de pedra com torres num monte junto à montanha, e portos com grandes navios; Onda verde e fria coroada de espuma subindo pela encosta da montanha (o prompt mostra só ondas caindo no abismo); Nuvens em forma de águia no céu, como no relato da Queda; Ilha afundando junto com a frota, e não apenas o abismo no mar; Ao omitir a ilha, o gerador tende a pintar um oceano vazio ou um abismo genérico, o que pode ser lido como Atlântida de Platão (anéis concêntricos), proibida na ficha |
| I079 | 7 | bloqueio | numenor, taniquetil, valar | Na Queda, o abismo aberto no mar que engole a frota (ou pelo menos uma fenda escura na água); A montanha deve ser identificada como Meneltarma: íngreme, nua, sem neve, com o cume aberto e sem templo; Contorno de ilha em estrela de cinco pontas, pelo menos sugerido ao longe; A montanha 'sacred' sem nome pode ser lida como Taniquetil (Holy Mountain, cume de neve); o prompt não pode sugerir neve nem pico branco; 'Sacred' pode levar a um templo no cume; a ficha de Númenor proíbe qualquer construção no topo do Meneltarma |
| I080 | 7 | corrigir | barad-dur, derniere-alliance, sauron | Coroa de ferro e pináculos cruéis no topo da torre de Barad-dûr (obrigatório da ficha, não descrito no prompt); Estandartes e hoste de elfos e homens descritos de forma concreta (já presentes, mas genéricos); A frase 'not a thin spiky film tower' cita a forma do filme como referência, o que pode confundir o gerador; é melhor descrever diretamente a torre canônica; Sauron aparece só na narração; o prompt não deve sugerir sua figura nem o Olho entre chifres |
| I081 | 6 | corrigir | barad-dur, derniere-alliance, sauron | Barad-dûr visível como fortaleza negra colossal com pináculos e coroa de ferro (o prompt mostra só uma encosta fumegante, sem a torre); Hoste de elfos e homens com estandartes diante da torre (ausente); Sauron, se aparecer, só como presença: sombra ou o Olho de chama vermelha, sem rosto; Isildur como homem alto (o prompt não indica estatura nem vestimenta de Dúnadan); O prompt mostra Isildur de armadura escura num 'slope of a smoking mountain', o que sugere Orodruin e não Barad-dûr; o cerco é diante da torre negra; 'Dark armour' pode ser lido como armadura de vilão, sem marcar que Isildur é homem livre e não guerreiro sombrio; A descrição de 'a small plain gold ring' está correta (Anel liso de ouro), mas a cena não mostra o toco do punho de Narsil visualmente claro: 'hilt-shard' está presente, ok, porém sem a espada quebrada como referência; A narração diz que Isildur corta o Anel da mão de Sauron, e a cena não mostra Sauron nem a mão dele; fica ambígua a origem do anel |
| I082 | 8 | passa | anneau-unique | — |

## Cena I073 · corrigir (4/10)

Acerta o Ar-Pharazôn dourado, de costas e sem rosto, e o estilo do canal. Falha por não usar o cenário canônico de Umbar (pavilhão no morro, tendas em campo de flores) e por não deixar claro que Sauron vem sozinho, se humilha e é refém, não conselheiro de palácio; a ficha de Ar-Pharazôn e a de Sauron exigem isso.

**Falta do obrigatório:**
- Pavilhão e trono de Ar-Pharazôn no alto de um morro em Umbar, com tendas azuis, douradas e brancas em volta como um campo de flores, ausentes do prompt
- Sauron vindo sozinho e sem batalha; o prompt o coloca como conselheiro encapuzado sussurrando, sem marcar que se humilha e entra como refém
- Cena não se passa no trono de Númenor: a narração fala de três anos após a chegada em Umbar, mas o prompt situa em 'golden throne hall' sem indicar Umbar ou o contexto de refém

**Induz ao proibido / contradiz o livro:**
- Salão de trono dourado genérico sugere palácio de fantasia, não a geografia de Umbar nem Armenelos descrita na ficha de Númenor
- Narração cita 'la terre des dieux pourrait être conquise' (Aman), mas o prompt não mostra o mar nem Aman; a cena não deve sugerir Sauron em batalha ou acorrentado

**Sem ficha:** Sauron (fundo)

Prompt original:
```
In a dim golden throne hall, a hooded dark counsellor leans to whisper beside Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from behind or far away, face not visible on his throne, both seen from behind, long shadows; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
At Umbar, on a high hill under a wide sky, a pavilion and a golden throne stand at the crest; Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, sits on the throne seen from behind, face not visible. Around the hill, tents of blue, gold and white are spread like a field of tall flowers. Below, a single hooded dark figure, small and seen from behind, walks alone up the slope, unarmed, without any host or battle behind him; the figure kneels before the throne in a humbled posture. Long evening shadows, warm golden light from the low sun. No close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness.
```

## Cena I074 · corrigir (6/10)

Está certo o monte com o templo de Sauron sobre a cidade de Armenelos, como o Akallabêth descreve. Está errado usar cidade branca e cúpula de templo clássico: a ficha numenor dá Armenelos como dourada e o templo como construção circular de muros espessos, sem cúpula descrita. Sauron, o rei e os Valar não aparecem, o que é livre.

**Falta do obrigatório:**
- Armenelos, a cidade do monte, deve aparecer como cidade dourada de pedra com torres, conforme a ficha numenor, e não branca
- O templo de Sauron deve ser descrito como construção circular na base, de paredes muito grossas, conforme o Akallabêth citado na ficha numenor

**Induz ao proibido / contradiz o livro:**
- 'White city' contradiz 'Armenelos the Golden' (ficha numenor); a cor dourada é a canônica
- 'Dark domed temple' com cúpula evoca o templo romano (Panteão), proibido pela ficha; o texto não fala de cúpula, só de base circular e muros espessos
- O prompt não indica Númenor nem a época (Segunda Era, antes da Queda), e a narração fala de Sauron como conselheiro do rei: a cena deve deixar claro que é Armenelos em Númenor

Prompt original:
```
A huge dark domed temple of black stone on a hill above a white city, thick smoke rising from its roof into a dark sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A vast circular temple of black stone with very thick walls and flat battlemented top, standing on a high hill above the golden-stone city of Armenelos on the island of Númenor, its towers and terraces of gold-tinged stone climbing the slope, thick dark smoke rising from the temple roof into a heavy dark sky, distant view with tiny hooded figures seen from behind, no Greek or Roman columns, no dome, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I075 · corrigir (6/10)

Acerta a frota com mastros como floresta sobre as colinas e velas douradas e negras, que é o que o livro diz (Akallabêth). Falta ancorar a cena em Númenor ou no mar rumo a Aman, citando as Pelóri de Valinor ao fundo, e deixar claro que a armada é de Ar-Pharazôn, sem mostrá-lo em combate.

**Falta do obrigatório:**
- Ar-Pharazôn não aparece no prompt: a frota é de Númenor, mas o prompt não diz de quem é a armada nem mostra o rei (pode ser só a frota, desde que o texto diga)
- Cor do céu e luz: 'red sky' é coerente com o clima, mas a ficha não pede, então é livre; porém falta o elemento de Aman ao fundo (as Pelóri altas e a planície de Valinor) para ancorar 'cap à l'ouest, vers Aman'
- Bandeiras douradas e negras (golden and black), como o livro diz para a frota final

**Induz ao proibido / contradiz o livro:**
- Prompt diz 'sails of gold and black' sem indicar bandeiras; aceitável, mas a cena pode sugerir batalha se não marcar a viagem pacífica
- Narração diz 'vencer os deuses' (intenção); o prompt não deve mostrar combate nem Sauron, o que está correto

Prompt original:
```
An immense armada sailing west under a red sky, so many ships that their masts look like a forest upon the hills, sails of gold and black; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
An immense armada of Númenor sailing west across the Great Sea under a red and smoldering sky, so many ships that their masts rise like a forest over the hills of the coast, hulls of dark timber, sails of gold and black, banners golden and black streaming in the wind; far to the west on the horizon, the high white-capped walls of the Pelóri mountains of Valinor rising above the sea; figures small and distant, seen from behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I076 · corrigir (5/10)

Acerta nas nuvens-águia vermelhas ao pôr do sol, que seguem Akallabêth (a nuvem em forma de águia com asas abertas ao norte e ao sul), e no estilo pictórico sem rosto. Erra ao trocar Númenor por uma ilha verde com vilarejos: a ficha pede a montanha central (Meneltarma) e cidades de pedra com torres (Armenelos), além da frota no porto. Gwaihir não entra nesta cena: as águias são nuvens, não as Grandes Águias.

**Falta do obrigatório:**
- Montanha alta e íngreme isolada no centro da ilha (Meneltarma), com cume aberto e sem templo
- Cidade de pedra branca com torres no monte junto à montanha (Armenelos), no lugar de 'small towns'
- Navios grandes no porto, para a frota de Númenor
- Nuvens em forma de águia com as asas abertas de norte a sul, como a Queda descreve

**Induz ao proibido / contradiz o livro:**
- 'Small towns below' contradiz a ficha: Númenor tem grandes cidades de pedra com torres, não vilarejos
- 'Green island' e forma redonda não casam com a ilha em estrela de cinco pontas vista de cima; a ficha pede o contorno de estrela se a ilha aparecer inteira
- Narração: 'le roi' é Ar-Pharazôn (ficha ar-pharazon), mas a cena não o mostra; não é preciso incluí-lo, e não cabe colocá-lo em pose de herói
- Nuvens-águia citadas no texto ligam-se aos Valar (Seigneurs de l'Ouest), não a Gwaihir: não usar a ficha gwaihir para estas nuvens

**Sem ficha:** Armenelos (fundo), Meneltarma (fundo)

Prompt original:
```
Over a green island at sunset, enormous clouds shaped like great eagles with wings spread across the whole sky, lit red by the setting sun, small towns below; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Sunset over the island of Númenor seen from the open sea, the land rising in a wide spread of green and grey hills; at its centre a tall, steep, isolated mountain, the Meneltarma, its summit bare and open to the sky with no temple or building on it; on a hill beside the mountain, a fair city of white stone with tall towers and terraced streets, Armenelos; great ships with masts like a forest at the harbour; enormous clouds shaped like eagles with wings spread wide from north to south across the whole sky, lit red by the setting sun; figures small and distant, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I077 · passa (9/10)

Manwë está bem descrito pela ficha: manto azul, cetro de safira, águias ao redor, figura distante de costas, sem rosto em close e sem raio, então sem pose de Zeus. O cume nevado acima das nuvens condiz com o Taniquetil, que foi incluído como entidade mesmo sem ser nomeado no prompt. A luz que desce das estrelas representa Ilúvatar sem figurá-lo, como manda a ficha de Valar. A cena mostra só Manwë, e o texto fala dos Valar como grupo, o que está dentro do que a cena pode mostrar.

## Cena I078 · corrigir (4/10)

Certo: o abismo no mar, a frota tombando e a ausência de rosto em primeiro plano seguem o relato da Queda (Akallabêth). Errado: o prompt não descreve Númenor (ilha em estrela, Meneltarma, Armenelos, onda verde e espumante), então o gerador não tem como reconhecer o lugar. A detecção de 'taniquetil' é um engano: 'montagne sacrée' da narração é o Meneltarma de Númenor, não o Taniquetil, e o prompt não mostra Taniquetil nem os Valar.

**Falta do obrigatório:**
- Ilha de Númenor com contorno de estrela de cinco pontas, que é a forma canônica vista de cima
- Meneltarma: montanha alta e íngreme no centro da ilha, com cume aberto e sem templo, que é o alvo da onda
- Armenelos, cidade de pedra com torres num monte junto à montanha, e portos com grandes navios
- Onda verde e fria coroada de espuma subindo pela encosta da montanha (o prompt mostra só ondas caindo no abismo)
- Nuvens em forma de águia no céu, como no relato da Queda
- Ilha afundando junto com a frota, e não apenas o abismo no mar

**Induz ao proibido / contradiz o livro:**
- Ao omitir a ilha, o gerador tende a pintar um oceano vazio ou um abismo genérico, o que pode ser lido como Atlântida de Platão (anéis concêntricos), proibida na ficha

Prompt original:
```
A great chasm opening in the middle of the ocean, a vast fleet of ships tilting and falling into it, waters roaring down, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Seen from far away and high above, the island of Númenor shaped like a five-pointed star lies on the Great Sea, with a tall, steep mountain rising at its centre, the Meneltarma, its summit open to the sky and bare of any temple. On a hill beside the mountain stands the white and golden city of Armenelos, with terraced walls, towers and harbours full of great ships with golden and black sails. In the middle of the ocean a vast chasm opens, dark and deep, and the waters pour roaring down into it while a fleet of ships tilts and falls into the abyss. Above, a cloud shaped like a great eagle spreads its wings over the sky. From the sea a huge wave, green and cold and crowned with white foam, rises and climbs the slopes of the sacred mountain. Romantic 19th-century oil painting, dramatic light, no close-up of any face, figures tiny or absent, no bodies in the water, no text, no letters, no frame, no blood, no film or actor likeness.
```

## Cena I079 · bloqueio (7/10)

Acerto: a onda verde, fria e coroada de espuma subindo a encosta de uma montanha isolada, com céu de tempestade, segue a descrição do Akallabêth, e o prompt não mostra rostos. Falta o abismo que engole a frota e falta nomear o Meneltarma como a montanha de Númenor, para não confundir com Taniquetil, que é a montanha branca de Aman.

**Falta do obrigatório:**
- Na Queda, o abismo aberto no mar que engole a frota (ou pelo menos uma fenda escura na água)
- A montanha deve ser identificada como Meneltarma: íngreme, nua, sem neve, com o cume aberto e sem templo
- Contorno de ilha em estrela de cinco pontas, pelo menos sugerido ao longe

**Induz ao proibido / contradiz o livro:**
- A montanha 'sacred' sem nome pode ser lida como Taniquetil (Holy Mountain, cume de neve); o prompt não pode sugerir neve nem pico branco
- 'Sacred' pode levar a um templo no cume; a ficha de Númenor proíbe qualquer construção no topo do Meneltarma

**Sem ficha:** Ilúvatar (fundo), Meneltarma

Prompt original:
```
A huge wave, green and cold and plumed with foam, climbing the slopes of a lone tall sacred mountain on an island under a dark storm sky, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A huge green and cold wave crowned with white foam climbing the steep bare slopes of Meneltarma, the lone tall mountain at the centre of the island of Númenor, its summit open to the sky with no temple or building on it, seen from far away across the sea; in the sea beside the island a vast dark abyss opens in the water with the fleets of ships sinking into it, their masts like a forest; the island seen at a distance with the outline of a five-pointed star, white stone towers of Armenelos on a hill near the mountain; above, a brooding storm sky with clouds shaped like great eagles spreading their wings to north and south; no snow on the mountain; figures tiny or absent, no close-up of any face; romantic 19th-century oil painting, dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I080 · corrigir (7/10)

O prompt acerta a hoste de elfos e homens com estandartes diante da torre negra, como manda a ficha da Última Aliança, e não mostra combate nem rostos. Falta descrever o obrigatório de Barad-dûr: a torre colossal com pináculos cruéis e a coroa de ferro no topo, que a ficha exige.

**Falta do obrigatório:**
- Coroa de ferro e pináculos cruéis no topo da torre de Barad-dûr (obrigatório da ficha, não descrito no prompt)
- Estandartes e hoste de elfos e homens descritos de forma concreta (já presentes, mas genéricos)

**Induz ao proibido / contradiz o livro:**
- A frase 'not a thin spiky film tower' cita a forma do filme como referência, o que pode confundir o gerador; é melhor descrever diretamente a torre canônica
- Sauron aparece só na narração; o prompt não deve sugerir sua figura nem o Olho entre chifres

Prompt original:
```
The siege of a black fortress: a great host of elves and men with tall banners camped on an ash plain before Barad-dûr, an immense black iron-and-stone fortress tower with many battlements on a spur of dark mountains, under ash-grey skies (not a thin spiky film tower), seen from far away, no fighting shown; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A siege of a black fortress: a great host of tall elves and men with long banners camped on a grey plain of ash before Barad-dûr, an immense black iron-and-stone fortress with many towers and battlements, its cruel pinnacles rising to a crown of iron on the topmost tower, the whole fortress wrapped in shadow and cloud on a spur of dark mountains, under ash-grey skies; seen from far away, no fighting shown, no figure of Sauron; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I081 · corrigir (6/10)

Acerta ao usar o toco do punho de Narsil e o Anel liso de ouro, sem close de rosto e sem sangue, conforme a ficha da Última Aliança. Falha ao situar a cena numa encosta fumegante, sem a fortaleza de Barad-dûr e sem a hoste de elfos e homens que o cerco exige; a ficha de Barad-dûr pede a torre negra com coroa de ferro como elemento visível.

**Falta do obrigatório:**
- Barad-dûr visível como fortaleza negra colossal com pináculos e coroa de ferro (o prompt mostra só uma encosta fumegante, sem a torre)
- Hoste de elfos e homens com estandartes diante da torre (ausente)
- Sauron, se aparecer, só como presença: sombra ou o Olho de chama vermelha, sem rosto
- Isildur como homem alto (o prompt não indica estatura nem vestimenta de Dúnadan)

**Induz ao proibido / contradiz o livro:**
- O prompt mostra Isildur de armadura escura num 'slope of a smoking mountain', o que sugere Orodruin e não Barad-dûr; o cerco é diante da torre negra
- 'Dark armour' pode ser lido como armadura de vilão, sem marcar que Isildur é homem livre e não guerreiro sombrio
- A descrição de 'a small plain gold ring' está correta (Anel liso de ouro), mas a cena não mostra o toco do punho de Narsil visualmente claro: 'hilt-shard' está presente, ok, porém sem a espada quebrada como referência
- A narração diz que Isildur corta o Anel da mão de Sauron, e a cena não mostra Sauron nem a mão dele; fica ambígua a origem do anel

Prompt original:
```
A man in dark armour seen from behind on a slope of a smoking mountain, holding the hilt-shard of a broken sword in one hand and looking down at a small plain gold ring in his other hand; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A lone man of Númenor seen from behind, tall and unhelmeted, in a plain grey cloak, standing on a grey ash-covered plain before the colossal black fortress of Barad-dûr, its many black towers with jagged pinnacles and an iron crown on the highest tower, wrapped in dark clouds; a host of Elves and Men with banners in the distance on the ash plain; he holds the broken hilt-shard of a sword in one hand and looks down at a small plain gold ring resting in his other palm; a faint red flicker of light far up in the tower; no close-up of any face; no Sauron figure visible; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I082 · passa (8/10)

O prompt mostra um anel de ouro liso, sem pedra e sem gravação visível, como pede a ficha anneau-unique, e não há rosto nem elemento de filme. A cena é abstrata e a narração é metafórica, então não há contradição com o livro; o anel na mão é coerente com a ideia de que ele 'mudou de mão'.
