# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-sonnet-5-5` (API) · custo US$ 0.162 · 12/12/2026 21:44 · `tools/lore_check.py prompts`
- Resultado: passa 0 · corrigir 2 · bloqueio 4
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Ancalagon the Black, Porta da Noite / Muralhas do Mundo, Umbar
- Fichas recomendadas (entidade só de fundo, não bloqueia): Vanyar, Vazio (Void), Vingilot

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I015 | 5 | corrigir | cirdan, elfes, gandalf, istari, mithlond, sauron | Gandalf: sobrancelhas espessas saindo além da aba do chapéu (ficha); a barba é descrita como 'long white beard visible at the side', mas a ficha pede barba longa, branca, sobre o cachecol prateado; Gandalf: 'mais baixo/menor' é só implícito; falta marcar a aparência de ancião mais velho e menor que os elfos (UT: 'less tall than the others, in looks more aged'); Cena sem lugar identificável: 'town of Men' contradiz a mensagem da narração (enviados pelos Istari/Valar para unir os que resistem a Sauron) e não ancora nada no cânone; Elfos: faltam vestes simples e élficas coerentes; cenário humano não combina com a ficha; Gandalf cinzento em cenário de cidade de Homens com elfos ouvindo: o livro (UT, 'The Istari') diz que Gandalf chegou aos Portos Cinzentos (Mithlond), recebido por Círdan, que lhe deu Narya; elfos 'ouvindo-o' numa cidade de Homens inverte a relação e não tem base no texto; Elfos 'ouvindo' Gandalf como autoridade: no cânone, os Istari vêm do Oeste para aconselhar, mas Gandalf é o último a chegar e o menor em aparência; a cena sugere um concílio élfico em cidade humana sem fundamento; Gandalf de costas com botas 'immense' e cena sem Círdan: se o contexto é a chegada aos Portos, falta Círdan (alto, barba longa), obrigatório na ficha; elfos 'sem barba' como grupo sem exceção desmente a presença dele |
| I026 | 4 | corrigir | cirdan, istari, mithlond, saroumane | Contexto do tema da narração: Círdan, senhor dos Portos Cinzentos, e a chegada de Saruman (primeiro, sozinho) por mar, do Oeste, c. TA 1000; Saruman na chegada: cabelo negro (raven hair), nobre porte, de branco; Se for Saruman tardio: vestes que cintilam em muitas cores, olhos escuros, anel no dedo |
| I051 | 6 | bloqueio | earendil, guerre-colere, gwaihir, thangorodrim, thorondor, valar | Thangorodrim: precipício/rochedo na face dos picos e planície devastada (Ard-galen/Anfauglith) à frente; o prompt só diz 'devastated plain'; Eärendil/Vingilot: casco branco, remos dourados, velas como lua prateada, Silmaril brilhante preso à testa na proa; o prompt só diz 'ship shining with white flame'; Hoste dos Valar: Vanyar e Noldor sob estandartes brancos em escala de paisagem, não só luz e silhueta; Ancalagon: falta descrever como dragão negro gigantesco alado e a queda sobre os picos que se partem; Thorondor: falta a escala (30 braças) e a descrição de águia-real natural; 'Thorondor... and great eagles fly high above' sem plumagem descrita pode virar águia de cor fantasiosa; fixar marrom/dourado de águia-real; 'ship shining with pure white flame' sem casco/remos pode virar nave luminosa genérica ou barco fantasioso; 'dark smoke... over a devastated plain' sem a face rochosa pode levar a um vulcão cônico ao estilo do Orodruin; Dragão sem descrição pode vir como dragão de quatro patas com cores vivas, estilo de jogo moderno; a ficha pede 'the Black' |
| I052 | 6 | bloqueio | earendil, elfes, guerre-colere, gwaihir, thangorodrim, valar | Thangorodrim: planície devastada (Ard-galen/Anfauglith) à frente descrita como terra queimada e árida, e o precipício/rochedo na face dos picos; Eärendil: navio branco de remos dourados e velas como lua prateada, com o Silmaril preso à testa de Eärendil na proa, brilho branco; Águias: aparência natural de águia-real (marrom/dourado), gigantesca, com Thorondor como capitão; Céu escurecido e hoste em escala de paisagem (cena sem rostos); "fiery glow beneath" e "rock and dark smoke pouring down" podem virar vulcão com lava escorrendo; os picos precisam ser torres de cinza e escória, não vulcão cônico; "shining white ship ... with its bright flame" é vago: sem o Silmaril na testa e sem remos dourados/velas prateadas, o gerador pode inventar chama ou navio genérico, ou um navio luminoso colorido; Águias sem descrição: risco de cores fantasiosas (azul, branco-e-ouro de fênix); Dragão sem descrição pode sair com quatro patas e cores vivas em estilo de jogo; Ancalagon deve ser negro, alado e colossal; "Vanyar and Noldor in silver armour": a ficha pede estandartes brancos e armaduras; os Noldor aqui são os que ficaram em Valinor, o que é fiel, mas o prompt não os distingue de forma visual e Elfos precisam ser altos e esguios, sem rosto |
| I053 | 6 | bloqueio | guerre-colere, morgoth | Silmarils na coroa de ferro (ficha morgoth: coroa de ferro com Silmarils); Sinal da Guerra da Cólera: luz branca dos estandartes/hoste de Valinor ou o fim de Thangorodrim, para a cena não parecer uma figura solta; Nenhuma indução direta de proibido; risco de a 'vast dark door' virar uma porta de castelo ou um portal de filme; Risco de 'tower in black armour' virar armadura espinhosa tipo Sauron do filme sem a descrição positiva (coroa, mãos negras, escudo); Silmarils ausentes: a coroa de ferro sem joias contradiz a ficha |
| I067 | 6 | bloqueio | ar-pharazon, numenor, sauron | Umbar (lugar da cena) não tem ficha no índice, e a cena depende dele (hill + haven, Akallabêth); Sauron é o tema da narração (vence Sauron sem batalha), mas não aparece no prompt: falta a figura nobre, de longe, encapuzada ou de costas, vindo sozinha e se humilhando; Frota com bandeiras douradas e pretas está descrita, mas sem ligação com Númenor: grandes navios com mastros como floresta e velas como nuvem; Nada proibido: não há batalha, mas a ausência de Sauron deixa a cena sem a rendição sem batalha que a narração descreve |

