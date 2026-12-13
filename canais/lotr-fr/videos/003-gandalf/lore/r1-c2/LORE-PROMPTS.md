# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 60 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.018 · 12/12/2026 21:19 · `tools/lore_check.py prompts`
- Resultado: passa 1 · corrigir 8 · bloqueio 1
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** navios cinzentos (Navios Cinzentos que partem para o Oeste)
- Fichas recomendadas (entidade só de fundo, não bloqueia): Porto Cinzento (cenário do cais), Portos Cinzentos (Mithlond) - cais e navios cinzentos

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I083 | 7 | corrigir | valinor | planície fértil além das montanhas, com campos dourados de trigo e jardins; Valmar (cúpulas de prata, portões de ouro) ou Tirion (muros brancos em terraços), para deixar claro que é Valinor e não uma fortaleza genérica; monte verde diante da cidade; fonte da luz prateada e dourada (Telperion e Laurelin) sem Sol no céu; 'wall of the highest snowy mountains' pode levar a uma muralha de fortaleza escalonada, como Minas Tirith; as Pelóri são montanhas altíssimas com lado de fora negro e liso e coroas de gelo branco; 'dark sea outside the wall' não é descrito no livro; o mar é o Belegaer, sem cor fixa; falta de cidade identificável pode deixar a cena parecer um reino de Elfos genérico, sem as cidades que o livro dá a Valinor |
| I084 | 5 | bloqueio | valar | Valar como silhueta majestosa sem rosto, presentes na cena (ficha valar: luz/silhueta sem rosto); Os cinco enviados são Istari/Magos, não Valar: a narração diz 'cinco vieillards' enviados pelos Valar; a ficha 'istari' não está listada como entidade, mas o livro dá cinco Istari enviados por Manwë (Olórin, Saruman, Radagast, Alatar e Pallando) e a cena não os mostra, então a imagem deve ser de navios, o que é aceitável como transição; Navios cinzentos sem contexto nomeado sugerem o Porto Cinzento, mas o prompt não diz de onde partem nem para onde: falta a Baía de Eldamar e a rota para Valinor; Cena de mar aberto sem Valar pode ser lida como os Valar em forma de navio ou de vela mística, o que não é descrito no livro |
| I085 | 4 | corrigir | cirdan, istari | Chegada dos Istari em momentos separados: o prompt mostra os magos juntos, quando o texto diz que vieram em tempos diferentes e Saruman chegou sozinho e primeiro; Saruman de cabelo negro (raven hair) na chegada e vestido de branco; o prompt não descreve ele; Azuis (sea-blue) e Radagast (castanho-terra) não aparecem como pedem as cores; o prompt mostra só um homem cinzento; Gandalf como o menor, mais velho na aparência, de cinza e com cajado; o prompt não diz que ele é o menor nem menciona o cajado; Narração diz 'um seul témoin' e 'le plus grand des esprits' mas o prompt não mostra a hierarquia (Gandalf deveria ser o menor e não o mais alto); Cena mostra um único mago desembarcando com Círdan, contrariando chegadas separadas e 'came alone' (Saruman primeiro e sozinho); Gandalf descrito como 'small grey-cloaked old man' mas a ficha pede que ele seja o menor e não o único mago presente; sem a presença dos outros o prompt não é fiel ao momento; Círdan 'standing very tall' está correto, mas o prompt não cita a barba longa de forma visível acima do rosto; aceitável, sem ênfase no close |
| I086 | 5 | corrigir | cirdan, gandalf, mithlond, narya | Ambiente dos Portos Cinzentos (porto élfico à beira de braço de mar longo e estreito, com montanhas ao redor, luz de crepúsculo/outono, paleta cinza-prateada); Narya de pedra vermelha (rubi) visível: a cena mostra a entrega, então o anel deve ser descrito como anel com pedra vermelha 'red as fire' ao ser passado; Gandalf do Hobbit/SdA cinzento: chapéu azul alto e pontudo, capa cinza longa, cachecol prateado, barba branca longa (o prompt diz apenas 'aged grey-cloaked figure'); se for Gandalf de TA 1000 ainda cinzento, deve ser descrito como tal; Círdan com barba longa e prateada, muito alto e velho, com olhos brilhantes; o prompt já cobre parcialmente; 'Small aged grey-cloaked figure' sem chapéu azul deixa Gandalf cinzento genérico, e a cena pode ser lida como Gandalf de chapéu cinza do filme; 'Nothing visible in the hand' contradiz a narração de que Círdan entrega algo (o anel); a cena é a entrega, então o objeto deve estar visível na mão de Círdan ou no gesto de passagem; Narração 'Il regarde le dernier arrivé' e 'le plus grand et le plus sage' pedem que o vieiro pareça menor e de fato sábio; sem isso a cena fica ambígua sobre quem é o personagem |
| I087 | 7 | corrigir | cirdan, gandalf, narya | A cena não indica quem entrega o anel. A narração pede Círdan (alto, de barba longa, grisalho e velho, ficha cirdan), mas as duas mãos não o identificam; convém sugerir a mão mais alta e envelhecida dele.; Narya é a pedra vermelha 'red as fire' (ficha narya). Como o anel está oculto, basta um lampejo vermelho discreto na pedra, se aparecer; o prompt atual não mostra nada disso.; 'Warm light escaping between the fingers' sugere brilho de fogo saindo do anel. A ficha narya proíbe raios ou chamas saindo dele; a pedra deve ser lida como rubi, não como brasa. |
| I088 | 7 | corrigir | gandalf, istari | Gandalf com chapéu azul alto e pontudo (o prompt diz 'tall pointed blue hat', correto, mas a ficha exige o azul visível; ok) e cachecol prateado (presente); falta indicar sobrancelhas espessas e barba branca longa visíveis, mesmo de costas o cenário pede a cintura da barba só se visível de perfil; Narrativa do N082 sugere que ele usa o anel abertamente na cena, o que contradiz a ficha (Narya mantido em segredo até os Portos); o prompt não mostra o anel, portanto ok, mas a cena não deve sugerir uso ostensivo; Cena de 'partida' de porto em direção a colinas verdes não é contradita pelo livro, mas o texto N082 trata de Narya, que Gandalf só usa abertamente nos Portos: o prompt não deve destacar nenhum anel |
| I089 | 8 | passa | dol-guldur, mirkwood, sauron | — |
| I090 | 5 | corrigir | dol-guldur, mirkwood, sauron | Colina escura e nua no sul da floresta, com a fortaleza de Dol Guldur (Amon Lanc, 'colina nua') visível, não apenas a floresta; Escuridão sob a copa com luz esverdeada fraca, troncos enormes e retorcidos, hera e líquen, folhas escuras; Trilha estreita (a trilha dos Elfos) que não é bloqueada pelas teias; Menção ou indício de covas/subterrâneos e da presença sombria do Necromante (sombra ou escuridão viva, sem figura com rosto); O prompt diz 'faint path' sem indicar que a trilha deve estar livre; as teias 'thick cobwebs between them' podem bloquear a trilha élfica, o que contraria a ficha de mirkwood; 'Almost no light' e 'oppressive' estão ok, mas a cena não mostra Dol Guldur, que é o foco da narração; a floresta sozinha não cumpre o obrigatório da ficha dol-guldur; A narração diz que a Grande Floresta é 'Grand'Peur' no sul; o prompt não indica o sul nem a colina, então a cena não é fiel ao texto |
| I091 | 7 | corrigir | dol-guldur, gandalf, mirkwood | Chapéu alto e pontudo AZUL (o prompt diz 'blue', ok), mas falta explicitar capa longa cinza e cachecol prateado como visíveis, já presentes; sem falta grave no figurino; Dol Guldur como colina escura no sul da floresta sombria, com fortaleza e covas/subterrâneos: o prompt diz 'dark fortress on a bare hill', o que cobre parcialmente, mas não menciona a floresta sombria do sul nem os subterrâneos; Mirkwood: escuridão sob a copa, troncos retorcidos, hera e teias fora da trilha: o prompt fala de troncos negros, mas sem descrever essas marcas; Cena noturna de Gandalf sozinho 'creeping' com figura de costas: aceitável, mas o prompt não impede luz de lua clara demais e árvores que lembrem floresta ensolarada; a palavra 'faint moonlight' ajuda |
| I092 | 6 | corrigir | conseil-blanc, dol-guldur, gandalf, sauron | Dol Guldur como colina escura no sul da floresta sombria (Mirkwood), com árvores escuras; o prompt mostra só um castelo preto genérico, sem a colina nem a floresta; Gandalf cinzento visível com chapéu azul alto e pontudo, capa cinza, cachecol prateado, barba branca longa e botas pretas (o prompt tem isso, mas sem a colina e a floresta o lugar não é identificável); Se a cena for ilustrar também o Conselho Branco citado na narração, faltam Elrond, Galadriel e Círdan e Saruman de branco à cabeceira; o prompt não mostra o conselho; Olho de chama vermelha no escuro: pela ficha, o Olho é o símbolo de Barad-dûr na Terceira Era; em Dol Guldur o Necromante é só presença de sombra e medo, sem olho; Gandalf de costas num vão sem a colina e a floresta pode ser lido como cena de qualquer castelo gótico, o que a ficha proíbe para Dol Guldur |

