# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-sonnet-5-5` (API) · custo US$ 0.152 · 12/12/2026 21:44 · `tools/lore_check.py prompts`
- Resultado: passa 0 · corrigir 4 · bloqueio 2
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Meneltarma, Sting (Ferroada), a lâmina élfica de Bilbo
- Fichas recomendadas (entidade só de fundo, não bloqueia): Montanhas Sombrias (Misty Mountains), Tombs of the Kings (Númenor), Túneis dos orcs / Gollum e o lago subterrâneo

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I079 | 6 | bloqueio | numenor, taniquetil, valar | Contorno da ilha em estrela de cinco pontas (a cena é vista de longe, mas a forma da ilha não aparece); Cidades de pedra com torres (Armenelos, portos) e grandes navios, ou o abismo engolindo a frota; Descrição visual dos túmulos dos reis ao pé da montanha; O prompt nomeia os túmulos mas não descreve a ilha como estrela; a vista de longe pode virar uma ilha redonda genérica; Risco de a onda e a vaga virarem afogados ou corpos em destaque, caso se acrescentem figuras sem cuidado |
| I084 | 5 | corrigir | cirdan, istari, mithlond, valar | Cores distintas dos cinco: branco (Saruman), castanho-terra (Radagast), dois azul-mar (Ithryn Luin), cinza (Gandalf, o menor, com cajado); Chegada pelos Portos Cinzentos: costa com golfo/firth estreito e montanhas, e não mar aberto sem terra; Chegadas em momentos diferentes (Saruman sozinho e primeiro), não cinco navios no mesmo quadro; Velhos de forma humana: barcos pequenos com um viajante idoso e encapuzado cada, sem rostos; Cinco navios todos cinzentos e viajantes anônimos: não distingue os Istari pelas cores do cânone nem Gandalf (menor, com cajado); Cinco navios no mesmo mar ao mesmo tempo contradiz 'landings' em 'different times' e 'Saruman came first and he came alone'; Mar aberto sem terra à vista, que a ficha de Mithlond proíbe para o porto |
| I088 | 7 | corrigir | gandalf, mithlond, narya | Mithlond: braço de mar longo e estreito (firth) com montanhas ao redor, paleta cinza/prateada e tom melancólico; Mithlond: casas baixas de pedra cinzenta no porto, em vez de apenas o cais; Gandalf: sobrancelhas espessas saindo além da aba do chapéu; Gandalf: barba branca longa até a cintura (no prompt, só 'visible at the side'); Céu de alvorecer cinza baixo está dentro do livre, mas as colinas verdes e a estrada sinuosa não situam o porto no golfo de Lhûn com montanhas; Cena confunde o ritmo narrativo: 'one hand closed with no ring visible' está correto (Narya oculto, UT: 'kept it ever secret'), mas falta indicar que o chapéu é azul sem ambiguidade de cor em luz cinza |
| I092 | 7 | corrigir | conseil-blanc, dol-guldur, gandalf, mirkwood, sauron | Gandalf: sobrancelhas espessas saindo além da aba do chapéu (não visíveis de costas, mas a barba e o cachecol estão ok); Dol Guldur: fortaleza claramente descrita (muralhas e torres de pedra escura) sobre a colina, além das covas; Mirkwood: luz esverdeada fraca, troncos retorcidos com hera e líquen, ainda que seja só o fundo sul; Cena mostra só Gandalf nas covas, mas a narração cita o Conselho Branco no ano seguinte (2851); sem problema se não mostrar o conselho, porém a cena não deve sugerir outros membros; Risco de a 'sombra viva' virar figura ou olho; o prompt já nega olho/figura/chama, o que é fiel à ficha de Sauron (Terceira Era: só presença); Cena mistura exterior (colina, floresta) e interior (covas) numa mesma imagem, o que confunde o gerador e pode gerar castelo gótico ou ruína élfica elegante |
| I100 | 6 | bloqueio | hobbits | Sting: o prompt diz só 'small elvish blade', sem descrever a lâmina curta, ou melhor, faca élfica que brilha em azul perto de orcs (aqui sem orcs, então sem brilho); precisa ser curta, como uma espada pequena de folha de salgueiro, e não uma espada de homem; Rosto bondoso e proporção rechonchuda de hobbit: o prompt cita só altura e cabelo, e não a barriga ou compleição robusta; Sem barba: não declarado (rosto de costas, mas vale deixar explícito); Pés: está certo (descalços, peludos); Casaco verde e colete amarelo: a ficha dá verde e amarelo como cores típicas dos hobbits, então tudo bem. Mas no túnel Bilbo está de roupa de viagem, sem nada de 'mochila' ou capuz (o capuz e a capa emprestados dos anões ficam em outro momento); sem problema grave; 'Three feet tall': aceitável, a ficha dá 2 a 4 pés; Elfo: 'small elvish blade' pode induzir um punhal de fantasia ornamentado; descreva como lâmina curta simples; 'Lost in pitch darkness… no light ahead, only the faintest gleam': a cena em si é fiel (Bilbo no escuro após bater a cabeça, tateando a parede, com Sting na mão), mas a luz 'faintest gleam on the wet rock' é livre, sem brilho azul de Sting (livro: Sting só brilha quando há orcs por perto) |
| I112 | 5 | corrigir | isengard, istari, orthanc, saroumane, sauron | Saruman: vestes que cintilam e mudam de cor ("of many colours") em 3018, não branco liso; anel no dedo; Saruman: mechas negras de cabelo e barba perto dos lábios e das orelhas; Orthanc: pedra negra brilhante como molhada, faces facetadas com arestas vivas; Orthanc: quatro pilares fundidos que se abrem em quatro chifres no topo, com plataforma de pedra polida; muitas janelas altas e fundas; Isengard: muralha circular de rocha negra e planície em tigela com colunas e poços, visíveis pela janela; nada verde; Sala de estudo: nada exigido pelas fichas além do anel e dos palantír; o palantír é livre mas não deve ser crido como obrigatório; Torre descrita só como "four fused black piers", sem chifres, brilho nem faces facetadas: o gerador tende a devolver a torre do filme ou uma torre qualquer; Saruman em "white robes with long white hair and beard": figurino do filme (túnica branca lisa, barba toda branca); o livro pede mechas negras e, em 3018, vestes cambiantes; Contexto temporal (menção ao "não" de 2851 no Conselho Branco) é anterior à ruptura, mas a cena mostra Orthanc com diagramas de anéis, o que combina com o Saruman estudioso de c. 2951-3018; a veste branca lisa só cabe antes da traição, e a ficha pede cuidado com a época; Cabelo e barba brancos puros contradizem a ficha (mechas negras) |

