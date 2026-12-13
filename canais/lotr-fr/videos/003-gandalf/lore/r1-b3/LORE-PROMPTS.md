# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 60 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.030 · 12/12/2026 21:04 · `tools/lore_check.py prompts`
- Resultado: passa 5 · corrigir 15 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Ancalagon, dragão alado negro, Anneau Unique, Armenelos, Númenor, Terra-média devastada (ruínas fumegantes), Thangorodrim, Thorondor, Tol Morwen, Umbar, Vingilot, grande hoste de homens

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I049 | 6 | corrigir | earendil, guerre-colere, valar | Silmaril branco-dourado preso à testa de Eärendil, brilhando como luz própria (o prompt diz 'brilhante jóia branca', o que está próximo, mas falta o Silmaril como fonte de luz); Hoste de Valinor com estandartes brancos (Vanyar e Noldor), exigida pela ficha guerre-colere; Ancalagon como dragão alado negro caindo sobre os picos do Thangorodrim, que se partem; Águias e Thorondor em volta do navio luminoso no céu; Valar só como luz ou silhueta, sem rosto; Cena de navio no mar escuro sem a hoste da guerra: a narração fala da marcha do exército do Oeste, mas o prompt mostra só Eärendil, sem a guerra; Silmaril não aparece como jóia de luz própria; 'sails like the silver moon' está correto, mas 'dark western sea' sugere mar escuro sem a luz do Silmaril |
| I050 | 5 | corrigir | earendil, guerre-colere, thangorodrim, thorondor, valar | Eärendil nomeado na narração e sem descrição visível: se aparecer, deve estar na proa de Vingilot, navio branco com remos dourados e velas como lua prateada, com o Silmaril brilhando branco na testa (ficha earendil); Estandartes da hoste devem ser brancos (ficha guerre-colere); o prompt diz só 'tall banners'; Escala de batalha/paisagem sugerida, com a hoste marchando para o norte (ficha guerre-colere); 'Great white ships' e 'dark shore' inventam um desembarque por mar que o texto não narra: o capítulo 24 não diz como a hoste de Valinor chegou à Terra-média, e navios brancos confundem-se com Vingilot; Sem Eärendil nem Vingilot na cena, a narração que cita Eärendil fica sem correspondência visual |
| I051 | 6 | corrigir | earendil, guerre-colere, gwaihir, thangorodrim, thorondor, valar | Hoste dos Valar com estandartes brancos (Vanyar e Noldor), em escala de paisagem, visível na planície; Thangorodrim com os picos se partindo ou desabando, não só fumegando; Thorondor (Rei das Águias da Primeira Era) como o bando de águias, em vez de Gwaihir, que é da Terceira Era; Navio de Eärendil (Vingilot) branco, com remos dourados e velas como lua prateada, e o Silmaril brilhando na testa do marinheiro; Gwaihir é personagem da Terceira Era; a Guerra da Cólera é da Primeira Era, e o cânone põe Thorondor como capitão das águias (ficha thorondor e ficha earendil); Dragão 'burning' sem indicar que é Ancalagon, o negro, caindo sobre o Thangorodrim: o prompt não fixa o alvo da queda, e o dragão de chamas vivas pode virar o dragão colorido de jogo que a ficha proíbe; Navio apenas 'shining', sem as cores canônicas (branco e dourado), pode sair como nave de fantasia |
| I052 | 8 | corrigir | guerre-colere, thangorodrim, valar | Estandartes brancos da hoste de Valinor (só aparecem em faixas de fundo; a cena não os mostra); Ancalagon, dragão alado negro caindo sobre os picos (a cena fala em 'ruína', mas não mostra a queda do dragão); Céu escurecido com fumaça ao norte e, se possível, luz de Eärendil/águias no céu; 'fiery glow beneath them' sugere lava vermelha escorrendo como cenário padrão, o que a ficha proíbe fora dos momentos de erupção; o texto fala em ruína, não em lava |
| I053 | 6 | corrigir | guerre-colere, morgoth | Porta da Noite além das muralhas do mundo (ficha guerre-colere permite escuridão, mas a cena deve indicar a queda de Morgoth na guerra, não uma figura solitária sem contexto); Morgoth sugerido apenas por sombra, coroa de ferro ou mãos negras, por regra do canal (ficha morgoth); Contexto da guerra: hoste de Valinor com estandartes brancos, ou Thangorodrim partido, ou Ancalagon caindo; A figura 'tiny dark figure' não identifica Morgoth; o prompt não sugere a coroa de ferro nem a silhueta de torre, e a leitura pode virar um humano comum (proibido pela ficha morgoth); Sem as sombras de armadura, o prompt não cumpre a regra de sugerir Morgoth sem rosto |
| I054 | 6 | corrigir | beleriand, guerre-colere | Ered Luin rachadas com golfo do mar entrando (a cena mostra o mar invadindo planícies verdes, mas não as montanhas Azuis rompidas); Lindon/faixa costeira como resíduo, se a cena quiser mostrar o após; Ancalagon, Eärendil e águias não aparecem, mas a narração (N048) fala só da queda do Beleriand, então não são obrigatórios aqui; 'Whole forests and hills sinking' e 'green plains' sugerem Beleriand como terra intacta; a ficha pede floresta submersa e costas novas, o que está ok, mas 'sea pouring into wide green plains' sem a ruptura das Ered Luin é vago e pode virar inundação genérica; 'Seen from high above' e 'dark sky' aceitáveis; nenhum elemento de filme encontrado |
| I055 | 5 | corrigir | beleriand, beren, luthien, tol-morwen | Tol Morwen: uma ilhota isolada no mar com uma grande pedra cinza de pé sobre o monte (a única coisa que a narração diz que ainda aparece sobre as ondas); Beleriand depois da queda: uma faixa costeira (Lindon) entre montanhas azuis e o mar, como resto do reino; Escala de paisagem da queda (terra partida e mar invadindo), que a ficha de Beleriand pede e o prompt não mostra |
| I056 | 9 | passa | beleriand, beren, luthien, tol-morwen | — |
| I058 | 4 | corrigir | morgoth | Ligação visível ao Morgoth/Primeira Era: a cena não mostra nada que remeta à Primeira Era nem à ruína de Morgoth (ex.: silhueta de sombra, coroa de ferro ou mãos negras ao fundo, se o gerador puder sugerir sem rosto); Descrição da terra devastada como Beleriand/Angband após a Guerra da Ira, não uma paisagem genérica; A figura é 'hooded dark figure' pequena e comum, o que a lê como humano fugitivo e não como serviçal poderoso de Morgoth (ficha: 'monstro sem forma' e 'figura humana comum' são proibidos); Cena noturna com fumaça e fuga para leste sugere Sauron/Nazgûl do filme; a ficha não autoriza esse imaginário e o livro não diz que o fugitivo é encapuzado ou vai para leste; Falta de coerência com a narração: o texto fala de um serviçal muito poderoso que se esconde na Terra-média, e o prompt mostra alguém comum fugindo sozinho, o que enfraquece a ameaça descrita |
| I059 | 9 | passa | sauron | — |
| I060 | 8 | passa | numenor, taniquetil, valar | — |
| I061 | 4 | corrigir | sauron | Sauron não aparece na cena, e a narração pede que ele forje o Anel na Segunda Era; a forma bela/nobre de Sauron, de longe, encapuzada ou de costas, sem rosto, pode indicar sua presença sem mostrar um monstro; Cidade portuária branca de Númenor: a ficha sauron não a descreve, mas a bíblia pede identidade da cidade; o prompt diz 'great harbour city' sem identificar Armenelos ou a costa de Númenor; Os navios de velas brancas e a baía verde estão em contexto de Númenor sem ancoragem textual no prompt; o livro fala de grandes navios e do poder marítimo, o que é aceitável; O prompt não mostra Sauron, mas a narração o cita; sem a presença dele a cena não ilustra a frase 'Sauron forge l'Anneau'; Cena de cidade costeira sem identidade própria pode sugerir uma cidade genérica, contrariando a regra de fidelidade a cidade nomeada |
| I062 | 5 | corrigir | anneau-unique, orodruin, sauron | Segunda Era: Sauron em forma nobre e bela, visto de longe, de costas ou encapuzado, sem rosto (a cena só mostra uma mão, sem essa figura); Anel de ouro liso, sem pedra e sem gravação visível fora do fogo (o prompt já cumpre, mas deve ficar explícito); 'dark gauntleted hand' sugere armadura de guerra e forma sombria, que lembram o Sauron de filme (armadura e forma de Terceira Era), não a forma bela da Segunda Era; 'dark hand' pode ser lido como forma monstruosa ou demoníaca, proibida na Segunda Era antes da Queda; Câmara vulcânica genérica não identifica Orodruin (Monte da Perdição), onde o Anel foi forjado no livro |
| I063 | 6 | corrigir | ar-pharazon, gandalf, numenor, sauron | Sauron deve aparecer sozinho e sem batalha, humilhando-se diante de Ar-Pharazôn (ficha sauron e ar-pharazon); o prompt atual não mostra Sauron nem a cena de submissão; Trono em morro com tendas azuis, douradas e brancas em volta, como campo de flores (ficha ar-pharazon, cena de Umbar), ou mármore branco e cidade de Armenelos (ficha numenor), conforme a cena escolhida; O prompt põe o rei num salão de mármore branco, sem morro nem tendas de Umbar; a ficha descreve o pavilhão no alto de um morro em Umbar, e a cena de Armenelos não tem trono dourado descrito no canal; A narração diz que Ar-Pharazôn 'fait exactement ce que Gandalf n'aura pas le droit de faire', mas o prompt não mostra Gandalf, o que é livre; não há contradição com o livro, pois Gandalf não aparece na cena |
| I065 | 8 | passa | numenor, sauron | — |
| I067 | 5 | corrigir |  | identificar quem é o vencedor: a narração ("Et il gagne. Sans livrer bataille.") não nomeia personagem nem grupo, e o prompt não tem entidade associada; o prompt não descreve nenhum elemento canônico específico (hoste, estandartes e pavilhão são genéricos e podem servir a qualquer exército); as cores azul, ouro e branco das tendas e o trono no topo do morro são detalhes não sustentados por nenhuma ficha; se a cena for de outro povo ou lugar, o gerador pode criar uma hoste inventada |
| I069 | 6 | corrigir | ar-pharazon, numenor, sauron | Ar-Pharazôn visível: rei humano de grande porte e majestade, com insígnias douradas (o Dourado), sentado no trono; no prompt o trono aparece sem o rei; Gesto de humilhação de Sauron diante do trono (a narração é o momento em que ele se humilha), e não só a aproximação |
| I070 | 8 | corrigir | ar-pharazon, morgoth, numenor, sauron | Pavilhão e trono no alto de um morro, com tendas azuis, douradas e brancas em volta, como um campo de flores (o prompt diz apenas tendas de azul, dourado e branco sem a cena do morro/trono ao alto).; A narração diz 'Le Seigneur des Ténèbres, à genoux' e 'vaincre Sauron par la peur', mas a ficha de Sauron e Akallabêth dizem que ele se humilhou e assentiu sem batalha; o prompt está correto ao não mostrar luta, porém a figura não deve ser lida como ajoelhada diante de um inimigo derrotado em combate. Além disso, o prompt chama Sauron de 'tall figure ... bows low', o que é fiel ao 'humbled himself'.; Ar-Pharazôn descrito como 'golden crown' e 'golden robes' está coerente com a ficha ('o Dourado'). |
| I071 | 9 | passa | ar-pharazon, numenor, sauron | — |
| I072 | 5 | corrigir | numenor, sauron | Sauron na Segunda Era deve aparecer com figura nobre e bela, encapuzada e de costas, sem rosto; o prompt não descreve essa aparência; Ilha reconhecível como Númenor: vista de longe, com a montanha central (Meneltarma) alta, íngreme e isolada, de cume aberto e sem templo; Mar calmo e navio grande de porto, que a ficha de Númenor sugere (cidades de pedra e grandes navios), sem fixar detalhes que o livro não dá; 'Dark figure' e 'dark hooded' lêem como sombra maligna ou Nazgûl; na Segunda Era Sauron era belo (Annatar), e a sombra pertence à Terceira Era; 'Green island' e 'tall mountain' sem especificar a montanha central levam a uma ilha qualquer, não a Númenor; Risco de o gerador colocar uma estrutura no cume da montanha, o que a ficha proíbe (Meneltarma sem templo) |

