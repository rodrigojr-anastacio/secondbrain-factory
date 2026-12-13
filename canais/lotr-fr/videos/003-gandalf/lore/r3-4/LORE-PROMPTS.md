# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.018 · 12/12/2026 21:38 · `tools/lore_check.py prompts`
- Resultado: passa 2 · corrigir 5 · bloqueio 3
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Ancalagon, o Negro (dragão alado), Armenelos, Doriath
- Fichas recomendadas (entidade só de fundo, não bloqueia): Ancalagon, o Negro (dragão alado caindo), Ered Luin, Lindon, Sauron

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I051 | 7 | bloqueio | earendil, guerre-colere, gwaihir, thangorodrim, thorondor, valar | Ancalagon como dragão alado negro gigantesco caindo, com descrição visual (não basta o nome; a ficha de guerre-colere exige o dragão negro sobre os picos); Thangorodrim com três picos negros de cinza e escória, com fumaça escura saindo dos topos (o prompt diz 'three black smoking peaks', mas faltam a escória e a planície devastada Ard-galen/Anfauglith à frente); Estandartes brancos da hoste dos Valar (descritos, mas sem Vanyar/Noldor visíveis como forma); Thorondor com envergadura de águia gigantesca de aparência natural (o prompt diz 'vast brown and gold wings', o que está adequado, mas a escala não é dada); Gwaihir: entidade citada no prompt por nome não aparece na cena; a narração não exige, mas a ficha de Gwaihir não tem obrigatório na Guerra da Ira, portanto deve sair ou ser justificada; Gwaihir não tem presença textual na Guerra da Ira (ele não é citado no capítulo da Guerra da Cólera; no Silmarillion quem reúne as aves é Thorondor), então a inclusão de Gwaihir cria uma inferência não sustentada pelo texto; 'Eärendil ... bears Eärendil across the sky' sem a indicação de Silmaril na testa e das velas de lua prateada: o prompt cita Vingilot como 'ship shining with pure white flame', o que é fiel; mas não descreve remos dourados nem o Silmaril na testa, obrigatórios da ficha; 'Pure white flame' é fiel ao texto ('shining with white flame'), não viola nada, mas o navio deve ter remos dourados e velas como lua prateada; Lei de escala: o prompt descreve 'a gigantic black winged dragon' sem indicar que é um dragão negro de corpo natural, o que está ok, mas 'falls from the clouds' sem 'quatro patas' fica implícito; não há problema grave |
| I052 | 6 | corrigir | earendil, elfes, guerre-colere, gwaihir, thangorodrim, valar | Eärendil visível na proa do Vingilot com o Silmaril preso à testa (ficha earendil, obrigatório); Navio com remos dourados e velas da cor da lua prateada (ficha earendil, obrigatório); Luz do Silmaril branco-dourada, não chama colorida; "bright flame" do navio pode ler-se como chama colorida; o Silmaril é branco-dourado com luz própria (ficha earendil, proibido); "fiery glow beneath" sugere lava como cenário; a ficha thangorodrim restringe o vermelho aos momentos de erupção do texto |
| I053 | 7 | corrigir | guerre-colere, morgoth | Hoste dos Valar com estandartes brancos, Vanyar e Noldor, ou Maiar só como luz; Porta da Noite além das muralhas do mundo, em escala de paisagem; Coroa de ferro com Silmarils, mãos queimadas pretas, escudo negro enorme (já presentes, mantidos); Prompt mostra Morgoth sozinho, expulso, em vez da hoste da Guerra da Ira; a narração diz 'jeté hors du monde', o que é fiel à ficha, mas a cena não mostra a batalha nem o contexto de Thangorodrim; 'Faceless' e 'his hands burned black' estão corretos, mas 'a giant dark figure like a tower' sem sugerir a forma pode virar monstro sem forma; a ficha pede silhueta de torre, o que o prompt já cobre; Narração fala de 'segunda vez' (Morgoth vencido duas vezes); o livro descreve a expulsão só na Guerra da Ira, então a cena deve ficar na Primeira Era e não sugerir terceira era |
| I054 | 6 | corrigir | beleriand, earendil, ered-luin, guerre-colere, thangorodrim | Thangorodrim: os três picos negros de cinza e escória, com fumaça escura saindo dos topos (o dragão cai sobre eles, mas o prompt só diz picos partidos, sem identificar o lugar); Eärendil: o navio branco com remos dourados e velas da cor da lua prateada, com luz própria; hoje é só uma 'faint ship-light'; Dragão: preto (Ancalagon 'the Black'), o que o prompt já diz, mas precisa ficar ligado aos picos de Thangorodrim; 'Broken peaks' sem especificar, junto com 'snow on their peaks' na mesma cena, pode levar o gerador a pintar neve alpina branca nos picos de Thangorodrim, proibido pela ficha; Dragão de cor indefinida: a ficha exige dragão negro, então 'black' precisa ser explícito |
| I055 | 6 | bloqueio | beleriand, beren, ered-luin, luthien, tol-morwen | Beleriand: terra se partindo e mar invadindo do norte e do oeste, com as Ered Luin rachadas e um golfo entrando; escala de paisagem; Tol Morwen: ilhota sozinha no mar com uma grande pedra cinza de pé no alto (monte funerário); Lindon: faixa costeira entre montanhas azuis e o mar; Doriath aparece como floresta submersa sob água verde e luz, sem a ruptura da queda de Beleriand nem a costa nova; a cena fica como cenário genérico e não mostra a época que o narrador descreve; A cena não traz Tol Morwen, que é o elemento que o narrador destaca como único resto visível; Beren e Lúthien são citados na narração e entram nas entidades, mas o prompt não os mostra; isso é aceitável como fundo, mas não há indicação de presença; Doriath é nomeada no narração mas não tem ficha no índice; o prompt deve descrever faias e carvalhos gigantes, como a ficha de beleriand indica para Neldoreth/Region |
| I061 | 9 | passa | numenor | — |
| I063 | 6 | bloqueio | ar-pharazon, gandalf, numenor, sauron | Armenelos descrita como cidade de pedra no monte junto ao Meneltarma (a cena mostra só um salão, sem identidade de Armenelos); Ar-Pharazôn ainda deve aparecer no contexto de Númenor (ilha-estrela, navios), não só num trono genérico; Ar-Pharazôn é, no livro, o rei que desembarca em Umbar sobre um morro com pavilhão e tendas azuis, douradas e brancas; a cena de Armenelos é livre, mas a ficha exige que a identidade do rei seja clara pela sua posição e insígnias; Sauron, sendo citado pela narração, não aparece no prompt; a cena não o mostra, o que está correto, mas o contexto de sua chegada deve ser pelo menos sugerido por sua ausência (ele vem sozinho e se humilha); Gandalf citado na narração como contexto: o prompt não o mostra, o que está correto, mas o texto da narração é anacrônico (Gandalf nasce muito depois); não entra na imagem; Cena de corte em Armenelos com ira de Ar-Pharazôn sugere confronto, que o livro não mostra; a ira é compatível, mas não deve virar duelo |
| I065 | 6 | corrigir | ar-pharazon, numenor, sauron | Bandeiras douradas e negras da frota de Ar-Pharazôn (ficha numenor); Mastros altos como uma floresta (ficha numenor) |
| I067 | 8 | corrigir | ar-pharazon, numenor | Porto/ancoragem de Umbar com a frota descrita (mastros como floresta, velas como nuvem escura) já está ok, mas falta indicar que Sauron aparece sozinho e humilhado, sem batalha, em vez de só o pavilhão; Tendas em azul, dourado e branco como campo de flores está presente, mas falta a relação de 'pavilhão e trono no alto de um morro' ser explícita na geografia (o prompt diz 'bare hill', o que é aceitável); Não há proibido direto, mas o prompt não diz que Sauron não está em batalha: a cena pode ser lida como cerco ou guerra |
| I069 | 9 | passa | ar-pharazon, numenor, sauron | — |

