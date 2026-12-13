# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-sonnet-5-5` (API) · custo US$ 0.184 · 12/12/2026 21:39 · `tools/lore_check.py prompts`
- Resultado: passa 2 · corrigir 4 · bloqueio 1
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Dol Guldur
- Fichas recomendadas (entidade só de fundo, não bloqueia): Mirkwood (floresta a leste, como fundo), Montanhas Sombrias (Misty Mountains, ao longe a oeste)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I085 | 7 | corrigir | cirdan, elfes, gandalf, istari, mithlond | Gandalf: sobrancelhas espessas, cachecol prateado, barba branca longa, capa cinza, botas pretas (só há chapéu azul, cajado e capa); Gandalf: aparência a menor e mais velha, menos alto que Círdan (a escala está implícita mas não explícita); Istari: chegada por mar, do Oeste, em navio, a pé no cais, sem os outros magos juntos; Círdan: olhos brilhantes como estrelas (não visíveis por estar de costas; descrever o brilho no olhar é impossível, aceitável de perfil); Mithlond: montanhas ao redor, luz de outono, grey ships (já presentes); falta o navio que trouxe Gandalf; Narração fala de 'les mages' desembarcando juntos, mas a cena deve mostrar apenas Gandalf chegando sozinho (chegadas separadas); Círdan com 'grey robes' sem diferenciar do conjunto cinza; risco de visual padrão de elfo; Luz 'silver morning' e paisagem toda cinza: aceitável, mas sem indicar a chegada pelo mar |
| I086 | 8 | passa | cirdan, elfes, gandalf, mithlond, narya | — |
| I087 | 6 | corrigir | cirdan, gandalf, narya | Mãos identificáveis de Círdan (alto, velho, barbado) e de Gandalf cinzento, sem rosto, com Narya com pedra vermelha 'red as fire'; Cenário dos Portos Cinzentos, com o mar e o navio branco, para situar a entrega (c. TA 1000); Luz quente saindo entre os dedos sugere um anel brilhando/poder ativo; a ficha de Narya proíbe anel brilhando ou raios de fogo, e o poder dele é só reacender corações e dar força contra o cansaço; Nada descreve a pedra vermelha; o objeto fica oculto e sem identidade, e o gerador pode inventar um anel de ouro liso que lembra o Um Anel; 'Duas mãos em mangas cinza, uma velha e outra mais velha' não distingue Círdan de Gandalf e não ancora a cena nos Portos |
| I088 | 5 | corrigir | gandalf, istari, mithlond, narya | Gandalf de branco, de pé ao lado de um grande cavalo cinzento (Scadufax), com Narya de pedra vermelha visível na mão (cena da partida, 3021); navio branco atracado no cais; Círdan alto, velho, de barba longa, recebendo no cais; porto à beira de um firth longo e estreito com montanhas ao redor; luz de crepúsculo de outono, tom melancólico; Gandalf cinzento (chapéu azul, capa cinza) deixando os Portos Cinzentos: a ficha proíbe o Gandalf cinzento depois de Moria; na partida de 3021 ele é o Branco; 'um punho fechado, sem anel visível' contradiz o livro: nos Portos Gray ele usa Narya abertamente, com a pedra vermelha à vista; amanhecer cinza e baixo: a partida é ao crepúsculo de outono; o céu da ficha é de fim de tarde; a imagem mostra Gandalf subindo a estrada rumo às colinas, e não embarcando: no livro ele parte pelo mar no navio branco |
| I090 | 8 | passa | dol-guldur, mirkwood, sauron | — |
| I092 | 6 | bloqueio | conseil-blanc, gandalf, mirkwood, sauron | Mirkwood do sul: colina pedregosa (não só 'bare dark hill'), abetos escuros e nuvem negra descritos, mas sem a atmosfera de fortaleza de feitiçaria; Gandalf: sobrancelhas espessas saindo além da aba do chapéu (só de costas, pouco visível), cajado e figura pequena já presentes; Sauron: presença como sombra/escuridão viva, com textura e sem forma definida; 'no eye, no figure, no flame' é apenas negativa, mas 'doorway of rough dark stone facing a vast darkness' pode levar a um portal genérico de filme; falta descrever que a sombra é a presença de Sauron e não uma criatura; 'long white beard visible at the side' em figura vista de costas é contraditório, mas aceitável; o risco é o gerador mostrar o rosto; A narração menciona o Conselho Branco 'no ano seguinte', mas a cena é a descoberta em Dol Guldur (2850); o Conselho não aparece, o que está correto e não deve ser inserido |
| I095 | 6 | corrigir | anduin, champs-aux-iris, saroumane | Saruman: cabelo e barba brancos com mechas negras perto dos lábios e das orelhas (não branco puro); rosto longo, testa alta; Saruman: no livro ele vigia por meio de agentes, e a ficha diz que, se aparecer, é de longe; aqui ele está em primeiro plano 'em pé numa elevação' (aceitável só se pequeno e distante); Anduin: floresta escura a leste e montanhas a oeste descritas em termos de Mirkwood/Misty Mountains (picos agudos); Robes brancos lisos e cabelo/barba longos totalmente brancos: lembram o figurino do filme (Christopher Lee), contra a ficha; Saruman destacado como figura central em vez de observador distante, em tensão com 'se aparecer, de longe' |

