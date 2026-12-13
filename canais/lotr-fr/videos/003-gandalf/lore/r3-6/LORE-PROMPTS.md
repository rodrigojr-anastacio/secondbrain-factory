# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.015 · 12/12/2026 21:37 · `tools/lore_check.py prompts`
- Resultado: passa 2 · corrigir 7 · bloqueio 1
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Portos Cinzentos (Havres Gris)
- Fichas recomendadas (entidade só de fundo, não bloqueia): Mar/golfo de Lhûn (firth longo e estreito), Mirkwood, Scadufax (grande cavalo cinzento), fortaleza de Dol Guldur (colina sombria no sul de Mirkwood)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I085 | 4 | corrigir | cirdan, elfes, istari, mithlond | Círdan com barba longa e grisalha, velho, olhos brilhantes (a cena o mostra sem rosto, o que é aceitável, mas a barba deve estar visível no perfil); Gandalf de pé ao lado de um grande cavalo cinzento (Scadufax), não sozinho; Navio branco atracado no cais (a cena não o mostra); Narya de pedra vermelha visível na mão de Gandalf, se o momento for a entrega; Gandalf como 'humble' em ponto ao lado de Círdan no momento de chegada: a cena mostra Círdan 'gazing' a um homem velho com chapéu azul pontudo, o que confunde a chegada dos Istari com a partida; a ficha pede chegadas separadas, Saruman primeiro e Gandalf por último, e nunca o grupo reunido; Chapéu azul pontudo em Gandalf: o texto diz 'grey-clad' e 'grey-haired'; o chapéu azul é do visual de Radagast/Azuis ou de filme, não de Gandalf; Cena de chegada tratada como porto ensolarado/prateado de manhã: a ficha de Mithlond pede luz de crepúsculo ou fim de tarde de outono, tom melancólico, e não luz de manhã; Elfo 'very tall and very old' de costas é aceitável, mas 'standing very tall' com cabelo/traços não definidos pode virar elfo jovem; deixar explícito barba longa e cabelo grisalho |
| I086 | 4 | corrigir | cirdan, elfes, gandalf, mithlond, narya | Gandalf de branco (pós-Moria, 3021): o prompt o mostra de cinza com chapéu azul pontudo, que é o figurino do Gandalf cinzento; a cena é da partida de 3021, quando ele já é o Branco; Gandalf de pé ao lado de um grande cavalo cinzento (Scadufax) no cais; Narya de pedra vermelha visível na mão de Gandalf (só cabe na partida, não na entrega); Navio branco atracado no cais; Gandalf de cinza com chapéu azul e capa cinza descrito como a figura da cena, quando o narrador (N080) fala da entrega c. TA 1000, mas a ficha de Mithlond situa a cena na partida de 3021; a cena mistura as duas datas; A entrega de Narya (N080) aparece com o anel fechado na mão, o que o narrador exige; isso é coerente com o livro, mas o prompt não mostra a pedra, e o narrador manda não mostrá-la até o N121, então a cena está certa nesse ponto; Gandalf sem definição de época: a ficha de Gandalf proíbe o chapéu cinza no Gandalf cinzento, mas o prompt usa o figurino cinza de Jackson, o que induz ao proibido; Navio e céu cinzentos sem o navio branco da última partida |
| I087 | 6 | corrigir | anneau-unique | Se o objeto escondido é o Um Anel, o prompt precisa dizer isso e descrever um anel de ouro liso, sem pedra e sem gravação visível, como em The Fellowship of the Ring I.2.; As duas figuras não são identificadas. Como o prompt não diz quem são, a cena fica genérica e não tem relação com um momento do livro.; A luz quente saindo entre os dedos pode ser lida como brilho de filme ou como inscrição de fogo visível fora do fogo, o que a ficha do anel proíbe.; Dizer só 'small hidden object' sem identificar o objeto deixa aberta a leitura de um anel com pedra ou de outro objeto, sem ancoragem no texto. |
| I088 | 6 | bloqueio | gandalf, istari | Gandalf deve ser cinzento com chapéu azul alto e pontudo (o prompt está correto nisso), mas a cena mostra o chapéu com aba larga 'clearly visible' sem reforçar a cor azul de forma explícita no conjunto; Portos Cinzentos (Havres Gris) sem descrição de cidade-porto élfica: o prompt diz 'grey harbour' e 'pale stone quay', o que é genérico mas aceitável; falta indicar a presença das naus élficas e a costa do Oeste; Cena de partida: Gandalf deve estar sozinho, sem os outros Istari, o que o prompt já respeita; Gandalf aparece com Narya implicitamente: 'one hand closed at his side with no ring visible' é coerente, mas o texto da narração (N082) fala do anel mais poderoso; a cena deve manter Narya oculto, sem anel em destaque; 'Walking away from a grey harbour' e 'then up a winding road into green hills' sugerem a partida ainda não datada; o livro não descreve a saída de Gandalf dos Portos, então é livre, mas o prompt crava 'low grey dawn sky' que é detalhe não canônico; 'Immense black boots' e 'silver scarf' estão corretos pelo texto; 'leaning on a plain wooden staff' é livre (formato do cajado é livre), sem conflito |
| I090 | 8 | corrigir | dol-guldur, mirkwood, sauron | Abetos 'thinning toward the south' contradizem a ficha de Mirkwood, que situa abetos escuros e fechados no sul, em volta de Dol Guldur ('where the trees strive one against another'). Corrigir para floresta de abetos mais densa ao sul. |
| I091 | 9 | passa | dol-guldur, gandalf, mirkwood | — |
| I092 | 4 | corrigir | conseil-blanc, gandalf, mirkwood, sauron | Gandalf cinzento deve ter chapéu azul alto e pontudo (o prompt diz 'blue', está ok), mas a cena é narrada em 2851 e a ficha de Dol Guldur/Mirkwood exige floresta escura de Terceira Era tardia: ok; O Conselho Branco é citado na narração ('devant le Conseil Blanc'), mas o prompt mostra só Gandalf sozinho; se a cena for o conselho, falta Saruman de branco à cabeceira e elfos nobres (Elrond, Galadriel, Círdan) como obrigatório visível; Sauron só como presença: sombra/escuridão viva é aceitável, mas o prompt não mostra o Olho de chama vermelha nem marca a forma sem rosto como obrigatória; Narração diz que Gandalf 'demande une attaque' perante o Conselho, e o prompt põe Gandalf sozinho numa porta de pedra diante da escuridão: cena contradiz o livro, pois o livro diz que ele pediu o ataque ao Conselho e foi vencido por Saruman (Unfinished Tales), não que atacou sozinho; 'Deep in the dark pits beneath a fortress' descreve masmorra subterrânea, que o livro não dá para Dol Guldur; a ficha descreve colina pedregosa com nuvem negra e abetos, não poços subterrâneos; 'Shapeless living shadow' e 'no eye' aproximam-se do Sauron de presença, mas o livro fixa o Olho de chama vermelha; não é proibido, mas é incompleto |
| I095 | 6 | corrigir | anduin, champs-aux-iris, mirkwood, saroumane | Floresta escura de Mirkwood a leste descrita como no livro (já descrita no prompt, mas faltam troncos retorcidos com teias apenas nas laterais e trilha élfica); Saruman como figura de costas ou de perfil, em vestes que mudam de cor ou manto de cor indefinível, não branco liso; no prompt está 'plain white robes', o que contradiz a ficha (vestes de muitas cores em 3018); Vigias encapuzados procurando nos charcos, com lírios-amarelos (íris) visíveis; 'Plain white robes' cria vestes brancas lisas, que a ficha não sustenta para o período de busca pelo Anel (3018: vestes de muitas cores que cintilam); Cena mostra Saruman no campo a vigiar pessoalmente, mas o livro diz que ele 'pôs vigias'; a presença pessoal é livre, mas o prompt deve deixar claro que ele observa de longe; Cabelo e barba totalmente brancos; a ficha pede mechas negras perto dos lábios e das orelhas |
| I096 | 9 | passa | dol-guldur, mirkwood, sauron | — |
| I097 | 7 | corrigir | barad-dur, gandalf, sauron | Gandalf citado na narração não aparece no prompt; se a cena for mostrar o que a narração diz, o prompt não precisa de Gandalf visível, mas a cena deve deixar claro que é Sauron/Barad-dûr que retorna, sem contradição; Olho de chama vermelha descrito como presença, ok; falta a coroa de ferro explícita já presente, então nada faltando de Barad-dûr; 'a great lidless eye' sem limitar ao Olho entre nuvens pode virar o olho pousado no topo da torre; o prompt já diz 'far above the fortress', o que está correto, mas convém reforçar que não está sobre a torre; 'romantic 19th-century oil painting' e 'ash-grey skies' estão corretos; nada de filme detectado |