## Cena I051 · bloqueio (7/10)

Acertos: Thangorodrim com picos fumegantes, Thorondor com asas marrom-douradas, Eärendil com Vingilot luminoso, Valar só como silhueta com estandartes brancos, sem rosto. Erros: falta Ancalagon como entidade central (dragão negro caindo) em sem_ficha e no prompt sua queda sobre os picos precisa de forma visível; Gwaihir é citado sem base na Guerra da Cólera e deve sair; Vingilot precisa dos remos dourados e do Silmaril na testa, obrigatórios na ficha de Eärendil.

**Falta do obrigatório:**
- Ancalagon como dragão alado negro gigantesco caindo, com descrição visual (não basta o nome; a ficha de guerre-colere exige o dragão negro sobre os picos)
- Thangorodrim com três picos negros de cinza e escória, com fumaça escura saindo dos topos (o prompt diz 'three black smoking peaks', mas faltam a escória e a planície devastada Ard-galen/Anfauglith à frente)
- Estandartes brancos da hoste dos Valar (descritos, mas sem Vanyar/Noldor visíveis como forma)
- Thorondor com envergadura de águia gigantesca de aparência natural (o prompt diz 'vast brown and gold wings', o que está adequado, mas a escala não é dada)
- Gwaihir: entidade citada no prompt por nome não aparece na cena; a narração não exige, mas a ficha de Gwaihir não tem obrigatório na Guerra da Ira, portanto deve sair ou ser justificada

