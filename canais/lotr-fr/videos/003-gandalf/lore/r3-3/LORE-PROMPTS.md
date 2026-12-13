# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.011 · 12/12/2026 21:37 · `tools/lore_check.py prompts`
- Resultado: passa 4 · corrigir 6 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Angainor, Ard-galen, Ered Engrin, Montanhas cinzentas e campo distante ao norte, Tulkas, navios brancos

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I036 | 6 | corrigir | aule, utumno | Utumno não aparece no prompt: a ficha pede fortaleza subterrânea sob montanhas escuras no norte, sob luz só de estrelas (sem sol nem lua); Se a cena é antes da guerra de Utumno, faltam luzes distantes de grandes fogos no norte, vistas de longe; Se a cena é a da criação dos Anões, faltam os Anões ainda adormecidos ou inertes diante de Aulë, e o prompt não os mostra; Aulë deve ser Vala de Middle-earth, não de Valinor: o prompt não deixa isso claro |
| I037 | 8 | corrigir | cuivienen, elfes, utumno | Luzes no norte devem ser lidas como fogos de uma fortaleza sob montanhas escuras (Utumno), não como um esconderijo genérico; a fortaleza subterrânea deve aparecer sugerida, não como castelo ao ar livre; 'hidden stronghold' com 'glow' sugere castelo ao ar livre se não marcado como subterrâneo sob montanhas escuras; 'Under a sky of stars only' está correto, mas 'romantic' pode levar a torres góticas se não restringido |
| I039 | 8 | corrigir | morgoth, utumno | Corrente Angainor descrita como corrente de Aulë (forjada por Aulë), e não apenas 'huge chain'; o prompt já a menciona, mas sem o nome visível no texto da cena é aceitável; Tulkas como vencedor (figura de luz) não aparece como agente da captura; isso é fundo, pode ficar como sugestão; 'A giant dark shape like a tower' está correto, mas 'heavy iron crown' precisa indicar que a coroa é de ferro com Silmarils (a ficha pede Silmarils na coroa, não só ferro); 'Tall shapeless figures of pale light' conduz a Valar como figuras sem forma; aceitável, mas não deve ser lido como Melkor sem forma; A cena situa Melkor 'bound... led away' sem indicar que a captura ocorre depois da ruína dos portões e salões destelhados, que é o ponto do livro |
| I043 | 8 | passa | valar, valinor | — |
| I044 | 8 | corrigir | cuivienen, elfes, valar | Lago escuro sob céu só de estrelas, sem sol nem lua: o prompt diz 'starlight' e 'stars above', o que está bem, mas pode reforçar a ausência de sol e lua; Elfos altos e esguios de vestes simples: o prompt diz 'tall and slender' e 'simple unadorned garments', correto; A narração diz que os Elfos viram os Valar apenas na ira da guerra; o prompt segue isso, mas 'robed in light' sugere vestes e forma humana demais, aceitável só como silhueta sem rosto; Os Valar aparecem marchando 'toward war' sobre o céu e a planície, o que é leitura livre da ficha valar, mas a ficha não fala de marcha celeste; deve ser sugerido como luz/silhueta, não como exército visível |
| I045 | 7 | passa |  | — |
| I046 | 8 | corrigir | angband, morgoth, silmarils, thangorodrim | Portão de Angband descrito como entrada de túnel sob as montanhas, com a planície de Ard-galen à frente (a cena já tem o cenário, mas não mostra o portão); Figura de Morgoth ou sombra sugerida (coroa de ferro, silhueta imensa) se a narração o nomeia; o prompt não a mostra, o que é aceitável só se a cena não a retratar explicitamente; Silmarils: a narração cita as joias, mas o prompt não mostra nenhuma; é aceitável omitir em plano aberto, desde que não haja joia colorida; Ard-galen descrito como planície cinza de cinza e refugo sem o portão de Angband, o que pode ser lido como paisagem genérica; não há erro grave; Não há lava nem castelo, o que está correto; a fumaça no topo está fiel |
| I047 | 9 | passa | beleriand, elfes, thangorodrim | — |
| I049 | 7 | corrigir | earendil, guerre-colere, silmarils, valar | Vingilot descrito como navio branco de remos dourados (o prompt diz 'white-timbered' e 'golden oars', correto, mas falta o nome e a clareza de que é Vingilot); Silmaril como luz branco-dourada estelar, atravessando a testa (o prompt diz 'shining with white-gold light like a star', correto; reforçar que é luz própria); Narração fala da Guerra da Cólera e da chegada de Eärendil às costas de Valinor, mas o prompt mostra apenas o navio em mar escuro sem a hoste dos Valar: a cena não ilustra o que a narração diz (marcha da hoste de Valinor e estandartes brancos ausentes); Mar escuro sem referência ao Máhanaxar/Valinor deixa a cena ambígua; a ficha da guerra pede estandartes brancos e Vanyar em escala de paisagem |
| I050 | 8 | passa | earendil, elfes, guerre-colere, valar | — |

