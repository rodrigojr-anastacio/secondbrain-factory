# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 65 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-sonnet-5-5` (API) · custo US$ 0.141 · 12/12/2026 21:49 · `tools/lore_check.py prompts`
- Resultado: passa 0 · corrigir 2 · bloqueio 3
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Ancalagon the Black, Portas da Noite / Muralhas do Mundo (Door of Night, Walls of the World)
- Fichas recomendadas (entidade só de fundo, não bloqueia): Ard-galen / Anfauglith, Armenelos, Ezellohar, Meneltarma, Pelóri, Telperion e Laurelin (as Duas Árvores), Thorondor, Valmar, Vazio (Void / Timeless Void), Vingilot

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I022 | 6 | corrigir | gandalf, valinor | Valmar: cúpulas de prata e portões de ouro na planície, com o monte verde Ezellohar diante do portão oeste (o prompt põe só os portões, 'far off'; o monte verde não é identificado como Ezellohar); Valinor: planície fértil com jardins e campos dourados de trigo (Yavanna); As Pelóri como muralha altíssima de neve, com o lado de fora escuro e liso e coroas de gelo branco (o prompt só diz 'white-capped'); Descrição das Árvores conforme o Silmarillion: Telperion com folhas verde-escuras e prateadas por baixo; Laurelin com cachos de flores como chamas amarelas; Posição das Pelóri: Valinor fica a oeste da muralha, então as montanhas ficam a leste da planície e vistas de dentro, e isso está certo. Mas 'white-capped' sozinho pode virar Alpes comuns, e não a muralha altíssima das Pelóri.; Figura de luz sem rosto: Olórin é um Maia, então não há problema em ser luminoso, mas o prompt não deixa claro que não é Gandalf (sem chapéu azul, sem barba, sem cajado), e o gerador pode inventar um mago. Isso não é proibido, só um risco.; Verde 'rise' genérico, quando o livro nomeia Ezellohar, o monte verde diante do portão oeste de Valmar. Isso não é proibido, mas pode virar outro monte qualquer. |
| I051 | 6 | bloqueio | earendil, guerre-colere, gwaihir, thangorodrim, thorondor, valar | Thangorodrim: precipício/rochedo na face e planície devastada (Anfauglith) descritos como árida e queimada, sem vegetação; Vingilot/Eärendil: navio branco com remos dourados e velas como lua prateada; Eärendil na proa com o Silmaril branco preso à testa; Guerra da Cólera: hoste com estandartes brancos de Vanyar e Noldor, em escala de paisagem (só luz/silhueta); Thorondor: escala de 30 braças, bem maior que as demais águias, com plumagem de águia-real; Navio descrito apenas como 'chama branca': sem remos dourados, velas prateadas ou Silmaril, o gerador pode criar um navio genérico ou de fogo; Dragão sem descrição pode virar o dragão de quatro patas de jogo moderno; a ficha exige alado, negro e gigantesco; Águias sem cor definida podem sair fantasiosas (luminosas, azuis ou branco-fênix); a ficha pede marrom/dourado naturais; Ficha de Gwaihir não cobre a Primeira Era: aqui são as 'great birds of heaven' sob Thorondor, e Gwaihir não deve ser sugerido |
| I052 | 6 | bloqueio | earendil, elfes, guerre-colere, gwaihir, thangorodrim, valar | Navio de Eärendil: casco de madeira branca, remos dourados, velas como lua prateada, Eärendil na proa com o Silmaril preso à testa brilhando branco (o prompt só diz 'shining white ship with bright flame'); Rochedo/precipício na face do Thangorodrim e planície devastada (Ard-galen/Anfauglith) à frente, em vez de só 'darkened northern plain'; Fumaça densa e escura saindo dos topos dos três picos, feitos de cinza e escória (está parcialmente presente, mas 'fiery glow beneath' sugere lava); Águias com aparência natural, tons de águia-real, gigantescas; Thorondor como capitão das aves seria o fiel ao texto; Presença dos Valar/Maiar como luz apenas, sem rosto; 'fiery glow beneath' pode induzir lava vermelha como cenário padrão dos picos (ficha thangorodrim: lava só nos momentos de erupção); Ancalagon como 'gigantic winged black dragon' sem restrição: risco de dragão de quatro patas estilo jogo moderno (ficha guerre-colere); o prompt não descreve a forma; Águias sem descrição de cor: risco de águias brancas/douradas fantasiosas (ficha gwaihir); Silmaril/flame do navio descrito só como 'bright flame': pode sair colorido ou fogo comum; a ficha exige luz branca |
| I053 | 6 | bloqueio | guerre-colere, morgoth, silmarils | Silmarils na coroa de ferro (ficha morgoth: coroa de ferro com Silmarils, vistos como brilho estelar em plano aberto); Hoste de Valinor com estandartes brancos / luz dos Valar que o expulsa (ficha guerre-colere: Maiar/Valar só como luz); 'faint white light behind' fica ambíguo e pode ser lido como uma luz qualquer; a ficha Silmarils pede joias de brilho estelar, não luz difusa genérica; 'seen from very far away' sem ancorar no momento pós-Guerra da Cólera: nada diz que ele é expulso pela hoste vitoriosa; o Morgoth só aparece como figura sozinha |
| I063 | 7 | corrigir | ar-pharazon, gandalf, numenor, sauron | Númenor: o Meneltarma precisa ser descrito (montanha alta e íngreme isolada, cume aberto e sem templo ou construção); Númenor: Armenelos precisa ser descrita como cidade de pedra com torres, sobre uma colina junto ao Meneltarma, com grandes navios no mar; Ar-Pharazôn: insígnias de ouro e porte majestoso precisam ser visíveis (o prompt cita 'robes' e 'crown', mas sem detalhe); Janelas altas atrás do trono mostrando 'the sea' e o Meneltarma sem descrição: o gerador pode inventar um templo grego/romano no cume, que a ficha de Númenor proíbe; 'Vast pale marble hall' sem descrição pode puxar o salão de fantasia genérico ou de filme, sem torres ou arquitetura numenóreana |

