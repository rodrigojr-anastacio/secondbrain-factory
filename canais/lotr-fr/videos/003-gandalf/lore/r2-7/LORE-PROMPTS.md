# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.017 · 12/12/2026 21:33 · `tools/lore_check.py prompts`
- Resultado: passa 2 · corrigir 8 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Círdan, Golfo de Lhûn / firth de Lune, Havres Gris (Portos Cinzentos), Scadufax (grande cavalo cinzento), esquilos negros

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I084 | 6 | corrigir | istari, valar | Chegadas separadas em momentos diferentes, cada Mago num ponto e tempo distintos (o prompt já sugere isso, mas precisa afirmar que não são um grupo desembarcando juntos); Cores distintas conforme a ficha: Saruman em branco, Radagast em castanho-terra, dois Azuis em azul-mar, Gandalf em cinza com cajado e como o menor; Saruman sozinho e primeiro, com cabelo escuro (raven hair) na chegada; Chegada por mar, vinda do Oeste, aos Portos Cinzentos (Havres Gris), sem mostrar cidade com identidade inventada; Valar só como presença sem rosto, sem trono ou figura visível, pois a cena não os mostra diretamente (se entrarem, luz majestosa sem rosto); 'five small grey ships' desenha os cinco como um grupo de navios cinzentos iguais, contrariando as cores e a diferença de Magos (Azuis em azul-mar, Saruman em branco); 'sailing east' e 'coming from the West' ficam ambíguos: a ficha diz que vieram do Oeste, e a chegada é nos Portos Cinzentos, não 'a leste'; 'each cloaked old traveller' uniformiza todos; a ficha pede o Gandalf como o menor e mais velho e o Saruman como nobre de porte, então a uniformidade contradiz o texto; Cena sem citar a costa ou a chegada aos Havres: o mar aberto sem destino não mostra o desembarque que a narração (N078, 'chegam separados pelo mar') pede |
| I085 | 4 | corrigir | cirdan, elfes, istari, mithlond | Gandalf (o mago cinzento) é o 'pequeno velho de chapéu azul pontudo' no prompt, mas a ficha istari diz que Gandalf é cinzento de manto cinza com cajado; o chapéu azul pontudo é detalhe não coberto e contradiz a cor cinza; descrever Gandalf como cinzento, de pé ao lado de um grande cavalo cinzento; Navio branco atracado no cais (ficha mithlond: navio da última partida é branco); Círdan com barba longa, velho, olhos brilhantes (keen as stars) — o prompt diz 'very old' e 'long silver beard'; a ficha diz 'grey', então prata é aceitável mas cinza é mais fiel; Cena com Círdan recebendo um mago 'humilde' e apenas um mago; a narração diz que um só testemunha quem são os magos, mas o livro diz que os Istari chegaram separadamente e Círdan viu seus desembarques; a cena deve mostrar um desembarque separado, sem os cinco juntos; Gandalf 'de pé diante' de Círdan apenas, sem o cavalo cinzento; ok, mas o prompt descreve o mago velho com chapéu azul pontudo, o que induz a Mago Azul e ao visual de filme; evitar; Céu prateado de manhã clara com 'silver morning light' e a narração falando de 'mission' e 'le plus dur' sugere cena de Terceira Era com tom de alegria; a ficha pede crepúsculo ou fim de tarde de outono, tom melancólico; Mar aberto e montanhas cinzentas em volta: ok, mas evitar 'firth' sem terra; a ficha pede braço de mar longo e estreito com montanhas |
| I086 | 4 | corrigir | cirdan, elfes, gandalf, mithlond, narya | Gandalf de pé ao lado de um grande cavalo cinzento (o prompt omite o cavalo); navio branco atracado no cais (o prompt diz só 'grey ships'); Círdan de barba longa, olhos brilhantes como estrelas (o prompt descreve barba mas não os olhos; ok parcialmente); Narya com pedra vermelha visível na mão de Gandalf, mas a cena N080 é a entrega c. TA 1000 e Gandalf deve estar de cinza, não de branco; Gandalf descrito como 'small aged grey-cloaked figure' com chapéu azul: está certo, mas o cenário de entrega em N080 (c. TA 1000) não é a partida de 3021; mostrar Narya 'nothing visible in the hand' contradiz a narração ('Narya NÃO aparece até o N121'), então a mão fechada é coerente, mas não deve haver anel em destaque; Círdan 'holds out his closed hand' é fiel à cena, porém a ficha diz que Narya é entregue a Gandalf nos Portos c. TA 1000 com Gandalf ainda cinzento, o que o prompt respeita; o problema é a ausência de qualquer marca de tempo (cena de partida vs entrega); Cais e céu 'pale grey-silver light' sem indicação de crepúsculo de outono; aceitável como livre, mas não contradiz |
| I087 | 6 | corrigir |  | Identidade do objeto escondido: o prompt não diz o que é (o Um Anel, outro objeto ou nada específico), e sem isso a cena não se liga a nenhum trecho do livro.; Contexto da cena (interior, hora, luz de origem): o livro não aparece, então a cena fica sem âncora textual.; 'Two hands in grey sleeves, one old and one older' sugere os magos (cinzentos) sem nomear nenhum; se for Gandalf, a cena precisa dizer isso e apontar o trecho, senão vira figuras genéricas que o público de Tolkien não consegue localizar. |
| I088 | 7 | corrigir | gandalf, istari | Cena pede Gandalf cinzento (Hobbit/SdA): chapéu azul alto e pontudo, longa capa cinza, cachecol prateado, barba branca longa, botas pretas enormes, cajado; o prompt descreve isso, mas a narração (N082) fala do anel e da obediência, e a cena não mostra Narya, o que é correto; Narração menciona 'l'un des anneaux les plus puissants' e 'ordre de ne jamais s'en servir': o prompt não precisa mostrar anel, mas não pode exibi-lo em destaque; Prompt pede 'one hand closed at his side' sem indicar anel: aceitável, mas não deve sugerir Narya visível em destaque (ficha: ele mantinha Narya em segredo antes dos Portos); Prompt diz 'a small old man' sem indicar altura relativa; ok, mas não contradiz; Prompt diz 'walking away from a grey harbour': cena de partida nos Portos Cinzentos é coerente com a ficha, porém a cena não precisa de cenário específico; manter sem cravar detalhes de filme |
| I090 | 7 | corrigir | dol-guldur, mirkwood, sauron | colina escura de Dol Guldur no sul da floresta, com fortaleza e covas/subterrâneos (sombra e medo); presença de Sauron só como sombra ou escuridão viva em Dol Guldur, sem figura nem rosto; a cena mostra apenas a floresta e a colina distante, sem a fortaleza de Dol Guldur nem a sombra do Necromante; a colina 'nua' aparece como forma genérica; o prompt diz 'a faint path' sem indicar que é a trilha élfica, o que é aceitável, mas não deve sugerir teias cobrindo a trilha; a narração diz 'Au sud de la Grande Forêt Verte': a cena deve ser o sul, com abetos escuros, e não o centro da floresta; 'almost no light' e 'huge black-trunked trees' estão fiéis ao livro |
| I091 | 6 | corrigir | dol-guldur, gandalf, mirkwood, sauron | Chapéu azul alto e pontudo de aba larga: o prompt diz 'blue hat' sem deixar claro que é azul alto e pontudo visível, e a figura vista de costas precisa mostrar o chapéu como tal; Dol Guldur como colina escura no sul da floresta, com fortaleza e covas/subterrâneos (pits); o prompt diz 'dark fortress on a bare hill', o que é aceitável (Amon Lanc = colina nua), mas faltam as covas; Mirkwood: trilha estreita, teias grossas e escuras entre as árvores sem bloquear a trilha, luz esverdeada fraca e troncos retorcidos com hera e líquen; o prompt tem só 'black cobwebbed tree trunks'; Cena de noite com lua faz parte da leitura do texto (Gandalf entra sozinho em segredo), mas a combinação 'faint moonlight' com floresta densa não contradiz o livro; porém o prompt não cita o sul (abetos escuros), o que deixa a floresta genérica; O prompt mantém 'Gandalf the Grey' no título e 'long grey cloak' e 'silver scarf', o que está correto para o período cinzento (TA 2063 e 2850 são antes de Moria); Não há induzimento de chapéu cinza: o prompt diz 'tall pointed blue hat', está correto; Risco de a barba aparecer 'white' e 'visible at the side' sem indicar que o livro dá barba até a cintura: aceitável, é descrição de cor não de tamanho |
| I092 | 7 | corrigir | conseil-blanc, dol-guldur, gandalf, mirkwood, sauron | Brilho vermelho em forma de olho, flamejante, em Dol Guldur: na ficha de Sauron, o Olho de chama vermelha pertence à torre de Barad-dûr, e na Terceira Era em Dol Guldur a presença é sombra viva (Sauron só aparece como escuridão). |
| I093 | 9 | passa | conseil-blanc, elfes, gandalf, saroumane, sauron | — |
| I094 | 9 | passa | conseil-blanc, elfes, gandalf, istari, saroumane | — |