## Cena I036 · corrigir (6/10)

Acerto: Aulë aparece como figura ampla, de costas, sem rosto, com forja e salão sob montanhas, o que segue a ficha. Problema: o prompt mostra a forja de Aulë (ficha Aulë), mas a narração fala da guerra de Utumno, cuja ficha exige noite estrelada no norte e nenhum sol ou lua. O aflição de Aulë pela guerra também não está na ficha de Aulë, que liga o luto à criação dos Anões; isso precisa ser marcado como trecho da narração, não do livro.

**Falta do obrigatório:**
- Utumno não aparece no prompt: a ficha pede fortaleza subterrânea sob montanhas escuras no norte, sob luz só de estrelas (sem sol nem lua)
- Se a cena é antes da guerra de Utumno, faltam luzes distantes de grandes fogos no norte, vistas de longe
- Se a cena é a da criação dos Anões, faltam os Anões ainda adormecidos ou inertes diante de Aulë, e o prompt não os mostra
- Aulë deve ser Vala de Middle-earth, não de Valinor: o prompt não deixa isso claro

Prompt original:
```
Aulë the Smith, a powerful broad figure in a dark leather apron seen from behind, standing still with his head bowed in a great forge hall under the mountains, the forge glowing; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Aulë the Smith, a powerful broad figure in a dark leather apron seen from behind, standing still with his head bowed in a vast hall carved deep under dark northern mountains, the forge glowing against the rough stone walls; only starlight in a dark sky, no sun and no moon; distant red glows of great fires far away to the north; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I037 · corrigir (8/10)

Está certo: céu só de estrelas, Elfos de costas em vestes simples sem close de rosto, lago Cuiviénen tremendo, luzes no norte como grandes fogos, conforme a ficha cuivienen e a ficha utumno. Falta deixar explícito que a fonte é subterrânea sob montanhas escuras, sem torres, e que a cena é de ouvir/ver de longe, sem sangue nem Melkor visível; a narração diz que os Elfos 'não sabem quase nada', então devem estar em atitude de medo, não de compreensão.

**Falta do obrigatório:**
- Luzes no norte devem ser lidas como fogos de uma fortaleza sob montanhas escuras (Utumno), não como um esconderijo genérico; a fortaleza subterrânea deve aparecer sugerida, não como castelo ao ar livre

**Induz ao proibido / contradiz o livro:**
- 'hidden stronghold' com 'glow' sugere castelo ao ar livre se não marcado como subterrâneo sob montanhas escuras
- 'Under a sky of stars only' está correto, mas 'romantic' pode levar a torres góticas se não restringido

Prompt original:
```
Under a sky of stars only, with no sun and no moon, a dark mere of Cuiviénen at night, tall and slender Elves in simple pale garments, seen small and from behind, standing on the shore and looking north in fear; far on the northern horizon, beneath dark mountains, great flashes of light like huge fires glow from a hidden stronghold; the lake water trembles in ripples and the ground shakes; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Under a sky of stars only, with no sun and no moon, a dark mere of Cuiviénen at night, its still black water reflecting the stars, pale shores of grey stones and reeds; tall and slender Elves in simple pale unadorned garments, seen small and from behind, standing on the shore and looking north in fear; far on the northern horizon, beneath dark mountain ridges, great flashes of red and white light like huge fires glow from a hidden fortress sunk deep within the mountains, no towers, no walls visible in the open; the lake water trembles in ripples and the ground shakes; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no armour, no crown, no film or actor likeness
```

## Cena I039 · corrigir (8/10)

Acerta a fortaleza subterrânea sob montanhas do norte, a luz só de estrelas, os salões destelhados, o escudo negro e a silhueta sem rosto, todos da ficha de Utumno e de Morgoth. Falha ao não nomear a coroa com Silmarils e ao não deixar claro que a corrente Angainor foi forjada por Aulë e que Tulkas é o campeão que o vence; os Valar aparecem só como luz, o que a ficha permite.

**Falta do obrigatório:**
- Corrente Angainor descrita como corrente de Aulë (forjada por Aulë), e não apenas 'huge chain'; o prompt já a menciona, mas sem o nome visível no texto da cena é aceitável
- Tulkas como vencedor (figura de luz) não aparece como agente da captura; isso é fundo, pode ficar como sugestão

**Induz ao proibido / contradiz o livro:**
- 'A giant dark shape like a tower' está correto, mas 'heavy iron crown' precisa indicar que a coroa é de ferro com Silmarils (a ficha pede Silmarils na coroa, não só ferro)
- 'Tall shapeless figures of pale light' conduz a Valar como figuras sem forma; aceitável, mas não deve ser lido como Melkor sem forma
- A cena situa Melkor 'bound... led away' sem indicar que a captura ocorre depois da ruína dos portões e salões destelhados, que é o ponto do livro

**Sem ficha:** Tulkas (fundo), Angainor (fundo)

Prompt original:
```
Under starlight only, no sun and no moon in the sky, the broken gates and unroofed halls of an immense underground fortress carved deep beneath dark northern mountains, colossal pillars and shattered vaults of black stone, dust hanging in the cold air; far away, a giant dark shape like a tower in black armour, a great black shield at its side and a heavy iron crown on its head, utterly faceless, seen only as a silhouette, bound in a huge chain (the Angainor) that is led away by tall shapeless figures of pale light, no human form; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Under starlight only, no sun and no moon in the sky, the broken gates and unroofed halls of an immense underground fortress carved deep beneath dark northern mountains, colossal pillars and shattered vaults of black stone, dust hanging in the cold air; far away, a giant dark silhouette like a tower in black armour, a vast black shield at its side and a heavy iron crown set with pale jewels on its head, its hands blackened, utterly faceless, seen only as a shadow, bound in a huge chain (Angainor, forged by Aulë) that is led away by tall figures of pale light, no human form, no wings, no horns; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I043 · passa (8/10)

