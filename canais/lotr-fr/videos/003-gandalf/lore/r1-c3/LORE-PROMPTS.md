# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 60 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.022 · 12/12/2026 21:21 · `tools/lore_check.py prompts`
- Resultado: passa 0 · corrigir 10 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Gollum (túnel de Gollum sob as Montanhas Nevoentas), Montanhas Nevoentas

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I093 | 7 | corrigir | conseil-blanc, gandalf, sauron | Saruman, chefe do conselho, deve aparecer de branco à cabeceira; 'a white-robed wizard at the head' é vago e o gerador não sabe que é Saruman; Os elfos nobres (Elrond, Galadriel, Círdan) estão só como 'elves' genéricos; a ficha pede senhores élficos visivelmente nobres |
| I094 | 5 | corrigir | conseil-blanc, istari, saroumane | Elfos nobres no conselho (Elrond, Galadriel, Círdan) e Gandalf de cinza com chapéu azul, ausentes do prompt; Ambiente nobre de salão, figuras pequenas; Saruman com vestes que mudam de cor (muitas cores), não branco liso, pois a cena é de 3018 ou antes sem justificativa clara; a ficha exige cor de muitas cores em 3018 e veste branca antes da traição; Só Saruman de branco à cabeceira, sem os demais membros: a ficha do conselho exige elfos nobres e Gandalf; Vestes brancas lisas: o livro descreve vestes que cintilam em muitas cores em 3018; a cena do conselho do narrador (N087) é anterior à traição, então o branco é coerente, mas o prompt deve deixar claro que é a fase de Curunír, sem cabelo negro na chegada; Rosto de perfil distante é aceitável, mas a mão levantada e a cabeceira sem companhia contradizem a composição do conselho |
| I095 | 4 | corrigir | anneau-unique, dol-guldur, mirkwood, saroumane, sauron | O cenário do prompt (pântano de íris amarelas junto a um grande rio, ao entardecer) não corresponde ao lugar que a narração indica: a narração fala de Sauron ficando 'lá', onde Saruman queria que ele permanecesse, e a ficha de Dol Guldur pede colina escura, no sul da floresta sombria, com fortaleza e covas. Sauron não aparece como presença (na Terceira Era só como sombra ou Olho), e a presença dele não é descrita no prompt.; O anel não precisa ser visível, mas, se aparecer, deve ser anel de ouro liso, sem pedra, sem gravação fora do fogo.; Cenário de pântano com íris e rio grande: contradiz a narração, que situa Sauron em um lugar que Saruman quer manter sob vigia (Dol Guldur, na ficha), e a ficha de Dol Guldur proíbe ambientes claros e élficos.; Saruman com cabelo e barba brancos e vestes brancas está correto para a época de Dol Guldur (antes da traição de 3018), mas a ficha veta cenas anteriores à traição com vestes de muitas cores, o que não se aplica aqui. |
| I096 | 3 | corrigir | conseil-blanc, dol-guldur, saroumane, sauron | Dol Guldur como colina escura no sul da floresta sombria, com fortaleza e covas/subterrâneos (o prompt mostra uma colina nua sem árvores, sem indicar a floresta escura de Mirkwood com teias de forma clara; a colina nua só é aceitável como Amon Lanc); Sauron como presença apenas: sombra ou escuridão viva ou Olho vermelho, sem figura; o prompt descreve a escuridão fugindo como fumaça, o que é aceitável, mas precisa deixar claro que é sombra e não figura; Conselho Branco não aparece visualmente: a narração diz que os Sábios desdobram seu poder, mas o prompt mostra apenas uma explosão de luz; se a cena for sobre o Conselho, deve mostrar figuras pequenas de elfos nobres, Gandalf de cinza e Saruman de branco à cabeceira, de costas ou de longe; A narração diz que Saruman aceitou e a cena não mostra a relação com o Conselho; o prompt pode ser lido como uma luz de poder genérica, sem a identidade dos Sábios; Sauron pode ser lido como figura se a fortaleza for apresentada como sua morada sem sombra; deve ficar claro que é só presença |
| I097 | 7 | corrigir | barad-dur, gandalf, sauron | Barad-dûr: pináculos cruéis e 'coroa de ferro' na torre mais alta (o prompt diz apenas 'many battlements'; falta a coroa de ferro como elemento visível); O prompt diz 'not a thin spiky film tower', o que é correto, mas a cena nomeia Gandalf na narração sem mostrá-lo; a imagem não deve sugerir figura de Gandalf nem Sauron em forma corpórea; Sauron como 'lidless eye' de fogo vermelho é aceitável pela ficha (Olho de chama vermelha acima da torre), mas o prompt deve evitar que o Olho pareça pousado sobre a torre entre chifres; posicioná-lo entre nuvens acima da torre; A narração diz que Sauron 'mudou de endereço' após Gandalf obter a força (Narya, nos Portos), e a cena mostra Barad-dûr já reconstruída; coerente com a Terceira Era, pois Sauron se declara em 2951, mas 'scaffolds' e 'being rebuilt' são detalhe livre não garantido pelo livro e devem ser suavizados |
| I098 | 7 | corrigir | hobbits, nains | Pés descalços e grandes, cobertos de pelo castanho encaracolado, visíveis na posição de quatro apoios (a ficha exige pés descalços e peludos como traço do hobbit) |
| I100 | 3 | corrigir | conseil-blanc, hobbits, sauron | Conselho Branco em ação: elfos nobres (Elrond, Galadriel, Círdan), Gandalf de cinza com chapéu azul e Saruman de branco à cabeceira, em salão nobre, sem rostos em close; Sauron representado pela presença: sombra escura ou o Olho de chama vermelha, sem forma física nem rosto; Hobbit descrito com pés descalços e grandes, cobertos de pelo castanho encaracolado, roupa colorida de Condado, sem barba e sem rosto em close; Caverna/túnel de pedra escura com a luz distante que a narração sugere; O prompt só mostra um hobbit sozinho num túnel, sem o Conselho nem Sauron, então a cena não corresponde à narração (que fala de Sábios e de Sauron recuando); A narração sugere que o hobbit está numa caverna perdida; a ficha de hobbits pede pés descalços e grandes, que o prompt não descreve, e a silhueta genérica pode virar criança humana ou gnomo |
| I101 | 6 | corrigir | anneau-unique, gandalf | Gandalf não aparece identificável: a mão de um velho anônimo não basta, já que a narração diz que a força vem parar na mão de Gandalf. Falta algum sinal visível dele, como a capa longa cinza (com punho e dobra da manga), a aba de um chapéu alto e pontudo azul (Hobbit, cap. 1) na borda do quadro ou a ponta de uma barba branca longa, sem close de rosto.; Anel: a ficha pede ouro liso, sem pedra e sem gravação visível. O prompt diz 'small plain gold ring', o que está correto; convém reforçar 'sem pedra e sem inscrição', para o gerador não inventar um anel decorado.; Nenhum elemento proibido explícito. Ponto de atenção: sem mostrar o chapéu azul ou a barba, a imagem pode ser lida como um velho qualquer, o que fica no limite do canônico. |
| I102 | 6 | corrigir | anneau-unique, bag-end, gandalf, hobbits | Porta redonda verde com maçaneta de latão no centro (obrigatório da toca de Bag End, se a porta aparecer na cena); Cortinas puxadas além das venezianas fechadas por fora, para a sala ficar escura como no livro; Gandalf de costas ou em silhueta, com chapéu azul alto e pontudo, capa cinza e barba branca (a narração o nomeia como quem fecha as janelas); Hobbit pequeno de costas ou de perfil, sem barba, pés descalços (Frodo, a quem o Anel é oferecido); O prompt mostra só a sala vazia, sem Gandalf nem Frodo, embora a narração diga que Gandalf fecha as janelas e Frodo oferece o Anel: a cena fica desconectada do texto; Sem o Anel visível, a cena perde a ligação com o objeto central da narração (o Anel é liso, de ouro, sem pedra); não há risco de filme, só falta de fidelidade |
| I103 | 8 | corrigir | anneau-unique, bag-end, gandalf, hobbits | paredes de madeira (panelled) e janela redonda de toca de hobbit, pela ficha de bag-end |

