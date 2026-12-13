# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.011 · 12/12/2026 21:44 · `tools/lore_check.py prompts`
- Resultado: passa 1 · corrigir 8 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Mirkwood, Montanhas Sombrias, Montanhas Sombrias (Misty Mountains), Scadufax (cavalo cinzento de Gandalf)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I085 | 7 | corrigir | cirdan, elfes, gandalf, istari, mithlond | Narração: 'Quand les mages débarquent' (plural) sugere que os magos chegam juntos, o que contradiz a ficha istari (chegadas separadas, Saruman primeiro, Gandalf por último). O prompt mostra só Gandalf, o que está certo, mas a narração precisa ser ajustada.; Prompt: 'on his arrival' sem deixar claro que Gandalf chega sozinho; o leitor pode imaginar o grupo desembarcando junto. |
| I087 | 5 | corrigir |  | Sem identificação de quem são as mãos: o prompt não nomeia a cena, então o gerador não tem como saber a que personagem ou episódio se refere; Objeto escondido não identificado (o prompt sugere um anel sem dizê-lo); Mãos 'velha e mais velha' em mangas cinzentas sem contexto podem evocar Gandalf ou Bilbo de forma genérica sem fidelidade ao livro; o objeto oculto com luz quente sugere o Anel Único sem que o índice o confirme para esta cena |
| I095 | 6 | corrigir | anduin, champs-aux-iris, mirkwood, saroumane | Mirkwood a leste descrita como floresta escura de troncos enormes e retorcidos, hera e folhas escuras (a cena só diz 'dark dense forest', que pode ficar genérico; a ficha pede escuridão quase total sob a copa); Saruman sem indicação de cor de vestes de muitas cores nem de cabelo com mechas negras, o que é opcional mas a cena fixou 'all white' sem justificativa temporal; Montanhas Sombrias a oeste descritas como 'distant dim mountains' sem o contraste de picos agudos; Saruman descrito como 'old wizard in white robes' e 'long white hair and beard' de forma pura, o que repete o figurino da linha do filme; o livro dá vestes que mudam de cor (3018) e cabelo com mechas negras; O prompt diz 'a few cloaked watchers' sem deixar claro que são agentes, o que não induz proibido mas ambiguiza o enredo (Saruman vigia por agentes, não pessoalmente); Saruman no alto de um morro acima do pântano: a ficha pede que ele busque por agentes e, se aparecer, de longe; a cena está aceitável nesse ponto |
| I097 | 7 | corrigir | barad-dur, gandalf, sauron | Gandalf não aparece na imagem e a narração o cita; isso é aceitável como contexto, mas o prompt não o representa, o que não é obrigatório; Prompt descreve Barad-dûr com 'iron scaffolds' e fogueiras, o que é livre, mas o Olho de 'red fire' com 'lidless' está correto; porém a cena é de Sauron sem forma, o que está de acordo com a ficha |
| I102 | 5 | corrigir | bag-end, gandalf, hobbits | Porta redonda verde com maçaneta de latão no centro, visível no tubo do corredor (a cena mostra o corredor ao fundo, então deve aparecer); Cena do Anel em dia com venezianas fechadas por fora e cortinas puxadas, sala escura, com a luz do dia só nas frestas (descrito, mas falta reforçar que é de dia e que os postigos estão fechados por fora); Gandalf com chapéu azul alto e pontudo, capa cinza longa, cachecol prateado e botas pretas (o prompt diz chapéu azul, ok, mas falta barba branca longa e botas); Hobbit com pés descalços grandes e cabelo castanho encaracolado (descrito, ok); Narração diz 'un matin', mas o prompt diz 'by morning' sem problema; porém o prompt mostra Gandalf 'closing the shutters' e o hobbit em pé, sem contradição; já a descrição de 'cosy hobbit study inside a hill' e 'round window' é aceitável; Não há proibido explícito, mas 'leaning on a staff' sem descrever o cajado como reto e simples deixa margem ao cajado retorcido de filme; Cena mostra os dois de costas, o que está correto; cuidado com 'old wizard' sem nome de Gandalf que pode virar figura genérica |
| I109 | 6 | corrigir | bag-end, hobbits | Porta redonda verde com maçaneta de latão no centro, descrita como da toca de Bag End (a ficha exige maçaneta de latão brilhante no meio); Hobbits descritos com pés grandes e peludos, sem sapatos, e sem barba (já presente no prompt, manter); A cor da maçaneta no prompt é latão 'shiny brass' (correto), mas a porta está numa colina gramada sem a fachada de toca: a ficha descreve porta redonda 'like a porthole' em toca de hobbit, e isso pode ser mantido |
| I111 | 9 | passa | istari, orthanc, saroumane, sauron | — |
| I116 | 6 | corrigir | anduin, dol-guldur, mirkwood, saroumane | Dol Guldur deve aparecer como colina escura no sul da floresta, com fortaleza e covas/subterrâneos, sob nuvem negra; o prompt diz apenas 'dark hill crowned with a grim fortress' e 'dense dark fir trees', o que está próximo, mas falta a menção às covas e à sombra de medo; Mirkwood: trilha estreita de terra escura e teias grossas entre árvores sem bloquear a trilha; o prompt cita trilha, mas não as teias; Anduin largo e vale aberto estão bem descritos; A narração diz que Saruman procurava o Anel ali, mas o prompt não mostra nenhuma figura; isso está correto e não induz erro, porém o nome 'Great River Anduin' e a localização do Mirkwood à leste estão coerentes com a ficha; O prompt coloca a floresta de Mirkwood na margem leste e a colina de Dol Guldur 'far to the south-east on the forest edge'; a ficha diz que Dol Guldur fica na floresta a leste do Anduin, no sul de Mirkwood, então a posição deve ser 'deep inside the southern forest', não 'on the forest edge'; Montanhas Sombrias (Misty Mountains) aparecem como 'sharp grey peaks' sob céu escuro; é coerente com o livro, mas o prompt precisa dizer que estão a oeste e ao longe |
| I123 | 6 | corrigir | cirdan, gandalf, hobbits, mithlond | Círdan com barba longa visível (o prompt diz 'long grey beard', ok) e olhos brilhantes; cena da partida exige Círdan conduzindo, já presente; Gandalf deve estar de pé ao lado do cavalo, não montado (o prompt diz 'beside a great grey horse', ok, mas o enquadramento pede Narya visível na mão, ausente); Gandalf de branco com cajado: correto, mas o cabelo descrito como 'snow-white' e a veste 'gleaming white' estão corretos; Frodo com pés descalços e pelo encaracolado: presente; 'the Grey Havens: a grey stone quay at the head of a long narrow firth enclosed by grey hills' combinado com 'pale grey-silver light' é coerente, mas 'grey hills' e 'grey ships' sem navio branco em destaque exigem reforço; 'Frodo ... walks toward him' cria uma figura de Frodo de frente para Gandalf, o que o texto não mostra; o livro descreve Frodo se aproximando de Gandalf na partida, mas a imagem não deve cravar detalhe de filme; 'a white ship at the quay' está correto; faltou o 'grey ships' como frota ao fundo, sem prejuízo; Cena de partida deve mostrar o cais no crepúsculo de outono: o prompt já traz 'twilight of autumn', ok |