## Cena I022 · corrigir (6/10)

A época está correta: Anos das Árvores, sem Sol nem Lua, com Telperion e Laurelin vivas, e Olórin sem as feições do Gandalf (a ficha do Gandalf só cobre o figurino do Cinzento, que ele ainda não usa). Falta descrever Valmar (cúpulas de prata, portões de ouro, sinos), o monte Ezellohar, os campos de Yavanna e a muralha das Pelóri, e as Árvores precisam de detalhes de folha e flor. Fora da ficha: o Silmarillion diz que Olórin vivia em Lórien, com Irmo; cabe como contexto, mas o prompt não precisa mostrar isso.

**Falta do obrigatório:**
- Valmar: cúpulas de prata e portões de ouro na planície, com o monte verde Ezellohar diante do portão oeste (o prompt põe só os portões, 'far off'; o monte verde não é identificado como Ezellohar)
- Valinor: planície fértil com jardins e campos dourados de trigo (Yavanna)
- As Pelóri como muralha altíssima de neve, com o lado de fora escuro e liso e coroas de gelo branco (o prompt só diz 'white-capped')
- Descrição das Árvores conforme o Silmarillion: Telperion com folhas verde-escuras e prateadas por baixo; Laurelin com cachos de flores como chamas amarelas

**Induz ao proibido / contradiz o livro:**
- Posição das Pelóri: Valinor fica a oeste da muralha, então as montanhas ficam a leste da planície e vistas de dentro, e isso está certo. Mas 'white-capped' sozinho pode virar Alpes comuns, e não a muralha altíssima das Pelóri.
- Figura de luz sem rosto: Olórin é um Maia, então não há problema em ser luminoso, mas o prompt não deixa claro que não é Gandalf (sem chapéu azul, sem barba, sem cajado), e o gerador pode inventar um mago. Isso não é proibido, só um risco.
- Verde 'rise' genérico, quando o livro nomeia Ezellohar, o monte verde diante do portão oeste de Valmar. Isso não é proibido, mas pode virar outro monte qualquer.

**Sem ficha:** Telperion e Laurelin (as Duas Árvores) (fundo), Valmar (fundo), Pelóri (fundo), Ezellohar (fundo)

