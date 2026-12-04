# Portão de lore: imagens

- Imagens: `canais/lotr-fr/videos/002-radagast/thumb-var` · cenas `canais/lotr-fr/videos/002-radagast/thumb-cenas.json` · juiz `claude-haiku-5-5` (API, visão) · custo US$ 0.001 · 04/12/2026 20:05 · `tools/lore_check.py imagens`
- Resultado: passa 3 · refaz 0
- Regra (bíblia visual do canal): refaz até 2×; na 3ª reprovação, reenquadra (plano aberto/silhueta) ou BLOQUEIO.

| Cena | Nota | Veredito | Próximo | Motivo |
|---|---|---|---|---|
| thumb-A | 8 | passa | ok | Nenhuma ficha foi fornecida e não há contradição com o livro: cajado vivo com folhagem, pássaro comum, luz dourada e mão sem rosto estão presentes. A única falha é de composição (a copa encosta na borda superior), que não altera o cânone. |
| thumb-B | 8 | passa | ok | Manwë (manto azul, cetro de safira, águia, neve) e Yavanna (alta, de verde, com espigas e folhagem) estão claramente reconhecíveis, sem elementos proibidos. Radagast aparece de costas com manto castanho-terra e aves, mas ocupa mais que o tamanho pedido no prompt. |
| thumb-C | 8 | passa | ok | A torre de Orthanc, a águia gigantesca de duas asas carregando Gandalf de capa cinza e chapéu azul, e a lua cheia estão claros e fiéis ao livro. A muralha de Isengard parece alvenaria e não rocha, mas isso é detalhe de cenário secundário. |

## Cena thumb-A · passa (8/10) · `canais/lotr-fr/videos/002-radagast/thumb-var/thumb-A.jpg`

Fichas: — · reprovações acumuladas: 2

- ✅ Cajado de madeira castanha simples, sem adornos: Vara de madeira marrom-clara, lisa e sem ornamentos, como pede o prompt.
- ✅ Mão em manga marrom-terra, sem rosto: Mão idosa segura o cajado, com manga de tom terroso; o rosto não aparece.
- ✅ Topo do cajado com folhagem verde viva e broto visível: Copa de folhas verde-esmeralda brilhantes no alto, com broto claro, é o ponto mais saturado da imagem.
- ✅ Tordo-pisco (pisco-de-peito-ruivo) pousado logo abaixo das folhas: Pássaro pequeno com peito alaranjado pousado no galho, logo abaixo da folhagem.
- ✅ Raio de luz dourada incidindo sobre o topo: Feixes dourados vindos do alto à direita iluminam a copa.
- ✅ Área florestal escura e vazia à esquerda para texto: Lado esquerdo em verde-escuro e sem elementos marcantes, adequado para texto.
- ❌ Espaço vazio acima do topo do cajado, sem cortar a copa: As folhas do topo encostam na borda superior do quadro, então a copa não fica totalmente dentro do enquadramento com margem livre acima.
- ✅ Sem texto, letras, moldura ou sangue: Não há letras, moldura nem sangue visíveis.

## Cena thumb-B · passa (8/10) · `canais/lotr-fr/videos/002-radagast/thumb-var/thumb-B.jpg`

Fichas: manwe, radagast, yavanna · reprovações acumuladas: 0

- ✅ Manwë: veste azul: Manto azul-profundo com padrão dourado estrelado, dominante na figura à esquerda.
- ✅ Manwë: cetro de safira: Cetro azul com cabeça de gema azul visível na mão direita.
- ❌ Manwë: olhos de fogo azul: Rosto em perfil e pequeno no enquadramento; os olhos não se distinguem como fogo azul.
- ✅ Manwë: águia como mensageira: Águia pousada no braço esquerdo, com plumagem natural.
- ✅ Manwë: neve eterna e altura: Cordilheira nevada atrás, em plano elevado.
- ✅ Yavanna: mulher alta vestida de verde: Veste verde dominante, figura alta à direita.
- ✅ Yavanna: ligação com plantas e colheita: Espigas de trigo e folhagem nos braços, flores no cabelo, floresta dourada atrás.
- ✅ Yavanna: sem Duas Árvores luminosas nem Sol/Lua de Valinor: Não há Duas Árvores luminosas; a luz é um feixe dourado vertical, sem leitura de Valinor.
- ✅ Radagast: vestes castanho-terra: Manto castanho-terra, visto de costas.
- ✅ Radagast: aves e associação com a natureza: Coruja e pássaro azul nos ombros, cajado, chapéu pontudo.
- ❌ Radagast: tamanho cerca de um quinto da altura: Ocupa cerca de um terço da altura da imagem, maior que o indicado no prompt; é entidade secundária.
- ✅ Proibido: elementos de filme (coelhos, trenó, excremento, ouriço): Nada disso aparece.
- ✅ Proibido: raio, armadura, elmo, espada: Nenhuma arma ou armadura; postura serena.
- ✅ Cena: sem textos, sem sangue, sem rostos em close: Sem texto nem moldura; rostos pequenos e distantes.

## Cena thumb-C · passa (8/10) · `canais/lotr-fr/videos/002-radagast/thumb-var/thumb-C.jpg`

Fichas: gwaihir, isengard, orthanc · reprovações acumuladas: 0

- ✅ Orthanc: pedra negra, brilhante e facetada, com quatro pilares que se abrem em chifres pontiagudos no topo: À esquerda, a torre negra e facetada tem múltiplas pontas no topo, em número compatível com os quatro chifres; o topo está cortado pela borda.
- ✅ Eagle natural, gigantesca, de duas asas, em voo com as asas abertas: Águia dourado-marrom de duas asas, em voo, com envergadura que domina o céu; aparência natural, sem sela ou arreios.
- ✅ Gandalf carregado nas garras, visto de costas, com capa cinza e chapéu azul pontudo: A figura de capa cinza e chapéu azul pontudo está presa nas garras, visto de costas, como pede a ficha.
- ✅ Noite com lua cheia atrás da águia: Lua cheia e céu azul-noturno ao fundo, atrás da águia.
- ✅ Isengard com fumaça e fornalhas sob a torre: Fumaça e brasas alaranjadas no vale, com construções e chaminés junto a um recinto murado.
- ❌ Muralha circular de rocha negra e planície em forma de tigela, sem vegetação verde: O recinto murado aparece, mas a muralha tem aparência de alvenaria, não de penhascos de rocha negra; a planície interna não se distingue como tigela. Detalhe secundário de cenário.
- ✅ Sem coisas proibidas: sem sela, sem penas luminosas, sem cores fantasiosas na águia: Penas douradas com reflexos, sem brilho próprio; nenhuma sela ou arreio visível.
