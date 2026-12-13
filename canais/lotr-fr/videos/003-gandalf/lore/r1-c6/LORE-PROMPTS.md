# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 60 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.006 · 12/12/2026 21:27 · `tools/lore_check.py prompts`
- Resultado: passa 0 · corrigir 4 · bloqueio 0

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I127 | 6 | corrigir | gwaihir, hobbits, orodruin | Frodo e Sam de mãos dadas, pequenos, de pés descalços e grandes com pelo castanho encaracolado, sem barba (ficha hobbits; o livro diz 'hand in hand upon a little hill'); Frodo com a mão ferida, sem um dedo (ficha hobbits, RotK VI.3); Sam magro, sujo de cinzas, roupas rasgadas, firme ao lado de Frodo (ficha hobbits); Águias gigantescas de plumagem natural de águia-real, em vez de águias comuns (ficha gwaihir); Cenário do cone de Orodruin: cone vulcânico alto e largo sobre planície de cinza, topo envolto em fumaça, rios de lava nos flancos, estrada em espiral (ficha orodruin); o prompt só diz 'rocky slope'; 'fiery sky' sugere céu de fogo fantasioso; o livro descreve nuvem de fumaça e cinza com a montanha em brasa e adormecida (ficha orodruin); 'lying side by side' não é o que o livro diz: estão de mãos dadas numa colina, Sam sustentando Frodo (ficha hobbits); Sem Orodruin descrito, a encosta fica genérica e pode virar montanha de filme ou pico alpino (ficha orodruin) |
| I128 | 6 | corrigir | galadriel, gandalf | Galadriel, a protagonista da cena, não aparece: a ficha pede figura muito alta, vestida toda de branco e de cabelo de ouro profundo (no canal, de costas, sem rosto visível); Mallorns de casca cinza-prata e folhas douradas: presentes no prompt, mas as folhas caindo em tapete no chão contradizem a ficha, que diz que as folhas caem só na primavera; Tapete de folhas douradas no chão sugere outono avançado; o livro diz que as folhas douram no outono e só caem na primavera |
| I129 | 5 | corrigir | galadriel, gandalf, hobbits | Bacia de prata larga e rasa sobre pedestal baixo esculpido como árvore ramificada (o prompt diz apenas 'silver basin on a low pedestal', ok, mas falta a jarra de prata ao lado); Mallorns de casca cinza-prata e folhas douradas no bosque (prompt diz 'silver-barked trees', sem folhas douradas); Hobbit descrito como pequeno, descalço, de pés grandes e peludos, sem barba (o prompt não descreve nada disso; 'small hobbit' é insuficiente); Galadriel muito alta, vestida toda de branco, cabelo de ouro profundo (presente, mas o prompt diz 'tall' e 'in white' sem reforçar a altura em relação ao hobbit); Cena noturna com a mão estendida do hobbit é coerente com o Espelho, mas a narração diz 'dans un bois doré' (folhagem dourada), e o prompt descreve árvores prateadas e noite: contradição com a ficha, que exige folhas douradas dos mallorns (a cena do Espelho é de noite, mas as folhas douradas são o cenário); Narração cita Gandalf como 'le seul' a quem tendiam o Anel, mas a cena mostra apenas Galadriel e hobbit; a presença de Gandalf na narração não tem correspondência visual e não é obrigatória, portanto não deve ser forçada na imagem |
| I130 | 7 | corrigir | galadriel, hobbits | Galadriel muito alta, vestida toda de branco e de cabelo de ouro profundo, de costas e sem rosto visível (a cena não mostra a figura); Mallorns de troncos cinza-prata e folhas douradas (o prompt pôs árvores de prata sem folhas douradas); Narração cita o Anel e Frodo, mas o prompt não mostra nenhum hobbit; isso não é erro, só não aparece na imagem; Ambiente do Espelho com 'stars' e 'deep green hollow' está correto; a faixa de prata deve ficar como bacia de prata sobre pedestal baixo em forma de árvore ramificada, não como fonte |

## Cena I127 · corrigir (6/10)