## Cena I085 · corrigir (4/10)

Acerta ao usar Círdan alto e velho no cais de Mithlond, com paleta cinza e rosto oculto, em linha com a ficha. Erra ao colocar Gandalf com chapéu azul pontudo e em cena de chegada à luz da manhã: o texto descreve Gandalf como cinzento, com cajado, e a chegada dos Istari é separada e no crepúsculo, e a partida é que tem Gandalf de pé ao lado de um cavalo cinzento e um navio branco.

**Falta do obrigatório:**
- Círdan com barba longa e grisalha, velho, olhos brilhantes (a cena o mostra sem rosto, o que é aceitável, mas a barba deve estar visível no perfil)
- Gandalf de pé ao lado de um grande cavalo cinzento (Scadufax), não sozinho
- Navio branco atracado no cais (a cena não o mostra)
- Narya de pedra vermelha visível na mão de Gandalf, se o momento for a entrega

**Induz ao proibido / contradiz o livro:**
- Gandalf como 'humble' em ponto ao lado de Círdan no momento de chegada: a cena mostra Círdan 'gazing' a um homem velho com chapéu azul pontudo, o que confunde a chegada dos Istari com a partida; a ficha pede chegadas separadas, Saruman primeiro e Gandalf por último, e nunca o grupo reunido
- Chapéu azul pontudo em Gandalf: o texto diz 'grey-clad' e 'grey-haired'; o chapéu azul é do visual de Radagast/Azuis ou de filme, não de Gandalf
- Cena de chegada tratada como porto ensolarado/prateado de manhã: a ficha de Mithlond pede luz de crepúsculo ou fim de tarde de outono, tom melancólico, e não luz de manhã
- Elfo 'very tall and very old' de costas é aceitável, mas 'standing very tall' com cabelo/traços não definidos pode virar elfo jovem; deixar explícito barba longa e cabelo grisalho