**Induz ao proibido / contradiz o livro:**
- Gwaihir não tem presença textual na Guerra da Ira (ele não é citado no capítulo da Guerra da Cólera; no Silmarillion quem reúne as aves é Thorondor), então a inclusão de Gwaihir cria uma inferência não sustentada pelo texto
- 'Eärendil ... bears Eärendil across the sky' sem a indicação de Silmaril na testa e das velas de lua prateada: o prompt cita Vingilot como 'ship shining with pure white flame', o que é fiel; mas não descreve remos dourados nem o Silmaril na testa, obrigatórios da ficha
- 'Pure white flame' é fiel ao texto ('shining with white flame'), não viola nada, mas o navio deve ter remos dourados e velas como lua prateada
- Lei de escala: o prompt descreve 'a gigantic black winged dragon' sem indicar que é um dragão negro de corpo natural, o que está ok, mas 'falls from the clouds' sem 'quatro patas' fica implícito; não há problema grave

**Sem ficha:** Ancalagon, o Negro (dragão alado)

Prompt original:
```
A storm-dark sky above three black smoking peaks of Thangorodrim, their rock piled as ash and slag, dark smoke pouring from their tops over a devastated plain; a gigantic black winged dragon, Ancalagon the Black, falls from the clouds toward the peaks, which are breaking in his ruin; Thorondor, King of Eagles, with his vast brown and gold wings, and great eagles fly high above; far off, a ship shining with pure white flame, Vingilot, bears Eärendil across the sky; the host of the Valar with white banners in the distance, seen as light and silhouette only; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A storm-dark sky above three black towering peaks of Thangorodrim, their sides heaped with ash and slag, dark smoke pouring from their tops over a devastated plain of grey ash; a gigantic black winged dragon, Ancalagon the Black, falling from the clouds toward the peaks, which are breaking in his ruin; Thorondor, King of Eagles, with vast brown and gold eagle wings, and great eagles of natural form flying high above; far off, a white ship shining with pure white flame, Vingilot, its golden oars and silver-moon sails visible, bearing Eärendil with a white shining jewel on his brow, seen only as a small figure at the prow, no face visible; the host of the Valar with white banners in the distance, seen as light and silhouette only; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I052 · corrigir (6/10)

Está certo: Ancalagon caindo sobre os três picos do Thangorodrim, a hoste de estandartes brancos com Vanyar e Noldor, fumaça escura no céu do norte e a regra de não mostrar rostos, todos fiéis à Guerra da Cólera e às fichas. Falta a figura de Eärendil com o Silmaril na proa, que a ficha earendil põe como obrigatória, e a palavra "bright flame" induz a uma chama colorida em vez da luz branco-dourada do Silmaril.

**Falta do obrigatório:**
- Eärendil visível na proa do Vingilot com o Silmaril preso à testa (ficha earendil, obrigatório)
- Navio com remos dourados e velas da cor da lua prateada (ficha earendil, obrigatório)
- Luz do Silmaril branco-dourada, não chama colorida

**Induz ao proibido / contradiz o livro:**
- "bright flame" do navio pode ler-se como chama colorida; o Silmaril é branco-dourado com luz própria (ficha earendil, proibido)
- "fiery glow beneath" sugere lava como cenário; a ficha thangorodrim restringe o vermelho aos momentos de erupção do texto

Prompt original:
```
Three immense black peaks of Thangorodrim, threefold towers of ash and slag, breaking and collapsing under the falling body of a gigantic winged black dragon, Ancalagon the Black, rock and dark smoke pouring down from the broken summits, a fiery glow beneath; across the darkened northern plain a host marching under white banners, Vanyar and Noldor in silver armour seen small at the scale of a landscape; above, great eagles wheeling and the shining white ship of Eärendil with its bright flame in the sky; dark foul smoke over the northern sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Three immense black peaks of Thangorodrim, threefold towers of ash and slag, lofty and desolate, breaking and collapsing under the falling body of a gigantic winged black dragon, Ancalagon the Black, rock and dark smoke pouring down from the broken summits, a faint glow low at their base; across the darkened northern plain a host marching under white banners, Vanyar and Noldor in silver armour seen small at the scale of a landscape; above, great eagles wheeling, and the white ship Vingilot with golden oars and sails pale as the silver moon, Eärendil standing small at the prow with a white-golden Silmaril shining on his brow, its light pale and steady in the sky; dark foul smoke over the northern sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I053 · corrigir (7/10)

