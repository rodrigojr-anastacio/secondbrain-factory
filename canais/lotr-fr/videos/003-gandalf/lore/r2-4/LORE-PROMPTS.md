# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.014 · 12/12/2026 21:32 · `tools/lore_check.py prompts`
- Resultado: passa 0 · corrigir 8 · bloqueio 2
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Ancalagon, o Negro (dragão alado), Ancalagon, o dragão negro, Eärendil e o navio Vingilot
- Fichas recomendadas (entidade só de fundo, não bloqueia): Ard-galen (planície diante de Angband), Edain (homens), Ered Engrin (Montanhas de Ferro), Porta da Noite / muralhas do mundo

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I045 | 6 | corrigir | utumno | Fortaleza subterrânea sob montanhas escuras, no norte, iluminada só por luz de estrelas (antes do Sol e da Lua); o prompt não mostra nada disso; Salões destelhados e portões quebrados, visíveis pela abertura do teto e pelas portas, como no fim da guerra; A corrente Angainor, forjada por Aulë, como corrente de Melkor preso; o prompt mostra uma corrente de ferro sem identificá-la; 'White marble hall' não aparece em Utumno, que é uma fortaleza escura e escavada; o mármore branco sugere Valinor ou Gondolin; Sombra longa e nítida pede uma fonte de luz forte, o que não existe em Utumno antes do Sol e da Lua; só a luz das estrelas entrando pelo teto destruído é canônica |
| I046 | 7 | corrigir | angband, morgoth, silmarils, thangorodrim | Ard-galen: planície devastada e imunda diante dos portões (a ficha de Angband pede a planície, o prompt só diz 'desolate plain' sem indicar a cinza e a escória); Cordilheira escura (Ered Engrin) como muro, já presente no prompt, mas sem indicar que Angband fica sob ela; Narração diz 'règne depuis Angband, sous les trois pics': o prompt mostra só os picos e não Angband; isso é aceitável, mas a cena não contradiz o texto; Prompt não proíbe fumaça 'wreathed' de forma a sugerir erupção de lava; está ok, mas vale reforçar que não há lava correndo |
| I047 | 6 | corrigir | beleriand, elfes, thangorodrim | Thangorodrim: a planície devastada à frente (cinza e escória, Ard-galen/Anfauglith) não aparece; o prompt diz só 'wide plain', que sugere campo aberto comum.; Thangorodrim: os picos devem ser montes artificiais de cinza e escória, com precipício na face; o prompt diz só 'peaks', sem essa materialidade.; Beleriand: a ficha diz terra de florestas, rios e colinas; a cena não mostra nenhum desses elementos, então o lugar não é reconhecível.; 'Wide plain' sem devastação pode ser lido como estepe ou campo verde, o que a ficha de Beleriand proíbe como deserto ou terra vazia.; 'Night' com fogueiras não é contraditório com o texto, mas o céu escuro sobre o norte precisa ser 'dark and foul', como no livro, para não virar céu noturno estrelado genérico.; A narração fala em 'siege of the north', expressão que o livro não usa; a cena deve seguir a guerra de Beleriand, não um cerco inventado. |
| I049 | 7 | corrigir | earendil, guerre-colere, silmarils, valar | Navio branco com remos dourados e velas como lua prateada (Vingilot): o prompt diz 'white-timbered' e 'golden oars', mas 'sails like the silver moon' está próximo, ok; falta apenas reforçar que o navio é Vingilot, não um navio genérico; Eärendil na proa, de costas ou perfil, com o Silmaril na testa: prompt já tem, mantido; Cena de narração pede a marcha da hoste de Valinor (estandartes brancos, Vanyar e Noldor) e a Guerra da Cólera; o prompt mostra só Eärendil no mar, sem a hoste nem o contexto de batalha; Ancalagon/Thangorodrim e as águias em torno do navio não aparecem, mas são obrigatórios da ficha guerre-colere se a cena fala da Guerra da Cólera; 'Silmaril ... shining with white-gold light like a star' está correto, mas a expressão 'like a star' sem limite pode levar a joia grande ou colorida; manter luz branca-dourada pequena; Cena mostra Eärendil sozinho no mar escuro: a narração diz que ele vem implorar aos Valar e que o exército se põe em marcha, então a imagem não representa o momento narrado (cena deslocada no tempo); 'sailing a dark western sea' com navio 'romantic 19th-century oil painting' é aceitável, mas o mar escuro não deve ser lido como navio sombrio |
| I050 | 6 | corrigir | earendil, elfes, guerre-colere, valar | Eärendil na proa do Vingilot, com o Silmaril preso à testa brilhando branco (earendil): hoje ele é nomeado na narração mas não aparece no prompt; Vingilot: navio branco de remos dourados e velas como lua prateada (earendil); Thorondor e as grandes águias reunidas em torno do navio (guerre-colere; ficha de Eärendil); Ancalagon, dragão negro alado caindo sobre os picos do Thangorodrim, que se partem (guerre-colere); Marcha da hoste de Valinor (Vanyar e Noldor sob estandartes brancos) em escala de paisagem, sem a cena de desembarque que o livro não descreve (guerre-colere); Desembarque de guerreiros de navios brancos numa praia escura: o livro não narra essa travessia. Diz que a hoste marchou para o norte da Terra-média, e Eärendil chegou a Valinor de navio, não a hoste; Navios brancos sem identificação podem ser lidos como o Vingilot ou como frota genérica; a ficha do Eärendil exige o navio dele com nome e traços próprios; Cena sem Eärendil apesar de a narração citá-lo: a ordem da narração (Eärendil implora, depois a hoste se põe em marcha) não aparece na imagem |
| I051 | 5 | bloqueio | guerre-colere, gwaihir, thangorodrim, thorondor, valar | Ancalagon como dragão alado negro gigantesco caindo sobre os picos do Thangorodrim, que se partem (ficha guerre-colere); o prompt diz só 'gigantic black winged dragon', sem ligá-lo a Ancalagon nem à queda sobre os picos; Hoste com estandartes brancos, Vanyar e Noldor (guerre-colere); ausente no prompt; Navio de Eärendil com luz branca: o prompt diz 'ship shining with white flame', o que está correto, mas Eärendil não é nomeado e não há ficha dele no índice; Thangorodrim com três picos negros e fumaça no topo: o prompt diz 'three black smoking peaks', adequado; faltam o rochedo e a planície devastada à frente; Thorondor e as águias aparecem em escala de sobrevoo distante, sem as garras ou elfo, o que é aceitável; porém o prompt não diferencia Thorondor (Primeira Era, ancestral) de Gwaihir (Terceira Era), e ambos aparecem juntos sem texto que o justifique; 'Gigantic black winged dragon falls burning from the clouds': 'burning' ainda não é proibido, mas cria a imagem de dragão em chamas, sem base no texto; Ancalagon apenas cai do céu, sem fogo descrito |
| I052 | 6 | bloqueio | guerre-colere, thangorodrim, valar | Hoste com estandartes brancos (Vanyar e Noldor), vista em escala de paisagem; Águias e o navio luminoso de Eärendil no céu; Ancalagon como dragão alado negro, não de quatro patas com cores vivas; Céu escurecido sobre o norte; Dragão descrito sem asas nem cor negra definida, o que pode sugerir criatura de jogo moderno; Queda do dragão sobre os picos como cena de destruição sem o contexto da Guerra da Ira (Ancalagon cai sobre as torres de Thangorodrim, que se quebram); Ausência de referência à hoste dos Valar, que é o foco da narração |
| I053 | 7 | corrigir | guerre-colere, morgoth | Estandartes brancos da hoste de Valinor (Vanyar e Noldor) ou ao menos a hoste em escala de paisagem, para ligar a cena à Guerra da Ira; Morgoth como figura de tamanho de torre, com armadura negra e coroa de ferro (já presente, mas o prompt deve deixar claro que a forma é de Morgoth, não de um gigante genérico); Referência ao Vide (Timeless Void) como escuridão sem estrelas, já presente; 'giant dark figure' com 'faceless' sem marcar a silhueta de Morgoth como Senhor sombrio: pode ser lido como monstro sem forma, proibido pela ficha; 'thrust out' sem o colapso das muralhas e das pits de Morgoth: a cena não mostra a derrota de Thangorodrim/Ancalagon, que é o evento da narração; Ausência de Ancalagon e de Thangorodrim quebrado: a narração fala de derrota definitiva, e a ficha descreve Eärendil e Ancalagon como ato final |
| I054 | 8 | corrigir | beleriand, ered-luin, guerre-colere | Ered Luin rachadas com o golfo entrando (o prompt mostra a brecha mas não nomeia a cadeia de montanhas azuis como a parte que se parte; está ok, mas a cordilheira deve aparecer como cadeia longa e alta); Beleriand como faixa de terra verde antes da queda (está descrita como planícies verdes, ok); 'Sea pouring into the green plains' sugere o mar entrando por um lugar genérico; o texto canônico diz que o golfo entrou pelo sul das Ered Luin em Ossiriand, e o Lhûn cai por novo curso (não precisa ser mostrado, mas não contradiz); 'dark sky' sem indicar a Guerra da Cólera: o cenário é o fim da batalha; falta a hoste/luz de Eärendil e águias que a ficha guerre-colere pede como obrigatório visível se a cena nomeia a guerra (a narração cita 'a grande bataille') |
| I055 | 6 | corrigir | beleriand, beren, luthien, tol-morwen | Tol Morwen: ilhota isolada no mar com uma grande pedra cinza de pé sobre o monte (ficha tol-morwen, obrigatório), que a narração destaca como a única coisa que ainda aparece; Beleriand (depois da queda): faixa costeira do Lindon entre montanhas azuis e o mar, com as Ered Luin rachadas e o golfo entrando (ficha beleriand); o prompt mostra só o fundo do mar; Escala de paisagem da queda (terra partida e mar invadindo), que a ficha pede e a narração sugere |

