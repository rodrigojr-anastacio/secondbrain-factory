# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.011 · 12/12/2026 21:32 · `tools/lore_check.py prompts`
- Resultado: passa 2 · corrigir 8 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Angainor, Bag End (sala de hobbit), Lua e Sol primevos (ausentes, Dois Vedores/Trees), Pelóri, Telperion e Laurelin, Terra-média primeva (cosmologia dos Dias Antigos), Tulkas, lago escuro (Cuiviénen)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I031 | 9 | passa | gandalf, hobbits | — |
| I032 | 8 | corrigir |  | Prompt diz 'no sun and no moon' mas a narração diz que não há Sol nem Lua antes das Árvores/da Lua e do Sol: está fiel, porém a cena fala em 'primeval world' sem marcar que é antes da Lua e do Sol, o que pode ser lido como cenário genérico; não há contradição com o livro. |
| I034 | 6 | corrigir | manwe, valar, valinor | Veste azul e olhos de fogo azul de Manwë (o prompt cita só a veste; ok, mas falta destacar a cor azul de forma explícita no corpo e não só no tecido); Altura extrema de Manwë e neve eterna no cume (Taniquetil); a cena não mostra o cume do Taniquetil nem as águias como mensageiros de forma clara; Cetro de safira presente, mas o prompt diz 'holding a sapphire sceptre' sem indicar que os Noldor o fizeram; isto é livre, não é erro; Valmar como cidade de cúpulas de prata e portões de ouro: presente; Ezellohar diante do portão oeste não é obrigatório mas é descrição canônica; Luz das duas Árvores: presente, mas o prompt mistura 'mingled silver and golden light' sem indicar que as Árvores estão vivas (época anterior ao Escurecimento, ok); 'eagles around him' e 'standing before' podem sugerir pose de trono de comando; aceitável, mas o prompt diz 'standing' e o livro diz que os Valar sentavam em tronos de conselho: contradição com 'seated in a ring of thrones' (Manwë de pé diante dos sentados é coerente com o texto, mas deve ser explicitado); Pelóri aparece como 'immense snowy wall': não é proibido, mas a ficha exige altura 'sheer and dreadful' com 'crowns of white ice'; sem ficha própria, descrever com cuidado; Nenhum elemento de raio, Zeus ou armadura: correto |
| I035 | 6 | corrigir | aule, tulkas | Aulë como figura de Vala ligada à forja (forja, martelo, metal), que a cena nomeia mas não mostra; a narração cita Aulë em contraste com Tulkas; O prompt mostra só Tulkas, sem nenhum elemento de Aulë, mas a narração contrapõe 'Pas Aulë' e o texto de Aulë exige que ele seja visível em forja, se a cena o mostra |
| I036 | 6 | corrigir | aule, utumno | Aulë como figura de Vala, forja sob montanhas, cena dos Anões ainda inertes diante dele (ficha aule: Obrigatório); Utumno: fortaleza subterrânea sob montanhas escuras no norte, luz só de estrelas, sem sol nem lua (ficha utumno); Cena pede forja com 'great forge hall' sem indicar que é a obra dos Anões: o prompt não mostra os Anões ainda adormecidos; Narração fala de Utumno e a imagem mostra só a forja, sem nenhum elemento da fortaleza de Melkor: a cena não corresponde à narração; 'a powerful broad figure' pode lembrar Tulkas (guerreiro); Aulë deve aparecer humilde e arrependido, não poderoso em batalha |
| I037 | 8 | corrigir | cuivienen, elfes, utumno | Fortaleza subterrânea de Utumno sob montanhas escuras ao norte, ainda que só sugerida, como origem dos clarões; Terra tremendo e águas agitadas visíveis (já presentes, mas sem o clarão ligado à fortaleza no norte); Nenhum proibido explícito; o prompt é fiel ao céu só de estrelas e aos Elfos pequenos e de costas. Atenção: 'small elves' sugere baixinhos, o que o canal não quer; os Elfos devem ser altos e esguios |
| I039 | 8 | corrigir | morgoth, utumno | Corrente Angainor (forjada por Aulë) como elemento visível da prisão de Melkor; Coroa de ferro e armadura negra descritas com mais clareza (o prompt já tem a coroa, mas a silhueta 'like a tower' e as mãos queimadas podem ser reforçadas); 'tall faceless figures of light' pode sugerir os Valar de forma humana; deve ficar só como luz/silhueta sem forma humana definida; Nenhuma indicação de que é o fim da Batalha dos Poderes, o que é aceitável, mas a cena não mostra a fonte de luz do norte nem a terra abalada |
| I042 | 8 | passa | cuivienen, elfes, valar, valinor | — |
| I043 | 7 | corrigir | valar, valinor | Valmar: cúpulas de prata e sinos, atrás dos portões de ouro (ficha valinor, Obrigatório); o prompt mostra só os portões dourados |
| I044 | 7 | corrigir | elfes, valar | Elfos como povo simples recém-despertos da Era das Estrelas, vestes simples e sem armadura, pequenos e de costas (ok), mas sem indicar que são altos e esguios; o prompt diz 'small elves', o que contradiz a ficha (figuras altas e esguias); Valar mostrados como luz majestosa sem rosto, sem nenhum traço de força/guerra (a narração fala da cólera dos Valar indo à guerra; o prompt mostra uma coluna de figuras de luz marchando ao norte, o que é aceitável como luz sem rosto, mas precisa deixar explícita a silhueta majestosa e a ausência de forma antropomórfica detalhada); 'small elves' contradiz 'Figuras altas e esguias' da ficha elfes e pode lembrar elfos baixinhos de Natal; 'simple garments' e 'hiding among rocks' são coerentes com a Era das Estrelas, mas 'small' é o problema principal |

