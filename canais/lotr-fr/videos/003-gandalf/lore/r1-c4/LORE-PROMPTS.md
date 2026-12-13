# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 60 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.023 · 12/12/2026 21:24 · `tools/lore_check.py prompts`
- Resultado: passa 5 · corrigir 4 · bloqueio 1
- Fichas recomendadas (entidade só de fundo, não bloqueia): Elfos (os primeiros, ao despertar do mundo)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I104 | 8 | passa | anneau-unique, bag-end, gandalf, hobbits, morgoth, sauron | — |
| I105 | 9 | passa | anneau-unique, bag-end, gandalf, hobbits, morgoth, sauron | — |
| I107 | 8 | passa | gandalf, valar | — |
| I108 | 7 | corrigir | gandalf, nienna, valinor | Valinor é nomeada, mas a imagem não a mostra: falta a terra abençoada (planície e jardins, ou as Pelóri brancas de neve ao fundo, ou a luz de Telperion/Laurelin). Só a casa isolada no mar escuro não basta.; A Maia precisa ser lida como Olórin (gandalf) em Valinor. O prompt diz só 'a Maia spirit', então o gerador não tem como saber quem é; deixe isso claro na composição, sem chapéu azul nem cajado. |
| I109 | 6 | corrigir | bag-end, hobbits | Maçaneta de latão amarelo no centro da porta redonda verde (Bag End); Hobbits descalços e de pés grandes e peludos (já está no prompt; manter); 'About three and a half feet tall' passa do porte moderno do hobbit: a ficha diz que hoje raramente passam de cerca de três pés (0,9 m), e 3,5 pés (~1,07 m) é alto demais.; 'Setting out alone' contradiz o livro: Frodo deixa Bag End acompanhado de Sam, Pippin e Merry (FotR I.3), e a cena de partida é de grupo, não de solidão.; O prompt não diz que a porta é de Bag End; a porta redonda verde em colina é a assinatura de Bag End e precisa ficar explícita. |
| I110 | 4 | corrigir | dol-guldur, mirkwood, valinor | Valinor visível: luz das Duas Árvores (prata de Telperion e ouro de Laurelin) ou luz coerente com a época; a cena não mostra nenhum elemento de Valinor além do 'salão escuro'.; Se a narração nomeia Dol Guldur e Grand'Peur (Mirkwood) como fundo, o prompt deveria mostrá-los ou deixar claro que são só referência; hoje a imagem não os mostra.; 'Dark hall' em Valinor contradiz a ficha: Valinor é luminosa (Telperion e Laurelin), e a escuridão só aparece depois do Escurecimento, que a cena não situa.; A cena diz que o texto 'se refere' a Dol Guldur, mas o prompt mostra só Valinor; a ligação entre a narração e a imagem não se sustenta sem uma leitura explícita do texto.; O Maia não é identificado: se é Olórin (Gandalf), a imagem deve dizer isso no comentário ou na descrição, sem rosto; se não é, o prompt deve deixar claro que é um espírito anônimo. |
| I111 | 3 | bloqueio | istari, orthanc, saroumane, sauron | Saruman: no livro, a chegada é sozinho e primeiro, com cabelo negro e veste branca; a cena deve mostrar uma figura de Saruman isolada, não um grupo de Istari.; Orthanc: descrição visível de quatro pilares fundidos com chifres no topo e plataforma entre eles, já presente no prompt, mas sem a escadaria de 27 degraus e a porta leste.; Istari: a cena mostra um grupo de magos, mas o narrador fala só de Saruman; a presença de outros Istari não é obrigatória e não pode ser aqui chegada conjunta.; Narração (N107) fala de Saruman como 'chef des Istari' e 'le plus savant', o que pede representação do grupo; o prompt atual mostra só a torre, sem Saruman visível, o que deixa Saruman e Sauron sem representação.; Sauron aparece só como nome na narração; se a cena o mostrar, deve ser sombra ou o Olho vermelho acima de Barad-dûr, nunca Olho gigante sobre Orthanc.; O prompt diz 'a small white-robed figure on top' sem indicar Saruman; a figura branca pode ser lida como Saruman de branco liso (ficha: vestes de muitas cores em 3018, branco só antes da traição). Melhor manter figura de costas e sem rosto. |
| I112 | 8 | passa | istari, saroumane, sauron | — |
| I113 | 6 | corrigir | palantir, saroumane, sauron | vestes que cintilam e mudam de cor ("of many colours"), não branco liso, pois a armadilha se fecha depois da queda de Saruman; manto de cor impossível de definir, como no balcão de Orthanc em 3019; mechas negras perto dos lábios e das orelhas no cabelo e na barba brancos; Saruman todo de branco liso com cabelo e barba brancos puros: a ficha só admite o branco puro antes da traição, e a cena narra justamente o fechar da armadilha, quando ele já está corrompido (vestes de muitas cores, TT III.10 e FotR II.2); Ambientação em sala de pedra genérica sem ligação com Orthanc: a pedra-vidente é a de Orthanc, e a sala deve deixar isso claro (aqui é livre, só não pode contradizer a ficha) |
| I115 | 8 | passa | istari, saroumane, sauron | — |