Acerta ao ocultar o rosto de Morgoth, usar silhueta de torre, coroa de ferro e mãos queimadas, e ao colocar a expulsão pela Porta da Noite no Vide, como em The Silmarillion cap. 24. Falta a hoste de Valinor com estandartes brancos e a referência a Thangorodrim ou a Ancalagon, que a ficha de guerre-colere exige como obrigatório, e o prompt não deixa claro que a cena é da Guerra da Ira da Primeira Era.

**Falta do obrigatório:**
- Hoste dos Valar com estandartes brancos, Vanyar e Noldor, ou Maiar só como luz
- Porta da Noite além das muralhas do mundo, em escala de paisagem
- Coroa de ferro com Silmarils, mãos queimadas pretas, escudo negro enorme (já presentes, mantidos)

**Induz ao proibido / contradiz o livro:**
- Prompt mostra Morgoth sozinho, expulso, em vez da hoste da Guerra da Ira; a narração diz 'jeté hors du monde', o que é fiel à ficha, mas a cena não mostra a batalha nem o contexto de Thangorodrim
- 'Faceless' e 'his hands burned black' estão corretos, mas 'a giant dark figure like a tower' sem sugerir a forma pode virar monstro sem forma; a ficha pede silhueta de torre, o que o prompt já cobre
- Narração fala de 'segunda vez' (Morgoth vencido duas vezes); o livro descreve a expulsão só na Guerra da Ira, então a cena deve ficar na Primeira Era e não sugerir terceira era