## Cena I045 · corrigir (6/10)

Está certo não mostrar rosto e não usar texto nem sangue, e a corrente aparece como objeto central, o que combina com Angainor na ficha. Está errado o salão de mármore branco vazio, que contradiz a fortaleza escura e subterrânea da ficha, e a sombra forte sem fonte de luz canônica. Corrija para salões escuros de pedra, destelhados, com estrelas no alto e a corrente quebrada no chão.

**Falta do obrigatório:**
- Fortaleza subterrânea sob montanhas escuras, no norte, iluminada só por luz de estrelas (antes do Sol e da Lua); o prompt não mostra nada disso
- Salões destelhados e portões quebrados, visíveis pela abertura do teto e pelas portas, como no fim da guerra
- A corrente Angainor, forjada por Aulë, como corrente de Melkor preso; o prompt mostra uma corrente de ferro sem identificá-la

**Induz ao proibido / contradiz o livro:**
- 'White marble hall' não aparece em Utumno, que é uma fortaleza escura e escavada; o mármore branco sugere Valinor ou Gondolin
- Sombra longa e nítida pede uma fonte de luz forte, o que não existe em Utumno antes do Sol e da Lua; só a luz das estrelas entrando pelo teto destruído é canônica

Prompt original:
```
A broken heavy iron chain lying on the floor of an empty white marble hall, a long dark shadow stretching away from it toward the open doors; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A broken heavy iron chain, Angainor, forged by Aulë, lying on the floor of a vast dark stone hall of an ancient underground fortress, its walls of black rock and its great pillars cracked; the roof above has been torn away and a few cold stars shine through the opening, the only light; the broken gates stand open at the far end, black mountain silhouettes beyond them under a night sky; a long faint shadow of the chain stretches across the stone floor toward the gates; no close-up of any face, figures absent or tiny; romantic 19th-century oil painting, dramatic starlight, muted cold palette of black, slate and pale silver, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I046 · corrigir (7/10)

O prompt acerta os três picos negros de cinza e escória com fumaça no topo, conforme a ficha de Thangorodrim, e respeita a negativa de rosto. Falta descrever a planície devastada diante do muro (Ard-galen) e deixar claro que a cena mostra o contexto de Angband sob os picos, sem torre nem castelo.

**Falta do obrigatório:**
- Ard-galen: planície devastada e imunda diante dos portões (a ficha de Angband pede a planície, o prompt só diz 'desolate plain' sem indicar a cinza e a escória)
- Cordilheira escura (Ered Engrin) como muro, já presente no prompt, mas sem indicar que Angband fica sob ela

**Induz ao proibido / contradiz o livro:**
- Narração diz 'règne depuis Angband, sous les trois pics': o prompt mostra só os picos e não Angband; isso é aceitável, mas a cena não contradiz o texto
- Prompt não proíbe fumaça 'wreathed' de forma a sugerir erupção de lava; está ok, mas vale reforçar que não há lava correndo

**Sem ficha:** Ered Engrin (Montanhas de Ferro) (fundo), Ard-galen (planície diante de Angband) (fundo)

Prompt original:
```
The three immense jagged black peaks of Thangorodrim, made of ash and slag and wreathed in smoke, rising above a dark mountain wall in the far north, a desolate plain before them; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The three immense jagged black peaks of Thangorodrim, built of ash and slag and black volcanic refuse, their summits wreathed in thick dark smoke, rising above a dark iron-grey mountain wall of the Ered Engrin in the far north; in the foreground a desolate, blighted plain of grey ash and scorched refuse (Ard-galen) stretches toward the mountains under a darkened northern sky; tiny hunched figures of orcs only at the foot of the rock, seen from afar; no lava flow, no castle, no tower, no close-up of any face; romantic 19th-century oil painting, dramatic low light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I047 · corrigir (6/10)

