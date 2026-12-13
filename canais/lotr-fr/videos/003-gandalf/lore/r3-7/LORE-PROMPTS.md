# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.015 · 12/12/2026 21:37 · `tools/lore_check.py prompts`
- Resultado: passa 2 · corrigir 7 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Mithrandir, Montanhas Sombrias (Misty Mountains), Orthanc (torre negra), Scadufax (grande cavalo cinzento)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I100 | 7 | corrigir | bag-end, hobbits | Roupas 'muted' (cinzentas, discretas) contrariam a ficha dos hobbits, que vestiam cores vivas, sobretudo amarelo e verde.; Raízes no chão do túnel não aparecem no livro; detalhe inventado.; Luz distante em tom de saída clara: no livro Bilbo está no escuro total ao encontrar o Anel, e a luz da saída só aparece depois. Melhor um brilho fraco e incerto. |
| I102 | 7 | corrigir | bag-end, gandalf, hobbits | Sala escurecida: a ficha de Bag End pede a cena do Anel com as persianas fechadas por fora e a sala escura; o prompt mostra linhas de sol fortes, o que contradiz o 'room became dark' do livro; Gandalf fechando as persianas por fora (o livro diz que ele fecha as venezianas do lado de fora da janela e puxa as cortinas); no prompt ele aparece dentro da sala fechando-as, o que muda a ação do texto; Luz demais na sala durante o fechamento (a cena do Anel começa escura, e o sol só volta quando as persianas são reabertas); Gandalf dentro da sala fechando as persianas, quando o livro o coloca do lado de fora da janela; Porta redonda verde do corredor visível ao fundo do escritório, espaço que o livro não descreve e que pode confundir a planta da toca (a porta redonda pertence à entrada) |
| I108 | 9 | passa | gandalf, nienna, valinor | — |
| I109 | 6 | corrigir | bag-end, hobbits | Porta redonda verde com maçaneta de latão no centro, descrita como na toca de Bag End (a cena mostra a porta, mas o prompt a põe num monte, sem a identidade de toca de Bilbo/Frodo); Hobbits de altura de criança, com proporção robusta e pés descalços de pelo castanho encaracolado (presentes no prompt, mas Frodo carrega uma mochila pesada sem o contexto da cena N104); 'Romantic 19th-century oil painting' com dois hobbits vistos de costas não é proibido, mas a cena não é do Anel: a narração fala de piedade e paciência de Frodo carregando o fardo, e o prompt não traz essa carga dramática nem a sala de Gandalf, então o texto e a imagem ficam desalinhados; Porta redonda verde 'set into a grassy round hill' é o padrão de toca de hobbit do Livro, mas a ficha diz que a porta é verde com maçaneta de latão amarelo ('shiny yellow brass knob'); o prompt diz apenas 'shiny brass knob', o que está correto em termos gerais mas pode ser pintado prateado |
| I111 | 6 | corrigir | isengard, istari, orthanc, saroumane, sauron | Vestes de Saruman que mudam de cor e cintilam ("of many colours", TT II.2 e III.10), não branco liso; Planície de Isengard como tigela cercada pela muralha circular de rocha negra, com fumaça saindo de aberturas no chão (ficha isengard, 3018–3019); "white robes" lê como branco liso, que a ficha de Saruman proíbe para 3018–3019 (a cor branca é da chegada e do título, não da veste de muitas cores); "rocky ring" sem a muralha de rocha negra alta como penhascos deixa a cena ambígua e pode virar anel de pedra de outro tipo ou fortaleza de filme; O topo é descrito como lugar de observação, mas a ficha situa a fala de Saruman no balcão de ferro sobre a porta (3019); aqui a cena é anterior e livre, então não há erro, só atenção ao cenário; A narração cita a recusa de 2851 (conselho); a ficha de conselho-blanc não foi fornecida, então esse ponto não foi verificado aqui e não entra no prompt |
| I112 | 6 | corrigir | istari, saroumane, sauron | Vestes de muitas cores que mudam de tom (Saruman, 3018) ou manto de cor indefinível, em vez de branco liso; a ficha pede que o branco seja só a aparência de fundo; Cabelo e barba brancos com mechas negras perto dos lábios e orelhas (ou cabelo negro se for a chegada); Descrição visível de Saruman como homem alto e velho com porte nobre, de costas ou perfil; Presença de Sauron (Terceira Era) só como presença: Olho de chama vermelha ou sombra, sem forma; Vestes 'white robes' lisas: a ficha de Saruman pede vestes de muitas cores que cintilam; 'white robes' induz o branco liso de filme; 'Long white hair and beard' sem as mechas negras: contraria a descrição de 3019; Tema 'Sauron estudado' mostrado com anéis ('diagrams of rings') sem indicar Um Anel; permitido, mas evite que pareça o Anel do filme; Cena num 'black tower' sem identificar Orthanc: o gerador pode criar torre genérica ou a torre do filme; a ficha de Orthanc não está ligada ao prompt |
| I116 | 7 | corrigir | anduin, dol-guldur, mirkwood, saroumane | Dol Guldur: a narração nomeia a fortaleza, mas o prompt a exclui por completo. A ficha pede a colina escura no sul de Mirkwood, e o prompt deveria mostrá-la ao longe, mesmo que só como silhueta.; Dol Guldur: o prompt proíbe qualquer fortaleza visível, o que contradiz a ficha sem necessidade. Basta uma silhueta escura e sem adornos na colina, sem detalhe arquitetônico.; O prompt deixa a fortaleza de Dol Guldur de fora, embora a narração trate dela como o assunto central. Isso enfraquece a relação entre imagem e texto.; Montanhas Sombrias descritas como pico agudo e cinza ao longe: correto, sem problema de cânone. |
| I122 | 9 | passa | minas-tirith | — |
| I123 | 6 | corrigir | cirdan, gandalf, hobbits, mithlond | Círdan com barba longa e olhos brilhantes: o prompt diz 'very tall with a long grey beard', ok, mas falta 'eyes keen as stars' (não visível de costas, então aceitável); Gandalf deve estar de pé ao lado do cavalo, e o prompt diz 'beside a great grey horse waits', ok; Narya de pedra vermelha visível na mão: ausente, mas a N120 não destaca o anel, então é aceitável não mostrar; Frodo com pés descalços e grandes cobertos de pelo: descrito, ok; Gandalf descrito como 'the White' com roupa branca: a cena é de 3021, então o branco está correto; porém o prompt não menciona o cajado na mão de forma coerente com a ficha (ok) e não há chapéu azul, o que é livre na cena branca; Frodo 'small hobbit about three feet tall' e 'hairy feet' estão corretos; 'curly brown hair' ok; Cena de 'twilight of autumn' e 'pale grey-silver light' está coerente com o Silmarillion; O prompt diz 'a white ship at the quay' e 'grey hills' em volta do firth: coerente com a ficha de Mithlond (firth enclosed by hills); 'Círdan leads the way' e 'Frodo walks toward him' com Gandalf de costas: aceitável; Frodo andando 'toward him' (Gandalf) enquanto a ficha diz Círdan recebe nos portões: a cena não contradiz o texto, mas a ordem fica ambígua; Nenhum elemento de filme detectado; 'seen from behind' e 'no close-up' respeitam o estilo |

