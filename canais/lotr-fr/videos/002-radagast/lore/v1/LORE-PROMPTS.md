# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/002-radagast/cenas.json` · canal `lotr-fr` · 34 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-sonnet-5-5` (API) · custo US$ 0.450 · 04/12/2026 17:47 · `tools/lore_check.py prompts`
- Resultado: passa 10 · corrigir 9 · bloqueio 1
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Fingon
- Fichas recomendadas (entidade só de fundo, não bloqueia): Anfauglith / Ard-galen (planície diante de Thangorodrim), Fangorn (floresta), Ilmarin, Manwë (figura nas nuvens), Montanhas Nebulosas (extremo sul, flanco da montanha de Isengard), Pelóri, Pelóri (muralha de montanhas), Valmar (cúpulas de prata), Yavanna (figura nas nuvens)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I003 | 6 | corrigir | gwaihir, radagast | Radagast com vestes castanho-terra e aves: ok, mas sem associação clara a borda de Mirkwood/Grande Floresta; Águia gigantesca (Gwaihir) descrita como enorme, de plumagem natural de águia-real; no prompt é só 'a great eagle' perto da figura; Águia sem escala descrita: pode sair do tamanho de uma águia real (ficha gwaihir proíbe águia pouco maior que um passageiro); Cores fantasiosas/luminosas: 'translucent faint luminous' figuras com manto azul e cetro de safira podem contaminar a águia e sugerir azul/branco-ouro; Aves pousadas no cajado: risco de remeter ao chapéu com ninho/passarinhos do filme, melhor aves ao redor e não sobre a cabeça; Cena de Manwë e Yavanna não está no livro como visão de Radagast: é invenção, tratar como alegoria livre e evitar pose de cena canônica |
| I004 | 7 | corrigir | gandalf, gwaihir, isengard, orthanc | Gandalf de pé no pináculo de Orthanc no momento do resgate: a ficha exige o topo, mas o prompt mostra a águia já voando para longe, sem a plataforma polida entre os chifres nem o momento da chegada; Escadaria de 27 degraus e porta alta no lado leste de Orthanc (opcional se a torre só aparecer de longe, mas a ficha a lista como entrada única); Muralha de Isengard com um único portão em arco no lado sul, e a fenda de acesso da planície; Casas e janelas escavadas na face interna da muralha, poços com cúpulas de pedra e fileiras de colunas ligadas por correntes; Narya não deve aparecer, mas o Gandalf precisa trazer o cachecol prateado e as sobrancelhas espessas se visível; de costas, bastam chapéu azul, capa cinza e barba; Gwaihir deve ser descrito como águia carregando Gandalf com as garras ou nas costas; o prompt usa 'nas costas', o que o livro admite sem proibir (a ficha cita 'claw' só em Zirakzigil); Cena de 'voando para longe do cume' sem Gandalf de pé no pináculo antes da partida: não contradiz o livro, mas a ficha pede que o resgate mostre Gandalf no topo; aceitável se a águia pousa/paira junto ao pináculo; Ausência de descrição do Gandalf ainda como Cinzento: o prompt o descreve com capa cinza e chapéu azul, o que está correto; sem problema; Risco de a torre sair com pináculo esguio de várias garras (filme) se os quatro chifres não forem enfatizados; o prompt já nega isso, mas pode ser reforçado com os quatro pilares visíveis; Risco de a planície sair com poços abertos e fornalhas a céu aberto (filme): o prompt diz 'shafts', mas deve dizer que as forjas são subterrâneas e que só cúpulas de pedra e vapor aparecem |
| I007 | 5 | corrigir | cirdan, gandalf, mithlond, valinor | Mithlond: navio da partida deve ser BRANCO (o prompt diz 'grey ship with a pale sail'); a ficha diz que o navio da última partida é branco; Mithlond: porto élfico na foz longa e estreita, com as montanhas ao redor, descrito como o golfo de Lhûn, ok, mas falta o contexto da cena do cais com a figura única que o prompt não identifica; Figura central ambígua: se for Círdan, falta barba longa, aparência velha e grisalha, olhos brilhantes como estrelas; se for Gandalf, falta o cabelo branco como neve e a veste branca reluzente; Figura 'aged in body yet unbent, with raven-black hair' em túnica branca: não corresponde a Círdan (alto, barba longa, grisalho e velho) nem ao Gandalf Branco (cabelo branco como neve); cabelo preto induz um elfo padrão jovem; Sem barba: Círdan sem barba é proibido pela ficha; Navio cinza com vela pálida: o navio da última partida é branco; 'grey ships' são os navios élficos em geral; 'alone, with no one else arriving with him': contradiz a partida de 3021, em que a comitiva chega e Círdan os recebe, e Gandalf está de pé ao lado de um grande cavalo cinzento; Se a cena for a chegada de alguém vindo do mar do oeste (navio vindo de Valinor): contradiz o cânone do Mithlond, onde os navios partem do porto rumo ao Oeste; a ficha de Valinor diz que depois da Queda de Númenor só a Estrada Reta leva até lá, e navios não chegam de lá em Mithlond na narrativa dos livros |
| I008 | 7 | corrigir | mirkwood, radagast | Floresta com escuridão quase total sob a copa e luz esverdeada fraca (Mirkwood, Terceira Era tardia); Radagast mostrado como mago idoso com forma de homem velho, com associação a ervas além dos bichos; Clareira ensolarada com luz dourada de outono e bruma quente: a ficha de Mirkwood proíbe floresta clara/ensolarada na Terceira Era tardia; a clareira de borda pode ter sol, mas a floresta atrás deve ser sombria; Radagast a pé: a ficha pede viagem a cavalo em cena de TA 3018; a cena em Rhosgobel/borda é livre, mas ele em caminhada isolada sem cavalo pode contradizer; Aves pousadas no cajado e nos ombros e bichos 'ao redor' sem limite podem lembrar o cenário de filme de personagem-bobo se exagerado; o prompt já evita ninho na cabeça, mas convém reforçar dignidade |
| I009 | 8 | passa | gwaihir, manwe, taniquetil | — |
| I012 | 8 | passa | radagast, yavanna | — |
| I013 | 7 | corrigir | radagast, saroumane, valinor | Valmar: portões de ouro e cúpulas de prata na planície, sinos (só 'distant silver domes' vagas); Luz coerente com a época: Árvores (luz dourada e prateada misturada, sem Sol) ou Sol/Lua; o prompt põe 'sunlight' e 'clear daytime sky' sem definir época; Radagast: o prompt não reforça as aves como associação visível além de um pássaro comum (ok, mas sem tom de cena de mata/bichos); Pelóri: lado de fora negro e liso com coroas de gelo, e não só 'sheer mountains' com neve; Cena em Valinor com 'sunlight' e céu diurno: antes da vinda dos Istari (TA ~1000) não havia Sol nem Árvores vivas contemporâneas à partida deles; Saruman e Radagast saem de Valinor na Era das Árvores ou antes, então a luz coerente é o 'mingling' das Árvores (ou Sol, mas depois do Escurecimento, que é incoerente com eles ainda lá). Cravar 'sol' é contradição temporal; Saruman com cabelo negro e túnica branca está correto para a chegada (UT), mas 'cold, stiff, proud posture' é livre; sem problema; Salão 'of pale gold and silver' é aceitável, mas 'slender carved arches' e salão alto aproximam de Tirion/Gondor se não for dourado/prateado; manter sem branco escalonado |
| I014 | 9 | passa | radagast | — |
| I015 | 7 | corrigir | radagast | Em cena de viagem (TA 3018) a ficha exige Radagast a cavalo, não a pé; o prompt o mostra caminhando; Radagast a pé: a ficha diz que em viagem ele vai a cavalo, não a pé nem de trenó; O cajado e a ausência de montaria podem sugerir um mendigo ou andarilho; a ficha proíbe aparência de mendigo ou bobo |
| I017 | 8 | passa | aule, nains | — |
| I018 | 9 | passa | yavanna | — |
| I020 | 8 | passa | ents | — |
| I023 | 7 | corrigir | gwaihir, taniquetil, thorondor | Taniquetil: cordilheira enorme (Pelóri) à beira do mar, o pico como parte dela e não isolado; Taniquetil: o pico alto e branco, com neve eterna, precisa se destacar como o mais alto de uma muralha de montanhas junto ao mar; Águias: a sugestão de que são mensageiras de Manwë, voando em grupo por seu monte, não está explícita; Taniquetil aparece como montanha solitária emergindo de um mar de nuvens, sem a cordilheira das Pelóri nem o mar, o que sugere montanha isolada; Brilho de aurora no horizonte vindo de trás das águias: em Valinor a luz vem das Árvores ou das estrelas, e o amanhecer solar não se aplica (a cena é livre quanto à época, mas o prompt crava um detalhe sem respaldo) |
| I024 | 8 | passa | manwe, taniquetil, valinor | — |
| I025 | 9 | passa | gwaihir | — |
| I026 | 8 | passa | gwaihir | — |
| I027 | 7 | corrigir | maedhros, thangorodrim | Pulso DIREITO explicitamente (o prompt diz apenas 'one wrist'); Faixa/band de aço descrita como aço, presa à rocha; Outro braço pendente; Figura alta, elfo Noldor adulto; Contrafortes e portões de Angband na base não indicados, mas são livres; 'hanging by one wrist' sem especificar o direito pode gerar pulso esquerdo ou ambos os pulsos; 'no castle or tower on top' e demais negativas estão bem formuladas, mas 'three towers' pode ser lido como torres góticas; falta reforçar massas de escória e cinza; Nenhum orc vigiando deve ser mostrado (livro: orcs ficaram nas cavernas) |
| I028 | 8 | passa | fingon, thangorodrim | — |
| I029 | 7 | corrigir | fingon, manwe, thangorodrim, thorondor | Thorondor: nome e papel ausentes; o prompt não indica que a águia está descendo para pegar Fingon nas garras (resgate); Thangorodrim: rochedo/precipício deveria ser a face onde Maedhros foi pendurado, e o prompt não deixa claro que é a face do pico; Escala de Thorondor: envergadura de 30 braças (~55 m), mostrada de forma quantificada ou claramente colossal; Fingon: a cena é fiel (sozinho, de costas, arco, harpa, oração a Manwë), mas a flecha lançada não aparece e o pedido dirigido a Manwë não fica visível; Possível ambiguidade de 'golden-brown eagle' com 'shaft of pale light': o feixe de luz pode sugerir penas luminosas, o que é proibido; deve iluminar o céu, não a águia; Fingon 'alone' deve incluir o arco e a flecha em pleno ar, pois o livro diz que ele lançou a flecha ao invocar Manwë antes de a águia aparecer |
| I030 | 6 | bloqueio | gwaihir, thangorodrim, thorondor | Thangorodrim: três picos negros (só 'jagged towers'); falta a planície devastada de Ard-galen/Anfauglith à frente e o céu escurecido, 'dark and foul upon the northern sky'; Thangorodrim: falta o rochedo/precipício na face, onde Maedhros foi pendurado, e que a cena deveria mostrar; Cena de resgate de Maedhros: falta a figura de Maedhros preso pelo pulso ao precipício, e o elfo na borda deve ser Fingon, não um elfo anônimo; Escala: 'far wider than a hill is long' é vago, e a envergadura de 30 braças (~55 m) deve vir descrita visualmente; Cena ambígua: Fingon, elfo que sobe até a rocha de Maedhros, aparece como 'tiny elf figure on a ledge'. No livro Fingon escala sozinho o rochedo e Thorondor o carrega, a figura não está 'levantando os braços' de uma saliência qualquer; Poderia sugerir neve/céu limpo ('high cold clouds') em vez do céu escurecido e fumacento de Thangorodrim |