Acerta os três picos negros fumegantes no horizonte norte, que é o Thangorodrim, e as figuras pequenas sem close, em estilo fiel. Erra por deixar a planície genérica: o Silmarillion pede terra devastada de cinza diante dos montes e, ao fundo, a Beleriand florestada e fluvial, sem mar, já que a cena não mostra a queda. A entidade 'homens' (Edain) não tem ficha; aparece como figura de fundo.

**Falta do obrigatório:**
- Thangorodrim: a planície devastada à frente (cinza e escória, Ard-galen/Anfauglith) não aparece; o prompt diz só 'wide plain', que sugere campo aberto comum.
- Thangorodrim: os picos devem ser montes artificiais de cinza e escória, com precipício na face; o prompt diz só 'peaks', sem essa materialidade.
- Beleriand: a ficha diz terra de florestas, rios e colinas; a cena não mostra nenhum desses elementos, então o lugar não é reconhecível.

**Induz ao proibido / contradiz o livro:**
- 'Wide plain' sem devastação pode ser lido como estepe ou campo verde, o que a ficha de Beleriand proíbe como deserto ou terra vazia.
- 'Night' com fogueiras não é contraditório com o texto, mas o céu escuro sobre o norte precisa ser 'dark and foul', como no livro, para não virar céu noturno estrelado genérico.
- A narração fala em 'siege of the north', expressão que o livro não usa; a cena deve seguir a guerra de Beleriand, não um cerco inventado.