**Sem ficha:** Mar/golfo de Lhûn (firth longo e estreito) (fundo)

Prompt original:
```
Círdan the Shipwright, a very tall and very old Elf lord in grey robes with a long silver beard, seen from behind or in far profile, face not visible, standing very tall at the end of the Grey Havens: a grey stone quay at the head of a long narrow firth enclosed by grey hills, grey ships, pale grey-silver light, gazing at a small aged grey-cloaked old man with a tall pointed blue hat and a staff before him, silver morning light; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Círdan the Shipwright, a very tall and very old Elf lord with a long grey beard and grey hair, seen from behind or in far profile, face not visible, standing at the head of a grey stone quay in the Grey Havens, a long narrow firth enclosed by grey hills, grey elven ships moored along the quay and a white ship at the wharf, twilight of late autumn, pale grey-silver light, melancholy mood; on the quay a single small aged figure robed in grey, leaning on a staff, with a great grey horse standing beside him, seen from a distance, face not visible, arriving alone; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I086 · corrigir (4/10)

Acerto: Círdan é descrito como elfo muito alto, velho, de barba longa e cinzenta, de perfil e sem close, conforme a ficha. Erro: a cena mistura a entrega de Narya (c. TA 1000, Gandalf ainda cinzento) com o cais da partida de 3021 (Gandalf branco, cavalo Scadufax, navio branco), e o prompt usa o figurino cinza com chapéu azul, que pertence ao Gandalf cinzento, sem sinal do Branco. Como o narrador pede a entrega com a mão fechada, a cena deve ser a entrega c. TA 1000, e então o cavalo e o navio branco saem, ou a cena passa para a partida de 3021, e então Gandalf deve estar de branco e a mão pode mostrar Narya.

**Falta do obrigatório:**
- Gandalf de branco (pós-Moria, 3021): o prompt o mostra de cinza com chapéu azul pontudo, que é o figurino do Gandalf cinzento; a cena é da partida de 3021, quando ele já é o Branco
- Gandalf de pé ao lado de um grande cavalo cinzento (Scadufax) no cais
- Narya de pedra vermelha visível na mão de Gandalf (só cabe na partida, não na entrega)
- Navio branco atracado no cais

**Induz ao proibido / contradiz o livro:**
- Gandalf de cinza com chapéu azul e capa cinza descrito como a figura da cena, quando o narrador (N080) fala da entrega c. TA 1000, mas a ficha de Mithlond situa a cena na partida de 3021; a cena mistura as duas datas
- A entrega de Narya (N080) aparece com o anel fechado na mão, o que o narrador exige; isso é coerente com o livro, mas o prompt não mostra a pedra, e o narrador manda não mostrá-la até o N121, então a cena está certa nesse ponto
- Gandalf sem definição de época: a ficha de Gandalf proíbe o chapéu cinza no Gandalf cinzento, mas o prompt usa o figurino cinza de Jackson, o que induz ao proibido
- Navio e céu cinzentos sem o navio branco da última partida

**Sem ficha:** Scadufax (grande cavalo cinzento) (fundo)

Prompt original:
```
On the Grey Havens: a grey stone quay at the head of a long narrow firth enclosed by grey hills, grey ships, pale grey-silver light, Círdan the Shipwright, a very tall and very old Elf lord in grey robes with a long silver beard, seen from behind or in far profile, face not visible holds out his closed hand to a small aged grey-cloaked figure with a tall pointed blue hat and a staff, nothing visible in the hand, both seen in far profile; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
On the Grey Havens, the Elven haven Mithlond at the head of a long narrow firth enclosed by grey hills, a quay of grey stone, low grey stone storehouses, grey ships at anchor, pale grey-silver twilight light over still water. Círdan, a very tall and very old Elf lord with a long grey beard and grey robes, seen from behind or in far profile, face not visible, holds out his closed hand toward a small aged figure in a long grey cloak, a tall pointed blue hat with a broad brim and a silver scarf, with a staff, seen in far profile; nothing visible in the closed hand, no red stone showing. The figures are small on the quay. No close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness.
```

## Cena I087 · corrigir (6/10)

O prompt está em estilo correto (sem rosto, sem texto, sem moldura, sem ator), mas não nomeia nenhuma entidade e não diz o que é o objeto. Se a cena quer mostrar o Um Anel, ele deve ser nomeado e descrito como anel de ouro liso, sem pedra, conforme a ficha anneau-unique; a luz deve ser clara e sem letras visíveis. Se a cena não é o Anel, ela precisa de outra identificação no texto para não ficar sem ancoragem canônica.

**Falta do obrigatório:**
- Se o objeto escondido é o Um Anel, o prompt precisa dizer isso e descrever um anel de ouro liso, sem pedra e sem gravação visível, como em The Fellowship of the Ring I.2.
- As duas figuras não são identificadas. Como o prompt não diz quem são, a cena fica genérica e não tem relação com um momento do livro.

**Induz ao proibido / contradiz o livro:**
- A luz quente saindo entre os dedos pode ser lida como brilho de filme ou como inscrição de fogo visível fora do fogo, o que a ficha do anel proíbe.
- Dizer só 'small hidden object' sem identificar o objeto deixa aberta a leitura de um anel com pedra ou de outro objeto, sem ancoragem no texto.

Prompt original:
```
Two hands in grey sleeves, one old and one older, meeting as one closes over a small hidden object, a faint warm light escaping between the fingers, nothing visible inside; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Two hands in plain grey sleeves, one old and one older, meeting as the fingers of the older one close over a small plain gold ring, unset, with no stone and no visible marks, held in a dark stone tunnel under misty mountains; a faint warm glow seeps between the knuckles, no lettering visible, no fire, nothing else inside the hand; no close-up of any face, figures seen from behind or in profile; romantic 19th-century oil painting, dramatic chiaroscuro, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I088 · bloqueio (6/10)