## Cena I003 · corrigir (6/10)

Radagast está bem descrito (velho, castanho-terra, barba curta, aves, borda de floresta, de costas). O problema está nas figuras nas nuvens: Manwë (ficha ausente) e Yavanna (ficha presente no índice mas só como fundo alegórico) são inventadas como visão, e a águia ao lado de Manwë não indica a escala nem a plumagem de águia-real exigidas pela ficha de Gwaihir. Como é só fundo alegórico, sem bloqueio; corrijo a águia e deixo as figuras como nuvens-alegoria discretas.

**Falta do obrigatório:**
- Radagast com vestes castanho-terra e aves: ok, mas sem associação clara a borda de Mirkwood/Grande Floresta
- Águia gigantesca (Gwaihir) descrita como enorme, de plumagem natural de águia-real; no prompt é só 'a great eagle' perto da figura

**Induz ao proibido / contradiz o livro:**
- Águia sem escala descrita: pode sair do tamanho de uma águia real (ficha gwaihir proíbe águia pouco maior que um passageiro)
- Cores fantasiosas/luminosas: 'translucent faint luminous' figuras com manto azul e cetro de safira podem contaminar a águia e sugerir azul/branco-ouro
- Aves pousadas no cajado: risco de remeter ao chapéu com ninho/passarinhos do filme, melhor aves ao redor e não sobre a cabeça
- Cena de Manwë e Yavanna não está no livro como visão de Radagast: é invenção, tratar como alegoria livre e evitar pose de cena canônica