O prompt descreve bem Valinor: Valmar dourada e prateada diante do monte verde Ezellohar, as Pelóri nevadas, campos dourados de trigo e as Duas Árvores com luz mesclada, sem Sol e sem rostos, em fidelidade à ficha valinor. Telperion e Laurelin são descritas nos trechos citados da ficha valinor, por isso não entram em sem_ficha. A narração fala dos Valar, mas o prompt não os mostra, o que não contradiz a ficha; se forem incluídos, devem ser luz ou silhueta majestosa sem rosto, como pede a ficha valar.

## Cena I044 · corrigir (8/10)

O prompt acerta o lago de Cuiviénen sob estrelas, os Elfos de costas, pequenos e sem rostos, e a ausência de rostos dos Valar, em linha com as fichas. Falta descrever o lago e as margens com clareza visual e evitar que as formas luminosas pareçam figuras humanas vestidas; a cena do medo e da guerra fica bem como luz distante.

**Falta do obrigatório:**
- Lago escuro sob céu só de estrelas, sem sol nem lua: o prompt diz 'starlight' e 'stars above', o que está bem, mas pode reforçar a ausência de sol e lua
- Elfos altos e esguios de vestes simples: o prompt diz 'tall and slender' e 'simple unadorned garments', correto

**Induz ao proibido / contradiz o livro:**
- A narração diz que os Elfos viram os Valar apenas na ira da guerra; o prompt segue isso, mas 'robed in light' sugere vestes e forma humana demais, aceitável só como silhueta sem rosto
- Os Valar aparecem marchando 'toward war' sobre o céu e a planície, o que é leitura livre da ficha valar, mas a ficha não fala de marcha celeste; deve ser sugerido como luz/silhueta, não como exército visível