## Cena I084 · corrigir (6/10)

Acerta ao mostrar os Magos separados, sozinhos e sem rosto, em estilo de pintura romântica, sem texto. Erra ao uniformizar os cinco (cinza, iguais), ao não distinguir as cores do canon (branco, castanho-terra, azul-mar e cinza com cajado) e ao não fixar a chegada aos Portos Cinzentos vindos do Oeste. A ficha de istari exige essas diferenças e a chegada separada por mar.

**Falta do obrigatório:**
- Chegadas separadas em momentos diferentes, cada Mago num ponto e tempo distintos (o prompt já sugere isso, mas precisa afirmar que não são um grupo desembarcando juntos)
- Cores distintas conforme a ficha: Saruman em branco, Radagast em castanho-terra, dois Azuis em azul-mar, Gandalf em cinza com cajado e como o menor
- Saruman sozinho e primeiro, com cabelo escuro (raven hair) na chegada
- Chegada por mar, vinda do Oeste, aos Portos Cinzentos (Havres Gris), sem mostrar cidade com identidade inventada
- Valar só como presença sem rosto, sem trono ou figura visível, pois a cena não os mostra diretamente (se entrarem, luz majestosa sem rosto)

**Induz ao proibido / contradiz o livro:**
- 'five small grey ships' desenha os cinco como um grupo de navios cinzentos iguais, contrariando as cores e a diferença de Magos (Azuis em azul-mar, Saruman em branco)
- 'sailing east' e 'coming from the West' ficam ambíguos: a ficha diz que vieram do Oeste, e a chegada é nos Portos Cinzentos, não 'a leste'
- 'each cloaked old traveller' uniformiza todos; a ficha pede o Gandalf como o menor e mais velho e o Saruman como nobre de porte, então a uniformidade contradiz o texto
- Cena sem citar a costa ou a chegada aos Havres: o mar aberto sem destino não mostra o desembarque que a narração (N078, 'chegam separados pelo mar') pede