## Cena I093 · corrigir (7/10)

Acertos: Gandalf de chapéu azul alto e pontudo, capa cinza, cachecol prateado, barba branca, botas pretas, visto de costas e sem rosto, conforme a ficha gandalf; o conselho em salão alto segue a ficha conselho-blanc. Falta descrever visualmente o chefe de branco à cabeceira (Saruman) e os elfos nobres do conselho. Como a narração diz que Gandalf pede ataque e é vetado, a cena deve mostrar o conselho ouvindo, não decidindo.

**Falta do obrigatório:**
- Saruman, chefe do conselho, deve aparecer de branco à cabeceira; 'a white-robed wizard at the head' é vago e o gerador não sabe que é Saruman
- Os elfos nobres (Elrond, Galadriel, Círdan) estão só como 'elves' genéricos; a ficha pede senhores élficos visivelmente nobres

Prompt original:
```
The White Council in a high hall with tall windows: Gandalf the Grey, an old man with a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard and immense black boots, leaning on a wooden staff, seen small and from behind, face not visible stands making his case before the seated Wise, elves and a white-robed wizard at the head, all small figures; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A high stone hall of the White Council with tall arched windows letting in pale silver light; at the head of a long table sits an elderly wizard in flowing pure white robes, Saruman as chief of the Council, small and seen from the side; around the table sit tall, noble Elven lords with long hair and fine robes, among them Elrond, Galadriel and Círdan, all small figures; in the centre of the hall stands Gandalf the Grey seen small and from behind, a tall pointed blue hat with a wide brim, a long grey cloak, a silver scarf, a long white beard, immense black boots, leaning on a wooden staff, making his case; no close-up of any face, no visible faces; romantic 19th-century oil painting, warm candlelight and cold window light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I094 · corrigir (5/10)

O prompt acerta em Saruman como chefe à cabeceira, de branco, sem close de rosto, e em evitar figurino de filme. Falta o conselho completo da ficha conselho-blanc: Elrond, Galadriel, Círdan e Gandalf de cinza com chapéu azul, em salão nobre. O narrador fala do conselho em que Saruman dissuade, então a cena deve mostrar a reunião, não só o chefe.

**Falta do obrigatório:**
- Elfos nobres no conselho (Elrond, Galadriel, Círdan) e Gandalf de cinza com chapéu azul, ausentes do prompt
- Ambiente nobre de salão, figuras pequenas
- Saruman com vestes que mudam de cor (muitas cores), não branco liso, pois a cena é de 3018 ou antes sem justificativa clara; a ficha exige cor de muitas cores em 3018 e veste branca antes da traição

**Induz ao proibido / contradiz o livro:**
- Só Saruman de branco à cabeceira, sem os demais membros: a ficha do conselho exige elfos nobres e Gandalf
- Vestes brancas lisas: o livro descreve vestes que cintilam em muitas cores em 3018; a cena do conselho do narrador (N087) é anterior à traição, então o branco é coerente, mas o prompt deve deixar claro que é a fase de Curunír, sem cabelo negro na chegada
- Rosto de perfil distante é aceitável, mas a mão levantada e a cabeceira sem companhia contradizem a composição do conselho

Prompt original:
```
Saruman the White, a tall old wizard in white robes with long white hair and beard, seen from behind or in far profile, face not visible, seated at the head of a long council table, raising one hand to silence the others, seen in far profile; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Council of the Wise, the White Council, in a noble hall of pale stone with tall arched windows. At the head of a long table sits Saruman the White, an old wizard in white robes with long white hair and beard, seen from behind in far profile, face not visible, raising one hand to silence the others. Around the table, small distant figures: tall Elven lords with long fair hair, Elrond and Galadriel among them, and Círdan, and Gandalf in grey robes with a blue hat and a staff. No close-up of any face. Romantic 19th-century oil painting, soft candlelight and cold window light, muted tones. No text, no letters, no frame, no blood, no film or actor likeness.
```

## Cena I095 · corrigir (4/10)

Saruman como velho de vestes brancas, visto de costas e sem rosto, está de acordo com a ficha na fase do Conselho Branco. O problema é o cenário: o pântano de íris junto ao rio não é o lugar onde a narração situa Sauron, que deveria ser a colina escura de Dol Guldur no sul de Mirkwood, conforme a ficha; a relação entre o lugar e a narração é uma inferência minha, pois a narração não nomeia o lugar.

**Falta do obrigatório:**
- O cenário do prompt (pântano de íris amarelas junto a um grande rio, ao entardecer) não corresponde ao lugar que a narração indica: a narração fala de Sauron ficando 'lá', onde Saruman queria que ele permanecesse, e a ficha de Dol Guldur pede colina escura, no sul da floresta sombria, com fortaleza e covas. Sauron não aparece como presença (na Terceira Era só como sombra ou Olho), e a presença dele não é descrita no prompt.
- O anel não precisa ser visível, mas, se aparecer, deve ser anel de ouro liso, sem pedra, sem gravação fora do fogo.

**Induz ao proibido / contradiz o livro:**
- Cenário de pântano com íris e rio grande: contradiz a narração, que situa Sauron em um lugar que Saruman quer manter sob vigia (Dol Guldur, na ficha), e a ficha de Dol Guldur proíbe ambientes claros e élficos.
- Saruman com cabelo e barba brancos e vestes brancas está correto para a época de Dol Guldur (antes da traição de 3018), mas a ficha veta cenas anteriores à traição com vestes de muitas cores, o que não se aplica aqui.

Prompt original:
```
A wide marshland of tall reeds and yellow irises beside a great river at dusk, a few cloaked watchers searching among the pools, and far away on a low rise Saruman the White, a tall old wizard in white robes with long white hair and beard, seen from behind or in far profile, face not visible, watching; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A dark, bare rocky hill rising at dusk from the southern edge of a gloomy forest of black-trunked, gnarled trees hung with ivy and lichen and dark fir, a low black cloud over the hill, a shadowy stone fortress with pits and dark passages on its slopes, the last grey light fading; in the foreground on a low rise a tall old wizard in long flowing white robes with long white hair and beard, seen from behind in profile, face not visible, standing motionless and watching the hill; over the hill a faint living darkness like a shadow, no face and no figure; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I096 · corrigir (3/10)