## Cena I049 · corrigir (6/10)

Acertos: navio branco com remos dourados e velas como lua prateada, Eärendil na proa com a jóia na testa, sem close de rosto, conforme a ficha earendil. Erros: a cena mostra só a viagem do marinheiro e ignora a Guerra da Cólera que a narração anuncia (hoste dos Valar, estandartes brancos, Ancalagon e a queda do Thangorodrim, citados em guerre-colere); Thangorodrim, Thorondor e Vingilot aparecem sem ficha e precisam de descrição no prompt.

**Falta do obrigatório:**
- Silmaril branco-dourado preso à testa de Eärendil, brilhando como luz própria (o prompt diz 'brilhante jóia branca', o que está próximo, mas falta o Silmaril como fonte de luz)
- Hoste de Valinor com estandartes brancos (Vanyar e Noldor), exigida pela ficha guerre-colere
- Ancalagon como dragão alado negro caindo sobre os picos do Thangorodrim, que se partem
- Águias e Thorondor em volta do navio luminoso no céu
- Valar só como luz ou silhueta, sem rosto

**Induz ao proibido / contradiz o livro:**
- Cena de navio no mar escuro sem a hoste da guerra: a narração fala da marcha do exército do Oeste, mas o prompt mostra só Eärendil, sem a guerra
- Silmaril não aparece como jóia de luz própria; 'sails like the silver moon' está correto, mas 'dark western sea' sugere mar escuro sem a luz do Silmaril