**Sem ficha:** Yavanna (figura nas nuvens) (fundo), Manwë (figura nas nuvens) (fundo)

Prompt original:
```
Romantic 19th-century oil painting in the style of Thomas Cole and Albert Bierstadt, dramatic golden dusk light. Radagast the Brown, an old wizard in the shape of an aged man, wearing earthen-brown robes and a brown hood, with a short brown beard and a plain wooden staff where small songbirds perch. He is seen small and from behind, in hooded profile with his face not visible, standing at the edge of a vast ancient forest of huge oaks and beeches with mossy roots and herbs at his feet. He looks up at a wide glowing sky. High among soft luminous clouds appear two vast, faint, translucent majestic figures, serene and benevolent, not stormy or threatening. On the left is a tall regal figure in deep blue robes holding a slender sapphire sceptre, a great eagle soaring beside him, his calm presence ruling the winds. On the right is a tall woman robed in rich green, surrounded by leaves, vines and fields of golden wheat, her gentle presence tied to the growing earth. The sun is setting in the sky, with no glowing trees. No close-up of any face, faces generic and indistinct, no text, no frame, no blood.
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the style of Thomas Cole and Albert Bierstadt, dramatic golden dusk light. Radagast the Brown, an old wizard in the shape of an aged man, wearing earthen-brown robes and a brown hood, with a short brown beard and a plain wooden staff, a few small common songbirds perched on the staff and fluttering around him. He is seen small and from behind, in hooded profile with his face not visible, standing at the edge of a vast ancient forest of huge oaks and beeches with mossy roots and herbs at his feet. He looks up at a wide glowing sky. High among soft luminous clouds appear two vast, faint, translucent majestic figures like cloud-visions, serene and benevolent, not stormy or threatening. On the left is a tall regal figure in deep blue robes holding a slender sceptre, his calm presence ruling the winds; far beside him in the sky soars a gigantic natural great eagle with the plain brown and golden plumage of a golden eagle, enormous in scale with a wingspan many times a man's height, no saddle, no harness, no glowing or fantastical colors, exactly two wings. On the right is a tall woman robed in rich green, surrounded by leaves, vines and fields of golden wheat, her gentle presence tied to the growing earth. The sun is setting in the sky, with no glowing trees. No close-up of any face, faces generic and indistinct, no text, no frame, no blood.
```

## Cena I004 · corrigir (7/10)

O prompt acerta a noite de lua, a águia natural gigantesca sem sela, o Gandalf cinzento de chapéu azul, a pedra negra facetada de Orthanc com quatro chifres e a planície sem verde com vapores vermelho/azul/verde (fichas orthanc, gwaihir, isengard). Falta ancorar a muralha com o portão único em arco ao sul, as cúpulas de pedra sobre poços subterrâneos (evitar poços abertos de filme) e deixar claro que a águia acaba de levantar do pináculo, conforme 'he bore me away'.

**Falta do obrigatório:**
- Gandalf de pé no pináculo de Orthanc no momento do resgate: a ficha exige o topo, mas o prompt mostra a águia já voando para longe, sem a plataforma polida entre os chifres nem o momento da chegada
- Escadaria de 27 degraus e porta alta no lado leste de Orthanc (opcional se a torre só aparecer de longe, mas a ficha a lista como entrada única)
- Muralha de Isengard com um único portão em arco no lado sul, e a fenda de acesso da planície
- Casas e janelas escavadas na face interna da muralha, poços com cúpulas de pedra e fileiras de colunas ligadas por correntes
- Narya não deve aparecer, mas o Gandalf precisa trazer o cachecol prateado e as sobrancelhas espessas se visível; de costas, bastam chapéu azul, capa cinza e barba
- Gwaihir deve ser descrito como águia carregando Gandalf com as garras ou nas costas; o prompt usa 'nas costas', o que o livro admite sem proibir (a ficha cita 'claw' só em Zirakzigil)

**Induz ao proibido / contradiz o livro:**
- Cena de 'voando para longe do cume' sem Gandalf de pé no pináculo antes da partida: não contradiz o livro, mas a ficha pede que o resgate mostre Gandalf no topo; aceitável se a águia pousa/paira junto ao pináculo
- Ausência de descrição do Gandalf ainda como Cinzento: o prompt o descreve com capa cinza e chapéu azul, o que está correto; sem problema
- Risco de a torre sair com pináculo esguio de várias garras (filme) se os quatro chifres não forem enfatizados; o prompt já nega isso, mas pode ser reforçado com os quatro pilares visíveis
- Risco de a planície sair com poços abertos e fornalhas a céu aberto (filme): o prompt diz 'shafts', mas deve dizer que as forjas são subterrâneas e que só cúpulas de pedra e vapor aparecem

**Sem ficha:** Montanhas Nebulosas (extremo sul, flanco da montanha de Isengard) (fundo)

