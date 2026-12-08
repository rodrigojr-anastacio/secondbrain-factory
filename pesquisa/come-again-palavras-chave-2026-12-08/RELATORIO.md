# Come Again? · palavras-chave, padrões e próximos vídeos · ANÁLISE (08/12/2026)

**Resumo (5 linhas)**
1. O nicho está numa onda forte agora (out–dez/2026), mas a fórmula **"The Deadliest/Most Dangerous X Ever Sold" virou cemitério de clones**: dezenas de canais novos com 1–500 views por vídeo. Os nossos 2 vídeos estão nele (80s Toys **254 views**, Vintage Candy **10 views**).
2. O que tem lift alto nos outliers: gancho **"most controversial"** (×3,5), **"ever made"** (×5,4), nostalgia de sumiço (**"don't exist anymore"** ×9,2, **"discontinued"**, **"eat again"**), década **1960s** (×2,3). "Deadliest" tem lift **0,61** (saturado) e a bíblia já proíbe.
3. O "vida" do nicho = **"The [superlativo] [categoria] Ever Sold/Made"**. O que decide é a **categoria estreita** (squishy 23,8×, Barbie 11,8×), não o superlativo. Para nós, o superlativo permitido que funciona é **"Most Controversial"** (1,1 mi, 1,0 mi, 691 mil, 629 mil).
4. A home empurra Steve Talks Food, ToyAutopsy, Crunchy History, Controversy Explained (todos "Ever Sold/Made") e shorts de nostalgia de salgadinho.
5. Propostas aprovadas no crivo: **Christmas Toys (Natal: produzir já), Mail-Order, Soda Ingredients, 70s Playgrounds**. Reprovei 2 títulos no crivo e cortei 6 temas (appliances, science kits, beauty, decorações de Natal, prêmios em comida, cereal).

Fontes: tudo em `COLETA.md` e nos CSVs desta pasta (869 vídeos vistos + 5.254 dos 40 canais, Data API de 08/12/2026), mais 15 buscas yt-dlp via WARP e `videos.list` de 10 referências (08/12/2026). Custo pago US$ 0. "×" = views ÷ mediana dos últimos 30 longos do canal. VPH = views ÷ horas de vida (média, não do 1º dia).

---

## 0. O diagnóstico que muda tudo: nossos 2 vídeos

| vídeo | publicado | views (08/12) | % assistido |
|---|---|---|---|
| The Most Dangerous 80s Toys Ever Sold | 29/11 | 254 | 8% |
| The Most Dangerous Vintage Candy Ever Sold | 03/12 | 10 | 17% |

- **ToyAutopsy publicou "The Deadliest 80s Toys Ever Sold" em 01/12** (2 dias depois do nosso) e tem **262.620 views**. Mesmo tema e mesma fórmula: o que separa é o canal ter público e histórico.
- Clones com o título genérico, em busca de 08/12: "The Deadliest Sodas Ever Sold" (Still On Shelves 2, Mike Food Theory 1), "Most Dangerous Kitchen Gadgets Ever Sold" (Recalled 14), "Deadliest Christmas Decorations Ever Sold" (26, 69, 186), "Deadliest Beauty Products Ever Sold" (13, 66). O canal "Banned Aisle" (criado 03/11/2026) tem 11 longos e mediana **270**.
- **10 views em 5 dias no Candy** quer dizer que o YouTube quase não testou o vídeo. **Hipótese:** o canal herdou o histórico do Clearance (público de guerra) e não tem sinal do nicho. **Pedido ao Rodrigo:** abrir o Studio do Candy (impressões e CTR de 48 h; status "privado/não listado"; "Verificações"), porque sem esses números não dá para separar embalagem de distribuição.
- Consequência para as propostas: **sair do título idêntico aos clones**. Cada proposta usa uma categoria que eles não pegaram, ou uma fórmula de canal pequeno que deu outlier.

## 1. Palavras-chave (en-US): ranking por lift
Corpus `titulos_de_nicho` de `palavras.csv`: 211 outliers (≥ 3× a mediana) × 692 comuns. Lift = % nos outliers ÷ % nos comuns. Só termos com n ≥ 5 nos outliers.