Acerta ao mostrar Dol Guldur como fortaleza escura numa colina nua, que é a imagem de Amon Lanc, e ao evitar rostos e texto. Falta a floresta escura de Mirkwood com teias ao redor e a figura do Conselho Branco que a narração nomeia; a presença de Sauron deve ser só sombra, sem figura.

**Falta do obrigatório:**
- Dol Guldur como colina escura no sul da floresta sombria, com fortaleza e covas/subterrâneos (o prompt mostra uma colina nua sem árvores, sem indicar a floresta escura de Mirkwood com teias de forma clara; a colina nua só é aceitável como Amon Lanc)
- Sauron como presença apenas: sombra ou escuridão viva ou Olho vermelho, sem figura; o prompt descreve a escuridão fugindo como fumaça, o que é aceitável, mas precisa deixar claro que é sombra e não figura
- Conselho Branco não aparece visualmente: a narração diz que os Sábios desdobram seu poder, mas o prompt mostra apenas uma explosão de luz; se a cena for sobre o Conselho, deve mostrar figuras pequenas de elfos nobres, Gandalf de cinza e Saruman de branco à cabeceira, de costas ou de longe

**Induz ao proibido / contradiz o livro:**
- A narração diz que Saruman aceitou e a cena não mostra a relação com o Conselho; o prompt pode ser lido como uma luz de poder genérica, sem a identidade dos Sábios
- Sauron pode ser lido como figura se a fortaleza for apresentada como sua morada sem sombra; deve ficar claro que é só presença

