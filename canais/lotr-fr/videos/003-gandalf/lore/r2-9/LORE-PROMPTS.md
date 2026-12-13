# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.015 · 12/12/2026 21:34 · `tools/lore_check.py prompts`
- Resultado: passa 5 · corrigir 5 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Mindolluin

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I110 | 8 | passa | elfes, gandalf, valinor | — |
| I111 | 7 | corrigir | istari, orthanc, saroumane, sauron | Saruman como homem idoso de porte alto (não uma figura pequena), de costas ou de perfil, sem rosto; Escadaria de 27 degraus largos subindo até a porta alta no lado leste, no ângulo de dois pilares; Plataforma estreita de pedra polida com sinais estranhos entre os chifres |
| I112 | 6 | corrigir | istari, saroumane, sauron | Saruman descrito com cabelo e barba brancos com mechas negras perto dos lábios e orelhas, ou ao menos não branco puro; a ficha diz que o branco é a veste e que o cabelo era negro na chegada; Vestes em tom de muitas cores (ou que mudam de cor) conforme a fase 3018, em vez de branco liso; Anel no dedo visível (opcional, mas o texto menciona); Prompt diz 'a tall old wizard in white robes with long white hair' como traço fixo; a ficha pede vestes de muitas cores que cintilam em 3018 e, na chegada, cabelo negro; Cena de Saruman estudando anéis em torre negra sem justificativa temporal: a torre negra é Orthanc, que o livro não chama de negra; a ficha de Orthanc não está no índice do prompt, mas 'black tower' sem nome induz à torre do filme ou a uma torre genérica; Narração menciona Sauron ('celui qui a étudié Sauron') e o prompt não mostra Sauron; sem problema, mas não deve aparecer visualmente como figura nem como olho de filme; Narração diz 'le chef des Istari' e 'deux mille huit cent cinquante et un' (ano 2851, Conselho Branco), o que é coerente com o livro; a cena de estudo não tem data, então não há contradição |
| I113 | 9 | passa | palantir, saroumane, sauron | — |
| I116 | 6 | corrigir | anduin, dol-guldur, mirkwood, saroumane | Montanhas Sombrias ao longe, a oeste do rio (obrigatório da ficha anduin); Mirkwood descrita como floresta escura de troncos enormes e retorcidos, hera e penumbra, não só 'dark forest' (obrigatório da ficha mirkwood); Rio muito largo em vale aberto (a ficha pede largura, o prompt só diz 'wide') |
| I117 | 9 | passa | denethor, gandalf, minas-tirith | — |
| I118 | 9 | passa | denethor, gandalf, minas-tirith | — |
| I119 | 8 | passa | denethor, gandalf | — |
| I122 | 6 | corrigir | minas-tirith | Sete níveis de muralhas de pedra branca encostados no Mindolluin (montanha escura atrás); Esporão de rocha em forma de quilha de navio apontando para leste; Pátio da Fonte descrito com a árvore branca morta de galhos quebrados, já mostrada no prompt; Sem o Mindolluin e os sete níveis, a cidade pode virar uma cidade genérica em planície, proibida pela ficha; A torre 'citadel' está correta, mas sem a cidade em degraus a imagem não identifica Minas Tirith |
| I123 | 7 | corrigir | cirdan, gandalf, hobbits, mithlond | 'at dawn' (amanhecer): a ficha de mithlond dá crepúsculo/fim de tarde de outono para a partida (Silmarillion: 'In the twilight of autumn it sailed out of Mithlond'); o prompt deve seguir isso.; 'about three and a half feet tall': a ficha de hobbits diz que hoje raramente passam de três pés (cerca de 0,9 m); 3,5 pés superdimensiona Frodo. |

## Cena I110 · passa (8/10)

Está certo: Olórin é alias de gandalf na ficha e a cena o mostra só como luz, o que condiz com o texto (andava invisível); os elfos aparecem sem rosto e de costas, como pede a ficha elfes. A luz prateada e dourada é coerente com a época das Árvores em Valinor, e os jardins não são confundidos com Lothlórien. Nada proibido.