## Cena I079 · bloqueio (6/10)

A ficha de Númenor confere com o prompt: Meneltarma alta, íngreme e isolada no centro, cume aberto sem templo, e onda verde, fria e coroada de espuma, como em 'the mounting wave, green and cold and plumed with foam'. Falta mostrar o que a ficha pede como obrigatório (ilha em estrela, torres e cidade, frota ou abismo), e a montanha sagrada não tem ficha própria no índice (Meneltarma está só dentro da ficha de Númenor, que a descreve bem; por isso foi para sem_ficha com central=true, mas não bloqueia, pois a ficha de Númenor cobre a descrição). As entidades taniquetil e valar detectadas pelo nome não pertencem à cena: Taniquetil e os Valar não aparecem, e Ilúvatar nunca é figurado.

**Falta do obrigatório:**
- Contorno da ilha em estrela de cinco pontas (a cena é vista de longe, mas a forma da ilha não aparece)
- Cidades de pedra com torres (Armenelos, portos) e grandes navios, ou o abismo engolindo a frota
- Descrição visual dos túmulos dos reis ao pé da montanha

**Induz ao proibido / contradiz o livro:**
- O prompt nomeia os túmulos mas não descreve a ilha como estrela; a vista de longe pode virar uma ilha redonda genérica
- Risco de a onda e a vaga virarem afogados ou corpos em destaque, caso se acrescentem figuras sem cuidado