O prompt acerta as marcas do Gandalf cinzento (chapéu azul alto com aba, capa cinza, cachecol prateado, barba branca, botas pretas, cajado, rosto oculto) e respeita o estilo do canal. Corrigir: explicitar que o chapéu é azul (não cinza), que Narya permanece oculto, e descrever os Portos Cinzentos com a costa e as naus élficas; a cena da narração (N082, após a volta de Moria? não, é a partida c. TA 3019 ou a chegada) deve ser datada, pois a ficha não mostra a saída dos Portos como cena canônica.

**Falta do obrigatório:**
- Gandalf deve ser cinzento com chapéu azul alto e pontudo (o prompt está correto nisso), mas a cena mostra o chapéu com aba larga 'clearly visible' sem reforçar a cor azul de forma explícita no conjunto
- Portos Cinzentos (Havres Gris) sem descrição de cidade-porto élfica: o prompt diz 'grey harbour' e 'pale stone quay', o que é genérico mas aceitável; falta indicar a presença das naus élficas e a costa do Oeste
- Cena de partida: Gandalf deve estar sozinho, sem os outros Istari, o que o prompt já respeita

**Induz ao proibido / contradiz o livro:**
- Gandalf aparece com Narya implicitamente: 'one hand closed at his side with no ring visible' é coerente, mas o texto da narração (N082) fala do anel mais poderoso; a cena deve manter Narya oculto, sem anel em destaque
- 'Walking away from a grey harbour' e 'then up a winding road into green hills' sugerem a partida ainda não datada; o livro não descreve a saída de Gandalf dos Portos, então é livre, mas o prompt crava 'low grey dawn sky' que é detalhe não canônico
- 'Immense black boots' e 'silver scarf' estão corretos pelo texto; 'leaning on a plain wooden staff' é livre (formato do cajado é livre), sem conflito