**Sem ficha:** Vingilot (fundo), Thangorodrim (fundo), Thorondor (fundo)

Prompt original:
```
Eärendil the Mariner on his ship, a white-timbered ship with golden oars and sails like the silver moon, sailing a dark western sea, a brilliant white jewel bound upon his brow shining like a star, seen from far behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Eärendil the Mariner standing at the prow of Vingilot, a white-timbered ship with golden oars and sails pale as the silver moon, its hull glowing, sailing across a vast dark western sky over the sea; a white-gold Silmaril bound upon his brow, shining with its own light like a star; seen from far behind, his face hidden; in the distance, a host of white banners advancing as the Vanyar and Noldor march under the Valar, their figures only silhouettes of light; great eagles circling the ship in the air, a winged black dragon falling from the sky onto jagged mountain peaks of Thangorodrim that are breaking apart; no close-up of any face; romantic 19th-century oil painting, dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I050 · corrigir (5/10)

Acerta nos Vanyar e Noldor de armaduras brancas e douradas, nas figuras de luz sem rosto e na ausência de close, conforme as fichas guerre-colere e valar. Erra ao inventar navios brancos e uma costa escura, que não estão no texto e se confundem com Vingilot, e ao não mostrar os estandartes brancos nem a relação com Eärendil narrado.

**Falta do obrigatório:**
- Eärendil nomeado na narração e sem descrição visível: se aparecer, deve estar na proa de Vingilot, navio branco com remos dourados e velas como lua prateada, com o Silmaril brilhando branco na testa (ficha earendil)
- Estandartes da hoste devem ser brancos (ficha guerre-colere); o prompt diz só 'tall banners'
- Escala de batalha/paisagem sugerida, com a hoste marchando para o norte (ficha guerre-colere)

**Induz ao proibido / contradiz o livro:**
- 'Great white ships' e 'dark shore' inventam um desembarque por mar que o texto não narra: o capítulo 24 não diz como a hoste de Valinor chegou à Terra-média, e navios brancos confundem-se com Vingilot
- Sem Eärendil nem Vingilot na cena, a narração que cita Eärendil fica sem correspondência visual

Prompt original:
```
The host of the West: an army of elves in white and gold armour with tall banners, radiant faceless figures of light among them, marching from great white ships onto a dark shore, seen from far behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The host of the West marching to war: a vast host of Vanyar and Noldor elves in white and gold armour beneath tall white banners, radiant faceless figures of light walking among them, marching across a broad devastated plain under a darkened northern sky toward distant black peaks of ash and slag wreathed in dark smoke; high above, a small white ship with golden oars and sails pale as the silver moon, a far distant figure at its prow with a white star-bright jewel on his brow; seen from far behind, figures small in the landscape; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I051 · corrigir (6/10)

