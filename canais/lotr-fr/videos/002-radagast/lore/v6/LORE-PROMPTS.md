# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/002-radagast/cenas.json` · canal `lotr-fr` · 34 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.014 · 04/12/2026 18:04 · `tools/lore_check.py prompts`
- Resultado: passa 1 · corrigir 4 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Ard-galen, Carcharoth, Ered Engrin (Montanhas de Ferro), Montanhas de Ferro (Ered Engrin), Águia gigante

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I003 | 7 | corrigir | mirkwood, radagast | Vestes castanho-terra descritas como cor dominante (o prompt diz 'earthen-brown robes', ok, mas falta reforçar a cor na figura); Floresta sombria de Mirkwood: o prompt pede 'vast ancient forest' com 'glowing sky' e sol baixo, mas a ficha pede luz esverdeada fraca, escuridão sob a copa, trilha élfica estreita, teias e troncos retorcidos com hera e líquen; Associação de Radagast com aves: o prompt tem pássaros comuns, ok; 'Wide glowing sky' com sol poente e céu luminoso sugere floresta clara e ensolarada, contrária à Terceira Era tardia de Mirkwood; 'Ferns and healing herbs' e 'healing' são livres, mas 'glowing' e 'golden dusk' em cena de floresta aberta contradizem a escuridão sob a copa; Águia 'de tamanho natural' e 'golden-brown' é aceitável, mas a ficha de Radagast não associa águia a ele por esta cena; é elemento sem base no texto para esta cena (fica como fundo livre, não é proibido); Radagast 'at the edge' de floresta aberta com cervo e lebre visíveis: a ficha não proíbe, mas o cenário de borda é coerente com Rhosgobel/Grand'Peur |
| I029 | 7 | corrigir | fingon, gwaihir, maedhros, manwe, thangorodrim, thorondor | Fingon deve estar ao pé do precipício, na encosta do Thangorodrim (o texto diz que ele subiu até o sopé onde Maedhros pende), e não numa planície aberta à frente da montanha; Thorondor deve pegar Fingon e levá-lo até a rocha de Maedhros; o prompt diz que ele pega 'the elf' e o leva para cima sem indicar que é Fingon nem para onde vai; Manwë é nomeado como destinatário da prece, mas não há nada visível que o represente; isso está correto, desde que não se desenhe nenhuma figura dele; Ambiguidade sobre qual elfo a águia agarra: a leitura mais natural é Maedhros, mas a ficha de Thorondor e a de Fingon dizem que é Fingon, levado à rocha de Maedhros |
| I032 | 6 | corrigir | angband, beren, luthien, thangorodrim | Planície devastada de Ard-galen à frente do portão (descrita na ficha de Angband, mas o prompt só cita sem descrever bem); Portão como entrada de túnel sob montanhas, sem dar aspecto de fortaleza ao ar livre; Rochedo/precipício na face de Thangorodrim, citado na ficha; Céu escuro e 'foul' ao norte, descrito de forma genérica; Lúthien com o manto de sombra descrito como capa escura de tecido comum e sem o cabelo; a ficha pede que a 'dark robe' seja feita do cabelo dela (ok como livre, mas o prompt diz 'made of her own hair' sem cor azul/flores; isso é aceitável), porém o prompt diz 'dark brown hair' para Beren, que é inferência de casa de Bëor (aceitável); Carcharoth descrito como 'dark wolf-shaped beast' ao fundo, o que é adequado, mas a cena diz 'no wolf or beast in the scene', contradizendo a presença de Carcharoth no portão; Fogo vermelho saindo do portão e fumaça densa em toda a imagem: aceitável como erupção mas sem base textual para 'firelight' constante; Ausência de luz do Silmaril e do momento de saída: a cena mostra Beren caído e Lúthien ajoelhada, não o momento do texto em que ambos atravessam o portão; a cena não diz quando (o livro coloca a fuga logo após o roubo do Silmaril) |
| I034 | 9 | passa | angband, beren, gwaihir, luthien, thangorodrim, thorondor | — |
| I037 | 7 | corrigir | isengard, orthanc, saroumane | Orthanc: pedra negra brilhante, como molhada, com faces facetadas de arestas vivas (o prompt diz só dark stone); Orthanc: quatro pilares poligonais fundidos num só corpo, que se abrem perto do topo em quatro chifres pontiagudos; Orthanc: a grande porta alta no lado leste, acessada por uma escadaria de 27 degraus largos, e as janelas altas e fundas; Orthanc: a plataforma estreita de pedra polida entre os chifres, no alto; 'tall isolated tower' sem os pilares e os chifres sugere um prisma ou cilindro único, proibido pela ficha de Orthanc; 'dark stone' não diz que a pedra é negra e brilhante, o que facilita a leitura de pedra cinza ou opaca; 'at dusk' com luz vermelha e verde: a ficha fala em plumas à noite, então é aceitável, mas convém deixar o crepúsculo mais escuro para a luz das fornalhas aparecer |

