# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-sonnet-5-5` (API) · custo US$ 0.166 · 12/12/2026 21:39 · `tools/lore_check.py prompts`
- Resultado: passa 0 · corrigir 4 · bloqueio 3
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Ancalagon the Black, Porta da Noite (Door of Night), Umbar
- Fichas recomendadas (entidade só de fundo, não bloqueia): Ancalagon, o Negro, Armenelos, Great Sea (Belegaer), Muralhas do Mundo (Walls of the World), Rio Lhûn / golfo de Lhûn, Umbar, Vazio Atemporal (Timeless Void), Vingilot

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I052 | 6 | bloqueio | earendil, elfes, guerre-colere, gwaihir, thangorodrim, valar | Ancalagon não tem ficha e é o sujeito central da cena: a ficha guerre-colere só o resume (dragão alado negro gigantesco caindo sobre os picos); Thangorodrim: rochedo/precipício na face e planície devastada (Ard-galen/Anfauglith) à frente; o prompt só diz 'darkened northern plain'; Eärendil: navio branco de remos dourados e velas como lua prateada, com o Silmaril preso à testa (o prompt dá só 'white ship' e 'bright flame'); Gwaihir: águias de aparência natural, gigantescas, em tons de águia-real, sem cores fantasiosas; o prompt só diz 'great eagles'; Elfos: figuras altas e esguias, sem barba, em escala pequena; o prompt dá só 'silver armour'; 'a fiery glow beneath' pode virar lava vermelha escorrendo ou cenário de vulcão, o que a ficha de Thangorodrim restringe; 'bright flame' no céu pode sair como fogo ou fênix, em vez do Silmaril branco-dourado de Eärendil; Sem descrição de plumagem, as águias podem sair brancas ou douradas de fênix |
| I053 | 7 | bloqueio | guerre-colere, morgoth | Silmarils incrustados na coroa de ferro (ficha morgoth: coroa de ferro com Silmarils); Contexto da Guerra da Cólera: luz da hoste de Valinor/estandartes brancos ao fundo, sugerida como luz (ficha guerre-colere); Descrição visual da Porta da Noite como portal escuro nas muralhas do mundo (livre, mas precisa ser concreta); Risco de rosto: 'utterly faceless' pode gerar um vazio estranho; melhor manter o rosto oculto por sombra/elmo/distância; 'faint white light behind' é vago: pode virar portal de filme ou céu de luz sem relação com o canône; a luz deve vir de Arda, não do Vazio; Possível leitura de Morgoth derrotado como figura humana comum se a escala não for imensa; reforçar a escala colossal 'like a tower' |
| I054 | 6 | corrigir | beleriand, earendil, ered-luin, guerre-colere, thangorodrim, thorondor | Ancalagon deve ser negro, alado, gigantesco, caindo sobre os picos de Thangorodrim, que se partem; o prompt só diz 'shattered black silhouette' e 'broken peaks' sem os três picos negros de cinza e escória com fumaça (ficha thangorodrim); Eärendil e Vingilot: navio branco de remos dourados e velas como lua prateada, com o Silmaril brilhando branco; o prompt só dá 'faint shining ship-light'; Águias: Thorondor e as grandes aves do céu devem ser águias naturais de plumagem marrom/dourada e escala enorme; o prompt pede 'white-flamed birds', que induz penas luminosas; Golfo do mar entrando pelo vão ao sul das Ered Luin: descrito, mas falta a terra verde aos pés da cadeia e a fenda mostrada como golfo (ficha ered-luin); 'great white-flamed birds': a ficha de Thorondor proíbe penas luminosas e cores fantasiosas; a chama branca é de Eärendil, não das águias; 'snow on their peaks' nas Ered Luin é livre pela ficha, mas não deve virar cadeia branca; manter o azulado; Ered Luin 'split apart at its southern end' com um golfo: coerente com o texto, mas o céu escuro e o dragão ao norte sobre os picos quebrados sugerem Thangorodrim sem a descrição obrigatória, que pode virar montanha comum |
| I055 | 6 | corrigir | beleriand, beren, luthien, tol-morwen | Tol Morwen: ilhota sozinha no mar com a grande pedra cinza de pé no alto do monte, costa distante (a narração a nomeia; o prompt não a mostra); Lindon: faixa costeira entre as montanhas azuis e o mar (a narração a nomeia) |
| I063 | 6 | corrigir | ar-pharazon, gandalf, numenor, sauron | Ar-Pharazôn: nenhuma insígnia de ouro descrita além de roupa e coroa genéricas, sem a majestade do Sceptre of the Sea-Kings; Númenor: nenhum traço visível da ilha (Meneltarma ao fundo, cidade de pedra com torres, mar, grandes navios); Armenelos: só nomeada, sem descrição (cidade no monte junto ao Meneltarma, fairest of cities); O 'vast pale marble hall' é um interior genérico de fantasia, sem nenhum traço de Númenor (Meneltarma, torres, mar); A narração cita Gandalf, mas ele não aparece na cena; o prompt acerta ao não incluí-lo. Sauron também não deve aparecer, pois ainda não chegou a Númenor |
| I065 | 6 | corrigir | ar-pharazon, numenor, sauron | Ar-Pharazôn não aparece como figura: falta o rei majestoso com insígnias de ouro (de longe, sem rosto), por exemplo na proa do navio capitânia; Os navios de Númenor não são descritos de forma visual (grandes navios com altos mastros, velas como nuvem pesada, estandartes dourados e negros); A costa escura da Terra-média precisa ser descrita; o livro situa o desembarque em Umbar, num grande porto e baía; 'Dark coast' dá um tom de invasão e batalha, mas o livro diz que Sauron não ofereceu batalha. O prompt deve mostrar só a frota chegando, sem combate nem exército inimigo; Sem a descrição, os navios podem virar galeões de piratas ou navios vikings genéricos, e a armada pode parecer de filme |
| I067 | 7 | bloqueio | ar-pharazon, numenor | Umbar (lugar da cena) não tem ficha no índice; o prompt só diz 'a distant haven' sem descrever o porto; Ar-Pharazôn precisa ser descrito com insígnias de ouro e o pavilhão/trono bem visíveis (feito em parte) |