## Cena I085 · corrigir (7/10)

Está certo: Círdan de costas ou em perfil, sem close de rosto, com barba longa e aparência velha (ficha cirdan); Gandalf cinzento com cajado, chapéu azul alto e pontudo e capa cinza (ficha gandalf); cenário de cais cinzento num firth estreito entre colinas cinzentas (ficha mithlond). Está errado na narração, que diz 'quand les mages débarquent' (plural), contrariando as chegadas separadas da ficha istari; o prompt deve deixar claro que só Gandalf desembarca nesta cena.

**Induz ao proibido / contradiz o livro:**
- Narração: 'Quand les mages débarquent' (plural) sugere que os magos chegam juntos, o que contradiz a ficha istari (chegadas separadas, Saruman primeiro, Gandalf por último). O prompt mostra só Gandalf, o que está certo, mas a narração precisa ser ajustada.
- Prompt: 'on his arrival' sem deixar claro que Gandalf chega sozinho; o leitor pode imaginar o grupo desembarcando junto.

Prompt original:
```
Círdan the Shipwright, a very tall and very old Elf lord in grey robes with a long silver beard, seen from behind or in far profile, face not visible, standing very tall at the end of the Grey Havens: a grey stone quay at the head of a long narrow firth enclosed by grey hills, grey ships, pale grey-silver light, gazing at Gandalf on his arrival, a small aged grey-cloaked old man with a tall pointed blue hat and a staff before him, silver morning light; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Círdan the Shipwright, a very tall and very old Elf lord in grey robes with a long silver-grey beard, seen from behind or in far profile, face not visible, standing at the head of a grey stone quay at the Grey Havens (Mithlond), a long narrow firth enclosed by grey hills, grey elven ships moored along the quay, pale grey-silver morning light, gazing toward a single figure arriving alone: a small aged old man in a long grey cloak with a tall pointed blue hat and a staff, walking up the quay from a small grey boat, seen in the distance, no other arrivals; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I087 · corrigir (5/10)

O prompt evita rostos, texto e elementos de filme, o que está certo. Porém a cena é vaga: não há entidade identificada e o 'pequeno objeto escondido' com luz dourada pode levar a leitura de anel, que só vale se o texto da cena o disser; falta ligar a cena a um momento canônico concreto.

**Falta do obrigatório:**
- Sem identificação de quem são as mãos: o prompt não nomeia a cena, então o gerador não tem como saber a que personagem ou episódio se refere
- Objeto escondido não identificado (o prompt sugere um anel sem dizê-lo)

**Induz ao proibido / contradiz o livro:**
- Mãos 'velha e mais velha' em mangas cinzentas sem contexto podem evocar Gandalf ou Bilbo de forma genérica sem fidelidade ao livro; o objeto oculto com luz quente sugere o Anel Único sem que o índice o confirme para esta cena

Prompt original:
```
Two hands in grey sleeves, one old and one older, meeting as one closes over a small hidden object, a faint warm light escaping between the fingers, nothing visible inside; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Two weathered hands in worn grey sleeves, one older and one far older, meeting above a small closed hand-carved wooden box resting on a rough stone ledge in a dim forest hollow; the hands close over the object and a faint warm light escapes between the fingers, nothing visible inside; soft dusk light under pale clouds, muted earth tones, deep green shadows; romantic 19th-century oil painting, visible brushwork, no close-up of any face, figures seen only from behind or in profile, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I095 · corrigir (6/10)