**Sem ficha:** Edain (homens) (fundo)

Prompt original:
```
During the long siege of the north, a line of watch-fires of elves and men on a wide plain at night facing three black smoking peaks on the northern horizon, small figures; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
During the long wars of Beleriand in the First Age, a line of watch-fires of Elves and Men burns at night across a scorched plain of grey ash and dust in the foreground, small figures seen from behind; further back, the dark outline of forest-covered hills and a river. On the northern horizon rise three towering black artificial peaks of ash and slag, sheer cliff faces on their flanks, their summits belching thick dark smoke into a foul darkened northern sky; no sea. Romantic 19th-century oil painting, dramatic firelight, no close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I049 · corrigir (7/10)

O navio de Eärendil está correto em linhas gerais: casco branco, remos dourados, velas prateadas e Silmaril branco-dourado na testa, conforme a ficha earendil. Porém a narração pede a Guerra da Cólera e a marcha da hoste dos Valar, e o prompt mostra apenas o navio no mar, sem a hoste de estandartes brancos, sem Thorondor/águias e sem a queda dos picos do Thangorodrim, faltando obrigatório da ficha guerre-colere.

**Falta do obrigatório:**
- Navio branco com remos dourados e velas como lua prateada (Vingilot): o prompt diz 'white-timbered' e 'golden oars', mas 'sails like the silver moon' está próximo, ok; falta apenas reforçar que o navio é Vingilot, não um navio genérico
- Eärendil na proa, de costas ou perfil, com o Silmaril na testa: prompt já tem, mantido
- Cena de narração pede a marcha da hoste de Valinor (estandartes brancos, Vanyar e Noldor) e a Guerra da Cólera; o prompt mostra só Eärendil no mar, sem a hoste nem o contexto de batalha
- Ancalagon/Thangorodrim e as águias em torno do navio não aparecem, mas são obrigatórios da ficha guerre-colere se a cena fala da Guerra da Cólera

**Induz ao proibido / contradiz o livro:**
- 'Silmaril ... shining with white-gold light like a star' está correto, mas a expressão 'like a star' sem limite pode levar a joia grande ou colorida; manter luz branca-dourada pequena
- Cena mostra Eärendil sozinho no mar escuro: a narração diz que ele vem implorar aos Valar e que o exército se põe em marcha, então a imagem não representa o momento narrado (cena deslocada no tempo)
- 'sailing a dark western sea' com navio 'romantic 19th-century oil painting' é aceitável, mas o mar escuro não deve ser lido como navio sombrio

Prompt original:
```
Eärendil the Mariner at the prow of his white-timbered ship with golden oars and sails like the silver moon, the Silmaril bound upon his brow shining with white-gold light like a star, sailing a dark western sea, seen from far behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Eärendil the Mariner standing at the prow of Vingilot, his white-timbered ship with golden oars and sails pale as the silver moon, the Silmaril bound upon his brow shining white-gold like a small star, his figure small and seen from behind in profile; sailing across a dark western sea under a sky full of great eagles circling the ship; far beyond, on the shore, a host of the Valar and Vanyar marching beneath white banners toward the distant black peaks of Thangorodrim; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I050 · corrigir (6/10)