Prompt original:
```
A towering Maia spirit shown only as a figure of radiant silver-white light without visible face or features, standing on a green rise above the fertile plains of Valinor in the Years of the Trees; beyond him the silver-leaved Tree Telperion glows silver and the golden-flowered Tree Laurelin glows gold, their light mingling over the land; distant white-capped mountains of the Pelori wall to the east, the gates of Valmar gleaming gold and silver far off; starry sky, no Sun and no Moon in the sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A towering Maia spirit shown only as a tall figure of radiant silver-white light, with no visible face or features, no hat, no beard and no staff, standing on a green grassy mound before the western gate of a golden-and-silver city in the Years of the Trees; the vast fertile plain of Valinor spreads below him, with gardens and fields of tall golden wheat; in the middle distance the two Trees stand, Telperion with dark green leaves shining silver underneath and drooping silver-white blossoms, and Laurelin with clusters of yellow flowers like flames, their silver and gold lights mingling over the land; far off, the city of Valmar with silver domes and golden gates gleaming in the mingled light; to the east, the Pelóri as a sheer, immensely tall wall of dark smooth mountains crowned with white ice; starry sky, no Sun and no Moon in the sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I051 · bloqueio (6/10)

A cena segue o cânone da ficha guerre-colere: Ancalagon cai sobre os picos que se quebram, Thorondor lidera as águias, Eärendil cruza o céu e a hoste dos Valar aparece só como luz. O prompt, porém, não descreve o obrigatório visível: Vingilot (casco branco, remos dourados, velas prateadas, Silmaril na testa), os estandartes brancos, a escala de Thorondor e o cenário de Thangorodrim. Ancalagon não tem ficha, mas é central e a ficha da Guerra da Cólera o descreve, então uso essa ficha; Vingilot é coberto pela ficha de Eärendil.

**Falta do obrigatório:**
- Thangorodrim: precipício/rochedo na face e planície devastada (Anfauglith) descritos como árida e queimada, sem vegetação
- Vingilot/Eärendil: navio branco com remos dourados e velas como lua prateada; Eärendil na proa com o Silmaril branco preso à testa
- Guerra da Cólera: hoste com estandartes brancos de Vanyar e Noldor, em escala de paisagem (só luz/silhueta)
- Thorondor: escala de 30 braças, bem maior que as demais águias, com plumagem de águia-real

**Induz ao proibido / contradiz o livro:**
- Navio descrito apenas como 'chama branca': sem remos dourados, velas prateadas ou Silmaril, o gerador pode criar um navio genérico ou de fogo
- Dragão sem descrição pode virar o dragão de quatro patas de jogo moderno; a ficha exige alado, negro e gigantesco
- Águias sem cor definida podem sair fantasiosas (luminosas, azuis ou branco-fênix); a ficha pede marrom/dourado naturais
- Ficha de Gwaihir não cobre a Primeira Era: aqui são as 'great birds of heaven' sob Thorondor, e Gwaihir não deve ser sugerido

**Sem ficha:** Ancalagon the Black, Vingilot (fundo)

Prompt original:
```
A storm-dark sky above three black smoking peaks of Thangorodrim, their rock piled as ash and slag, dark smoke pouring from their tops over a devastated plain; a gigantic black winged dragon, Ancalagon the Black, falls from the clouds toward the peaks, which are breaking in his ruin; Thorondor, King of Eagles, with his vast brown and gold wings, and great eagles fly high above; far off, a ship shining with pure white flame, Vingilot, bears Eärendil across the sky; the host of the Valar with white banners in the distance, seen as light and silhouette only; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A storm-dark sky above three black, enormously tall smoking peaks of Thangorodrim, their rock piled as ash and slag with a sheer cliff face, dark foul smoke pouring from their tops over a barren, scorched, devastated plain with no vegetation; a gigantic black winged dragon, Ancalagon the Black, a vast sinuous body with great bat-like wings and no bright colors, falls from the clouds onto the peaks, which are breaking apart in his ruin; high above, Thorondor, King of Eagles, an immense natural golden-eagle with brown and gold plumage and wings spanning far wider than any other bird, leads a flock of great eagles of natural brown and gold plumage, all dwarfed by him; far off in the sky, a ship with white hull and golden oars and sails like the silvery moon, shining with pure white flame, Vingilot, sails among the clouds with a tiny figure at the prow, a single white-gold Silmaril bound upon his brow, seen only as a small distant figure; in the far distance, the host of the Valar and the Vanyar and Noldor marching beneath many white banners, seen only as light and silhouette on the horizon; vast landscape scale, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I052 · bloqueio (6/10)

