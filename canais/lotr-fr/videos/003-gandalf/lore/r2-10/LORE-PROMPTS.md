# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.011 · 12/12/2026 21:34 · `tools/lore_check.py prompts`
- Resultado: passa 2 · corrigir 4 · bloqueio 0

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I124 | 6 | corrigir | gandalf, mithlond, narya | Porto élfico descrito: braço de mar longo e estreito (firth) com montanhas ao redor, na paleta cinza/prateada do livro; Luz de crepúsculo ou fim de tarde de outono, não alvorada; Gandalf de branco de pé ao lado de um grande cavalo cinzento, sem estar montado; 'Dawn' sugere alvorada, e a ficha de Mithlond fixa a partida no crepúsculo de outono; o tom de 'glowing softly' também empurra para luz de filme; 'Glowing' sugere anel que emite luz, o que a ficha de Narya proíbe; o livro fala de pedra vermelha como o fogo, não de brilho próprio; O prompt não descreve o porto, então o gerador pode pôr mar aberto ou cidade de mármore, proibidos em Mithlond |
| I126 | 9 | passa | anneau-unique, gwaihir, orodruin | — |
| I127 | 6 | corrigir | gwaihir, hobbits, orodruin | Frodo com a mão ferida (dedo perdido) visível ou sugerida; a ficha pede a mão ferida, e o prompt não a mostra; Sam firme ao lado de Frodo, mantendo contato (a cena só diz 'mãos dadas'; falta indicar quem carrega ou apoia quem); Orodruin como cenário: o prompt diz 'ash and smoke' mas não mostra o cone vulcânico, o topo envolto em fumaça nem a encosta em espiral; Águias de plumagem de águia-real (tons marrom/dourado), de tamanho gigantesco, não de pássaros comuns; 'fiery sky' (céu de fogo) não está no livro: o texto fala de céu escurecido por fumaça e cinza, com o brilho vindo de baixo; céu incandescente aproxima a cena de efeito de filme; 'tiny hobbits' pode ser lido como crianças; a ficha pede pequenos mas adultos, de proporção robusta, pés grandes e peludos descalços, sem barba; Falta o detalhe 'descalços' e pés peludos, que distinguem o hobbit de outros povos pequenos |
| I128 | 8 | passa | galadriel, gandalf | — |
| I129 | 7 | corrigir | galadriel, gandalf, hobbits | Mallorns descritos como no livro: troncos lisos cinza-prata e folhas douradas. O prompt só diz 'mallorn trees', e o gerador não sabe o que é uma mallorn.; Hobbit com traços visíveis da ficha: pequeno, pés descalços e grandes, cabelo castanho encaracolado, sem barba. Como a figura é pequena e de costas, basta mostrar pés nus e cabelo castanho.; Gesto e objeto de Frodo: a ficha descreve a oferta do Anel, mas o prompt não diz que ele segura nada. Isso não é obrigatório, mas deixa a cena ambígua. |
| I130 | 7 | corrigir | galadriel, hobbits | Galadriel muito alta, vestida toda de branco e de cabelo de ouro profundo (de costas, sem rosto visível); A cena mostra o espelho/bacia sem a Senhora; a narração e a ficha ligam a cena à recusa do Anel, mas o prompt não mostra nenhum sinal de Galadriel nem de hobbits |

## Cena I124 · corrigir (6/10)

Acerto: Narya na mão de Gandalf, à vista, na partida dos Portos, com a pedra vermelha, sem rosto e sem texto, como pede a ficha de Narya. Erro: o horário 'dawn' e o brilho do anel contradizem o crepúsculo de outono e a pedra que só reflete a luz; faltam o firth cinzento e as montanhas que definem Mithlond.

**Falta do obrigatório:**
- Porto élfico descrito: braço de mar longo e estreito (firth) com montanhas ao redor, na paleta cinza/prateada do livro
- Luz de crepúsculo ou fim de tarde de outono, não alvorada
- Gandalf de branco de pé ao lado de um grande cavalo cinzento, sem estar montado