Prompt original:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Albert Bierstadt, dramatic moonlight, no text, no frame, no blood. On a night of full moon with silver-edged clouds, a gigantic natural Great Eagle of the North, a real golden eagle in form with brown and golden plumage, exactly two broad wings and two taloned legs (not a griffin, no dragon traits, no glowing or metallic feathers), far larger than its rider, with no saddle, reins or harness, flies away from the summit of Orthanc, carrying on its back a tiny old man seen small and from behind: long grey cloak, tall pointed blue hat with a brim, long white beard blowing in the wind, a wooden staff in hand. Orthanc is a tall tower of hard black stone that gleams as if wet, made of four mighty many-sided piers with sharp, freshly chiselled-looking edges welded into one body, opening near the summit into exactly four sharp spear-point horns around a narrow floor of polished stone (not a smooth cylinder or single prism, not a slender spiky crown of many claws). Far below, the great ring of Isengard: a circular wall of black rock like towering cliffs springing from the dark flank of the southernmost mountains, enclosing a shallow bowl-shaped plain with no green thing in it, dark paved roads and lines of pillars converging on the tower, and plumes of smoke and vapour rising from many shafts, lit from beneath with red, blue and venomous green light. Small distant figures only; no close-up of any face.
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Albert Bierstadt, dramatic moonlight, no text, no frame, no blood. On a night of full moon with silver-edged clouds, a gigantic natural Great Eagle of the North, a real golden eagle in form with brown and golden plumage, exactly two broad wings and two taloned legs (not a griffin, no dragon traits, no glowing or metallic feathers), far larger than its rider, with no saddle, reins or harness, has just lifted off from the summit of Orthanc and climbs into the moonlit air, carrying on its back a tiny old man seen small and from behind: long grey cloak, tall pointed blue hat with a brim, long white beard blowing in the wind, a wooden staff in hand. Orthanc is a tall tower of hard black stone that gleams as if wet, made of four mighty many-sided piers with sharp, freshly chiselled-looking edges welded into one body, opening near the summit into exactly four sharp spear-point horns around a narrow floor of polished stone marked with faint strange signs (not a smooth cylinder or single prism, not a slender spiky crown of many claws); a few tall narrow deep-set windows like little eyes in its walls, and a great door high above the ground at the foot of a steep flight of broad black stairs on the eastern side. Far below, the great ring of Isengard: a circular wall of black natural rock like towering cliffs springing from the dark flank of the southernmost mountains of a mountain range, with a single great arched gateway in the southern wall and houses and windows cut into the inner face of the rock, enclosing a shallow bowl-shaped plain with no green thing in it, dark paved roads and long lines of stone pillars joined by heavy chains converging on the tower, and low stone domes over underground shafts (no open pits, no open furnaces) from which plumes of smoke and vapour rise, lit from beneath with red, blue and venomous green light. Small distant figures only; no close-up of any face.
```

## Cena I007 · corrigir (5/10)

A paisagem está boa e fiel à ficha de Mithlond: firth estreito, montanhas, pedra cinza, crepúsculo de outono, sem mármore. Mas a figura de cabelo preto e sem barba contradiz Círdan, o navio deveria ser branco e a cena de chegada do oeste inverte a direção canônica (partida rumo ao Oeste). Corrigi para a partida de 3021 com Círdan barbado, Gandalf de pé ao lado do cavalo cinza e Narya visível; sem close de rosto.

**Falta do obrigatório:**
- Mithlond: navio da partida deve ser BRANCO (o prompt diz 'grey ship with a pale sail'); a ficha diz que o navio da última partida é branco
- Mithlond: porto élfico na foz longa e estreita, com as montanhas ao redor, descrito como o golfo de Lhûn, ok, mas falta o contexto da cena do cais com a figura única que o prompt não identifica
- Figura central ambígua: se for Círdan, falta barba longa, aparência velha e grisalha, olhos brilhantes como estrelas; se for Gandalf, falta o cabelo branco como neve e a veste branca reluzente

**Induz ao proibido / contradiz o livro:**
- Figura 'aged in body yet unbent, with raven-black hair' em túnica branca: não corresponde a Círdan (alto, barba longa, grisalho e velho) nem ao Gandalf Branco (cabelo branco como neve); cabelo preto induz um elfo padrão jovem
- Sem barba: Círdan sem barba é proibido pela ficha
- Navio cinza com vela pálida: o navio da última partida é branco; 'grey ships' são os navios élficos em geral
- 'alone, with no one else arriving with him': contradiz a partida de 3021, em que a comitiva chega e Círdan os recebe, e Gandalf está de pé ao lado de um grande cavalo cinzento
- Se a cena for a chegada de alguém vindo do mar do oeste (navio vindo de Valinor): contradiz o cânone do Mithlond, onde os navios partem do porto rumo ao Oeste; a ficha de Valinor diz que depois da Queda de Númenor só a Estrada Reta leva até lá, e navios não chegam de lá em Mithlond na narrativa dos livros

Prompt original:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt: dusk in late autumn at an elven haven at the head of a long, narrow grey firth enclosed by dark mountains on both sides; low quays and plain buildings of grey stone, no marble palaces, no colonnades, no white towers; a single tall grey ship with a pale sail has just moored at a stone quay, having come from the open sea in the far west where a last band of silver light lies on the water. A single small solitary figure stands on the quay, seen from behind and slightly in profile: a man of noble bearing, aged in body yet unbent, with raven-black hair, clad in a long white robe and cloak, alone, with no one else arriving with him. Muted palette of greys, silvers and cold blues, soft mist over the water, melancholy tranquil atmosphere, no display of magic or power. Small distant figure, no close-up of any face, no text, no frame, no blood.
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt: dusk in autumn at an elven haven at the head of a long, narrow grey firth enclosed by dark mountains on both sides; low quays and plain buildings of grey stone, no marble palaces, no colonnades, no white towers; a single white ship with a pale sail lies moored at a stone quay, ready to sail down the firth toward the open sea in the west where a last band of silver light lies on the water. On the quay, small and seen from behind or in profile: a very tall, old elf lord with a long grey beard and long grey hair, in a plain grey robe, receiving a small company; beside him an old man in a gleaming white robe, white hair like snow, stands on foot beside a great grey horse, not mounted, with a ring set with a red stone faintly visible on his hand. Muted palette of greys, silvers and cold blues, soft mist over the water, melancholy tranquil atmosphere, no display of magic or power. Small distant figures, no close-up of any face, generic faces that resemble no actor, no text, no frame, no blood.
```

## Cena I008 · corrigir (7/10)

O prompt acerta a cor castanho-terra, a barba curta, o rosto oculto e as negativas de filme (trenó, ninho, coelhos), além de citar quase literalmente a descrição da ficha de Mirkwood (muralha negra, troncos nodosos, hera). Falta fidelidade na atmosfera: a ficha de Mirkwood exige escuridão e luz esverdeada sob a copa, e a luz dourada de outono pode fazer a floresta parecer clara. Convém também colocar um cavalo pastando ao lado, conforme o livro (viajante com cavalo), em vez de caminhar a pé.

**Falta do obrigatório:**
- Floresta com escuridão quase total sob a copa e luz esverdeada fraca (Mirkwood, Terceira Era tardia)
- Radagast mostrado como mago idoso com forma de homem velho, com associação a ervas além dos bichos

**Induz ao proibido / contradiz o livro:**
- Clareira ensolarada com luz dourada de outono e bruma quente: a ficha de Mirkwood proíbe floresta clara/ensolarada na Terceira Era tardia; a clareira de borda pode ter sol, mas a floresta atrás deve ser sombria
- Radagast a pé: a ficha pede viagem a cavalo em cena de TA 3018; a cena em Rhosgobel/borda é livre, mas ele em caminhada isolada sem cavalo pode contradizer
- Aves pousadas no cajado e nos ombros e bichos 'ao redor' sem limite podem lembrar o cenário de filme de personagem-bobo se exagerado; o prompt já evita ninho na cabeça, mas convém reforçar dignidade