## Cena I083 · corrigir (7/10)

Está certo o enquadramento de uma terra luminosa atrás de uma cordilheira altíssima, com luz prateada e dourada coerente com a época das Árvores e sem close de rosto. Falta o que a ficha de Valinor torna obrigatório: a planície fértil além das Pelóri, os campos dourados e uma cidade reconhecível (Valmar ou Tirion), sem as cidades brancas escalonadas que o canal proíbe. A narração (os Valar tentando guardar e isolar os Elfos) pede a muralha das Pelóri como barreira, e isso pode ficar.

**Falta do obrigatório:**
- planície fértil além das montanhas, com campos dourados de trigo e jardins
- Valmar (cúpulas de prata, portões de ouro) ou Tirion (muros brancos em terraços), para deixar claro que é Valinor e não uma fortaleza genérica
- monte verde diante da cidade
- fonte da luz prateada e dourada (Telperion e Laurelin) sem Sol no céu

**Induz ao proibido / contradiz o livro:**
- 'wall of the highest snowy mountains' pode levar a uma muralha de fortaleza escalonada, como Minas Tirith; as Pelóri são montanhas altíssimas com lado de fora negro e liso e coroas de gelo branco
- 'dark sea outside the wall' não é descrito no livro; o mar é o Belegaer, sem cor fixa
- falta de cidade identificável pode deixar a cena parecer um reino de Elfos genérico, sem as cidades que o livro dá a Valinor