Acertos: a cena mostra os dois hobbits pequenos e as grandes águias chegando, com negativas de rosto e de texto, como manda a ficha hobbits (e o livro os descreve como 'two small dark figures, forlorn, hand in hand upon a little hill', visto pelas águias, RotK VI.4). Problemas: o prompt não descreve Orodruin (cone de cinza com fumaça no topo e lava nos flancos, ficha orodruin), não mostra a mão ferida de Frodo nem a mão de Sam sobre a sua, e o 'fiery sky' e o 'lying side by side' se afastam do texto. As águias devem ser de plumagem natural, como manda a ficha gwaihir.

**Falta do obrigatório:**
- Frodo e Sam de mãos dadas, pequenos, de pés descalços e grandes com pelo castanho encaracolado, sem barba (ficha hobbits; o livro diz 'hand in hand upon a little hill')
- Frodo com a mão ferida, sem um dedo (ficha hobbits, RotK VI.3)
- Sam magro, sujo de cinzas, roupas rasgadas, firme ao lado de Frodo (ficha hobbits)
- Águias gigantescas de plumagem natural de águia-real, em vez de águias comuns (ficha gwaihir)
- Cenário do cone de Orodruin: cone vulcânico alto e largo sobre planície de cinza, topo envolto em fumaça, rios de lava nos flancos, estrada em espiral (ficha orodruin); o prompt só diz 'rocky slope'

**Induz ao proibido / contradiz o livro:**
- 'fiery sky' sugere céu de fogo fantasioso; o livro descreve nuvem de fumaça e cinza com a montanha em brasa e adormecida (ficha orodruin)
- 'lying side by side' não é o que o livro diz: estão de mãos dadas numa colina, Sam sustentando Frodo (ficha hobbits)
- Sem Orodruin descrito, a encosta fica genérica e pode virar montanha de filme ou pico alpino (ficha orodruin)

Prompt original:
```
Two tiny hobbits lying side by side on a rocky slope amid ash and smoke, seen from very far away, while great eagles descend toward them through the fiery sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Two tiny hobbits, small as children, bare-footed with large feet and curly brown hair, sitting hand in hand on a little hill of grey ash, Frodo with a bandaged wounded hand and Sam beside him, thin and smudged with ash in torn plain clothes, seen from very far away; behind them the cone of Orodruin rises high over a dark plain of ash, its summit wreathed in smoke and cloud, a dim red glow in the furnaces and rivers of molten rock running down its flanks from cracks; great golden-brown eagles, natural eagle plumage, huge but not fantastical, descend toward them through the dark smoky air; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I128 · corrigir (6/10)

O cenário está fiel à ficha galadriel: bosque dourado de mallorns com casca cinza-prata e folhas douradas. Falta a figura da Senhora, que é quem recusa o Anel na narração; a ficha exige muito alta, vestida de branco e de cabelo de ouro profundo, de costas. Gandalf só é citado na narração e não precisa aparecer.

**Falta do obrigatório:**
- Galadriel, a protagonista da cena, não aparece: a ficha pede figura muito alta, vestida toda de branco e de cabelo de ouro profundo (no canal, de costas, sem rosto visível)
- Mallorns de casca cinza-prata e folhas douradas: presentes no prompt, mas as folhas caindo em tapete no chão contradizem a ficha, que diz que as folhas caem só na primavera

**Induz ao proibido / contradiz o livro:**
- Tapete de folhas douradas no chão sugere outono avançado; o livro diz que as folhas douram no outono e só caem na primavera

Prompt original:
```
A golden wood of immense trees with smooth silver-grey bark and golden leaves, golden leaves carpeting the ground, soft light; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A tall, very tall female figure seen from behind, clad entirely in white flowing robes, her long hair of deep gold, standing still in a golden wood of immense mallorn trees with smooth silver-grey bark and golden leaves, a few golden leaves resting on the ground, soft filtered light through the yellow foliage, a low silver basin on a pedestal carved like a branching tree in the foreground; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I129 · corrigir (5/10)