Prompt original:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Albert Bierstadt, dramatic natural light. Radagast the Brown, an old wizard in plain earthen-brown robes and a brown hood, short brown beard, simple wooden staff, seen small in the composition, from behind or in hooded profile, face not visible, walking through a sunlit grassy glade at the very edge of a vast ancient forest. Behind him the forest rises like a black and frowning wall: huge gnarled trunks, twisted branches, dark long leaves, ivy trailing along the ground, deep shadow beneath the canopy. Around the wizard there are deer, foxes, hares and many small wild birds, some perched on his staff and shoulders, all calm and unafraid. Golden autumn light falls across the glade, with a warm haze and dust motes in the sunbeams. Dignified, gentle and wise mood, not ragged or comical. No text, no frame, no blood, no sled, no rabbits pulling anything, no bird nest on the head, no close-up of any face, generic features that do not resemble any actor.
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Albert Bierstadt, dramatic natural light. Radagast the Brown, an old wizard in the form of an aged man, plain earthen-brown robes and a brown hood, short brown beard, simple wooden staff, seen small in the composition, from behind or in hooded profile, face not visible, standing in a small grassy glade at the very edge of a vast ancient forest, with a grazing horse beside him and a few wild herbs gathered at his belt. Behind him the forest rises like a black and frowning wall: huge gnarled trunks, twisted branches, dark long leaves, ivy and lichen trailing along the ground, almost total darkness beneath the canopy with only a faint greenish gloom between the trunks, still air. Only the glade in front is touched by a low shaft of golden autumn light with a warm haze and dust motes in the sunbeam, so the contrast with the dark wood is sharp. Around the wizard there are a few deer, a fox, hares and many small wild birds, some perched on his staff and shoulders, all calm and unafraid. Dignified, gentle and wise mood, not ragged or comical. No text, no frame, no blood, no sled, no rabbits pulling anything, no bird nest on the head, no bird droppings, no pale grey sickly trees, no blue butterflies, no close-up of any face, generic features that do not resemble any actor.
```

## Cena I009 · passa (8/10)

Manwë está fiel à ficha: veste e cetro de safira, majestade serena, sem raio, sem armadura e sem coroa de ouro. Taniquetil também: pico mais alto, neve eterna, acima das nuvens, numa cordilheira à beira do mar, com Ilmarin acima da neve e sem Olimpo. Nota menor: os olhos de fogo azul são obrigatórios na ficha, mas ficam invisíveis com ele de costas, então não há problema. As águias e falcões como mensageiros estão corretos. Ilmarin e Pelóri não têm ficha, mas ficam em segundo plano e estão descritos dentro das fichas de Manwë e Taniquetil. As águias são de aparência natural, sem cores fantasiosas.

**Sem ficha:** Ilmarin (fundo), Pelóri (fundo)

## Cena I012 · passa (8/10)

Yavanna: mulher alta de verde dominante, ligada a trigo, árvores, musgo e vinhas, com Sol único e sem as Duas Árvores, conforme a ficha. Radagast: mago idoso de vestes castanho-terra, barba curta, aves e bichos, sem trenó, ninho no chapéu ou sujeira; evita todos os proibidos. O encontro dos dois é livre, pois o livro não o descreve, e o prompt não crava detalhe de filme.

## Cena I013 · corrigir (7/10)

Os trajes e cabelos estão fiéis: Saruman de branco com cabelo negro ('raven hair', UT) e Radagast de marrom-terra com barba curta, com negativas contra templo grego e Árvores. O problema é a luz: a ficha de Valinor exige luz coerente com a época (Árvores ou Sol/Lua) e a cena crava 'sunlight' e céu limpo, além de Valmar e as Pelóri vagas.

**Falta do obrigatório:**
- Valmar: portões de ouro e cúpulas de prata na planície, sinos (só 'distant silver domes' vagas)
- Luz coerente com a época: Árvores (luz dourada e prateada misturada, sem Sol) ou Sol/Lua; o prompt põe 'sunlight' e 'clear daytime sky' sem definir época
- Radagast: o prompt não reforça as aves como associação visível além de um pássaro comum (ok, mas sem tom de cena de mata/bichos)
- Pelóri: lado de fora negro e liso com coroas de gelo, e não só 'sheer mountains' com neve

**Induz ao proibido / contradiz o livro:**
- Cena em Valinor com 'sunlight' e céu diurno: antes da vinda dos Istari (TA ~1000) não havia Sol nem Árvores vivas contemporâneas à partida deles; Saruman e Radagast saem de Valinor na Era das Árvores ou antes, então a luz coerente é o 'mingling' das Árvores (ou Sol, mas depois do Escurecimento, que é incoerente com eles ainda lá). Cravar 'sol' é contradição temporal
- Saruman com cabelo negro e túnica branca está correto para a chegada (UT), mas 'cold, stiff, proud posture' é livre; sem problema
- Salão 'of pale gold and silver' é aceitável, mas 'slender carved arches' e salão alto aproximam de Tirion/Gondor se não for dourado/prateado; manter sem branco escalonado

**Sem ficha:** Valmar (cúpulas de prata) (fundo), Pelóri (muralha de montanhas) (fundo)

Prompt original:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Albert Bierstadt. In a high open hall of Valinor, built of pale gold and silver with slender carved arches and no marble columns, two figures walk away from the viewer toward a wide sunlit opening. Ahead strides Saruman: a tall, noble figure in plain pure white robes, with long raven-black hair falling over his shoulders, a wooden staff in hand, and a cold, stiff, proud posture. He is seen from behind and small in the frame, his face not visible. A few steps behind him follows Radagast: an old wizard in earthen-brown robes with a brown hood and a short brown beard, carrying a plain wooden staff, seen small, from behind or in hooded profile, his face not visible. A small common songbird flutters near his shoulder. Through the opening stretches a fertile plain of golden wheat fields and gardens, with distant silver domes gleaming. Far behind rises the immense wall of sheer mountains crowned with white ice and snow. Warm natural sunlight streams in with soft golden haze and dramatic light, under a clear daytime sky. No glowing trees, no Greek temple, no colonnade, no close-up of any face, no text, no frame, no blood.
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Albert Bierstadt. In a high open hall of Valinor, built of pale gold and silver with slender carved arches and no marble columns, two figures walk away from the viewer toward a wide opening. Ahead strides Saruman: a tall, noble figure in plain pure white robes, with long raven-black hair falling over his shoulders, a wooden staff in hand, and a cold, stiff, proud posture. He is seen from behind and small in the frame, his face not visible. A few steps behind him follows Radagast: an old wizard in earthen-brown robes with a brown hood and a short brown beard, carrying a plain wooden staff, seen small, from behind or in hooded profile, his face not visible. A small common songbird flutters near his shoulder. Through the opening stretches the fertile plain of Valinor, golden wheat fields and green gardens, and in the middle distance the city of Valmar with its golden gates and gleaming silver domes. A green mound rises before the western gate. Far behind rises the immense wall of the Pelóri, sheer, dark and smooth-sided mountains crowned with white ice and snow. The light is a soft mingling of silver and gold with no sun in the sky, a luminous haze of silver-white and gold glow flooding the hall and the plain with dramatic light, as in the age of the Two Trees (the trees themselves out of view). No glowing trees visible, no Greek temple, no colonnade, no stepped white city, no close-up of any face, no text, no frame, no blood.
```