## Cena I104 · passa (8/10)

O Gandalf está certo: Cinzento, chapéu alto e pontudo azul com aba, cachecol prateado, barba branca, botas pretas enormes, de costas e sem rosto, como pede a ficha. O hobbit de costas respeita a ficha de hobbits. Erro na lista de entidades: a menção a 'Seigneur des Ténèbres' refere-se a Sauron na fala de Gandalf (Sauron é o 'Dark Lord' de FotR I.2), não a Morgoth, então morgoth sai e sauron entra (citado, não mostrado). Sugestão opcional, não obrigatória: indicar luz do dia filtrada pelas venezianas fechadas, já que a cena é de manhã (Bag End).

## Cena I105 · passa (9/10)

O Gandalf está fiel à ficha: manto cinzento, chapéu azul pontudo de aba larga, cachecol prateado, barba branca, botas pretas enormes, de costas e sem rosto, e a cena é diurna como em The Fellowship of the Ring I.2, com as venezianas reabertas e o sol entrando. A narração cita o Anel (anneau-unique) e o Seigneur des Ténèbres (morgoth), mas nenhum dos dois aparece na imagem, e Sauron não é nomeado; hobbits não aparecem como figuras, por isso ficam fora das entidades. A janela redonda é compatível com a toca descrita na ficha de Bag End.

## Cena I107 · passa (8/10)

O prompt descreve o obrigatório do Gandalf Cinzento da ficha: chapéu azul alto e pontudo, capa longa cinza, cachecol prateado, barba branca, botas pretas enormes e cajado, e mostra a figura de costas e sem rosto, como pede o canal. Os Valar e os Elfos aparecem só na narração, não na imagem, o que é aceitável. A cena (Gandalf sozinho junto a uma lareira fria) é invenção de clima que o livro não descreve, portanto livre, e não há elemento de filme nem proibido. A ficha valar não exige que os Valar apareçam nesta cena.

**Sem ficha:** Elfos (os primeiros, ao despertar do mundo) (fundo)

## Cena I108 · corrigir (7/10)

Acerto: Nienna de costas, sem rosto, com vestes cinzas de luto e a casa isolada com janelas para fora do mundo segue a ficha nienna; a Maia sem rosto e em luz suave respeita a ficha gandalf (Olórin antes do chapéu azul). Falta: a ficha valinor exige que, ao nomear Valinor, a imagem mostre algo dela (Pelóri, planície ou luz das Árvores), e a casa sozinha diante de mar escuro não cumpre isso.

**Falta do obrigatório:**
- Valinor é nomeada, mas a imagem não a mostra: falta a terra abençoada (planície e jardins, ou as Pelóri brancas de neve ao fundo, ou a luz de Telperion/Laurelin). Só a casa isolada no mar escuro não basta.
- A Maia precisa ser lida como Olórin (gandalf) em Valinor. O prompt diz só 'a Maia spirit', então o gerador não tem como saber quem é; deixe isso claro na composição, sem chapéu azul nem cajado.