## Cena I015 · corrigir (5/10)

A figura de Gandalf segue a ficha (chapéu azul, capa cinza, cachecol prateado, botas), mas o cenário 'town of Men' é inventado e destoa da narração sobre os Istari enviados contra Sauron. O livro (UT, 'The Istari') põe a chegada de Gandalf nos Portos Cinzentos, onde Círdan o recebe; corrijo para essa cena, com Círdan barbudo entre elfos altos e sem barba, sem mostrar Narya em destaque (ele a guardava em segredo, e a ficha do Gandalf proíbe exibi-lo).

**Falta do obrigatório:**
- Gandalf: sobrancelhas espessas saindo além da aba do chapéu (ficha); a barba é descrita como 'long white beard visible at the side', mas a ficha pede barba longa, branca, sobre o cachecol prateado
- Gandalf: 'mais baixo/menor' é só implícito; falta marcar a aparência de ancião mais velho e menor que os elfos (UT: 'less tall than the others, in looks more aged')
- Cena sem lugar identificável: 'town of Men' contradiz a mensagem da narração (enviados pelos Istari/Valar para unir os que resistem a Sauron) e não ancora nada no cânone
- Elfos: faltam vestes simples e élficas coerentes; cenário humano não combina com a ficha

**Induz ao proibido / contradiz o livro:**
- Gandalf cinzento em cenário de cidade de Homens com elfos ouvindo: o livro (UT, 'The Istari') diz que Gandalf chegou aos Portos Cinzentos (Mithlond), recebido por Círdan, que lhe deu Narya; elfos 'ouvindo-o' numa cidade de Homens inverte a relação e não tem base no texto
- Elfos 'ouvindo' Gandalf como autoridade: no cânone, os Istari vêm do Oeste para aconselhar, mas Gandalf é o último a chegar e o menor em aparência; a cena sugere um concílio élfico em cidade humana sem fundamento
- Gandalf de costas com botas 'immense' e cena sem Círdan: se o contexto é a chegada aos Portos, falta Círdan (alto, barba longa), obrigatório na ficha; elfos 'sem barba' como grupo sem exceção desmente a presença dele