## Cena I014 · passa (9/10)

Fiel à ficha de radagast: homem velho com vestes castanho-terra, cercado de aves, na borda de uma mata, sem rosto visível. A barba curta e castanha é coerente com a nota tardia da ficha e o cajado é livre. As negativas já excluem os elementos de filme (trenó, coelhos, ouriço, ninho na cabeça). Não é cena de viagem, então não exige cavalo, e o chapéu não aparece.

## Cena I015 · corrigir (7/10)

O prompt acerta nas vestes castanho-terra, na barba curta, na dignidade, nas aves, nos animais, na borda de floresta e nas negativas contra os elementos de filme (trenó, coelhos, ninho). Segundo a ficha, uma cena de viagem o mostra a cavalo ("his grazing horse", FotR II, 2). Corrigi para ele cavalgar um cavalo comum até a borda da mata (Mirkwood), mantendo o estilo e as negativas.

**Falta do obrigatório:**
- Em cena de viagem (TA 3018) a ficha exige Radagast a cavalo, não a pé; o prompt o mostra caminhando

**Induz ao proibido / contradiz o livro:**
- Radagast a pé: a ficha diz que em viagem ele vai a cavalo, não a pé nem de trenó
- O cajado e a ausência de montaria podem sugerir um mendigo ou andarilho; a ficha proíbe aparência de mendigo ou bobo

Prompt original:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Albert Bierstadt: Radagast the Brown, an old wizard in plain earthen-brown robes and a brown hood, short brown beard, simple wooden staff, dignified and calm, not ragged or comical, seen small and from behind or in hooded profile, face not visible, walking from open meadow into the edge of a vast ancient forest of huge oaks and beeches, the deeper woods dark and dense behind, ferns and wild herbs at his feet, small songbirds flying ahead of him and perching near his shoulder, a deer watching from the ferns, golden shafts of sunlight through the canopy, warm dramatic light; no sled, no rabbits, no bird nest on the head, no close-up of any face, no text, no frame, no blood
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Albert Bierstadt: Radagast the Brown, an old wizard in plain earthen-brown robes and a brown hood, short brown beard, a simple wooden staff held upright in one hand, dignified and calm, not ragged or comical, seen small and from behind or in hooded profile, face not visible, riding an ordinary horse at a slow walk from open meadow into the edge of a vast ancient forest of huge oaks and beeches, the deeper woods dark and dense behind, ferns and wild herbs at the horse's feet, small songbirds flying ahead of him and perching near his shoulder, a deer watching from the ferns, golden shafts of sunlight through the canopy, warm dramatic light; no sled, no rabbits, no bird nest on the head, no close-up of any face, no text, no frame, no blood
```

## Cena I017 · passa (8/10)

A cena segue a ficha de Aulë e dos Anões: salão subterrâneo sem luz do dia, figura de Vala grande, de costas, com avental, mangas arregaçadas, sem elmo nem armadura, e sete Anões baixos, barbados e inertes, sem chapéu pontudo. Detalhes como o avental e a bigorna estão na categoria livre. Há só um ponto de atenção: o martelo repousa na mão, sem aludir ao gesto de erguê-lo, o que combina com o momento da criação em segredo. Não há proibido nem induções de filme.

## Cena I018 · passa (9/10)

O prompt cumpre a ficha de Yavanna: mulher alta, vestida de verde como cor dominante, ligada a árvores imensas "como torres" (Valaquenta), musgo, samambaias e gramíneas. As negativas barram os proibidos (sem Árvores luminosas, sem martelo/forja, sem túnica branca ou dourada, sem cornucópia). Céu estrelado sem Sol ou Lua é compatível com a ficha, e um momento de preocupação antes das Árvores morrerem ou da criação dos astros é plausível. Estilo e regras de rosto respeitados.

## Cena I020 · passa (8/10)

O prompt segue a ficha dos Ents: ~14 pés, cabeça alta sem pescoço, pele/casca verde-cinza e marrom, barba cinza ramosa na raiz e musgosa nas pontas, bípedes, "troll-like" e sem galhos-braços. Evita a árvore de desenho animado e o Treebeard do filme, e as árvores comuns ao redor ficam enraizadas. Faltam só detalhes menores (pés de sete dedos, olhos marrons com luz verde), que em visão distante e de costas não aparecem. A floresta não é nomeada, então não exige ficha.

**Sem ficha:** Fangorn (floresta) (fundo)

## Cena I023 · corrigir (7/10)

As águias estão corretas segundo as ffichas de Gwaihir e Thorondor (aparência natural, envergadura enorme, duas asas, sem sela, sem luminosidade, marrom e dourado). Taniquetil, porém, precisa aparecer como o pico mais alto de uma cordilheira enorme (Pelóri) à beira do mar, e não como cume solitário sobre nuvens. Os bandos de águias que aparecem no prompt não são nomeados (Thorondor/Gwaihir), então tratei-os como águias de Manwë em geral, o que o Silmarillion permite. Para a época, uso estrelas e uma luz suave das Árvores no lugar do sol da aurora.

**Falta do obrigatório:**
- Taniquetil: cordilheira enorme (Pelóri) à beira do mar, o pico como parte dela e não isolado
- Taniquetil: o pico alto e branco, com neve eterna, precisa se destacar como o mais alto de uma muralha de montanhas junto ao mar
- Águias: a sugestão de que são mensageiras de Manwë, voando em grupo por seu monte, não está explícita

**Induz ao proibido / contradiz o livro:**
- Taniquetil aparece como montanha solitária emergindo de um mar de nuvens, sem a cordilheira das Pelóri nem o mar, o que sugere montanha isolada
- Brilho de aurora no horizonte vindo de trás das águias: em Valinor a luz vem das Árvores ou das estrelas, e o amanhecer solar não se aplica (a cena é livre quanto à época, mas o prompt crava um detalhe sem respaldo)

Prompt original:
```
A flock of several colossal eagles of natural appearance, each with a wingspan many times the length of a man, brown and golden plumage like a golden eagle, exactly two broad wings and two taloned legs (not a griffin, no lion body, no extra limbs), no glowing or luminous feathers, no saddle or harness, soaring in the high cold air above a sea of clouds under a starry night sky, with the distant snow-covered summit of a vast holy mountain rising above the clouds and a soft natural warm glow of dawn on the horizon behind them, wind-torn cloud streams around their wings, the great birds seen small against the immense sky but clearly huge in scale against the peak, seen from behind and from a distance, no close-up of any face; romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A flock of several colossal eagles of natural appearance, each with a wingspan many times the length of a man, brown and golden plumage like a golden eagle, exactly two broad wings and two taloned legs (not a griffin, no lion body, no extra limbs), no glowing or luminous feathers, no saddle or harness, soaring in the high cold air above a sea of clouds under a starry night sky; in the distance rises the highest peak of a vast wall of snow-covered mountains standing along the edge of a dark sea, the central summit towering far above its neighbours, pure white with everlasting snow and crowned by stars, rising above the clouds, as part of an immense mountain range and not an isolated mountain in a plain; a faint soft silvery-golden glow of distant tree-light falls from the far side of the range onto the snow, with no sunrise; wind-torn cloud streams around the eagles' wings, the great birds seen small against the immense sky but clearly huge in scale against the peak, seen from behind and from a distance, no close-up of any face, no city or temples at the foot of the mountain, no Greek columns; romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I024 · passa (8/10)