**Induz ao proibido / contradiz o livro:**
- 'Dawn' sugere alvorada, e a ficha de Mithlond fixa a partida no crepúsculo de outono; o tom de 'glowing softly' também empurra para luz de filme
- 'Glowing' sugere anel que emite luz, o que a ficha de Narya proíbe; o livro fala de pedra vermelha como o fogo, não de brilho próprio
- O prompt não descreve o porto, então o gerador pode pôr mar aberto ou cidade de mármore, proibidos em Mithlond

Prompt original:
```
Narya, the Third Ring: on the Grey Havens at dawn, the old hand of Gandalf the White in a white sleeve wearing openly a gold ring set with a stone red as fire, glowing softly, a white ship blurred behind, only the hand visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Narya, the Third Ring, in the twilight of autumn at the Grey Havens (Mithlond): in the foreground, only an old hand of Gandalf the White, in a long white sleeve, wearing openly on one finger a plain ring with a red stone the color of fire, catching the last grey-gold light of the sky; behind, a long narrow grey firth with dark mountain slopes on both sides, a quay of grey stone, a tall white ship blurred at the mooring, and a great grey horse standing beside a figure in white; no close-up of any face, no visible face at all; muted silver and grey palette, melancholic dusk mood; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I126 · passa (9/10)

O prompt segue a ficha de Orodruin: cone vulcânico alto sobre planície de cinza, fumaça no topo, rios de lava nos flancos, estrada em espiral até a porta escura na parte alta e céu escuro. As águias distantes correspondem à ficha de Gwaihir (as Grandes Águias, que resgatam Frodo e Sam das encostas da Montanha da Perdição) e não caem em nenhum proibido. Não há close de rosto, texto ou elementos de filme. A única ressalva é a erupção intensa, que o livro descreve mais como fogo abafado e esporádico, mas isso não é proibido.

## Cena I127 · corrigir (6/10)

A cena acerta o momento (Frodo e Sam de mãos dadas num pequeno monte, vistos de longe, com as águias chegando, sem close de rosto e no estilo do canal). Falta mostrar o Orodruin como o cenário que o livro descreve (cone com fumaça no topo, cinzas, brilho fraco de fendas laterais) e a mão ferida de Frodo; o céu 'de fogo' deve virar céu escuro de fumaça com brilho vermelho embaixo.

**Falta do obrigatório:**
- Frodo com a mão ferida (dedo perdido) visível ou sugerida; a ficha pede a mão ferida, e o prompt não a mostra
- Sam firme ao lado de Frodo, mantendo contato (a cena só diz 'mãos dadas'; falta indicar quem carrega ou apoia quem)
- Orodruin como cenário: o prompt diz 'ash and smoke' mas não mostra o cone vulcânico, o topo envolto em fumaça nem a encosta em espiral
- Águias de plumagem de águia-real (tons marrom/dourado), de tamanho gigantesco, não de pássaros comuns

**Induz ao proibido / contradiz o livro:**
- 'fiery sky' (céu de fogo) não está no livro: o texto fala de céu escurecido por fumaça e cinza, com o brilho vindo de baixo; céu incandescente aproxima a cena de efeito de filme
- 'tiny hobbits' pode ser lido como crianças; a ficha pede pequenos mas adultos, de proporção robusta, pés grandes e peludos descalços, sem barba
- Falta o detalhe 'descalços' e pés peludos, que distinguem o hobbit de outros povos pequenos

Prompt original:
```
Two tiny hobbits sitting hand in hand upon a little hill amid ash and smoke, seen from very far away, while great eagles descend toward them through the fiery sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Two small hobbits, seen from very far away, standing hand in hand upon a little hill of grey ash on the slopes of a great volcanic mountain; they are adults of hobbit build, short and sturdy, barefoot, with large furry feet covered in curly brown hair, brown curly hair, no beards, ragged grey-brown travelling clothes dusted with ash; one of them holds his wounded hand against his chest, the other stands firm beside him, supporting him; their faces are never shown, only dark small silhouettes seen from behind or in profile. Behind them rises Orodruin, a tall broad cone of dark ash, its summit wreathed in smoke and cloud, a dull red glow leaking from cracks along its flanks, a winding road cut into the slope far below. The sky is dark and heavy with smoke, lit faintly red from below. Great eagles with brown and golden plumage, like real golden eagles but giant, descend through the smoke toward them, wings spread wide. Romantic 19th-century oil painting, dramatic chiaroscuro light, a wide landscape composition, muted ochre, charcoal grey and rust tones; no text, no letters, no frame, no blood, no film or actor likeness.
```

## Cena I128 · passa (8/10)

A imagem mostra o Bosque Dourado com mallorns de casca lisa cinza-prata e folhas douradas, o que segue a ficha de Galadriel e Lothlórien (II.6, 'filtered through the yellow leaves of the mallorn'). Não há rosto nem figura, e isso evita o rosto de atriz; a ficha não exige que Galadriel apareça. Gandalf é citado só na narração e não aparece na imagem, o que está correto para esta cena; a ficha dela não traz nada proibido.

## Cena I129 · corrigir (7/10)

Galadriel está bem descrita: muito alta, toda de branco, cabelo de ouro profundo, de costas, com a bacia de prata rasa sobre pedestal ramificado, jarro de prata, vale verde fundo e noite, tudo conforme a ficha. Falta descrever os mallorns (troncos cinza-prata, folhas douradas) e os traços do hobbit (pés descalços, cabelo castanho encaracolado). Gandalf aparece só na narração, não na imagem, e por isso não entra nas entidades.

**Falta do obrigatório:**
- Mallorns descritos como no livro: troncos lisos cinza-prata e folhas douradas. O prompt só diz 'mallorn trees', e o gerador não sabe o que é uma mallorn.
- Hobbit com traços visíveis da ficha: pequeno, pés descalços e grandes, cabelo castanho encaracolado, sem barba. Como a figura é pequena e de costas, basta mostrar pés nus e cabelo castanho.
- Gesto e objeto de Frodo: a ficha descreve a oferta do Anel, mas o prompt não diz que ele segura nada. Isso não é obrigatório, mas deixa a cena ambígua.

Prompt original:
```
Galadriel, very tall, clad wholly in white with hair of deep gold, seen from behind beside a wide and shallow silver basin on a low pedestal carved like a branching tree, a silver ewer beside it, in a deep green hollow under mallorn trees at night, a small hobbit before her holding out his open hand; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Galadriel, very tall, clad wholly in flowing white, hair of deep gold, seen from behind beside a wide and shallow silver basin on a low pedestal carved like a branching tree, a silver ewer beside it, in a deep green hollow at night under tall mallorn trees with smooth silver-grey trunks and golden leaves catching cold moonlight, a small hobbit with bare large feet and curly brown hair, seen from behind, holding out his open hand toward her; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I130 · corrigir (7/10)