Prompt original:
```
Elves dwelling in a radiant land behind an immense wall of the highest snowy mountains, bathed in silver and golden light, the dark sea outside the wall, seen from far above; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Elves dwelling in the radiant land of Valinor, beyond the immense wall of the Pelori, the highest mountains, their peaks crowned with white ice and their outer faces dark and smooth as cliffs; inside the wall, a fertile plain of golden wheat and green gardens, a green mound before the golden gates of the city of Valmar, its silver domes gleaming; the light of the Two Trees, silver from one and gold from the other, bathes the land with no sun or moon in the sky; the dark Belegaer sea seen far beyond the mountains, seen from far above; figures small and distant, seen from behind or in profile; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I084 · bloqueio (5/10)

O prompt está em estilo fiel (sem rosto, sem texto, pintura romântica) e a ideia de cinco navios cinzentos navegando para o leste é coerente com a narração, mas o texto é sobre os Valar, que a imagem não mostra e não descreve. Os navios não têm ficha; o livro os situa no Porto Cinzento, rumo ao Oeste (Valinor), e não ao leste, o que contradiz a direção do prompt.

**Falta do obrigatório:**
- Valar como silhueta majestosa sem rosto, presentes na cena (ficha valar: luz/silhueta sem rosto)
- Os cinco enviados são Istari/Magos, não Valar: a narração diz 'cinco vieillards' enviados pelos Valar; a ficha 'istari' não está listada como entidade, mas o livro dá cinco Istari enviados por Manwë (Olórin, Saruman, Radagast, Alatar e Pallando) e a cena não os mostra, então a imagem deve ser de navios, o que é aceitável como transição

**Induz ao proibido / contradiz o livro:**
- Navios cinzentos sem contexto nomeado sugerem o Porto Cinzento, mas o prompt não diz de onde partem nem para onde: falta a Baía de Eldamar e a rota para Valinor
- Cena de mar aberto sem Valar pode ser lida como os Valar em forma de navio ou de vela mística, o que não é descrito no livro

**Sem ficha:** navios cinzentos (Navios Cinzentos que partem para o Oeste)

Prompt original:
```
Five small grey ships sailing east across a wide calm sea at dawn, far apart from one another at different distances, each alone; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Five small grey ships with pale sails sailing west across a wide calm sea at dawn, toward a distant pale line of light on the horizon, far apart from one another at different distances, each alone; in the far sky above the horizon a faint silhouette of a majestic figure without a face, shaped of light, watching from afar; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I085 · corrigir (4/10)