**Sem ficha:** Círdan (fundo), Havres Gris (Portos Cinzentos) (fundo)

Prompt original:
```
The five wizards coming from the West: five small grey ships sailing east across a wide calm sea at dawn, far apart from one another at different distances, each alone, each with one small cloaked old traveller; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Five separate arrivals of the Istari over a wide calm sea at dawn, seen from a grey-green shoreline of the Grey Havens (Havres Gris), a low harbour of pale grey stone quays and a few moored grey-hulled ships, the sea open to the west behind them; each arrival at a different moment and a different spot along the shore and out on the water, never together: first, far out on the water to the west, a single tall pale ship with one robed figure in white, dark hair, seen from behind, alone; then later, another small boat with a traveller in earthen brown cloak, seen from behind near the rocks; two more small boats far apart in sea-blue cloaks, each alone, seen from behind at different distances; and last, on the quay at dusk-light, one slight old grey-clad figure leaning on a long staff, the smallest and most aged in appearance; no close-up of any face, all figures small, seen from behind or in profile in hooded silhouette; no visible divine figures, the Valar only as a faint far light beyond the sea; romantic 19th-century oil painting, soft glowing dawn light, muted palette, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I085 · corrigir (4/10)

Acerta ao mostrar Círdan alto, velho e de costas, em porto cinzento de braço de mar com navios cinzentos, sem close de rosto. Erra ao descrever o mago com chapéu azul pontudo e ao sugerir manhã clara, quando a ficha pede um Gandalf cinzento de pé ao lado de cavalo cinzento, num crepúsculo de outono melancólico, com o navio branco.

**Falta do obrigatório:**
- Gandalf (o mago cinzento) é o 'pequeno velho de chapéu azul pontudo' no prompt, mas a ficha istari diz que Gandalf é cinzento de manto cinza com cajado; o chapéu azul pontudo é detalhe não coberto e contradiz a cor cinza; descrever Gandalf como cinzento, de pé ao lado de um grande cavalo cinzento
- Navio branco atracado no cais (ficha mithlond: navio da última partida é branco)
- Círdan com barba longa, velho, olhos brilhantes (keen as stars) — o prompt diz 'very old' e 'long silver beard'; a ficha diz 'grey', então prata é aceitável mas cinza é mais fiel

**Induz ao proibido / contradiz o livro:**
- Cena com Círdan recebendo um mago 'humilde' e apenas um mago; a narração diz que um só testemunha quem são os magos, mas o livro diz que os Istari chegaram separadamente e Círdan viu seus desembarques; a cena deve mostrar um desembarque separado, sem os cinco juntos
- Gandalf 'de pé diante' de Círdan apenas, sem o cavalo cinzento; ok, mas o prompt descreve o mago velho com chapéu azul pontudo, o que induz a Mago Azul e ao visual de filme; evitar
- Céu prateado de manhã clara com 'silver morning light' e a narração falando de 'mission' e 'le plus dur' sugere cena de Terceira Era com tom de alegria; a ficha pede crepúsculo ou fim de tarde de outono, tom melancólico
- Mar aberto e montanhas cinzentas em volta: ok, mas evitar 'firth' sem terra; a ficha pede braço de mar longo e estreito com montanhas

**Sem ficha:** Golfo de Lhûn / firth de Lune (fundo)

Prompt original:
```
Círdan the Shipwright, a very tall and very old Elf lord in grey robes with a long silver beard, seen from behind or in far profile, face not visible, standing very tall at the end of the Grey Havens: a grey stone quay at the head of a long narrow firth enclosed by grey hills, grey ships, pale grey-silver light, gazing at a small aged grey-cloaked old man with a tall pointed blue hat and a staff before him, silver morning light; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Círdan the Shipwright, a very tall and very old Elf lord in grey robes with a long silver-grey beard, seen from behind or in far profile, face not visible, standing very tall at the end of the Grey Havens: a grey stone quay at the head of a long narrow firth enclosed by grey hills, a white ship moored at the quay, grey elven ships at anchor, twilight of autumn, cold grey-silver light; beside him, small and seen from behind, an aged grey-clad figure leaning on a staff, standing beside a great grey horse, no pointed hat, no blue; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I086 · corrigir (4/10)