## Cena I100 · corrigir (7/10)

Acerta o hobbit pequeno, sem barba, de pés descalços e peludos, de costas e sem close de rosto, conforme a ficha de hobbits. Erra nas roupas (a ficha pede cores vivas, amarelo e verde, não tons apagados) e inventa raízes no chão. A entidade bag-end não entra na cena, pois a cena não mostra a Toca nem Hobbiton; o detector a incluiu pelo sobrenome Baggins. Como o livro não descreve a caverna, a 'rocha cinza' é livre.

**Induz ao proibido / contradiz o livro:**
- Roupas 'muted' (cinzentas, discretas) contrariam a ficha dos hobbits, que vestiam cores vivas, sobretudo amarelo e verde.
- Raízes no chão do túnel não aparecem no livro; detalhe inventado.
- Luz distante em tom de saída clara: no livro Bilbo está no escuro total ao encontrar o Anel, e a luz da saída só aparece depois. Melhor um brilho fraco e incerto.

**Sem ficha:** Montanhas Sombrias (Misty Mountains) (fundo)

Prompt original:
```
Bilbo Baggins, a small hobbit about three feet tall with curly brown hair, bare feet covered in curly brown hair, no beard, dressed in simple muted country clothes of the Shire, a small pack on his back, seen from behind as a small figure in profile silhouette; he walks alone through a vast dark tunnel of rough grey stone carved deep inside the Misty Mountains, roots and rock ledges along the damp floor, a faint distant light far ahead at the end of the passage; no close-up of any face; romantic 19th-century oil painting, dramatic chiaroscuro, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Bilbo Baggins, a small hobbit about three feet tall with curly brown hair, bare feet with thick leathery soles covered in curly brown hair, no beard, dressed in worn clothes of the Shire in faded yellow and green, a small pack on his back, seen from behind as a small figure in profile silhouette; he walks alone through a vast pitch-dark tunnel of rough grey stone carved deep inside the Misty Mountains, damp rock floor, uneven ledges, a faint dim glimmer far ahead at the end of the passage; no close-up of any face; romantic 19th-century oil painting, dramatic chiaroscuro, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I102 · corrigir (7/10)

Está certo: a toca com paredes de madeira, a porta redonda verde com maçaneta de latão, o chapéu azul alto e pontudo, a capa cinza, o cachecol prateado, o cajado, o hobbit de pés descalços e cabelo castanho encaracolado, e a figura de costas sem close de rosto. Está errado: a cena deve ser escura, com as persianas fechadas por fora e as cortinas puxadas, e Gandalf fecha as persianas do lado de fora da janela, como diz a ficha de Bag End (The Fellowship of the Ring I.2).

**Falta do obrigatório:**
- Sala escurecida: a ficha de Bag End pede a cena do Anel com as persianas fechadas por fora e a sala escura; o prompt mostra linhas de sol fortes, o que contradiz o 'room became dark' do livro
- Gandalf fechando as persianas por fora (o livro diz que ele fecha as venezianas do lado de fora da janela e puxa as cortinas); no prompt ele aparece dentro da sala fechando-as, o que muda a ação do texto

**Induz ao proibido / contradiz o livro:**
- Luz demais na sala durante o fechamento (a cena do Anel começa escura, e o sol só volta quando as persianas são reabertas)
- Gandalf dentro da sala fechando as persianas, quando o livro o coloca do lado de fora da janela
- Porta redonda verde do corredor visível ao fundo do escritório, espaço que o livro não descreve e que pode confundir a planta da toca (a porta redonda pertence à entrada)

Prompt original:
```
A cosy hobbit study inside a hill by morning: panelled wooden walls of warm honey-coloured wood, a round window with its wooden shutters closed from outside and heavy cream curtains drawn, thin lines of pale sunlight cutting through the edges of the shutters, an armchair, a pipe and a small round table; at the far end of the room a tube-shaped hall with a perfectly round green door with a shiny yellow brass knob in the exact middle; in the middle distance, seen from behind, an old wizard in a tall pointed blue hat, a long grey cloak and a silver scarf, leaning on a staff while he closes the shutters, and beside him a small hobbit with bare feet and curly brown hair; no close-up of any face; romantic 19th-century oil painting, dramatic chiaroscuro, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A cosy hobbit study inside a hill on a grey April morning, now dim and nearly dark: panelled walls of warm honey-coloured wood, a round window whose wooden shutters are closed from outside, showing only a few thin threads of pale light at their edges, and heavy cream curtains drawn across the window so the room is shadowed; an armchair, a pipe and a small round table in the gloom; in the middle distance, seen from behind, an old wizard in a tall pointed blue hat, a long grey cloak and a silver scarf, leaning on a staff as he draws the heavy curtains, and beside him a small hobbit with bare feet and curly brown hair; in the far background, through an open doorway, a faint glimpse of a tube-shaped passage; no close-up of any face; romantic 19th-century oil painting, dramatic chiaroscuro, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I108 · passa (9/10)

