# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-sonnet-5-5` (API) · custo US$ 0.181 · 12/12/2026 21:40 · `tools/lore_check.py prompts`
- Resultado: passa 3 · corrigir 4 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Ancalagon, Armenelos, Ezellohar, Eönwë, Gandalf (arribada como o último dos Istari, sob forma de ancião cinzento), Meneltarma, Mordor (planícies de cinza e cristas escuras), Pelóri, Telperion e Laurelin (as Duas Árvores), Valmar, Vanyar, Vingilot

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I003 | 6 | corrigir | barad-dur, gandalf, hobbits, orodruin, sauron | Orodruin: cume envolto em fumaça e nuvem ("reeking head swathed in cloud"), base de cinza, rios de lava nos flancos ou fogo reduzido, "smouldering"; Barad-dûr: envolta em sombra/nuvens, num esporão das Ered Lithui; Gandalf: sobrancelhas espessas saindo além da aba, não visíveis de costas, aceitável; ajustar o cajado e a barba sem cravar detalhes de filme; Olho "lidless" de chama vermelha flutuando acima da torre entre nuvens é aceitável, mas "high above it" com "great" pode virar o olho gigante pousado no topo, desenho do filme; precisa ser apenas um clarão vermelho em fenda de nuvem, sem formato de pupila entre chifres; Coerência com o cânone: Gandalf Cinzento nunca esteve diante de Mordor com Barad-dûr e o Orodruin visíveis juntos; no livro, Barad-dûr fica longe, num contraforte ao norte do Orodruin. A composição deve separá-los, com o monte em primeiro plano e a torre mais distante e ao fundo; "Cone of Orodruin smoking faintly" sugere um pico limpo; o livro pede o topo coberto de fumaça e nuvem |
| I004 | 6 | corrigir | elfes, guerre-colere, gwaihir, thangorodrim, valar | Ancalagon, dragão alado negro gigantesco caindo sobre os picos, que se partem; navio luminoso de Eärendil (Vingilot) no céu, com as águias ao redor; céu escurecido sobre o norte, 'dark and foul'; planície devastada (Ard-galen/Anfauglith) diante de Thangorodrim; picos de cinza e escória, descritos como negros, com fumaça densa nos topos; Maiar/Valar apenas como luz, sem forma de figura; 'radiant faceless figures of light among them' misturados à hoste pode virar Valar em armaduras com forma humana; a ficha pede Maiar/Valar só como luz; 'tall elves in pale armour' sem Vanyar nem Noldor e sem sinal de escala pequena; risco de elfos genéricos de fantasia; águias sem contexto podem sair coloridas ou em escala errada; a ficha pede tons de águia-real e águias com Eärendil e Thorondor, não como figuras isoladas |
| I006 | 8 | passa | numenor | — |
| I008 | 8 | passa | valar, valinor | — |
| I010 | 7 | corrigir | gandalf | cajado/figurino identificável como Gandalf Cinzento: manga da capa cinza longa e cachecol prateado estão presentes, mas a cena não indica que é o Cinzento (sem o chapéu azul de aba, a identidade fica só pelo cachecol); cachecol prateado descrito apenas como 'silver scarf' sem a barba branca por cima, aceitável pois só a mão aparece; 'long grey woollen cloak' e 'plain wooden staff' são compatíveis com o livro; risco leve de o gerador criar cajado retorcido de filme ou mão com anel (Narya não deve aparecer) |
| I014 | 6 | corrigir | istari, mithlond | Gandalf já tem ficha (gandalf), mas o prompt não o nomeia; o velho de capa cinza deve ser descrito com as marcas da ficha istari: o menor e mais velho na aparência, cabelo cinzento, veste cinza, apoiado num cajado; Círdan, que viu as chegadas dos Istari, não aparece no cais; a ficha cirdan existe e ele pode ser mostrado ao longe como figura alta e velha de barba longa; Chegada pelo mar vinda do Oeste: o navio deve vir do mar aberto para dentro do firth, com os Portos Cinzentos descritos (cais de pedra cinzenta, casas baixas, grey ships ancorados); Narya só é dada depois por Círdan; não deve aparecer na mão do viajante na chegada; A narração diz 'um navio dos Istari' no plural, mas o plano mostra só um passageiro: é fiel (chegadas separadas), mas o prompt deve deixar claro que é uma única chegada, sem sugerir os cinco juntos. Já está com 'no other passengers', o que está certo; Luz de 'pale autumn light': a ficha de Mithlond fala de outono para a partida; a chegada de c. TA 1000 não tem estação no texto, então é livre e não é erro; O prompt diz 'grey ship with grey sails': compatível com 'grey ships' élficos; evitar proa em cisne (Alqualondë) |
| I129 | 8 | passa | anneau-unique, galadriel, gandalf, hobbits | — |

