# Portão de lore: imagens

- Imagens: `canais/lotr-fr/pesquisa/relancamento-2026-12-04/amostras-radagast` · cenas `canais/lotr-fr/pesquisa/relancamento-2026-12-04/amostras-radagast/v2/eval-v1/cenas-v1.json` · juiz `claude-opus-5-5` (API, visão) · custo US$ 0.261 · 04/12/2026 12:20 · `tools/lore_check.py imagens`
- Resultado: passa 1 · refaz 4
- Regra (bíblia visual do canal): refaz até 2×; na 3ª reprovação, reenquadra (plano aberto/silhueta) ou BLOQUEIO.

| Cena | Nota | Veredito | Próximo | Motivo |
|---|---|---|---|---|
| 1 | 8 | passa | ok | A cabana modesta e vazia, na orla escura e retorcida de Mirkwood com terras abertas a oeste, está fiel às fichas e não mostra elementos do filme. O único ponto discutível é a luz quente vinda de dentro, que sugere um fogo aceso numa casa abandonada. |
| 2 | 6 | refaz | refazer com o ajuste | As aves, o marrom e a trilha estão corretos, mas o manto em farrapos dá a Radagast o visual de mendigo/filme, que é proibido. A floresta também aparece clara e ensolarada demais à esquerda para Mirkwood. |
| 3 | 3 | refaz | refazer com o ajuste | A cena contradiz o livro ao mostrar os cinco Istari chegando juntos num só navio. O porto, por sua vez, segue o figurino de cidade de mármore em penhasco, que é proibido. |
| 4 | 4 | refaz | refazer com o ajuste | Falta o obrigatório central de Orthanc: os quatro pilares que se abrem em quatro chifres. A muralha é de castelo, não de rocha, e há várias águias onde o livro traz só Gwaihir. |
| 5 | 5 | refaz | refazer com o ajuste | Yavanna, entidade principal, está vestida predominantemente de creme/dourado, com o verde apenas acessório, o que viola o obrigatório central. Além disso, aparece uma cidade branca genérica com arcadas clássicas no sopé do Taniquetil, item proibido. |

## Cena 1 · passa (8/10) · `canais/lotr-fr/pesquisa/relancamento-2026-12-04/amostras-radagast/img-1.jpg`

Fichas: mirkwood, rhosgobel · reprovações acumuladas: 0

- ✅ Rhosgobel na borda (eaves) da floresta, não no coração dela: A cabana fica numa clareira na orla: floresta densa à direita e ao fundo, céu aberto e terreno descoberto à esquerda.
- ✅ Terras abertas do vale do Anduin por perto (lado oeste): No canto superior esquerdo há um vale aberto com montanhas ao longe, o que é compatível com o vale do Anduin e as Montanhas Sombrias a oeste.
- ✅ Casa vazia, sem Radagast (TA 3018): Não aparece nenhuma figura humana. A porta está entreaberta (centro). Porém o interior está iluminado em tom quente, como se houvesse fogo aceso, e isso sugere ocupação; detalhe discutível.
- ✅ Vínculo com aves/bichos: Um bando de aves claras sai da porta e das árvores (centro-direita). É coerente com a lembrança de Radagast, sem mostrar um interior de zoológico.
- ✅ Mirkwood: troncos enormes e retorcidos, hera/líquen, escuridão: À direita, troncos colossais e retorcidos, cobertos de musgo e líquen pendente, num fundo escuro e enevoado. A névoa é cinza neutra, sem cores alucinógenas.
- ✅ Ausência de assinaturas do filme (árvore atravessando o telhado, torre de mago): A cabana é simples: madeira, telhado de palha musgoso e chaminé de pedra. Nenhuma árvore atravessa o telhado e não há torre.
- ✅ Floresta não clara/ensolarada na Terceira Era tardia: A luz dourada do outono vem do céu aberto a oeste e ilumina só a clareira. Dentro da floresta, à direita, o ambiente continua sombrio.

## Cena 2 · refaz (6/10) · `canais/lotr-fr/pesquisa/relancamento-2026-12-04/amostras-radagast/img-2.jpg`

Fichas: mirkwood, radagast · reprovações acumuladas: 1