Prompt original:
```
A great burst of white light breaking over Dol Guldur, a dark grim fortress of black stone on a bare treeless hill rising out of a dense, dark, cobwebbed forest, the darkness and shadows fleeing from the hill like smoke, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A great burst of white light breaking over Dol Guldur, a dark fortress of black stone on a bare hill rising from the southern part of a vast, dark, cobwebbed forest of Mirkwood, the hill's crown scorched and treeless, cave-mouths and low dark pits at its base; the shadows of the Necromancer fleeing from the hill like smoke, a living darkness, no visible figure; in the distance, tiny dim figures on a far slope, the tall elves and a grey-cloaked wizard and a white-robed wizard seated at a table, seen from far away and in silhouette; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I097 · corrigir (7/10)

A cena acerta o Olho de chama vermelha como presença sem corpo e evita rosto, conforme a ficha de Sauron, e não mostra a torre fina do filme. Falta a 'coroa de ferro' e os pináculos cruéis da torre mais alta, obrigatórios na ficha de Barad-dûr, e a menção a Gandalf na narração não exige figura dele na imagem, então não deve aparecer.

**Falta do obrigatório:**
- Barad-dûr: pináculos cruéis e 'coroa de ferro' na torre mais alta (o prompt diz apenas 'many battlements'; falta a coroa de ferro como elemento visível)

**Induz ao proibido / contradiz o livro:**
- O prompt diz 'not a thin spiky film tower', o que é correto, mas a cena nomeia Gandalf na narração sem mostrá-lo; a imagem não deve sugerir figura de Gandalf nem Sauron em forma corpórea
- Sauron como 'lidless eye' de fogo vermelho é aceitável pela ficha (Olho de chama vermelha acima da torre), mas o prompt deve evitar que o Olho pareça pousado sobre a torre entre chifres; posicioná-lo entre nuvens acima da torre
- A narração diz que Sauron 'mudou de endereço' após Gandalf obter a força (Narya, nos Portos), e a cena mostra Barad-dûr já reconstruída; coerente com a Terceira Era, pois Sauron se declara em 2951, mas 'scaffolds' e 'being rebuilt' são detalhe livre não garantido pelo livro e devem ser suavizados

Prompt original:
```
Barad-dûr, an immense black iron-and-stone fortress tower with many battlements on a spur of dark mountains, under ash-grey skies (not a thin spiky film tower) being rebuilt, scaffolds of iron and fires all around; a great lidless eye of red fire seen only as a distant glowing presence in dark clouds above a black tower, no body, no figure; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Barad-dûr, the immense black iron fortress-tower of Sauron on a spur of dark mountains in Mordor, rising black and blacker than the shadowed plain, with many towers and battlements, cruel jagged pinnacles, and an iron crown on the topmost tower; ash-grey clouded sky, faint smoke, distant fires at its base; above the tower, in dark clouds, a great lidless eye of red flame seen only as a glowing presence, with no body and no horns; no figure, no person, no close-up of any face; romantic 19th-century oil painting, dramatic low light, muted palette of black, iron grey and red; no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I098 · corrigir (7/10)

