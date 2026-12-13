# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-sonnet-5-5` (API) · custo US$ 0.148 · 12/12/2026 21:39 · `tools/lore_check.py prompts`
- Resultado: passa 2 · corrigir 4 · bloqueio 1
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Ancalagon the Black
- Fichas recomendadas (entidade só de fundo, não bloqueia): Angainor (corrente), Ard-galen, Ered Engrin (Montanhas de Ferro), Orcs, Vingilot (o navio como objeto)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I036 | 6 | corrigir | aule, utumno | Aulë precisa ser descrito como Vala, figura grande e solene, ligada à forja (martelo, bigorna, metal, pedra); o prompt só traz 'broad figure' de avental, que pode virar ferreiro humano ou anão; Ligação visível com a guerra de Utumno ausente: luzes como grandes fogos no norte ou terra tremendo, luz só de estrelas; Atitude humilde e aflita (cabeça baixa, mãos pousadas no martelo) com o martelo e a bigorna visíveis; 'Great forge hall under the mountains' ecoa o salão dos Anões em Middle-earth, sem os Anões; é um risco de confusão e a ficha pede salão subterrâneo só na cena dos Anões. Na cena do martelo/Utumno, melhor situar a forja em Valinor, nas mansões de Aulë, sem sugerir os Anões.; Sem indicação de luz de estrelas: o gerador pode pôr sol ou céu diurno por uma abertura; Forja 'glowing' sem contexto pode parecer fábrica ou ferreiro genérico |
| I037 | 8 | passa | cuivienen, elfes, utumno | — |
| I039 | 6 | corrigir | aule, morgoth, utumno, valar | Silmarils na coroa não se aplica (Utumno é anterior aos Silmarils); mas falta sugerir os Valar de forma majestosa e luminosa, não 'sem forma'; Melkor de Utumno: a ficha de Morgoth manda sugerir mãos negras queimadas só depois dos Silmarils, portanto não exigir; Sugestão de que o cativeiro é conduzido pelos Valar (Tulkas lutou e Aulë forjou a corrente); Terra abalada/luzes como fogos no norte não aparecem como sinal da guerra; Armadura negra, escudo e coroa de ferro vêm da Primeira Era, no duelo com Fingolfin (cap. 18), não da queda de Utumno; é anacronismo de detalhe, embora a ficha permita sugerir a silhueta; 'tall shapeless figures of pale light' pode virar fantasmas; a ficha dos Valar pede luz/silhueta majestosa, com forma |
| I044 | 8 | passa | cuivienen, elfes, valar | — |
| I046 | 7 | corrigir | angband, morgoth, silmarils, thangorodrim | Angband: grande portão/entrada num túnel sob as montanhas, na base, guardado por orcs, com escuridão, fogo e ferro (a narração nomeia Angband e o prompt não mostra o portão); Thangorodrim: rochedo/precipício na face dos picos; Thangorodrim: céu escurecido descrito como 'dark and foul' (o prompt tem céu escurecido, mas sem a fumaça se espalhando pelo céu do norte); O 'dark iron-grey mountain wall of the Ered Engrin' pode ser lido como cadeia natural cinza-clara. Convém deixá-la escura, e os picos de Thangorodrim têm de ser destacados dela, como contrafortes que se projetam |
| I049 | 7 | corrigir | earendil, guerre-colere, silmarils, valar | Silmaril descrito como pequena joia de luz estelar branca-dourada (o prompt já diz isso, mas sem ligar à luz própria); Guerra da Cólera: hoste com estandartes brancos (Vanyar e Noldor) sugerida em escala de paisagem; águias (Thorondor e as grandes aves do céu) em torno de Vingilot, quando a narração fala da Guerra da Cólera; Valar/hoste do Oeste só como luz; mar "escuro" sem contraponto pode sugerir navio escuro; Vingilot deve ficar claramente branco e luminoso; "Eärendil the Mariner ... seen from far behind" não mostra a chegada a Valinor para implorar aos Valar, que é o momento narrado |
| I051 | 6 | bloqueio | earendil, guerre-colere, gwaihir, thangorodrim, thorondor, valar | Thangorodrim: rochedo/precipício na face e planície devastada (Ard-galen/Anfauglith) à frente; o prompt só diz 'devastated plain'; Eärendil: navio branco de remos dourados e velas como lua prateada, com o Silmaril preso à testa brilhando branco; o prompt só diz 'white flame'; Guerra da Cólera: hoste com estandartes brancos, Vanyar e Noldor como figuras em armadura élfica, não só luz; os Maiar/Valar ficam só como luz; Thorondor: escala de 30 braças e garras poderosas; o prompt dá só 'vast wings'; Ancalagon: não há ficha própria; o prompt precisa descrevê-lo como dragão alado negro gigantesco, sem estilo de jogo moderno; Águias: aparência natural de águia-real, sem luminosidade nem cores fantasiosas; 'Gwaihir' (Terceira Era) vem na detecção, mas a cena é da Primeira Era; 'great eagles' deve ser a hoste de Thorondor, sem Gwaihir; 'ship shining with pure white flame' pode gerar navio luminoso fantasioso ou sem remos dourados e velas prateadas; a ficha pede navio branco com Silmaril na testa; Os picos 'breaking in his ruin' sem descrição da forma podem virar vulcão cônico ou montanha natural; a ficha exige três picos de escória, sem lava em quantidade; Os Valar com 'white banners' como luz e silhueta correm o risco de virar exército humano anônimo, sem Vanyar e Noldor |