Acertos: Círdan alto, velho, barbado e de perfil, sem close de rosto; Gandalf com chapéu azul pontudo e capa cinza, de pé e não montado; Narya oculta na mão fechada, como manda a narração. Erros: o prompt omite o navio branco e o grande cavalo cinzento obrigatórios da cena de Mithlond, e não fixa o momento (entrega de c. TA 1000 com Gandalf cinzento), deixando margem para leitura da partida de 3021.

**Falta do obrigatório:**
- Gandalf de pé ao lado de um grande cavalo cinzento (o prompt omite o cavalo)
- navio branco atracado no cais (o prompt diz só 'grey ships')
- Círdan de barba longa, olhos brilhantes como estrelas (o prompt descreve barba mas não os olhos; ok parcialmente)
- Narya com pedra vermelha visível na mão de Gandalf, mas a cena N080 é a entrega c. TA 1000 e Gandalf deve estar de cinza, não de branco

**Induz ao proibido / contradiz o livro:**
- Gandalf descrito como 'small aged grey-cloaked figure' com chapéu azul: está certo, mas o cenário de entrega em N080 (c. TA 1000) não é a partida de 3021; mostrar Narya 'nothing visible in the hand' contradiz a narração ('Narya NÃO aparece até o N121'), então a mão fechada é coerente, mas não deve haver anel em destaque
- Círdan 'holds out his closed hand' é fiel à cena, porém a ficha diz que Narya é entregue a Gandalf nos Portos c. TA 1000 com Gandalf ainda cinzento, o que o prompt respeita; o problema é a ausência de qualquer marca de tempo (cena de partida vs entrega)
- Cais e céu 'pale grey-silver light' sem indicação de crepúsculo de outono; aceitável como livre, mas não contradiz