A cena está certa ao mostrar um hobbit pequeno, de costas, sem rosto, achando um anel de ouro liso no escuro, como em O Hobbit cap. 5. A ficha de hobbits pede pés descalços e peludos, e o prompt não os mostra. A narração cita anões, mas eles estão na outra estrada e não aparecem na imagem, então ficam fora da cena. O anel vem de memória do livro, pois a ficha de anneau-unique não foi fornecida nesta rodada.

**Falta do obrigatório:**
- Pés descalços e grandes, cobertos de pelo castanho encaracolado, visíveis na posição de quatro apoios (a ficha exige pés descalços e peludos como traço do hobbit)

**Sem ficha:** Gollum (túnel de Gollum sob as Montanhas Nevoentas) (fundo), Montanhas Nevoentas (fundo)

Prompt original:
```
In a pitch-dark stone tunnel deep under the mountains, a small hobbit seen from behind, on hands and knees, finds a small plain gold ring on the rocky floor, a faint glint the only light; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness. Deep inside a pitch-dark stone tunnel under the Misty Mountains, a small hobbit seen from behind, on hands and knees, bare large feet with curly brown hair on the soles and tops visible at the lower edge of the frame, brown curly hair, wearing a plain worn tunic. He finds a small plain gold ring on the rough rocky floor, its faint glint the only light. Wet grey stone walls, uneven floor littered with pebbles, a cold dark atmosphere. No close-up of any face.
```