## Cena I052 · bloqueio (6/10)

O prompt acerta no essencial: três picos de cinza e escória com fumaça, hoste de estandartes brancos (Vanyar e Noldor) em escala de paisagem, e águias e navio de Eärendil no céu. Mas a entidade central, Ancalagon, não tem ficha, e por isso o veredito é bloqueio. Além disso, faltam descrições visíveis de Vingilot, do Silmaril e das águias, e o brilho de fogo é ambíguo. Na ficha guerre-colere, o dragão negro caindo sobre os picos cobre o visual, mas não substitui uma ficha própria. Em ordem de fidelidade ao livro, também falta o 'Eärendil slew Ancalagon', que é o contexto do evento.

**Falta do obrigatório:**
- Ancalagon não tem ficha e é o sujeito central da cena: a ficha guerre-colere só o resume (dragão alado negro gigantesco caindo sobre os picos)
- Thangorodrim: rochedo/precipício na face e planície devastada (Ard-galen/Anfauglith) à frente; o prompt só diz 'darkened northern plain'
- Eärendil: navio branco de remos dourados e velas como lua prateada, com o Silmaril preso à testa (o prompt dá só 'white ship' e 'bright flame')
- Gwaihir: águias de aparência natural, gigantescas, em tons de águia-real, sem cores fantasiosas; o prompt só diz 'great eagles'
- Elfos: figuras altas e esguias, sem barba, em escala pequena; o prompt dá só 'silver armour'

**Induz ao proibido / contradiz o livro:**
- 'a fiery glow beneath' pode virar lava vermelha escorrendo ou cenário de vulcão, o que a ficha de Thangorodrim restringe
- 'bright flame' no céu pode sair como fogo ou fênix, em vez do Silmaril branco-dourado de Eärendil
- Sem descrição de plumagem, as águias podem sair brancas ou douradas de fênix

