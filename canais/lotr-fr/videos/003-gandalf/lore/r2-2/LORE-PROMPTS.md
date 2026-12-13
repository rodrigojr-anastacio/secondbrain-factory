# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.020 · 12/12/2026 21:33 · `tools/lore_check.py prompts`
- Resultado: passa 4 · corrigir 6 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): praça de vila dos Homens (cenário genérico)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I012 | 9 | passa | gandalf, mithlond, narya | — |
| I014 | 5 | corrigir | gandalf, istari, mithlond | Chegada por mar do Oeste nos Portos Cinzentos (Mithlond), com porto élfico à beira de firth longo e montanhas ao redor, luz de crepúsculo/fim de tarde de outono (já está em parte: firth, colinas, névoa).; Os magos devem aparecer como figuras de homens idosos (nunca jovens), mas a cena deve mostrar chegada separada: um único passageiro, sem exibição de poder, o que o prompt já respeita.; Cor da veste do passageiro: a ficha pede cor (Saruman branco, Radagast castanho-terra, Azuis azul-mar, Gandalf cinza com cajado); o prompt só diz 'grey-cloaked', que é consistente com Gandalf cinzento ou com cor livre, mas é ambíguo sobre qual Istari.; Passageiro 'grey-cloaked' sem especificar Istari pode ser lido como Gandalf cinzento na chegada, o que é aceitável, mas a narração diz 'um navio dos Istari' e o prompt não deixa claro que é a chegada de um só, separado dos outros; falta indicar que os demais não estão no barco.; Tudo em cinza monocromático com 'grey ship' e 'grey quay' contradiz a paleta do livro para Mithlond? Não: o livro pede cinza/prateado, então está correto.; Ausência de cajado visível: para Gandalf, o cajado é obrigatório na cena se o passageiro for ele; não está descrito. |
| I015 | 7 | corrigir | elfes, gandalf, sauron | Os elfos aparecem como figuras 'pequenas', mas a ficha exige figuras altas e esguias, sem sinal de velhice; o prompt deve descrevê-los assim.; A narração fala de Sauron, mas a cena não o mostra; isso é aceitável, mas a cena não deve sugerir que ele esteja presente.; 'All figures small' aplicado aos elfos contradiz a ficha elfes (altos, esguios, belos).; A praça de vila é invenção sem respaldo no livro; não é proibida, mas não deve ser apresentada como lugar canônico. |
| I018 | 5 | corrigir | gandalf, istari, mithlond | Chapéu azul alto e pontudo (não aparece no prompt; o gerador pode dar chapéu cinza ou nenhum); Capa longa cinza e cajado descritos como traços do Gandalf cinzento (o cajado está, a cor não); Cenário dos Portos Cinzentos: porto élfico com braço de mar longo e estreito, montanhas ao redor e tom cinza/prateado (o prompt diz só 'grey harbour far away' e 'grey pebble shore', sem o caráter élfico); Indicação de que é a chegada de um dos Istari, com ar de homem velho e sem poder majestoso visível; Praia de seixos com barco pequeno e figura solitária desembarcando é cena de chegada genérica; o texto fala de chegada por mar do Oeste aos Portos Cinzentos, c. TA 1000, e a cena não nomeia o lugar, o que deixa ambíguo se é Mithlond; Cena da chegada pede Gandalf entre os primeiros: a ficha de istari diz que Gandalf chega por último e sozinho, então a cena deve ser de chegada separada, não de grupo; Cajado genérico 'plain staff' é aceito, mas o prompt não cita a cor cinza nem a barba branca longa do Cinzento, que são obrigatórias; Mar cinza e céu cinzento com barco pequeno não contradizem a ficha, mas a ausência de terra e de porto élfico deixa a cena ambígua; a ficha proíbe mar aberto sem terra à vista em volta do porto |
| I019 | 9 | passa | gandalf | — |
| I021 | 8 | passa | gandalf, sauron | — |
| I022 | 6 | corrigir | gandalf, valinor | Valinor não aparece visualmente: a ficha pede planície fértil, jardins e a muralha das Pelóri (montanhas altas com neve) a oeste, e o prompt só diz 'in Valinor'.; Luz coerente com a época: sem Sol nem Lua, a luz vem das Duas Árvores (Telperion prateada, Laurelin dourada), não de um mundo escuro.; 'Dark sleeping world' contradiz Valinor: depois da queda das Lâmpadas, os Valar fizeram Valinor com as Árvores, que dão luz. Um mundo escuro corresponde ao período anterior, quando Valinor ainda não existia.; 'In Valinor' com céu escuro e sem as Árvores deixa a cena sem identidade de Valinor, e o gerador pode cair em qualquer paisagem genérica.; Olórin antes de ser Gandalf não tem forma descrita no livro: a figura de luz sem rosto é livre, mas não deve virar Gandalf do Hobbit (chapéu azul, barba) nem o ator. |
| I024 | 9 | passa | cirdan, elfes, gandalf, istari, mithlond | — |
| I026 | 4 | corrigir | saroumane | Mechas negras perto dos lábios e das orelhas no cabelo e na barba brancos (3019), não branco puro; Vestes que mudam de cor ou de tom conforme ele se move (of many colours), não branco liso, se a cena for de 3018; Anel no dedo; Manto de cor indefinível (3019), se a cena for no balcão de Orthanc; Vestes 'white' lisas e cabelo/barba totalmente brancos seguem o figurino de filme (túnica branco-prateada lisa e barba branca longa); Ambientação em 'high rocky ledge' sem vínculo com Orthanc não é proibido, mas a narração (N018, sobre o 'plano' de Saruman) pede identidade visual que o prompt não entrega; O prompt diz 'tall' e 'long white hair and beard' sem a ressalva de fidelidade; a cena não especifica se é o Saruman de antes ou depois da traição |
| I029 | 4 | corrigir | elfes, gandalf, guerre-colere, valar | Batalha sugerida em escala de paisagem (ficha guerre-colere), que o prompt não traz: a cena mostra só a partida, não o conflito; Ancalagon e Thangorodrim, citados no obrigatório da ficha, não aparecem; podem ficar de fora se a cena for só a marcha, mas convém sugerir o destino da hoste; Viagem por mar rumo a costas orientais contradiz a ficha guerre-colere e o cap. 24 do Silmarillion, que dizem que a hoste dos Valar marchou ao norte da Terra-média (por terra, não por mar); Navios brancos não têm base no texto; é detalhe inventado e cria uma cena de navegação que o livro não descreve |