## Cena I100 · corrigir (3/10)

O prompt acerta o estilo (sem rosto, sem texto, pintura romântica) e o hobbit pequeno, mas ignora os dois elementos centrais da narração: o Conselho Branco (Elrond, Galadriel, Círdan, Gandalf e Saruman) e Sauron, que aqui deve aparecer só como sombra ou Olho. A cena do hobbit em caverna não contradiz o texto, mas precisa de descrição visual fiel à ficha (pés descalços de pelo castanho, sem barba).

**Falta do obrigatório:**
- Conselho Branco em ação: elfos nobres (Elrond, Galadriel, Círdan), Gandalf de cinza com chapéu azul e Saruman de branco à cabeceira, em salão nobre, sem rostos em close
- Sauron representado pela presença: sombra escura ou o Olho de chama vermelha, sem forma física nem rosto
- Hobbit descrito com pés descalços e grandes, cobertos de pelo castanho encaracolado, roupa colorida de Condado, sem barba e sem rosto em close
- Caverna/túnel de pedra escura com a luz distante que a narração sugere

**Induz ao proibido / contradiz o livro:**
- O prompt só mostra um hobbit sozinho num túnel, sem o Conselho nem Sauron, então a cena não corresponde à narração (que fala de Sábios e de Sauron recuando)
- A narração sugere que o hobbit está numa caverna perdida; a ficha de hobbits pede pés descalços e grandes, que o prompt não descreve, e a silhueta genérica pode virar criança humana ou gnomo

Prompt original:
```
A tiny hobbit silhouette walking through a vast dark stone tunnel toward a faint distant light, seen from behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Two scenes in one painting, romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness, no close-up of any face. Upper half: a great council hall of pale stone with tall columns and high windows, lit by cold silver light; around a long table sit elven lords in flowing robes of pale blue and silver, figures small and seen from behind or in profile, among them a grey-cloaked wizard with a tall blue pointed hat, and at the head of the table a white-robed wizard with his back turned. Lower half, a dark shadow of smoke and ash looming across a barren plain, a faint red flame shaped like a piercing eye glowing above a distant black tower, the shadow recoiling one step. Lower corner: a tiny hobbit seen from behind, bare large feet covered in curly brown hair, colourful yellow and green clothes, walking through a vast dark stone tunnel toward a faint distant light.
```

## Cena I101 · corrigir (6/10)

Está certo: o anel de ouro liso no centro da mão, a manga de lã cinza (compatível com a capa longa cinza do Gandalf) e a luz do lar, sem rosto e sem texto, respeitam a ficha de Gandalf e o estilo do canal. Falta, porém, tornar Gandalf reconhecível: a ficha lista o chapéu azul pontudo, a barba branca e a capa cinza como obrigatórios visíveis, e a cena que nomeia Gandalf precisa mostrá-los, mesmo que nas bordas do quadro.

**Falta do obrigatório:**
- Gandalf não aparece identificável: a mão de um velho anônimo não basta, já que a narração diz que a força vem parar na mão de Gandalf. Falta algum sinal visível dele, como a capa longa cinza (com punho e dobra da manga), a aba de um chapéu alto e pontudo azul (Hobbit, cap. 1) na borda do quadro ou a ponta de uma barba branca longa, sem close de rosto.
- Anel: a ficha pede ouro liso, sem pedra e sem gravação visível. O prompt diz 'small plain gold ring', o que está correto; convém reforçar 'sem pedra e sem inscrição', para o gerador não inventar um anel decorado.

**Induz ao proibido / contradiz o livro:**
- Nenhum elemento proibido explícito. Ponto de atenção: sem mostrar o chapéu azul ou a barba, a imagem pode ser lida como um velho qualquer, o que fica no limite do canônico.