## Cena I003 · corrigir (6/10)

O prompt acerta no figurino do Gandalf Cinzento (chapéu azul, capa cinza, cachecol prateado, botas), nos pináculos e na "coroa de ferro" de Barad-dûr e na presença sem rosto do Olho. Faltam a descrição visível do Orodruin (cone largo sobre cinza, cume em nuvem, fogo adormecido) e a relação de distância entre o monte e a torre, além do risco de o Olho virar o do filme. Corrigi com base na ficha e na memória do livro, que diz que a vista de Mordor a partir de um lugar elevado fica a oeste, nas Emyn Muil ou na Ithilien.

**Falta do obrigatório:**
- Orodruin: cume envolto em fumaça e nuvem ("reeking head swathed in cloud"), base de cinza, rios de lava nos flancos ou fogo reduzido, "smouldering"
- Barad-dûr: envolta em sombra/nuvens, num esporão das Ered Lithui
- Gandalf: sobrancelhas espessas saindo além da aba, não visíveis de costas, aceitável; ajustar o cajado e a barba sem cravar detalhes de filme

**Induz ao proibido / contradiz o livro:**
- Olho "lidless" de chama vermelha flutuando acima da torre entre nuvens é aceitável, mas "high above it" com "great" pode virar o olho gigante pousado no topo, desenho do filme; precisa ser apenas um clarão vermelho em fenda de nuvem, sem formato de pupila entre chifres
- Coerência com o cânone: Gandalf Cinzento nunca esteve diante de Mordor com Barad-dûr e o Orodruin visíveis juntos; no livro, Barad-dûr fica longe, num contraforte ao norte do Orodruin. A composição deve separá-los, com o monte em primeiro plano e a torre mais distante e ao fundo
- "Cone of Orodruin smoking faintly" sugere um pico limpo; o livro pede o topo coberto de fumaça e nuvem

**Sem ficha:** Mordor (planícies de cinza e cristas escuras) (fundo)

Prompt original:
```
Gandalf the Grey, a small old man seen from behind, standing on a bare hilltop, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible; he faces a far horizon of ash-grey plains and dark ridges of Mordor under a red-smouldering sky, with the cone of Orodruin smoking faintly in the distance; far away on the horizon Barad-dûr, an immense black fortress of many towers and battlements, its topmost tower crowned with cruel pinnacles like an iron crown, and high above it, among dark clouds, a great lidless Eye of red flame, seen only as a distant glowing presence, no body, no figure, no face; romantic 19th-century oil painting, dramatic chiaroscuro light, no close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, dramatic chiaroscuro. Gandalf the Grey, a small old man seen from behind and from a distance, standing on a bare hilltop beyond the borders of Mordor, face not visible: tall pointed blue hat with a wide brim, long grey cloak, silver scarf, long white beard just visible at the side of his neck, immense black boots, leaning on a plain wooden staff. He looks across a vast plain of ash-grey ruin and dark jagged ridges under a smouldering red-brown sky. In the middle distance rises the huge broad cone of Orodruin, its feet founded in ashen ruin, its summit swathed in heavy reeking smoke and cloud, only a dull smouldering glow and thin threads of molten rock in the cracks of its flanks, like a sleeping beast. Far beyond to the north, small on the horizon and dark against the clouds, stands Barad-dûr: an immense black iron fortress of many towers and battlements on a spur of the mountains, its topmost tower crowned with cruel pinnacles like an iron crown, wrapped in shadow and cloud. Above it, only a narrow piercing flicker of red flame stabbing out of the dark clouds, a distant glowing presence, not a giant eyeball resting on the tower, no horns, no body, no figure, no face. No close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness.
```

## Cena I004 · corrigir (6/10)