**Sem ficha:** Ancalagon the Black, Vingilot (fundo)

Prompt original:
```
Three immense black peaks of Thangorodrim, threefold towers of ash and slag, breaking and collapsing under the falling body of a gigantic winged black dragon, Ancalagon the Black, rock and dark smoke pouring down from the broken summits, a fiery glow beneath; across the darkened northern plain a host marching under white banners, Vanyar and Noldor in silver armour seen small at the scale of a landscape; above, great eagles wheeling and the shining white ship of Eärendil with its bright flame in the sky; dark foul smoke over the northern sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Vast panoramic scene at the end of the First Age: the three immense black peaks of Thangorodrim, towers of ash and slag with a sheer cliff face and dense dark foul smoke pouring from their summits, are breaking and collapsing under the falling body of Ancalagon the Black, a gigantic winged black dragon with a long serpentine body and great black wings, plunging from the sky; rock and smoke cascade down from the shattered summits, with only a dull ember glow deep in the broken pits, no rivers of lava and no snow; across the scorched, darkened, devastated plain before the mountains a host marches under white banners, tall slender Vanyar and Noldor in silver armour, seen very small at the scale of the landscape, no beards, no faces visible; above, great eagles with natural golden-brown and dark brown plumage, enormous but realistically eagle-shaped, wheel through the sky, and among them sails the white ship Vingilot with golden oars, white timbers and sails like the silver moon, a tiny figure at the prow with a single white-gold Silmaril bound on his brow shining with a steady pure white light; the northern sky heavy with dark smoke; no close-up of any face; romantic 19th-century oil painting in the manner of Thomas Cole and John Martin, dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I053 · bloqueio (7/10)

Acerta nos elementos da ficha de Morgoth (figura como torre, armadura negra, coroa de ferro, mãos queimadas, escudo vasto, sem rosto) e no Vazio atemporal da Guerra da Cólera. Falta a coroa com Silmarils, que a ficha pede, e nada indica que a cena segue a vitória da hoste de Valinor; 'faceless' é arriscado. A Porta da Noite não tem descrição no livro, então a descrição é livre, mas precisa ser concreta.

**Falta do obrigatório:**
- Silmarils incrustados na coroa de ferro (ficha morgoth: coroa de ferro com Silmarils)
- Contexto da Guerra da Cólera: luz da hoste de Valinor/estandartes brancos ao fundo, sugerida como luz (ficha guerre-colere)
- Descrição visual da Porta da Noite como portal escuro nas muralhas do mundo (livre, mas precisa ser concreta)

**Induz ao proibido / contradiz o livro:**
- Risco de rosto: 'utterly faceless' pode gerar um vazio estranho; melhor manter o rosto oculto por sombra/elmo/distância
- 'faint white light behind' é vago: pode virar portal de filme ou céu de luz sem relação com o canône; a luz deve vir de Arda, não do Vazio
- Possível leitura de Morgoth derrotado como figura humana comum se a escala não for imensa; reforçar a escala colossal 'like a tower'

**Sem ficha:** Porta da Noite (Door of Night), Muralhas do Mundo (Walls of the World) (fundo), Vazio Atemporal (Timeless Void) (fundo)

Prompt original:
```
Beyond the edge of the world, a giant dark figure like a tower in black armour with an iron crown, utterly faceless, seen from very far away, his hands burned black, a vast black shield at his side, is thrust out through a vast dark door in the walls of the world into a starless black void, tiny in the frame, faint white light behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Beyond the edge of the world, seen from very far away: an immense dark figure standing like a tower, clad in black armour, wearing a great crown of iron set with three small glowing jewels, his hands burned black, a vast sable shield at his side casting a shadow like a stormcloud, his face hidden in deep shadow beneath the crown, thrust backwards through a colossal dark doorway in a towering black wall that marks the edge of the world, into a starless, utterly black void. The figure is tiny in the frame against the immensity of the wall and the void. Behind and far below, a faint pale-white glow of the victorious host of the West shines through the doorway, suggesting the white banners and light of the Valar's army. Dark horned or winged devil shapes absent, no spiked film armour, no fiery eye. No close-up of any face; romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I054 · corrigir (6/10)