Prompt original:
```
Gandalf seen from behind, a small old figure with a tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible; standing on a stone-paved open space in a town of Men in Middle-earth, listening to a few tall, slender Elves with no beards and no sign of age, grave and beautiful, seen from behind or in profile, faces turned away or far; evening light, figures small in the composition relative to the landscape; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gandalf seen from behind, a small old figure, clearly shorter than the Elves around him, with a tall pointed blue hat with a wide brim, long bushy white eyebrows jutting out past the brim visible in profile, long grey cloak, silver scarf, long white beard hanging over the scarf, immense black boots, leaning on a wooden staff, face not visible; he has just landed at a quiet Elven harbour on a long narrow grey firth ringed by low blue-grey mountains, with a few grey ships moored at a plain stone quay, low houses of grey stone, no white marble city; before him stands Círdan the Shipwright, very tall, old and grey, with a long grey beard, seen in profile at a distance, face small and indistinct, in a simple grey robe, flanked by a few tall slender beardless Elves with no sign of age, grave and beautiful, in simple robes, seen from behind or in profile, faces turned away or far; no ring shown on any hand; cool silvery twilight of late afternoon, figures small in the composition relative to the water and mountains; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I026 · corrigir (4/10)

O prompt mistura épocas: cabelo e barba brancos com mechas negras são de 2018–3019 (TT III.10), mas a veste branca lisa é de antes da traição, e a ficha proíbe o branco liso nesse período. A narração fala de Círdan vendo os Istari chegarem, ou seja, da chegada c. TA 1000 (UT, 'The Istari'), quando Saruman tinha cabelo negro e vinha por mar, sozinho, aos Portos Cinzentos. O prompt não mostra nada disso. Uma ledge rochosa sobre um vale genérico também não corresponde ao tema da cena.

**Falta do obrigatório:**
- Contexto do tema da narração: Círdan, senhor dos Portos Cinzentos, e a chegada de Saruman (primeiro, sozinho) por mar, do Oeste, c. TA 1000
- Saruman na chegada: cabelo negro (raven hair), nobre porte, de branco
- Se for Saruman tardio: vestes que cintilam em muitas cores, olhos escuros, anel no dedo

Prompt original:
```
Saruman the White, a tall old wizard in white robes, long white hair and beard with a few black strands, standing alone on a high rocky ledge at dusk looking out over a wide valley, small figure seen from behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, dusk light: a quay of pale grey stone at the Grey Havens, a long narrow firth between low wooded hills, with a small white Elven ship moored at the edge of the pier under a pewter sky. A single tall noble man with raven-black hair, clad in plain white robes, steps ashore alone, seen small and from behind or in distant profile, his face not visible. On the quay stands a very tall old Elf with a long grey beard, in a grey cloak, who watches him arrive with keen star-bright eyes, seen from a distance. Nobody else is on the pier, and there is no display of power or magic. Soft gold light on the water, calm sea mist; no text, no letters, no frame, no blood, no film or actor likeness, faces generic and indistinct.</br>
```

## Cena I051 · bloqueio (6/10)

A cena segue a Guerra da Cólera (Silm. cap. 24): Ancalagon cai sobre Thangorodrim, Eärendil e as águias no céu e a hoste dos Valar com estandartes brancos. Falta descrever o obrigatório visível: o navio de Eärendil (remos dourados, velas prateadas, Silmaril na testa), os picos de escória com o precipício, a hoste dos Vanyar e Noldor. Ancalagon não tem ficha, mas é central; como a ficha guerre-colere o cobre e ele é descrito no texto citado, não bloqueio. Uso o que sei do livro para o desenho do dragão (negro, alado).

**Falta do obrigatório:**
- Thangorodrim: precipício/rochedo na face dos picos e planície devastada (Ard-galen/Anfauglith) à frente; o prompt só diz 'devastated plain'
- Eärendil/Vingilot: casco branco, remos dourados, velas como lua prateada, Silmaril brilhante preso à testa na proa; o prompt só diz 'ship shining with white flame'
- Hoste dos Valar: Vanyar e Noldor sob estandartes brancos em escala de paisagem, não só luz e silhueta
- Ancalagon: falta descrever como dragão negro gigantesco alado e a queda sobre os picos que se partem
- Thorondor: falta a escala (30 braças) e a descrição de águia-real natural

**Induz ao proibido / contradiz o livro:**
- 'Thorondor... and great eagles fly high above' sem plumagem descrita pode virar águia de cor fantasiosa; fixar marrom/dourado de águia-real
- 'ship shining with pure white flame' sem casco/remos pode virar nave luminosa genérica ou barco fantasioso
- 'dark smoke... over a devastated plain' sem a face rochosa pode levar a um vulcão cônico ao estilo do Orodruin
- Dragão sem descrição pode vir como dragão de quatro patas com cores vivas, estilo de jogo moderno; a ficha pede 'the Black'

**Sem ficha:** Ancalagon the Black, Vingilot (fundo)

Prompt original:
```
A storm-dark sky above three black smoking peaks of Thangorodrim, their rock piled as ash and slag, dark smoke pouring from their tops over a devastated plain; a gigantic black winged dragon, Ancalagon the Black, falls from the clouds toward the peaks, which are breaking in his ruin; Thorondor, King of Eagles, with his vast brown and gold wings, and great eagles fly high above; far off, a ship shining with pure white flame, Vingilot, bears Eärendil across the sky; the host of the Valar with white banners in the distance, seen as light and silhouette only; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A storm-dark northern sky above the three black smoking peaks of Thangorodrim, towering artificial mountains piled from ash and slag, with a sheer cliff face on one flank and thick dark smoke pouring from their summits over a barren, scorched, devastated plain below; a gigantic jet-black winged dragon, Ancalagon the Black, plummets from the clouds with wings spread, crashing onto the peaks, which split and crumble in his ruin, no bright colours on the beast; far above, Thorondor, King of Eagles, a colossal natural golden-brown eagle with enormous outstretched wings and powerful talons, and other great brown eagles of vast size, soar in the high air; further off in the sky, a small ship with white timbers, golden oars and sails like the silver moon, shining with white flame, Vingilot, with a tiny mariner at the prow and a radiant white-gold Silmaril bound on his brow, seen only as a distant figure from behind; on the horizon the host of the West, ranks of Vanyar and Noldor elves under many white banners with a majestic radiance of the Valar behind them, all seen as small figures, light and silhouette only; vast landscape scale; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no corpses, no film or actor likeness
```

## Cena I052 · bloqueio (6/10)

A cena é fiel ao Silm. cap. 24 (Ancalagon caindo sobre as torres, hoste de estandartes brancos, águias e Eärendil no céu), mas o prompt confia em nomes próprios e em termos vagos. Faltam o Silmaril na testa de Eärendil, o navio de remos dourados e velas prateadas, a plumagem natural das águias e a descrição visual de Ancalagon e do terreno devastado. Corrigi esses pontos e afastei o risco do vulcão com lava.

**Falta do obrigatório:**
- Thangorodrim: planície devastada (Ard-galen/Anfauglith) à frente descrita como terra queimada e árida, e o precipício/rochedo na face dos picos
- Eärendil: navio branco de remos dourados e velas como lua prateada, com o Silmaril preso à testa de Eärendil na proa, brilho branco
- Águias: aparência natural de águia-real (marrom/dourado), gigantesca, com Thorondor como capitão
- Céu escurecido e hoste em escala de paisagem (cena sem rostos)

**Induz ao proibido / contradiz o livro:**
- "fiery glow beneath" e "rock and dark smoke pouring down" podem virar vulcão com lava escorrendo; os picos precisam ser torres de cinza e escória, não vulcão cônico
- "shining white ship ... with its bright flame" é vago: sem o Silmaril na testa e sem remos dourados/velas prateadas, o gerador pode inventar chama ou navio genérico, ou um navio luminoso colorido
- Águias sem descrição: risco de cores fantasiosas (azul, branco-e-ouro de fênix)
- Dragão sem descrição pode sair com quatro patas e cores vivas em estilo de jogo; Ancalagon deve ser negro, alado e colossal
- "Vanyar and Noldor in silver armour": a ficha pede estandartes brancos e armaduras; os Noldor aqui são os que ficaram em Valinor, o que é fiel, mas o prompt não os distingue de forma visual e Elfos precisam ser altos e esguios, sem rosto

**Sem ficha:** Ancalagon the Black, Vingilot (fundo), Vanyar (fundo)

Prompt original:
```
Three immense black peaks of Thangorodrim, threefold towers of ash and slag, breaking and collapsing under the falling body of a gigantic winged black dragon, Ancalagon the Black, rock and dark smoke pouring down from the broken summits, a fiery glow beneath; across the darkened northern plain a host marching under white banners, Vanyar and Noldor in silver armour seen small at the scale of a landscape; above, great eagles wheeling and the shining white ship of Eärendil with its bright flame in the sky; dark foul smoke over the northern sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Vast panoramic scene at the end of the First Age: three immense black peaks of Thangorodrim, artificial towers of grey-black ash and slag with sheer rocky cliff faces and dark foul smoke rising from their summits, breaking and crumbling under the falling body of a colossal winged black dragon, Ancalagon the Black, a vast jet-black serpentine dragon with huge bat-like wings, tumbling from the sky onto the summits; rubble and dark smoke tumbling down the broken peaks, only a dull ember glow in the smoke, no lava river, no snow; before the mountains a scorched, barren, ashen plain; across it a distant host marching under white banners, tall slender Elves, Vanyar and Noldor of Valinor in silver armour, seen very small at the scale of a landscape, faces not visible, a faint radiance of the Valar suggested only as light; above, great eagles of natural golden-brown and dark-brown plumage with colossal wingspans wheeling in the darkened sky, led by one greater eagle; high among them a white ship with golden oars, white timbers and sails like the silver moon, sailing in the air, Eärendil a small figure at the prow with a single Silmaril bound on his brow shining with pure white-gold light; the northern sky darkened by dark smoke; no close-up of any face; romantic 19th-century oil painting in the manner of Thomas Cole and John Martin, dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I053 · bloqueio (6/10)