**Sem ficha:** Portos Cinzentos (Havres Gris)

Prompt original:
```
Gandalf the Grey, a small old man seen from behind and in profile, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a plain wooden staff, face not visible, walking away from a grey harbour along a pale stone quay with grey-sailed ships at anchor, then up a winding road into green hills under a low grey dawn sky, one hand closed at his side with no ring visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gandalf the Grey, a small old man seen from behind and in profile, a tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a plain wooden staff, face not visible, one hand closed at his side with no ring visible, walking away from the grey harbour of the Grey Havens along a pale stone quay with tall white-sailed elven ships at anchor on grey water, then up a winding road into green hills under a low grey dawn sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I090 · corrigir (8/10)

Está certo: a Grand'Peur sombria com teias que não tocam a trilha élfica, esquilos negros, colina nua com fortaleza, covas e nuvem negra, e a presença do Necromante só como sombra, sem rosto, seguem a ficha de Mirkwood e de Dol Guldur. O erro está em 'dark fir trees thinning toward the south': a ficha de Mirkwood diz que o sul tem abetos escuros e fechados, em volta de Dol Guldur, então o trecho deve dizer o contrário.

**Induz ao proibido / contradiz o livro:**
- Abetos 'thinning toward the south' contradizem a ficha de Mirkwood, que situa abetos escuros e fechados no sul, em volta de Dol Guldur ('where the trees strive one against another'). Corrigir para floresta de abetos mais densa ao sul.

Prompt original:
```
Deep inside the southern part of a dark, oppressive forest of Mirkwood: huge gnarled black-trunked trees with ivy and lichen, thick dark cobwebs stretched between the trunks, a few black squirrels on the branches, a faint narrow elven path in the gloom that stays clear of the webs, almost no green light, dark fir trees thinning toward the south; in the distance between the trunks, a bare dark rocky hill crowned by a grim fortress with low pits and dark dungeon openings at its base, a black cloud hanging above it and a faint shadowy presence over the walls, no figure, no face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Deep inside the southern part of a dark, oppressive forest of Mirkwood: huge gnarled black-trunked trees with ivy and lichen, thick dark cobwebs stretched between the trunks, a few black squirrels on the branches, a faint narrow elven path in the gloom that stays clear of the webs, almost no green light, dense dark fir trees crowding together toward the south, their branches rotting and withering; in the distance between the trunks, a bare dark rocky hill crowned by a grim fortress with low pits and dark dungeon openings at its base, a black cloud hanging above it and a faint shadowy presence over the walls, no figure, no face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I091 · passa (9/10)

O prompt descreve bem o obrigatório do Gandalf cinzento: chapéu azul alto e pontudo com aba, capa cinza, cachecol prateado, barba branca longa, botas pretas enormes, cajado e rosto oculto, conforme a ficha. A floresta segue a ficha de Mirkwood (troncos retorcidos, hera, líquen, teias que não bloqueiam a trilha, luz esverdeada fraca), e a colina escura com covas e abetos ao sul corresponde a Dol Guldur. A narração fala da 'ombra' (Sauron) sem a mostrar, então não há entidade de Sauron a listar; a cena é fiel ao texto de 2850.

## Cena I092 · corrigir (4/10)