Prompt original:
```
Nienna, a tall grey-hooded and grey-robed woman of sorrow, seen from behind at a window of a lonely house on the western edge of the world looking out on dark seas, and beside her a Maia spirit in Valinor, shown only as a tall figure of soft silver-grey light without visible face or features, listening; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Nienna, a tall grey-hooded and grey-robed woman of sorrow, seen from behind, alone at a window of a lonely stone house on the western edge of Valinor, looking out past the walls of the world over dark seas under a starry sky; beside her, a Maia spirit (Olorin) shown only as a tall figure of soft silver-grey light without visible face or features, listening; in the far background, the sheer white peaks of the Pelori mountains with snow and a faint silver glow from the Tree Telperion and golden light from Laurelin spilling over a green plain of Valinor; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I109 · corrigir (6/10)

Certo: os hobbits são pequenos, descalços, de cabelo castanho encaracolado, vistos de costas, sem close de rosto, e a porta redonda verde na colina segue a ficha de Bag End. Errado: a altura de 3,5 pés excede o porte atual de cerca de três pés, e a partida 'sozinho' contradiz a saída em grupo do livro. Ajuste a altura, coloque os companheiros e inclua a maçaneta de latão.

**Falta do obrigatório:**
- Maçaneta de latão amarelo no centro da porta redonda verde (Bag End)
- Hobbits descalços e de pés grandes e peludos (já está no prompt; manter)

**Induz ao proibido / contradiz o livro:**
- 'About three and a half feet tall' passa do porte moderno do hobbit: a ficha diz que hoje raramente passam de cerca de três pés (0,9 m), e 3,5 pés (~1,07 m) é alto demais.
- 'Setting out alone' contradiz o livro: Frodo deixa Bag End acompanhado de Sam, Pippin e Merry (FotR I.3), e a cena de partida é de grupo, não de solidão.
- O prompt não diz que a porta é de Bag End; a porta redonda verde em colina é a assinatura de Bag End e precisa ficar explícita.

Prompt original:
```
Frodo, a small hobbit about three and a half feet tall with curly brown hair and bare hairy feet, plain waistcoat and breeches, seen from behind, setting out alone along a green lane at autumn dusk with a heavy pack on his back, a round green door in a hill behind him; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Frodo Baggins, a small hobbit about three feet tall with curly brown hair and bare hairy feet, plain waistcoat and breeches, seen from behind, setting out along a green lane at autumn dusk with his companions Sam, Pippin and Merry behind him, Frodo carrying a heavy pack on his back, in the foreground a round green door set in a grassy hill, its brass knob shining at the exact middle, the hill of Bag End in the Shire; figures small against the lane, soft golden and amber evening light, low mist in the hollows, fallen leaves on the path; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I110 · corrigir (4/10)

Está certo o uso de uma figura sem rosto, luminosa e de costas ou de perfil, em estilo de pintura romântica, sem close. Está errado o 'salão escuro' em Valinor, que contradiz a luz das Árvores descrita na ficha valinor, e a narração cita Dol Guldur e Grand'Peur sem que a imagem os mostre (fichas dol-guldur e mirkwood); o texto de origem (identificado como Olórin, sem confirmação no índice) não está na ficha, então a identificação do Maia é suposição minha.

**Falta do obrigatório:**
- Valinor visível: luz das Duas Árvores (prata de Telperion e ouro de Laurelin) ou luz coerente com a época; a cena não mostra nenhum elemento de Valinor além do 'salão escuro'.
- Se a narração nomeia Dol Guldur e Grand'Peur (Mirkwood) como fundo, o prompt deveria mostrá-los ou deixar claro que são só referência; hoje a imagem não os mostra.

**Induz ao proibido / contradiz o livro:**
- 'Dark hall' em Valinor contradiz a ficha: Valinor é luminosa (Telperion e Laurelin), e a escuridão só aparece depois do Escurecimento, que a cena não situa.
- A cena diz que o texto 'se refere' a Dol Guldur, mas o prompt mostra só Valinor; a ligação entre a narração e a imagem não se sustenta sem uma leitura explícita do texto.
- O Maia não é identificado: se é Olórin (Gandalf), a imagem deve dizer isso no comentário ou na descrição, sem rosto; se não é, o prompt deve deixar claro que é um espírito anônimo.