Está certo o dragão alado negro e gigantesco, os três picos negros fumegando, a ausência de rostos e a luz de navio. Está errado usar Gwaihir, personagem da Terceira Era, para as águias da Guerra da Cólera (ficha gwaihir e ficha thorondor), e falta a hoste dos Valar com estandartes brancos e a queda do Thangorodrim (ficha guerre-colere).

**Falta do obrigatório:**
- Hoste dos Valar com estandartes brancos (Vanyar e Noldor), em escala de paisagem, visível na planície
- Thangorodrim com os picos se partindo ou desabando, não só fumegando
- Thorondor (Rei das Águias da Primeira Era) como o bando de águias, em vez de Gwaihir, que é da Terceira Era
- Navio de Eärendil (Vingilot) branco, com remos dourados e velas como lua prateada, e o Silmaril brilhando na testa do marinheiro

**Induz ao proibido / contradiz o livro:**
- Gwaihir é personagem da Terceira Era; a Guerra da Cólera é da Primeira Era, e o cânone põe Thorondor como capitão das águias (ficha thorondor e ficha earendil)
- Dragão 'burning' sem indicar que é Ancalagon, o negro, caindo sobre o Thangorodrim: o prompt não fixa o alvo da queda, e o dragão de chamas vivas pode virar o dragão colorido de jogo que a ficha proíbe
- Navio apenas 'shining', sem as cores canônicas (branco e dourado), pode sair como nave de fantasia

Prompt original:
```
In a storm-dark sky above three black smoking peaks, a gigantic black winged dragon falls burning out of the clouds while great eagles and a ship shining with white light fly above it, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, dramatic chiaroscuro, seen from far away, no close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness. In a storm-dark northern sky above three towering black peaks of ash and slag, their tops wreathed in thick dark smoke, the Thangorodrim mountains split and crumble. A gigantic black winged dragon, scaleless black body, wings spread wide like the sails of a ship, plunges burning out of the clouds toward the broken peaks. Around it a flock of great brown-and-gold eagles, the eagles of Thorondor, King of Eagles, wheel through the smoke. High in the sky a white ship with golden oars and sails like the silver moon, shining with white light, carries a tiny distant figure with a white radiance on its brow. Far below, across a devastated plain, a vast host of tiny figures in ranks marches beneath white banners, the Vanyar and the Noldor, figures seen from behind, faceless, with light like the Valar above them.
```

## Cena I052 · corrigir (8/10)

Os três picos negros, a fumaça e a escala de paisagem estão corretos e seguem a ficha de Thangorodrim. Falta mostrar a hoste de Valinor com estandartes brancos e a queda de Ancalagon, e o brilho vermelho embaixo induz a lava que a ficha proíbe como cenário padrão.

**Falta do obrigatório:**
- Estandartes brancos da hoste de Valinor (só aparecem em faixas de fundo; a cena não os mostra)
- Ancalagon, dragão alado negro caindo sobre os picos (a cena fala em 'ruína', mas não mostra a queda do dragão)
- Céu escurecido com fumaça ao norte e, se possível, luz de Eärendil/águias no céu

**Induz ao proibido / contradiz o livro:**
- 'fiery glow beneath them' sugere lava vermelha escorrendo como cenário padrão, o que a ficha proíbe fora dos momentos de erupção; o texto fala em ruína, não em lava

**Sem ficha:** Ancalagon, dragão alado negro (fundo)

Prompt original:
```
Three immense jagged black peaks collapsing in ruin, rock and smoke falling, a great fiery glow beneath them, seen from far away at the scale of a landscape; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Three immense jagged black peaks of ash and slag rising over a devastated northern plain, collapsing in ruin, their broken summits wreathed in dark smoke; a black winged dragon, Ancalagon, falling from the sky onto the broken towers; a distant host marching across the plain beneath white banners, small figures seen from afar, faces not visible; a dark sky over the north with a faint white light of a ship and great eagles in the heights; seen from far away at the scale of a landscape; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no bodies in the foreground, no film or actor likeness
```

## Cena I053 · corrigir (6/10)

O prompt acerta no que não mostra: nenhum rosto, sem sangue, sem texto e no estilo do canal. Falha por não descrever o obrigatório visível da cena: a expulsão de Morgoth pela Porta da Noite no fim da Guerra da Ira, com a hoste de Valinor e os picos de Thangorodrim partidos, e a figura de Morgoth sugerida como sombra imensa com coroa de ferro (ficha morgoth), e não como uma silhueta anônima.

**Falta do obrigatório:**
- Porta da Noite além das muralhas do mundo (ficha guerre-colere permite escuridão, mas a cena deve indicar a queda de Morgoth na guerra, não uma figura solitária sem contexto)
- Morgoth sugerido apenas por sombra, coroa de ferro ou mãos negras, por regra do canal (ficha morgoth)
- Contexto da guerra: hoste de Valinor com estandartes brancos, ou Thangorodrim partido, ou Ancalagon caindo

**Induz ao proibido / contradiz o livro:**
- A figura 'tiny dark figure' não identifica Morgoth; o prompt não sugere a coroa de ferro nem a silhueta de torre, e a leitura pode virar um humano comum (proibido pela ficha morgoth)
- Sem as sombras de armadura, o prompt não cumpre a regra de sugerir Morgoth sem rosto