Círdan está bem descrito: muito alto, velho, barba longa, cinza, de costas ou de perfil, sem rosto em close, o que cumpre a ficha. Porém a cena mostra um único mago com Círdan no cais, enquanto o texto (Unfinished Tales, 'The Istari') diz que os cinco chegaram em momentos diferentes, Saruman sozinho e primeiro, e que a vinda deles foi conhecida apenas por Círdan, que viu os desembarques. Corrigir para mostrar Círdan observando uma chegada solitária, com os Istari ainda não todos presentes, e descrever as cores e a forma de cada mago.

**Falta do obrigatório:**
- Chegada dos Istari em momentos separados: o prompt mostra os magos juntos, quando o texto diz que vieram em tempos diferentes e Saruman chegou sozinho e primeiro
- Saruman de cabelo negro (raven hair) na chegada e vestido de branco; o prompt não descreve ele
- Azuis (sea-blue) e Radagast (castanho-terra) não aparecem como pedem as cores; o prompt mostra só um homem cinzento
- Gandalf como o menor, mais velho na aparência, de cinza e com cajado; o prompt não diz que ele é o menor nem menciona o cajado
- Narração diz 'um seul témoin' e 'le plus grand des esprits' mas o prompt não mostra a hierarquia (Gandalf deveria ser o menor e não o mais alto)

**Induz ao proibido / contradiz o livro:**
- Cena mostra um único mago desembarcando com Círdan, contrariando chegadas separadas e 'came alone' (Saruman primeiro e sozinho)
- Gandalf descrito como 'small grey-cloaked old man' mas a ficha pede que ele seja o menor e não o único mago presente; sem a presença dos outros o prompt não é fiel ao momento
- Círdan 'standing very tall' está correto, mas o prompt não cita a barba longa de forma visível acima do rosto; aceitável, sem ênfase no close

**Sem ficha:** Portos Cinzentos (Mithlond) - cais e navios cinzentos (fundo)