Prompt original:
```
In a dark hall where people sit in despair, a Maia spirit in Valinor, shown only as a tall figure of soft silver-grey light without visible face or features walks unseen among them, and where he passes they lift their heads toward a soft growing light; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
In a vast hall of white stone in Valinor, under the silver light of Telperion and the golden light of Laurelin pouring through tall open arches, people sit in quiet sorrow with bowed heads, their faces turned away and never shown; a tall figure of soft silver-grey luminous form, without visible face or features, walks unseen among them, and where he passes they lift their heads toward a growing glow; distant domes of silver and golden spires of Valmar beyond the arches; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I111 · bloqueio (3/10)

A torre está bem descrita com os quatro pilares e os chifres, conforme a ficha de Orthanc, mas faltam a escadaria e a porta leste. A narração pede Saruman e Sauron, e o prompt não os mostra de forma fiel ao livro. O veredito é bloqueio apenas por falta de ficha central? Não: todas as entidades centrais têm ficha, então o problema é de corrigir.

**Falta do obrigatório:**
- Saruman: no livro, a chegada é sozinho e primeiro, com cabelo negro e veste branca; a cena deve mostrar uma figura de Saruman isolada, não um grupo de Istari.
- Orthanc: descrição visível de quatro pilares fundidos com chifres no topo e plataforma entre eles, já presente no prompt, mas sem a escadaria de 27 degraus e a porta leste.
- Istari: a cena mostra um grupo de magos, mas o narrador fala só de Saruman; a presença de outros Istari não é obrigatória e não pode ser aqui chegada conjunta.

**Induz ao proibido / contradiz o livro:**
- Narração (N107) fala de Saruman como 'chef des Istari' e 'le plus savant', o que pede representação do grupo; o prompt atual mostra só a torre, sem Saruman visível, o que deixa Saruman e Sauron sem representação.
- Sauron aparece só como nome na narração; se a cena o mostrar, deve ser sombra ou o Olho vermelho acima de Barad-dûr, nunca Olho gigante sobre Orthanc.
- O prompt diz 'a small white-robed figure on top' sem indicar Saruman; a figura branca pode ser lida como Saruman de branco liso (ficha: vestes de muitas cores em 3018, branco só antes da traição). Melhor manter figura de costas e sem rosto.

Prompt original:
```
Orthanc, a tall tower of gleaming black stone made of four mighty fused piers rising from a rocky ring, with four sharp horn-like pinnacles at the summit, a small white-robed figure on top, at dusk (not a smooth prism, not a spiky film tower); no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Orthanc, the tower of Isengard: a tall tower of black, gleaming stone, four mighty piers of many-sided stone fused into one body, opening near the summit into four sharp horn-like pinnacles, a narrow platform of polished stone between the horns; at its eastern side a great high door in the angle of two piers, reached by a flight of broad stairs of the same black stone; many tall deep windows like little eyes; standing alone on a rocky island ring in a flat plain, dusk light, a lone old figure seen from behind, cloaked in a cloak of shifting colours, small and far away on the summit platform, no face visible; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness, no giant eye on the tower
```

## Cena I112 · passa (8/10)

O prompt está fiel à ficha de Saruman: homem velho e alto, de vestes brancas e cabelo e barba brancos, de costas e sem rosto, o que respeita a regra de não mostrar close. Ressalvas menores: a ficha registra mechas negras perto dos lábios e das orelhas, e os 'diagramas de anéis' no estudo são livres (o livro não os descreve); Sauron só é nomeado na narração, então não precisa ser mostrado.

## Cena I113 · corrigir (6/10)

Acertos: o globo de cristal escuro com coração de fogo segue a ficha do palantír (TT III.10), e a figura de costas, sem rosto, respeita as negativas do canal. Erro: o branco puro de vestes, cabelo e barba é a aparência de antes da traição, mas a cena narra a armadilha que se fecha sobre ele, quando a ficha manda vestes de muitas cores, manto indefinível e mechas negras. Sauron é nomeado na narração mas não aparece, então não há obrigação visual para ele.

**Falta do obrigatório:**
- vestes que cintilam e mudam de cor ("of many colours"), não branco liso, pois a armadilha se fecha depois da queda de Saruman
- manto de cor impossível de definir, como no balcão de Orthanc em 3019
- mechas negras perto dos lábios e das orelhas no cabelo e na barba brancos

**Induz ao proibido / contradiz o livro:**
- Saruman todo de branco liso com cabelo e barba brancos puros: a ficha só admite o branco puro antes da traição, e a cena narra justamente o fechar da armadilha, quando ele já está corrompido (vestes de muitas cores, TT III.10 e FotR II.2)
- Ambientação em sala de pedra genérica sem ligação com Orthanc: a pedra-vidente é a de Orthanc, e a sala deve deixar isso claro (aqui é livre, só não pode contradizer a ficha)

Prompt original:
```
Saruman the White, a tall old wizard in white robes with long white hair and beard, seen from behind or in far profile, face not visible, seen from behind, bending over a smooth dark crystal globe in a dim stone chamber, the globe glowing with a heart of fire deep inside; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Saruman, a tall old wizard seen from behind or in far profile, face not visible, his robes shimmering and shifting through many colours that cannot be named, a cloak of indefinable colour that seems to change as he moves, long hair and beard white with black strands near the lips and ears, a ring on one finger, bending over a smooth dark crystal globe resting on a stone pedestal in a dim chamber of Orthanc, the globe glowing with a heart of fire deep inside; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I115 · passa (8/10)

Saruman está bem descrito pela ficha: velho alto, cabelo e barba brancos, vestes que mudam de cor ao se mover (o 'woven of all colours' do Conselho de Elrond), de costas e sem rosto, sem figurino de filme. Como a narração trata da queda e não de uma cena datada, a cor de muitas tonalidades é coerente com a fase tardia. Pequena lacuna: a ficha pede mechas negras perto dos lábios e das orelhas, mas isso é detalhe de close e não é obrigatório visível neste plano. Sauron é nomeado na narração e não aparece, o que é aceitável; a sombra da ficha ficaria bem se quisesse mostrar a presença.