O prompt acerta o obrigatório da ficha de Nienna: figura feminina solitária de luto, sem rosto visível (de costas, capuz), numa casa isolada no limite oeste de Valinor, com janela voltada para fora das muralhas do mundo. Olórin aparece como figura de luz sem rosto, chapéu nem cajado, como a ficha de Gandalf permite para o período antes de Gandalf. Valinor é indicada só pela borda oeste, sem a cidade branca de tipo Minas Tirith, e não há Árvores nem Sol. A narração (Olórin indo à casa de Nienna para aprender a piedade) é coerente com o Silmarillion; a ficha de Nienna não descreve as vestes, então o cinza de luto é leitura livre aceitável.

## Cena I109 · corrigir (6/10)

Acerta ao usar porta redonda verde com maçaneta de latão no centro e hobbits pequenos, descalços, de costas e sem barba, conforme as fichas. Falha ao não alinhar a cena à narração: a N104 trata da paciência de Frodo que carrega o fardo, e a imagem mostra apenas uma caminhada no Condado sem esse peso dramático; além disso, a maçaneta deve ser de latão amarelo.

**Falta do obrigatório:**
- Porta redonda verde com maçaneta de latão no centro, descrita como na toca de Bag End (a cena mostra a porta, mas o prompt a põe num monte, sem a identidade de toca de Bilbo/Frodo)
- Hobbits de altura de criança, com proporção robusta e pés descalços de pelo castanho encaracolado (presentes no prompt, mas Frodo carrega uma mochila pesada sem o contexto da cena N104)