Acerta o figurino de Gandalf (chapéu azul alto, capa cinza, cachecol prateado, botas pretas), a floresta sombria do sul com abetos e nuvem negra, e a regra de não mostrar rosto de Sauron. Erra ao colocar o Gandalf sozinho numa masmorra, quando a narração pede o Conselho Branco com Saruman à cabeceira e elfos nobres, e ao inventar poços subterrâneos que a ficha de Dol Guldur não sustenta.

**Falta do obrigatório:**
- Gandalf cinzento deve ter chapéu azul alto e pontudo (o prompt diz 'blue', está ok), mas a cena é narrada em 2851 e a ficha de Dol Guldur/Mirkwood exige floresta escura de Terceira Era tardia: ok
- O Conselho Branco é citado na narração ('devant le Conseil Blanc'), mas o prompt mostra só Gandalf sozinho; se a cena for o conselho, falta Saruman de branco à cabeceira e elfos nobres (Elrond, Galadriel, Círdan) como obrigatório visível
- Sauron só como presença: sombra/escuridão viva é aceitável, mas o prompt não mostra o Olho de chama vermelha nem marca a forma sem rosto como obrigatória

**Induz ao proibido / contradiz o livro:**
- Narração diz que Gandalf 'demande une attaque' perante o Conselho, e o prompt põe Gandalf sozinho numa porta de pedra diante da escuridão: cena contradiz o livro, pois o livro diz que ele pediu o ataque ao Conselho e foi vencido por Saruman (Unfinished Tales), não que atacou sozinho
- 'Deep in the dark pits beneath a fortress' descreve masmorra subterrânea, que o livro não dá para Dol Guldur; a ficha descreve colina pedregosa com nuvem negra e abetos, não poços subterrâneos
- 'Shapeless living shadow' e 'no eye' aproximam-se do Sauron de presença, mas o livro fixa o Olho de chama vermelha; não é proibido, mas é incompleto

**Sem ficha:** fortaleza de Dol Guldur (colina sombria no sul de Mirkwood) (fundo)

Prompt original:
```
Deep in the dark pits beneath a fortress on a bare dark hill in the southern part of a gloomy Mirkwood forest, with dark fir trees and a black cloud over the hill, Gandalf the Grey, a small old man seen from behind, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible, stands small in a doorway of rough dark stone facing a vast darkness where a shapeless living shadow stirs, no eye, no figure, no flame; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Dusk over the southern Mirkwood forest, a bare stony hill crowned by a grim dark fortress of black stone, a heavy black cloud hanging over its summit, dark fir trees strained and withered around its slopes, faint greenish light under the trees. Inside a vast hall of dark stone with tall pillars, a council of the Wise seated around a long table: at the far end, Saruman the White in flowing white robes, tall, seated at the head; elven lords with pale faces turned away, Elrond and Galadriel in pale grey and silver, Círdan at the side. Standing small before them, seen from behind, Gandalf the Grey: tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible, urging with one raised hand. In the far dark of an open doorway, a shapeless living shadow stirs, no eye, no figure, no flame. Figures small and distant, no close-up of any face; romantic 19th-century oil painting, warm candlelight against cold darkness, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I095 · corrigir (6/10)

Acerto: rio Anduin muito largo a oeste, Mirkwood escura a leste, charcos de juncos e íris amarelas, figura de costas e sem rosto, sem texto e sem moldura. Erro: Saruman com 'plain white robes' e cabelo todo branco contradiz a ficha (vestes de muitas cores que mudam, mechas negras); cena de dusk e vigias é livre, mas a figura deve ser de longe, sem detalhe de filme.

**Falta do obrigatório:**
- Floresta escura de Mirkwood a leste descrita como no livro (já descrita no prompt, mas faltam troncos retorcidos com teias apenas nas laterais e trilha élfica)
- Saruman como figura de costas ou de perfil, em vestes que mudam de cor ou manto de cor indefinível, não branco liso; no prompt está 'plain white robes', o que contradiz a ficha (vestes de muitas cores em 3018)
- Vigias encapuzados procurando nos charcos, com lírios-amarelos (íris) visíveis

**Induz ao proibido / contradiz o livro:**
- 'Plain white robes' cria vestes brancas lisas, que a ficha não sustenta para o período de busca pelo Anel (3018: vestes de muitas cores que cintilam)
- Cena mostra Saruman no campo a vigiar pessoalmente, mas o livro diz que ele 'pôs vigias'; a presença pessoal é livre, mas o prompt deve deixar claro que ele observa de longe
- Cabelo e barba totalmente brancos; a ficha pede mechas negras perto dos lábios e das orelhas

**Sem ficha:** Mirkwood (fundo)

Prompt original:
```
A wide marshland of tall reeds and clumps of yellow irises on the eastern bank of a very broad river, the Anduin, at dusk, its far western shore lost in distant dim mountains; a few cloaked watchers in dark hooded cloaks searching among the shallow pools and reed channels; behind the marsh to the east, a dark dense forest of huge gnarled trunks, twisted branches, ivy and lichen hanging down, leaves dark and long, almost no light under the canopy; on a low rise above the marsh, seen from behind or in far profile with the face not visible, Saruman the White, a tall old wizard in plain white robes with long white hair and beard, standing still and watching; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A wide marshland of tall reeds and clumps of yellow irises on the eastern bank of a very broad river, the Anduin, at dusk, its far western shore lost in distant dim mountains; a few cloaked watchers in dark hooded cloaks searching among the shallow pools and reed channels; behind the marsh to the east, a dark dense forest of huge gnarled trunks, twisted branches, ivy and lichen hanging down, leaves dark and long, almost no light under the canopy, a narrow forest path; on a low rise above the marsh, seen from far behind in small distant profile with the face not visible, an old man of tall bearing leaning on a staff, wearing a great cloak whose colour shifts and shimmers in the dusk light, grey-white hair with dark strands; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I096 · passa (9/10)