## Cena I036 · corrigir (6/10)

Segundo a ficha de Aulë, ele deve ser um Vala grande, solene, ligado a forja, martelo e metal, humilde e aflito, nunca agressivo; o prompt acerta no avental, na cabeça baixa e na ausência de rosto. Falta a ligação visível com Utumno (a ficha pede luzes como grandes fogos no norte e terra tremendo, sob luz só de estrelas) e a grandeza de Vala. Nenhuma ficha cobre a cena exata (Aulë se aflige antes da guerra); a aflição é interpretação da narração, não texto do livro.

**Falta do obrigatório:**
- Aulë precisa ser descrito como Vala, figura grande e solene, ligada à forja (martelo, bigorna, metal, pedra); o prompt só traz 'broad figure' de avental, que pode virar ferreiro humano ou anão
- Ligação visível com a guerra de Utumno ausente: luzes como grandes fogos no norte ou terra tremendo, luz só de estrelas
- Atitude humilde e aflita (cabeça baixa, mãos pousadas no martelo) com o martelo e a bigorna visíveis

**Induz ao proibido / contradiz o livro:**
- 'Great forge hall under the mountains' ecoa o salão dos Anões em Middle-earth, sem os Anões; é um risco de confusão e a ficha pede salão subterrâneo só na cena dos Anões. Na cena do martelo/Utumno, melhor situar a forja em Valinor, nas mansões de Aulë, sem sugerir os Anões.
- Sem indicação de luz de estrelas: o gerador pode pôr sol ou céu diurno por uma abertura
- Forja 'glowing' sem contexto pode parecer fábrica ou ferreiro genérico

Prompt original:
```
Aulë the Smith, a powerful broad figure in a dark leather apron seen from behind, standing still with his head bowed in a great forge hall under the mountains, the forge glowing; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting: Aulë the Smith, a Vala of towering, solemn stature, a massive broad-shouldered figure in a dark leather work apron with rolled-up sleeves, no helmet, no armor, no weapons, seen from behind and slightly in profile, standing still with his head bowed and both hands resting on the haft of a great smith's hammer, beside a huge anvil. He stands in a vast vaulted stone forge hall of the Blessed Realm, the forge glowing a low amber-red, with scattered tools, ingots and embers on the floor. Through a tall open arch in the far wall, the night sky holds only cold stars, with no sun and no moon, and far in the north on the horizon a faint red glow as of mighty fires, while the dust in the hall and the stone seem to tremble faintly. Mood of grave sorrow and gentleness, never menace. Small figure scale, face never visible, no close-up of any face, generic anonymous figure with no resemblance to any actor or film character. No dwarves, no trees, no text, no letters, no frame, no blood, no battle.
```

## Cena I037 · passa (8/10)