## Cena I012 · passa (9/10)

Certo: o porto é um cais de pedra cinzenta à beira de um firth longo cercado de colinas, com navios cinzentos e um navio branco atracado, no crepúsculo, como pede a ficha de Mithlond. A figura de branco ao lado de um cavalo cinzento, de costas e com a mão fechada sem nada visível, é fiel à ficha de Gandalf (veste branca) e à ocultação de Narya até a partida. Não há chapéu cinza, rosto em destaque, cidade de mármore nem sol de meio-dia. A barba e o cabelo brancos não aparecem porque a figura está de costas, mas não são obrigatórios visíveis nesta cena.

## Cena I014 · corrigir (5/10)

A cena segue a ficha de Mithlond (firth longo, colinas cinzas, cais, crepúsculo) e a regra de chegada separada e sem close de rosto da ficha dos Istari. Falta deixar explícito que é um único Istari chegando sozinho, e, se for Gandalf, incluir o cajado e a capa cinza; sem isso o gerador pode mostrar um homem genérico.

**Falta do obrigatório:**
- Chegada por mar do Oeste nos Portos Cinzentos (Mithlond), com porto élfico à beira de firth longo e montanhas ao redor, luz de crepúsculo/fim de tarde de outono (já está em parte: firth, colinas, névoa).
- Os magos devem aparecer como figuras de homens idosos (nunca jovens), mas a cena deve mostrar chegada separada: um único passageiro, sem exibição de poder, o que o prompt já respeita.
- Cor da veste do passageiro: a ficha pede cor (Saruman branco, Radagast castanho-terra, Azuis azul-mar, Gandalf cinza com cajado); o prompt só diz 'grey-cloaked', que é consistente com Gandalf cinzento ou com cor livre, mas é ambíguo sobre qual Istari.