## Cena I111 · corrigir (7/10)

Orthanc está bem descrita: quatro pilares fundidos, quatro chifres no topo, pedra negra e lisa, e a plataforma entre os chifres, como na ficha. Falta fixar Saruman como velho de porte alto (ficha saroumane: homem idoso, alto porte, vestes brancas antes da traição) e colocar a escadaria da porta leste, não uma escada genérica na base. Istari e Sauron são só citados na narração, então não precisam aparecer na imagem.

**Falta do obrigatório:**
- Saruman como homem idoso de porte alto (não uma figura pequena), de costas ou de perfil, sem rosto
- Escadaria de 27 degraus largos subindo até a porta alta no lado leste, no ângulo de dois pilares
- Plataforma estreita de pedra polida com sinais estranhos entre os chifres

Prompt original:
```
Orthanc, a tall tower of gleaming black stone made of four mighty fused piers rising from a rocky ring, with four sharp horn-like pinnacles at the summit, a long stair at its foot, a small white-robed figure on the top platform, at dusk (not a smooth prism, not a spiky film tower); no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Orthanc, a tall tower of gleaming black stone, its many faces sharply edged as if newly chiselled, made of four mighty piers of many-sided stone fused into one body, opening near the summit into four sharp horn-like pinnacles, with a narrow platform of polished stone between the horns, a broad flight of twenty-seven stairs climbing to a high door in the angle of two piers on the eastern side, tall deep windows like little eyes, rising from a rocky ring at the centre of a plain, at dusk; on the top platform a tall old man in a long cloak of white robes that shimmer, seen small from afar and in profile or from behind, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I112 · corrigir (6/10)

Acerta a forma de homem idoso visto de costas, sem rosto, e evita o close que a bíblia do canal pede. Erra ao fixar cabelo branco e veste branca lisa, que contradizem a ficha (cabelo negro na chegada, vestes de muitas cores em 3018) e ao descrever a torre como negra sem identificá-la como Orthanc, o que abre espaço para a torre do filme.

**Falta do obrigatório:**
- Saruman descrito com cabelo e barba brancos com mechas negras perto dos lábios e orelhas, ou ao menos não branco puro; a ficha diz que o branco é a veste e que o cabelo era negro na chegada
- Vestes em tom de muitas cores (ou que mudam de cor) conforme a fase 3018, em vez de branco liso
- Anel no dedo visível (opcional, mas o texto menciona)

**Induz ao proibido / contradiz o livro:**
- Prompt diz 'a tall old wizard in white robes with long white hair' como traço fixo; a ficha pede vestes de muitas cores que cintilam em 3018 e, na chegada, cabelo negro
- Cena de Saruman estudando anéis em torre negra sem justificativa temporal: a torre negra é Orthanc, que o livro não chama de negra; a ficha de Orthanc não está no índice do prompt, mas 'black tower' sem nome induz à torre do filme ou a uma torre genérica
- Narração menciona Sauron ('celui qui a étudié Sauron') e o prompt não mostra Sauron; sem problema, mas não deve aparecer visualmente como figura nem como olho de filme
- Narração diz 'le chef des Istari' e 'deux mille huit cent cinquante et un' (ano 2851, Conselho Branco), o que é coerente com o livro; a cena de estudo não tem data, então não há contradição

Prompt original:
```
Saruman the White, a tall old wizard in white robes with long white hair and beard, seen from behind or in far profile, face not visible, seen from behind in a high stone study in a black tower, full of books, scrolls and diagrams of rings by lamplight; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Saruman the White, an old man of tall stature in a long robe woven of shifting colours, grey, deep green and dull gold that seem to change as he moves, seen from behind or in far profile, face not visible, long hair and beard silvered with strands of dark grey near the ears, a ring on one hand; he stands in a high stone study within the tall black-stoned tower of Orthanc, a solitary spire rising from the plain of Isengard, shelves of books, scrolls and drawings of rings spread on a table, lit by lamplight through a narrow window; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I113 · passa (9/10)

