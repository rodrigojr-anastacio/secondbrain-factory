# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 60 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.019 · 12/12/2026 21:01 · `tools/lore_check.py prompts`
- Resultado: passa 3 · corrigir 14 · bloqueio 3
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Armée des dieux (Valar, hosts of the West / Guerre de la Colère), Elfos (Quendi, premiers Elfes, Eldar), Laurelin, Telperion
- Fichas recomendadas (entidade só de fundo, não bloqueia): Angainor, Ard-galen, Ered Engrin, Ered Luin, Ezellohar, Máhanaxar (Ring of Doom), Tulkas, Valinor / terras do Oeste (navios rumo ao leste), Valmar

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I022 | 3 | corrigir | manwe | Entidade de Tolkien não identificada: a cena é uma figura ser cósmica anterior ao Sol e à Lua, mas a narração (N016) fala de um 'esprit plus ancien que le Soleil' que recebe ordem de ir em vieillard com bâton; isso casa com a Maia/Vala de Tolkien, e a ficha de Manwë (cetro de safira, veste azul, olhos de fogo azul, águias) não é citada. Se o alvo for Manwë, faltam veste azul, olhos de fogo azul e cetro de safira, e não há nada que identifique a figura; Se a cena for um Vala sem nome, o prompt deveria dizer isso explicitamente e não sugerir a figura genérica de 'ser de luz'; Figura 'feita de luz branca e prata' e 'torre' de luz não aparecem em nenhuma ficha; é pose genérica de ser celestial e não é fiel a Manwë, que tem veste azul; 'Towering being' (altura extrema) sem contexto de neve/cume é aceitável, mas sem Taniquetil pode virar gigante genérico; Ausência de cor azul: a ficha proíbe veste dominante branca sem azul |
| I024 | 5 | corrigir | cirdan, gandalf, mithlond | Gandalf deve aparecer como figura cinzenta (manto cinza longo, chapéu azul alto e pontudo, cachecol prateado, barba branca longa) com cajado, e não só 'grey-clad' genérico; o prompt nem menciona o chapéu azul nem a barba branca do Gandalf; Porto élfico à beira de um braço de mar longo e estreito (firth) com montanhas ao redor; o prompt não descreve o cenário de Mithlond; Círdan com barba longa e olhos brilhantes ('keen as stars'); o prompt só diz 'long silver beard' e não menciona olhos; Narya visível como anel de pedra vermelha: não é obrigatório nesta cena de chegada, mas não deve aparecer em destaque antes do fim; Prompt diz 'cloak grey as ash' e 'grey-haired' sem chapéu azul, deixando o Gandalf indefinido; o gerador pode criar o chapéu cinza de filme; Prompt descreve Círdan 'waiting on the grey quay' sem arquitetura definida: risco de cidade mediterrânea ou colunatas; Narração diz que Gandalf 'arrive en dernier' e 'appuyé sur un bâton'; o prompt não mostra a chegada de Gandalf ao cais, mas a cena de Círdan esperando é coerente; Gandalf descrito como 'steps down from a grey ship': o livro não diz que ele desce de navio nessa cena; o texto de Unfinished Tales fala de chegada aos Portos, não de desembarque de navio cinzento; trata-se de detalhe não atestado |
| I026 | 5 | corrigir | cirdan, orthanc, saroumane | Manto de cor indefinível que muda de tom ao mover-se (balcão de Orthanc, 3019), e não branco liso; Mechas negras perto dos lábios e das orelhas no cabelo e na barba brancos; Balcão sobre a porta de Orthanc, com grade de ferro, na torre negra, e não numa pedra alta genérica; 'White robes' fixa o figurino em branco liso, mas a ficha exige vestes de muitas cores em 3018 e manto indefinível em 3019; o branco só vale antes da traição; Balcão de 'black stone' sem vínculo com Orthanc deixa a cena genérica e pode sugerir outra torre |
| I029 | 3 | bloqueio | gandalf | A cena nomeia a 'armée des dieux' (os Valar em sua hoste), entidade central sem ficha no índice; o prompt a descreve como 'radiant faceless figures of light' genérico, sem identidade canônica; Gandalf é citado na narração mas não aparece na cena; se a cena mantiver a narração, não há como ligar o plano ao personagem sem ficha da hoste; Aparição de 'elves in white and gold armour' e navios cruzando o mar sem situar a Guerra da Ira: induz a leitura de batalha genérica de filme, não a hoste dos Valar em Beleriand/Valinor; 'Dark eastern shores' sem identificar Beleriand/Angband: a geografia do livro não é descrita; Narração diz 'avant Gandalf' mas a imagem não mostra Gandalf nem o contexto dos Istari; a relação temporal da cena com o texto não está fixada |
| I030 | 7 | passa |  | — |
| I031 | 7 | corrigir | gandalf, hobbits | Hobbit sem descrição visível: o obrigatório é pequeno (altura de criança), pés descalços e grandes cobertos de pelo castanho encaracolado, sem barba; o prompt diz só 'small hobbit'.; Lugar: a sala redonda é implicitamente Bag End, mas o prompt não a identifica; isso é aceitável porque a ficha bag-end não é exigida para esta cena. |
| I032 | 8 | corrigir |  | — |
| I033 | 8 | passa | cuivienen, morgoth, utumno | — |
| I034 | 6 | corrigir | manwe, valar | Veste azul e olhos de fogo azul (o prompt diz apenas 'sapphire-blue robes', o que cobre a veste, mas não menciona os olhos); Águias/falcões como mensageiros: o prompt cita 'eagles around him', ok, mas falta a imagem de altura extrema, neve eterna e cume do Taniquetil como cenário de Manwë; Conselho no Máhanaxar: círculo de tronos ao ar livre junto aos portões dourados de Valmar, ausente do prompt ('council of the Valar in a golden land' é vago; 'a majestic tall figure' com 'sapphire sceptre' está ok, mas a cena não deve cravar pose de rei medieval; atenção à forma do cetro (livre); 'two great trees' com luz prateada e dourada é aceitável (Telperion e Laurelin), mas o prompt não os nomeia nem os descreve, então pode virar árvores genéricas; A narração fala em 'le roi des Valar' reunindo o conselho; o prompt já mostra o conselho, sem induzir proibido, mas a cena 'a phrase that changes the world' não exige nada visual extra |
| I035 | 7 | corrigir | aule, tulkas | pele avermelhada (ruddy skin), conforme a ficha de Tulkas; Tulkas a pé, sem cavalo |
| I036 | 7 | corrigir | aule | Aulë com ar de Vala artífice (figura ampla de trabalhador, sem elmo), o que o prompt já cobre; Ligação clara com o hall subterrâneo sob as montanhas onde fez os Anões (o prompt mostra forja sob montanhas, o que serve); O prompt diz 'a powerful broad figure' e 'standing still', o que é aceitável, mas a narração fala de luto e pressentimento; a pose de cabeça baixa é compatível com o texto e não é proibida |
| I037 | 6 | corrigir | cuivienen, utumno | Fortaleza subterrânea de Utumno sob montanhas escuras no norte (a cena não a mostra; só as luzes no horizonte); Céu só de estrelas, sem sol nem lua (o prompt não diz explicitamente); Terra tremendo e águas agitadas, visíveis na cena; Elfos em pequeno grupo, sem cidades nem armaduras (o prompt diz 'small elves', adequado); Sem proibição direta, mas o prompt não impede sol ou lua no céu, o que contradiz a Era das Estrelas |
| I039 | 7 | corrigir | morgoth, utumno | Corrente Angainor (forjada por Aulë) como elemento visível da captura; Morgoth figura imensa 'like a tower', de armadura negra e coroa de ferro, sugerida sem rosto; Luz de estrelas apenas, sem sol nem lua no céu; Sugestão de terra tremendo e luzes de grandes fogos no norte, vistas de longe; Cena mostra o fim da guerra com portões quebrados e salões destelhados, mas o prompt não deixa claro que é a fortaleza subterrânea, e 'tall figures of light' pode sugerir os Valar sem silhueta canônica; 'Immense underground fortress' com 'broken gates' e céu de estrelas mistura interior subterrâneo com céu aberto, o que pode gerar um castelo ao ar livre; Morgoth representado apenas como 'dark shadowy figure' sem coroa de ferro nem armadura negra, o que o deixa como monstro sem forma |
| I041 | 9 | passa | ulmo | — |
| I042 | 5 | corrigir | valar, valinor | Valar: luz ou silhueta majestosa sem rosto, e idealmente o círculo de tronos ao ar livre perto de uma cidade dourada (Máhanaxar); o prompt mostra só 'um longo grupo de elfos', sem a presença dos Valar; Valinor: planície fértil a oeste da muralha das Pelóri (montanhas altíssimas com neve), portões dourados e cúpulas prateadas de Valmar, ou a luz das Árvores Telperion e Laurelin; o prompt usa uma cordilheira genérica e luz de estrelas, que não corresponde à época do texto; Cena de elfos viajando sob as estrelas em direção ao oeste sugere a Estrada Reta ou o céu noturno, mas o texto fala de Valinor sob a luz das Duas Árvores; céu estrelado é incoerente com a luz das Árvores; Cordilheira genérica pode ser lida como Montanhas Cinzentas ou Ered Luin, não como as Pelóri de Valinor; Elfos a pé, com trouxas, em planícies (sem cidade ou luz das Árvores) não ancora a cena no texto; o narrador fala dos Valar e de Valinor, não de uma migração terrestre genérica |
| I043 | 6 | bloqueio | valar, valinor | Telperion e Laurelin não estão nomeadas nem têm ficha: o prompt descreve as duas árvores de forma genérica, sem o monte verde Ezellohar diante do portão oeste de Valmar e sem a cidade de Valmar (portões de ouro, cúpulas de prata, sinos); Ficha de Valinor pede planície fértil com muralha das Pelóri (montanhas altíssimas com neve) ao fundo, que o prompt não menciona; O prompt diz 'a blessed land beyond the sea' sem indicar Valinor/Valmar, deixando a cena genérica; não há proibido grave, mas a luz das árvores precisa ser coerente com a época (Anos das Árvores, sem Sol) |
| I044 | 7 | bloqueio | valar | Os Valar em forma de luz/silhueta majestosa sem rosto, vistos em marcha de guerra (a cena é o medo dos elfos diante dos Valar em cólera, não um conselho); Elfos pequenos e escondidos, de costas ou de perfil, sem close de rosto (já presente no prompt); 'Armoured figures' pode sugerir armaduras de cavaleiros humanos ou de filme; a ficha pede luz e silhueta majestosa, sem figuras materiais de guerreiro; 'Small elves' é ambíguo; o texto fala em Elfos temerosos, não em elfos de conto pequeno, e 'small' pode gerar criaturas infantis |
| I045 | 5 | corrigir | morgoth | Morgoth deve ser sugerido pela sombra enorme (figura 'like a tower', armadura negra, coroa de ferro com Silmarils, mãos queimadas), sem rosto; A narração fala de Melkor como ameaça futura, mas o prompt não mostra nenhum elemento que ligue a cena a Morgoth além de uma corrente quebrada; a sombra alongada não é identificável como Morgoth; Corrente de ferro quebrada num salão de mármore branco não é elemento canônico associado a Morgoth na ficha; o prompt sugere cena de prisão genérica sem a sombra de Morgoth como tirano; A sombra alongada pode ser lida como figura de filme ou monstro sem forma, sem a silhueta de torre de ferro exigida pela ficha |
| I046 | 6 | corrigir | angband, morgoth, silmarils, thangorodrim | Angband (portão/entrada sob montanha, planície devastada à frente; o prompt mostra só os picos, sem o portão nem a planície como Ard-galen); Morgoth: a narração cita o senhor de Angband, mas o prompt não sugere sua presença (sombra, coroa de ferro ou mãos negras); a ficha permite só sugestão, sem rosto; Silmarils: a narração cita as joias; a ficha exige brilho estelar, mas o prompt não traz nenhum sinal de luz; 'Desolate plain' e 'dark mountain wall' são genéricos e não identificam Ard-galen; cenas de Angband sem o portão podem parecer uma montanha qualquer; O prompt descreve os picos como 'jagged' e 'wreathed in smoke' (ok), mas sem o contexto de Angband pode ser lido como vulcão cônico (proibido pela ficha) |
| I047 | 4 | corrigir | beleriand | Terra se partindo e mar invadindo do norte e do oeste (queda de Beleriand); Ered Luin rachadas com um golfo do mar entrando; Escala de paisagem ampla de costas novas e ilhas como Tol Morwen, ou faixa costeira de Lindon entre montanhas azuis e mar; Prompt mostra fogueiras de vigia numa planície, cena de guerra de cerco sem o afundamento, o que não corresponde à narração de queda; mostra a região como planície seca e montanhas fumegantes (vulcânicas), o que não está na ficha; Sugere a região sem água, quando a ficha exige o mar invadindo |

## Cena I022 · corrigir (3/10)

O prompt não nomeia nenhuma entidade e a narração pede um espírito anterior ao Sol, o que aponta para os Valar (Manwë na ficha). A imagem de figura branca e prateada sem azul contradiz a ficha de Manwë, que exige veste azul e olhos de fogo azul. Corrija para uma figura identificável como Vala ou ao menos sem cor proibida.

**Falta do obrigatório:**
- Entidade de Tolkien não identificada: a cena é uma figura ser cósmica anterior ao Sol e à Lua, mas a narração (N016) fala de um 'esprit plus ancien que le Soleil' que recebe ordem de ir em vieillard com bâton; isso casa com a Maia/Vala de Tolkien, e a ficha de Manwë (cetro de safira, veste azul, olhos de fogo azul, águias) não é citada. Se o alvo for Manwë, faltam veste azul, olhos de fogo azul e cetro de safira, e não há nada que identifique a figura
- Se a cena for um Vala sem nome, o prompt deveria dizer isso explicitamente e não sugerir a figura genérica de 'ser de luz'

**Induz ao proibido / contradiz o livro:**
- Figura 'feita de luz branca e prata' e 'torre' de luz não aparecem em nenhuma ficha; é pose genérica de ser celestial e não é fiel a Manwë, que tem veste azul
- 'Towering being' (altura extrema) sem contexto de neve/cume é aceitável, mas sem Taniquetil pode virar gigante genérico
- Ausência de cor azul: a ficha proíbe veste dominante branca sem azul

Prompt original:
```
A towering being made of white and silver light standing among the stars before the Sun and Moon existed, faceless, above a dark sleeping world; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A towering, faceless spirit-figure clothed in deep blue raiment, standing alone among the stars before the Sun and Moon existed, above a dark sleeping world with no light yet; blue fire glimmering where eyes would be, a sapphire sceptre held low in one hand, faint winds stirring a cloud-wreath at its feet; no close-up of any face, figure seen from behind or in profile at a distance; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I024 · corrigir (5/10)

Acerta ao manter Círdan de costas ou em perfil, sem rosto, e ao usar o 'grey quay' e o cajado de Gandalf (UT 'leaning on a staff'). Erra ao não descrever o Gandalf cinzento canônico (chapéu azul alto, barba branca, manto cinza, cachecol prateado) e ao inventar o desembarque de navio; o cenário de Mithlond (firth, montanhas, luz de crepúsculo) também está ausente.

**Falta do obrigatório:**
- Gandalf deve aparecer como figura cinzenta (manto cinza longo, chapéu azul alto e pontudo, cachecol prateado, barba branca longa) com cajado, e não só 'grey-clad' genérico; o prompt nem menciona o chapéu azul nem a barba branca do Gandalf
- Porto élfico à beira de um braço de mar longo e estreito (firth) com montanhas ao redor; o prompt não descreve o cenário de Mithlond
- Círdan com barba longa e olhos brilhantes ('keen as stars'); o prompt só diz 'long silver beard' e não menciona olhos
- Narya visível como anel de pedra vermelha: não é obrigatório nesta cena de chegada, mas não deve aparecer em destaque antes do fim

**Induz ao proibido / contradiz o livro:**
- Prompt diz 'cloak grey as ash' e 'grey-haired' sem chapéu azul, deixando o Gandalf indefinido; o gerador pode criar o chapéu cinza de filme
- Prompt descreve Círdan 'waiting on the grey quay' sem arquitetura definida: risco de cidade mediterrânea ou colunatas
- Narração diz que Gandalf 'arrive en dernier' e 'appuyé sur un bâton'; o prompt não mostra a chegada de Gandalf ao cais, mas a cena de Círdan esperando é coerente
- Gandalf descrito como 'steps down from a grey ship': o livro não diz que ele desce de navio nessa cena; o texto de Unfinished Tales fala de chegada aos Portos, não de desembarque de navio cinzento; trata-se de detalhe não atestado

Prompt original:
```
Círdan the Shipwright, a very tall and very old Elf lord in grey robes with a long silver beard, seen from behind or in far profile, face not visible, waiting on the grey quay of a harbour while a small, aged, grey-haired figure in a cloak grey as ash, leaning on a staff, steps down from a grey ship; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Círdan the Shipwright, a very tall and very old Elf lord with a long silver-grey beard and grey robes, seen from behind or in far profile, face not visible, standing on the grey stone quay of the Grey Havens, Mithlond, at the head of a long grey firth ringed by low grey mountains, in the grey light of autumn dusk; a small, old, stooped wanderer in a long grey cloak and a tall pointed blue hat, a silver scarf, a long white beard and a staff, arrives on foot along the quay, seen from behind, face not visible, with a great grey horse standing beside him; a white ship lies moored at the quay, its hull pale against the water; no close-up of any face; romantic 19th-century oil painting, muted grey and silver palette, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I026 · corrigir (5/10)

Saruman como 'the White' com cabelo e barba brancos está correto, e a figura de costas, sem rosto, respeita o estilo do canal. O erro é a túnica branca lisa: a ficha descreve manto de cor impossível de definir no balcão de Orthanc (3019) e vestes que mudam de cor em 3018, então o prompt deve ligar a cena a Orthanc e às cores que mudam.

**Falta do obrigatório:**
- Manto de cor indefinível que muda de tom ao mover-se (balcão de Orthanc, 3019), e não branco liso
- Mechas negras perto dos lábios e das orelhas no cabelo e na barba brancos
- Balcão sobre a porta de Orthanc, com grade de ferro, na torre negra, e não numa pedra alta genérica

**Induz ao proibido / contradiz o livro:**
- 'White robes' fixa o figurino em branco liso, mas a ficha exige vestes de muitas cores em 3018 e manto indefinível em 3019; o branco só vale antes da traição
- Balcão de 'black stone' sem vínculo com Orthanc deixa a cena genérica e pode sugerir outra torre

Prompt original:
```
Saruman the White, a tall old wizard in white robes with long white hair and beard, seen from behind or in far profile, face not visible, standing alone on a high balcony of black stone at dusk, looking out over a wide valley, small figure; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Saruman, a tall old wizard with long white hair and beard, with black strands still showing near the lips and ears, seen from behind or in far profile, face not visible, standing alone on the iron-railed balcony above the great door of the black tower of Orthanc at dusk, wearing a long vast cloak whose colour cannot be named, shimmering and shifting in hue like woven stuff of many colours in the last light; the tower rises from the ring of Isengard, looking out over a wide valley, small figure, a broken staff at his side; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I029 · bloqueio (3/10)

O estilo (sem texto, sem rostos, pintura romântica) está correto e a ficha de Gandalf não se aplica à cena, pois ele não aparece. A cena central é a hoste dos Valar, que não tem ficha; sem ela o prompt não define quem são as figuras nem o cenário da Guerra da Ira.

**Falta do obrigatório:**
- A cena nomeia a 'armée des dieux' (os Valar em sua hoste), entidade central sem ficha no índice; o prompt a descreve como 'radiant faceless figures of light' genérico, sem identidade canônica
- Gandalf é citado na narração mas não aparece na cena; se a cena mantiver a narração, não há como ligar o plano ao personagem sem ficha da hoste

**Induz ao proibido / contradiz o livro:**
- Aparição de 'elves in white and gold armour' e navios cruzando o mar sem situar a Guerra da Ira: induz a leitura de batalha genérica de filme, não a hoste dos Valar em Beleriand/Valinor
- 'Dark eastern shores' sem identificar Beleriand/Angband: a geografia do livro não é descrita
- Narração diz 'avant Gandalf' mas a imagem não mostra Gandalf nem o contexto dos Istari; a relação temporal da cena com o texto não está fixada

**Sem ficha:** Armée des dieux (Valar, hosts of the West / Guerre de la Colère), Valinor / terras do Oeste (navios rumo ao leste) (fundo)

Prompt original:
```
An army of radiant faceless figures of light and elves in white and gold armour crossing a wide sea on tall ships toward dark eastern shores, banners, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness. Wide grey-blue sea under a pale dawn sky, seen from far away. A great host of the Valar and their people in shining white and silver, banners of pale light over tall ships with white sails, sailing east toward dark jagged shores of Beleriand under smoke-filled sky. Figures small and seen from behind or in silhouette, no close-up of any face, no faces visible at all. Luminous halo around the host, soft haze on the water, distant mountains in shadow.
```

## Cena I030 · passa (7/10)

A cena é genérica e não nomeia entidades de Tolkien; o prompt é coerente com a metáfora da narração sobre algo que se quebra. Não há ficha envolvida nem elemento proibido, mas a imagem não ancora a narração em nenhum lugar da Terra-média, o que a deixa vaga para o público de lore.

## Cena I031 · corrigir (7/10)

Gandalf está bem descrito conforme a ficha: cinzento, chapéu azul de aba larga, cachecol prateado, barba branca longa, botas enormes e cajado, com rosto oculto como pede o canal. Falta descrever o hobbit (pés descalços, pelo castanho encaracolado, sem barba) para que o gerador não o transforme em criança humana ou anão.

**Falta do obrigatório:**
- Hobbit sem descrição visível: o obrigatório é pequeno (altura de criança), pés descalços e grandes cobertos de pelo castanho encaracolado, sem barba; o prompt diz só 'small hobbit'.
- Lugar: a sala redonda é implicitamente Bag End, mas o prompt não a identifica; isso é aceitável porque a ficha bag-end não é exigida para esta cena.

Prompt original:
```
In a cosy round room with a low ceiling, Gandalf the Grey, an old man with a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard and immense black boots, leaning on a wooden staff, seen small and from behind, face not visible sits by the hearth looking down at a small hobbit beside him, soft warm firelight, both seen from behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
In a cosy round room with a low ceiling and round wooden beams, Gandalf the Grey, an old man with a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard and immense black boots, leaning on a wooden staff, seen small and from behind, face not visible, sits by the hearth looking down at a small hobbit beside him; the hobbit is child-sized, barefoot with large feet covered in curly brown hair, no beard, face not visible, seen from behind; soft warm firelight; both seen from behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I032 · corrigir (8/10)

A cena trata de uma época primordial sem Sol nem Lua, iluminada só pelas estrelas, o que o prompt descreve bem, e não há entidade de Tolkien que exija ficha. O prompt, porém, é levemente genérico: 'mountains and forests' e 'mist' não ancoram a Terra-média e a narração fala em 'pénombre', meia-luz, que o prompt reforça como escuridão azul profunda; convém suavizar para penumbra estelar sem contradizer o livro.

Prompt original:
```
A primeval dark world of mountains and forests lit only by stars, no sun and no moon, deep blue darkness, a faint mist in the valleys; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A primeval world of distant mountains and dark forests under a starlit sky, no sun and no moon, only countless stars and a faint dim twilight glow on the horizon, deep blue shadows, a thin mist lying in the valleys; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I033 · passa (8/10)

O prompt está correto na ficha cuivienen: lago escuro sob céu só de estrelas, sem sol nem lua, e Elfos altos e esguios em vestes simples, sem cidade nem armadura. A narração cita Utumno e Morgoth, mas o prompt não os mostra, o que não viola nenhuma ficha; se quiser reforçar a narração, pode sugerir um brilho distante de grandes fogos no norte, como o texto descreve, sem mostrar Morgoth. O único ponto menor é 'small figures' junto de 'tall slender elves', que pode ser lido como contradição de escala, mas é aceitável.

## Cena I034 · corrigir (6/10)

Acertos: veste azul, cetro de safira, águias, ausência de raio, de rosto em close e de texto. Falhas: falta o cenário canônico do conselho (círculo de tronos no Máhanaxar junto aos portões dourados de Valmar) e a altura de Taniquetil/neve eterna ligada a Manwë; o 'golden land' não é a cidade de Valmar. Não há proibido direto, mas faltam os olhos azuis de fogo e o cume gelado, que são obrigatórios da ficha.

**Falta do obrigatório:**
- Veste azul e olhos de fogo azul (o prompt diz apenas 'sapphire-blue robes', o que cobre a veste, mas não menciona os olhos)
- Águias/falcões como mensageiros: o prompt cita 'eagles around him', ok, mas falta a imagem de altura extrema, neve eterna e cume do Taniquetil como cenário de Manwë
- Conselho no Máhanaxar: círculo de tronos ao ar livre junto aos portões dourados de Valmar, ausente do prompt ('council of the Valar in a golden land' é vago

**Induz ao proibido / contradiz o livro:**
- 'a majestic tall figure' com 'sapphire sceptre' está ok, mas a cena não deve cravar pose de rei medieval; atenção à forma do cetro (livre)
- 'two great trees' com luz prateada e dourada é aceitável (Telperion e Laurelin), mas o prompt não os nomeia nem os descreve, então pode virar árvores genéricas
- A narração fala em 'le roi des Valar' reunindo o conselho; o prompt já mostra o conselho, sem induzir proibido, mas a cena 'a phrase that changes the world' não exige nada visual extra

**Sem ficha:** Valmar (fundo), Máhanaxar (Ring of Doom) (fundo)

Prompt original:
```
Manwë, King of the Valar, a majestic tall figure in sapphire-blue robes holding a sapphire sceptre, eagles around him, seen far away from behind (no lightning bolt, not Zeus), standing before the council of the Valar in a golden land lit by the mingled silver and golden light of two great trees; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Manwë, King of the Valar, a majestic tall figure in flowing sapphire-blue robes, eyes glowing with blue fire, holding a sapphire sceptre, eagles circling around him, seen from behind and far away, no face visible; he stands among a circle of thrones on an open terrace of snow-covered heights near the summit of Taniquetil, the everlasting white mountain, the Ring of Doom before the golden gates of the city of Valmar below, the mingled silver and golden light of the two Trees of Valinor falling across the council of the Valar; wind and clouds drifting over the peaks; no lightning bolt, not Zeus; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness, no close-up of any face
```

## Cena I035 · corrigir (7/10)

Acertos: Tulkas é o Vala guerreiro, com cabelo e barba dourados, sem armas, de costas e sem rosto, e o riso combina com a narração ("s'en réjouit"). Faltam na imagem a pele avermelhada e a indicação de que ele está a pé, obrigatórios na ficha; Aulë é nomeado na narração, mas não aparece, o que está correto.

**Falta do obrigatório:**
- pele avermelhada (ruddy skin), conforme a ficha de Tulkas
- Tulkas a pé, sem cavalo

Prompt original:
```
Tulkas the Valiant, a huge strong figure with golden hair and golden beard, unarmed, laughing with his head thrown back, seen from behind against golden light, faceless; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Tulkas the Valiant, a huge, very strong Vala with long golden hair and a golden beard, ruddy reddish skin, standing on foot on open ground with no horse, completely unarmed with empty hands at his sides, laughing with his head thrown back, seen from behind and in three-quarter back view against a blaze of golden light, faceless, no face visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I036 · corrigir (7/10)

Certo: Aulë como figura grande e solene, de costas, sem rosto, em forja sob montanhas, sem armadura, em tom de luto, o que condiz com o Silmarillion. Falta: a narração (N030) não corresponde a uma passagem em que o livro mostre Aulë chorando diante da forja; o texto só registra o martelo erguido e o choro na cena dos Anões, então a imagem deve ficar ligada a esse momento, e o prompt deve deixar claro que o hall é o salão dos Anões ainda inertes, não uma forja de guerra.

**Falta do obrigatório:**
- Aulë com ar de Vala artífice (figura ampla de trabalhador, sem elmo), o que o prompt já cobre
- Ligação clara com o hall subterrâneo sob as montanhas onde fez os Anões (o prompt mostra forja sob montanhas, o que serve)

**Induz ao proibido / contradiz o livro:**
- O prompt diz 'a powerful broad figure' e 'standing still', o que é aceitável, mas a narração fala de luto e pressentimento; a pose de cabeça baixa é compatível com o texto e não é proibida

Prompt original:
```
Aulë the Smith, a powerful broad figure in a dark leather apron seen from behind, standing still with his head bowed in a great forge hall under the mountains, the forge glowing; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Aulë the Smith, a broad, solemn Vala of great stature seen from behind, in a dark leather apron with sleeves rolled up, head bowed and shoulders heavy, standing still before a vast underground hall under the mountains, rows of motionless dwarf-figures of stone-grey clay lying unmoving on the floor before him, a great hammer resting in his hand, the forge glowing red and orange in the background, pillars of dark rock, soft smoke rising; no close-up of any face, no armour, no weapons of war, romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I037 · corrigir (6/10)

Está certo ao mostrar os Elfos junto a um lago sob estrelas, olhando para o norte com temor, e ao sugerir luzes como grandes fogos, conforme a ficha utumno e a ficha cuivienen. Falta descrever o céu só de estrelas e a terra tremendo, e a narração fala de terra que treme e gême, que o prompt não mostra. Como o texto cita as luzes no horizonte, a cena deve manter a Batalha dos Poderes sugerida, sem corpos nem sangue.

**Falta do obrigatório:**
- Fortaleza subterrânea de Utumno sob montanhas escuras no norte (a cena não a mostra; só as luzes no horizonte)
- Céu só de estrelas, sem sol nem lua (o prompt não diz explicitamente)
- Terra tremendo e águas agitadas, visíveis na cena
- Elfos em pequeno grupo, sem cidades nem armaduras (o prompt diz 'small elves', adequado)

**Induz ao proibido / contradiz o livro:**
- Sem proibição direta, mas o prompt não impede sol ou lua no céu, o que contradiz a Era das Estrelas

Prompt original:
```
Small elves on the shore of a starlit lake looking north in fear, where great flashes of light like huge fires glow on the far horizon and the water trembles; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Small elves of the Quendi, tall and slender in plain undyed robes, standing on the shore of a starlit mere at Cuiviénen, seen from behind or in profile, looking north in fear; the sky holds only stars, with no sun and no moon; far on the dark northern horizon, beneath distant black mountains, great flashes of light glow like huge fires, and the water trembles in ripples across the lake while the ground shakes under the grass; no close-up of any face; romantic 19th-century oil painting, muted cold blues and silver, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I039 · corrigir (7/10)

Acerta ao manter Morgoth sem rosto, ao situar a cena no norte, sob estrelas e com a fortaleza partida, e ao evitar close. Falha por não descrever a coroa de ferro, a armadura negra e a corrente Angainor, e por sugerir céu aberto para uma fortaleza que o livro diz ser subterrânea e destelhada apenas no fim. Angainor e Tulkas não têm ficha: Angainor é objeto citado e Tulkas é a figura que vence, ambos sem ficha no índice.

**Falta do obrigatório:**
- Corrente Angainor (forjada por Aulë) como elemento visível da captura
- Morgoth figura imensa 'like a tower', de armadura negra e coroa de ferro, sugerida sem rosto
- Luz de estrelas apenas, sem sol nem lua no céu
- Sugestão de terra tremendo e luzes de grandes fogos no norte, vistas de longe

**Induz ao proibido / contradiz o livro:**
- Cena mostra o fim da guerra com portões quebrados e salões destelhados, mas o prompt não deixa claro que é a fortaleza subterrânea, e 'tall figures of light' pode sugerir os Valar sem silhueta canônica
- 'Immense underground fortress' com 'broken gates' e céu de estrelas mistura interior subterrâneo com céu aberto, o que pode gerar um castelo ao ar livre
- Morgoth representado apenas como 'dark shadowy figure' sem coroa de ferro nem armadura negra, o que o deixa como monstro sem forma

**Sem ficha:** Angainor (fundo), Tulkas (fundo)

Prompt original:
```
The broken gates of an immense underground fortress in northern mountains under stars; a giant dark shadowy figure bound in heavy chains is led away by tall figures of light, all seen from very far away, the dark figure faceless; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The shattered gates of a vast fortress carved deep beneath dark northern mountains, its halls unroofed at the top, open to a sky of stars with no sun and no moon; in the foreground a huge shadowy figure, seen from very far away, faceless and without any visible face, tall as a tower, clad in black armour, a great iron crown lying broken on the ground, its hands blackened, bound in heavy chains of Angainor, forged gleaming metal, and led away by tall figures of pale light, their silhouettes indistinct; distant faint glows like great fires on the northern horizon; no close-up of any face; romantic 19th-century oil painting, dramatic starlight, cold blue and grey tones, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I041 · passa (9/10)

O prompt descreve o obrigatório da ficha: figura colossal saindo do mar como onda, elmo escuro com crista de espuma, cota de malha do prateado ao verde-sombra, sem rosto visível. Não há elementos proibidos (sem tridente, coroa grega ou homem-peixe) e não há close de rosto. A narração (Ulmo quer deixar os Quendi livres) não é contraditada pela imagem, que mostra só a entidade e não cena de personagens.

## Cena I042 · corrigir (5/10)

O prompt acerta no estilo (sem rosto, sem texto, pintura romântica) e na ideia de partida rumo ao oeste. Falha em mostrar o obrigatório: nem os Valar (luz majestosa, sem rosto, em conselho no Máhanaxar) nem Valinor (planície com as Pelóri, Valmar dourada e luz de Telperion e Laurelin) aparecem, e o céu estrelado contradiz a luz das Árvores do texto. A cena deve ser reescrita para mostrar a luz dos Valar e a planície de Valinor.

**Falta do obrigatório:**
- Valar: luz ou silhueta majestosa sem rosto, e idealmente o círculo de tronos ao ar livre perto de uma cidade dourada (Máhanaxar); o prompt mostra só 'um longo grupo de elfos', sem a presença dos Valar
- Valinor: planície fértil a oeste da muralha das Pelóri (montanhas altíssimas com neve), portões dourados e cúpulas prateadas de Valmar, ou a luz das Árvores Telperion e Laurelin; o prompt usa uma cordilheira genérica e luz de estrelas, que não corresponde à época do texto

**Induz ao proibido / contradiz o livro:**
- Cena de elfos viajando sob as estrelas em direção ao oeste sugere a Estrada Reta ou o céu noturno, mas o texto fala de Valinor sob a luz das Duas Árvores; céu estrelado é incoerente com a luz das Árvores
- Cordilheira genérica pode ser lida como Montanhas Cinzentas ou Ered Luin, não como as Pelóri de Valinor
- Elfos a pé, com trouxas, em planícies (sem cidade ou luz das Árvores) não ancora a cena no texto; o narrador fala dos Valar e de Valinor, não de uma migração terrestre genérica

Prompt original:
```
A long host of elves on foot travelling west across wide plains under the stars, small figures carrying bundles, a great mountain range ahead; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness. A vast fertile plain beneath the sheer snowy walls of the Pelori mountains, bathed in the mingled silver and golden light of the Two Trees, Telperion's silver and Laurelin's gold. In the middle distance, the golden gates of Valmar and its silver domes gleaming, with a green mound before the western gate. Above the plain, a majestic formless light, a Vala's silhouette without any face, seated in luminous glow as if in council around a ring of thrones. Small distant figures of Elves walking westward along the plain, seen from behind, carrying bundles. No close-up of any face.
```

## Cena I043 · bloqueio (6/10)

O prompt acerta a ideia das Duas Árvores com luzes que se misturam (Telperion prateada, Laurelin dourada) e a ausência de rostos, conforme a ficha de Valinor. Falta, porém, situar a cena em Valmar diante do monte Ezellohar, com as Pelóri ao fundo, e a ficha de valinor aponta que as árvores ainda não são nomeadas. A cena da narração (Valar chamando os Eldar a Valinor) não exige figuras dos Valar; a ficha de valar proíbe rostos, o que o prompt já respeita.

**Falta do obrigatório:**
- Telperion e Laurelin não estão nomeadas nem têm ficha: o prompt descreve as duas árvores de forma genérica, sem o monte verde Ezellohar diante do portão oeste de Valmar e sem a cidade de Valmar (portões de ouro, cúpulas de prata, sinos)
- Ficha de Valinor pede planície fértil com muralha das Pelóri (montanhas altíssimas com neve) ao fundo, que o prompt não menciona

**Induz ao proibido / contradiz o livro:**
- O prompt diz 'a blessed land beyond the sea' sem indicar Valinor/Valmar, deixando a cena genérica; não há proibido grave, mas a luz das árvores precisa ser coerente com a época (Anos das Árvores, sem Sol)

**Sem ficha:** Telperion, Laurelin, Ezellohar (fundo)

Prompt original:
```
Two great trees on a green mound in a blessed land beyond the sea, one with dark green leaves silver beneath and dew of silver light, the other with young green leaves and golden flowers spilling golden light, their lights mingling; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Two great trees on a green mound before the western gate of Valmar in the blessed realm of Valinor, the Two Trees of the Valar: Telperion with dark green leaves silver beneath and clusters of silver light, Laurelin with young green leaves and clusters of golden flowers spilling golden light, their lights mingling over the plain; the silver domes and golden gates of Valmar and its bells in the distance, a wide plain of golden wheat and gardens, the high snow-capped walls of the Pelori mountains beyond; no Valar or figures visible, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I044 · bloqueio (7/10)

O prompt acerta ao mostrar os elfos com medo, escondidos e sem rostos, e ao ligar a cena à marcha para a guerra. Erra ao descrever os Valar como figuras blindadas, o que foge da ficha (luz majestosa e sem rosto, sem forma de guerreiro material), e ao tornar os elfos 'pequenos'. A ficha de valar não cobre os elfos, então eles vão em sem_ficha como central.

**Falta do obrigatório:**
- Os Valar em forma de luz/silhueta majestosa sem rosto, vistos em marcha de guerra (a cena é o medo dos elfos diante dos Valar em cólera, não um conselho)
- Elfos pequenos e escondidos, de costas ou de perfil, sem close de rosto (já presente no prompt)

**Induz ao proibido / contradiz o livro:**
- 'Armoured figures' pode sugerir armaduras de cavaleiros humanos ou de filme; a ficha pede luz e silhueta majestosa, sem figuras materiais de guerreiro
- 'Small elves' é ambíguo; o texto fala em Elfos temerosos, não em elfos de conto pequeno, e 'small' pode gerar criaturas infantis

**Sem ficha:** Elfos (Quendi, premiers Elfes, Eldar)

Prompt original:
```
Small elves hiding among rocks by a starlit lake, watching in fear as a column of radiant armoured figures of light marches north to war, seen from behind the elves; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Tall, slender Elves hiding among grey boulders on the shore of a starlit lake, crouched low and seen from behind, watching in fear as a column of radiant Valar, figures of pale light and majestic silhouette without any visible face, marches northward toward war across a dark plain under a sky of stars; the Valar glow with a cold golden light that outlines their forms, no faces, no close-up of any face; romantic 19th-century oil painting, soft dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I045 · corrigir (5/10)

A cena não contradiz o texto e respeita a regra de não mostrar o rosto, mas a ficha exige que a presença de Morgoth seja sugerida pela silhueta de torre, coroa de ferro e mãos negras, e o prompt atual não faz isso. Corrija a sombra para uma silhueta imensa, em forma de torre, com coroa de ferro e escudo negro, sem rosto.

**Falta do obrigatório:**
- Morgoth deve ser sugerido pela sombra enorme (figura 'like a tower', armadura negra, coroa de ferro com Silmarils, mãos queimadas), sem rosto
- A narração fala de Melkor como ameaça futura, mas o prompt não mostra nenhum elemento que ligue a cena a Morgoth além de uma corrente quebrada; a sombra alongada não é identificável como Morgoth

**Induz ao proibido / contradiz o livro:**
- Corrente de ferro quebrada num salão de mármore branco não é elemento canônico associado a Morgoth na ficha; o prompt sugere cena de prisão genérica sem a sombra de Morgoth como tirano
- A sombra alongada pode ser lida como figura de filme ou monstro sem forma, sem a silhueta de torre de ferro exigida pela ficha

Prompt original:
```
A broken heavy iron chain lying on the floor of an empty white marble hall, a long dark shadow stretching away from it toward the open doors; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A colossal dark silhouette of a tower-like figure looming in an empty hall of white marble, its shadow stretching across the floor toward the open doors; a heavy iron crown on its unseen head, a vast black shield at its side, a broken heavy iron chain lying in the foreground; face hidden in shadow, no close-up of any face; romantic 19th-century oil painting, dramatic light from the doors, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I046 · corrigir (6/10)

Os três picos negros de cinza e escória com fumaça no topo estão corretos segundo a ficha thangorodrim, e o prompt evita rosto e filme. Falta, porém, o portão de Angband na base e a planície de Ard-galen, além de sugerir Morgoth ou o brilho dos Silmarils, que a narração cita.

**Falta do obrigatório:**
- Angband (portão/entrada sob montanha, planície devastada à frente; o prompt mostra só os picos, sem o portão nem a planície como Ard-galen)
- Morgoth: a narração cita o senhor de Angband, mas o prompt não sugere sua presença (sombra, coroa de ferro ou mãos negras); a ficha permite só sugestão, sem rosto
- Silmarils: a narração cita as joias; a ficha exige brilho estelar, mas o prompt não traz nenhum sinal de luz

**Induz ao proibido / contradiz o livro:**
- 'Desolate plain' e 'dark mountain wall' são genéricos e não identificam Ard-galen; cenas de Angband sem o portão podem parecer uma montanha qualquer
- O prompt descreve os picos como 'jagged' e 'wreathed in smoke' (ok), mas sem o contexto de Angband pode ser lido como vulcão cônico (proibido pela ficha)

**Sem ficha:** Ard-galen (fundo), Ered Engrin (fundo)

Prompt original:
```
Three immense jagged black peaks of ash and slag wreathed in smoke rising above a dark mountain wall in the far north, a desolate plain before them; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Three immense black peaks of fused ash and slag, threefold and towering, wreathed in dark foul smoke rising from their summits against a darkened northern sky, their lower faces rising from a dark mountain wall of the Iron Mountains; at the base of the peaks a great iron-banded gate set into the rock, a tunnel mouth glowing dully with red fire, and before it a desolate plain of ash and filth stretching south, scorched and barren, no vegetation; a small faint star-white light glimmering within the smoke near the gate, suggesting a jewel's radiance; a vast shadowy silhouette of a dark lord crowned in iron barely seen at the threshold, face hidden in shadow; romantic 19th-century oil painting, no close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I047 · corrigir (4/10)

A narração fala da resistência de Elfos e Homens em Beleriand e da queda dos reinos, mas o prompt mostra apenas vigias noturnas numa planície sem nenhuma marca do afundamento. Falta o mar invadindo, as Ered Luin rachadas e a escala de paisagem que a ficha exige como obrigatório. Ajuste a cena para a queda final ou para o litoral resultante.

**Falta do obrigatório:**
- Terra se partindo e mar invadindo do norte e do oeste (queda de Beleriand)
- Ered Luin rachadas com um golfo do mar entrando
- Escala de paisagem ampla de costas novas e ilhas como Tol Morwen, ou faixa costeira de Lindon entre montanhas azuis e mar

**Induz ao proibido / contradiz o livro:**
- Prompt mostra fogueiras de vigia numa planície, cena de guerra de cerco sem o afundamento, o que não corresponde à narração de queda; mostra a região como planície seca e montanhas fumegantes (vulcânicas), o que não está na ficha
- Sugere a região sem água, quando a ficha exige o mar invadindo

**Sem ficha:** Ered Luin (fundo)

Prompt original:
```
A long line of watch-fires of elves and men on a wide plain at night, facing dark smoking mountains on the northern horizon, small figures; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Vast wide landscape of ancient Beleriand at the end of the First Age, the land breaking apart: deep cracks in the earth, the Great Sea surging in from the north and west over sinking plains, waves pouring into a broad gulf cut through a line of blue-grey mountain walls (the Ered Luin) in the distance, a few small distant figures of elves and men on a ridge watching the sea rise, dim stormy light with smoke rising from the far horizon, forest-covered hills and rivers being swallowed by the water, romantic 19th-century oil painting, no text, no letters, no frame, no blood, no bodies, no close-up of any face, no city, no film or actor likeness
```