O prompt segue a ficha de Cuiviénen: lago escuro sob céu só de estrelas, sem sol nem lua, Elfos altos e esguios de vestes simples, pequenos e de costas. Segue também a ficha de Utumno: luzes como grandes fogos no norte, sob montanhas escuras, e terra e águas tremendo, tal como no Silmarillion cap. 3. Utumno aparece só como fortaleza escondida e distante, sem torres góticas, o que é fiel. Uma pequena melhoria possível é reforçar que a fortaleza é subterrânea, mas o prompt já a mantém oculta sob as montanhas.

## Cena I039 · corrigir (6/10)

Cenário certo: estrelas apenas, fortaleza subterrânea, portões quebrados, salões destelhados, Melkor acorrentado com Angainor e rosto oculto, tudo conforme a ficha de Utumno. Falta dar presença majestosa aos Valar (silhuetas de luz com forma, não amorfas) e sinais de guerra. Também convém suavizar o equipamento de Morgoth da Primeira Era, mantendo só a silhueta imensa e a coroa de ferro, que a ficha permite como sugestão.

**Falta do obrigatório:**
- Silmarils na coroa não se aplica (Utumno é anterior aos Silmarils); mas falta sugerir os Valar de forma majestosa e luminosa, não 'sem forma'
- Melkor de Utumno: a ficha de Morgoth manda sugerir mãos negras queimadas só depois dos Silmarils, portanto não exigir
- Sugestão de que o cativeiro é conduzido pelos Valar (Tulkas lutou e Aulë forjou a corrente)
- Terra abalada/luzes como fogos no norte não aparecem como sinal da guerra

**Induz ao proibido / contradiz o livro:**
- Armadura negra, escudo e coroa de ferro vêm da Primeira Era, no duelo com Fingolfin (cap. 18), não da queda de Utumno; é anacronismo de detalhe, embora a ficha permita sugerir a silhueta
- 'tall shapeless figures of pale light' pode virar fantasmas; a ficha dos Valar pede luz/silhueta majestosa, com forma

**Sem ficha:** Angainor (corrente) (fundo)

Prompt original:
```
Under starlight only, no sun and no moon in the sky, the broken gates and unroofed halls of an immense underground fortress carved deep beneath dark northern mountains, colossal pillars and shattered vaults of black stone, dust hanging in the cold air; far away, a giant dark shape like a tower in black armour, a great black shield at its side and a heavy iron crown on its head, utterly faceless, seen only as a silhouette, bound in a huge chain (the Angainor) that is led away by tall shapeless figures of pale light, no human form; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Under starlight only, no sun and no moon in the sky, the broken gates and unroofed halls of an immense underground fortress carved deep beneath dark northern mountains, colossal pillars and shattered vaults of black stone open to the stars, dust hanging in the cold air, a faint red glow as of great fires on the northern horizon and fallen rubble as if the earth had shaken; far away, a colossal dark silhouette like a tower, utterly faceless, a vast iron crown on its head, bound in heavy glowing chains (the Angainor) and led captive by tall majestic figures of pale radiant light with noble silhouettes of robed and armoured Powers, faces unseen, among them a mighty broad-shouldered wrestler-like figure leading the chain; no close-up of any face; no horns, no bat wings, no flaming eye; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no corpses, no film or actor likeness
```

## Cena I044 · passa (8/10)

A cena segue a ficha de Cuiviénen e The Silmarillion cap. 3: lago escuro sob estrelas, sem sol nem lua, Elfos simples, altos e esguios, vistos de costas, e Valar como formas luminosas sem rosto indo à guerra. Ao norte, a ficha cita luzes como de grandes fogos durante a Batalha dos Poderes, o que combina com a marcha rumo ao norte. Não há nada proibido, então o prompt fica como está.

## Cena I046 · corrigir (7/10)

Os três picos negros de cinza e escória com fumaça densa, a planície devastada de Ard-galen e as negativas (sem lava, sem castelo, sem torre) seguem as fichas de Thangorodrim e Angband. Falta mostrar a entrada de Angband (grande portão num túnel sob os picos, com orcs ao redor), que a narração nomeia, e o rochedo na face. Morgoth e os Silmarils são só citados na narração e não aparecem, o que está de acordo com a regra do canal. Ered Engrin e Ard-galen estão descritas nas fichas de Angband e Thangorodrim. Os orcs são apenas fundo.