Prompt original:
```
Círdan the Shipwright, a very tall and very old Elf lord in grey robes with a long silver beard, seen from behind or in far profile, face not visible, standing very tall on the end of a grey stone quay, gazing at a small grey-cloaked old man before him, grey ships behind them, silver morning light; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Círdan the Shipwright, a very tall and very old Elf lord with a long grey beard and grey robes, seen from behind or in far profile with his face not visible, standing at the end of a grey stone quay of the Grey Havens, watching a single solitary stranger in white robes with long raven-black hair step from a small boat onto the quay, the arrival happening alone at first light; grey-blue sea and tall white-sailed ships behind them, silver morning light on the water; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I086 · corrigir (5/10)

Acertos: Círdan é descrito como elfo muito alto, velho, de barba longa e cinza, sem close de rosto, e a cena se passa em cais cinzento, fiel a Mithlond. Erros: o prompt não descreve o ambiente dos Portos (firth com montanhas), não mostra Narya com pedra vermelha e não dá ao Gandalf cinzento o chapéu azul do livro (ficha gandalf); a frase 'nothing visible in the hand' esvazia a entrega que a narração pede.

**Falta do obrigatório:**
- Ambiente dos Portos Cinzentos (porto élfico à beira de braço de mar longo e estreito, com montanhas ao redor, luz de crepúsculo/outono, paleta cinza-prateada)
- Narya de pedra vermelha (rubi) visível: a cena mostra a entrega, então o anel deve ser descrito como anel com pedra vermelha 'red as fire' ao ser passado
- Gandalf do Hobbit/SdA cinzento: chapéu azul alto e pontudo, capa cinza longa, cachecol prateado, barba branca longa (o prompt diz apenas 'aged grey-cloaked figure'); se for Gandalf de TA 1000 ainda cinzento, deve ser descrito como tal
- Círdan com barba longa e prateada, muito alto e velho, com olhos brilhantes; o prompt já cobre parcialmente

**Induz ao proibido / contradiz o livro:**
- 'Small aged grey-cloaked figure' sem chapéu azul deixa Gandalf cinzento genérico, e a cena pode ser lida como Gandalf de chapéu cinza do filme
- 'Nothing visible in the hand' contradiz a narração de que Círdan entrega algo (o anel); a cena é a entrega, então o objeto deve estar visível na mão de Círdan ou no gesto de passagem
- Narração 'Il regarde le dernier arrivé' e 'le plus grand et le plus sage' pedem que o vieiro pareça menor e de fato sábio; sem isso a cena fica ambígua sobre quem é o personagem

Prompt original:
```
On a grey quay, Círdan the Shipwright, a very tall and very old Elf lord in grey robes with a long silver beard, seen from behind or in far profile, face not visible holds out his closed hand to a small aged grey-cloaked figure with a staff, nothing visible in the hand, both seen in far profile; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
On a grey quay of the Grey Havens, at dusk in autumn, a long narrow grey firth behind with bare grey mountains rising around it, muted silver and slate colours; Círdan the Shipwright, a very tall and very old Elf lord with a long silver-grey beard and a grey robe, seen from behind or in far profile, face not visible, stands and holds out his closed hand over a small aged figure in a long grey cloak, tall pointed blue hat, silver scarf and a staff, the figure seen in far profile, face not visible; a small red stone glints on the ring between them as it is passed; no close-up of any face; romantic 19th-century oil painting, illustration générée, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I087 · corrigir (7/10)

Acerta o cinzento de Gandalf na entrega de c. TA 1000 (ficha gandalf, 'grey-clad'), o segredo do anel (ficha narya, 'kept it ever secret') e o plano fechado sem rosto. Falha ao não indicar Círdan como o doador, que a narração implica, e ao sugerir luz de fogo entre os dedos, o que a ficha narya proíbe.

**Falta do obrigatório:**
- A cena não indica quem entrega o anel. A narração pede Círdan (alto, de barba longa, grisalho e velho, ficha cirdan), mas as duas mãos não o identificam; convém sugerir a mão mais alta e envelhecida dele.
- Narya é a pedra vermelha 'red as fire' (ficha narya). Como o anel está oculto, basta um lampejo vermelho discreto na pedra, se aparecer; o prompt atual não mostra nada disso.

**Induz ao proibido / contradiz o livro:**
- 'Warm light escaping between the fingers' sugere brilho de fogo saindo do anel. A ficha narya proíbe raios ou chamas saindo dele; a pedra deve ser lida como rubi, não como brasa.

Prompt original:
```
Two hands in grey sleeves, one old and one older, meeting as one closes over a small hidden object, a faint warm light escaping between the fingers, nothing visible inside; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Two weathered hands in long grey sleeves meeting at the moment one closes over a small ring hidden in the palm: the giver's hand is long, slender and very old, with elven fingers, the receiver's is older and grey-clad, the fingers closing gently; the ring is not visible, only a faint dark-red glint of a stone at the seam of the fingers, no light spilling and no flames; dim grey-blue dusk over a grey harbour with a white ship's mast far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I088 · corrigir (7/10)

O figurino cinzento está correto (chapéu azul alto e pontudo, capa cinza, cachecol prateado, botas pretas, cajado), e a cena de costas evita close de rosto. A ficha pede que Narya não seja exibido em destaque antes do fim, e o prompt está fiel nesse ponto; porém a descrição da pose 'uma mão fechada' pode sugerir o anel e deve ser deixada neutra, e a barba branca longa precisa ficar visível para não virar um mago genérico.

**Falta do obrigatório:**
- Gandalf com chapéu azul alto e pontudo (o prompt diz 'tall pointed blue hat', correto, mas a ficha exige o azul visível; ok) e cachecol prateado (presente); falta indicar sobrancelhas espessas e barba branca longa visíveis, mesmo de costas o cenário pede a cintura da barba só se visível de perfil

**Induz ao proibido / contradiz o livro:**
- Narrativa do N082 sugere que ele usa o anel abertamente na cena, o que contradiz a ficha (Narya mantido em segredo até os Portos); o prompt não mostra o anel, portanto ok, mas a cena não deve sugerir uso ostensivo
- Cena de 'partida' de porto em direção a colinas verdes não é contradita pelo livro, mas o texto N082 trata de Narya, que Gandalf só usa abertamente nos Portos: o prompt não deve destacar nenhum anel

**Sem ficha:** Porto Cinzento (cenário do cais) (fundo)

Prompt original:
```
Gandalf the Grey, an old man with a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard and immense black boots, leaning on a wooden staff, seen small and from behind, face not visible, walking away from a grey harbour up a road into green hills, one hand closed at his side; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gandalf the Grey seen small and from behind, face not visible, a tall pointed blue hat with a wide brim, a long grey cloak, a silver scarf, a long white beard falling below the waist visible at his side, immense black boots, leaning on a wooden staff, walking away from a grey stone harbour with moored ships up a winding road into green hills under soft dawn light; no ring visible, no glowing stone, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I089 · passa (8/10)