## Cena I085 · corrigir (7/10)

O prompt acerta Círdan (muito alto, velho, barba longa, de costas) e o porto cinza em firth cercado de colinas, além do chapéu azul de Gandalf. Falta descrever Gandalf completo conforme a ficha (cachecol prateado, barba branca, sobrancelhas, botas), mostrá-lo recém-desembarcado por mar, sozinho e menor que Círdan, para respeitar as chegadas separadas dos Istari.

**Falta do obrigatório:**
- Gandalf: sobrancelhas espessas, cachecol prateado, barba branca longa, capa cinza, botas pretas (só há chapéu azul, cajado e capa)
- Gandalf: aparência a menor e mais velha, menos alto que Círdan (a escala está implícita mas não explícita)
- Istari: chegada por mar, do Oeste, em navio, a pé no cais, sem os outros magos juntos
- Círdan: olhos brilhantes como estrelas (não visíveis por estar de costas; descrever o brilho no olhar é impossível, aceitável de perfil)
- Mithlond: montanhas ao redor, luz de outono, grey ships (já presentes); falta o navio que trouxe Gandalf

**Induz ao proibido / contradiz o livro:**
- Narração fala de 'les mages' desembarcando juntos, mas a cena deve mostrar apenas Gandalf chegando sozinho (chegadas separadas)
- Círdan com 'grey robes' sem diferenciar do conjunto cinza; risco de visual padrão de elfo
- Luz 'silver morning' e paisagem toda cinza: aceitável, mas sem indicar a chegada pelo mar