**Sem ficha:** Scadufax (grande cavalo cinzento) (fundo)

Prompt original:
```
On the Grey Havens: a grey stone quay at the head of a long narrow firth enclosed by grey hills, grey ships, pale grey-silver light, Círdan the Shipwright, a very tall and very old Elf lord in grey robes with a long silver beard, seen from behind or in far profile, face not visible holds out his closed hand to a small aged grey-cloaked figure with a tall pointed blue hat and a staff, nothing visible in the hand, both seen in far profile; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
On the Grey Havens, c. TA 1000, autumn twilight: a grey stone quay at the head of a long narrow firth enclosed by grey hills, low grey stone storehouses and quays, grey elven ships at anchor and one white ship moored at the quay, pale grey-silver light. Círdan the Shipwright, a very tall and very old Elf lord with a long grey beard and grey robes, seen from behind or in far profile, face not visible, holds out his closed hand toward a small aged figure in a long grey cloak, tall pointed blue hat, silver scarf and a staff, standing beside a great grey horse; nothing visible in the hand. Both figures seen in far profile, small in the composition; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness.

NARRAÇÃO DA CENA:
N080: Círdan entrega a Gandalf um anel guardado; Narya NÃO aparece até o N121 (mão fechada).
```

## Cena I087 · corrigir (6/10)

O prompt está bem no estilo do canal: sem rosto, sem texto, sem moldura e com pintura romântica. Falta dizer qual é a cena do livro e qual é o objeto; se for o Anel visto por Gandalf na Bolsa Fechada (O Senhor dos Anéis I, cap. 2), a ficha anneau-unique deve entrar, e o Anel no livro não tem brilho próprio, então a luz quente precisa ser justificada pela lareira ou pela cena. Como o prompt não nomeia entidade alguma, não há ficha a verificar nem sem_ficha a listar.

**Falta do obrigatório:**
- Identidade do objeto escondido: o prompt não diz o que é (o Um Anel, outro objeto ou nada específico), e sem isso a cena não se liga a nenhum trecho do livro.
- Contexto da cena (interior, hora, luz de origem): o livro não aparece, então a cena fica sem âncora textual.

**Induz ao proibido / contradiz o livro:**
- 'Two hands in grey sleeves, one old and one older' sugere os magos (cinzentos) sem nomear nenhum; se for Gandalf, a cena precisa dizer isso e apontar o trecho, senão vira figuras genéricas que o público de Tolkien não consegue localizar.

Prompt original:
```
Two hands in grey sleeves, one old and one older, meeting as one closes over a small hidden object, a faint warm light escaping between the fingers, nothing visible inside; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, dim hobbit-hole study lit only by a low hearth fire at night; two old hands in worn grey wool sleeves meet in the center of the frame, one clasping the other's wrist as the fingers of the older hand close over a small plain gold ring, a faint warm amber glow escaping between the knuckles, nothing visible inside the fist; no close-up of any face, figures seen only from behind or from the waist down; soft chiaroscuro, warm umber and grey palette, visible brushwork; no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I088 · corrigir (7/10)

O figurino está fiel à ficha do Gandalf cinzento (chapéu azul de aba, capa cinza, cachecol prateado, barba branca, botas pretas) e não mostra o rosto, o que respeita o estilo. A cena é coerente com a narração, mas o prompt não deve sugerir o anel em destaque; o cenário do porto cinzento é compatível com a ficha de Mithlond, mas o prompt deve descrever o porto sem detalhes de filme.

**Falta do obrigatório:**
- Cena pede Gandalf cinzento (Hobbit/SdA): chapéu azul alto e pontudo, longa capa cinza, cachecol prateado, barba branca longa, botas pretas enormes, cajado; o prompt descreve isso, mas a narração (N082) fala do anel e da obediência, e a cena não mostra Narya, o que é correto
- Narração menciona 'l'un des anneaux les plus puissants' e 'ordre de ne jamais s'en servir': o prompt não precisa mostrar anel, mas não pode exibi-lo em destaque

**Induz ao proibido / contradiz o livro:**
- Prompt pede 'one hand closed at his side' sem indicar anel: aceitável, mas não deve sugerir Narya visível em destaque (ficha: ele mantinha Narya em segredo antes dos Portos)
- Prompt diz 'a small old man' sem indicar altura relativa; ok, mas não contradiz
- Prompt diz 'walking away from a grey harbour': cena de partida nos Portos Cinzentos é coerente com a ficha, porém a cena não precisa de cenário específico; manter sem cravar detalhes de filme

Prompt original:
```
Gandalf the Grey, a small old man seen from behind, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible, walking away from a grey harbour up a road into green hills, one hand closed at his side; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gandalf the Grey, a small old man seen from behind and in profile, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a plain wooden staff, face not visible, walking away from a grey harbour along a pale stone quay with grey-sailed ships at anchor, then up a winding road into green hills under a low grey dawn sky, one hand closed at his side with no ring visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I090 · corrigir (7/10)