Acerto: estandartes brancos, Vanyar e Noldor em armaduras claras, guerreiros de costas e pequenos, sem rosto, sem sangue e sem texto, como pede a ficha da guerra. Erro: o prompt inventa um desembarque de navios numa praia escura, que a ficha da Guerra da Cólera não traz (o texto fala de uma marcha para o norte), e deixa de fora Eärendil, o Vingilot, o Silmaril e Ancalagon, que a narração e as fichas exigem.

**Falta do obrigatório:**
- Eärendil na proa do Vingilot, com o Silmaril preso à testa brilhando branco (earendil): hoje ele é nomeado na narração mas não aparece no prompt
- Vingilot: navio branco de remos dourados e velas como lua prateada (earendil)
- Thorondor e as grandes águias reunidas em torno do navio (guerre-colere; ficha de Eärendil)
- Ancalagon, dragão negro alado caindo sobre os picos do Thangorodrim, que se partem (guerre-colere)
- Marcha da hoste de Valinor (Vanyar e Noldor sob estandartes brancos) em escala de paisagem, sem a cena de desembarque que o livro não descreve (guerre-colere)

**Induz ao proibido / contradiz o livro:**
- Desembarque de guerreiros de navios brancos numa praia escura: o livro não narra essa travessia. Diz que a hoste marchou para o norte da Terra-média, e Eärendil chegou a Valinor de navio, não a hoste
- Navios brancos sem identificação podem ser lidos como o Vingilot ou como frota genérica; a ficha do Eärendil exige o navio dele com nome e traços próprios
- Cena sem Eärendil apesar de a narração citá-lo: a ordem da narração (Eärendil implora, depois a hoste se põe em marcha) não aparece na imagem