Prompt original:
```
A tiny dark figure cast out through a vast dark door in the walls of the world into a starless black void, seen from very far away, faint light behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A colossal dark shadow, suggested only as a towering silhouette in black iron armour with a broken iron crown and blackened hands, being hurled through a vast dark door in the walls of the world into a starless timeless void; no face visible, only shadow. Far below, the broken peaks of Thangorodrim split and smoke, and white banners of the host of the Valar march across a ruined plain at the edge of the dark; faint white light of the ship Vingilot and great eagles in the sky. Romantic 19th-century oil painting, dramatic chiaroscuro, wide landscape scale, figures small and distant, seen from far away; no close-up of any face; no text, no letters, no frame, no blood, no film or actor likeness.
```

## Cena I054 · corrigir (6/10)

O prompt capta a ideia de terra se partindo e o mar invadindo, com escala de paisagem e sem rostos, o que respeita a ficha. Falta a marca canônica: as Ered Luin rachadas com um golfo entrando pelo leste/sul (rio Lhûn desviado) e a ideia de que restam só faixas costeiras e ilhas como Tol Morwen. A cena também não deixa claro que o afundamento é do Beleriand e não de terras genéricas.

**Falta do obrigatório:**
- Ered Luin rachadas com golfo do mar entrando (a cena mostra o mar invadindo planícies verdes, mas não as montanhas Azuis rompidas)
- Lindon/faixa costeira como resíduo, se a cena quiser mostrar o após
- Ancalagon, Eärendil e águias não aparecem, mas a narração (N048) fala só da queda do Beleriand, então não são obrigatórios aqui

**Induz ao proibido / contradiz o livro:**
- 'Whole forests and hills sinking' e 'green plains' sugerem Beleriand como terra intacta; a ficha pede floresta submersa e costas novas, o que está ok, mas 'sea pouring into wide green plains' sem a ruptura das Ered Luin é vago e pode virar inundação genérica
- 'Seen from high above' e 'dark sky' aceitáveis; nenhum elemento de filme encontrado

**Sem ficha:** Tol Morwen (fundo)