Está certo: troncos escuros, teias grossas entre as árvores, esquilos negros, trilha fraca e sem rosto seguem a ficha mirkwood e o texto do Hobbit. Falta o obrigatório de dol-guldur: a colina escura com a fortaleza e os subterrâneos, que a narração nomeia, e o Necromante (sauron) só deve aparecer como presença. A colina deve ser a de Dol Guldur, não uma colina qualquer, e deve estar no sul da floresta.

**Falta do obrigatório:**
- colina escura de Dol Guldur no sul da floresta, com fortaleza e covas/subterrâneos (sombra e medo)
- presença de Sauron só como sombra ou escuridão viva em Dol Guldur, sem figura nem rosto

**Induz ao proibido / contradiz o livro:**
- a cena mostra apenas a floresta e a colina distante, sem a fortaleza de Dol Guldur nem a sombra do Necromante; a colina 'nua' aparece como forma genérica
- o prompt diz 'a faint path' sem indicar que é a trilha élfica, o que é aceitável, mas não deve sugerir teias cobrindo a trilha
- a narração diz 'Au sud de la Grande Forêt Verte': a cena deve ser o sul, com abetos escuros, e não o centro da floresta; 'almost no light' e 'huge black-trunked trees' estão fiéis ao livro

**Sem ficha:** esquilos negros (fundo)

Prompt original:
```
Deep inside a dark, oppressive forest: huge black-trunked trees, thick cobwebs between them, black squirrels, a faint path, almost no light, and far away between the trunks the shape of a dark hill; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Deep inside the southern part of a dark, oppressive forest of Mirkwood: huge gnarled black-trunked trees with ivy and lichen, thick dark cobwebs stretched between the trunks, a few black squirrels on the branches, a faint narrow elven path in the gloom that stays clear of the webs, almost no green light, dark fir trees thinning toward the south; in the distance between the trunks, a bare dark rocky hill crowned by a grim fortress with low pits and dark dungeon openings at its base, a black cloud hanging above it and a faint shadowy presence over the walls, no figure, no face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I091 · corrigir (6/10)

Acertos: o figurino do Gandalf cinzento (chapéu azul alto e pontudo, capa cinza, cachecol prateado, barba branca, botas pretas) está fiel à ficha, e a figura de costas sem rosto respeita a regra do canal. Falhas: a cena não descreve o sul da floresta de Mirkwood (abetos escuros, teias que não bloqueiam a trilha, luz esverdeada fraca) nem as covas de Dol Guldur, e a fortaleza genérica precisa de identidade de colina escura; também falta o Olho de Sauron só como presença, se for citado (o texto não o mostra, então pode ficar de fora).

**Falta do obrigatório:**
- Chapéu azul alto e pontudo de aba larga: o prompt diz 'blue hat' sem deixar claro que é azul alto e pontudo visível, e a figura vista de costas precisa mostrar o chapéu como tal
- Dol Guldur como colina escura no sul da floresta, com fortaleza e covas/subterrâneos (pits); o prompt diz 'dark fortress on a bare hill', o que é aceitável (Amon Lanc = colina nua), mas faltam as covas
- Mirkwood: trilha estreita, teias grossas e escuras entre as árvores sem bloquear a trilha, luz esverdeada fraca e troncos retorcidos com hera e líquen; o prompt tem só 'black cobwebbed tree trunks'

**Induz ao proibido / contradiz o livro:**
- Cena de noite com lua faz parte da leitura do texto (Gandalf entra sozinho em segredo), mas a combinação 'faint moonlight' com floresta densa não contradiz o livro; porém o prompt não cita o sul (abetos escuros), o que deixa a floresta genérica
- O prompt mantém 'Gandalf the Grey' no título e 'long grey cloak' e 'silver scarf', o que está correto para o período cinzento (TA 2063 e 2850 são antes de Moria)
- Não há induzimento de chapéu cinza: o prompt diz 'tall pointed blue hat', está correto
- Risco de a barba aparecer 'white' e 'visible at the side' sem indicar que o livro dá barba até a cintura: aceitável, é descrição de cor não de tamanho

Prompt original:
```
Gandalf the Grey, a small old man seen from behind, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible, alone and in secret, creeping between black cobwebbed tree trunks of a dark forest at night toward a dark fortress on a bare hill, faint moonlight; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gandalf the Grey, a small old man seen from behind and in profile, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side reaching toward the waist, immense black boots, leaning on a wooden staff, face not visible, alone and in secret, creeping along a narrow forest path between huge gnarled dark tree trunks draped with ivy and lichen, thick dark cobwebs strung between the trunks but not blocking the path, faint greenish light under a dense canopy, dark fir trees in the distance, toward a dark rocky hill crowned by a dark fortress with pits and cellars at its base, a thin black cloud over the hill, faint moonlight; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I092 · corrigir (7/10)