A cena acerta o essencial da ficha beleriand: o mar invadindo, as Ered Luin rachadas com um golfo e a Beleriand verde (faias, carvalhos, rios) afundando, sem corpos. Falha ao descrever Eärendil, Ancalagon e os picos de Thangorodrim, e ao pôr águias 'de chama branca', que a ficha de Thorondor proíbe; a chama branca pertence a Eärendil.

**Falta do obrigatório:**
- Ancalagon deve ser negro, alado, gigantesco, caindo sobre os picos de Thangorodrim, que se partem; o prompt só diz 'shattered black silhouette' e 'broken peaks' sem os três picos negros de cinza e escória com fumaça (ficha thangorodrim)
- Eärendil e Vingilot: navio branco de remos dourados e velas como lua prateada, com o Silmaril brilhando branco; o prompt só dá 'faint shining ship-light'
- Águias: Thorondor e as grandes aves do céu devem ser águias naturais de plumagem marrom/dourada e escala enorme; o prompt pede 'white-flamed birds', que induz penas luminosas
- Golfo do mar entrando pelo vão ao sul das Ered Luin: descrito, mas falta a terra verde aos pés da cadeia e a fenda mostrada como golfo (ficha ered-luin)

**Induz ao proibido / contradiz o livro:**
- 'great white-flamed birds': a ficha de Thorondor proíbe penas luminosas e cores fantasiosas; a chama branca é de Eärendil, não das águias
- 'snow on their peaks' nas Ered Luin é livre pela ficha, mas não deve virar cadeia branca; manter o azulado
- Ered Luin 'split apart at its southern end' com um golfo: coerente com o texto, mas o céu escuro e o dragão ao norte sobre os picos quebrados sugerem Thangorodrim sem a descrição obrigatória, que pode virar montanha comum

**Sem ficha:** Great Sea (Belegaer) (fundo), Ancalagon, o Negro (fundo), Rio Lhûn / golfo de Lhûn (fundo)

Prompt original:
```
Seen from high above, the Great Sea pouring inland through a great gap broken in the long, tall, blue-hazed chain of the Ered Luin mountains, snow on their peaks, the chain split apart at its southern end; green forested plains and rolling hills of Beleriand, beech and oak woods and rivers, sinking beneath the waves in tumbling white foam; in the dark sky above, a few great white-flamed birds and a faint shining ship-light, and far off the shattered black silhouette of a towering winged dragon falling onto broken peaks; no close-up of any face, no figures in foreground, no blood, no bodies; romantic 19th-century oil painting, dramatic light, no text, no letters, no frame, no film or actor likeness
```
Prompt corrigido sugerido:
```
Seen from high above, the Great Sea pouring inland through a great gap broken in the long, tall, blue-hazed chain of the Ered Luin mountains, a few snow-touched peaks, the chain split apart towards its southern end and a wide gulf of sea flowing in between the two halves; at the foot of the mountains green forested plains and rolling hills of Beleriand, beech and oak woods and winding rivers, sinking beneath the waves in tumbling white foam, new coastlines forming; in the dark storm-lit sky above, a white ship with golden oars and sails like the silver moon, shining with a pure white-gold flame from a single jewel bound at the prow, and around it several enormous natural golden-brown eagles with vast wings, ordinary eagle plumage, no glowing feathers; far off to the north, a colossal black winged dragon, a single four-limbed-free wyrm silhouette with great black bat-like wings, falling onto three towering black peaks of ash and slag that crack and break apart under it, dark smoke rising from their tops; no close-up of any face, no figures in foreground, no blood, no bodies; romantic 19th-century oil painting, dramatic light, no text, no letters, no frame, no film or actor likeness
```

## Cena I055 · corrigir (6/10)