## Cena I031 · passa (9/10)

O Gandalf está fiel à ficha: chapéu azul alto e pontudo com aba larga, capa cinza, cachecol prateado, barba branca longa, botas pretas enormes e cajado, sem close de rosto. O hobbit também cumpre a ficha: pequeno, cabelo castanho encaracolado, pés descalços e peludos, sem barba. A cena é genérica e não contradiz o livro; a narração N023 antecipa uma fala futura de Gandalf e não exige mostrar nada específico. Só ressalva: 'panelled' (painéis de madeira) não vem do livro, mas é detalhe livre e não é de filme.

**Sem ficha:** Bag End (sala de hobbit) (fundo)

## Cena I032 · corrigir (8/10)

Está fiel ao Silmarillion (Capítulo 'Da Ascensão das Estrelas'/Valmar: antes das Árvores e do Sol não havia luz de Sol ou Lua, só estrelas e o crepúsculo). A cena não nomeia entidades com ficha e a montagem de montanhas e florestas é genérica, sem detalhe de filme. Sugiro reforçar que a luz vem só das estrelas e de um brilho fraco no horizonte, e que a paisagem é a Terra-média primeva, para não virar cenário genérico.

**Induz ao proibido / contradiz o livro:**
- Prompt diz 'no sun and no moon' mas a narração diz que não há Sol nem Lua antes das Árvores/da Lua e do Sol: está fiel, porém a cena fala em 'primeval world' sem marcar que é antes da Lua e do Sol, o que pode ser lido como cenário genérico; não há contradição com o livro.

**Sem ficha:** Lua e Sol primevos (ausentes, Dois Vedores/Trees) (fundo), Terra-média primeva (cosmologia dos Dias Antigos) (fundo)