**Induz ao proibido / contradiz o livro:**
- Passageiro 'grey-cloaked' sem especificar Istari pode ser lido como Gandalf cinzento na chegada, o que é aceitável, mas a narração diz 'um navio dos Istari' e o prompt não deixa claro que é a chegada de um só, separado dos outros; falta indicar que os demais não estão no barco.
- Tudo em cinza monocromático com 'grey ship' e 'grey quay' contradiz a paleta do livro para Mithlond? Não: o livro pede cinza/prateado, então está correto.
- Ausência de cajado visível: para Gandalf, o cajado é obrigatório na cena se o passageiro for ele; não está descrito.

Prompt original:
```
A single grey ship with grey sails gliding toward a grey stone quay at the head of a long narrow firth enclosed by grey hills at dawn, mist on the water, one small grey-cloaked passenger standing at the prow; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A single grey ship with grey sails gliding toward a grey stone quay of an elven harbour, the Grey Havens, at the head of a long narrow firth enclosed by grey hills and distant mountains at dusk, pale autumn light, mist on the water; one lone old wanderer in a long grey cloak stands alone at the prow, leaning on a wooden staff, seen from behind and small in the frame, with no other passengers aboard; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I015 · corrigir (7/10)

Gandalf está bem descrito conforme a ficha: chapéu azul alto e pontudo de aba larga, capa cinza, cachecol prateado, barba branca, botas pretas enormes, cajado, de costas e sem rosto. Os elfos precisam ser altos, esguios, sem barba e sem sinal de idade, e não pequenos. A praça de vila é um cenário livre, sem contradição com o texto.

**Falta do obrigatório:**
- Os elfos aparecem como figuras 'pequenas', mas a ficha exige figuras altas e esguias, sem sinal de velhice; o prompt deve descrevê-los assim.
- A narração fala de Sauron, mas a cena não o mostra; isso é aceitável, mas a cena não deve sugerir que ele esteja presente.

**Induz ao proibido / contradiz o livro:**
- 'All figures small' aplicado aos elfos contradiz a ficha elfes (altos, esguios, belos).
- A praça de vila é invenção sem respaldo no livro; não é proibida, mas não deve ser apresentada como lugar canônico.

**Sem ficha:** praça de vila dos Homens (cenário genérico) (fundo)

Prompt original:
```
Gandalf the Grey, a small old man seen from behind, his tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible, standing in a village square among a small crowd of men and elves who listen to him, evening light, all figures small; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gandalf seen from behind, a small old figure with a tall pointed blue hat with a wide brim clearly visible, long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a wooden staff, face not visible; standing on a stone-paved open space in a town of Men in Middle-earth, listening to a few tall, slender Elves with no beards and no sign of age, grave and beautiful, seen from behind or in profile, faces turned away or far; evening light, figures small in the composition relative to the landscape; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I018 · corrigir (5/10)

A cena acerta o espírito de N013: corpo mortal, cansado, cajado, sem rosto e sem glória, e a chegada por mar está de acordo com a ficha de istari. Falta o obrigatório visível do Gandalf cinzento (chapéu azul alto, capa cinza longa, barba branca longa, sobrancelhas espessas) e a ancoragem em Mithlond, com porto élfico entre montanhas, em vez de uma praia genérica. Nota pelo canal: a ficha de Mithlond não cobre a chegada de Gandalf, então o cenário é livre, mas precisa ser coerente com a ficha.

**Falta do obrigatório:**
- Chapéu azul alto e pontudo (não aparece no prompt; o gerador pode dar chapéu cinza ou nenhum)
- Capa longa cinza e cajado descritos como traços do Gandalf cinzento (o cajado está, a cor não)
- Cenário dos Portos Cinzentos: porto élfico com braço de mar longo e estreito, montanhas ao redor e tom cinza/prateado (o prompt diz só 'grey harbour far away' e 'grey pebble shore', sem o caráter élfico)
- Indicação de que é a chegada de um dos Istari, com ar de homem velho e sem poder majestoso visível

**Induz ao proibido / contradiz o livro:**
- Praia de seixos com barco pequeno e figura solitária desembarcando é cena de chegada genérica; o texto fala de chegada por mar do Oeste aos Portos Cinzentos, c. TA 1000, e a cena não nomeia o lugar, o que deixa ambíguo se é Mithlond
- Cena da chegada pede Gandalf entre os primeiros: a ficha de istari diz que Gandalf chega por último e sozinho, então a cena deve ser de chegada separada, não de grupo
- Cajado genérico 'plain staff' é aceito, mas o prompt não cita a cor cinza nem a barba branca longa do Cinzento, que são obrigatórias
- Mar cinza e céu cinzento com barco pequeno não contradizem a ficha, mas a ausência de terra e de porto élfico deixa a cena ambígua; a ficha proíbe mar aberto sem terra à vista em volta do porto

