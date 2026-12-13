# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.013 · 12/12/2026 21:37 · `tools/lore_check.py prompts`
- Resultado: passa 2 · corrigir 8 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Ered Luin / montanhas cinzentas ao redor do firth, Ezellohar, Laurelin, Pelori, Telperion, Terra-média em sua Primeira Era (cenário genérico), Valmar

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I014 | 6 | corrigir | istari, mithlond | A figura solitária de manto cinza com cajado no convés contradiz a narração N009, que diz que o plano não mostra os magos, e pode ser lida como Gandalf sem que a cena o nomeie. A ficha de istari exige chegadas separadas, mas não autoriza mostrar um dos magos nesta cena. |
| I015 | 6 | corrigir | elfes, gandalf, sauron | Gandalf, de costas, com chapéu alto e pontudo AZUL de aba larga (já descrito), capa cinza, cachecol prateado, barba branca visível de lado, botas pretas enormes e cajado: elementos presentes no prompt, mantidos; Elfos altos, esguios e sem barba, de costas ou de perfil: presentes no prompt; Sauron não aparece na cena; a narração apenas o nomeia, então nada precisa ser mostrado dele; 'town of Men' é um cenário genérico sem base no texto da narração (N010), que não localiza a cena; a ficha de Gandalf situa a chegada dos Istari entre os Elfos, em Lindon/Portos Cinzentos, não numa cidade dos Homens; Ambientação urbana de pedra com praça não tem apoio canônico para um encontro entre Gandalf e Elfos nesse momento; o livro não descreve esse espaço, então o gerador tende a inventar; A narração trata da missão dos Istari (mensageiros contra Sauron), não de uma reunião pública; a cena deve ser mais contemplativa e fiel a isso |
| I018 | 5 | corrigir | gandalf, istari, mithlond | Chapéu azul alto e pontudo (o prompt diz 'tall pointed blue hat', está ok) mas a capa cinzenta e o cachecol prateado estão presentes; falta a barba longa branca descrita de forma clara e as sobrancelhas espessas; falta indicar que é chegada separada (ele vem sozinho, último, como em Círdan's landings); Chegada dos Istari é por mar, do Oeste, e Gandalf é o último a chegar, sozinho; o prompt mostra apenas Gandalf, o que está coerente, mas o texto do canal N013 fala de corpos de homens reais, então a aparência deve ser de homem idoso comum, sem brilho de glória; Círdan e o porto: a ficha pede navio branco e Círdan de barba longa só na partida; aqui a cena é de chegada, então não há obrigação de Círdan; 'A tall pointed blue hat with a wide brim' está ok, mas 'heavy black boots' e 'stepping out into shallow waves' sugerem chegada em barco pequeno cinza, o que não é contradição; porém 'small grey boat' e 'grey ships at anchor' não é proibido; Narração fala de Istari no plural e o prompt mostra apenas Gandalf: a cena ilustra Gandalf, não os Istari em grupo, então está ok; mas 'low grey stone houses' e 'long narrow firth' são livres, sem problema; Risco de Gandalf parecer ator: a descrição 'seen from behind and in profile, no close-up of any face' já mitiga |
| I022 | 6 | corrigir | gandalf, valinor | Olórin/Gandalf ainda não é velho nem tem o figurino (no momento da cena, Maia sem forma de velho): a figura luminosa é coerente com o texto, mas o prompt não deixa claro que é Olórin antes da forma do Istari; falta a indicação de que é ele, não um Valar; Árvores descritas com a folhagem prateada de Telperion e as flores douradas de Laurelin: falta o detalhe 'dark green leaves' de Telperion, que mostra prata por baixo; Valmar como cidade de portões dourados e cúpulas de prata: presente, mas sem os sinos; 'the gates of Valmar gleaming gold and silver' está certo, mas a imagem não pode sugerir a cidade branca escalonada; não há indício disso no prompt, então é ok; Sem Sol e sem Lua: coerente com Anos das Árvores, mas 'starry sky' é pouco preciso; o livro não fala de estrelas em Valinor nesse tempo, por isso a frase deve ser evitada ou tratada como livre |
| I026 | 5 | corrigir | cirdan, istari, saroumane | Vestes de muitas cores que cintilam e mudam de cor (3018), não branco liso; Mechas negras entre o cabelo e a barba brancos; Manto de cor indefinível (3019), se a cena for de Orthanc; Prompt crava 'white robes' e cabelo todo branco, o figurino do filme (túnica branca lisa); o livro dá vestes de muitas cores em 3018 e cabelo com mechas negras; Cena sem data: 'at dusk' sobre vale aberto não tem base no livro; o texto N018 é um comentário geral, não um momento da história; Figura de costas sozinha sobre uma saliência não corresponde a nenhuma passagem; o livro não descreve tal cena |
| I029 | 7 | corrigir | elfes, gandalf, guerre-colere, thangorodrim, valar, valinor | Thangorodrim: três picos negros altíssimos, de escória e cinza, com fumaça escura saindo dos topos (o prompt diz apenas picos denteados, sem contagem nem fumaça) |
| I032 | 8 | passa |  | — |
| I034 | 9 | passa | manwe, valar, valinor | — |
| I035 | 7 | corrigir | aule, tulkas | Tulkas deve estar a pé e sem armas visíveis; o prompt já cumpre, mas a cena deve mostrar o riso no contexto da guerra (Utumno), o que não é visível; Aulë não aparece no prompt, embora a narração o cite como contraste; a ficha exige Aulë ligado à forja se ele estiver na cena; Narração cita Aulë junto de Tulkas ('Pas Aulë'), mas o prompt só mostra Tulkas; a cena fica sem o contraste que o texto sugere |
| I130 | 8 | corrigir | galadriel, hobbits | Mallorns com troncos cinza-prata e folhas douradas: descritos, ok; porém a cena deve mostrar o vale verde fundo com escada de pedra, já presente; A narração trata do episódio do Anel e da recusa, mas a cena mostra só Galadriel diante da bacia: coerente com o Espelho, sem contradição |

## Cena I014 · corrigir (6/10)

Acertos: porto élfico à beira de um firth com montanhas, luz de outono, navio cinza, sem closes de rosto e estilo de pintura a óleo do século XIX. Erros: a figura no convés contradiz a narração, que pede que os magos não apareçam, e a ficha de istari só permite chegadas isoladas, não um mago visível. Corrigir removendo a figura e mantendo o navio chegando ao cais vazio.

**Induz ao proibido / contradiz o livro:**
- A figura solitária de manto cinza com cajado no convés contradiz a narração N009, que diz que o plano não mostra os magos, e pode ser lida como Gandalf sem que a cena o nomeie. A ficha de istari exige chegadas separadas, mas não autoriza mostrar um dos magos nesta cena.

Prompt original:
```
A single grey ship with grey sails gliding toward a grey stone quay of an elven harbour, the Grey Havens, at the head of a long narrow firth enclosed by grey hills and distant mountains at dusk, pale autumn light, mist on the water; one lone old wanderer in a long grey cloak stands alone at the prow, leaning on a wooden staff, seen from behind and small in the frame, with no other passengers aboard; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A single grey ship with grey sails gliding slowly toward a grey stone quay of an elven harbour, Mithlond, the Grey Havens, at the head of a long narrow firth enclosed by grey hills and distant mountains at dusk, pale autumn light, mist on the water, empty deck with no figures aboard and no figures on the quay, ropes and mooring posts, low grey stone houses along the shore; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I015 · corrigir (6/10)

O figurino de Gandalf segue a ficha (chapéu azul alto e pontudo, capa cinza, cachecol, barba e botas), e os Elfos estão corretos (altos, esguios, sem barba, de costas). O problema é o cenário 'town of Men', que o texto não sustenta, e a cena não precisa de Sauron visível, já que a narração só o nomeia. Ajuste o cenário para um porto élfico à beira-mar, sem inventar cidade humana.

**Falta do obrigatório:**
- Gandalf, de costas, com chapéu alto e pontudo AZUL de aba larga (já descrito), capa cinza, cachecol prateado, barba branca visível de lado, botas pretas enormes e cajado: elementos presentes no prompt, mantidos
- Elfos altos, esguios e sem barba, de costas ou de perfil: presentes no prompt
- Sauron não aparece na cena; a narração apenas o nomeia, então nada precisa ser mostrado dele

**Induz ao proibido / contradiz o livro:**
- 'town of Men' é um cenário genérico sem base no texto da narração (N010), que não localiza a cena; a ficha de Gandalf situa a chegada dos Istari entre os Elfos, em Lindon/Portos Cinzentos, não numa cidade dos Homens
- Ambientação urbana de pedra com praça não tem apoio canônico para um encontro entre Gandalf e Elfos nesse momento; o livro não descreve esse espaço, então o gerador tende a inventar
- A narração trata da missão dos Istari (mensageiros contra Sauron), não de uma reunião pública; a cena deve ser mais contemplativa e fiel a isso

Prompt original:
```
Gandalf seen from behind, a small old figure with a tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible; standing on a stone-paved open space in a town of Men in Middle-earth, listening to a few tall, slender Elves with no beards and no sign of age, grave and beautiful, seen from behind or in profile, faces turned away or far; evening light, figures small in the composition relative to the landscape; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gandalf seen from behind, a small old figure with a tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible; standing on a grey stone quay at the edge of a quiet elven haven by a pale grey sea, under a wide evening sky, listening to a few tall, slender Elves with no beards and no sign of age, grave and beautiful, wearing simple pale robes, seen from behind or in profile, faces turned away or far; soft evening light over the water, distant grey towers small on the shore, figures small in the composition relative to the landscape; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I018 · corrigir (5/10)

Acerta o chapéu azul, a capa cinzenta, o cachecol prateado, o cajado, o corpo mortal e o estilo sem rosto, e situa a cena no Grey Havens (firth, mar cinzento, crepúsculo de outono). Corrige: a barba longa e branca e as sobrancelhas espessas da ficha precisam aparecer, e o prompt deve deixar claro que Gandalf chega sozinho, separado dos outros Istari, sem barco compartilhado. Montanhas do firth podem ficar em sem_ficha como fundo.

**Falta do obrigatório:**
- Chapéu azul alto e pontudo (o prompt diz 'tall pointed blue hat', está ok) mas a capa cinzenta e o cachecol prateado estão presentes; falta a barba longa branca descrita de forma clara e as sobrancelhas espessas; falta indicar que é chegada separada (ele vem sozinho, último, como em Círdan's landings)
- Chegada dos Istari é por mar, do Oeste, e Gandalf é o último a chegar, sozinho; o prompt mostra apenas Gandalf, o que está coerente, mas o texto do canal N013 fala de corpos de homens reais, então a aparência deve ser de homem idoso comum, sem brilho de glória
- Círdan e o porto: a ficha pede navio branco e Círdan de barba longa só na partida; aqui a cena é de chegada, então não há obrigação de Círdan

**Induz ao proibido / contradiz o livro:**
- 'A tall pointed blue hat with a wide brim' está ok, mas 'heavy black boots' e 'stepping out into shallow waves' sugerem chegada em barco pequeno cinza, o que não é contradição; porém 'small grey boat' e 'grey ships at anchor' não é proibido
- Narração fala de Istari no plural e o prompt mostra apenas Gandalf: a cena ilustra Gandalf, não os Istari em grupo, então está ok; mas 'low grey stone houses' e 'long narrow firth' são livres, sem problema
- Risco de Gandalf parecer ator: a descrição 'seen from behind and in profile, no close-up of any face' já mitiga

**Sem ficha:** Ered Luin / montanhas cinzentas ao redor do firth (fundo)

Prompt original:
```
On a grey pebble shore of the Grey Havens at dusk, in the light of an autumn evening, a small grey boat drawn up on the stones, an old man in a long grey cloak stepping out of it into the shallow waves, the cloak soaked and clinging, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard, and heavy black boots, leaning on a plain wooden staff, a tired ordinary mortal body, seen from behind and in profile, no close-up of any face; behind him a long narrow firth between grey mountains, low grey stone houses and grey ships at anchor on a grey sea, far away; romantic 19th-century oil painting, muted silver and grey palette, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
On a grey pebble shore of the Grey Havens (Mithlond) at dusk, in the cold light of an autumn evening, a small grey boat drawn up on the stones at the water's edge, alone; an old man, not tall, in a long grey cloak soaked and clinging to his legs, stepping out of the boat into the shallow grey waves, wearing a tall pointed blue hat with a wide brim, a silver scarf, a long white beard reaching his waist, and immense black boots, leaning on a plain wooden staff, the body of an ordinary tired mortal; seen from behind and in profile, no close-up of any face; behind him a long narrow firth between grey mountains, low grey stone houses and grey ships at anchor on a grey sea, far away; romantic 19th-century oil painting, muted silver and grey palette, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I022 · corrigir (6/10)

A cena está majoritariamente fiel: Anos das Árvores sem Sol nem Lua, Telperion prateado e Laurelin dourado, Valmar com portões dourados e cúpulas de prata, e o monte verde diante do portão. O ponto fraco é a identidade de Olórin, que o prompt não sinaliza, e o céu estrelado, que não é do livro. Ajustar a descrição de Olórin como figura de luz sem forma de velho e tirar as estrelas.

**Falta do obrigatório:**
- Olórin/Gandalf ainda não é velho nem tem o figurino (no momento da cena, Maia sem forma de velho): a figura luminosa é coerente com o texto, mas o prompt não deixa claro que é Olórin antes da forma do Istari; falta a indicação de que é ele, não um Valar
- Árvores descritas com a folhagem prateada de Telperion e as flores douradas de Laurelin: falta o detalhe 'dark green leaves' de Telperion, que mostra prata por baixo
- Valmar como cidade de portões dourados e cúpulas de prata: presente, mas sem os sinos

**Induz ao proibido / contradiz o livro:**
- 'the gates of Valmar gleaming gold and silver' está certo, mas a imagem não pode sugerir a cidade branca escalonada; não há indício disso no prompt, então é ok
- Sem Sol e sem Lua: coerente com Anos das Árvores, mas 'starry sky' é pouco preciso; o livro não fala de estrelas em Valinor nesse tempo, por isso a frase deve ser evitada ou tratada como livre

**Sem ficha:** Telperion (fundo), Laurelin (fundo), Valmar (fundo), Pelori (fundo), Ezellohar (fundo)

Prompt original:
```
A towering Maia spirit shown only as a figure of radiant silver-white light without visible face or features, standing on a green rise above the fertile plains of Valinor in the Years of the Trees; beyond him the silver-leaved Tree Telperion glows silver and the golden-flowered Tree Laurelin glows gold, their light mingling over the land; distant white-capped mountains of the Pelori wall to the east, the gates of Valmar gleaming gold and silver far off; starry sky, no Sun and no Moon in the sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A towering Maia spirit, Olórin, shown only as a tall figure of radiant silver-white light without visible face or features, no staff, no hat, no beard, standing on a green rise before the western gate of Valmar in the Years of the Trees; beyond him the silver-leaved Tree Telperion, its dark green leaves shining silver beneath, glows silver, and the golden-flowered Tree Laurelin, its clusters of yellow flame hanging from its branches, glows gold, their light mingling over the fertile plains and golden wheat fields of Valinor; the gates of Valmar gleaming gold, its silver domes and bells far off on the plain; distant white-capped mountains of the Pelori wall to the east; the sky lit by the mingled light of the Trees, no Sun and no Moon in the sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I026 · corrigir (5/10)

A ficha pede cabelo e barba brancos com mechas negras, vestes que mudam de cor ('of many colours', 3018) e um olhar penetrante; o prompt traz só a túnica branca lisa e o velho branco, que é o figurino do filme. A narração (N018) é reflexiva e não mostra um momento de Saruman, então a imagem deve evitar inventar uma cena de ação e usar uma figura de costas, fiel às vestes mutáveis e sem rosto.

**Falta do obrigatório:**
- Vestes de muitas cores que cintilam e mudam de cor (3018), não branco liso
- Mechas negras entre o cabelo e a barba brancos
- Manto de cor indefinível (3019), se a cena for de Orthanc

**Induz ao proibido / contradiz o livro:**
- Prompt crava 'white robes' e cabelo todo branco, o figurino do filme (túnica branca lisa); o livro dá vestes de muitas cores em 3018 e cabelo com mechas negras
- Cena sem data: 'at dusk' sobre vale aberto não tem base no livro; o texto N018 é um comentário geral, não um momento da história
- Figura de costas sozinha sobre uma saliência não corresponde a nenhuma passagem; o livro não descreve tal cena

Prompt original:
```
Saruman the White, a tall old wizard in white robes, long white hair and beard with a few black strands, standing alone on a high rocky ledge at dusk looking out over a wide valley, small figure seen from behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Saruman the White, a tall old man of noble bearing, seen from behind and in three-quarter profile, long white hair and beard with a few black strands near the lips and ears, his great robes woven of many colours that shimmer and change hue in the dusk light, a ring on one finger, standing alone on a high rocky ledge above a wide valley, a tower of dark stone far below in the mist, small figure, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I029 · corrigir (7/10)

Está certo: hoste de Valinor com estandartes brancos, Vanyar e Noldor altos e de costas, Valar apenas como luz sem rosto, e nenhum close de rosto, conforme as fichas elfes, valar e guerre-colere. Falta o Thangorodrim da ficha: três picos, de escória e com fumaça no topo, em vez de picos denteados genéricos. Gandalf aparece só na narração como contraste e não precisa de figura nesta cena.

**Falta do obrigatório:**
- Thangorodrim: três picos negros altíssimos, de escória e cinza, com fumaça escura saindo dos topos (o prompt diz apenas picos denteados, sem contagem nem fumaça)

Prompt original:
```
The host of the Valar marching to war across a wide northern land under the cold light of distant stars: a long column of elves of Valinor, the Vanyar and the Noldor, tall and grave, in white and silver armour, seen small and from far away, many of them walking with their backs to the viewer, under great white banners rippling in the wind; among them radiant shapes of pure light without any visible form, faceless, glowing white; in the distance the jagged dark peaks of Thangorodrim rising under a heavy sky; a sense of an army of gods descending on the world; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The host of the Valar marching to war across a wide northern land under the cold light of distant stars: a long column of Elves of Valinor, the Vanyar and the Noldor, tall and grave, in white and silver armour, seen small and from far away, many of them walking with their backs to the viewer, under great white banners rippling in the wind; among them radiant shapes of pure light without any visible form, faceless, glowing white; in the distance three towering black peaks of ash and slag, the towers of Thangorodrim, rising under a heavy dark sky with thick black smoke pouring from their tops; a sense of an army of gods descending on the world; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I032 · passa (8/10)

A cena está fiel ao capítulo inicial do Silmarillion: antes das Árvores de Valinor e da criação do Sol e da Lua não há Sol nem Lua, apenas as estrelas e uma luz crepuscular. O prompt descreve esse céu corretamente, sem nenhum detalhe de filme. O único elemento não tem ficha e é só cenário de fundo, então não bloqueia; a narração fala de 'pénombre', e o prompt já traduz isso como penumbra.

**Sem ficha:** Terra-média em sua Primeira Era (cenário genérico) (fundo)

## Cena I034 · passa (9/10)

Acerto: Manwë em azul com cetro de safira, sem rosto, sem raio, sem armadura e sem coroa, com águias e falcões ao redor, conforme a ficha manwe. O círculo de tronos com Valar sem rosto junto aos portões dourados de Valmar, com cúpulas prateadas, Pelóri nevadas e as duas Árvores em luz mista, segue a ficha valar e a ficha valinor, sem Sol e sem Árvores mortas. Ponto de atenção: 'deep blue eyes' conflita com 'seen from behind'; não é proibido, mas o gerador pode desenhar olhos que não aparecem, então vale cuidar na próxima versão.

## Cena I035 · corrigir (7/10)

O prompt descreve bem Tulkas: cabelo e barba dourados, pele avermelhada, a pé, sem armas, sem rosto em close, conforme a ficha. A narração, porém, contrasta Tulkas com Aulë, e o prompt não representa esse contraste; se a cena for só Tulkas, a narração deve ser ajustada para não sugerir a presença de Aulë.

**Falta do obrigatório:**
- Tulkas deve estar a pé e sem armas visíveis; o prompt já cumpre, mas a cena deve mostrar o riso no contexto da guerra (Utumno), o que não é visível
- Aulë não aparece no prompt, embora a narração o cite como contraste; a ficha exige Aulë ligado à forja se ele estiver na cena

**Induz ao proibido / contradiz o livro:**
- Narração cita Aulë junto de Tulkas ('Pas Aulë'), mas o prompt só mostra Tulkas; a cena fica sem o contraste que o texto sugere

Prompt original:
```
Tulkas the Valiant, a huge strong figure on foot with golden hair and golden beard and ruddy skin, unarmed, laughing with his head thrown back, seen from behind against golden light, faceless, no horse, no weapon; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Tulkas the Valiant, a huge strong figure on foot with golden hair and golden beard and ruddy skin, unarmed, bare hands, laughing with his head thrown back, seen from behind against golden light, faceless, no horse, no weapon, no armour; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I130 · corrigir (8/10)

Acerta a ficha de Galadriel: muito alta, vestida de branco, cabelo dourado, de costas, bacia de prata rasa sobre pedestal de árvore, vale verde fundo, escada e jarro de prata, sem rosto. Falta apenas explicitar que o pedestal e a bacia são do Espelho e que a noite e as estrelas são coerentes com o livro; a menção a hobbits na narração não aparece na imagem e não exige ficha visível.

**Falta do obrigatório:**
- Mallorns com troncos cinza-prata e folhas douradas: descritos, ok; porém a cena deve mostrar o vale verde fundo com escada de pedra, já presente

**Induz ao proibido / contradiz o livro:**
- A narração trata do episódio do Anel e da recusa, mas a cena mostra só Galadriel diante da bacia: coerente com o Espelho, sem contradição

Prompt original:
```
A wide and shallow silver basin on a low pedestal carved like a branching tree, a silver ewer beside it, at the bottom of a deep green hollow reached by a long flight of stone steps, under a starry night sky; a very tall woman seen from behind, clad entirely in white, her long hair of deep gold, standing before the basin with her back to the viewer; silver-barked mallorn trees with golden leaves around, the still water shining like starlight; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A wide and shallow silver basin on a low pedestal carved like a branching tree, with a silver ewer standing beside it, at the bottom of a deep green hollow reached by a long flight of stone steps, under a starry night sky; a very tall woman seen from behind, clad entirely in white, her long hair of deep gold, standing before the basin with her back to the viewer; silver-barked mallorn trees with golden leaves around, the still water shining like starlight; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