Prompt original:
```
Círdan the Shipwright, a very tall and very old Elf lord in grey robes with a long silver beard, seen from behind or in far profile, face not visible, standing very tall at the end of the Grey Havens: a grey stone quay at the head of a long narrow firth enclosed by grey hills, grey ships, pale grey-silver light, gazing at Gandalf on his arrival, a small aged grey-cloaked old man with a tall pointed blue hat and a staff before him, silver morning light; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting: at the head of a long narrow grey firth enclosed by grey hills, a grey stone quay of the Grey Havens in pale silver morning light, low grey stone houses and several slender grey elven ships at anchor. In the foreground stands Círdan the Shipwright, a very tall, very old Elf lord in long grey robes with a long silver beard, seen from behind in far profile, face not visible, looking down at a single small figure who has just landed alone from a small ship drawn up at the quay steps: Gandalf the Grey, an aged, noticeably shorter old man in a long grey cloak, a silver scarf, a long white beard falling over his chest, bushy eyebrows jutting beyond the brim of a tall pointed blue hat, huge black boots, leaning on a plain wooden staff. No other wizards present, only the two of them on the quay. Calm, solemn mood, soft mist on the water, no displays of power; no close-up of any face; no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I086 · passa (8/10)

A cena da entrega de c. TA 1000 está fiel às fichas. Círdan é alto, velho e barbado (ficha cirdan). Gandalf aparece como o Cinzento, com chapéu azul pontudo, capa cinza e cajado, e não de branco. Mithlond tem firth estreito, colinas cinzentas, navios cinzentos e luz prateada. Narya não aparece, com a mão fechada, o que respeita a ficha narya e a nota N080/N121. Como Círdan era alto e Gandalf mais baixo e velho, as proporções também batem. Falta apenas explicitar a barba branca de Gandalf e os olhos brilhantes de Círdan, mas o prompt pede perfil e rostos ocultos, então isso é opcional.

## Cena I087 · corrigir (6/10)

A ideia de uma entrega discreta de mãos, sem rostos, serve ao estilo do canal e à fidelidade (Narya é dado em segredo a Gandalf cinzento nos Portos). Mas o prompt só sugere uma luz mágica e não mostra a pedra vermelha obrigatória nem os Portos, e o brilho quente contraria a ficha, que diz que Narya não brilha nem solta fogo. Corrijo para um anel de pedra vermelha pousando na mão de Gandalf, sem brilho.

**Falta do obrigatório:**
- Mãos identificáveis de Círdan (alto, velho, barbado) e de Gandalf cinzento, sem rosto, com Narya com pedra vermelha 'red as fire'
- Cenário dos Portos Cinzentos, com o mar e o navio branco, para situar a entrega (c. TA 1000)

**Induz ao proibido / contradiz o livro:**
- Luz quente saindo entre os dedos sugere um anel brilhando/poder ativo; a ficha de Narya proíbe anel brilhando ou raios de fogo, e o poder dele é só reacender corações e dar força contra o cansaço
- Nada descreve a pedra vermelha; o objeto fica oculto e sem identidade, e o gerador pode inventar um anel de ouro liso que lembra o Um Anel
- 'Duas mãos em mangas cinza, uma velha e outra mais velha' não distingue Círdan de Gandalf e não ancora a cena nos Portos

Prompt original:
```
Two hands in grey sleeves, one old and one older, meeting as one closes over a small hidden object, a faint warm light escaping between the fingers, nothing visible inside; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, dusk at the Grey Havens: in the foreground, the long-fingered hand of a very tall, old Elf with a long grey beard (seen only from the shoulder down, in a grey-silver robe, face out of frame) places a slender ring into the weathered hand of an old man in a long grey cloak with a silver scarf and a white beard (seen from behind and from the side, tall pointed blue hat with a broad brim, face hidden by the hat brim, leaning on a staff). The ring has a plain band and a single deep red ruby, red as fire, as a small ordinary jewel with no glow and no flames, no rays of light from it. Behind them, soft out-of-focus: a quiet grey harbour with pale stone quays at the head of a long gulf, calm sea, a white ship moored, misty evening sky. No close-up of any face, no film or actor likeness, no text, no letters, no frame, no blood
```

## Cena I088 · corrigir (5/10)

O figurino do Gandalf cinzento está fiel à ficha do Hobbit, mas a cena é a partida dos Portos em 3021, onde a ficha de Mithlond exige Gandalf de branco, de pé ao lado de Scadufax, com Narya vermelho visível e o navio branco. O prompt original também tem a hora errada (amanhecer) e esconde o anel, o que contradiz RotK VI cap. 9. A narração fala do anel e de nunca usá-lo para dominar, então o anel visível reforça o sentido; usei o momento da partida, em que ele o usa abertamente.

**Falta do obrigatório:**
- Gandalf de branco, de pé ao lado de um grande cavalo cinzento (Scadufax), com Narya de pedra vermelha visível na mão (cena da partida, 3021)
- navio branco atracado no cais
- Círdan alto, velho, de barba longa, recebendo no cais
- porto à beira de um firth longo e estreito com montanhas ao redor
- luz de crepúsculo de outono, tom melancólico

**Induz ao proibido / contradiz o livro:**
- Gandalf cinzento (chapéu azul, capa cinza) deixando os Portos Cinzentos: a ficha proíbe o Gandalf cinzento depois de Moria; na partida de 3021 ele é o Branco
- 'um punho fechado, sem anel visível' contradiz o livro: nos Portos Gray ele usa Narya abertamente, com a pedra vermelha à vista
- amanhecer cinza e baixo: a partida é ao crepúsculo de outono; o céu da ficha é de fim de tarde
- a imagem mostra Gandalf subindo a estrada rumo às colinas, e não embarcando: no livro ele parte pelo mar no navio branco

Prompt original:
```
Gandalf the Grey, a small old man seen from behind and in profile, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a plain wooden staff, face not visible, walking away from the Grey Havens along a pale grey stone quay with grey-sailed ships at anchor, then up a winding road into green hills under a low grey dawn sky, one hand closed at his side with no ring visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gandalf the White, a small old man seen from behind and in profile, long gleaming white robe, hair white as snow, long white beard, leaning on a plain wooden staff, face not visible, standing on foot beside a great grey horse on a pale grey stone quay of the Grey Havens, one hand raised slightly at his side with a gold ring set with a large ruby red as fire clearly visible on it; beside him a very tall old Elf lord with a long grey beard, robed in grey, bright starlike eyes, seen small and in profile; a single white ship moored at the quay, a few grey-sailed elven ships at anchor in the long narrow grey firth, low grey mountains and hills enclosing the water; low grey light of an autumn twilight, melancholy, silvery grey palette; no ancient marble city, no white towers inside the harbour, low grey stone houses only; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I090 · passa (8/10)