Prompt original:
```
A primeval world of distant mountains and dark forests under a starlit sky, no sun and no moon, only countless stars and a faint dim twilight glow on the horizon, deep blue shadows, a thin mist in the valleys; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A primeval world of distant mountains and dark forests beneath a vast starlit sky, no sun and no moon anywhere, only countless stars scattered across the dome of night and a faint dim twilight glow lingering along the far horizon, deep blue shadows pooling in the valleys, a thin mist rising between the ridges, the land of Middle-earth in its first age, untouched and silent; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I034 · corrigir (6/10)

Acerta o cenário de Valmar (cúpulas de prata, portões dourados, planície diante das Pelóri), a luz das duas Árvores, a ausência de rosto e a ausência de raio, conforme a ficha de manwe e valar. O texto N027 cita o conselho de Manwë, o que é coerente com o Máhanaxar, mas o prompt deve explicitar o círculo de tronos do Máhanaxar junto aos portões dourados e a figura de Manwë em pé diante dos Valar sentados; falta também a neve eterna e as águias ligadas a Manwë.

**Falta do obrigatório:**
- Veste azul e olhos de fogo azul de Manwë (o prompt cita só a veste; ok, mas falta destacar a cor azul de forma explícita no corpo e não só no tecido)
- Altura extrema de Manwë e neve eterna no cume (Taniquetil); a cena não mostra o cume do Taniquetil nem as águias como mensageiros de forma clara
- Cetro de safira presente, mas o prompt diz 'holding a sapphire sceptre' sem indicar que os Noldor o fizeram; isto é livre, não é erro
- Valmar como cidade de cúpulas de prata e portões de ouro: presente; Ezellohar diante do portão oeste não é obrigatório mas é descrição canônica
- Luz das duas Árvores: presente, mas o prompt mistura 'mingled silver and golden light' sem indicar que as Árvores estão vivas (época anterior ao Escurecimento, ok)

**Induz ao proibido / contradiz o livro:**
- 'eagles around him' e 'standing before' podem sugerir pose de trono de comando; aceitável, mas o prompt diz 'standing' e o livro diz que os Valar sentavam em tronos de conselho: contradição com 'seated in a ring of thrones' (Manwë de pé diante dos sentados é coerente com o texto, mas deve ser explicitado)
- Pelóri aparece como 'immense snowy wall': não é proibido, mas a ficha exige altura 'sheer and dreadful' com 'crowns of white ice'; sem ficha própria, descrever com cuidado
- Nenhum elemento de raio, Zeus ou armadura: correto

**Sem ficha:** Pelóri (fundo), Telperion e Laurelin (fundo)

Prompt original:
```
Manwë, King of the Valar, a majestic tall figure in sapphire-blue robes holding a sapphire sceptre, eagles around him, seen far away from behind (no lightning bolt, not Zeus), standing before the other Valar, faceless figures of light seated in a ring of thrones near the golden gates of Valmar, a city of silver domes and bells, on a wide fertile plain below the immense snowy wall of the Pelóri mountains, under the mingled silver and golden light of two great trees; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Manwë, King of the Valar, a tall majestic figure in sapphire-blue robes, deep blue eyes, holding a sapphire sceptre, standing before a ring of thrones on which the other Valar sit as faceless figures of light, eagles and hawks circling above him; seen from behind at a distance, no close-up of any face, no lightning bolt, no armour, no crown; the ring of thrones stands on a green mound near the golden gates of Valmar, a city of silver domes and bells on a wide fertile plain of golden grain, below the immense sheer wall of the Pelóri mountains crowned with white ice and snow; the light of two great trees, one silver and one golden, mingles over the plain; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I035 · corrigir (6/10)

O prompt de Tulkas está fiel à ficha: figura enorme, cabelo e barba dourados, pele avermelhada, sem armas, a pé e de costas, sem close de rosto. A narração, porém, contrapõe Aulë, e o prompt não mostra nada dele; se Aulë aparecer, deve ser descrito como Vala artífice com forja e martelo, nunca como guerreiro. Sem a presença de Aulë, a cena está correta como retrato de Tulkas.

**Falta do obrigatório:**
- Aulë como figura de Vala ligada à forja (forja, martelo, metal), que a cena nomeia mas não mostra; a narração cita Aulë em contraste com Tulkas

**Induz ao proibido / contradiz o livro:**
- O prompt mostra só Tulkas, sem nenhum elemento de Aulë, mas a narração contrapõe 'Pas Aulë' e o texto de Aulë exige que ele seja visível em forja, se a cena o mostra