O prompt acerta no essencial: três picos de cinza e escória, Ancalagon caindo sobre eles, hoste sob estandartes brancos de Vanyar e Noldor em escala de paisagem, águias e Eärendil no céu (ficha guerre-colere, Silmarillion cap. 24). Falta descrever visivelmente o navio de Eärendil (casco branco, remos dourados, velas prateadas, Silmaril branco na testa), a planície devastada e o rochedo, e evitar a lava e águias fantasiosas. A narração diz que o Thangorodrim desmorona, o que combina com a cena. Ancalagon não tem ficha, mas é central: a ficha guerre-colere o cobre suficientemente (dragão alado negro gigantesco caindo sobre os picos), então não bloqueia. Ancalagon sem ficha própria: uso a memória do livro (Silmarillion cap. 24) apenas para a forma geral de dragão alado negro.

**Falta do obrigatório:**
- Navio de Eärendil: casco de madeira branca, remos dourados, velas como lua prateada, Eärendil na proa com o Silmaril preso à testa brilhando branco (o prompt só diz 'shining white ship with bright flame')
- Rochedo/precipício na face do Thangorodrim e planície devastada (Ard-galen/Anfauglith) à frente, em vez de só 'darkened northern plain'
- Fumaça densa e escura saindo dos topos dos três picos, feitos de cinza e escória (está parcialmente presente, mas 'fiery glow beneath' sugere lava)
- Águias com aparência natural, tons de águia-real, gigantescas; Thorondor como capitão das aves seria o fiel ao texto
- Presença dos Valar/Maiar como luz apenas, sem rosto

**Induz ao proibido / contradiz o livro:**
- 'fiery glow beneath' pode induzir lava vermelha como cenário padrão dos picos (ficha thangorodrim: lava só nos momentos de erupção)
- Ancalagon como 'gigantic winged black dragon' sem restrição: risco de dragão de quatro patas estilo jogo moderno (ficha guerre-colere); o prompt não descreve a forma
- Águias sem descrição de cor: risco de águias brancas/douradas fantasiosas (ficha gwaihir)
- Silmaril/flame do navio descrito só como 'bright flame': pode sair colorido ou fogo comum; a ficha exige luz branca

**Sem ficha:** Ancalagon the Black, Thorondor (fundo), Ard-galen / Anfauglith (fundo)

Prompt original:
```
Three immense black peaks of Thangorodrim, threefold towers of ash and slag, breaking and collapsing under the falling body of a gigantic winged black dragon, Ancalagon the Black, rock and dark smoke pouring down from the broken summits, a fiery glow beneath; across the darkened northern plain a host marching under white banners, Vanyar and Noldor in silver armour seen small at the scale of a landscape; above, great eagles wheeling and the shining white ship of Eärendil with its bright flame in the sky; dark foul smoke over the northern sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting on a vast landscape scale: three immense black peaks of Thangorodrim, towers of ash and slag with a sheer crag on the face, breaking and collapsing under the falling body of Ancalagon, a gigantic black winged dragon plunging from the sky in dark, sombre tones, rock and thick dark smoke pouring down from the broken summits, dark and foul smoke rising from the tops and darkening the whole northern sky, only a dull ember glow deep within the rubble; across the ruined, ash-grey devastated plain in front of the mountains, a host marching under white banners, Vanyar and Noldor in silver armour, seen very small and from far away, with a faint radiance of light among them suggesting the unseen Valar; above, great eagles of natural golden-brown eagle plumage, enormous and wheeling in the storm-lit sky; high among them the ship of Eärendil, Vingilot, with white timbers, golden oars and sails like the silver moon, a tiny figure at the prow with a single Silmaril bound to his brow shining pure white flame; no close-up of any face; no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I053 · bloqueio (6/10)

A figura segue a ficha de Morgoth (torre em armadura negra, coroa de ferro, mãos queimadas, escudo enorme, sem rosto) e o rosto está oculto, o que é bom. Falta a coroa com os Silmarils e o contexto da Guerra da Cólera (hoste/luz dos Valar). A Porta da Noite não tem ficha e o texto não a descreve (livre), então ela é central e sem ficha: uso a memória do livro, que só diz 'Door of Night beyond the Walls of the World'. A ficha de Morgoth proíbe Morgoth na Terra-média na Terceira Era, o que não é o caso aqui. A porta pode ser tratada como livre, mas convém sinalizar que precisa de ficha.

**Falta do obrigatório:**
- Silmarils na coroa de ferro (ficha morgoth: coroa de ferro com Silmarils, vistos como brilho estelar em plano aberto)
- Hoste de Valinor com estandartes brancos / luz dos Valar que o expulsa (ficha guerre-colere: Maiar/Valar só como luz)

**Induz ao proibido / contradiz o livro:**
- 'faint white light behind' fica ambíguo e pode ser lido como uma luz qualquer; a ficha Silmarils pede joias de brilho estelar, não luz difusa genérica
- 'seen from very far away' sem ancorar no momento pós-Guerra da Cólera: nada diz que ele é expulso pela hoste vitoriosa; o Morgoth só aparece como figura sozinha

**Sem ficha:** Portas da Noite / Muralhas do Mundo (Door of Night, Walls of the World), Vazio (Void / Timeless Void) (fundo)

Prompt original:
```
Beyond the edge of the world, a giant dark figure like a tower in black armour with an iron crown, utterly faceless, seen from very far away, his hands burned black, a vast black shield at his side, is thrust out through the Door of Night, a vast dark door in the Walls of the World, into a starless black void, tiny in the frame, faint white light behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Beyond the edge of the world, a colossal dark figure standing like a tower, clad in black armour, wearing a great crown of iron set with tiny Silmarils that glitter like white-gold stars, utterly faceless and wrapped in shadow, his hands burned black, a vast sable shield at his side, is driven backwards through the Door of Night, a vast dark gateway in the towering Walls of the World, into a starless black void; he is tiny in the frame, seen from very far away. Behind him, from the world's side, a radiant pure white light of the victorious Powers of the West pours through the gate, with no figures visible, only light. No close-up of any face; romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I063 · corrigir (7/10)