A cena acerta o essencial da ficha de Galadriel: de costas, alta, vestida de branco, cabelo dourado, bacia de prata num vale verde à noite, sem rosto visível. Faltam o jarro de prata, as folhas douradas dos mallorns e uma descrição concreta do hobbit (pequeno, pés descalços e peludos, sem barba), e o prompt não deve sugerir que o cenário é um bosque de folhas douradas à noite sem justificar a contradição com a narração.

**Falta do obrigatório:**
- Bacia de prata larga e rasa sobre pedestal baixo esculpido como árvore ramificada (o prompt diz apenas 'silver basin on a low pedestal', ok, mas falta a jarra de prata ao lado)
- Mallorns de casca cinza-prata e folhas douradas no bosque (prompt diz 'silver-barked trees', sem folhas douradas)
- Hobbit descrito como pequeno, descalço, de pés grandes e peludos, sem barba (o prompt não descreve nada disso; 'small hobbit' é insuficiente)
- Galadriel muito alta, vestida toda de branco, cabelo de ouro profundo (presente, mas o prompt diz 'tall' e 'in white' sem reforçar a altura em relação ao hobbit)

**Induz ao proibido / contradiz o livro:**
- Cena noturna com a mão estendida do hobbit é coerente com o Espelho, mas a narração diz 'dans un bois doré' (folhagem dourada), e o prompt descreve árvores prateadas e noite: contradição com a ficha, que exige folhas douradas dos mallorns (a cena do Espelho é de noite, mas as folhas douradas são o cenário)
- Narração cita Gandalf como 'le seul' a quem tendiam o Anel, mas a cena mostra apenas Galadriel e hobbit; a presença de Gandalf na narração não tem correspondência visual e não é obrigatória, portanto não deve ser forçada na imagem

Prompt original:
```
Galadriel, a tall elf-lady in white with long golden hair, seen from behind standing beside a wide and shallow silver basin on a low pedestal carved like a branching tree, in a deep green hollow among silver-barked trees at night, a small hobbit before her holding out his hand; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Galadriel, a very tall elf-lady dressed entirely in white with deep golden hair falling to her back, seen from behind and in profile only, no visible face, standing beside a wide and shallow silver basin on a low pedestal carved like a branching tree, with a silver ewer beside it; in a deep green hollow at night, among smooth silver-grey mallorn trunks whose leaves are golden, lit by pale moonlight; a small hobbit with brown curly hair and bare feet, no beard, stands before her holding out his hand, rendered as a small figure in the foreground; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I130 · corrigir (7/10)

Acerta a bacia de prata larga e rasa, o pedestal baixo esculpido como árvore ramificada, o jarro de prata, o vale verde fundo e a noite, conforme a ficha galadriel. Falta a figura de Galadriel de costas, muito alta, de branco e cabelo dourado, e as árvores devem ser mallorns de casca cinza-prata com folhas douradas, não árvores de prata genéricas. A ficha de hobbits não se aplica à imagem, pois a cena não os mostra.

**Falta do obrigatório:**
- Galadriel muito alta, vestida toda de branco e de cabelo de ouro profundo, de costas e sem rosto visível (a cena não mostra a figura)
- Mallorns de troncos cinza-prata e folhas douradas (o prompt pôs árvores de prata sem folhas douradas)

**Induz ao proibido / contradiz o livro:**
- Narração cita o Anel e Frodo, mas o prompt não mostra nenhum hobbit; isso não é erro, só não aparece na imagem
- Ambiente do Espelho com 'stars' e 'deep green hollow' está correto; a faixa de prata deve ficar como bacia de prata sobre pedestal baixo em forma de árvore ramificada, não como fonte

Prompt original:
```
A wide and shallow silver basin on a low pedestal carved like a branching tree, a silver ewer beside it, in a deep green hollow under stars, tall silver-barked trees around, the surface of the water shining like starlight; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A wide and shallow silver basin on a low pedestal carved like a branching tree, a silver ewer beside it, in a deep green hollow under stars; a very tall slender woman dressed entirely in white seen from behind, long deep golden hair falling down her back, no face visible; tall mallorn trees with smooth grey-silver bark and golden leaves around the hollow, the surface of the water shining like starlight; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