Acertos: rio muito largo (Anduin), pântano de juncos e íris amarelas (Campos de Lis), floresta escura a leste e Saruman de costas, sem close de rosto, como pede a ficha. Erros: a cena não especifica a floresta de Mirkwood como o livro descreve (troncos enormes, hera, folhas escuras) e fixa Saruman todo de branco sem a nuance de 3018 (vestes de muitas cores) nem justificativa temporal; a narração 'à procura do Anel' é coerente com o Silmarillion, que diz que ele pôs vigias, então o prompt deve mostrar vigias e não ele cavando. Mirkwood e Montanhas Sombrias são fundo e vão em sem_ficha sem bloquear.

**Falta do obrigatório:**
- Mirkwood a leste descrita como floresta escura de troncos enormes e retorcidos, hera e folhas escuras (a cena só diz 'dark dense forest', que pode ficar genérico; a ficha pede escuridão quase total sob a copa)
- Saruman sem indicação de cor de vestes de muitas cores nem de cabelo com mechas negras, o que é opcional mas a cena fixou 'all white' sem justificativa temporal
- Montanhas Sombrias a oeste descritas como 'distant dim mountains' sem o contraste de picos agudos

**Induz ao proibido / contradiz o livro:**
- Saruman descrito como 'old wizard in white robes' e 'long white hair and beard' de forma pura, o que repete o figurino da linha do filme; o livro dá vestes que mudam de cor (3018) e cabelo com mechas negras
- O prompt diz 'a few cloaked watchers' sem deixar claro que são agentes, o que não induz proibido mas ambiguiza o enredo (Saruman vigia por agentes, não pessoalmente)
- Saruman no alto de um morro acima do pântano: a ficha pede que ele busque por agentes e, se aparecer, de longe; a cena está aceitável nesse ponto