Prompt original:
```
Beyond the edge of the world, a giant dark figure like a tower in black armour with an iron crown, utterly faceless, seen from very far away, his hands burned black, a vast black shield at his side, is thrust out through a vast dark door in the walls of the world into a starless black void, tiny in the frame, faint white light behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Beyond the edge of the world, beyond the walls of the world, a vast dark gate of night stands open in a black wall; far below, the broken peaks of Thangorodrim smoulder under a sky lit by the white flame of Eärendil's ship and great eagles circling. A giant dark figure like a tower, seen from very far away, in black armour with a heavy iron crown, utterly faceless, his hands burned black, a huge black shield at his side, is hurled out through the Door of Night into a starless timeless void, tiny in the frame, faint white light behind. In the distance, a white host of the Valar with white banners and Vanyar warriors in pale armour marches toward the broken land. No close-up of any face; romantic 19th-century oil painting, painterly, dramatic chiaroscuro, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I054 · corrigir (6/10)

Certo: a cena mostra a fenda da Ered Luin com o mar invadindo Beleriand, a planície florestal afundando e a queda do dragão, em escala de paisagem, sem rostos nem corpos, como pedem as fichas beleriand, ered-luin e guerre-colere. Errado: os 'broken peaks' onde o dragão cai não são identificados como Thangorodrim (ficha thangorodrim: três picos negros de escória com fumaça, nunca neve), e o navio de Eärendil (ficha earendil: branco, remos dourados, velas como a lua) está só como uma luz vaga.

**Falta do obrigatório:**
- Thangorodrim: os três picos negros de cinza e escória, com fumaça escura saindo dos topos (o dragão cai sobre eles, mas o prompt só diz picos partidos, sem identificar o lugar)
- Eärendil: o navio branco com remos dourados e velas da cor da lua prateada, com luz própria; hoje é só uma 'faint ship-light'
- Dragão: preto (Ancalagon 'the Black'), o que o prompt já diz, mas precisa ficar ligado aos picos de Thangorodrim

**Induz ao proibido / contradiz o livro:**
- 'Broken peaks' sem especificar, junto com 'snow on their peaks' na mesma cena, pode levar o gerador a pintar neve alpina branca nos picos de Thangorodrim, proibido pela ficha
- Dragão de cor indefinida: a ficha exige dragão negro, então 'black' precisa ser explícito

**Sem ficha:** Ancalagon, o Negro (dragão alado caindo) (fundo)

Prompt original:
```
Seen from high above, the Great Sea pouring inland through a great gap broken in the long, tall, blue-hazed chain of the Ered Luin mountains, snow on their peaks, the chain split apart at its southern end; green forested plains and rolling hills of Beleriand, beech and oak woods and rivers, sinking beneath the waves in tumbling white foam; in the dark sky above, a few great white-flamed birds and a faint shining ship-light, and far off the shattered black silhouette of a towering winged dragon falling onto broken peaks; no close-up of any face, no figures in foreground, no blood, no bodies; romantic 19th-century oil painting, dramatic light, no text, no letters, no frame, no film or actor likeness
```
Prompt corrigido sugerido:
```
Seen from high above, the Great Sea pouring inland through a great gap broken in the long, tall, blue-hazed chain of the Ered Luin mountains, their peaks snow-capped, the chain split apart at its southern end; green forested plains and rolling hills of Beleriand, beech and oak woods and rivers, sinking beneath the waves in tumbling white foam; in the dark smoke-stained sky above, a few great white birds with flaming wings, and a faint white ship with golden oars and sails pale as the silver moon, shining with a white light; far off the shattered black silhouette of a winged dragon falling onto three black towers of ash and slag, their tops belching dark smoke, the towers broken and crumbling, no snow on them; no close-up of any face, no figures in foreground, no blood, no bodies; romantic 19th-century oil painting, dramatic light, no text, no letters, no frame, no film or actor likeness
```

## Cena I055 · bloqueio (6/10)

O prompt acerta ao mostrar a floresta submersa com árvores antigas e luz descendo da superfície, coerente com o narrador e com a ficha de beleriand, que diz que Doriath era floresta de faias e carvalhos. Falta mostrar a ruptura do afundamento, a ilhota Tol Morwen com a pedra cinza, e a faixa do Lindon entre as montanhas e o mar, que são o obrigatório da narração.

**Falta do obrigatório:**
- Beleriand: terra se partindo e mar invadindo do norte e do oeste, com as Ered Luin rachadas e um golfo entrando; escala de paisagem
- Tol Morwen: ilhota sozinha no mar com uma grande pedra cinza de pé no alto (monte funerário)
- Lindon: faixa costeira entre montanhas azuis e o mar

**Induz ao proibido / contradiz o livro:**
- Doriath aparece como floresta submersa sob água verde e luz, sem a ruptura da queda de Beleriand nem a costa nova; a cena fica como cenário genérico e não mostra a época que o narrador descreve
- A cena não traz Tol Morwen, que é o elemento que o narrador destaca como único resto visível
- Beren e Lúthien são citados na narração e entram nas entidades, mas o prompt não os mostra; isso é aceitável como fundo, mas não há indicação de presença
- Doriath é nomeada no narração mas não tem ficha no índice; o prompt deve descrever faias e carvalhos gigantes, como a ficha de beleriand indica para Neldoreth/Region

**Sem ficha:** Doriath, Lindon (fundo), Ered Luin (fundo)

Prompt original:
```
The drowned forest of Doriath: huge ancient beech and oak trunks and roots standing on the sea floor under clear green water, light rays coming down from the surface; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Two views in one romantic 19th-century oil painting: in the foreground, the drowned forest of Doriath, huge ancient beech and oak trunks with thick roots standing on a sea floor under clear green water, shafts of pale light coming down from the surface; in the distance, the sea has broken into a new coastline, a narrow strip of green land at the foot of tall blue mountains with a broken gap in their wall where the sea flows in, and alone in the open water a small rocky islet with a single great grey standing stone on a mound, the last thing above the waves. Tiny distant figures only, seen from behind, no close-up of any face; no text, no letters, no runes, no frame, no blood, no film or actor likeness
```

## Cena I061 · passa (9/10)

O prompt acerta a estrela de cinco pontas vista de cima, o Meneltarma isolado e sem templo no cume, Armenelos com torres e os túmulos dos reis ao pé da montanha, além da frota e do porto. Não há Atlântida de anéis, cidade real nem rosto em close, e o estilo do canal está respeitado.

## Cena I063 · bloqueio (6/10)

Certo: Ar-Pharazôn de costas/distante, dourado, sem rosto, sem texto e no estilo do canal, em linha com a ficha. Errado ou incompleto: a cena é um salão genérico sem identidade de Armenelos (cidade sobre o monte junto ao Meneltarma, ficha numenor), e a narração cita Gandalf numa cena de Segunda Era sem que a imagem precise dele; a ira do rei não deve sugerir batalha, já que Sauron se rendeu sem combate.

**Falta do obrigatório:**
- Armenelos descrita como cidade de pedra no monte junto ao Meneltarma (a cena mostra só um salão, sem identidade de Armenelos); Ar-Pharazôn ainda deve aparecer no contexto de Númenor (ilha-estrela, navios), não só num trono genérico
- Ar-Pharazôn é, no livro, o rei que desembarca em Umbar sobre um morro com pavilhão e tendas azuis, douradas e brancas; a cena de Armenelos é livre, mas a ficha exige que a identidade do rei seja clara pela sua posição e insígnias
- Sauron, sendo citado pela narração, não aparece no prompt; a cena não o mostra, o que está correto, mas o contexto de sua chegada deve ser pelo menos sugerido por sua ausência (ele vem sozinho e se humilha)

**Induz ao proibido / contradiz o livro:**
- Gandalf citado na narração como contexto: o prompt não o mostra, o que está correto, mas o texto da narração é anacrônico (Gandalf nasce muito depois); não entra na imagem
- Cena de corte em Armenelos com ira de Ar-Pharazôn sugere confronto, que o livro não mostra; a ira é compatível, mas não deve virar duelo

**Sem ficha:** Armenelos

Prompt original:
```
Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from behind or far away, face not visible, seated on a high throne at the end of a vast pale marble hall in Armenelos, seen from the far end of the hall, his posture tense with anger; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from far behind, face not visible, seated on a high throne at the top of a hill in the city of Armenelos, white stone towers and terraces climbing the slope, the island of Númenor shaped like a five-pointed star seen from above, a high steep mountain at its centre, great ships with golden and black banners in the harbour below, his posture tense with anger; no close-up of any face; romantic 19th-century oil painting, golden evening light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I065 · corrigir (6/10)