**Induz ao proibido / contradiz o livro:**
- 'Romantic 19th-century oil painting' com dois hobbits vistos de costas não é proibido, mas a cena não é do Anel: a narração fala de piedade e paciência de Frodo carregando o fardo, e o prompt não traz essa carga dramática nem a sala de Gandalf, então o texto e a imagem ficam desalinhados
- Porta redonda verde 'set into a grassy round hill' é o padrão de toca de hobbit do Livro, mas a ficha diz que a porta é verde com maçaneta de latão amarelo ('shiny yellow brass knob'); o prompt diz apenas 'shiny brass knob', o que está correto em termos gerais mas pode ser pintado prateado

Prompt original:
```
Romantic 19th-century oil painting of two small hobbits, about three feet tall, seen from behind in three-quarter view, walking together down a green lane in the Shire, Frodo in front with a heavy brown pack on his back, Sam beside him with a small bundle, both with large bare feet covered in curly brown hair and no shoes, no beards, faces turned away and not visible. Behind them, set into a grassy round hill, a perfectly round green door with a shiny brass knob in the exact middle. Soft autumn light, golden and muted, hedgerows and rolling green fields, no close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness.
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, two small hobbits about three feet tall, seen from behind in three-quarter view, walking slowly down a green lane in the Shire at dusk. Frodo in front, stooped slightly under a heavy brown pack strapped to his back; Sam beside him, a step behind, carrying a small bundle and keeping close to him. Both have large bare feet covered in curly brown hair, no shoes, no beards, faces turned away and not visible. Behind them, set into a grassy round hill, a perfectly round green door with a shiny yellow brass knob in the exact middle, and a round window beside it. Soft autumn light, golden and muted, hedgerows and rolling green fields, long shadows. No close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness.
```

## Cena I111 · corrigir (6/10)