**Sem ficha:** Montanhas Sombrias (fundo), Mirkwood (fundo)

Prompt original:
```
A wide marshland of tall reeds and clumps of yellow irises on the eastern bank of a very broad river, the Anduin, at dusk, its far western shore lost in distant dim mountains; a few cloaked watchers in dark hooded cloaks searching among the shallow pools and reed channels; behind the marsh to the east, a dark dense forest of huge gnarled trunks, twisted branches, ivy and lichen hanging down, leaves dark and long, almost no light under the canopy; on a low rise above the marsh, seen from behind or in far profile with the face not visible, Saruman the White, a tall old wizard in white robes, long white hair and beard with a few black strands, standing still and watching; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A wide marshland of tall reeds and clumps of yellow irises on the eastern bank of a very broad river, the Anduin, at dusk, its far western shore lost in distant dim mountains with sharp peaks; a few cloaked watchers in dark hooded cloaks, seen from afar, searching among the shallow pools and reed channels as agents, not digging; behind the marsh to the east, a dark dense forest of huge gnarled trunks, twisted branches, ivy and lichen hanging down, dark long leaves, almost no light under the canopy; on a low rise above the marsh, seen from behind or in far profile with the face not visible, Saruman, a tall old man in long cloak of shifting colours that is hard to define, long hair and beard white with a few black strands, standing still and watching from a distance; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I097 · corrigir (7/10)

Barad-dûr está bem descrita, com a torre negra, os pináculos cruéis e a coroa de ferro, seguindo The Return of the King VI.3. O Olho de chama vermelha sem chifres e sem corpo respeita a ficha de Sauron, mas o prompt diz 'being raised again', o que é fiel à Terceira Era. Falta apenas nenhuma imagem de Gandalf, o que não é obrigatório para a cena.

**Falta do obrigatório:**
- Gandalf não aparece na imagem e a narração o cita; isso é aceitável como contexto, mas o prompt não o representa, o que não é obrigatório

**Induz ao proibido / contradiz o livro:**
- Prompt descreve Barad-dûr com 'iron scaffolds' e fogueiras, o que é livre, mas o Olho de 'red fire' com 'lidless' está correto; porém a cena é de Sauron sem forma, o que está de acordo com a ficha

Prompt original:
```
Barad-dûr, an immense black fortress of many towers and battlements on a spur of dark mountains, its topmost tower crowned with cruel pinnacles like an iron crown, rising blacker than the shadows around it under ash-grey skies, being raised again, with iron scaffolds and smoke rising from fires all around the walls; far above the fortress, in dark clouds, a great lidless eye of red fire glows as a distant presence, no horns, no body, no figure; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Barad-dûr, an immense black fortress of many towers and battlements on a spur of dark mountains, its topmost tower crowned with cruel pinnacles like an iron crown, rising blacker and darker than the vast shadows around it under ash-grey skies, being raised again, with iron scaffolds and smoke rising from fires all around the walls; far above the fortress, in dark clouds, a great lidless eye of red fire glows as a distant presence, no horns, no body, no figure; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I102 · corrigir (5/10)

O cenário está fiel à ficha bag-end (porta verde com maçaneta amarela, cortinas e postigos fechados, dia) e a figura de Gandalf segue o figurino de chapéu azul, capa cinza e cachecol prateado da ficha gandalf. Faltam barba branca longa, botas pretas enormes e a indicação de que é Gandalf cinzento, e o cajado deve ser simples para não virar cajado de filme; o hobbit está de pés descalços e cabelo encaracolado, conforme a ficha.