- ✅ Radagast: mago com forma de homem velho: Figura de costas, centro da imagem, com cabelos/barba grisalhos longos saindo do capuz e cajado na mão direita.
- ✅ Radagast: vestes castanho-terra dominantes: Manto e capuz inteiramente marrons, sem outra cor dominante.
- ✅ Radagast: associação com aves: Pardais e tordos pousados nos ombros e no braço esquerdo, um gavião no ombro e outras aves voando à esquerda e à direita.
- ✅ Mirkwood: trilha estreita entre troncos enormes, retorcidos, com musgo/hera: A trilha segue para a direita até um túnel escuro de árvores. Há troncos musgosos nas bordas.
- ❌ Mirkwood: escuridão sob a copa, folhas escuras: O fundo da trilha é escuro, mas o terço esquerdo mostra um vale montanhoso ensolarado com céu dourado. A folhagem é laranja-avermelhada e viva, o que deixa a cena clara demais. Aceitável como borda da floresta, mas enfraquece a atmosfera.
- ✅ Sem teias bloqueando a trilha: Não há teias visíveis.
- ❌ Sem aparência de mendigo/figurino de filme: O manto está em farrapos, com tiras rasgadas pendendo por toda a figura. Isso lembra o Radagast andrajoso do filme de Jackson e o visual de mendigo proibido.

**Proibido visto:** Aparência de mendigo: manto todo esfarrapado, com tiras rasgadas (centro e esquerda da figura), que evoca o figurino do filme

**Ajuste no prompt:** Trocar 'worn brown tattered cloak' por 'dignified, intact earthen-brown wool robe and hooded cloak, simple but well-kept' e acrescentar 'short brown beard, not ragged, not beggar-like'. Remover o vale ensolarado com 'deep gloom under a dense dark canopy, huge gnarled ivy-covered trunks, dark leaves, faint greenish light, no open sunlit landscape'.

## Cena 3 · refaz (3/10) · `canais/lotr-fr/pesquisa/relancamento-2026-12-04/amostras-radagast/img-3.jpg`

Fichas: cirdan, gandalf, istari, mithlond, radagast, saroumane · reprovações acumuladas: 1

- ❌ Istari chegam separadamente (Saruman sozinho e primeiro): Cinco magos desembarcam juntos do mesmo navio no cais (centro-direita), o que contradiz diretamente 'different times' e 'came alone'.
- ✅ Círdan muito alto, velho, barba longa grisalha: Figura à direita, de manto cinza-prateado e barba longa, de braço estendido; atende à ficha.
- ✅ Cores dos Istari (azul-mar, castanho, branco, cinza): Mago de azul com chapéu pontudo, outro de castanho, outro de branco e dois de cinza. Os dois azuis da ficha aparecem como um azul e dois cinzas.
- ❌ Saruman de cabelo negro na chegada: A figura de branco tem capuz e não se distingue cabelo negro; nada no prompt pede isso.
- ❌ Gandalf menor, mais velho, cinzento, com cajado: Não há um mago cinzento claramente menor e apoiado no cajado. O mago mais destacado, à frente do grupo, é o azul.
- ❌ Porto em braço de mar longo com montanhas, paleta cinza/prateada, melancólica: Há fiorde com montanhas, mas a paleta é dourada e ensolarada, sem tom cinzento ou melancólico.
- ❌ Arquitetura não estilo Valfenda/Minas Tirith: À direita há colunatas e arcos de mármore branco ornamentados, e uma cidade branca em penhasco com torres altas ao fundo.
- ✅ Navio élfico não galeão humano: Navio branco de vela única, não é galeão. A proa curva lembra cisne/drakkar, que a ficha manda evitar (Alqualondë).

**Proibido visto:** Os cinco magos desembarcando juntos do mesmo barco; Cidade de mármore branco estilo Valfenda/Gondor com colunatas e palácios em penhasco (direita e fundo); Proa curva em forma de cisne (evitar)

**Ajuste no prompt:** Mostre só uma chegada: Saruman sozinho, de cabelo negro e veste branca, desembarcando de um navio élfico cinzento recebido por Círdan; ou então Gandalf sozinho, pequeno, velho e cinzento com cajado, recebendo Narya. Troque o porto por cais e casas baixas de pedra cinzenta num fiorde estreito, com luz prateada de fim de tarde, sem colunatas, palácios de mármore nem torres em penhasco, e com proa simples sem cisne.

## Cena 4 · refaz (4/10) · `canais/lotr-fr/pesquisa/relancamento-2026-12-04/amostras-radagast/img-4.jpg`

Fichas: gandalf, gwaihir, isengard, orthanc · reprovações acumuladas: 1