### Palavras de gancho
| termo | n out. | n com. | lift | exemplo (views · × · VPH) |
|---|---|---|---|---|
| don't exist / anymore | 7 | 2 | **9,2** | Top 30 Snacks That Don't Exist Anymore (WatchMojo) 2,2 mi · 50× · 112 |
| eat again / never eat | 5 | 0 | 32,8* | 10 Cereals Every 1960s Kid Remembers — But Can Never Eat Again (Throwback America) 156 mil · 166× · 28 |
| discontinued ("10 discontinued") | 8 | 4 | **5,8** | 10 Discontinued Candy We All Miss (Controversy Explained) 121 mil · 2,3× · **1.706** |
| ever made | 9 | 5 | **5,4** | The Most Controversial Candy Ever Made! (Controversy Explained) 1,1 mi · 20,9× · 1.368 |
| most controversial | 10 | 9 | **3,5** | The Most Controversial Happy Meal Toys Ever Sold (Steve Talks Food) 1,0 mi · 1,3× · **3.936** |
| top N | 32 | 33 | 3,1 | (formato antigo WatchMojo/BabbleTop; pouco recente) |
| actually | 7 | 10 | 2,2 | Every Childhood Snack That Was Actually Dangerous (Food Mark) 345 mil · 25,6× |
| most dangerous | 16 | 27 | 1,9 | The Most Dangerous Halloween Candy Ever Given Out (Crunchy) 806 mil · 10,5× |
| illegal now/today | 11 | 24 | 1,5 | 30 Candies From the 1970s That Are ILLEGAL Now (How It Used to Be) 1,6 mi · 522× |
| banned | 26 | 66 | 1,3 | (muito usado, pouco discriminante) |
| ever sold | 14 | 33 | 1,4 | ver §0: é a fórmula dos clones |
| **deadliest** | 6 | 32 | **0,61** | só funciona para quem já tem público (Steve, ToyAutopsy) |
| explained | 12 | 65 | 0,6 | "Explained in N Minutes" está saturado |

\* n pequeno (5 × 0): sinal, não regra.

Nos títulos recentes (desde 01/06/2026, todos os vídeos, não só outliers): "weirdest/strangest/dumbest" mediana **121 mil** views e VPH 195; "ever made" 154 mil; "most dangerous" 123 mil; "most controversial" 95 mil; "deadliest" 35 mil; "ever sold" 35 mil; "banned" 6 mil; "illegal now" 3,5 mil.

### Palavras de tema
| termo | lift | o que puxa |
|---|---|---|
| 1960s / "the 1960s" | **2,3–2,6** | Throwback America (canal de fev/2026): 166×, 166×, 126× |
| candy / candies | 1,9–2,0 | Steve 6,3 mi; Controversy 1,1 mi; How It Used to Be 1,6 mi |
| cereals | 1,9 | Steve 705 mil (18/11); Crunchy 257 mil |
| toys | 1,7 | ToyAutopsy squishy 2,1 mi; dolls 321 mil |
| soda | 1,6 | Throwback "10 Sodas From the 1960s That Are Now Extinct" 126×; Crunchy Sodas 306 mil · 4,0× |
| foods / food items | 1,4–3,0 | fast food é o tema mais batido |
| 1970s | 1,2 | How It Used to Be e Yesterday Vault, com listas longas de 25–50 itens |
| 1980s / 80s | 0,9–1,1 | **neutro**: o recorte "80s" do nosso piloto não tinha vantagem |
| vintage | 0,96 | **neutro**: o recorte do nosso Candy não tinha vantagem |
| kids / toy | 0,5–0,7 | muito genérico |

Autocomplete (1.204 sugestões): banned 198, toys 181, dangerous 148, 90s 93, candy 88, discontinued 88, forgotten 83, 80s 82, deadliest 75, recalled 64. Sugestões de categoria: "discontinued sodas", "discontinued drinks", "discontinued cereals", "banned and controversial foods", "banned christmas song".

### O "vida" deste nicho
A estrutura **"The [superlativo] [categoria estreita] Ever Sold/Made"** é o "vida": está em 6 dos 10 maiores outliers recentes. Quem ganha não é o superlativo, é a **categoria** que ninguém pegou ainda (squishy/fidget 23,8×, Barbie 11,8×, LEGO 7,6×, Happy Meal toys 1,0 mi). Como "deadliest" é proibido na bíblia e saturado, o nosso superlativo deve ser **"Most Controversial"** (ou "Most Dangerous" só em categoria virgem).

## 2. Padrões que explodem

### Fórmulas de título (recentes, com número)
| fórmula | exemplo | views · × |
|---|---|---|
| The Most Controversial [cat.] Ever Made/Sold | Controversy Explained: Candy · Barbie Dolls · LEGO Sets | 1,1 mi 20,9× · 629 mil 11,8× · 403 mil 7,6× |
| The Deadliest [cat. estreita] Ever Sold | ToyAutopsy: Squishy and Fidget Toys · 90s Toys | 2,1 mi 23,8× · 616 mil 7,0× |
| [N] [cat.] From the [década] That Are ILLEGAL Now | How It Used to Be: 30 Candies From the 1970s | 1,6 mi 522× |
| These [N] [cat.] Disappeared and Nobody Noticed | Throwback America: Candy Bars | 749 mil 797× |
| [N] [cat.] Every [década] Kid Remembers — But Can Never Eat Again | Throwback America: Cereals | 156 mil 166× |
| Every [cat.] That Was Actually Dangerous | Food Mark: Childhood Snack | 345 mil 25,6× |
| [N] Strange [cat.] [década] Kids Ordered by Mail | The Yesterday Vault: Comic Book Toys | 456 mil 16,8× |