**Falta do obrigatório:**
- Angband: grande portão/entrada num túnel sob as montanhas, na base, guardado por orcs, com escuridão, fogo e ferro (a narração nomeia Angband e o prompt não mostra o portão)
- Thangorodrim: rochedo/precipício na face dos picos
- Thangorodrim: céu escurecido descrito como 'dark and foul' (o prompt tem céu escurecido, mas sem a fumaça se espalhando pelo céu do norte)

**Induz ao proibido / contradiz o livro:**
- O 'dark iron-grey mountain wall of the Ered Engrin' pode ser lido como cadeia natural cinza-clara. Convém deixá-la escura, e os picos de Thangorodrim têm de ser destacados dela, como contrafortes que se projetam

**Sem ficha:** Ered Engrin (Montanhas de Ferro) (fundo), Ard-galen (fundo), Orcs (fundo)

Prompt original:
```
The three immense jagged black peaks of Thangorodrim, built of ash and slag and black volcanic refuse, their summits wreathed in thick dark smoke, rising above a dark iron-grey mountain wall of the Ered Engrin in the far north; in the foreground a desolate, blighted plain of grey ash and scorched refuse (Ard-galen) stretches toward the mountains under a darkened northern sky; tiny hunched figures of orcs only at the foot of the rock, seen from afar; no lava flow, no castle, no tower, no close-up of any face; romantic 19th-century oil painting, dramatic low light, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The three immense jagged black peaks of Thangorodrim, piled from ash, slag and black volcanic refuse, towering and desolate, thick dark foul smoke pouring from their summits and drifting across the northern sky; the peaks stand as great spurs thrust out from a dark, bare, soot-black wall of the Iron Mountains (Ered Engrin) with no snow and no green; a sheer dark precipice of rock on the face of the peaks; at the base of the mountains, a vast iron-black gateway opening into a tunnel beneath the mountain, lit only by a dull red glow of fire from within, with tiny hunched orc figures gathered at its threshold, seen from afar; in the foreground a desolate, blighted plain of grey ash and scorched refuse (Ard-galen) stretches toward the mountains under a darkened, smoke-stained sky; no lava flow, no castle, no tower, no ornate gate, no close-up of any face; romantic 19th-century oil painting, dramatic low light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I049 · corrigir (7/10)

A ficha de Eärendil está bem coberta: casco branco, remos dourados, velas como lua prateada e Silmaril preso à testa com luz branco-dourada, sem rosto em close. Mas a narração junta a travessia, o pedido aos Valar e a marcha da hoste na Guerra da Cólera, e o prompt mostra só um navio sozinho no mar escuro, sem a hoste de estandartes brancos nem nenhuma luz dos Valar. Dá para consertar mantendo Eärendil como centro e sugerindo a hoste do Oeste ao fundo, como luz.

**Falta do obrigatório:**
- Silmaril descrito como pequena joia de luz estelar branca-dourada (o prompt já diz isso, mas sem ligar à luz própria)
- Guerra da Cólera: hoste com estandartes brancos (Vanyar e Noldor) sugerida em escala de paisagem
- águias (Thorondor e as grandes aves do céu) em torno de Vingilot, quando a narração fala da Guerra da Cólera
- Valar/hoste do Oeste só como luz

**Induz ao proibido / contradiz o livro:**
- mar "escuro" sem contraponto pode sugerir navio escuro; Vingilot deve ficar claramente branco e luminoso
- "Eärendil the Mariner ... seen from far behind" não mostra a chegada a Valinor para implorar aos Valar, que é o momento narrado

Prompt original:
```
Eärendil the Mariner at the prow of Vingilot, his white-timbered ship with golden oars and sails like the silver moon, the Silmaril bound upon his brow shining with white-gold light like a star, sailing a dark western sea, seen from far behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Eärendil the Mariner, a small distant figure standing at the prow of Vingilot, seen from far behind, no face visible; the ship has white timbers, golden oars and sails like the silver moon; a single small Silmaril bound upon his brow shines with its own white-gold starlike light, casting a glow across the ship and the dark western sea. Far ahead on the western horizon, the shore of the Blessed Realm glows with majestic radiant light, and a host of white banners with tiny silvery-armoured Elven warriors gathers on the shore as a vast landscape-scale presence, with the Valar suggested only as towering faceless columns of light behind them. A few great eagles circle in the sky near the ship. Romantic 19th-century oil painting in the manner of Thomas Cole and Claude Lorrain, dramatic light, no close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I051 · bloqueio (6/10)