Prompt original:
```
The host of the West landing for the War of Wrath: an army of elves in white and gold armour under white banners stepping from tall white ships onto a dark shore, radiant faceless figures of light among them, seen from far behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The host of Valinor marching north across the broken grey lands of Middle-earth in the War of Wrath, beneath white banners carried high: Vanyar and Noldor elves in pale silver and white armour, small figures seen from far behind, no close-up of any face, faceless radiant figures of light moving among them. In the night sky above, the ship Vingilot sails with golden oars and sails pale as the silver moon, Eärendil standing at its prow with a white-gold Silmaril glowing on his brow, great eagles gathered around the ship. Far to the north, the black peaks of Thangorodrim break and crumble under the fall of a huge black winged dragon, Ancalagon, lit by pale light. Romantic 19th-century oil painting, dramatic luminous sky, no text, no letters, no frame, no blood, no film or actor likeness.
```

## Cena I051 · bloqueio (5/10)

Está certo o céu escurecido, os três picos fumegantes do Thangorodrim, o dragão negro alado e o navio de luz branca, todos citados nas fichas. Falta nomear e ligar o dragão a Ancalagon caindo sobre os picos, e incluir a hoste de Valar com estandartes brancos; Gwaihir não tem papel nesta passagem (a narração cita só Valar e dragões), e Thorondor é o único que aparece na ficha de Eärendil. Eärendil e Vingilot sem ficha no índice são centrais no episódio e devem ser descritos no prompt.

**Falta do obrigatório:**
- Ancalagon como dragão alado negro gigantesco caindo sobre os picos do Thangorodrim, que se partem (ficha guerre-colere); o prompt diz só 'gigantic black winged dragon', sem ligá-lo a Ancalagon nem à queda sobre os picos
- Hoste com estandartes brancos, Vanyar e Noldor (guerre-colere); ausente no prompt
- Navio de Eärendil com luz branca: o prompt diz 'ship shining with white flame', o que está correto, mas Eärendil não é nomeado e não há ficha dele no índice
- Thangorodrim com três picos negros e fumaça no topo: o prompt diz 'three black smoking peaks', adequado; faltam o rochedo e a planície devastada à frente

**Induz ao proibido / contradiz o livro:**
- Thorondor e as águias aparecem em escala de sobrevoo distante, sem as garras ou elfo, o que é aceitável; porém o prompt não diferencia Thorondor (Primeira Era, ancestral) de Gwaihir (Terceira Era), e ambos aparecem juntos sem texto que o justifique
- 'Gigantic black winged dragon falls burning from the clouds': 'burning' ainda não é proibido, mas cria a imagem de dragão em chamas, sem base no texto; Ancalagon apenas cai do céu, sem fogo descrito

**Sem ficha:** Ancalagon, o Negro (dragão alado), Eärendil e o navio Vingilot