A floresta submersa de faias e carvalhos é coerente com a ficha de Beleriand (Doriath era floresta de faias/carvalhos, aparência livre) e não induz nada proibido. Mas a narração fala de Tol Morwen e do Lindon, e o prompt mostra só o fundo do mar: falta a ilhota com a pedra cinza, que a ficha exige como obrigatório. Beren e Lúthien são só citados no texto, não aparecem na cena, então não precisam ser descritos. Corrijo para uma composição que una a floresta afogada, a ilhota de Tol Morwen na superfície e a costa distante do Lindon.

**Falta do obrigatório:**
- Tol Morwen: ilhota sozinha no mar com a grande pedra cinza de pé no alto do monte, costa distante (a narração a nomeia; o prompt não a mostra)
- Lindon: faixa costeira entre as montanhas azuis e o mar (a narração a nomeia)

Prompt original:
```
The drowned forest of Doriath: huge ancient beech and oak trunks and roots standing on the sea floor under clear green water, light rays coming down from the surface; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, a split view of the drowned land of Beleriand: below the waterline, huge ancient beech and oak trunks and gnarled roots stand on the sea floor under clear green water, shafts of light falling from the surface; above, on the open grey-blue sea, a lone small rocky islet with a grassy burial mound crowned by a single tall rough-hewn grey standing stone, no building, no lighthouse, no castle, no carved letters visible; far away on the horizon a thin strip of coast backed by faint blue mountains (Lindon and the Ered Luin); dramatic soft light, no figures, no close-up of any face, no text, no letters, no frame, no blood, no bodies, no film or actor likeness
```

## Cena I063 · corrigir (6/10)

A ficha de Ar-Pharazôn pede rei majestoso com insígnias de ouro, e o prompt acerta: rosto oculto, sem close, tom de ira. Porém o cenário é uma sala de mármore genérica; a ficha de Númenor exige traços reconhecíveis (Meneltarma, cidade de torres de pedra, mar) e Armenelos não tem descrição. Corrigi mantendo o salão, mas aberto para a vista do Meneltarma e do mar, e acrescentando o cetro. Sem Sauron em cena: a notícia de que ele se proclama rei dos Homens chega ao rei, sem presença dele.

**Falta do obrigatório:**
- Ar-Pharazôn: nenhuma insígnia de ouro descrita além de roupa e coroa genéricas, sem a majestade do Sceptre of the Sea-Kings
- Númenor: nenhum traço visível da ilha (Meneltarma ao fundo, cidade de pedra com torres, mar, grandes navios)
- Armenelos: só nomeada, sem descrição (cidade no monte junto ao Meneltarma, fairest of cities)

**Induz ao proibido / contradiz o livro:**
- O 'vast pale marble hall' é um interior genérico de fantasia, sem nenhum traço de Númenor (Meneltarma, torres, mar)
- A narração cita Gandalf, mas ele não aparece na cena; o prompt acerta ao não incluí-lo. Sauron também não deve aparecer, pois ainda não chegou a Númenor

**Sem ficha:** Armenelos (fundo)