Prompt original:
```
Tulkas the Valiant, a huge strong figure on foot with golden hair and golden beard and ruddy skin, unarmed, laughing with his head thrown back, seen from behind against golden light, faceless, no horse, no weapon; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Tulkas the Valiant, a huge strong figure on foot with golden hair and golden beard and ruddy skin, unarmed, bare hands, laughing with his head thrown back, seen from behind against golden light, faceless, no horse, no weapon, no armour; in the far background a small dim smithy glow of anvil and forge fire on a dark stone hall, suggesting Aulë the artificer, not a warrior; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I036 · corrigir (6/10)

A figura de Aulë de costas com avental de trabalhador está dentro do livre da ficha aule, e a forja sob as montanhas é fiel ao salão onde ele fez os Anões. Falta, porém, mostrar o que a narração pede: a aflição de Aulë diante da guerra de Utumno, que a ficha descreve como fortaleza subterrânea no norte sob luz de estrelas.

**Falta do obrigatório:**
- Aulë como figura de Vala, forja sob montanhas, cena dos Anões ainda inertes diante dele (ficha aule: Obrigatório)
- Utumno: fortaleza subterrânea sob montanhas escuras no norte, luz só de estrelas, sem sol nem lua (ficha utumno)

**Induz ao proibido / contradiz o livro:**
- Cena pede forja com 'great forge hall' sem indicar que é a obra dos Anões: o prompt não mostra os Anões ainda adormecidos
- Narração fala de Utumno e a imagem mostra só a forja, sem nenhum elemento da fortaleza de Melkor: a cena não corresponde à narração
- 'a powerful broad figure' pode lembrar Tulkas (guerreiro); Aulë deve aparecer humilde e arrependido, não poderoso em batalha

Prompt original:
```
Aulë the Smith, a powerful broad figure in a dark leather apron seen from behind, standing still with his head bowed in a great forge hall under the mountains, the forge glowing; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Aulë the Smith, a broad, solemn figure of a Vala seen from behind, dark leather apron, sleeves rolled, head bowed in sorrow, standing in a vast hall cut deep under dark mountains, a forge glowing low with embers beside him, small motionless dwarves lying still on the stone floor in the shadows; no close-up of any face; far in the north, the broken gates of a huge subterranean fortress, its roofless halls open to a sky lit only by cold stars, no sun and no moon, distant glows like great fires on the horizon; romantic 19th-century oil painting, muted earth tones, dramatic chiaroscuro, no text, no letters, no frame, no blood, no weapons, no armour, no devil horns, no film or actor likeness
```

## Cena I037 · corrigir (8/10)

Acertos: céu só de estrelas (sem sol nem lua), Elfos de vestes simples olhando para o norte, sem close de rosto, e luzes como grandes fogos no horizonte, conforme a ficha utumno e o texto de Cuiviénen. Erros: 'small elves' contradiz a ficha elfes (altos e esguios), e falta o obrigatório de Utumno, a fortaleza subterrânea sob montanhas escuras no norte, de onde vêm os clarões; o narrador diz que os Elfos sabem só que a terra treme, então a cena deve ser sugestiva, sem batalha visível.

**Falta do obrigatório:**
- Fortaleza subterrânea de Utumno sob montanhas escuras ao norte, ainda que só sugerida, como origem dos clarões
- Terra tremendo e águas agitadas visíveis (já presentes, mas sem o clarão ligado à fortaleza no norte)

**Induz ao proibido / contradiz o livro:**
- Nenhum proibido explícito; o prompt é fiel ao céu só de estrelas e aos Elfos pequenos e de costas. Atenção: 'small elves' sugere baixinhos, o que o canal não quer; os Elfos devem ser altos e esguios

**Sem ficha:** lago escuro (Cuiviénen) (fundo)

Prompt original:
```
Under a sky of stars only, with no sun and no moon, small elves in simple pale garments on the shore of a dark lake looking north in fear, where great flashes of light like huge fires glow on the far horizon; the lake water trembles and the ground shakes; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Under a sky of stars only, with no sun and no moon, a dark mere of Cuiviénen at night, tall and slender Elves in simple pale garments, seen small and from behind, standing on the shore and looking north in fear; far on the northern horizon, beneath dark mountains, great flashes of light like huge fires glow from a hidden stronghold; the lake water trembles in ripples and the ground shakes; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I039 · corrigir (8/10)

A cena respeita a fortaleza subterrânea sob montanhas escuras, a luz apenas de estrelas, os portões quebrados, os salões destelhados e a Morgoth sem rosto em plano distante. Falta descrever a corrente Angainor, que é o elemento canônico da captura, e tornar os Valar apenas luz sem forma humana, para não induzir figuras de filme.

**Falta do obrigatório:**
- Corrente Angainor (forjada por Aulë) como elemento visível da prisão de Melkor
- Coroa de ferro e armadura negra descritas com mais clareza (o prompt já tem a coroa, mas a silhueta 'like a tower' e as mãos queimadas podem ser reforçadas)

**Induz ao proibido / contradiz o livro:**
- 'tall faceless figures of light' pode sugerir os Valar de forma humana; deve ficar só como luz/silhueta sem forma humana definida
- Nenhuma indicação de que é o fim da Batalha dos Poderes, o que é aceitável, mas a cena não mostra a fonte de luz do norte nem a terra abalada

**Sem ficha:** Angainor (fundo), Tulkas (fundo)