Prompt original:
```
In a storm-dark sky above three black smoking peaks, a gigantic black winged dragon falls burning from the clouds, while Thorondor and the great eagles and a ship shining with white flame fly above it, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A storm-dark sky above three black smoking peaks of Thangorodrim, their rock piled as ash and slag, dark smoke pouring from their tops over a devastated plain; a gigantic black winged dragon, Ancalagon the Black, falls from the clouds toward the peaks, which are breaking in his ruin; Thorondor, King of Eagles, with his vast brown and gold wings, and great eagles fly high above; far off, a ship shining with pure white flame, Vingilot, bears Eärendil across the sky; the host of the Valar with white banners in the distance, seen as light and silhouette only; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I052 · bloqueio (6/10)

Acerta ao mostrar os três picos negros de Thangorodrim com fumaça e ao evitar rostos e sangue, como manda a ficha. Falha ao omitir a hoste de Valinor com estandartes brancos e as águias e o navio de Eärendil, obrigatórios na ficha guerre-colere; Ancalagon, central à cena, não tem ficha no índice e precisa ser descrito como dragão alado negro (informação do Silmarillion, cap. 24, consultado na ficha da guerra).

**Falta do obrigatório:**
- Hoste com estandartes brancos (Vanyar e Noldor), vista em escala de paisagem
- Águias e o navio luminoso de Eärendil no céu
- Ancalagon como dragão alado negro, não de quatro patas com cores vivas
- Céu escurecido sobre o norte

**Induz ao proibido / contradiz o livro:**
- Dragão descrito sem asas nem cor negra definida, o que pode sugerir criatura de jogo moderno
- Queda do dragão sobre os picos como cena de destruição sem o contexto da Guerra da Ira (Ancalagon cai sobre as torres de Thangorodrim, que se quebram)
- Ausência de referência à hoste dos Valar, que é o foco da narração

**Sem ficha:** Ancalagon, o dragão negro

Prompt original:
```
The three immense black peaks of Thangorodrim breaking and collapsing under the fallen body of a gigantic black dragon, rock and smoke pouring down, fiery glow beneath, seen from far away at the scale of a landscape; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Three immense black peaks of Thangorodrim, threefold towers of ash and slag, breaking and collapsing under the falling body of a gigantic winged black dragon, Ancalagon the Black, rock and dark smoke pouring down from the broken summits, a fiery glow beneath; across the darkened northern plain a host marching under white banners, Vanyar and Noldor in silver armour seen small at the scale of a landscape; above, great eagles wheeling and the shining white ship of Eärendil with its bright flame in the sky; dark foul smoke over the northern sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I053 · corrigir (7/10)

A figura negra, a coroa de ferro e a escuridão sem estrelas estão corretos e respeitam a regra de não mostrar o rosto de Morgoth. O prompt, porém, trata Morgoth como monstro sem forma e não mostra a hoste de Valinor, os estandartes brancos nem a queda do Thangorodrim, que a ficha de guerre-colere exige; a Porta da Noite além das muralhas do mundo é detalhe livre, pois o texto não a descreve.

**Falta do obrigatório:**
- Estandartes brancos da hoste de Valinor (Vanyar e Noldor) ou ao menos a hoste em escala de paisagem, para ligar a cena à Guerra da Ira
- Morgoth como figura de tamanho de torre, com armadura negra e coroa de ferro (já presente, mas o prompt deve deixar claro que a forma é de Morgoth, não de um gigante genérico)
- Referência ao Vide (Timeless Void) como escuridão sem estrelas, já presente

**Induz ao proibido / contradiz o livro:**
- 'giant dark figure' com 'faceless' sem marcar a silhueta de Morgoth como Senhor sombrio: pode ser lido como monstro sem forma, proibido pela ficha
- 'thrust out' sem o colapso das muralhas e das pits de Morgoth: a cena não mostra a derrota de Thangorodrim/Ancalagon, que é o evento da narração
- Ausência de Ancalagon e de Thangorodrim quebrado: a narração fala de derrota definitiva, e a ficha descreve Eärendil e Ancalagon como ato final

**Sem ficha:** Porta da Noite / muralhas do mundo (fundo)