O prompt cumpre a ficha de Mirkwood (troncos enormes e retorcidos, hera, líquen, teias grossas, esquilos negros, trilha élfica sem teias, luz verde quase ausente, abetos escuros ao sul) e a de Dol Guldur (colina escura e nua no sul, fortaleza com covas e calabouços, nuvem negra). Sauron aparece só como presença sombria, sem rosto, como a ficha pede para a Terceira Era. Não há ruína élfica clara nem elementos do filme. A cena também concorda com a narração, que fala de colina nua e fortaleza ao sul.

## Cena I092 · bloqueio (6/10)

A cena de Gandalf nas masmorras de Dol Guldur (TA 2850) usa corretamente o figurino da ficha (chapéu azul, capa cinza, cachecol prateado, botas enormes) e a Terceira Era de Sauron como sombra sem olho nem figura, o que respeita a ficha. Dol Guldur não tem ficha no índice, mas é o lugar central da cena; a ficha de Mirkwood cobre a colina, os abetos e a nuvem negra, então não bloqueia, mas o prompt pode descrever melhor a fortaleza. Falta reforçar a sombra viva e evitar o rosto.

**Falta do obrigatório:**
- Mirkwood do sul: colina pedregosa (não só 'bare dark hill'), abetos escuros e nuvem negra descritos, mas sem a atmosfera de fortaleza de feitiçaria
- Gandalf: sobrancelhas espessas saindo além da aba do chapéu (só de costas, pouco visível), cajado e figura pequena já presentes
- Sauron: presença como sombra/escuridão viva, com textura e sem forma definida

**Induz ao proibido / contradiz o livro:**
- 'no eye, no figure, no flame' é apenas negativa, mas 'doorway of rough dark stone facing a vast darkness' pode levar a um portal genérico de filme; falta descrever que a sombra é a presença de Sauron e não uma criatura
- 'long white beard visible at the side' em figura vista de costas é contraditório, mas aceitável; o risco é o gerador mostrar o rosto
- A narração menciona o Conselho Branco 'no ano seguinte', mas a cena é a descoberta em Dol Guldur (2850); o Conselho não aparece, o que está correto e não deve ser inserido

**Sem ficha:** Dol Guldur