A ficha de taniquetil pede pico branco de neve eterna acima das nuvens, cordilheira enorme à beira do mar, e, se o cume aparecer de perto, salões de Ilmarin acima da neve, céu, vento e águias. O prompt cobre tudo isso e afasta o Olimpo grego ao proibir templo e colunas. Não há cidade branca no sopé, Valmar nem Manwë, e o estilo do canal está respeitado. Pelóri e Ilmarin estão descritos na ficha de Taniquetil e não precisam de ficha própria.

**Sem ficha:** Pelóri (fundo), Ilmarin (fundo)

## Cena I025 · passa (9/10)

A ficha gwaihir pede águia de aparência natural, gigantesca, que carrega um homem, sem sela, arreio ou rédea, e sem traços de grifo. O prompt cumpre tudo isso: plumagem de águia-real marrom-dourada, duas asas e duas garras, escala enorme e sem arreios. A cena é de clima, com águia genérica das Águias do Norte, sem episódio específico que exija Gandalf ou Orthanc. A floresta ao fundo é genérica.

## Cena I026 · passa (8/10)

A ficha gwaihir pede uma águia de aparência natural e gigantesca, que carregue um homem, sem sela e sem traços de grifo ou dragão. O prompt cumpre tudo isso: plumagem marrom e dourada de águia-real, escala enorme, duas asas e duas patas, sem arreios. A cena é de clima (águia numa rocha), sem Gandalf nem Orthanc, então não há contradição com o cânone. Ela também não crava nenhum detalhe de filme.

## Cena I027 · corrigir (7/10)

A ficha de Thangorodrim está bem coberta: três picos negros de cinza e escória, fumaça densa, planície devastada e céu escuro. Falha em Maedhros: a ficha exige o pulso DIREITO preso por 'band of steel' e o outro braço livre; o prompt só diz 'one wrist', o que pode gerar o pulso errado. Também convém deixar claro que não há orcs e que o precipício fica numa face dos picos.

**Falta do obrigatório:**
- Pulso DIREITO explicitamente (o prompt diz apenas 'one wrist')
- Faixa/band de aço descrita como aço, presa à rocha
- Outro braço pendente
- Figura alta, elfo Noldor adulto
- Contrafortes e portões de Angband na base não indicados, mas são livres

**Induz ao proibido / contradiz o livro:**
- 'hanging by one wrist' sem especificar o direito pode gerar pulso esquerdo ou ambos os pulsos
- 'no castle or tower on top' e demais negativas estão bem formuladas, mas 'three towers' pode ser lido como torres góticas; falta reforçar massas de escória e cinza
- Nenhum orc vigiando deve ser mostrado (livro: orcs ficaram nas cavernas)