### Duração
Entre os longos com mediana conhecida, a taxa de outlier é maior em **10–15 min (59%)** do que em **15–20 min (35%)** ou 20–30 min (37%). Steve e ToyAutopsy ficam em 13–19 min. **Hipótese** para depois do teste: 13–16 min em vez de 15–18. Não muda a bíblia agora.

### Recorte
- **Lista** domina: só 2 histórias únicas no topo ("The 'Deadly' Bubble Christmas Light Explained", Silver Cymbal, 293 mil, 2,9×, canal de 1,1 mi; "Golden Crisp", Weird History Food, 2,7×). Para canal novo, lista.
- **Categoria estreita > categoria larga** (§1). Década ajuda quando é **1960s/1970s** com gancho de sumiço ou de ilegal; "80s" e "vintage" foram neutros.
- **Datas sazonais funcionam quando o assunto é a data:** Halloween Candy (Steve 854 mil; Crunchy 806 mil, 10,5×), Christmas Treats (Food Mark, 81 mil, **6,0× em 7 dias**, 01/12/2026). "Thanksgiving Food" do Steve fez 0,21×.

### Thumbs (48 outliers de nicho ≥ 100 mil, `thumbs.csv`)
- **12 sem texto, 27 com 1–3 palavras, 5 com mais de 3.** A regra de ≤ 3 palavras está confirmada.
- Texto dominante: **1 palavra de veredito** ("BANNED!", "poison." Steve 6,3 mi, "burned." ToyAutopsy 2,1 mi, "rots teeth") ou **número + categoria + sumiço** ("10 SODAS GONE", "10 VANISHED CEREALS").
- **Grade de produtos rotulados** sem título: 4 casos grandes (Controversy Explained Candy 1,1 mi, Food Mark 345 mil e 296 mil, Finest Explainer 6,2 mi).
- **Rosto:** quase nenhum nos outliers de nicho (só nos canais de entretenimento: HopeScope, Addie Bowley). O padrão "still life + 1 palavra com ponto" da nossa bíblia é exatamente o do Steve e da ToyAutopsy.

### Canais pequenos com outlier (prova de que dá para entrar)
| canal | criado | inscritos | mediana 12 m | outlier |
|---|---|---|---|---|
| ToyAutopsy | nov/2024 (vídeos desde nov/2026) | 5 mil | 88 mil | Squishy 2,1 mi (21 vídeos) |
| Throwback America | fev/2026 | 5,9 mil | 1,2 mil | Candy Bars 749 mil (797×) |
| How It Used to Be | mar/2026 | 18,9 mil | 2,3 mil | 1970s Candies 1,6 mi (522×) |
| Steve Talks Food | mar/2026 | 24,3 mil | 780 mil | Candy 6,3 mi (10 vídeos) |
| Controversy Explained | 2023 | 12,1 mil | 53 mil | Candy 1,1 mi (20,9×) |
| Food Mark | mai/2025 | 12,6 mil | 11 mil | Steak 415 mil; Snack 345 mil |

Padrão comum: **canal com nicho claro desde o 1º vídeo** e o outlier vem entre o 5º e o 20º vídeo. ToyAutopsy saiu do zero com ~1 vídeo por dia (21 longos entre 08/11 e 06/12).

## 3. O que a home e os relacionados empurram
- **R1 (perfil frio): vazia.** R2 (depois de 6 assistidos): 10% de nicho, só shorts de nostalgia de salgadinho ("What snack do you want back most from the 90s & 2000s?" 1,0 mi). **R3 (depois de 11): 40% de nicho.** Steve Talks Food aparece 6×, mais Crunchy, ToyAutopsy, Controversy Explained, Finest Explainer.
- O algoritmo junta **"Most Controversial … Ever Sold/Made" com "Deadliest … Ever Sold"**: Happy Meal Toys (Steve e Crunchy), Haunted Toys (ToyAutopsy), Discontinued Candy (Controversy), Thanksgiving Food (Steve), Computer Viruses (Finest Explainer, 6,2 mi).
- Nos relacionados dos vídeos assistidos aparecem também GMM, WatchMojo, Throwback America, The Yesterday Vault e true crime ("How Every Serial Killer Was Caught"). O público é de **curiosidade-explicador**, não de colecionador.
- Leitura: para entrar na home de quem vê Steve/ToyAutopsy, o título precisa da **mesma moldura** ("… Ever Sold/Made") e de uma **categoria que eles não pegaram**.