Acertos: a Orthanc segue a ficha (quatro pilares fundidos, chifres no topo, plataforma entre eles, 27 degraus e porta alta no lado leste, janelas como olhinhos) e o retrato evita rosto e filme. Erros: "white robes" contradiz a ficha de Saruman, que diz que as vestes parecem brancas mas são de todas as cores e mudam ao se mover; e a planície sem a muralha de Isengard não tem a identidade do lugar. A narração cita Sauron e Istari sem mostrá-los, o que está correto.

**Falta do obrigatório:**
- Vestes de Saruman que mudam de cor e cintilam ("of many colours", TT II.2 e III.10), não branco liso
- Planície de Isengard como tigela cercada pela muralha circular de rocha negra, com fumaça saindo de aberturas no chão (ficha isengard, 3018–3019)

**Induz ao proibido / contradiz o livro:**
- "white robes" lê como branco liso, que a ficha de Saruman proíbe para 3018–3019 (a cor branca é da chegada e do título, não da veste de muitas cores)
- "rocky ring" sem a muralha de rocha negra alta como penhascos deixa a cena ambígua e pode virar anel de pedra de outro tipo ou fortaleza de filme
- O topo é descrito como lugar de observação, mas a ficha situa a fala de Saruman no balcão de ferro sobre a porta (3019); aqui a cena é anterior e livre, então não há erro, só atenção ao cenário
- A narração cita a recusa de 2851 (conselho); a ficha de conselho-blanc não foi fornecida, então esse ponto não foi verificado aqui e não entra no prompt

Prompt original:
```
Orthanc, a tall tower of gleaming black stone, its many faces sharply edged as if newly chiselled, made of four mighty piers of many-sided stone fused into one body, opening near the summit into four sharp horn-like pinnacles, with a narrow platform of polished stone between the horns, a broad flight of twenty-seven stairs climbing to a high door in the angle of two piers on the eastern side, tall deep windows like little eyes, rising from a rocky ring at the centre of a plain, at dusk; on the top platform a tall old man in a long cloak of white robes that shimmer, seen small from afar and in profile or from behind, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Orthanc, a tall tower of gleaming black stone, its many faces sharply edged as if newly chiselled, made of four mighty piers of many-sided stone welded into one body, opening near the summit into four sharp horn-like pinnacles, with a narrow platform of polished stone between the horns, a broad flight of twenty-seven stairs climbing to a high great door in the angle of two piers on the eastern side, tall deep windows like little eyes, rising at the centre of a broad shallow bowl-shaped plain encircled by a huge ring-wall of black rock like towering cliffs, smoke plumes rising from vents in the ground at dusk; on the top platform a tall old man in a long cloak whose robes are woven of many colours and shimmer and change hue as he moves, seen small from afar and in profile or from behind, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I112 · corrigir (6/10)

O texto acerta ao colocar Saruman de costas, sem rosto, e ao evitar close, mas o figurino 'white robes' contradiz a ficha de Saruman (vestes de muitas cores que mudam de tom). A narração apenas cita Sauron e Istari, então a cena não precisa mostrá-los; a torre deve ser identificada como Orthanc com a descrição do livro.

**Falta do obrigatório:**
- Vestes de muitas cores que mudam de tom (Saruman, 3018) ou manto de cor indefinível, em vez de branco liso; a ficha pede que o branco seja só a aparência de fundo
- Cabelo e barba brancos com mechas negras perto dos lábios e orelhas (ou cabelo negro se for a chegada)
- Descrição visível de Saruman como homem alto e velho com porte nobre, de costas ou perfil
- Presença de Sauron (Terceira Era) só como presença: Olho de chama vermelha ou sombra, sem forma

**Induz ao proibido / contradiz o livro:**
- Vestes 'white robes' lisas: a ficha de Saruman pede vestes de muitas cores que cintilam; 'white robes' induz o branco liso de filme
- 'Long white hair and beard' sem as mechas negras: contraria a descrição de 3019
- Tema 'Sauron estudado' mostrado com anéis ('diagrams of rings') sem indicar Um Anel; permitido, mas evite que pareça o Anel do filme
- Cena num 'black tower' sem identificar Orthanc: o gerador pode criar torre genérica ou a torre do filme; a ficha de Orthanc não está ligada ao prompt

**Sem ficha:** Orthanc (torre negra) (fundo), Mithrandir (fundo)

Prompt original:
```
Saruman the White, a tall old wizard in white robes with long white hair and beard, seen from behind or in far profile, face not visible, seen from behind in a high stone study in a black tower, full of books, scrolls and diagrams of rings by lamplight; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Saruman the Wise, an old wizard of tall, noble bearing with a long face and a high forehead, seen from behind or in far profile with the face hidden, standing in a high stone study at the top of the black tower of Orthanc, its walls of dark smooth rock, with shelves of books, scrolls and diagrams of rings by lamplight; his robes shimmer with changing colours of many hues, shifting in the light, and his long hair and beard are white with black strands near the ears; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I116 · corrigir (7/10)