## Cena I003 · corrigir (7/10)

Radagast está bem representado: vestes castanho-terra, forma de homem velho, de costas e encapuzado, sem close de rosto, com aves ao redor, como pede a ficha. O problema é a floresta: o prompt pinta um céu aberto e luminoso com sol poente, mas Mirkwood na Terceira Era tardia é escura, com luz esverdeada fraca sob a copa, troncos retorcidos, hera e líquen, e trilha élfica estreita. A águia é livre na ficha, mas não há base para ela nesta cena.

**Falta do obrigatório:**
- Vestes castanho-terra descritas como cor dominante (o prompt diz 'earthen-brown robes', ok, mas falta reforçar a cor na figura)
- Floresta sombria de Mirkwood: o prompt pede 'vast ancient forest' com 'glowing sky' e sol baixo, mas a ficha pede luz esverdeada fraca, escuridão sob a copa, trilha élfica estreita, teias e troncos retorcidos com hera e líquen
- Associação de Radagast com aves: o prompt tem pássaros comuns, ok

**Induz ao proibido / contradiz o livro:**
- 'Wide glowing sky' com sol poente e céu luminoso sugere floresta clara e ensolarada, contrária à Terceira Era tardia de Mirkwood
- 'Ferns and healing herbs' e 'healing' são livres, mas 'glowing' e 'golden dusk' em cena de floresta aberta contradizem a escuridão sob a copa
- Águia 'de tamanho natural' e 'golden-brown' é aceitável, mas a ficha de Radagast não associa águia a ele por esta cena; é elemento sem base no texto para esta cena (fica como fundo livre, não é proibido)
- Radagast 'at the edge' de floresta aberta com cervo e lebre visíveis: a ficha não proíbe, mas o cenário de borda é coerente com Rhosgobel/Grand'Peur

**Sem ficha:** Águia gigante (fundo)

Prompt original:
```
Romantic 19th-century oil painting in the style of Thomas Cole and Albert Bierstadt, dramatic golden dusk light. Radagast the Brown, an old wizard in the shape of an aged man, wearing earthen-brown robes and a brown hood, with a short brown beard and a plain wooden staff, a few small common songbirds around him. He is seen small and from behind, in hooded profile with his face not visible, standing at the edge of a vast ancient forest of huge oaks and beeches with mossy roots, the dark edge of Mirkwood's forest behind him, ferns and healing herbs at his feet, a hare and a deer half-hidden among the trunks. He looks up at a wide glowing sky with the real setting sun low on the horizon, no glowing trees. High above, a single large golden-brown eagle of natural size glides across the sky, exactly two wings, no saddle, no harness, no glowing or fantastical colors, no text, no frame, no blood. No close-up of any face, faces generic and indistinct.
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the style of Thomas Cole and Albert Bierstadt, dim greenish twilight filtering under a dark canopy. Radagast the Brown, an old wizard in the shape of an aged man, seen small and from behind in hooded profile with his face not visible, wearing earthen-brown robes and a brown hood, a plain wooden staff in hand, a few small common songbirds around him. He stands at the edge of a vast ancient forest of huge gnarled oaks and beeches with twisted branches, dark leaves, ivy and lichen on the trunks, and mossy roots; a narrow elven path winds into the shadowed trees behind him, ferns and healing herbs at his feet, a hare and a deer half-hidden among the trunks. Dark squirrels in the branches, faint greenish light, no glowing trees, no bright sky. No close-up of any face, faces generic and indistinct. No text, no frame, no blood, no fantastical colors.
```

## Cena I029 · corrigir (7/10)

Acertos: harpa, arco, Fingon sozinho e em oração a Manwë; Thangorodrim com três picos de cinza e escória, fumaça escura e céu sombrio; Maedhros pendurado pelo pulso direito preso por faixa de aço; Thorondor como águia natural e gigantesca, sem sela ou brilho. Erros: Fingon aparece na planície, quando a ficha manda que ele suba ao pé do precipício, e a águia leva 'o elfo' para cima sem indicar que é Fingon nem que o destino é a rocha de Maedhros.