## 4. Próximos 5: proposta, crivo e cortes
Detalhe de cada aprovado em `PROPOSTAS.md`. Crivo feito por mim com a régua do `skills/embalagem/CRIVO.md` (itens 0–7, um par título+thumb por proposta; o item 8, de 3 thumbs diferentes, fica para a embalagem de cada vídeo). Este job não tem subagente, então **não houve revisor independente**: o crivo oficial (3 pares, revisor novo) continua obrigatório na etapa 1 de cada vídeo.

| # | título | veredito | motivo |
|---|---|---|---|
| 1 | The Most Controversial Christmas Toys Ever Sold | **APROVADO** | data quente (Food Mark 6,0× em 7 dias), superlativo permitido, nenhum título igual |
| 2 | The Most Dangerous Things Kids Could Order by Mail | **APROVADO** | categoria virgem (só 1 vídeo no ângulo do perigo, com 506 views), Yesterday Vault 16,8× |
| 3a | 10 Sodas That Were Pulled From Shelves Too Late | **REPROVADO** (rodada 1) | item 2: não há 10 refrigerantes "retirados" com fonte segura (sacarina só ganhou aviso; a sacarina e o lítio não tiveram proibição formal documentada) |
| 3b | The Most Dangerous Soda Ingredients Ever Sold | **APROVADO** (rodada 2, substituto) | o item vira o ingrediente: 8 ingredientes com data e órgão (1903 → 2024); fórmula 1 da bíblia; nenhum clone usa "ingredients" |
| 4 | The Most Dangerous 70s Playgrounds Ever Built | **APROVADO** | Crunchy 2,2×, Forgotten Banned 10,4×; nenhum clone "Ever Built" |
| 5 | The Most Dangerous 60s Appliances Ever Sold | **REPROVADO** | itens 5 e 7: "Most Dangerous Home Appliances Ever Sold" já tem clones (3 e 1 views); só 1 referência recente acima da mediana no tema exato. Na resposta honesta ao item 7, eu mesmo não clicaria |

### Temas cortados antes do crivo
| tema | por quê (número) |
|---|---|
| Chemistry sets / science kits (backlog 76) | ToyAutopsy "The Deadliest Science Kits Ever Sold" (05/12): 17,8 mil, **0,2×** |
| Beauty products (backlog 82) | só clones (13, 20, 66, 452 views); nenhum outlier de nicho ≤ 400 d |
| Christmas decorations | listas com 69–455 views; só 1 história única (bubble light) funcionou, num canal de 1,1 mi |
| Toys hidden in food / Happy Meal (backlog 79) | 5 vídeos grandes em 2 meses (Steve, Crunchy, ToyAutopsy, Controversy ×2); marca viva no termo forte |
| Breakfast cereals | Steve 705 mil em 18/11 e Crunchy 257 mil: recente demais |
| Toy guns | ToyAutopsy em 06/12 (VPH 4.336) e item 1 do nosso 001 |

### Desvios da bíblia (só se o Rodrigo aprovar)
- **#1 "Most Controversial":** nenhuma das 3 fórmulas de `titulo.md` usa esse gancho. Evidência: 4 vídeos ≥ 500 mil em 3 meses. O eixo "o que mudou depois" continua: 6 de 9 itens com recall, proibição ou lei.
- **#2 "Things Kids Could Order by Mail"** e **#4 "Ever Built"** saem das fórmulas pelo mesmo motivo do §0 (fugir do título dos clones), com a evidência em `PROPOSTAS.md`.
- **Itens 2007 no #1** (Aqua Dots, ímãs, tinta com chumbo) fogem do "foco retrô 1950–2000", mas são o fecho com a lei CPSIA de 2008. Alternativa sem desvio: parar em 1999.

## 5. O que recomendo além dos 5 (para decidir)
1. **Ordem:** o #1 (Natal) na noite de sáb 12/12, para ir ao ar dom 13 ou seg 14. Depois de ~18/12 ele perde a janela e vai para dez/2027.
2. **Studio do Candy** antes de produzir mais (§0): se a impressão for perto de zero, o problema é distribuição do canal herdado, não embalagem.
3. **Hipóteses para registrar na bíblia depois do teste** (não registrei: o Rodrigo aprova antes): "Most Controversial" como fórmula 4; duração de 13–16 min; recortes "60s/70s" no lugar de "80s/vintage"; nunca o título idêntico aos clones (conferir com yt-dlp antes da embalagem).