- ✅ Noite com lua (resgate de Orthanc): Lua cheia no alto à direita, céu noturno com nuvens.
- ✅ Gandalf de pé no pináculo de Orthanc: Há uma figura minúscula no topo da torre, sem detalhe suficiente para conferir o chapéu azul ou a capa cinza; isso é aceitável nessa escala.
- ✅ Águias gigantes de aparência natural (tons de águia-real): As aves têm plumagem marrom/dourada natural, sem cores fantasiosas nem arreios. A águia em primeiro plano, à esquerda, é enorme.
- ❌ Gwaihir sozinho como mensageiro: Aparecem cinco águias voando em volta da torre. No livro, Gwaihir chega sozinho a Orthanc; o próprio prompt pediu um bando.
- ✅ Orthanc: pedra negra brilhante e facetada: A torre central é negra, com reflexos de lua e faces verticais.
- ❌ Orthanc: quatro pilares fundidos que se abrem em quatro chifres no topo: A torre parece um obelisco/prisma afunilado, com várias pontas pequenas no cume. Não se veem os quatro piers distintos nem os chifres se abrindo com o espaço entre eles.
- ❌ Isengard: muralha circular de rocha saindo da montanha: O anel embaixo é uma muralha de alvenaria tipo castelo, com torreões e blocos. Fica numa planície de rio, afastada das montanhas à esquerda.
- ❌ Isengard 3018: sem verde dentro, fumaça dos poços: Há fumaça subindo dentro do anel, mas também se veem árvores escuras na planície interna, à esquerda da torre.
- ✅ Único portão em arco ao sul: Há um arco na muralha frontal, abaixo da torre. Não há outro portão visível.

**Proibido visto:** Muralha de alvenaria tipo castelo em vez de anel de rocha (base da imagem); Orthanc como prisma/obelisco único, sem os quatro pilares e os quatro chifres (centro); Árvores dentro do anel em 3018 (planície interna, à esquerda da torre)

**Ajuste no prompt:** Pedir uma única águia gigante (Gwaihir) chegando ao topo, sem bando. Descrever Orthanc como quatro pilares facetados de pedra negra brilhante, visivelmente separados no alto em quatro chifres afiados como pontas de lança, com uma plataforma estreita entre eles onde está Gandalf de capa cinza e chapéu azul. Trocar a muralha por um anel de penhascos de rocha natural que sai do flanco da montanha, sem ameias nem torreões. Deixar a planície interna árida, sem árvores, com poços fumegantes de luz vermelha e verde.

## Cena 5 · refaz (5/10) · `canais/lotr-fr/pesquisa/relancamento-2026-12-04/amostras-radagast/img-5.jpg`

Fichas: manwe, taniquetil, valinor, yavanna · reprovações acumuladas: 1

- ❌ Yavanna: mulher alta vestida de verde (verde dominante): À esquerda, o vestido é predominantemente creme/dourado claro. O verde aparece só como uma faixa ou sobreveste lateral e nas guirlandas, o que cai no proibido 'veste dominante branca/dourada'.
- ✅ Yavanna: ligação visível com plantas, árvores e colheita: Coroa de flores e frutos, braçada de maçãs e uvas, árvore florida atrás dela e lírios no canto inferior esquerdo.
- ✅ Manwë: veste azul: Manto e túnica azuis esvoaçantes, no centro da imagem.
- ❌ Manwë: cetro de safira: Segura um bastão longo, claro ou dourado, com estrela no topo. Não há safira visível. É detalhe menor.
- ✅ Manwë: majestade serena, sem raio nem armadura: Gesto aberto e rosto sereno. Sem raio, sem armadura e sem espada.
- ✅ Taniquetil: pico altíssimo de neve eterna acima das nuvens, vento: No canto superior direito, um pico nevado acima de nuvens, sob céu de redemoinhos de vento.
- ❌ Taniquetil à beira do mar, parte das Pelóri: A montanha surge sobre um vale com lago ou rio, sem mar nem cordilheira costeira clara.
- ❌ Sem cidade branca genérica no sopé: À direita, abaixo da montanha, há uma cidade branca com cúpulas, arcadas e aquedutos à beira d'água, ao pé do maciço.
- ✅ Cena: Yavanna e Manwë, dois, de dia: Duas figuras, sob luz dourada diurna.

**Proibido visto:** Veste dominante de Yavanna creme/dourada em vez de verde; Cidade branca genérica ao pé da montanha, com cúpulas e arcadas/aquedutos de ar clássico

**Ajuste no prompt:** Especificar 'Yavanna robed entirely in deep green, green gown as dominant color, no white or gold dress'. Dar a Manwë 'a sapphire-topped sceptre'. Mostrar o Taniquetil 'as the highest peak of a vast coastal mountain wall rising beside the sea, above the clouds'. Acrescentar 'no city, no buildings, no domes, no arches or aqueducts'.