Está certo: Dol Guldur como colina escura com covas no sul da floresta sombria, Gandalf de costas com chapéu azul alto e pontudo, capa cinza, cachecol prateado, barba branca, botas pretas e cajado, sem rosto e sem figura do Necromante, em conformidade com as fichas. O erro é o olho vermelho flamejante, que a ficha de Sauron reserva a Barad-dûr; em Dol Guldur a presença deve ser sombra. O Conselho Branco é só nomeado na narração e não aparece na imagem, então não exige elementos visuais nesta cena.

**Induz ao proibido / contradiz o livro:**
- Brilho vermelho em forma de olho, flamejante, em Dol Guldur: na ficha de Sauron, o Olho de chama vermelha pertence à torre de Barad-dûr, e na Terceira Era em Dol Guldur a presença é sombra viva (Sauron só aparece como escuridão).

Prompt original:
```
Deep in the dark pits beneath a fortress on a hill in a dark forest, Gandalf the Grey, a small old man seen from behind, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible, stands small in a doorway facing a vast darkness where a faint red fiery glow like an eye hangs in the shadow, no figure; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Deep in the dark pits beneath a fortress on a bare dark hill in the southern part of a gloomy Mirkwood forest, with dark fir trees and a black cloud over the hill, Gandalf the Grey, a small old man seen from behind, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible, stands small in a doorway of rough dark stone facing a vast darkness where a shapeless living shadow stirs, no eye, no figure, no flame; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I093 · passa (9/10)

Está certo: Gandalf aparece de costas, com chapéu azul alto e pontudo, capa cinza, cachecol prateado, barba branca, botas pretas e cajado, sem rosto visível, e mais baixo que os outros, como pede a ficha. Saruman de branco à cabeceira e os elfos nobres sentados batem com o Conselho Branco de 2851, em que ele ainda é Saruman the White. Sauron é nomeado na narração, mas não aparece na imagem, o que está correto e não exige ficha de cena.

## Cena I094 · passa (9/10)

Está certo: Saruman de branco à cabeceira como chefe do Conselho (ficha saroumane, fase anterior à traição), o mago cinzento de chapéu azul como Gandalf (ficha gandalf) e os elfos nobres altos, sem close de rosto, como pede a ficha conselho-blanco. Ponto a ajustar: o gesto de silenciar os outros não está no texto, mas não contradiz a narração, que diz que Saruman dissuade os Sábios. Se quiser ser mais fiel, use 'elf lords and ladies', pois Galadriel é mulher.