**Sem ficha:** Meneltarma, Tombs of the Kings (Númenor) (fundo)

Prompt original:
```
The Meneltarma, the tombs of the kings at its feet, a lone tall steep mountain with a bare open summit and no building, at the centre of an island, as a huge wave, green and cold and plumed with foam, climbs its slopes under a dark storm sky, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The Meneltarma, the Pillar of Heaven, a lone tall steep mountain with a bare, open, unroofed summit and no building of any kind, rising at the centre of a five-pointed star-shaped island in the Great Sea, seen from far away; at its feet the low stone tombs of the kings, and on a hill nearby the pale stone city of Armenelos with slender towers; in the distance a great fleet with golden and black sails is being drawn down into a vast chasm opening in the sea; a huge wave, green and cold and plumed with white foam, climbs the island's slopes and the mountain's flanks under a dark, churning storm sky with a cloud shaped like an eagle with spread wings; tiny distant figures at most, no close-up of any face, no drowned bodies shown; romantic 19th-century oil painting, dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I084 · corrigir (5/10)

O prompt acerta no estilo, na chegada separada por mar a leste, nos viajantes encapuzados sem rosto e nos navios cinzentos élficos. Mas mostra os cinco juntos no mesmo mar, ao mesmo tempo, o que contradiz a ficha de Istari (chegadas em momentos diferentes, Saruman sozinho e primeiro). Também não distingue as cores dos mantos e não mostra os Portos Cinzentos. Corrigi para um único navio de Saruman chegando primeiro aos Portos, com os outros quatro apenas insinuados como chegadas futuras, sem aparecerem no quadro.

**Falta do obrigatório:**
- Cores distintas dos cinco: branco (Saruman), castanho-terra (Radagast), dois azul-mar (Ithryn Luin), cinza (Gandalf, o menor, com cajado)
- Chegada pelos Portos Cinzentos: costa com golfo/firth estreito e montanhas, e não mar aberto sem terra
- Chegadas em momentos diferentes (Saruman sozinho e primeiro), não cinco navios no mesmo quadro
- Velhos de forma humana: barcos pequenos com um viajante idoso e encapuzado cada, sem rostos

**Induz ao proibido / contradiz o livro:**
- Cinco navios todos cinzentos e viajantes anônimos: não distingue os Istari pelas cores do cânone nem Gandalf (menor, com cajado)
- Cinco navios no mesmo mar ao mesmo tempo contradiz 'landings' em 'different times' e 'Saruman came first and he came alone'
- Mar aberto sem terra à vista, que a ficha de Mithlond proíbe para o porto

Prompt original:
```
The five wizards coming from the West: five small grey ships sailing east across a wide calm sea at dawn, far apart from one another at different distances, each alone, each with one small cloaked old traveller; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Saruman, the first of the five wizards, arriving alone from the West: a single small grey elven ship gliding east at dawn up a long narrow grey firth between low dark mountains toward the Grey Havens, a modest elven harbour of low grey stone quays and a few moored grey ships in the distance, soft silver and pearl light, calm water; on the deck one small old traveller in a white robe with a hood, seen from behind, a few strands of raven-black hair under the hood, no close-up of any face, no staff of power, no display of magic; a tall bearded elf lord waits far off on the quay as a tiny figure; empty open sea behind the ship, with no other ships at sea; romantic 19th-century oil painting, Claude Lorrain and Thomas Cole style, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I088 · corrigir (7/10)