A cena é plausível: Ar-Pharazôn é o rei dourado e furioso, de costas ou distante, sem close de rosto, e o Meneltarma domina o centro da ilha. Porém o Meneltarma aparece só pelo nome, sem a descrição obrigatória (cume aberto, sem templo), o que arrisca um templo no topo, e falta mostrar a cidade de pedra com torres e os navios. Sauron e Gandalf são só citados na narração e não aparecem na imagem, então não entram. Pelo texto da ficha de Númenor, o Meneltarma fica no centro da ilha e Armenelos numa colina junto dele, mas a vista por janelas é livre (a narração não fixa isso). Armenelos e Meneltarma estão descritos na ficha de Númenor, portanto não exigem ficha própria.

**Falta do obrigatório:**
- Númenor: o Meneltarma precisa ser descrito (montanha alta e íngreme isolada, cume aberto e sem templo ou construção)
- Númenor: Armenelos precisa ser descrita como cidade de pedra com torres, sobre uma colina junto ao Meneltarma, com grandes navios no mar
- Ar-Pharazôn: insígnias de ouro e porte majestoso precisam ser visíveis (o prompt cita 'robes' e 'crown', mas sem detalhe)

**Induz ao proibido / contradiz o livro:**
- Janelas altas atrás do trono mostrando 'the sea' e o Meneltarma sem descrição: o gerador pode inventar um templo grego/romano no cume, que a ficha de Númenor proíbe
- 'Vast pale marble hall' sem descrição pode puxar o salão de fantasia genérico ou de filme, sem torres ou arquitetura numenóreana

**Sem ficha:** Armenelos (fundo), Meneltarma (fundo)

Prompt original:
```
Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from behind or far away, face not visible, seated on a high throne at the end of a vast pale marble hall in Armenelos, seen from the far end of the hall; through tall windows behind the throne the lone steep Meneltarma and the sea, his posture tense with anger; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Ar-Pharazôn the Golden, last King of Númenor, a tall, proud, majestic man in golden robes with a golden crown and golden regalia, seen from behind and far away at the end of a vast hall, face not visible, seated on a high golden throne, his posture rigid and tense with anger; the long hall of pale stone in the Númenórean style, with tall columns, seen from the far end; through the tall windows behind the throne, the stone city of Armenelos with its towers on a hill, great tall-masted ships in the harbor and the sea beyond, and in the distance the lone steep tall Meneltarma rising isolated in the center of the island, its summit flat, open and bare, with no temple, no columns and no building of any kind on top; golden and warm light against dark storm clouds; no close-up of any face; romantic 19th-century oil painting in the style of Thomas Cole and Bierstadt, no text, no letters, no frame, no blood, no film or actor likeness
```