Prompt original:
```
On a grey pebble shore at dawn, an old man stepping wearily out of a small grey boat into the shallow waves, cloak soaked and clinging, leaning on a plain staff, an ordinary mortal body tired and cold, seen from behind, a grey harbour far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
On a grey pebble shore of the Grey Havens at dusk, in the light of an autumn evening, a small grey boat drawn up on the stones, an old man in a long grey cloak stepping out of it into the shallow waves, the cloak soaked and clinging, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard, and heavy black boots, leaning on a plain wooden staff, a tired ordinary mortal body, seen from behind and in profile, no close-up of any face; behind him a long narrow firth between grey mountains, low grey stone houses and grey ships at anchor on a grey sea, far away; romantic 19th-century oil painting, muted silver and grey palette, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I019 · passa (9/10)

Está certo: o prompt descreve o figurino do Gandalf Cinzento conforme a ficha (chapéu alto e pontudo azul com aba larga, capa longa cinza, cachecol prateado, barba branca visível, botas pretas enormes, cajado), sem mostrar o rosto e sem chapéu cinza. A narração fala da chegada dos Istari em corpos de homens sujeitos a frio e fome, e a cena de Gandalf sozinho, com frio e chuva, é coerente com isso; a fogueira e a chuva são detalhes livres. Nada do proibido aparece.

## Cena I021 · passa (8/10)

O prompt descreve o Gandalf cinzento como a ficha exige: chapéu alto e pontudo azul com aba larga, capa longa cinza, cachecol prateado, barba branca visível, botas pretas e cajado, sem rosto. Sauron aparece só na narração como ameaça, sem figura na imagem, o que é fiel à ficha. A cena é uma alegoria sem passagem específica do livro, então a fidelidade depende apenas da figura de Gandalf.

## Cena I022 · corrigir (6/10)

Acertos: a figura sem rosto, em luz, respeita a ausência de descrição de Olórin e o estilo do canal, e não há Sol nem Lua, como pede a época. Erros: o prompt nomeia Valinor mas não a mostra, e o 'mundo escuro e adormecido' contradiz as Árvores que iluminavam Valinor (ficha valinor, Anos das Árvores). A cena deve mostrar Valinor iluminada pelas Árvores, sem Sol nem Lua.

**Falta do obrigatório:**
- Valinor não aparece visualmente: a ficha pede planície fértil, jardins e a muralha das Pelóri (montanhas altas com neve) a oeste, e o prompt só diz 'in Valinor'.
- Luz coerente com a época: sem Sol nem Lua, a luz vem das Duas Árvores (Telperion prateada, Laurelin dourada), não de um mundo escuro.

**Induz ao proibido / contradiz o livro:**
- 'Dark sleeping world' contradiz Valinor: depois da queda das Lâmpadas, os Valar fizeram Valinor com as Árvores, que dão luz. Um mundo escuro corresponde ao período anterior, quando Valinor ainda não existia.
- 'In Valinor' com céu escuro e sem as Árvores deixa a cena sem identidade de Valinor, e o gerador pode cair em qualquer paisagem genérica.
- Olórin antes de ser Gandalf não tem forma descrita no livro: a figura de luz sem rosto é livre, mas não deve virar Gandalf do Hobbit (chapéu azul, barba) nem o ator.

Prompt original:
```
a Maia spirit in Valinor, shown only as a tall figure of soft silver-grey light without visible face or features, before he became Gandalf: a towering being of silver-white light standing among the stars before the Sun and Moon existed, above a dark sleeping world; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A towering Maia spirit shown only as a figure of radiant silver-white light without visible face or features, standing on a green rise above the fertile plains of Valinor in the Years of the Trees; beyond him the silver-leaved Tree Telperion glows silver and the golden-flowered Tree Laurelin glows gold, their light mingling over the land; distant white-capped mountains of the Pelori wall to the east, the gates of Valmar gleaming gold and silver far off; starry sky, no Sun and no Moon in the sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I024 · passa (9/10)