Prompt original:
```
Beyond the edge of the world, a giant dark figure like a tower in black armour with an iron crown, utterly faceless, seen from very far away, is thrust out through a vast dark door in the walls of the world into a starless black void, tiny in the frame, faint white light behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Beyond the edge of the world, in the Timeless Void, a colossal dark Lord seen from very far away, tall as a tower, clad in black iron armour, an iron crown on his head, his hands burned black, a vast black shield at his side, his face hidden in shadow; he is being cast out through an immense dark gate set in the walls of the world, pale starless black void around him, faint white light behind the gate; far below at the edge of the world, the host of the Valar marches under white banners, Vanyar and Noldor in shining elven armour, the peaks of Thangorodrim breaking apart; tiny figures, small in the frame, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I054 · corrigir (8/10)

A cena acerta a queda de Beleriand, o mar invadindo e a escala de paisagem, e não mostra rostos nem sangue. Faltam, porém, a cordilheira das Ered Luin como cadeia rompida (obrigatório da ficha ered-luin) e a referência à Guerra da Cólera no céu (estandartes brancos, águias, navio de Eärendil ou dragão negro caindo), que a narração chama de grande bataille; sem isso o quadro fica genérico.

**Falta do obrigatório:**
- Ered Luin rachadas com o golfo entrando (o prompt mostra a brecha mas não nomeia a cadeia de montanhas azuis como a parte que se parte; está ok, mas a cordilheira deve aparecer como cadeia longa e alta)
- Beleriand como faixa de terra verde antes da queda (está descrita como planícies verdes, ok)

**Induz ao proibido / contradiz o livro:**
- 'Sea pouring into the green plains' sugere o mar entrando por um lugar genérico; o texto canônico diz que o golfo entrou pelo sul das Ered Luin em Ossiriand, e o Lhûn cai por novo curso (não precisa ser mostrado, mas não contradiz)
- 'dark sky' sem indicar a Guerra da Cólera: o cenário é o fim da batalha; falta a hoste/luz de Eärendil e águias que a ficha guerre-colere pede como obrigatório visível se a cena nomeia a guerra (a narração cita 'a grande bataille')

Prompt original:
```
The sea pouring into the green plains of Beleriand through a great gap broken in the blue mountains, whole forests and hills sinking beneath the waves, dark sky, seen from high above; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Seen from high above, the Great Sea pouring inland through a great gap broken in the long, tall, blue-hazed chain of the Ered Luin mountains, snow on their peaks, the chain split apart at its southern end; green forested plains and rolling hills of Beleriand, beech and oak woods and rivers, sinking beneath the waves in tumbling white foam; in the dark sky above, a few great white-flamed birds and a faint shining ship-light, and far off the shattered black silhouette of a towering winged dragon falling onto broken peaks; no close-up of any face, no figures in foreground, no blood, no bodies; romantic 19th-century oil painting, dramatic light, no text, no letters, no frame, no film or actor likeness
```

## Cena I055 · corrigir (6/10)

Acerta ao mostrar Doriath afundada, com faias e carvalhos, luz descendo pela água e sem rostos, conforme a ficha de beleriand (floresta de faias/carvalhos é livre). Falha por omitir o que a narração destaca: a pedra de Túrin (Tol Morwen) e a costa nova do Lindon com as montanhas azuis; Beren e Lúthien são nomeados, mas não precisam aparecer na cena.

**Falta do obrigatório:**
- Tol Morwen: ilhota isolada no mar com uma grande pedra cinza de pé sobre o monte (ficha tol-morwen, obrigatório), que a narração destaca como a única coisa que ainda aparece
- Beleriand (depois da queda): faixa costeira do Lindon entre montanhas azuis e o mar, com as Ered Luin rachadas e o golfo entrando (ficha beleriand); o prompt mostra só o fundo do mar
- Escala de paisagem da queda (terra partida e mar invadindo), que a ficha pede e a narração sugere

Prompt original:
```
The drowned forest of Doriath: huge ancient beech and oak trunks and roots standing on the sea floor under clear green water, light rays coming down from the surface; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Cinematic romantic 19th-century oil painting, Ken Burns framing. Split composition: in the foreground, underwater, huge ancient beech and oak trunks and gnarled roots standing on a sunken forest floor under clear green water, shafts of pale light descending from the surface, drifting motes of light; in the middle distance, the surface above shows a grey-green sea and a small rocky islet, Tol Morwen, with a single tall great grey standing stone upon a low mound, rising alone out of the waves, carved surface blank with no legible letters; in the far distance, a broken grey coastline of a narrow strip of land, the Lindon, under a range of blue mountains (the Blue Mountains, Ered Luin) with a great gap torn in them where the sea floods inland. No human figures, no close-up of any face, no text, no letters, no inscriptions, no frame, no blood, no film or actor likeness.
```