**Falta do obrigatório:**
- Porta redonda verde com maçaneta de latão no centro, visível no tubo do corredor (a cena mostra o corredor ao fundo, então deve aparecer)
- Cena do Anel em dia com venezianas fechadas por fora e cortinas puxadas, sala escura, com a luz do dia só nas frestas (descrito, mas falta reforçar que é de dia e que os postigos estão fechados por fora)
- Gandalf com chapéu azul alto e pontudo, capa cinza longa, cachecol prateado e botas pretas (o prompt diz chapéu azul, ok, mas falta barba branca longa e botas)
- Hobbit com pés descalços grandes e cabelo castanho encaracolado (descrito, ok)

**Induz ao proibido / contradiz o livro:**
- Narração diz 'un matin', mas o prompt diz 'by morning' sem problema; porém o prompt mostra Gandalf 'closing the shutters' e o hobbit em pé, sem contradição; já a descrição de 'cosy hobbit study inside a hill' e 'round window' é aceitável
- Não há proibido explícito, mas 'leaning on a staff' sem descrever o cajado como reto e simples deixa margem ao cajado retorcido de filme
- Cena mostra os dois de costas, o que está correto; cuidado com 'old wizard' sem nome de Gandalf que pode virar figura genérica

Prompt original:
```
A cosy hobbit study inside a hill by morning: panelled wooden walls of warm honey-coloured wood, a round window with its wooden shutters closed from outside and heavy cream curtains drawn, the room dark and silent, only the faintest thread of daylight at the edges of the shutters, an armchair, a pipe and a small round table; at the far end of the room a tube-shaped hall with a perfectly round green door with a shiny yellow brass knob in the exact middle; in the middle distance, seen from behind, an old wizard in a tall pointed blue hat, a long grey cloak and a silver scarf, leaning on a staff while he closes the shutters, and beside him a small hobbit with bare feet and curly brown hair; no close-up of any face; romantic 19th-century oil painting, dramatic chiaroscuro, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A cosy hobbit study inside a hill by morning, the room dark and silent: panelled walls of warm honey-coloured wood, a round window whose wooden shutters are closed from the outside and heavy cream curtains drawn, only thin threads of daylight at the edges of the shutters, an armchair, a clay pipe and a small round table; at the far end a tube-shaped hall like a tunnel with a perfectly round green door with a shiny yellow brass knob in the exact middle; in the middle distance, seen from behind, an old grey-clad wizard with a long white beard, a tall pointed blue hat, a long grey cloak, a silver scarf and huge black boots, leaning on a plain straight wooden staff as he closes the shutters, and beside him a small hobbit with bare feet and curly brown hair; no close-up of any face; romantic 19th-century oil painting, dramatic chiaroscuro, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I109 · corrigir (6/10)

Acerta o que a ficha exige: hobbits pequenos, descalços, de pés peludos, sem barba, de costas, e a porta redonda verde com maçaneta de latão no centro. Porém a narração (N104, sobre paciência e o fardo de Frodo) não exige a porta; a cena fala de viagem, então a toca fica como fundo e o prompt deve deixar claro que a porta pertence a Bag End, na colina do Condado, sem sugerir fachada de casa humana.

**Falta do obrigatório:**
- Porta redonda verde com maçaneta de latão no centro, descrita como da toca de Bag End (a ficha exige maçaneta de latão brilhante no meio)
- Hobbits descritos com pés grandes e peludos, sem sapatos, e sem barba (já presente no prompt, manter)

**Induz ao proibido / contradiz o livro:**
- A cor da maçaneta no prompt é latão 'shiny brass' (correto), mas a porta está numa colina gramada sem a fachada de toca: a ficha descreve porta redonda 'like a porthole' em toca de hobbit, e isso pode ser mantido

Prompt original:
```
Romantic 19th-century oil painting of two small hobbits, about three feet tall, seen from behind in three-quarter view, walking together down a green lane in the Shire, Frodo in front with a heavy brown pack on his back, Sam beside him with a small bundle, both with large bare feet covered in curly brown hair and no shoes, no beards, faces turned away and not visible. Behind them, set into a grassy round hill, a perfectly round green door with a shiny brass knob in the exact middle. Soft autumn light, golden and muted, hedgerows and rolling green fields, no close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness.
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, seen from behind in three-quarter view, two small hobbits about three feet tall walking together down a green lane in the Shire. Frodo in front with a heavy brown pack on his back, Sam beside him carrying a small bundle, both with large bare feet covered in curly brown hair and no shoes, no beards, faces turned away and not visible. Behind them, set into a grassy round hill, a perfectly round green door with a shiny brass knob in the exact middle, the door of a hobbit hole (Bag End), no brick house, no tall castle roofs. Soft autumn light, golden and muted, hedgerows and rolling green fields. No close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness.
```

## Cena I111 · passa (9/10)

A torre segue a ficha orthanc: quatro pilares fundidos, topo em chifres, plataforma estreita, 27 degraus e porta a leste, janelas como olhos, no centro de uma planície. O velho de costas e pequeno, sem rosto, respeita a regra de não mostrar face. Ponto de atenção: a ficha saroumane pede vestes que cintilam e mudam de cor, não branco liso; o prompt diz 'white robes that shimmer', o que é aceitável, mas vale reforçar a mudança de cores se a cena for posterior a 3018. A narração (Sauron, Conselho de 2851) não precisa aparecer na imagem.

## Cena I116 · corrigir (6/10)

A cena está fiel ao canal: rio largo e vale aberto no Anduin, Mirkwood escura a leste, Montanhas Sombrias ao longe a oeste e Dol Guldur como colina escura com fortaleza sob nuvem negra, sem figuras nem rostos. Corrigir: deslocar Dol Guldur para dentro do sul da floresta (não na borda), mencionar as covas/subterrâneos e as teias sem bloquear a trilha. Saruman não aparece, o que é correto, pois a narração só o nomeia.

**Falta do obrigatório:**
- Dol Guldur deve aparecer como colina escura no sul da floresta, com fortaleza e covas/subterrâneos, sob nuvem negra; o prompt diz apenas 'dark hill crowned with a grim fortress' e 'dense dark fir trees', o que está próximo, mas falta a menção às covas e à sombra de medo
- Mirkwood: trilha estreita de terra escura e teias grossas entre árvores sem bloquear a trilha; o prompt cita trilha, mas não as teias
- Anduin largo e vale aberto estão bem descritos

**Induz ao proibido / contradiz o livro:**
- A narração diz que Saruman procurava o Anel ali, mas o prompt não mostra nenhuma figura; isso está correto e não induz erro, porém o nome 'Great River Anduin' e a localização do Mirkwood à leste estão coerentes com a ficha
- O prompt coloca a floresta de Mirkwood na margem leste e a colina de Dol Guldur 'far to the south-east on the forest edge'; a ficha diz que Dol Guldur fica na floresta a leste do Anduin, no sul de Mirkwood, então a posição deve ser 'deep inside the southern forest', não 'on the forest edge'
- Montanhas Sombrias (Misty Mountains) aparecem como 'sharp grey peaks' sob céu escuro; é coerente com o livro, mas o prompt precisa dizer que estão a oeste e ao longe

**Sem ficha:** Montanhas Sombrias (Misty Mountains) (fundo)

Prompt original:
```
Wide open valley with the Great River Anduin flowing broad and slow from north to south, its water very wide between low banks, reed beds and small islands along the shore, mist rising from the water at dusk, pale fading light on the surface; on the far eastern bank a dense, dark forest of Mirkwood, gnarled and twisted trunks, ivy and lichen hanging from them, black leaves, deep gloom and dark green shadow under the canopy, a narrow path of dark earth at its edge; on the western horizon, far away, the sharp grey peaks of the Misty Mountains under a darkening sky; far to the south-east on the forest edge the dark hill of Dol Guldur crowned with a grim fortress under a black cloud, among dense dark fir trees, no figures, no close-up of any face; romantic 19th-century oil painting, dramatic soft light, Ken Burns ready composition, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Wide open valley with the Great River Anduin flowing very broad and slow from north to south, its water wide between low banks, reed beds and small islands along the shore, mist rising from the water at dusk, pale fading light on the surface; on the far eastern bank a vast dark forest of Mirkwood, gnarled and twisted trunks, ivy and lichen hanging from them, long dark leaves, deep gloom and dark green shadow under the canopy, a narrow path of dark earth winding into the trees, thick dark cobwebs stretched between trunks but not across the path; deep inside the southern forest, far to the south-east, the dark stony hill of Dol Guldur rising bare above the dark fir trees, crowned with a grim fortress and pits cut into its slopes, under a black cloud; on the western horizon, far away, the sharp grey peaks of the Misty Mountains under a darkening sky; no figures, no close-up of any face; romantic 19th-century oil painting, dramatic soft light, Ken Burns ready composition, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I123 · corrigir (6/10)