A bacia de prata larga e rasa, o pedestal baixo esculpido como árvore ramificada, o jarro de prata, o vale verde fundo sob as estrelas e os mallorns de casca prata com folhas douradas estão corretos e seguem a ficha de Galadriel. Falta a figura de Galadriel, muito alta e vestida de branco, de costas; a narração é sobre a recusa do Anel, e os hobbits são citados na entidade mas não aparecem, o que é coerente se a cena for só o espelho vazio.

**Falta do obrigatório:**
- Galadriel muito alta, vestida toda de branco e de cabelo de ouro profundo (de costas, sem rosto visível)

**Induz ao proibido / contradiz o livro:**
- A cena mostra o espelho/bacia sem a Senhora; a narração e a ficha ligam a cena à recusa do Anel, mas o prompt não mostra nenhum sinal de Galadriel nem de hobbits

Prompt original:
```
A wide and shallow silver basin on a low pedestal carved like a branching tree, a silver ewer beside it, in a deep green hollow under stars, silver-barked trees with golden leaves around, the still water shining like starlight; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A wide and shallow silver basin on a low pedestal carved like a branching tree, a silver ewer beside it, at the bottom of a deep green hollow reached by a long flight of stone steps, under a starry night sky; a very tall woman seen from behind, clad entirely in white, her long hair of deep gold, standing before the basin with her back to the viewer; silver-barked mallorn trees with golden leaves around, the still water shining like starlight; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