O prompt acerta nos estandartes brancos, nos três picos negros fumegantes, na batalha em escala de paisagem e nos rostos ocultos (fichas guerre-colere e thangorodrim). Faltam o elemento-chave da ficha, Ancalagon caindo e partindo os picos, e o navio luminoso de Eärendil. Falta também descrever a planície devastada, e as águias precisam de aparência natural. A narração é abstrata ('trois fois... le monde s'est brisé'), então a cena da Guerra da Cólera é uma escolha válida. Ancalagon e Vingilot vêm da ficha guerre-colere e do livro (Silmarillion cap. 24); não há ficha própria, mas ambos pertencem a fichas existentes, então ficam só como fundo.

**Falta do obrigatório:**
- Ancalagon, dragão alado negro gigantesco caindo sobre os picos, que se partem
- navio luminoso de Eärendil (Vingilot) no céu, com as águias ao redor
- céu escurecido sobre o norte, 'dark and foul'
- planície devastada (Ard-galen/Anfauglith) diante de Thangorodrim
- picos de cinza e escória, descritos como negros, com fumaça densa nos topos
- Maiar/Valar apenas como luz, sem forma de figura

**Induz ao proibido / contradiz o livro:**
- 'radiant faceless figures of light among them' misturados à hoste pode virar Valar em armaduras com forma humana; a ficha pede Maiar/Valar só como luz
- 'tall elves in pale armour' sem Vanyar nem Noldor e sem sinal de escala pequena; risco de elfos genéricos de fantasia
- águias sem contexto podem sair coloridas ou em escala errada; a ficha pede tons de águia-real e águias com Eärendil e Thorondor, não como figuras isoladas

**Sem ficha:** Vanyar (fundo), Ancalagon (fundo), Vingilot (fundo), Eönwë (fundo)

Prompt original:
```
The host of the Valar in the War of Wrath: far away, a vast army of tall elves in pale armour marching under white banners toward the three immense black smoking peaks of Thangorodrim in the north, radiant faceless figures of light among them, great eagles in the dark sky, battle only suggested at the scale of a landscape; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The War of Wrath, the end of the First Age, painted at the scale of a vast landscape: in the foreground a distant, tiny, far-off host of tall slender Elves of the Vanyar and Noldor in pale silver armour marches in ranks beneath countless white banners across a ruined, ash-grey devastated plain, seen only as small figures from behind, faces never visible; above and among them shine a few pillars and veils of pure radiant white-gold light, the Valar and Maiar as light only, with no bodies and no faces. In the north rise the three immense black peaks of Thangorodrim, made of ash and slag, with thick dark smoke pouring from their summits into a dark, foul, stormy sky; a colossal winged black dragon, Ancalagon, is falling from the sky onto the peaks, which crack and break apart in his ruin. High in the sky a small ship of shining white flame (Vingilot) glows with Eärendil, and around it wheel great eagles of natural golden-brown plumage like real golden eagles, enormous, with two wings only. Battle is only suggested at the scale of the landscape, with smoke, firelight and storm clouds. No close-up of any face; romantic 19th-century oil painting in the manner of Bierstadt and Thomas Cole, dramatic light, no text, no letters, no frame, no blood, no corpses, no film or actor likeness
```

## Cena I006 · passa (8/10)

A cena segue a ficha de Númenor: onda verde coroada de espuma, cidade portuária de torres de pedra e o Meneltarma como montanha isolada, íngreme, de cume aberto e sem templo, sem pessoas e sem corpos na água. Meneltarma e Armenelos estão descritos dentro da ficha de Númenor, então não precisam de ficha própria. Pontos fracos menores: a vista não mostra a ilha em forma de estrela, o que é aceitável numa vista de longe, e o abismo e as nuvens-águia são de outro momento da Queda.

**Sem ficha:** Meneltarma (fundo), Armenelos (fundo)

## Cena I008 · passa (8/10)

O prompt segue as fichas: os Valar são silhuetas de luz sem rosto, num círculo de tronos ao ar livre (Máhanaxar) junto aos portões dourados de Valmar. Valmar tem cúpulas de prata e sinos, há planície de trigo dourado, o monte verde Ezellohar diante do portão oeste, as Pelóri com gelo e a luz das Duas Árvores, sem Sol e sem templo grego. Valmar, Ezellohar, Pelóri e as Árvores não têm ficha própria, mas estão descritas dentro da ficha de valinor, e o prompt as descreve. Ponto menor, de memória do livro: as Pelóri ficam atrás da cidade, a leste, e o ponto de vista a partir da planície é coerente.

**Sem ficha:** Valmar (fundo), Ezellohar (fundo), Pelóri (fundo), Telperion e Laurelin (as Duas Árvores) (fundo)

## Cena I010 · corrigir (7/10)

O enquadramento só na mão e na manga respeita a regra de rosto e é compatível com a ficha: capa cinza longa e cachecol prateado. Falta garantir que a mão não traga anel vermelho em destaque (Narya era mantido em segredo) e que o cajado seja simples, não o retorcido do filme. Também convém indicar a ponta da barba branca e a aba do chapéu azul para fixar a identidade.

**Falta do obrigatório:**
- cajado/figurino identificável como Gandalf Cinzento: manga da capa cinza longa e cachecol prateado estão presentes, mas a cena não indica que é o Cinzento (sem o chapéu azul de aba, a identidade fica só pelo cachecol)
- cachecol prateado descrito apenas como 'silver scarf' sem a barba branca por cima, aceitável pois só a mão aparece

**Induz ao proibido / contradiz o livro:**
- 'long grey woollen cloak' e 'plain wooden staff' são compatíveis com o livro; risco leve de o gerador criar cajado retorcido de filme ou mão com anel (Narya não deve aparecer)

Prompt original:
```
An old man's hand in a long grey woollen cloak sleeve closed into a loose fist resting on the knob of a plain wooden staff, the end of a silver scarf hanging beside it, nothing visible in the hand, warm firelight, only the hand and sleeve visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
An old man's hand and forearm emerging from the wide sleeve of a long grey woollen cloak, fingers closed into a loose fist resting on the knob of a plain, straight, smooth wooden staff with no twisted roots or carvings; a silver scarf hangs beside it with the tip of a long white beard lying over it, and the edge of a tall pointed blue hat brim just visible at the top of the frame; the hand is bare of rings and jewellery, nothing visible in the hand, weathered skin; warm firelight, only the hand, sleeve, scarf and beard tip visible; no face, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I014 · corrigir (6/10)

O prompt acerta no firth cinzento, na paleta, no crepúsculo, na chegada de um só viajante e no ancião cinzento de cajado (ficha istari: Gandalf 'grey-haired and grey-clad, and leaning on a staff'). Faltam descrever o porto como porto élfico de pedra baixa com outros grey ships, a menor estatura do viajante e a presença de Círdan no cais, que viu os desembarques; o texto 'elven harbour' sozinho pode virar cidade mediterrânea.

**Falta do obrigatório:**
- Gandalf já tem ficha (gandalf), mas o prompt não o nomeia; o velho de capa cinza deve ser descrito com as marcas da ficha istari: o menor e mais velho na aparência, cabelo cinzento, veste cinza, apoiado num cajado
- Círdan, que viu as chegadas dos Istari, não aparece no cais; a ficha cirdan existe e ele pode ser mostrado ao longe como figura alta e velha de barba longa
- Chegada pelo mar vinda do Oeste: o navio deve vir do mar aberto para dentro do firth, com os Portos Cinzentos descritos (cais de pedra cinzenta, casas baixas, grey ships ancorados)
- Narya só é dada depois por Círdan; não deve aparecer na mão do viajante na chegada

**Induz ao proibido / contradiz o livro:**
- A narração diz 'um navio dos Istari' no plural, mas o plano mostra só um passageiro: é fiel (chegadas separadas), mas o prompt deve deixar claro que é uma única chegada, sem sugerir os cinco juntos. Já está com 'no other passengers', o que está certo
- Luz de 'pale autumn light': a ficha de Mithlond fala de outono para a partida; a chegada de c. TA 1000 não tem estação no texto, então é livre e não é erro
- O prompt diz 'grey ship with grey sails': compatível com 'grey ships' élficos; evitar proa em cisne (Alqualondë)

**Sem ficha:** Gandalf (arribada como o último dos Istari, sob forma de ancião cinzento) (fundo)

Prompt original:
```
A single grey ship with grey sails gliding toward a grey stone quay of an elven harbour, the Grey Havens, at the head of a long narrow firth enclosed by grey hills and distant mountains at dusk, pale autumn light, mist on the water; one lone old wanderer in a long grey cloak stands alone at the prow, leaning on a wooden staff, seen from behind and small in the frame, with no other passengers aboard; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A single grey elven ship with pale grey sails and a plain curved prow (no swan-head), gliding in from the open western sea up a long narrow firth toward a grey stone quay of the Grey Havens at dusk; the firth is enclosed by steep grey-green hills and distant bluish mountains, with low houses and storehouses of grey stone along the shore and a few other grey ships moored, no white marble city, no colonnades, no towers; pale autumn light, silver mist on the water; on the foredeck stands one lone old wanderer, shorter than a tall man, in a long plain grey cloak and grey hood with a grey-haired head, leaning on a wooden staff, seen from behind and small in the frame, with no other passengers aboard and no ring visible; on the quay far ahead a very tall old elf with a long grey beard in a dark grey robe stands waiting, tiny and in silhouette; no close-up of any face; romantic 19th-century oil painting in the manner of Claude Lorrain and Thomas Cole, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I129 · passa (8/10)

O prompt descreve tudo o que a ficha de Galadriel exige: muito alta, toda de branco, cabelo de ouro profundo, bacia de prata larga e rasa em pedestal baixo como árvore ramificada, jarro de prata, vale verde, noite e mallorns de tronco cinza-prata com folhas douradas. O hobbit tem pés grandes e descalços, cabelo castanho encaracolado e sem barba, e o Anel é um aro de ouro liso sem pedra, conforme a ficha do Anel. Gandalf, citado na narração, não aparece na cena. Cena fiel ao Espelho (FotR II.7), em que Frodo oferece o Anel e ela recusa. Obs. de memória do livro: Frodo é o hobbit, o que bate.