Prompt original:
```
Three immense jagged black towers of ash and slag, the peaks of Thangorodrim, rising side by side above a barren devastated plain of grey dust and dead earth, thick dark foul smoke pouring from their summits and staining the northern sky a heavy sooty brown-black; no snow, no green, no castle or tower on top, no single conical volcano, no rivers of red lava; on the sheer black face of a cliff on the nearest peak, a tiny distant figure with dark hair hanging by one wrist from a band, the other arm limp, seen from very far away so that no detail is visible; no close-up of any face; romantic 19th-century oil painting, dramatic gloomy light, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Three immense jagged black mountains of ash and slag, the peaks of Thangorodrim, rising side by side above a barren devastated plain of grey dust and dead earth, thick dark foul smoke pouring from their summits and staining the northern sky a heavy sooty brown-black; the peaks are raw heaps of black cinder and slag, not towers built by hands; no snow, no green, no castle or tower on top, no single conical volcano, no rivers of red lava, no orcs or guards visible; on the sheer black face of a precipice on the nearest peak, a tiny distant tall dark-haired elf-lord figure hangs by his RIGHT wrist caught to the rock in a single band of dull steel, his left arm hanging limp and free, body dangling against the cliff, seen from very far away so that no detail is visible; no close-up of any face; romantic 19th-century oil painting, dramatic gloomy light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I028 · passa (8/10)

Fingon (ficha) está certo: elfo Noldor adulto, sozinho, de costas, com harpa e arco, sem companhia, fora de Angband e sem close de rosto. Thangorodrim também: três picos negros de cinza e escória, fumaça densa, precipício na face, planície devastada e céu escurecido ao norte, com negativas contra vulcão cônico, neve, castelo e lava. A planície é descrita na ficha de Thangorodrim, então não precisa de ficha própria. Cor da capa e cabelos escuros são livres.

**Sem ficha:** Anfauglith / Ard-galen (planície diante de Thangorodrim) (fundo)

## Cena I029 · corrigir (7/10)

Fingon (ficha) está bem descrito: Noldor adulto, sozinho, de costas, com arco e harpa, diante de Thangorodrim com três picos de cinza e escória, fumaça e céu 'foul'. Falta fazer a águia ser claramente Thorondor, de escala colossal (30 braças), vindo do alto em resposta à flecha/oração (cap. 13), com garras prontas para tomar Fingon, e evitar que a luz torne as penas luminosas. A planície em frente a Thangorodrim e a coerência geral estão corretas.

**Falta do obrigatório:**
- Thorondor: nome e papel ausentes; o prompt não indica que a águia está descendo para pegar Fingon nas garras (resgate)
- Thangorodrim: rochedo/precipício deveria ser a face onde Maedhros foi pendurado, e o prompt não deixa claro que é a face do pico
- Escala de Thorondor: envergadura de 30 braças (~55 m), mostrada de forma quantificada ou claramente colossal

**Induz ao proibido / contradiz o livro:**
- Fingon: a cena é fiel (sozinho, de costas, arco, harpa, oração a Manwë), mas a flecha lançada não aparece e o pedido dirigido a Manwë não fica visível
- Possível ambiguidade de 'golden-brown eagle' com 'shaft of pale light': o feixe de luz pode sugerir penas luminosas, o que é proibido; deve iluminar o céu, não a águia
- Fingon 'alone' deve incluir o arco e a flecha em pleno ar, pois o livro diz que ele lançou a flecha ao invocar Manwë antes de a águia aparecer

Prompt original:
```
Romantic 19th-century oil painting: Fingon seen from behind, a tall adult Noldor elf prince alone, with long dark hair and a dark-blue cloak, lowering his bow after loosing an arrow and lifting his face and one hand to the sky in prayer; a small harp slung at his back. Before him a devastated grey plain of ash and cinder, and beyond it the three immense black peaks of Thangorodrim, made of ash and slag, with thick dark smoke pouring from their tops across a dim, foul northern sky; a sheer dark precipice on the nearest face. High in the stormy sky, a gigantic natural golden-brown eagle with enormous outstretched wings, far larger than the elf, descends out of a break in the clouds with a shaft of pale light; no saddle, no helmet. No close-up of any face; no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting: Fingon seen from behind, a tall adult Noldor elf prince alone, with long dark hair and a dark-blue cloak, a small harp slung at his back, standing on the grey ash plain at the foot of the northern mountains; he has just loosed an arrow that arcs up into the dark sky, and he lowers his bow while lifting his face and one open hand toward the heavens in prayer. Before him a devastated grey plain of ash and cinder, and beyond it the three immense black peaks of Thangorodrim, made of ash and slag, with thick dark smoke pouring from their tops across a dim, foul northern sky; on the nearest peak a sheer dark precipice face. High above, a colossal natural golden-brown eagle, Thorondor, King of Eagles, with enormous outstretched wings spanning about thirty fathoms (some fifty-five metres), many times larger than the tiny elf, descends out of a break in the clouds with talons lowered toward him; ordinary eagle plumage, not luminous, no saddle, no helmet, no fantastic colours. A pale shaft of light falls from the cloud break onto the plain, lighting the sky around the eagle without making its feathers glow. Faces never seen in close-up; no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I030 · bloqueio (6/10)

Thorondor está bem descrito (águia-real natural, enorme, sem sela, sem cores fantasiosas), com negativas corretas. Mas Thangorodrim fica genérico: a ficha exige três picos negros de escória, rochedo na face, planície devastada e céu escuro. O elfo anônimo na saliência é, pelo Silmarillion (cap. 13), Fingon, que não tem ficha (entidade central) mas dá para tratar a figura como Fingon encapuzado sem nomear. Usei minha memória do livro para Fingon/Maedhros, pois não há ficha de Maedhros em uso nesta cena.

**Falta do obrigatório:**
- Thangorodrim: três picos negros (só 'jagged towers'); falta a planície devastada de Ard-galen/Anfauglith à frente e o céu escurecido, 'dark and foul upon the northern sky'
- Thangorodrim: falta o rochedo/precipício na face, onde Maedhros foi pendurado, e que a cena deveria mostrar
- Cena de resgate de Maedhros: falta a figura de Maedhros preso pelo pulso ao precipício, e o elfo na borda deve ser Fingon, não um elfo anônimo
- Escala: 'far wider than a hill is long' é vago, e a envergadura de 30 braças (~55 m) deve vir descrita visualmente

**Induz ao proibido / contradiz o livro:**
- Cena ambígua: Fingon, elfo que sobe até a rocha de Maedhros, aparece como 'tiny elf figure on a ledge'. No livro Fingon escala sozinho o rochedo e Thorondor o carrega, a figura não está 'levantando os braços' de uma saliência qualquer
- Poderia sugerir neve/céu limpo ('high cold clouds') em vez do céu escurecido e fumacento de Thangorodrim

**Sem ficha:** Fingon

Prompt original:
```
Thorondor, King of Eagles, a colossal eagle of natural appearance with golden-brown and dark brown feathers like a golden eagle, enormous outstretched wings spanning some thirty fathoms, far wider than a hill is long, great hooked beak and mighty talons, descending from the high cold clouds over the black smoking peaks of Thangorodrim, jagged towers of dark slag and ash with thin grey smoke rising from them; far below on a ledge of sheer rock a single tiny elf figure seen from behind, in a plain dark cloak, lifting his arms toward the eagle, dwarfed by the bird's shadow; the eagle is a real bird, no saddle, no harness, no helm, no glowing or fantastical colors, no griffin or dragon features; no close-up of any face; romantic 19th-century oil painting, dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Thorondor, King of Eagles, a colossal eagle of natural appearance with golden-brown and dark brown feathers like a golden eagle, enormous outstretched wings spanning thirty fathoms (about fifty-five meters), many times the length of a hill, great hooked beak and mighty talons, descending from the high airs through a dark smoke-stained northern sky toward the three black peaks of Thangorodrim, towering jagged mountains made of ash and slag, black and desolate, exceedingly lofty, with thick dark foul smoke rising from their tops; on the face of the nearest peak a sheer cliff with a ledge of black rock where a lone elf hangs by one wrist, tiny and seen from far away; at the foot of the mountains a vast desolate barren plain of dust and ash, with no trees or grass; far below on the ledge, a single tiny elf figure seen from behind in a plain dark cloak, lifting his arms toward the eagle, dwarfed by the bird's shadow; the eagle is a real bird, no saddle, no harness, no helm, no glowing or fantastical colors, no griffin or dragon features; no single conical lava volcano, no white alpine snow on the peaks, no gothic tower or castle, no rivers of lava, no eye, no Barad-dur; no close-up of any face; romantic 19th-century oil painting, dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```