Está certo: Círdan é alto, velho, de barba longa e prateada, de costas, sem rosto visível, no cais de Mithlond, com navios cinzentos e firth. Gandalf aparece como o último a chegar, pequeno, de manto cinza como cinza, chapéu alto e pontudo azul e cajado, o que segue a ficha de Gandalf e o texto de Unfinished Tales. A chegada separada também é coerente com a ficha de Istari, que descreve os desembarques em momentos diferentes. O prompt não traz detalhes de filme e não mostra rostos.

## Cena I026 · corrigir (4/10)

Está certo ao evitar close de rosto e ao usar o velho de cabelo e barba brancos com figura de costas, o que casa com a imagem da ficha. Falha por usar branco liso e não mencionar as mechas negras, o anel e as vestes que mudam de cor, que a ficha marca como obrigatórios para a fase de 3018–3019. Como a narração trata de Saruman como 'o seigneur' com plano oculto, a cena pede a fase do Saruman traidor, e o prompt deve dizer isso.

**Falta do obrigatório:**
- Mechas negras perto dos lábios e das orelhas no cabelo e na barba brancos (3019), não branco puro
- Vestes que mudam de cor ou de tom conforme ele se move (of many colours), não branco liso, se a cena for de 3018
- Anel no dedo
- Manto de cor indefinível (3019), se a cena for no balcão de Orthanc

**Induz ao proibido / contradiz o livro:**
- Vestes 'white' lisas e cabelo/barba totalmente brancos seguem o figurino de filme (túnica branco-prateada lisa e barba branca longa)
- Ambientação em 'high rocky ledge' sem vínculo com Orthanc não é proibido, mas a narração (N018, sobre o 'plano' de Saruman) pede identidade visual que o prompt não entrega
- O prompt diz 'tall' e 'long white hair and beard' sem a ressalva de fidelidade; a cena não especifica se é o Saruman de antes ou depois da traição

Prompt original:
```
Saruman the White, a tall old wizard in white robes, long white hair and beard with a few black strands, standing alone on a high rocky ledge at dusk looking out over a wide valley, small figure seen from behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Saruman the Wizard seen from behind, an old man of tall bearing with long white hair and beard, with a few black strands near the ears and the lips, wearing a ring on one finger, his robes shimmering in shifting colours of grey, ochre, and dull violet as he moves, a great cloak whose colour is hard to name; he stands alone on a high rocky ledge of the tower of Orthanc at dusk, looking out over a wide valley, small figure seen from behind, no close-up of any face; romantic 19th-century oil painting, dramatic dusk light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I029 · corrigir (4/10)

Acerto: estandartes brancos, hoste de Vanyar e Noldor e Valar só como luz sem rosto respeitam a ficha guerre-colere e a ficha valar, e a narração usa 'l'armée des dieux', alias da ficha. Erro: o prompt põe a hoste navegando até costas orientais escuras, mas o cap. 24 diz que a marcha foi ao norte, por terra, rumo aos picos de Thangorodrim. Gandalf é citado só na narração, não precisa aparecer na imagem.

**Falta do obrigatório:**
- Batalha sugerida em escala de paisagem (ficha guerre-colere), que o prompt não traz: a cena mostra só a partida, não o conflito
- Ancalagon e Thangorodrim, citados no obrigatório da ficha, não aparecem; podem ficar de fora se a cena for só a marcha, mas convém sugerir o destino da hoste

**Induz ao proibido / contradiz o livro:**
- Viagem por mar rumo a costas orientais contradiz a ficha guerre-colere e o cap. 24 do Silmarillion, que dizem que a hoste dos Valar marchou ao norte da Terra-média (por terra, não por mar)
- Navios brancos não têm base no texto; é detalhe inventado e cria uma cena de navegação que o livro não descreve

Prompt original:
```
The host of the Valar sailing to war: tall white ships carrying an army of elves in white and gold armour under white banners, radiant faceless figures of light among them, crossing a wide sea toward dark eastern shores, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The host of the Valar marching to war across a wide northern land under the cold light of distant stars: a long column of elves of Valinor, the Vanyar and the Noldor, tall and grave, in white and silver armour, seen small and from far away, many of them walking with their backs to the viewer, under great white banners rippling in the wind; among them radiant shapes of pure light without any visible form, faceless, glowing white; in the distance the jagged dark peaks of Thangorodrim rising under a heavy sky; a sense of an army of gods descending on the world; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