O figurino do Gandalf cinzento está fiel à ficha (chapéu azul pontudo, capa cinza, cachecol prateado, botas enormes) e o anel oculto na mão fechada respeita a ficha de Narya (c. TA 1000, ainda em segredo). Falta ancorar Mithlond como porto à beira de um firth longo e estreito com montanhas, com casas baixas de pedra cinzenta, além de reforçar as sobrancelhas e a barba até a cintura; Gandalf deve estar de cinza e chegando/partindo sem navio branco.

**Falta do obrigatório:**
- Mithlond: braço de mar longo e estreito (firth) com montanhas ao redor, paleta cinza/prateada e tom melancólico
- Mithlond: casas baixas de pedra cinzenta no porto, em vez de apenas o cais
- Gandalf: sobrancelhas espessas saindo além da aba do chapéu
- Gandalf: barba branca longa até a cintura (no prompt, só 'visible at the side')

**Induz ao proibido / contradiz o livro:**
- Céu de alvorecer cinza baixo está dentro do livre, mas as colinas verdes e a estrada sinuosa não situam o porto no golfo de Lhûn com montanhas
- Cena confunde o ritmo narrativo: 'one hand closed with no ring visible' está correto (Narya oculto, UT: 'kept it ever secret'), mas falta indicar que o chapéu é azul sem ambiguidade de cor em luz cinza

Prompt original:
```
Gandalf the Grey, a small old man seen from behind and in profile, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a plain wooden staff, face not visible, walking away from the Grey Havens along a pale grey stone quay with grey-sailed ships at anchor, then up a winding road into green hills under a low grey dawn sky, one hand closed at his side with no ring visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gandalf the Grey, a small old man seen from behind and in profile, his tall pointed blue hat with a wide brim clearly blue even in the grey light, bushy white eyebrows jutting out beyond the brim, long grey cloak, silver scarf, long white beard hanging down to his waist visible at the side, immense black boots, leaning on a plain wooden staff, face hidden, walking away from the Grey Havens along a pale grey stone quay; behind him the elven haven of Mithlond on a long narrow grey firth enclosed by dark misty mountains, low houses and warehouses of grey stone, several grey-sailed elven ships at anchor on silvery water; he climbs a winding road up into green hills under a low grey dawn sky, one hand closed at his side with no ring visible, melancholy silver-grey palette; no white marble city, no Mediterranean sun, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I092 · corrigir (7/10)

O figurino de Gandalf Cinzento está fiel à ficha (chapéu azul, capa cinza, cachecol prateado, barba branca, botas enormes, de costas) e Sauron aparece só como sombra viva, como manda a ficha. O problema é o prompt tentar mostrar ao mesmo tempo a colina externa de Dol Guldur e as covas subterrâneas, o que dilui o foco; falta também descrever a pedra e os subterrâneos de forma concreta e evitar a ruína élfica ou o castelo gótico. Corrigi para uma cena interior das covas, com a colina só sugerida por uma fresta distante.

**Falta do obrigatório:**
- Gandalf: sobrancelhas espessas saindo além da aba do chapéu (não visíveis de costas, mas a barba e o cachecol estão ok)
- Dol Guldur: fortaleza claramente descrita (muralhas e torres de pedra escura) sobre a colina, além das covas
- Mirkwood: luz esverdeada fraca, troncos retorcidos com hera e líquen, ainda que seja só o fundo sul

**Induz ao proibido / contradiz o livro:**
- Cena mostra só Gandalf nas covas, mas a narração cita o Conselho Branco no ano seguinte (2851); sem problema se não mostrar o conselho, porém a cena não deve sugerir outros membros
- Risco de a 'sombra viva' virar figura ou olho; o prompt já nega olho/figura/chama, o que é fiel à ficha de Sauron (Terceira Era: só presença)
- Cena mistura exterior (colina, floresta) e interior (covas) numa mesma imagem, o que confunde o gerador e pode gerar castelo gótico ou ruína élfica elegante

Prompt original:
```
Deep in the dark pits beneath Dol Guldur, a fortress on a bare dark hill in the southern part of a gloomy Mirkwood forest, with dark fir trees and a black cloud over the hill, Gandalf the Grey, a small old man seen from behind, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible, stands small in a doorway of rough dark stone facing a vast darkness where a shapeless living shadow stirs, no eye, no figure, no flame; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Deep in the dark pits beneath Dol Guldur, the Hill of Sorcery in southern Mirkwood: a low, rough-hewn passage of black wet stone, cramped and crude, nothing elegant, no curving stairways, no elven ruin, no Gothic castle. Gandalf the Grey, a small old man seen from behind, tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side of his face, immense black boots, leaning on a plain wooden staff, face not visible, stands small in a doorway of rough dark stone facing a vast darkness where a shapeless living shadow stirs and gathers, no eye, no face, no figure, no armor, no flame. Far behind him, through a narrow crack high in the stone, a faint greenish gloom glimpses the bare dark hill under a black cloud and the dark fir trees of southern Mirkwood. Cold, oppressive, dim light, only a faint glimmer on his hat and staff. No close-up of any face; romantic 19th-century oil painting in the manner of Thomas Cole, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I100 · bloqueio (6/10)