Prompt original:
```
The sea pouring into wide green plains through broken land, whole forests and hills sinking beneath the waves, dark sky, seen from high above; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Vast oil painting in romantic 19th-century style: the western sea breaking through a shattered mountain range, a wide gap torn in a line of blue-grey peaks, dark storm clouds above, the sea pouring inland over green forested plains and rolling hills that sink beneath the waves, a few lone rocky islets standing in the new waters, faint last ridges of land at the edge, seen from high above in wide landscape scale; no close-up of any face, no figures, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I055 · corrigir (5/10)

O prompt acerta a floresta submersa de carvalhos e faias com raízes no fundo do mar, a luz vindo da superfície e a ausência de rostos e texto, o que bate com a ficha de Beleriand. Falta mostrar o que a narração e a ficha de Tol Morwen exigem: a ilhota com a grande pedra cinza sobre as ondas e a costa do Lindon sob as Montanhas Azuis. Beren e Lúthien são nomeados na narração, mas não precisam aparecer na imagem; se aparecerem, a ficha exige a descrição de cada um.

**Falta do obrigatório:**
- Tol Morwen: uma ilhota isolada no mar com uma grande pedra cinza de pé sobre o monte (a única coisa que a narração diz que ainda aparece sobre as ondas)
- Beleriand depois da queda: uma faixa costeira (Lindon) entre montanhas azuis e o mar, como resto do reino
- Escala de paisagem da queda (terra partida e mar invadindo), que a ficha de Beleriand pede e o prompt não mostra

Prompt original:
```
A drowned ancient forest under clear green sea water, huge old tree trunks and roots on the sea floor, light rays coming down from the surface; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, wide panoramic view, no close-up of any face. Beneath clear green sea water, a drowned ancient forest of huge old beech and oak trunks and thick roots on the sea floor, shafts of pale light falling from the surface through the water. In the middle distance, above the waves, a small bare rocky islet, Tol Morwen, with a single great grey standing stone on the grassy mound at its top. Far to the east, a narrow strip of coastal land under a line of blue mountains, the sea breaking on the shore. Soft dramatic light, muted greens and blues. No text, no letters, no runes, no frame, no blood, no film or actor likeness.
```

## Cena I056 · passa (9/10)

O prompt acerta o obrigatório de Tol Morwen: uma ilhota sozinha no mar com uma pedra alta de pé no topo, sem castelo, farol ou texto. A narração cita Beren e Lúthien, mas a imagem não os mostra, o que não é problema. Para ficar ainda mais fiel, a pedra poderia ser descrita como grande e cinza sobre um monte baixo (ficha tol-morwen); isso é um ajuste opcional, não um erro.

## Cena I058 · corrigir (4/10)

Acerta ao não mostrar rosto e ao usar paisagem arrasada, em estilo de pintura romântica. Erra ao tornar a figura um fugitivo anônimo e comum, sem a presença sombria e poderosa de um servo de Morgoth, e ao sugerir o imaginário de filme (capuz, fuga noturna para leste) que a ficha não cobre; o livro não descreve esse episódio, então a escolha da figura é livre, mas deve evitar o cliché.

**Falta do obrigatório:**
- Ligação visível ao Morgoth/Primeira Era: a cena não mostra nada que remeta à Primeira Era nem à ruína de Morgoth (ex.: silhueta de sombra, coroa de ferro ou mãos negras ao fundo, se o gerador puder sugerir sem rosto)
- Descrição da terra devastada como Beleriand/Angband após a Guerra da Ira, não uma paisagem genérica

**Induz ao proibido / contradiz o livro:**
- A figura é 'hooded dark figure' pequena e comum, o que a lê como humano fugitivo e não como serviçal poderoso de Morgoth (ficha: 'monstro sem forma' e 'figura humana comum' são proibidos)
- Cena noturna com fumaça e fuga para leste sugere Sauron/Nazgûl do filme; a ficha não autoriza esse imaginário e o livro não diz que o fugitivo é encapuzado ou vai para leste
- Falta de coerência com a narração: o texto fala de um serviçal muito poderoso que se esconde na Terra-média, e o prompt mostra alguém comum fugindo sozinho, o que enfraquece a ameaça descrita

**Sem ficha:** Terra-média devastada (ruínas fumegantes) (fundo)

Prompt original:
```
A hooded dark figure slipping away alone through a ruined smoking land at night, seen small from far behind, heading east; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A vast shadowy silhouette of a tall dark lord, like a tower in black iron armour, its face hidden in darkness, an iron crown faintly catching a last ember-light, blackened hands half-visible, standing alone on a ruined, smoking plain of Beleriand after the great war, scorched grey earth, broken stones and cold ash under a heavy dusk sky, the shadow fading eastward into distant mist; no close-up of any face, no horns, no wings, no text, no letters, no frame, no blood, no film or actor likeness; romantic 19th-century oil painting, dramatic chiaroscuro, painterly brushwork
```

## Cena I059 · passa (9/10)

A cena segue a ficha de Sauron: na Segunda Era ele aparece como figura alta, nobre e encapuzada, sem rosto, vista de longe, e sem armadura de espinhos nem forma monstruosa. O prompt também evita close de rosto e veta o elmo de espinhos do filme. O brilho vermelho no horizonte pode lembrar o Olho da Terceira Era, mas como pode ser lido como fogo de Orodruin ao leste, não é proibido; se quiser evitar ambiguidade, troque por uma luz avermelhada difusa sem forma de olho.

## Cena I060 · passa (8/10)

O prompt acerta o contorno de estrela de cinco pontas e a montanha alta e isolada no centro (Meneltarma), que a ficha de Númenor exige, e não induz templo no cume nem cidade real. Taniquetil fica de fora: a cena não mostra essa montanha, e o 'sacred mountain' é o Meneltarma, não o Taniquetil; vale evitar confundi-los. Os Valar são só citados na narração, não aparecem na imagem.

## Cena I061 · corrigir (4/10)

A cena de Númenor no auge é coerente com o texto, mas a narração cita Sauron forjando o Anel e o prompt não mostra nada disso. Para fidelidade, a imagem deve incluir Sauron de forma bela e distante (encapuzado, de costas, sem rosto) na Segunda Era, antes da Queda, sem forma monstruosa nem elmo de espinhos.

**Falta do obrigatório:**
- Sauron não aparece na cena, e a narração pede que ele forje o Anel na Segunda Era; a forma bela/nobre de Sauron, de longe, encapuzada ou de costas, sem rosto, pode indicar sua presença sem mostrar um monstro
- Cidade portuária branca de Númenor: a ficha sauron não a descreve, mas a bíblia pede identidade da cidade; o prompt diz 'great harbour city' sem identificar Armenelos ou a costa de Númenor
- Os navios de velas brancas e a baía verde estão em contexto de Númenor sem ancoragem textual no prompt; o livro fala de grandes navios e do poder marítimo, o que é aceitável

**Induz ao proibido / contradiz o livro:**
- O prompt não mostra Sauron, mas a narração o cita; sem a presença dele a cena não ilustra a frase 'Sauron forge l'Anneau'
- Cena de cidade costeira sem identidade própria pode sugerir uma cidade genérica, contrariando a regra de fidelidade a cidade nomeada

**Sem ficha:** Númenor (fundo), Anneau Unique (fundo)

Prompt original:
```
A great harbour city of white stone with tall towers on a green coast, many large ships with white sails in the bay, golden afternoon light; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A great harbour city of white stone on the coast of Númenor, with terraced white towers rising from the shore toward a green hill, many large ships with white sails in the bay, golden afternoon light; in the foreground a small distant hooded figure of noble bearing, seen from behind, in a dark forge-chamber window glowing with a faint light, no face visible; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no close-up of any face, no film or actor likeness, no monstrous or demonic form
```

## Cena I062 · corrigir (5/10)

Acerto: o anel é de ouro liso, sem gravação visível, e a cena segue a narração ao mostrar o Anel no fogo. Erro: a ficha de Sauron exige, na Segunda Era, uma figura nobre e bela, vista de longe e sem rosto; uma mão sombria e blindada não cumpre isso e sugere a armadura do filme. Corrija para uma figura de costas, encapuzada, num fogo de Orodruin.

**Falta do obrigatório:**
- Segunda Era: Sauron em forma nobre e bela, visto de longe, de costas ou encapuzado, sem rosto (a cena só mostra uma mão, sem essa figura)
- Anel de ouro liso, sem pedra e sem gravação visível fora do fogo (o prompt já cumpre, mas deve ficar explícito)

**Induz ao proibido / contradiz o livro:**
- 'dark gauntleted hand' sugere armadura de guerra e forma sombria, que lembram o Sauron de filme (armadura e forma de Terceira Era), não a forma bela da Segunda Era
- 'dark hand' pode ser lido como forma monstruosa ou demoníaca, proibida na Segunda Era antes da Queda
- Câmara vulcânica genérica não identifica Orodruin (Monte da Perdição), onde o Anel foi forjado no livro

Prompt original:
```
Inside a volcanic chamber lit by fire, a dark gauntleted hand holding up a small plain gold ring glowing with heat over a fiery chasm, only the hand visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Deep inside Orodruin, the Mountain of Fire, a vast volcanic forge chamber lit by molten rivers and a chasm of red lava; seen from far away and from behind, a tall hooded figure in dark flowing robes of deep violet and black stands at the brink, one pale slender hand raised, holding up a small plain gold ring with no stone and no markings, glowing red-hot in the firelight over the abyss; the figure has no visible face, no armor, no spiked helm, no horns, no monstrous form, and no giant eye; smoke and sparks rise into the dark vault; romantic 19th-century oil painting, dramatic chiaroscuro, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I063 · corrigir (6/10)