Os elementos centrais (Círdan alto e barbudo, Gandalf de branco ao lado do cavalo, navio branco no cais, Havres Gris com firth e colinas cinzas, luz de crepúsculo de outono) estão corretos e fiéis às fichas. Falta mostrar Narya de pedra vermelha na mão de Gandalf, e o cavalo cinzento grande (Scadufax) pode ser descrito sem nome de cavalo de filme; Frodo de costas e pequeno está adequado.

**Falta do obrigatório:**
- Círdan com barba longa visível (o prompt diz 'long grey beard', ok) e olhos brilhantes; cena da partida exige Círdan conduzindo, já presente
- Gandalf deve estar de pé ao lado do cavalo, não montado (o prompt diz 'beside a great grey horse', ok, mas o enquadramento pede Narya visível na mão, ausente)
- Gandalf de branco com cajado: correto, mas o cabelo descrito como 'snow-white' e a veste 'gleaming white' estão corretos
- Frodo com pés descalços e pelo encaracolado: presente

**Induz ao proibido / contradiz o livro:**
- 'the Grey Havens: a grey stone quay at the head of a long narrow firth enclosed by grey hills' combinado com 'pale grey-silver light' é coerente, mas 'grey hills' e 'grey ships' sem navio branco em destaque exigem reforço
- 'Frodo ... walks toward him' cria uma figura de Frodo de frente para Gandalf, o que o texto não mostra; o livro descreve Frodo se aproximando de Gandalf na partida, mas a imagem não deve cravar detalhe de filme
- 'a white ship at the quay' está correto; faltou o 'grey ships' como frota ao fundo, sem prejuízo
- Cena de partida deve mostrar o cais no crepúsculo de outono: o prompt já traz 'twilight of autumn', ok