Acertos: o Anduin largo e de norte a sul, a floresta escura de Mirkwood na margem leste (com troncos retorcidos, hera e líquen, como em The Hobbit, cap. 7 e 8), as Montanhas Sombrias a oeste e a ausência de Saruman e de rostos. Erro: a narração diz que Dol Guldur fica perto do Anduin, mas o prompt tira a colina e a fortaleza, que a ficha de Dol Guldur pede como colina escura no sul da floresta; a imagem precisa mostrá-la ao longe, em silhueta.

**Falta do obrigatório:**
- Dol Guldur: a narração nomeia a fortaleza, mas o prompt a exclui por completo. A ficha pede a colina escura no sul de Mirkwood, e o prompt deveria mostrá-la ao longe, mesmo que só como silhueta.
- Dol Guldur: o prompt proíbe qualquer fortaleza visível, o que contradiz a ficha sem necessidade. Basta uma silhueta escura e sem adornos na colina, sem detalhe arquitetônico.

**Induz ao proibido / contradiz o livro:**
- O prompt deixa a fortaleza de Dol Guldur de fora, embora a narração trate dela como o assunto central. Isso enfraquece a relação entre imagem e texto.
- Montanhas Sombrias descritas como pico agudo e cinza ao longe: correto, sem problema de cânone.

**Sem ficha:** Montanhas Sombrias (Misty Mountains) (fundo)