Certo: a fortaleza sobre colina nua e sem árvores, cercada de floresta escura e com teias, segue a ficha de Dol Guldur (Amon Lanc, colina nua) e de Mirkwood no sul. A presença de Sauron como Necromante aparece só como nuvem escura sobre a fortaleza, o que cumpre o obrigatório da Terceira Era. Não há rosto, armadura de filme nem Olho com chifres. Ressalva: as covas e subterrâneos não aparecem de longe, mas a cena não exige isso.

## Cena I090 · corrigir (5/10)

O prompt acerta a escuridão, os esquilos negros, as teias e a ausência de rosto, conforme a ficha de mirkwood. Falta a colina escura de Dol Guldur no sul da floresta (ficha dol-guldur), que é o assunto da narração N084, e o prompt deve evitar teias sobre a trilha élfica. A presença de Sauron deve aparecer só como sombra, sem figura, conforme a ficha sauron.

**Falta do obrigatório:**
- Colina escura e nua no sul da floresta, com a fortaleza de Dol Guldur (Amon Lanc, 'colina nua') visível, não apenas a floresta
- Escuridão sob a copa com luz esverdeada fraca, troncos enormes e retorcidos, hera e líquen, folhas escuras
- Trilha estreita (a trilha dos Elfos) que não é bloqueada pelas teias
- Menção ou indício de covas/subterrâneos e da presença sombria do Necromante (sombra ou escuridão viva, sem figura com rosto)

**Induz ao proibido / contradiz o livro:**
- O prompt diz 'faint path' sem indicar que a trilha deve estar livre; as teias 'thick cobwebs between them' podem bloquear a trilha élfica, o que contraria a ficha de mirkwood
- 'Almost no light' e 'oppressive' estão ok, mas a cena não mostra Dol Guldur, que é o foco da narração; a floresta sozinha não cumpre o obrigatório da ficha dol-guldur
- A narração diz que a Grande Floresta é 'Grand'Peur' no sul; o prompt não indica o sul nem a colina, então a cena não é fiel ao texto