Certo: Saruman está de costas, sem rosto, com cabelo e barba brancos com mechas negras, como pede a ficha, e o globo de cristal escuro com coração de fogo corresponde à descrição do palantír de Orthanc (TT III.10). Sauron é nomeado na narração mas não aparece, o que é coerente com a cena. Ponto de atenção: as vestes brancas são fiéis ao Saruman anterior à traição, mas, se a cena se passar em Orthanc já em 3018–3019, as vestes deveriam mudar de cor ("of many colours"), e a ficha veta o branco liso como padrão nessa fase.

## Cena I116 · corrigir (6/10)

Certo: o Anduin largo com juncos, a floresta escura de Mirkwood a leste e a névoa do crepúsculo seguem a ficha anduin e a ficha mirkwood, e as negativas de rosto e de filme estão corretas. Falta descrever as Montanhas Sombrias a oeste e a floresta como penumbra de troncos retorcidos com hera, sem a qual o gerador não distingue Mirkwood de uma floresta qualquer. A narração coloca Saruman procurando o Anel junto ao Anduin, o que a ficha saroumane não localiza (ele não está em Dol Guldur nem no rio); a cena só mostra a paisagem, então não há contradição visual, mas não convém pôr Saruman nem Dol Guldur visíveis na imagem.

**Falta do obrigatório:**
- Montanhas Sombrias ao longe, a oeste do rio (obrigatório da ficha anduin)
- Mirkwood descrita como floresta escura de troncos enormes e retorcidos, hera e penumbra, não só 'dark forest' (obrigatório da ficha mirkwood)
- Rio muito largo em vale aberto (a ficha pede largura, o prompt só diz 'wide')