Prompt original:
```
Wide open valley with the Great River Anduin flowing broad and slow from north to south, its water very wide between low banks, reed beds and small islands along the shore, mist rising from the water at dusk, pale fading light on the surface; on the far eastern bank a dense, dark forest of Mirkwood, gnarled and twisted trunks, ivy and lichen hanging from them, black leaves, deep gloom and dark green shadow under the canopy, a narrow path of dark earth at its edge; on the western horizon, far away, the sharp grey peaks of the Misty Mountains under a darkening sky; no figures, no close-up of any face, no Saruman, no tower or fortress visible; romantic 19th-century oil painting, dramatic soft light, Ken Burns ready composition, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Wide open valley with the Great River Anduin flowing broad and slow from north to south, its water very wide between low banks, reed beds and small islands along the shore, mist rising from the water at dusk, pale fading light on the surface; on the far eastern bank a dense, dark forest of Mirkwood, gnarled and twisted trunks, ivy and lichen hanging from them, black leaves, deep gloom and dark green shadow under the canopy, a narrow path of dark earth at its edge; far to the south along the eastern shore, at the edge of the forest, a bare dark hill rising above the black trees, its crown bare of trees, a faint dark silhouette of a fortress barely visible at its summit under a low black cloud; on the western horizon, far away, the sharp grey peaks of the Misty Mountains under a darkening sky; no figures, no close-up of any face, no Saruman, no clear tower or ornate architecture; romantic 19th-century oil painting, dramatic soft light, Ken Burns ready composition, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I122 · passa (9/10)

O prompt cumpre a ficha de Minas Tirith: sete níveis de muralhas brancas encostados no Mindolluin, o esporão de rocha em forma de quilha, a torre branca no alto, o Pátio da Fonte com a fonte e a Árvore Branca morta de galhos quebrados. A cena é de alvorada e as figuras são pequenas e de costas, como pede o estilo do canal. Não há nada proibido; o trono e o Salão dos Reis não aparecem e não são exigidos nesta cena.

## Cena I123 · corrigir (6/10)

O prompt acerta a arquitetura dos Portos (firth, colinas cinzentas, navio branco no cais), o crepúsculo de outono e a descrição de Gandalf de branco ao lado do cavalo cinzento, conforme a ficha. Falta descrever com clareza que Círdan é elfo (alto, de barba longa, grisalho) e que o cavalo é grande e cinzento; Scadufax não tem ficha e aparece só como fundo. A cena passa com pequenos ajustes de clareza sobre a relação espacial.

**Falta do obrigatório:**
- Círdan com barba longa e olhos brilhantes: o prompt diz 'very tall with a long grey beard', ok, mas falta 'eyes keen as stars' (não visível de costas, então aceitável)
- Gandalf deve estar de pé ao lado do cavalo, e o prompt diz 'beside a great grey horse waits', ok
- Narya de pedra vermelha visível na mão: ausente, mas a N120 não destaca o anel, então é aceitável não mostrar
- Frodo com pés descalços e grandes cobertos de pelo: descrito, ok

**Induz ao proibido / contradiz o livro:**
- Gandalf descrito como 'the White' com roupa branca: a cena é de 3021, então o branco está correto; porém o prompt não menciona o cajado na mão de forma coerente com a ficha (ok) e não há chapéu azul, o que é livre na cena branca
- Frodo 'small hobbit about three feet tall' e 'hairy feet' estão corretos; 'curly brown hair' ok
- Cena de 'twilight of autumn' e 'pale grey-silver light' está coerente com o Silmarillion
- O prompt diz 'a white ship at the quay' e 'grey hills' em volta do firth: coerente com a ficha de Mithlond (firth enclosed by hills)
- 'Círdan leads the way' e 'Frodo walks toward him' com Gandalf de costas: aceitável
- Frodo andando 'toward him' (Gandalf) enquanto a ficha diz Círdan recebe nos portões: a cena não contradiz o texto, mas a ordem fica ambígua
- Nenhum elemento de filme detectado; 'seen from behind' e 'no close-up' respeitam o estilo

**Sem ficha:** Scadufax (grande cavalo cinzento) (fundo)

Prompt original:
```
the Grey Havens: a grey stone quay at the head of a long narrow firth enclosed by grey hills, grey ships, pale grey-silver light at the twilight of autumn: a white ship at the quay; Círdan, very tall with a long grey beard, leads the way; beside a great grey horse waits Gandalf the White, an old man in gleaming white robes with snow-white hair and a white cloak, holding a staff, seen small and from behind, face not visible, his hands hidden in his sleeves; Frodo, a small hobbit about three feet tall with curly brown hair and bare hairy feet, plain waistcoat and breeches, seen from behind, walks toward him; all small; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The Grey Havens: a grey stone quay at the head of a long narrow firth enclosed by grey hills, grey elven ships, pale grey-silver light at the twilight of autumn, cold still water reflecting the sky; a white ship moored at the quay; Círdan, a very tall elf with a long grey beard and aged grey features, seen from behind, leads the way toward the gate; beside a great grey horse stands Gandalf, an old wizard in gleaming white robes with a white cloak and snow-white hair, holding a staff, seen small and from behind, face not visible, hands hidden in his sleeves; Frodo, a small hobbit about three feet tall with curly brown hair and bare hairy feet, plain waistcoat and breeches, seen from behind, walks toward them; all figures small in the landscape; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