**Sem ficha:** Montanhas cinzentas e campo distante ao norte (fundo)

Prompt original:
```
Under starlight, tall and slender elves in simple unadorned garments hiding among grey rocks at the shore of a dark still lake (Cuiviénen, the Water of Awakening), seen from behind, faces turned away, watching in fear as a column of majestic luminous forms without visible faces, tall and robed in light, march northward across the sky and the distant plain toward war; the stars above the lake, cool silver and deep blue palette, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Under a sky filled only with stars, no sun and no moon, tall and slender Elves in plain undyed wool garments crouch among grey rocks on the shore of a dark still mere, the Water of Awakening, seen from behind, faces turned away, watching in fear as a column of majestic luminous shapes without faces, faint silhouettes of light rather than clothed bodies, move northward across the sky and the distant plain toward war; cool silver and deep blue palette, starlight reflected on still black water, distant grey mountains to the north, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I045 · passa (7/10)

A cena não nomeia nenhuma entidade de Tolkien, então não há ficha a conferir; o prompt descreve visualmente a corrente quebrada, o salão de mármore branco e a sombra, e respeita o estilo do canal (sem texto, sem moldura, sem sangue, sem close de rosto). Como não há lugar ou personagem identificável, a cena é genérica e não contradiz o livro, mas também não ancora a imagem em nenhuma passagem canônica.

## Cena I046 · corrigir (8/10)

Os três picos negros de cinza e escória, a fumaça no topo, o céu escurecido do norte e a planície de Ard-galen estão fiéis à ficha de Thangorodrim e ao Silmarillion. Falta o portão de Angband na base ("a great tunnel... a mighty gate") e a menção a Ered Engrin como cadeia de montanhas de ferro, que a cena inclui sem ficha própria. Não há proibidos graves: nenhuma torre, lava ou olho de Sauron.

**Falta do obrigatório:**
- Portão de Angband descrito como entrada de túnel sob as montanhas, com a planície de Ard-galen à frente (a cena já tem o cenário, mas não mostra o portão)
- Figura de Morgoth ou sombra sugerida (coroa de ferro, silhueta imensa) se a narração o nomeia; o prompt não a mostra, o que é aceitável só se a cena não a retratar explicitamente
- Silmarils: a narração cita as joias, mas o prompt não mostra nenhuma; é aceitável omitir em plano aberto, desde que não haja joia colorida

**Induz ao proibido / contradiz o livro:**
- Ard-galen descrito como planície cinza de cinza e refugo sem o portão de Angband, o que pode ser lido como paisagem genérica; não há erro grave
- Não há lava nem castelo, o que está correto; a fumaça no topo está fiel

**Sem ficha:** Ered Engrin (fundo), Ard-galen (fundo)

Prompt original:
```
The three immense jagged black peaks of Thangorodrim, built of ash and slag and black volcanic refuse, their summits wreathed in thick dark smoke, rising above a dark iron-grey mountain wall of the Ered Engrin in the far north; in the foreground a desolate, blighted plain of grey ash and scorched refuse (Ard-galen) stretches toward the mountains under a darkened northern sky; tiny hunched figures of orcs only at the foot of the rock, seen from afar; no lava flow, no castle, no tower, no close-up of any face; romantic 19th-century oil painting, dramatic low light, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The three immense jagged black peaks of Thangorodrim, built of ash, slag and black volcanic refuse, their summits wreathed in thick dark smoke, rising above a dark iron-grey mountain wall of the Iron Mountains (Ered Engrin) in the far north; at the foot of the peaks, a great dark gate set into the rock at the mouth of a tunnel under the mountains, the threshold of Angband, with tiny hunched orcs seen from afar; in the foreground a desolate, blighted plain of grey ash and scorched refuse (Ard-galen) stretches toward the mountains under a darkened northern sky; no lava flow, no castle, no tower, no eye, no close-up of any face; romantic 19th-century oil painting, dramatic low light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I047 · passa (9/10)