O prompt acerta na figura 'like a tower', armadura negra, coroa de ferro, mãos queimadas, escudo vasto, sem rosto e em escala minúscula (ficha morgoth), e na expulsão pela Porta da Noite para o Vazio (ficha guerre-colere). Faltam os Silmarils na coroa e um sinal visual da hoste vitoriosa. A ficha da guerra diz que a Porta da Noite não é descrita, então o desenho é livre, mas convém descrevê-la como escuridão/abertura nas muralhas, não uma porta literal de madeira. A 'faint white light' é ambígua e deve ser identificada como a luz do mundo. Não há ficha para a Porta da Noite, mas ela é só o cenário (descrita pelo livro como passagem além das Muralhas do Mundo), então não bloqueia.

**Falta do obrigatório:**
- Silmarils na coroa de ferro (ficha morgoth: coroa de ferro com Silmarils)
- Sinal da Guerra da Cólera: luz branca dos estandartes/hoste de Valinor ou o fim de Thangorodrim, para a cena não parecer uma figura solta

**Induz ao proibido / contradiz o livro:**
- Nenhuma indução direta de proibido; risco de a 'vast dark door' virar uma porta de castelo ou um portal de filme
- Risco de 'tower in black armour' virar armadura espinhosa tipo Sauron do filme sem a descrição positiva (coroa, mãos negras, escudo)
- Silmarils ausentes: a coroa de ferro sem joias contradiz a ficha