**Falta do obrigatório:**
- Fingon deve estar ao pé do precipício, na encosta do Thangorodrim (o texto diz que ele subiu até o sopé onde Maedhros pende), e não numa planície aberta à frente da montanha
- Thorondor deve pegar Fingon e levá-lo até a rocha de Maedhros; o prompt diz que ele pega 'the elf' e o leva para cima sem indicar que é Fingon nem para onde vai
- Manwë é nomeado como destinatário da prece, mas não há nada visível que o represente; isso está correto, desde que não se desenhe nenhuma figura dele

**Induz ao proibido / contradiz o livro:**
- Ambiguidade sobre qual elfo a águia agarra: a leitura mais natural é Maedhros, mas a ficha de Thorondor e a de Fingon dizem que é Fingon, levado à rocha de Maedhros

Prompt original:
```
Romantic 19th-century oil painting: Fingon seen from behind, a tall adult Noldor elf prince alone, with long dark hair, a dark-blue cloak and a small harp slung at his back, standing on the grey ash plain at the foot of the northern mountains; he has just loosed an arrow that arcs up into the dark sky, and he lowers his bow while lifting his face and one open hand toward the heavens in prayer to Manwë, Lord of the Breath of Arda. Before him stretches a devastated grey plain of ash and cinder, and beyond it rise the three immense black peaks of Thangorodrim, made of ash and slag, with thick dark smoke pouring from their tops across a dim, foul northern sky; on the nearest peak a sheer dark precipice face, and high on that cliff a tiny dark figure of Maedhros, the tall Noldor elf, hanging from the rock by his right wrist caught in a dark steel band, far away and small. High above, a colossal natural golden-brown eagle, Thorondor, King of Eagles, with enormous outstretched wings spanning about thirty fathoms (some fifty-five metres), many times larger than the tiny elf, descends out of a break in the clouds with powerful talons reaching down to seize the elf and carry him up; ordinary eagle plumage, matte feathers, not luminous, no saddle, no helmet, no reins, no fantastic colours. A soft, pale grey-gold light falls from the cloud break onto the ash plain only, leaving the eagle's feathers dark and natural, with no glow. Faces never seen in close-up; no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting: Fingon seen from behind, a tall adult Noldor elf prince alone, long dark hair, dark-blue cloak, a small harp slung at his back, standing at the foot of a sheer black precipice on the lower northern slopes, on grey ash and cinder; he has just loosed an arrow that arcs up into the dark sky, and he lowers his bow while lifting one open hand toward the heavens in prayer to Manwë, Lord of the Breath of Arda. Beyond the ash plain rise the three immense black peaks of Thangorodrim, made of ash and slag, with thick dark smoke pouring from their tops across a dim, foul northern sky; on the nearest peak a sheer dark precipice face, and high on that cliff a tiny dark figure of Maedhros, the tall Noldor elf, hanging from the rock by his right wrist caught in a dark steel band, far away and small. High above, a colossal natural golden-brown eagle, Thorondor, King of Eagles, with enormous outstretched wings spanning about thirty fathoms (some fifty-five metres), many times larger than the elves, descends out of a break in the clouds with powerful talons gripping Fingon and bearing him up toward the cliff where Maedhros hangs; ordinary eagle plumage, matte feathers, not luminous, no saddle, no helmet, no reins, no fantastic colours. A soft, pale grey-gold light falls from the cloud break onto the ash plain only, leaving the eagle's feathers dark and natural, with no glow. Faces never seen in close-up; no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I032 · corrigir (6/10)

Thangorodrim está bem descrito (três picos, fumaça escura, céu do norte) e o estilo do canal é respeitado, mas faltam o rochedo/precipício e Ard-galen descritos com clareza. O prompt se contradiz ao pedir 'no beast in the scene' e ao colocar Carcharoth no portão; Carcharoth é entidade de fundo com ficha em angband, e deve aparecer só como sombra distante ou ser retirado.

**Falta do obrigatório:**
- Planície devastada de Ard-galen à frente do portão (descrita na ficha de Angband, mas o prompt só cita sem descrever bem)
- Portão como entrada de túnel sob montanhas, sem dar aspecto de fortaleza ao ar livre
- Rochedo/precipício na face de Thangorodrim, citado na ficha
- Céu escuro e 'foul' ao norte, descrito de forma genérica

**Induz ao proibido / contradiz o livro:**
- Lúthien com o manto de sombra descrito como capa escura de tecido comum e sem o cabelo; a ficha pede que a 'dark robe' seja feita do cabelo dela (ok como livre, mas o prompt diz 'made of her own hair' sem cor azul/flores; isso é aceitável), porém o prompt diz 'dark brown hair' para Beren, que é inferência de casa de Bëor (aceitável)
- Carcharoth descrito como 'dark wolf-shaped beast' ao fundo, o que é adequado, mas a cena diz 'no wolf or beast in the scene', contradizendo a presença de Carcharoth no portão
- Fogo vermelho saindo do portão e fumaça densa em toda a imagem: aceitável como erupção mas sem base textual para 'firelight' constante
- Ausência de luz do Silmaril e do momento de saída: a cena mostra Beren caído e Lúthien ajoelhada, não o momento do texto em que ambos atravessam o portão; a cena não diz quando (o livro coloca a fuga logo após o roubo do Silmaril)

**Sem ficha:** Ard-galen (fundo), Carcharoth (fundo), Montanhas de Ferro (Ered Engrin) (fundo)

Prompt original:
```
Romantic 19th-century oil painting, night scene seen from far away: at the edge of a blasted, ash-grey plain of scorched earth and filth (Ard-galen) stretching before a colossal black iron gate set in a vast tunnel mouth beneath the Iron Mountains, three towering black peaks of piled ash and slag (Thangorodrim) rise above the gate, jagged and desolate with a sheer cliff face, thick dark smoke pouring from their tops against a foul, darkened northern sky, faint red firelight glowing from the gate. In the foreground a weary adult mortal man with dark brown hair, plain ragged hunter's clothes and a torn sleeve, lies fallen on the scorched ground, his right arm folded under his dark cloak with the hand out of frame, suffering and exhaustion in his posture, rounded human ears, no blood; beside him kneels a slender elf-maiden with long dark hair as dark as the shadows of twilight, wrapped in a heavy dark shadowy cloak made of her own hair, seen from behind or in distant profile, no jewel held in her hands. Far in the gloom at the gate threshold, a huge dark wolf-shaped beast, Carcharoth, small and distant, half-hidden in smoke. No close-up of any face, faces generic, no armor, no weapons, no horns, no demon wings, no text, no letters, no frame, no blood, no film or actor likeness. No wolf or beast in the scene.
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, night scene seen from far away: a vast desolate plain of scorched ash-grey earth and filth (Ard-galen) stretches before the colossal black iron gate set in a tunnel mouth at the foot of the Iron Mountains; three towering black peaks of piled ash and slag (Thangorodrim) rise above the gate, jagged and sheer, with a steep cliff face on their flank, thick dark foul smoke pouring from their summits against a darkened northern sky, faint red firelight glowing from the gate threshold. In the foreground a weary adult mortal man with dark brown hair, plain ragged hunter's clothes and a torn sleeve, lies fallen on the scorched ground, his right arm folded under his dark cloak with the hand out of frame, exhaustion in his posture, rounded human ears, no blood; beside him kneels a slender elf-maiden with long dark hair as dark as twilight shadows, wrapped in a heavy dark cloak, seen from behind or in distant profile, no jewel held in her hands. Far in the gloom at the gate threshold, a huge dark wolf-shaped shape, small and distant, half-hidden in smoke. No close-up of any face, faces generic, no armor, no weapons, no horns, no demon wings, no text, no letters, no frame, no blood, no film or actor likeness.
```

## Cena I034 · passa (9/10)

Cena fiel: Thorondor com asas de 30 braças, águia natural sem sela, Beren ferido na mão direita sem sangue, Lúthien de vestido azul e manto de flores douradas, Thangorodrim de três picos com fumaça e Angband ao sul das Montanhas de Ferro com Carcharoth no limiar. Gwaihir foi indicado em entidades sem aparecer no prompt, por isso foi retirado; Angband foi incluído porque o portão é mostrado, ainda que não nomeado.

**Sem ficha:** Carcharoth (fundo), Ered Engrin (Montanhas de Ferro) (fundo)

## Cena I037 · corrigir (7/10)

Acertos: a muralha circular de rocha negra com um único arco no sul, a planície sem nenhum verde, as colunas de mármore, cobre e ferro ligadas por correntes, os poços com cúpulas de vapor e a iluminação vermelha e verde seguem a ficha de Isengard (3018). Saruman está bem: vestes de muitas cores que mudam, cabelo e barba brancos com mechas negras, anel, cajado inteiro (cena antes do balcão de 3019), sem close de rosto. Falta: a ficha de Orthanc exige quatro pilares fundidos, topo em quatro chifres e pedra negra brilhante, e o prompt descreve só uma torre escura isolada, o que o gerador tende a transformar num prisma comum.

**Falta do obrigatório:**
- Orthanc: pedra negra brilhante, como molhada, com faces facetadas de arestas vivas (o prompt diz só dark stone)
- Orthanc: quatro pilares poligonais fundidos num só corpo, que se abrem perto do topo em quatro chifres pontiagudos
- Orthanc: a grande porta alta no lado leste, acessada por uma escadaria de 27 degraus largos, e as janelas altas e fundas
- Orthanc: a plataforma estreita de pedra polida entre os chifres, no alto

**Induz ao proibido / contradiz o livro:**
- 'tall isolated tower' sem os pilares e os chifres sugere um prisma ou cilindro único, proibido pela ficha de Orthanc
- 'dark stone' não diz que a pedra é negra e brilhante, o que facilita a leitura de pedra cinza ou opaca
- 'at dusk' com luz vermelha e verde: a ficha fala em plumas à noite, então é aceitável, mas convém deixar o crepúsculo mais escuro para a luz das fornalhas aparecer

Prompt original:
```
Saruman, a tall old wizard with an upright, commanding bearing, seen from behind and in slight profile, face mostly in shadow, only the edge of a long face with a high forehead suggested, white hair and white beard with a few strands of black showing near the ears and lips, wearing a great long cloak woven of all colours that shimmers and changes hue as he moves, flashes of red, blue, violet, green and gold, not a plain smooth white robe, a plain ring faintly glinting on one raised hand, a simple wooden staff in the other; he stands on a low block of dark stone speaking to a crowd of small, indistinct rough men in plain cloaks, their faces turned away from the viewer, inside the great circle of Isengard at dusk: a vast shallow bowl-shaped plain with no green at all, paved with dark stone slabs, long lines of pillars of marble, copper and iron joined by heavy chains, stone-domed pits breathing plumes of vapour, lit faintly from beneath with red and green light, behind them a towering circular ring-wall of black rock like sheer cliffs rising from the flank of the mountain, with a single great arch in the southern wall leading into a long dark tunnel, and in the far centre the tall isolated tower of Orthanc, dark stone, rising from the plain; warm torchlight and eerie coloured vapour glow against deep shadow; no close-up of any face; romantic 19th-century oil painting in the manner of Claude Lorrain and Thomas Cole, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Saruman, a tall old wizard with an upright, commanding bearing, seen from behind and in slight profile, face mostly in shadow, only the edge of a long face with a high forehead suggested, white hair and white beard with a few strands of black showing near the ears and lips, wearing a great long cloak woven of all colours that shimmers and changes hue as he moves, flashes of red, blue, violet, green and gold, not a plain smooth white robe, a plain ring faintly glinting on one raised hand, a simple wooden staff in the other; he stands on a low block of dark stone speaking to a crowd of small, indistinct rough men in plain cloaks, their faces turned away from the viewer, inside the great circle of Isengard at dusk: a vast shallow bowl-shaped plain with no green at all, paved with dark stone slabs, long lines of pillars of marble, copper and iron joined by heavy chains, stone-domed pits breathing plumes of vapour, lit faintly from beneath with red and green light, behind them a towering circular ring-wall of black rock like sheer cliffs rising from the flank of the mountain, with a single great arch in the southern wall leading into a long dark tunnel, and in the far centre the tall isolated tower of Orthanc: a black, gleaming stone peak made of four great many-sided piers fused into one, with sharp faceted edges, the piers splitting near the summit into four sharp pointed horns, a narrow polished platform between the horns high above the plain, a great door high on the eastern side reached by a flight of twenty-seven broad stairs, many tall deep windows like little eyes; warm torchlight and eerie coloured vapour glow against deep shadow; no close-up of any face; romantic 19th-century oil painting in the manner of Claude Lorrain and Thomas Cole, no text, no letters, no frame, no blood, no film or actor likeness
```