Certo: os três picos negros de cinza e escória, com precipícios nas faces e fumaça escura contra o céu do norte, seguem a ficha de Thangorodrim, e a planície devastada à frente segue a mesma ficha. A cena é anterior à queda de Beleriand, então não precisa do mar invadindo nem das Ered Luin rachadas, e a floresta e o rio estão de acordo com a ficha de Beleriand. Os elfos aparecem pequenos e de costas, como a ficha pede, sem rostos. Nada do proibido aparece e o prompt é fiel ao livro.

## Cena I049 · corrigir (7/10)

Acertos: navio branco com remos dourados e velas prateadas, Eärendil na proa com o Silmaril brilhando como estrela, sem close de rosto, conforme a ficha earendil. Falhas: a narração trata da marcha da hoste dos Valar (guerre-colere, estandartes brancos), que o prompt não mostra; a cena fica só no marinheiro no mar, sem a hoste nem os Valar.

**Falta do obrigatório:**
- Vingilot descrito como navio branco de remos dourados (o prompt diz 'white-timbered' e 'golden oars', correto, mas falta o nome e a clareza de que é Vingilot)
- Silmaril como luz branco-dourada estelar, atravessando a testa (o prompt diz 'shining with white-gold light like a star', correto; reforçar que é luz própria)

**Induz ao proibido / contradiz o livro:**
- Narração fala da Guerra da Cólera e da chegada de Eärendil às costas de Valinor, mas o prompt mostra apenas o navio em mar escuro sem a hoste dos Valar: a cena não ilustra o que a narração diz (marcha da hoste de Valinor e estandartes brancos ausentes)
- Mar escuro sem referência ao Máhanaxar/Valinor deixa a cena ambígua; a ficha da guerra pede estandartes brancos e Vanyar em escala de paisagem

Prompt original:
```
Eärendil the Mariner at the prow of his white-timbered ship with golden oars and sails like the silver moon, the Silmaril bound upon his brow shining with white-gold light like a star, sailing a dark western sea, seen from far behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Eärendil the Mariner at the prow of Vingilot, his white-timbered ship with golden oars and sails pale as the silver moon, the Silmaril bound upon his brow shining with a white-gold starlight of its own, sailing toward the shores of Valinor under a dark western sky, seen from far behind as a small figure; behind him in the distance a host with white banners marching in silhouette beneath the light of the Silmaril, great birds of heaven gathering about the ship; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I050 · passa (8/10)

A cena está fiel à ficha guerre-colere: a hoste de Valinor marcha com estandartes brancos, as figuras de luz sem rosto representam os Valar, e não há close de rosto nem sangue. Eärendil é só nomeado na narração e não aparece na imagem, então o Vingilot e o Silmaril não são obrigatórios aqui, mas valem se ele entrar em outro plano. Os navios brancos são fundo genérico, sem ligação com o Vingilot.

**Sem ficha:** navios brancos (fundo)