A cena é fiel ao livro (Hobbit cap. 5): Bilbo no escuro absoluto, tateando a parede, a lâmina na mão, e a ficha dos hobbits cobre bem pés peludos, altura e cores de roupa. Falta descrever Sting como lâmina curta de folha de salgueiro (sem ficha própria no índice) e reforçar a compleição rechonchuda e o rosto sem barba; é prudente também garantir que a lâmina NÃO brilhe, já que não há orcs por perto, e evitar o visual de filme.

**Falta do obrigatório:**
- Sting: o prompt diz só 'small elvish blade', sem descrever a lâmina curta, ou melhor, faca élfica que brilha em azul perto de orcs (aqui sem orcs, então sem brilho); precisa ser curta, como uma espada pequena de folha de salgueiro, e não uma espada de homem
- Rosto bondoso e proporção rechonchuda de hobbit: o prompt cita só altura e cabelo, e não a barriga ou compleição robusta
- Sem barba: não declarado (rosto de costas, mas vale deixar explícito)
- Pés: está certo (descalços, peludos)

**Induz ao proibido / contradiz o livro:**
- Casaco verde e colete amarelo: a ficha dá verde e amarelo como cores típicas dos hobbits, então tudo bem. Mas no túnel Bilbo está de roupa de viagem, sem nada de 'mochila' ou capuz (o capuz e a capa emprestados dos anões ficam em outro momento); sem problema grave
- 'Three feet tall': aceitável, a ficha dá 2 a 4 pés
- Elfo: 'small elvish blade' pode induzir um punhal de fantasia ornamentado; descreva como lâmina curta simples
- 'Lost in pitch darkness… no light ahead, only the faintest gleam': a cena em si é fiel (Bilbo no escuro após bater a cabeça, tateando a parede, com Sting na mão), mas a luz 'faintest gleam on the wet rock' é livre, sem brilho azul de Sting (livro: Sting só brilha quando há orcs por perto)

**Sem ficha:** Montanhas Sombrias (Misty Mountains) (fundo), Sting (Ferroada), a lâmina élfica de Bilbo, Túneis dos orcs / Gollum e o lago subterrâneo (fundo)