**Sem ficha:** Porta da Noite / Muralhas do Mundo, Vazio (Void) (fundo)

Prompt original:
```
Beyond the edge of the world, a giant dark figure like a tower in black armour with an iron crown, utterly faceless, seen from very far away, his hands burned black, a vast black shield at his side, is thrust out through the Door of Night, a vast dark door in the Walls of the World, into a starless black void, tiny in the frame, faint white light behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Beyond the edge of the world, seen from very far away: a colossal dark figure like a tower, clad in black armour, wearing a great iron crown set with three small glowing jewels of white-gold light (the Silmarils), utterly faceless, his face lost in shadow, his hands burned black, a vast sable shield at his side casting a shadow like a stormcloud, is thrust backward and out through the Door of Night, a vast black opening in the towering sheer dark Walls of the World, into a starless black Void. The figure is tiny in the frame, dwarfed by the wall and the emptiness; no horns, no wings, no spikes, no fiery eye. Behind him, at the edge of the frame, a faint pale white radiance of the world of the victorious host of the West, hinting at white banners far away. no close-up of any face; romantic 19th-century oil painting, dramatic Claude Lorrain and Thomas Cole light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I067 · bloqueio (6/10)

A ficha de Ar-Pharazôn está bem coberta: rei dourado, pavilhão e trono no morro, tendas azul, ouro e branco como campo de flores, rosto ausente. Faltam Sauron, que a narração destaca e a ficha pede como figura nobre sem rosto e sozinha, e a ficha de Umbar, que é o cenário central (o livro fala de uma colina na terra de Umbar junto ao porto). Como Umbar é o lugar central e não tem ficha, o veredito é bloqueio; o prompt_corrigido já traz Sauron e a frota segundo a ficha, mas o cenário de Umbar só pode ser descrito pela memória do Akallabêth (colina, porto, frota desembarcada), então precisa de ficha.

**Falta do obrigatório:**
- Umbar (lugar da cena) não tem ficha no índice, e a cena depende dele (hill + haven, Akallabêth)
- Sauron é o tema da narração (vence Sauron sem batalha), mas não aparece no prompt: falta a figura nobre, de longe, encapuzada ou de costas, vindo sozinha e se humilhando
- Frota com bandeiras douradas e pretas está descrita, mas sem ligação com Númenor: grandes navios com mastros como floresta e velas como nuvem

**Induz ao proibido / contradiz o livro:**
- Nada proibido: não há batalha, mas a ausência de Sauron deixa a cena sem a rendição sem batalha que a narração descreve

**Sem ficha:** Umbar

Prompt original:
```
On a bare hill in an empty land beside a distant haven, seen from far away, Ar-Pharazôn the Golden, a tall and majestic human king, seated upon a throne in a pavilion at the summit, small against the sky, golden regalia catching the light; the tents of his host ranged all around the hill in blue, gold and white like a field of tall flowers; a fleet of ships with golden and black banners in the harbour below; soft late light over the plain; no close-up of any face, figures small and distant; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, wide distant view of a bare hill in an empty, open land beside a great haven on the coast; at the summit stands a pavilion with a throne, where Ar-Pharazôn the Golden, a tall and majestic human king in golden regalia and a golden crown, sits small against the sky, face not visible; the tents of his host are ranged all around the hill in blue, gold and white like a field of tall flowers; far below, a lone figure of noble, fair bearing in a dark hooded robe, seen from behind, walks alone and unarmed across the plain toward the hill, head bowed in humility, no weapons, no clash of armies, no battle; in the harbour a vast fleet of tall Númenórean ships, their masts like a forest and their sails like a brooding cloud, with golden and black banners; soft late golden light over the plain; figures small and distant, no close-up of any face; no text, no letters, no frame, no blood, no film or actor likeness
```