O prompt acerta no essencial: três picos negros com fumaça, Ancalagon negro caindo, Thorondor e as águias, Vingilot no céu e a hoste de estandartes brancos ao longe, tudo sem rosto, sangue ou texto. Faltam detalhes visíveis obrigatórios das fichas (rochedo na face de Thangorodrim, planície devastada, navio branco de remos dourados com o Silmaril, hoste élfica) e a escala das águias. Ancalagon não tem ficha, mas é central e está descrito na ficha guerre-colere, então não bloqueia; usei a memória do livro (cap. 24) só para o resto.

**Falta do obrigatório:**
- Thangorodrim: rochedo/precipício na face e planície devastada (Ard-galen/Anfauglith) à frente; o prompt só diz 'devastated plain'
- Eärendil: navio branco de remos dourados e velas como lua prateada, com o Silmaril preso à testa brilhando branco; o prompt só diz 'white flame'
- Guerra da Cólera: hoste com estandartes brancos, Vanyar e Noldor como figuras em armadura élfica, não só luz; os Maiar/Valar ficam só como luz
- Thorondor: escala de 30 braças e garras poderosas; o prompt dá só 'vast wings'
- Ancalagon: não há ficha própria; o prompt precisa descrevê-lo como dragão alado negro gigantesco, sem estilo de jogo moderno
- Águias: aparência natural de águia-real, sem luminosidade nem cores fantasiosas

**Induz ao proibido / contradiz o livro:**
- 'Gwaihir' (Terceira Era) vem na detecção, mas a cena é da Primeira Era; 'great eagles' deve ser a hoste de Thorondor, sem Gwaihir
- 'ship shining with pure white flame' pode gerar navio luminoso fantasioso ou sem remos dourados e velas prateadas; a ficha pede navio branco com Silmaril na testa
- Os picos 'breaking in his ruin' sem descrição da forma podem virar vulcão cônico ou montanha natural; a ficha exige três picos de escória, sem lava em quantidade
- Os Valar com 'white banners' como luz e silhueta correm o risco de virar exército humano anônimo, sem Vanyar e Noldor

**Sem ficha:** Ancalagon the Black, Vingilot (o navio como objeto) (fundo)

Prompt original:
```
A storm-dark sky above three black smoking peaks of Thangorodrim, their rock piled as ash and slag, dark smoke pouring from their tops over a devastated plain; a gigantic black winged dragon, Ancalagon the Black, falls from the clouds toward the peaks, which are breaking in his ruin; Thorondor, King of Eagles, with his vast brown and gold wings, and great eagles fly high above; far off, a ship shining with pure white flame, Vingilot, bears Eärendil across the sky; the host of the Valar with white banners in the distance, seen as light and silhouette only; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A storm-dark northern sky above the three black, towering peaks of Thangorodrim, artificial mountains piled from ash and slag, with a sheer cliff face on the central peak and dense dark smoke pouring from all three summits; below stretches a barren, scorched, devastated plain of grey ash, with no vegetation and no lava flows. A gigantic black winged dragon, Ancalagon the Black, with a long serpentine body, vast leathery black wings and no bright colours, falls from the clouds onto the peaks, which are cracking and collapsing beneath his weight. High above, Thorondor, King of Eagles, a natural golden-brown eagle of colossal size with wings spanning thirty fathoms, soars with a host of great brown eagles of realistic plumage, no glow, no saddle. Far off in the sky, a graceful white ship with golden oars and sails like the silver moon, Vingilot, bears a small mariner at its prow with a single white-gold Silmaril bound upon his brow, shining with pure white light, seen only as a distant silhouette. On the far horizon, the host of the West in elven armour marches beneath white banners, with Vanyar and Noldor as tiny silhouettes and the Valar suggested only as radiant light, no visible faces; landscape-scale battle, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no corpses, no film or actor likeness
```