O prompt acerta o Ar-Pharazôn dourado, de costas e sem rosto, em estilo de pintura romântica, mas não mostra o obrigatório da cena: a submissão de Sauron sem batalha e o cenário de Umbar, com pavilhão em morro e tendas. Gandalf é citado só na narração e não precisa aparecer; Númenor entra apenas como contexto e não há elemento de Númenor no prompt que contradiga a ficha.

**Falta do obrigatório:**
- Sauron deve aparecer sozinho e sem batalha, humilhando-se diante de Ar-Pharazôn (ficha sauron e ar-pharazon); o prompt atual não mostra Sauron nem a cena de submissão
- Trono em morro com tendas azuis, douradas e brancas em volta, como campo de flores (ficha ar-pharazon, cena de Umbar), ou mármore branco e cidade de Armenelos (ficha numenor), conforme a cena escolhida

**Induz ao proibido / contradiz o livro:**
- O prompt põe o rei num salão de mármore branco, sem morro nem tendas de Umbar; a ficha descreve o pavilhão no alto de um morro em Umbar, e a cena de Armenelos não tem trono dourado descrito no canal
- A narração diz que Ar-Pharazôn 'fait exactement ce que Gandalf n'aura pas le droit de faire', mas o prompt não mostra Gandalf, o que é livre; não há contradição com o livro, pois Gandalf não aparece na cena

**Sem ficha:** Umbar (fundo), Armenelos (fundo)

Prompt original:
```
Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from behind or far away, face not visible, seated on a high golden throne at the end of a vast white marble hall, seen from the far end of the hall; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from behind and far away, face not visible, seated on a golden throne set on the crest of a hill in Umbar; his pavilion of blue, gold and white cloth spread around him, tents ranged across the land like a field of tall flowers; in the valley below, a lone hooded dark figure of Sauron, seen small and from behind, walking alone toward the hill without any army or weapons, bowing low before the king; no battle, no chains; warm low sun over the plain, long shadows, a distant sea glinting; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I065 · passa (8/10)

A cena está fiel ao cânone: uma frota de navios altos com velas claras cruzando o mar, sem rosto, sem texto e no estilo do canal. Não aparece nenhum proibido da ficha de Númenor nem de Sauron, e Sauron não é mostrado. Para subir a nota, a ficha de Númenor descreve a frota de Ar-Pharazôn com mastros como uma floresta e bandeiras douradas e negras; incluir isso no prompt tornaria a cena mais reconhecível para os fãs.

## Cena I067 · corrigir (5/10)

A cena é atmosférica e não contradiz o livro, mas não sabemos de quem é a hoste: a narração diz que o vencedor ganha sem batalha, o que pode corresponder a mais de um episódio. Sem o nome do personagem ou grupo, o prompt não tem como ser checado contra as fichas; é preciso definir o episódio antes de gerar.

**Falta do obrigatório:**
- identificar quem é o vencedor: a narração ("Et il gagne. Sans livrer bataille.") não nomeia personagem nem grupo, e o prompt não tem entidade associada
- o prompt não descreve nenhum elemento canônico específico (hoste, estandartes e pavilhão são genéricos e podem servir a qualquer exército)

**Induz ao proibido / contradiz o livro:**
- as cores azul, ouro e branco das tendas e o trono no topo do morro são detalhes não sustentados por nenhuma ficha; se a cena for de outro povo ou lugar, o gerador pode criar uma hoste inventada

Prompt original:
```
A shining host of men with banners arrayed on a green hill under the sun, a pavilion and a throne at the top, the tents of the host ranged all around in blue, gold and white like a field of tall flowers, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A host of men of Númenor (Númenóreans) in polished bronze and white, banners of white and gold hanging from tall shafts, camped on a green hill under a clear sun; at the crest a pavilion of white cloth and a plain carved throne of pale stone, the tents of the host ranged on the slopes below in blue, gold and white like a field of tall flowers, seen from far away; no faces visible, figures small; romantic 19th-century oil painting, warm light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I069 · corrigir (6/10)

Está certo o morro com pavilhão e trono, as tendas azuis, douradas e brancas, a ausência de batalha e o Sauron pequeno, encapuzado e sem rosto, conforme a ficha de Sauron e a de Ar-Pharazôn (Umbar). Falta na imagem o próprio rei com insígnias douradas, e a cena deveria mostrar Sauron curvado diante do trono, que é o que a narração descreve.

**Falta do obrigatório:**
- Ar-Pharazôn visível: rei humano de grande porte e majestade, com insígnias douradas (o Dourado), sentado no trono; no prompt o trono aparece sem o rei
- Gesto de humilhação de Sauron diante do trono (a narração é o momento em que ele se humilha), e não só a aproximação