Prompt original:
```
Deep in the dark pits beneath a fortress on a bare dark hill in the southern part of a gloomy Mirkwood forest, with dark fir trees and a black cloud over the hill, Gandalf the Grey, a small old man seen from behind, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible, stands small in a doorway of rough dark stone facing a vast darkness where a shapeless living shadow stirs, no eye, no figure, no flame; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, dramatic chiaroscuro: deep in the dark dungeon pits beneath a fortress of black stone on a bare, rocky, stony hill at the southern end of a gloomy Mirkwood, where dark fir trees crowd the slopes and a heavy black cloud hangs over the hilltop. Gandalf the Grey, a small old man seen only from behind, stands tiny in a rough-hewn dark stone doorway, leaning on a plain wooden staff. He wears a tall pointed blue hat with a wide brim, a long grey cloak, a silver scarf, a long white beard hanging visible at the side of his shoulder, and immense black boots; his face is hidden. Before him opens a vast darkness in which a shapeless, living shadow stirs and gathers like black smoke, the presence of the Necromancer: no eye, no figure, no flame, no armor, no horned helm. Small figure, cold green-grey light only from behind the viewer, no close-up of any face; no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I095 · corrigir (6/10)

O cenário está bom: pântano de juncos e íris amarelas junto ao Anduin largo, floresta escura a leste e vigias encapuzados, tudo conforme as fichas de Campos de Lis e Anduin. O problema está em Saruman: túnica branca lisa e barba toda branca são o figurino do filme, e a ficha pede mechas negras e rosto longo com testa alta; ele também deve ficar pequeno e distante, deixando os vigias como os agentes ativos. As Montanhas Sombrias a oeste foram ditas só como 'dim mountains', sem os picos agudos.

**Falta do obrigatório:**
- Saruman: cabelo e barba brancos com mechas negras perto dos lábios e das orelhas (não branco puro); rosto longo, testa alta
- Saruman: no livro ele vigia por meio de agentes, e a ficha diz que, se aparecer, é de longe; aqui ele está em primeiro plano 'em pé numa elevação' (aceitável só se pequeno e distante)
- Anduin: floresta escura a leste e montanhas a oeste descritas em termos de Mirkwood/Misty Mountains (picos agudos)

**Induz ao proibido / contradiz o livro:**
- Robes brancos lisos e cabelo/barba longos totalmente brancos: lembram o figurino do filme (Christopher Lee), contra a ficha
- Saruman destacado como figura central em vez de observador distante, em tensão com 'se aparecer, de longe'

**Sem ficha:** Mirkwood (floresta a leste, como fundo) (fundo), Montanhas Sombrias (Misty Mountains, ao longe a oeste) (fundo)

Prompt original:
```
A wide marshland of tall reeds and clumps of yellow irises on the eastern bank of a very broad river, the Anduin, at dusk, its far western shore lost in distant dim mountains; a few cloaked watchers in dark hooded cloaks searching among the shallow pools and reed channels; behind the marsh to the east, a dark dense forest of huge gnarled trunks, twisted branches, ivy and lichen hanging down, leaves dark and long, almost no light under the canopy; on a low rise above the marsh, seen from behind or in far profile with the face not visible, Saruman the White, a tall old wizard in plain white robes with long white hair and beard, standing still and watching; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A wide marshland of tall reeds and clumps of yellow irises with shallow pools and winding reed channels on the eastern bank of the Anduin, a very broad, slow river that spreads like an inland sea, at dusk; far across the water on the western horizon, a long dim range of sharp-horned mountain peaks (the Misty Mountains) under a fading amber and violet sky; a few small cloaked watchers in dark hooded cloaks wading and searching among the shallow pools and reed channels; behind the marsh to the east, a dark dense forest of huge gnarled trunks, twisted branches, ivy and lichen hanging down, leaves dark and long, almost no light under the canopy; on a low rise far above the marsh, a small distant figure of Saruman seen from behind or in far profile, face not visible, a tall old man with long white hair and beard streaked with black strands near the ears, in a white hooded mantle with a faint sheen as if its colour shifted, a plain wooden staff, standing still and watching the watchers at work; no cities, no bridges; no close-up of any face; romantic 19th-century oil painting in the style of Thomas Cole and Bierstadt, dramatic dusk light, no text, no letters, no frame, no blood, no film or actor likeness
```