Prompt original:
```
Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from behind or far away, face not visible, seated on a high throne at the end of a vast pale marble hall in Armenelos, seen from the far end of the hall, his posture tense with anger; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Ar-Pharazôn the Golden, last King of Númenor, a tall, majestic man in heavy golden robes with a golden crown and a sceptre of the Sea-Kings, seen small from behind or from the far end of the hall, face not visible, seated on a high golden throne, his posture rigid and tense with anger; a vast hall of pale stone in Armenelos, the fairest of the Númenórean cities, with tall columns and wide open arches at the far side that reveal a steep, isolated mountain with a bare, open summit and no temple (the Meneltarma) rising in the distance, and beyond it the sea with great tall-masted ships in a harbour; a few small courtiers bowing in the shadows, a messenger kneeling before the throne; dramatic golden light slanting through the arches; no close-up of any face; romantic 19th-century oil painting in the style of Thomas Cole and Claude Lorrain, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I065 · corrigir (6/10)

A ficha de Númenor traz 'masts were as a forest upon the mountains, and their sails like a brooding cloud; and their banners were golden and black', e o prompt aproveita só mastros e estandartes. Faltam as velas em nuvem, o rei dourado de longe e uma costa mais concreta. Sauron não precisa aparecer: a narração fala dele, mas a cena é só a frota, e o livro diz que ele veio sem batalha. Para o desembarque em Umbar (Akallabêth, de memória, já que não há ficha), o prompt deve evitar qualquer combate.

**Falta do obrigatório:**
- Ar-Pharazôn não aparece como figura: falta o rei majestoso com insígnias de ouro (de longe, sem rosto), por exemplo na proa do navio capitânia
- Os navios de Númenor não são descritos de forma visual (grandes navios com altos mastros, velas como nuvem pesada, estandartes dourados e negros)
- A costa escura da Terra-média precisa ser descrita; o livro situa o desembarque em Umbar, num grande porto e baía

**Induz ao proibido / contradiz o livro:**
- 'Dark coast' dá um tom de invasão e batalha, mas o livro diz que Sauron não ofereceu batalha. O prompt deve mostrar só a frota chegando, sem combate nem exército inimigo
- Sem a descrição, os navios podem virar galeões de piratas ou navios vikings genéricos, e a armada pode parecer de filme

**Sem ficha:** Umbar (fundo)

Prompt original:
```
A vast fleet of Ar-Pharazôn, tall Númenórean ships whose masts look like a forest, banners golden and black, crossing the sea eastward toward a dark coast of Middle-earth, hundreds of ships to the horizon; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A vast fleet of the Númenórean king Ar-Pharazôn sailing east across a wide grey-green sea toward the dark, low coast of Middle-earth at Umbar, a great bay and headland on the horizon under heavy storm light. Hundreds of tall, stately ships with high curved prows, their masts crowded together like a forest upon the mountains, their broad sails heavy and dark like a brooding cloud, and long banners of gold and black streaming in the wind. On the high stern of the foremost flagship, a tiny distant figure of a tall majestic king in golden regalia and crown, seen from behind, face not visible. Golden light breaking through the clouds on the ships; no battle, no enemy army, no fighting. No close-up of any face; romantic 19th-century oil painting in the manner of Turner and Thomas Cole, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I067 · bloqueio (7/10)

Segundo a ficha de Ar-Pharazôn, o prompt acerta no pavilhão e trono no morro, nas tendas azuis, douradas e brancas como campo de flores e nas bandeiras douradas e negras, sem batalha nem close. Porém a cena se passa em Umbar, que é central e não tem ficha, e a ficha de Númenor não cobre Umbar. Corrigi o prompt para ficar fiel ao que o livro diz (morro no meio da terra, porto com a frota), mas o veredito é bloqueio até existir ficha de Umbar.

**Falta do obrigatório:**
- Umbar (lugar da cena) não tem ficha no índice; o prompt só diz 'a distant haven' sem descrever o porto
- Ar-Pharazôn precisa ser descrito com insígnias de ouro e o pavilhão/trono bem visíveis (feito em parte)

**Sem ficha:** Umbar

Prompt original:
```
On a bare hill in an empty land beside a distant haven, seen from far away, Ar-Pharazôn the Golden, a tall and majestic human king, seated upon a throne in a pavilion at the summit, small against the sky, golden regalia catching the light; the tents of his host ranged all around the hill in blue, gold and white like a field of tall flowers; a fleet of ships with golden and black banners in the harbour below; soft late light over the plain; no close-up of any face, figures small and distant; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
On a bare, lonely hill rising in the midst of a wide empty coastal land, seen from far away, Ar-Pharazôn the Golden, a tall and majestic human king of the Númenóreans, sits upon a throne inside an open pavilion at the summit, small against the sky, golden crown and golden regalia catching the light; the tents of his vast host are ranged all around the hill in blue, gold and white, like a field of tall flowers; far below, in a natural haven on the shore, a great fleet of tall-masted ships with golden and black banners, their masts like a forest and their sails like a brooding cloud; no enemy host, no battle, a calm and silent plain; soft late golden light; no close-up of any face, figures small and distant; romantic 19th-century oil painting in the manner of Thomas Cole and Claude Lorrain, no text, no letters, no frame, no blood, no film or actor likeness, no horned fantasy armor
```