**Sem ficha:** Scadufax (cavalo cinzento de Gandalf) (fundo)

Prompt original:
```
the Grey Havens: a grey stone quay at the head of a long narrow firth enclosed by grey hills, grey ships, pale grey-silver light at the twilight of autumn: a white ship at the quay; Círdan, very tall with a long grey beard, leads the way; beside a great grey horse waits Gandalf the White, an old man in gleaming white robes with snow-white hair and a white cloak, holding a staff, seen small and from behind, face not visible, his hands hidden in his sleeves; Frodo, a small hobbit about three feet tall with curly brown hair and bare hairy feet, plain waistcoat and breeches, seen from behind, walks toward him; all small; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
the Grey Havens: a grey stone quay at the head of a long narrow firth enclosed by grey hills, grey ships moored along the quay, pale grey-silver light at the twilight of autumn; a white ship lies at the quay; Círdan, very tall, old, with a long grey beard and keen bright eyes, leads the way through the gate; beside a great grey horse, not mounted, stands Gandalf the White, an old man in gleaming white robes with snow-white hair and a white cloak, holding a staff in one hand and a small red-stoned ring glinting on the other, seen small and from behind, face not visible; Frodo, a small hobbit about three feet tall with curly brown hair and bare hairy feet, plain waistcoat and breeches, seen from behind, walks toward them; all small; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