Prompt original:
```
A small plain gold ring lying in an old man's open palm, a grey wool sleeve at the wrist, warm hearth light, only the hand visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, warm and dim interior of a round hobbit-hole room at night, lit by a hearth fire. In the foreground, the open palm of an old man seen from the side, resting in the firelight, holding a small plain gold ring with no stone and no engraving, the metal catching the glow. A long grey wool cloak sleeve falls to the wrist. At the edge of the frame, the brim of a tall pointed blue hat and the end of a long white beard are just visible, the face kept out of frame. Deep shadows, soft golden light. No close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness.
```

## Cena I102 · corrigir (6/10)

Acerto: a toca com painéis de madeira, janela redonda, venezianas fechadas e luz matinal fina segue a ficha de Bag End e o cenário da manhã em The Fellowship of the Ring I.2. Falta: a porta redonda verde com maçaneta de latão, as cortinas puxadas e a presença visível de Gandalf (chapéu azul, capa cinza, barba branca, de costas) e de Frodo, todos nomeados na narração; a ficha de Gandalf proíbe o chapéu cinza.

**Falta do obrigatório:**
- Porta redonda verde com maçaneta de latão no centro (obrigatório da toca de Bag End, se a porta aparecer na cena)
- Cortinas puxadas além das venezianas fechadas por fora, para a sala ficar escura como no livro
- Gandalf de costas ou em silhueta, com chapéu azul alto e pontudo, capa cinza e barba branca (a narração o nomeia como quem fecha as janelas)
- Hobbit pequeno de costas ou de perfil, sem barba, pés descalços (Frodo, a quem o Anel é oferecido)

**Induz ao proibido / contradiz o livro:**
- O prompt mostra só a sala vazia, sem Gandalf nem Frodo, embora a narração diga que Gandalf fecha as janelas e Frodo oferece o Anel: a cena fica desconectada do texto
- Sem o Anel visível, a cena perde a ligação com o objeto central da narração (o Anel é liso, de ouro, sem pedra); não há risco de filme, só falta de fidelidade

Prompt original:
```
A cosy hobbit study inside a hill, panelled wood, a round window with its shutters closed, thin lines of morning sunlight through the cracks, an armchair, a pipe on a table; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A cosy hobbit study inside a round hill dwelling (Bag End, the Shire), walls of warm panelled wood, a round porthole-like window with its wooden shutters closed from outside and heavy curtains drawn, the room dim and quiet, thin lines of pale morning sunlight slipping through the cracks of the shutters onto the floor, a round green door with a shiny yellow brass knob in its centre, an old armchair and a small table with a clay pipe; in the middle distance, seen from behind and in soft silhouette, an old wizard in a tall pointed blue hat and a long grey cloak, white beard hidden, standing by the window, and a small hobbit with bare feet and curly brown hair beside him, both turned away from the viewer; a small plain gold ring lying on the table; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I103 · corrigir (8/10)

Acerta no figurino de Gandalf (chapéu azul alto e pontudo, capa cinza, cachecol prateado, barba branca, botas pretas enormes), no hobbit descalço de pés peludos e no anel de ouro liso sem marcas, com cena diurna e sala escurecida pelas venezianas. Falta descrever a toca como Tolkien a descreve (paredes de madeira e janela redonda), o que o prompt não mostra.

**Falta do obrigatório:**
- paredes de madeira (panelled) e janela redonda de toca de hobbit, pela ficha de bag-end

Prompt original:
```
By day in a hobbit study darkened by closed shutters and drawn curtains, Frodo, a small hobbit about three and a half feet tall with curly brown hair and bare hairy feet, plain waistcoat and breeches, seen from behind, holds out a small plain gold ring on his open palm toward Gandalf the Grey, an old man with a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard and immense black boots, leaning on a wooden staff, seen small and from behind, face not visible seated in an armchair; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
By day in a hobbit study with panelled wooden walls and a round window whose wooden shutters are closed from outside and heavy curtains are drawn, so the room is dim and only a thin line of daylight shows at the edges, Frodo, a small hobbit about three and a half feet tall with curly brown hair and bare hairy feet, plain waistcoat and breeches, seen from behind, holds out a small plain gold ring with no markings on his open palm toward Gandalf the Grey, an old man with a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard and immense black boots, leaning on a wooden staff, seen small and from behind, face not visible, seated in an armchair; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