Prompt original:
```
The Great River Anduin flowing wide past reed beds at dusk, the dark forest of Mirkwood close on the eastern bank, mist on the water; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Wide open valley with the Great River Anduin flowing broad and slow from north to south, its water very wide between low banks, reed beds and small islands along the shore, mist rising from the water at dusk, pale fading light on the surface; on the far eastern bank a dense, dark forest of Mirkwood, gnarled and twisted trunks, ivy and lichen hanging from them, black leaves, deep gloom and dark green shadow under the canopy, a narrow path of dark earth at its edge; on the western horizon, far away, the sharp grey peaks of the Misty Mountains under a darkening sky; no figures, no close-up of any face, no Saruman, no tower or fortress visible; romantic 19th-century oil painting, dramatic soft light, Ken Burns ready composition, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I117 · passa (9/10)

O prompt acerta a cidade da ficha de Minas Tirith: sete muralhas de pedra clara encostadas no Mindolluin, o esporão em quilha de navio virado para leste, a torre branca no alto e a exclusão de qualquer abadia ou castelo real. Denethor e Gandalf são nomeados na narração, mas não aparecem no quadro, e isso é aceitável para um plano de estabelecimento da cidade. A montanha escura é descrita no prompt, mas não tem ficha própria, e por isso entra em sem_ficha como fundo.

**Sem ficha:** Mindolluin (fundo)

## Cena I118 · passa (9/10)

O prompt acerta o essencial: o Salão dos Reis com colunas de mármore negro, abóbada de ouro fosco, trono vazio sob dossel em forma de elmo coroado e a cadeira de pedra negra sem adornos no degrau mais baixo (minas-tirith e denethor). Denethor aparece velho, em sombra, com o bastão branco de castão dourado, e Gandalf de costas, de vestes brancas reluzentes e cabelo branco, já como Gandalf o Branco, o que é coerente após Moria. Não há chapéu cinza, rosto de ator nem coroa de rei, e a figura de Gandalf fica pequena e de costas, como pede o canal.

## Cena I119 · passa (8/10)

O prompt segue a ficha de Denethor: velho de porte régio, olhos escuros, cadeira de pedra negra sem adornos ao pé do trono vazio, bastão branco com castão dourado, perfil distante e sem close de rosto. Gandalf aparece só na narração e não no prompt; como o plano é de Denethor, isso não é erro. Se a cena mostrar Gandalf, ele deve ser descrito conforme a ficha (chapéu azul, não cinza; sem Narya em destaque).

## Cena I122 · corrigir (6/10)

Acerta no Pátio da Fonte, na árvore branca morta, na fonte e na torre branca ao alto, conforme o capítulo V.1. Falta o que identifica a cidade: os sete níveis de muralha encostados no Mindolluin e o esporão de rocha, que o prompt não menciona. Sem isso, o gerador pode produzir uma cidade qualquer ou lembrar outra cidade real.

**Falta do obrigatório:**
- Sete níveis de muralhas de pedra branca encostados no Mindolluin (montanha escura atrás)
- Esporão de rocha em forma de quilha de navio apontando para leste
- Pátio da Fonte descrito com a árvore branca morta de galhos quebrados, já mostrada no prompt

**Induz ao proibido / contradiz o livro:**
- Sem o Mindolluin e os sete níveis, a cidade pode virar uma cidade genérica em planície, proibida pela ficha
- A torre 'citadel' está correta, mas sem a cidade em degraus a imagem não identifica Minas Tirith

Prompt original:
```
The Court of the Fountain at dawn: a white paved courtyard with a sweet fountain and in the middle a withered dead white tree, water dripping from its barren broken branches, the tall white tower of the citadel above, a pale light rising on the horizon; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The Court of the Fountain in Minas Tirith at dawn: a white paved courtyard with a sweet fountain at its centre, and in the middle a withered dead white tree, its barren broken branches dripping water into the clear pool. Behind, the Guarded City climbs in seven tiers of pale white stone walls against the dark bulk of Mount Mindolluin, a sharp spur of grey rock jutting out like the keel of a ship, and above the walls a tall white tower of the citadel. A pale light rises on the horizon. No close-up of any face; figures, if any, small and seen from behind. Romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness.
```

## Cena I123 · corrigir (7/10)

Acertos: Círdan muito alto, de barba longa grisalha, conduzindo ao cais; Gandalf de branco ao lado de um grande cavalo cinzento, sem chapéu cinza e de costas, como pede a ficha; navio branco no cais; Frodo pequeno, descalço e de costas, sem close de rosto. Erros: o amanhecer contradiz a ficha de mithlond, que dá crepúsculo de outono para a partida; e a altura de Frodo ('three and a half feet') passa do que a ficha de hobbits permite. Corrigido abaixo, mantendo o estilo.

**Induz ao proibido / contradiz o livro:**
- 'at dawn' (amanhecer): a ficha de mithlond dá crepúsculo/fim de tarde de outono para a partida (Silmarillion: 'In the twilight of autumn it sailed out of Mithlond'); o prompt deve seguir isso.
- 'about three and a half feet tall': a ficha de hobbits diz que hoje raramente passam de três pés (cerca de 0,9 m); 3,5 pés superdimensiona Frodo.

Prompt original:
```
the Grey Havens: a grey stone quay at the head of a long narrow firth enclosed by grey hills, grey ships, pale grey-silver light at dawn: a white ship at the quay; Círdan, very tall with a long grey beard, leads the way; beside a great grey horse waits Gandalf the White, an old man in gleaming white robes with snow-white hair and a white cloak, holding a staff, seen small and from behind, face not visible, his hands hidden in his sleeves; Frodo, a small hobbit about three and a half feet tall with curly brown hair and bare hairy feet, plain waistcoat and breeches, seen from behind, walks toward him; all small; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
the Grey Havens: a grey stone quay at the head of a long narrow firth enclosed by grey hills, grey ships, pale grey-silver light at the twilight of autumn: a white ship at the quay; Círdan, very tall with a long grey beard, leads the way; beside a great grey horse waits Gandalf the White, an old man in gleaming white robes with snow-white hair and a white cloak, holding a staff, seen small and from behind, face not visible, his hands hidden in his sleeves; Frodo, a small hobbit about three feet tall with curly brown hair and bare hairy feet, plain waistcoat and breeches, seen from behind, walks toward him; all small; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