Prompt original:
```
Under starlight, the broken gates and unroofed halls of an immense underground fortress beneath dark northern mountains; a giant dark figure like a tower in black armour with an iron crown, utterly faceless, seen from very far away, bound in a huge chain, is led away by tall faceless figures of light; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Under starlight only, no sun and no moon in the sky, the broken gates and unroofed halls of an immense underground fortress carved deep beneath dark northern mountains, colossal pillars and shattered vaults of black stone, dust hanging in the cold air; far away, a giant dark shape like a tower in black armour, a great black shield at its side and a heavy iron crown on its head, utterly faceless, seen only as a silhouette, bound in a huge chain (the Angainor) that is led away by tall shapeless figures of pale light, no human form; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I042 · passa (8/10)

Está certo: a cena segue a ficha de Cuiviénen (Grande Jornada a pé rumo ao oeste, sob estrelas apenas, sem sol nem lua), mostra Elfos em vestes simples, pequenos e de costas, sem close de rosto, e não tem cidades nem armaduras. Valar e Valinor aparecem só na narração, como contexto, e a cena não os mostra, o que é coerente com as fichas. O único ponto a observar é o rótulo "The Great Journey:" no início do prompt, que não deve virar texto na imagem.

## Cena I043 · corrigir (7/10)

Está certo: as Duas Árvores diante do monte Ezellohar, o portão dourado de Valmar, a planície fértil e as Pelóri nevadas seguem a ficha valinor, e a luz mesclada das Árvores é coerente com o Anos das Árvores. Falta a Valmar as cúpulas de prata e os sinos que a ficha exige, e a narração nomeia os Valar sem que a cena os mostre, o que é aceitável por ser só contexto.

**Falta do obrigatório:**
- Valmar: cúpulas de prata e sinos, atrás dos portões de ouro (ficha valinor, Obrigatório); o prompt mostra só os portões dourados

Prompt original:
```
The Two Trees of Valinor on the green mound of Ezellohar before the golden gates of Valmar: Telperion with dark green leaves silver beneath and dew of silver light, Laurelin with young green leaves and golden flowers spilling golden light, their lights mingling over a fertile plain below the snowy Pelóri; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The Two Trees of Valinor on the green mound of Ezellohar before the golden gates of Valmar, the city of many bells behind them with silver domes gleaming beyond the gates: Telperion with dark green leaves, silver beneath, and dew of silver light; Laurelin with young green leaves and clusters of golden flowers spilling golden light; their lights mingling over a fertile plain of gold wheat and gardens below the snowy Pelori mountains; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I044 · corrigir (7/10)

Acertos: lago escuro sob estrelas, elfos de costas e sem close, sem texto, estilo de pintura do século XIX, e a ideia de medo diante dos Valar em guerra, coerente com 'Elves had as yet seen the Valar only in their wrath' (ficha valar). Erro: 'small elves' contradiz a ficha elfes (altos e esguios, mesmo em cena) e induz a elfos de Natal; a figura dos Valar deve ser luz majestosa sem rosto, não uma coluna de figuras de luz genéricas, e o lago deve ser identificado como Cuiviénen, a Água do Despertar.

**Falta do obrigatório:**
- Elfos como povo simples recém-despertos da Era das Estrelas, vestes simples e sem armadura, pequenos e de costas (ok), mas sem indicar que são altos e esguios; o prompt diz 'small elves', o que contradiz a ficha (figuras altas e esguias)
- Valar mostrados como luz majestosa sem rosto, sem nenhum traço de força/guerra (a narração fala da cólera dos Valar indo à guerra; o prompt mostra uma coluna de figuras de luz marchando ao norte, o que é aceitável como luz sem rosto, mas precisa deixar explícita a silhueta majestosa e a ausência de forma antropomórfica detalhada)

**Induz ao proibido / contradiz o livro:**
- 'small elves' contradiz 'Figuras altas e esguias' da ficha elfes e pode lembrar elfos baixinhos de Natal
- 'simple garments' e 'hiding among rocks' são coerentes com a Era das Estrelas, mas 'small' é o problema principal

**Sem ficha:** lago escuro (Cuiviénen) (fundo)

Prompt original:
```
Under starlight, small elves in simple garments hiding among rocks by a dark lake, watching in fear as a column of radiant faceless figures of light marches north to war, seen from behind the elves; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Under starlight, tall and slender elves in simple unadorned garments hiding among grey rocks at the shore of a dark still lake (Cuiviénen, the Water of Awakening), seen from behind, faces turned away, watching in fear as a column of majestic luminous forms without visible faces, tall and robed in light, march northward across the sky and the distant plain toward war; the stars above the lake, cool silver and deep blue palette, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