Prompt original:
```
Sauron in the Second Age, a tall figure of noble and fair bearing in rich dark robes with the hood up, no face visible, seen small and far away (not a monster, no spiked armour) approaching on foot a vast shining host of men in silver mail arrayed around a pavilion and throne on a hill, tents of blue, gold and white all around, the lone dark figure tiny before them, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Second Age, on a hill, a tall human king of great stature and majesty, Ar-Pharazôn the Golden, seated upon a throne with golden regalia, a crown and golden ornaments gleaming in the light; around him a vast host of men in silver mail, and a pavilion and tents of blue, gold and white spread over the hillside like a field of tall flowers. In the foreground, far away and small, a lone tall figure in rich dark robes with the hood up, no face visible, not a monster, no spiked armour, kneeling and bowing low before the throne in submission, no battle, no weapons drawn. Seen from a distance, no close-up of any face; romantic 19th-century oil painting, dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I070 · corrigir (8/10)

Está certo: Sauron aparece de longe, encapuzado, sem rosto e sem forma monstruosa, e Ar-Pharazôn é o rei dourado em trono com tendas azuis, douradas e brancas, sem batalha. Falta a colina/pavilhão no alto do morro como o livro descreve, e a narração (Sauron 'à genoux', 'vaincre par la peur') sugere uma derrota por intimidação que o texto não diz; a cena deve mostrar a humilhação voluntária e não um vencedor/vencido. Morgoth é nomeado apenas na narração e não está em cena.

**Falta do obrigatório:**
- Pavilhão e trono no alto de um morro, com tendas azuis, douradas e brancas em volta, como um campo de flores (o prompt diz apenas tendas de azul, dourado e branco sem a cena do morro/trono ao alto).

**Induz ao proibido / contradiz o livro:**
- A narração diz 'Le Seigneur des Ténèbres, à genoux' e 'vaincre Sauron par la peur', mas a ficha de Sauron e Akallabêth dizem que ele se humilhou e assentiu sem batalha; o prompt está correto ao não mostrar luta, porém a figura não deve ser lida como ajoelhada diante de um inimigo derrotado em combate. Além disso, o prompt chama Sauron de 'tall figure ... bows low', o que é fiel ao 'humbled himself'.
- Ar-Pharazôn descrito como 'golden crown' e 'golden robes' está coerente com a ficha ('o Dourado').

**Sem ficha:** grande hoste de homens (fundo)

Prompt original:
```
Seen from far behind a great host of men, Sauron in the Second Age, a tall figure of noble and fair bearing in rich dark robes with the hood up, no face visible, seen small and far away (not a monster, no spiked armour) bows low before Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from behind or far away, face not visible seated on a throne before his pavilion at the top of a hill, tents of blue, gold and white around; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Seen from far behind a great host of men, on the plain of Umbar in the Second Age, a tall figure of noble and fair bearing in rich dark robes with the hood up, no face visible, seen small and far away, not a monster, no spiked armour, humbly bowing low before Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from behind or far away, face not visible, seated on a throne before his pavilion at the top of a hill in the midst of the land; the tents of his host ranged all about the hill in blue, gold and white, like a field of tall flowers; no battle, no weapons drawn, no chains; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I071 · passa (9/10)

Acertos: Sauron aparece pequeno, de longe, encapuzado e sem rosto, com aparência nobre e sem forma monstruosa, como manda a ficha de Sauron. O navio é númenóreano, navegando para o oeste, e não há batalha. O prompt também evita close de rosto e feição de ator. Pontos livres: a cena não mostra Ar-Pharazôn nem as cores da frota ("golden and black"), o que não é obrigatório, mas poderia reforçar a identidade do navio. Nada do proibido aparece.

## Cena I072 · corrigir (5/10)

Está certo: figura de costas, sem rosto, navio e ilha ao pôr do sol respeitam o estilo do canal e a narração (Sauron aceita a ida a Númenor). Está errado: 'dark figure' lê como sombra maligna, quando a ficha diz que na Segunda Era ele aparecia nobre e belo; a ilha precisa ser Númenor, com o Meneltarma isolado e de cume aberto, sem templo.

**Falta do obrigatório:**
- Sauron na Segunda Era deve aparecer com figura nobre e bela, encapuzada e de costas, sem rosto; o prompt não descreve essa aparência
- Ilha reconhecível como Númenor: vista de longe, com a montanha central (Meneltarma) alta, íngreme e isolada, de cume aberto e sem templo
- Mar calmo e navio grande de porto, que a ficha de Númenor sugere (cidades de pedra e grandes navios), sem fixar detalhes que o livro não dá

**Induz ao proibido / contradiz o livro:**
- 'Dark figure' e 'dark hooded' lêem como sombra maligna ou Nazgûl; na Segunda Era Sauron era belo (Annatar), e a sombra pertence à Terceira Era
- 'Green island' e 'tall mountain' sem especificar a montanha central levam a uma ilha qualquer, não a Númenor
- Risco de o gerador colocar uma estrutura no cume da montanha, o que a ficha proíbe (Meneltarma sem templo)

Prompt original:
```
A lone hooded dark figure standing at the prow of a great ship at sunset, seen from behind, looking toward a green island with a tall mountain on the horizon; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A lone figure in a long pale hooded mantle, fair and noble in bearing, seen from behind, standing at the prow of a great Númenórean ship at sunset; no face visible, no close-up. The calm sea is gold and rose under the low sun. Far on the horizon rises the isle of Númenor, its shores bright and green, and at its centre a single tall, steep mountain, the Meneltarma, bare and open at the summit with no temple or building on it. Thin cloud above the island, faintly shaped like great wings. Romantic 19th-century oil painting, soft dramatic light, no text, no letters, no frame, no blood, no film or actor likeness.
```