Prompt original:
```
Bilbo Baggins, a small hobbit about three feet tall with curly brown hair and large bare feet covered in curly brown hair, in a green coat and yellow waistcoat, seen from behind, lost in the pitch darkness of a rough stone tunnel deep under the Misty Mountains, groping along the cold wall with one hand, a small elvish blade in the other, no light ahead, only the faintest gleam on the wet rock; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Bilbo Baggins, a small plump hobbit about three feet tall, child-sized but stout and round-bellied, with curly brown hair and large bare feet thickly covered in curly brown hair, no beard, in a worn green coat and yellow waistcoat, seen from behind, lost in the pitch darkness of a rough, unworked stone tunnel deep under the Misty Mountains, groping along the cold wet wall with one hand, holding in the other a short plain leaf-shaped blade no longer than a dagger, dull and unlit, not glowing, no light ahead, only the faintest gleam of damp on the rock; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I112 · corrigir (5/10)

A cena acerta ao esconder o rosto, ao pôr Saruman em Orthanc e ao evitar o cajado do filme, mas a ficha de Saruman exige barba com mechas negras e, nos anos de Orthanc, vestes de muitas cores com anel; túnica branca lisa é o figurino do filme. A ficha de Orthanc exige pedra negra brilhante, quatro chifres e janelas fundas, e a de Isengard, a muralha de rocha negra, colunas e poços, que o prompt apenas nomeia. Como o estudo dentro da torre só mostra o interior, vale incluir uma janela alta que revele o anel de Isengard.

**Falta do obrigatório:**
- Saruman: vestes que cintilam e mudam de cor ("of many colours") em 3018, não branco liso; anel no dedo
- Saruman: mechas negras de cabelo e barba perto dos lábios e das orelhas
- Orthanc: pedra negra brilhante como molhada, faces facetadas com arestas vivas
- Orthanc: quatro pilares fundidos que se abrem em quatro chifres no topo, com plataforma de pedra polida; muitas janelas altas e fundas
- Isengard: muralha circular de rocha negra e planície em tigela com colunas e poços, visíveis pela janela; nada verde
- Sala de estudo: nada exigido pelas fichas além do anel e dos palantír; o palantír é livre mas não deve ser crido como obrigatório

**Induz ao proibido / contradiz o livro:**
- Torre descrita só como "four fused black piers", sem chifres, brilho nem faces facetadas: o gerador tende a devolver a torre do filme ou uma torre qualquer
- Saruman em "white robes with long white hair and beard": figurino do filme (túnica branca lisa, barba toda branca); o livro pede mechas negras e, em 3018, vestes cambiantes
- Contexto temporal (menção ao "não" de 2851 no Conselho Branco) é anterior à ruptura, mas a cena mostra Orthanc com diagramas de anéis, o que combina com o Saruman estudioso de c. 2951-3018; a veste branca lisa só cabe antes da traição, e a ficha pede cuidado com a época
- Cabelo e barba brancos puros contradizem a ficha (mechas negras)

Prompt original:
```
Saruman the White, a tall old wizard in white robes with long white hair and beard, seen from behind or in far profile, face not visible, seen from behind in a high stone study inside Orthanc, the tower of four fused black piers in the ring of Isengard, full of books, scrolls and diagrams of rings by lamplight; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
An old wizard of tall bearing seen from behind and in far profile, hood-less, face not visible, his white hair and beard streaked with strands of black near the ears; he wears a heavy cloak and robes that shimmer and shift in hue between white, silver and faint colours as he moves, and a ring glints on one hand; he stands in a high stone study inside the black tower of Orthanc, its walls of dark polished rock gleaming as if wet, with sharp-edged faceted surfaces and tall deep-set narrow windows like little eyes; the room is crowded with books, scrolls and parchment diagrams of interlocking rings, lit by warm oil lamplight; through one tall window we glimpse the tower's four mighty many-sided black piers fused into one, opening near the summit into four spear-pointed horns, and far below the great circular ring-wall of black rock with a shallow bowl-shaped plain inside, bare of anything green, with rows of marble, copper and iron pillars joined by chains and stone-domed pits breathing smoke; romantic 19th-century oil painting in the manner of Bierstadt and Claude Lorrain, small figure, no close-up of any face; no text, no letters, no frame, no blood, no film or actor likeness, no slender spire with claw crown, no plain smooth white tunic
```