Cena fiel à ficha de Dol Guldur: colina escura no sul da Mirkwood, abetos, nuvem negra, fortaleza com covas e entradas baixas, e Sauron só como presença (sombra que se afasta, sem figura nem rosto), como pede a ficha de Sauron para a Terceira Era. Único ponto a vigiar: 'a lone traveler's path' pode sugerir uma figura humana, mas não é proibido e o prompt diz 'without any figure'.

## Cena I097 · corrigir (7/10)

Barad-dûr está descrita de acordo com o livro: fortaleza negra e colossal, muitas torres, pináculos cruéis e coroa de ferro no topo (The Return of the King VI.3), e o Olho aparece como presença distante, sem chifres, conforme a ficha de Sauron. Ajuste: a narração diz que Gandalf obteve a força e Sauron mudou de endereço, então a cena deve mostrar a reconstrução de Barad-dûr e a presença de Sauron sem sugerir que Gandalf esteja presente; o prompt está fiel ao texto, mas reforçar que o Olho está entre nuvens e distante da torre evita o desenho de filme.

**Falta do obrigatório:**
- Gandalf citado na narração não aparece no prompt; se a cena for mostrar o que a narração diz, o prompt não precisa de Gandalf visível, mas a cena deve deixar claro que é Sauron/Barad-dûr que retorna, sem contradição
- Olho de chama vermelha descrito como presença, ok; falta a coroa de ferro explícita já presente, então nada faltando de Barad-dûr

**Induz ao proibido / contradiz o livro:**
- 'a great lidless eye' sem limitar ao Olho entre nuvens pode virar o olho pousado no topo da torre; o prompt já diz 'far above the fortress', o que está correto, mas convém reforçar que não está sobre a torre
- 'romantic 19th-century oil painting' e 'ash-grey skies' estão corretos; nada de filme detectado

Prompt original:
```
Barad-dûr, an immense black fortress of many towers and battlements on a spur of dark mountains, its topmost tower crowned with cruel pinnacles like an iron crown, rising blacker than the shadows around it under ash-grey skies, being raised again, with iron scaffolds and smoke rising from fires all around the walls; far above the fortress, in dark clouds, a great lidless eye of red fire glows as a distant presence, no horns, no body, no figure; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Barad-dûr, an immense black fortress of many towers and battlements on a spur of dark mountains, its topmost tower crowned with cruel pinnacles like an iron crown, rising blacker and darker than the vast shades around it under ash-grey skies, being raised again, with iron scaffolds and smoke rising from fires around the walls; high above the fortress, far from its towers, within dark clouds, a distant lidless eye of red fire glows faintly as a presence, no horns, no body, no figure, no eye resting on the tower; no Gandalf in the scene; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