A frota de navios altos, de velas brancas, cruzando o mar em direção à costa, está coerente com a ficha numenor, mas a cena não traz as bandeiras douradas e negras que o livro dá à frota final. A narração fala de Ar-Pharazôn ("Il"), que a cena não mostra; a ficha ar-pharazon dá o pavilhão e as tendas azuis, douradas e brancas em um morro, e o prompt pode incluí-los sem tornar a cena um duelo, já que Sauron se humilhou sem batalha (ficha sauron).

**Falta do obrigatório:**
- Bandeiras douradas e negras da frota de Ar-Pharazôn (ficha numenor)
- Mastros altos como uma floresta (ficha numenor)

Prompt original:
```
A vast fleet of tall Númenórean ships with white sails crossing the sea toward a dark coast, hundreds of ships to the horizon; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A vast fleet of tall Númenórean ships with white sails and golden and black banners, their masts like a forest, crossing the open sea toward a dark coast of Middle-earth, hundreds of ships stretching to the horizon; on a hill above the shore, a pavilion and a throne with blue, golden and white tents spread around it like a field of tall flowers; small distant figures, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I067 · corrigir (8/10)

Está correto: morro isolado com pavilhão e trono, tendas azul, dourado e branco como campo de flores, frota com bandeiras douradas e pretas, e Númenor ausente da cena, como convém. Falta mostrar Sauron, que é o elemento da narração (N061 vence sem batalha), e isso pode ser feito como figura pequena e distante, sem close.

**Falta do obrigatório:**
- Porto/ancoragem de Umbar com a frota descrita (mastros como floresta, velas como nuvem escura) já está ok, mas falta indicar que Sauron aparece sozinho e humilhado, sem batalha, em vez de só o pavilhão
- Tendas em azul, dourado e branco como campo de flores está presente, mas falta a relação de 'pavilhão e trono no alto de um morro' ser explícita na geografia (o prompt diz 'bare hill', o que é aceitável)

**Induz ao proibido / contradiz o livro:**
- Não há proibido direto, mas o prompt não diz que Sauron não está em batalha: a cena pode ser lida como cerco ou guerra

**Sem ficha:** Sauron (fundo)

Prompt original:
```
On a bare hill in an empty land beside a distant haven, seen from far away, Ar-Pharazôn the Golden, a tall and majestic human king, seated upon a throne in a pavilion at the summit, small against the sky, golden regalia catching the light; the tents of his host ranged all around the hill in blue, gold and white like a field of tall flowers; a fleet of ships with golden and black banners in the harbour below; soft late light over the plain; no close-up of any face, figures small and distant; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
On a bare hill in an empty land beside a distant haven, seen from far away, Ar-Pharazôn the Golden, a tall and majestic human king, seated upon a throne in a pavilion at the summit, small against the sky, golden regalia catching the light; at the foot of the hill a single small dark figure, bowed, standing alone and unarmed before the throne, no army engaged, no combat; the tents of his host ranged all around the hill in blue, gold and white like a field of tall flowers; a fleet of ships with golden and black banners, masts like a forest, in the harbour below; soft late light over the plain; no close-up of any face, figures small and distant; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I069 · passa (9/10)

A cena segue a ficha de Ar-Pharazôn: o rei no alto de um morro, em trono diante do pavilhão, com tendas azuis, douradas e brancas em volta, e Sauron chegando sozinho e sem batalha, com o rosto oculto e sem armadura de espinhos, o que respeita a ficha de Sauron para a Segunda Era. O prompt não mostra Númenor nem Umbar, apenas cita Númenor pelo título do rei, o que é fiel. Os detalhes de armadura prateada e vestes são livres pela ficha, e nenhum elemento de filme aparece.