Prompt original:
```
Deep inside a dark, oppressive forest: huge black-trunked trees, thick cobwebs between them, black squirrels, a faint path, almost no light; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Deep inside the southern part of a dark, oppressive forest (Mirkwood): enormous gnarled black-trunked trees with ivy and lichen, dark leaves, a faint narrow path kept clear through the undergrowth, thick dark cobwebs only at the edges of the trees and never across the path, black squirrels, almost no light, greenish dim glow under the canopy; in the distance, beyond the trees, a bare dark rocky hill (Dol Guldur, Hill of Sorcery) with a shadowy fortress and dark pits at its base under a black cloud, a living darkness at the summit with no figure visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I091 · corrigir (7/10)

Gandalf está bem descrito pelo figurino do Hobbit (chapéu azul, cachecol prateado, botas enormes, de costas, sem rosto), e a cena de retorno em segredo é fiel à narração. Falta descrever Dol Guldur como colina escura com fortaleza e covas e a floresta sombria de Mirkwood com teias e hera, conforme a ficha. A narração diz 'vers l'an deux mille soixante-trois' e 2850, sem contradição com o prompt.

**Falta do obrigatório:**
- Chapéu alto e pontudo AZUL (o prompt diz 'blue', ok), mas falta explicitar capa longa cinza e cachecol prateado como visíveis, já presentes; sem falta grave no figurino
- Dol Guldur como colina escura no sul da floresta sombria, com fortaleza e covas/subterrâneos: o prompt diz 'dark fortress on a bare hill', o que cobre parcialmente, mas não menciona a floresta sombria do sul nem os subterrâneos
- Mirkwood: escuridão sob a copa, troncos retorcidos, hera e teias fora da trilha: o prompt fala de troncos negros, mas sem descrever essas marcas

**Induz ao proibido / contradiz o livro:**
- Cena noturna de Gandalf sozinho 'creeping' com figura de costas: aceitável, mas o prompt não impede luz de lua clara demais e árvores que lembrem floresta ensolarada; a palavra 'faint moonlight' ajuda

Prompt original:
```
Gandalf the Grey, an old man with a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard and immense black boots, leaning on a wooden staff, seen small and from behind, face not visible, alone and in secret, creeping between black tree trunks at night toward a dark fortress on a bare hill, faint moonlight; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gandalf the Grey, an old man with a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard and immense black boots, leaning on a wooden staff, seen small and from behind, face not visible, alone and in secret, creeping along a narrow elven path between huge gnarled dark tree trunks covered with ivy and lichen, faint greenish light under the dark canopy, black cobwebs hanging between trees but not across the path, toward a dark fortress with pits and underground passages on a bare stony hill at the southern edge of the dark forest, dark fir trees around the hill, a heavy black cloud over the fortress, faint moonlight; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I092 · corrigir (6/10)

Acerta o figurino do Gandalf cinzento (chapéu azul, capa cinza, cachecol prateado, barba branca, botas pretas), a figura pequena de costas e a ausência de rosto. Erra ao pôr um olho flamejante vermelho em Dol Guldur, que a ficha reserva ao Olho de Barad-dûr, e ao não situar a fortaleza numa colina escura no sul de Mirkwood. A narração também cita o Conselho Branco, que o prompt não mostra.

**Falta do obrigatório:**
- Dol Guldur como colina escura no sul da floresta sombria (Mirkwood), com árvores escuras; o prompt mostra só um castelo preto genérico, sem a colina nem a floresta
- Gandalf cinzento visível com chapéu azul alto e pontudo, capa cinza, cachecol prateado, barba branca longa e botas pretas (o prompt tem isso, mas sem a colina e a floresta o lugar não é identificável)
- Se a cena for ilustrar também o Conselho Branco citado na narração, faltam Elrond, Galadriel e Círdan e Saruman de branco à cabeceira; o prompt não mostra o conselho

**Induz ao proibido / contradiz o livro:**
- Olho de chama vermelha no escuro: pela ficha, o Olho é o símbolo de Barad-dûr na Terceira Era; em Dol Guldur o Necromante é só presença de sombra e medo, sem olho
- Gandalf de costas num vão sem a colina e a floresta pode ser lido como cena de qualquer castelo gótico, o que a ficha proíbe para Dol Guldur

Prompt original:
```
In the dark vaulted halls of a black fortress, Gandalf the Grey, an old man with a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard and immense black boots, leaning on a wooden staff, seen small and from behind, face not visible stands small in a doorway, facing a vast darkness where a faint red fiery glow like an eye hangs in the shadow, no figure; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Dark halls of Dol Guldur, the Hill of Sorcery on a dark hill in the southern part of Mirkwood, under gnarled black trees and drifting threads of pale webs. Inside, a low arched doorway of heavy dark carved stone opens onto a vast, cold darkness of underground pits and vaulted halls. Gandalf the Grey stands small in the doorway, seen from behind, face not visible: a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard hanging down, immense black boots, leaning on a wooden staff. Faint cold light comes from the doorway; the deep darkness beyond holds only a sense of shadow and menace, with no figure and no eye visible. No close-up of any face; romantic 19th-century oil painting, dramatic chiaroscuro, no text, no letters, no frame, no blood, no film or actor likeness.”}
```
