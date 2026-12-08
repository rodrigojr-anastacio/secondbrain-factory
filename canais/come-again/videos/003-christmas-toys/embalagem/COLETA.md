# Coleta de embalagem: come-again/003 "The Most Controversial Christmas Toys Ever Sold" (en-US)

Coleta de 08/12/2026, custo zero. Script: `skills/embalagem/scripts/pesquisa_embalagem.py`. A busca foi feita por yt-dlp via WARP (sem cota). Views, datas e medianas vêm da Data API (`videos.list`, `channels.list`, `playlistItems`). **Sem `search.list`.**

- **Busca:** 33 termos de 30 resultados cada (`busca/*.jsonl`): os 8 do pedido, 12 de títulos/refs da proposta ("The Most Controversial Christmas Treats Ever Sold", "…Candy Ever Made", "…Barbie Dolls Ever Made", "…Children's Toys Ever Made", "25 Christmas Toys 80s Kids Begged For…", "40 Dumbest Toys Americans Actually Wrapped…", "Steve Talks Food deadliest candy", "ToyAutopsy squishy", "christmas toys that caused riots", "christmas toys parents fought over", "christmas toys that were banned", "toy recall history"), 8 de cena-ação/prova ("cabbage patch riots", "tickle me elmo craze", "toy crazes that caused chaos", "christmas shopping riots history", "recall notice toys history", "declassified files", "the product that was recalled", "furby nsa ban") e 5 de documento ("archive in minutes", "the files they tried to hide", "newspaper headlines history toys", "fbi file on", "classified report history explained").
- **Resultado:** 800 vídeos, 448 dentro de ≤ 400 dias, 174 medianas de canal (últimos ≤ 30 vídeos longos ≥ 3 min) → `refs.csv` e `medianas.json`.
- **Cota da Data API gasta: 437 unidades** (66 + 196 + 109 + 66 em 4 rodadas de `enriquecer`, que reaproveita as medianas já salvas).
- **Mosaicos** (Read em todos):
  - `mosaico.jpg`: top 9 genérico + os 2 nossos. Tem ruído de fora do nicho (Max the Meat Guy, Asmongold…).
  - `mosaico-nicho.jpg`: refs da proposta + outliers de Natal.
  - `mosaico-nicho2.jpg`: ToyAutopsy, Crunchy, Food Mark, nostalgia de Natal.
  - `mosaico-prova-acao.jpg`: candidatos a carimbo/documento e a multidão.
  - `mosaico-documento.jpg`: Archive in Minutes etc.
  - `mosaico-extra.jpg`
  - `mosaico-clones-natal.jpg`: os clones de dez/2026.
  - Cada um tem a versão `-320.jpg` para celular.

## 1. Top do tema (≤ 400 d, nicho de "produtos/brinquedos que deram errado" + Natal)

Vocabulário de thumb usado na tabela: rosto-emocao, objeto-simbolo, conflito-xvy, numero-estatistica, antes-depois, cena-acao, documento-evidencia. Para o nosso canal, os nomes da bíblia: **still-life-palavra**, **grade-produtos**, **prova-carimbo**, **cena-acao**.

| link | canal | views | data | mediana canal | ×med | padrão de título | padrão de thumb |
|---|---|---|---|---|---|---|---|
| [3Ika6QR1TPE](https://youtu.be/3Ika6QR1TPE) | Steve Talks Food | 6.303.408 | 2026-10-31 | 779.796 | 8,1 | The Deadliest X Ever Sold | still-life-palavra ("poison." + etiquetas "illegal", "choking hazard") |
| [30jxZ2CMUHc](https://youtu.be/30jxZ2CMUHc) | Steve Talks Food | 3.089.234 | 2026-10-28 | 779.796 | 4,0 | The Deadliest X Ever Sold | still-life-palavra ("banned." + etiquetas) |
| [PZxGZWeoNXE](https://youtu.be/PZxGZWeoNXE) | ToyAutopsy | 2.103.057 | 2026-11-26 | 88.185 | **23,8** | The Deadliest X Ever Sold | still-life-palavra ("burned.") |
| [b5-7OreGEbw](https://youtu.be/b5-7OreGEbw) | Good Mythical Morning | 1.844.263 | 2026-06-02 | 1.358.210 | 1,4 | pergunta "Why Were These Toys Banned?" | rosto-emocao + carimbo "BANNED" + carrinho elétrico pegando fogo |
| [z0_wrQ0_ZDA](https://youtu.be/z0_wrQ0_ZDA) | Finest Explainer | 1.661.981 | 2026-04-10 | 762.696 | 2,2 | "Kids Toy BANNED For Obvious Reasons" | grade-produtos (Easy-Bake, Snacktime Cabbage Patch, Buckyballs, Sky Dancers, Aqua Dots, Gilbert Atomic Energy) |
| [XDJiHXEvGHI](https://youtu.be/XDJiHXEvGHI) | Vanessa Wingårdh | 1.517.364 | 2026-02-27 | 343.456 | 4,4 | denúncia com número | rosto-emocao + brinquedo com IA |
| [vToFAj7hErM](https://youtu.be/vToFAj7hErM) | Controversy Explained | 1.116.143 | 2026-11-04 | 53.455 | **20,9** | The Most Controversial X Ever Made! | grade-produtos (8 produtos, rótulo de 1–2 palavras) |
| [2P87ieWQpRU](https://youtu.be/2P87ieWQpRU) | Steve Talks Food | 1.031.082 | 2026-11-27 | 779.796 | 1,3 | The Most Controversial X Ever Sold | still-life-palavra ("not for kids.") |
| [3y3u3aIWy_4](https://youtu.be/3y3u3aIWy_4) | Crunchy History | 806.312 | 2026-10-22 | 76.881 | 10,5 | The Most Dangerous X Ever Given Out | grade-produtos |
| [Q5lp2HzPb0s](https://youtu.be/Q5lp2HzPb0s) | Crunchy History | 758.393 | 2026-08-04 | 76.881 | 9,9 | The Most Dangerous X Ever Made | grade-produtos |
| [IjC0Iq-6qeE](https://youtu.be/IjC0Iq-6qeE) | Crunchy History | 691.392 | 2026-09-11 | 76.881 | 9,0 | The Most Controversial Children's Toys Ever Made | grade-produtos ("SPY DEVICE" no Furby, "CHEST GROWS", "INDECENT") |
| [e5VwDApwKhQ](https://youtu.be/e5VwDApwKhQ) | Forgotten American Christmas | 641.255 | 2026-11-11 | 1.733 (n=14, canal novo) | 370 | "15 Christmas Toys Every American Kid Wanted in the 1970s" | cena-acao (loja de brinquedos lotada em 1977) + faixa "CHRISTMAS TOYS 1977" |
| [KaSq_fak7i8](https://youtu.be/KaSq_fak7i8) | Controversy Explained | 629.852 | 2026-11-19 | 53.455 | 11,8 | The Most Controversial X Ever Made! | grade-produtos |
| [ot51FtzLbK8](https://youtu.be/ot51FtzLbK8) | ToyAutopsy | 616.588 | 2026-11-27 | 88.185 | 7,0 | The Deadliest 90s Toys Ever Sold | still-life-palavra ("killed.") |
| [oJJLYTuDvhA](https://youtu.be/oJJLYTuDvhA) | Crunchy History | 537.334 | 2026-06-30 | 76.881 | 7,0 | The Most Controversial X Ever Sold | grade-produtos |
| [Fzc4TibQkuA](https://youtu.be/Fzc4TibQkuA) | The American Rooms | 493.088 | 2026-11-01 | 6.947 | 71,0 | "Walking Through a 1985 Kmart at Christmas" | cena (corredor da loja de Natal, sem tumulto) + faixa |
| [wWkDvIuVNx0](https://youtu.be/wWkDvIuVNx0) | Recollection Road | 443.536 | 2025-12-23 | 13.491 | 32,9 | "Top Christmas Toys from 1970s and 1980s" | rosto-emocao (criança eufórica) |
| [l03FzGPRT6s](https://youtu.be/l03FzGPRT6s) | Back to Yesterday | 376.828 | 2025-11-22 | 5.111 | 73,7 | nostalgia | foto de época na árvore de Natal + seta |
| [VPBpBG6ss84](https://youtu.be/VPBpBG6ss84) | Food Mark | 345.436 | 2026-09-05 | 13.502 | 25,6 | "Every Childhood Snack That Was Actually Dangerous" | grade-produtos (2×2, fundo branco) |
| [gMxF_r8i0Ig](https://youtu.be/gMxF_r8i0Ig) | ToyAutopsy | 321.836 | 2026-11-25 | 88.185 | 3,6 | The Deadliest Dolls Ever Sold | still-life-palavra ("kerosene.", **Cabbage Patch em chamas** + Barbie 1992) |
| [0Q5aXI4LEzE](https://youtu.be/0Q5aXI4LEzE) | ConspiraTea | 316.869 | 2026-04-09 | 56.473 | 5,6 | "The NeeDoh Craze Is Getting Out of Control" | cena-acao (adultos se atropelando na loja) + "OVER A TOY?!" |
| [ec_Gc2uigZo](https://youtu.be/ec_Gc2uigZo) | Crunchy History | 265.192 | 2026-04-03 | 76.881 | 3,4 | The Most Dangerous Products Companies Had to Recall | grade-produtos |
| [qyFeNexv-Y0](https://youtu.be/qyFeNexv-Y0) | ToyAutopsy | 238.607 | 2026-11-08 | 88.185 | 2,7 | The Deadliest Toys Ever Sold | still-life-palavra ("banned." + etiquetas "recalled", "lethal", "toxic?"): Aqua Dots, Lawn Darts, Buckyballs |
| [44OfAzugpJI](https://youtu.be/44OfAzugpJI) | Memory Trails | 202.766 | 2026-11-26 | 53.119 | 3,8 | "1980s Christmas Toys Every Kid Wanted But NEVER Got" | rosto-emocao + caixa (G.I. Joe) + "SANTA HAD FAVORITES" |
| [KRODSXlzJn8](https://youtu.be/KRODSXlzJn8) | Forgotten Banned America | 201.929 | 2026-10-30 | 4.380 | 46,1 | "25 Christmas Toys 80s Kids Begged For That You Can't Find Today" | objeto-simbolo (Teddy Ruxpin, Cabbage Patch, Power Glove sob a árvore) + faixa "LOST 1980s GIFTS" |
| [GyYCeVybpcg](https://youtu.be/GyYCeVybpcg) | Nostalgia Calling | 196.582 | 2026-11-12 | 4.275 | 46,0 | "25 Toys Every 1960s Kid Found in Their Stocking That Are Illegal Now!" | rosto-emocao + caixa de brinquedo + **carimbo "GONE FOREVER"** + "Banned" |
| [gv6AGsCF2lw](https://youtu.be/gv6AGsCF2lw) | Every Type Explainer | 159.843 | 2026-05-13 | 2.221 (n=3) | 72,0 | "Every Worst Banned Toy Explained in 7 Minutes" | grade-produtos (Lawn Darts, Austin Magic Pistol, Wego Kites…) |
| [c89j3LQeo70](https://youtu.be/c89j3LQeo70) | ToyAutopsy | 149.626 | 2026-11-30 | 88.185 | 1,7 | The Deadliest Toys of 2026 | still-life-palavra ("exploded.") |
| [VMgQYsvXktk](https://youtu.be/VMgQYsvXktk) | The Yesterday Vault | 128.466 | 2026-12-04 | 27.189 | 4,7 | "40 Dumbest Toys Americans Actually Wrapped for Christmas in the 1980s" | rosto + produto + faixa "40 DUMBEST CHRISTMAS TOYS" |
| [D-x7bNXYHJw](https://youtu.be/D-x7bNXYHJw) | Britain Retold | 126.109 | 2025-12-22 | 69.395 | 1,8 | "Dangerous 1970s Britain Christmas Toys Banned Today" | foto de época (menino com o presente) + "BANNED" |
| [RT-tgcpkGPk](https://youtu.be/RT-tgcpkGPk) | ToyAutopsy | 130.657 | 2026-11-13 | 88.185 | 1,5 | The Most Dangerous Fast Food Toys Ever Sold | still-life-palavra ("dangerous." + etiqueta "recalled toy") |
| [FEZNGINqmps](https://youtu.be/FEZNGINqmps) | MsMojo | 81.016 | 2025-11-28 | 22.462 | 3,6 | "10 Nostalgic Gifts That Caused Massive Black Friday Lines" | cena-acao (multidão real na loja) + Elmo |
| [HxZas-_pcho](https://youtu.be/HxZas-_pcho) | Food Mark | 81.556 | 2026-12-01 | 13.502 | 6,0 | The Most Controversial Christmas Treats Ever Sold | grade-produtos (2×2 com logos: Coca-Cola, Hershey's Kisses, Little Debbie, Starbucks) |
| [tZWyng1eWS0](https://youtu.be/tZWyng1eWS0) | FlurryMoon | 70.178 | 2026-01-17 | 40.073 | 1,8 | "100 Years of Toy Controversies" | documento-evidencia (recorte de jornal "TEDDY BEAR DOOMS RACE") + rosto |
| [MVaRbqJnKfk](https://youtu.be/MVaRbqJnKfk) | Eyewitness News ABC7NY | 36.590 | 2026-11-26 | 9.710 | 3,8 | "Cabbage Patch Kid riots, Elmo mania, Furby furor" | logotipo "VAULT" + bonecos |

O ToyAutopsy na **noite de Natal**: [8SVJrlJR4rU](https://youtu.be/8SVJrlJR4rU) "The Deadliest Christmas Gifts Ever Sold" (2026-11-09) teve **34.892 views, 0,4× a mediana**: thumb "fire hazard." com hoverboard de laço vermelho. **O formato vencedor do nicho fracassou com "Christmas" no título**. É evidência de que "Natal" sozinho não carrega a embalagem e de que o still life com laço de presente não basta.

## 2. Colisões de título (dez/2026: saturação de clones)

| título | canal | views | data |
|---|---|---|---|
| **"The Most Controversial Christmas Toys Ever Sold"** (idêntico ao nosso) | Recalled ([E2LgRXI7r5U](https://youtu.be/E2LgRXI7r5U)), 49 inscritos | 168 | 2026-12-03 |
| "The Most Dangerous Christmas Toys Ever Sold in America" | Heartfelt Justice ([jcJqTzeHh6M](https://youtu.be/jcJqTzeHh6M)) | 15 | 2026-12-01 |
| "The Deadliest Christmas Gifts Ever Sold" | ToyAutopsy ([8SVJrlJR4rU](https://youtu.be/8SVJrlJR4rU)) | 34.892 (0,4×) | 2026-11-09 |
| "The Most Dangerous Christmas Gifts Ever Sold" | Inspector Goldeye ([rd7wgvuk33w](https://youtu.be/rd7wgvuk33w)) | 3 | 2026-12-06 |
| "10 Most Dangerous Christmas Gifts in History" | Vito ([wDGLcsfB7No](https://youtu.be/wDGLcsfB7No)) | 8 | 2026-12-07 |
| "The Christmas Toys That Caused Actual Riots" | Flop Files ([D9sS9dbejEI](https://youtu.be/D9sS9dbejEI)) | 402 | 2026-11-21 |
| "The '80s Christmas Toys Parents Literally FOUGHT Over" | EVERY LAST BRAND ([RqvBNJBhiug](https://youtu.be/RqvBNJBhiug)) | 15 | 2026-11-27 |
| "9 Christmas Toys Parents Fought Over" | Cold Case brands ([u6VGgCooWQY](https://youtu.be/u6VGgCooWQY)) | 13 | 2026-12-04 |
| "40 Christmas Toys That Got Banned (Parents Had No Idea)" | The Invention Graveyard ([ZocABJA5-p4](https://youtu.be/ZocABJA5-p4)) | 482 | 2026-12-01 |
| "Every Banned Christmas Toy Explained in 13 Minutes" | Contraband Explained ([G9NDyFCFCYQ](https://youtu.be/G9NDyFCFCYQ)) | 1.127 | 2026-11-28 |
| "Christmas 1983 The Year Parents Fought Over a Doll" | SILICON ROW ([qKEE12NaiZs](https://youtu.be/qKEE12NaiZs)) | 272 | 2026-12-06 |
| "The Cabbage Patch Riots of 1983 The Christmas America Lost Its Mind" | Sunday Circular ([oKrdVgL0Fa8](https://youtu.be/oKrdVgL0Fa8)) | 136 | 2026-12-07 |
| "The Doll That Caused Christmas Riots — What Happened to Coleco?" | The Last Hobby Shop ([jx7Xjtopdaw](https://youtu.be/jx7Xjtopdaw)) | 82 | 2026-11-23 |
| "What Christmas Was Like in the 1980s (The Year Parents Rioted Over a Doll)" | The Forgotten Aisle ([4T1s9mXTW9Q](https://youtu.be/4T1s9mXTW9Q)) | 39 | 2026-11-28 |
| "25 Dangerous Christmas Gifts From the 70s & 80s You Can't Buy Anymore" | Pulled Off Air America ([7tkEs2IPnxU](https://youtu.be/7tkEs2IPnxU)) | 1.150 (0,4×) | 2026-11-08 |
| "Christmas Toys That Were Once Normal… But Would Be Banned Today" | Back to Yesterday ([hSrFv0qq3C4](https://youtu.be/hSrFv0qq3C4)) | 5.357 (1,0×) | 2026-10-28 |
| "The Most Controversial Christmas Treats Ever Sold" (clone do Food Mark) | Food Guide ([DV07HnKviZU](https://youtu.be/DV07HnKviZU)) | 13 | 2026-12-06 |
| "THE MOST CONTROVERSIAL CHRISTMAS CANDY EVER MADE" | Controversy Exposed ([5pVxX7D8fLc](https://youtu.be/5pVxX7D8fLc)) | 1.180 (0,6×) | 2026-11-30 |
| também: 30 Dangerous / 20 Dangerous / 35 DANGEROUS / 12 … ILLEGAL / 24 BANNED Christmas gifts… | Mohd Sofi Hussain, American Golden Rewind, Factstalgia, Wood-Paneled Years, KobyLarry, Good Old Days Rewind, Rewind with Gary, Bygone Britain, Britain Before | 0–1 mil | nov–dez/2026 |

Leitura: "Controversial/Dangerous Christmas Toys/Gifts Ever Sold" e "Christmas Toys Parents Fought Over / That Caused Riots" estão **saturados de canais de IA de dezembro com ~0 views**, e o título exato já existe (Recalled, 03/12). O único grande que tentou (ToyAutopsy) ficou em 0,4×. O "Most Controversial X Ever Sold/Made" segue forte quando o X é uma **categoria estreita** (candy, Barbie, Happy Meal, children's toys), não "Christmas".

## 3. O que as thumbs do tema Natal fazem (para evitar)

- **Cabbage Patch + Furby + Elmo em still life** com "riots." (Recalled; Flop Files com taco de beisebol). Os mesmos 3 bonecos em quase todos os clones; o ToyAutopsy já pôs um Cabbage Patch em chamas ("kerosene.").
- **Loja lotada de mães brigando pelo Cabbage Patch** (EVERY LAST BRAND "MOM FOUGHT FOR THIS"; Sunday Circular "1,000 PEOPLE 250 DOLLS"; Cold Case "SHOT IN LINE" com gráfico).
- **Grade com rótulos "NSA SPY?!", "RADIOACTIVE!", "ATE KIDS!", "DRUGGED KIDS", "1 DEAD"** (Contraband Explained), isto é, Furby, Gilbert, Snacktime, Aqua Dots, Lawn Darts, Sky Dancers e hoverboard. Os mesmos itens estão na grade do Finest Explainer (1,66 mi) e no still life do Heartfelt Justice ("DEADLY?" com Aqua Dots, Cabbage Patch, Easy-Bake e Sky Dancer).
- **Laço vermelho/papel de presente sobre produto perigoso** (ToyAutopsy "fire hazard.", 0,4×).
- **Árvore de Natal + criança anos 70/80 + faixa de texto no topo** ("LOST 1980s GIFTS", "40 DUMBEST CHRISTMAS TOYS", "PULLED 70s-80s GIFTS", "CHRISTMAS TOYS 1977"): é a assinatura dos canais de nostalgia.
- **Etiquetas de papel rasgado "dangerous?", "recalled?", "banned?"**: são marca do Steve/ToyAutopsy.

## 4. Referências medidas por padrão de thumb (todas acima da mediana do canal)

| padrão (nosso nome) | ref 1 | ref 2 | outras |
|---|---|---|---|
| **still-life-palavra** | 3Ika6QR1TPE Steve "poison.": 6,30 mi, 8,1× | PZxGZWeoNXE ToyAutopsy "burned.": 2,10 mi, 23,8× | ot51FtzLbK8 "killed." 617 mil, 7,0×; 30jxZ2CMUHc "banned." 3,09 mi, 4,0×; gMxF_r8i0Ig "kerosene." 322 mil, 3,6×. **Contra:** 8SVJrlJR4rU "fire hazard." (Natal) 0,4× |
| **grade-produtos** (rotulados) | vToFAj7hErM Controversy Explained (candy): 1,12 mi, 20,9× | KaSq_fak7i8 Controversy Explained (Barbie): 630 mil, 11,8× | IjC0Iq-6qeE Crunchy (toys) 691 mil, 9,0×; 3y3u3aIWy_4 806 mil, 10,5×; Q5lp2HzPb0s 758 mil, 9,9×; VPBpBG6ss84 Food Mark 345 mil, 25,6×; HxZas-_pcho Food Mark (Natal, 2×2) 82 mil, 6,0×; gv6AGsCF2lw 160 mil, 72×; z0_wrQ0_ZDA 1,66 mi, 2,2× |
| **prova-carimbo** / documento-evidencia | GyYCeVybpcg Nostalgia Calling, carimbo "GONE FOREVER" + "Banned" sobre a caixa: 197 mil, 46× | tZWyng1eWS0 FlurryMoon, recorte de jornal "TEDDY BEAR DOOMS RACE": 70 mil, 1,8× | b5-7OreGEbw Good Mythical, carimbo "BANNED": 1,84 mi, 1,4×; D-x7bNXYHJw Britain Retold "BANNED" sobre foto de época: 126 mil, 1,8×; etiquetas "recalled toy"/"recalled" do ToyAutopsy (RT-tgcpkGPk 1,5×, qyFeNexv-Y0 2,7×). **Evidência fraca:** nenhuma thumb do top usa foto real de aviso de recall da CPSC ou página do Federal Register com carimbo. O padrão C é aposta (Hipótese), com sustentação indireta |
| **cena-acao** (multidão na loja / caos de compras) | 0Q5aXI4LEzE ConspiraTea, adultos se atropelando por NeeDoh, "OVER A TOY?!": 317 mil, 5,6× | FEZNGINqmps MsMojo, multidão real de Black Friday + Elmo: 81 mil, 3,6× | e5VwDApwKhQ loja lotada em 1977: 641 mil, 370× (mediana de canal novo, n=14, inflada); Fzc4TibQkuA Kmart 1985: 493 mil, 71× (corredor, sem tumulto). Fora da janela: Papa Meat "The Cabbage Patch Kid Riots" ([mz154_50L6U](https://youtu.be/mz154_50L6U)) 2,08 mi (2023). **Contra:** clones de dez/2026 com a mesma cena (EVERY LAST BRAND 15 v, Sunday Circular 136 v) |

## 5. Referências medidas por padrão de título

| padrão | refs (views, ×med) |
|---|---|
| **"The Most Controversial X Ever Sold/Made"** | vToFAj7hErM "…Candy Ever Made!" 1,12 mi, 20,9×; KaSq_fak7i8 "…Barbie Dolls Ever Made!" 630 mil, 11,8×; IjC0Iq-6qeE "…Children's Toys Ever Made" 691 mil, 9,0×; oJJLYTuDvhA "…McDonald's Happy Meal Toys Ever Sold" 537 mil, 7,0×; HxZas-_pcho "…Christmas Treats Ever Sold" 82 mil, 6,0×; ZstCK8QGPcw "…Cartoon Characters Ever Made!" 206 mil, 3,9×; 2P87ieWQpRU "…Happy Meal Toys Ever Sold" 1,03 mi, 1,3×. Variante "Deadliest": PZxGZWeoNXE 23,8×, 3Ika6QR1TPE 8,1×, ot51FtzLbK8 7,0×. **Contra:** 8SVJrlJR4rU "Deadliest Christmas Gifts" 0,4×; título exato já usado (E2LgRXI7r5U, 168 v) |
| **"N X That …" (com número)** | GyYCeVybpcg "25 Toys Every 1960s Kid Found in Their Stocking That Are Illegal Now!" 197 mil, 46×; KRODSXlzJn8 "25 Christmas Toys 80s Kids Begged For That You Can't Find Today" 202 mil, 46×; e5VwDApwKhQ "15 Christmas Toys Every American Kid Wanted in the 1970s" 641 mil, 370× (inflado); VMgQYsvXktk "40 Dumbest Toys Americans Actually Wrapped for Christmas in the 1980s" 128 mil, 4,7×; lNcHU4PhoVA "36 Dumbest Christmas Gifts…" 89 mil, 3,3×; FEZNGINqmps "10 Nostalgic Gifts That Caused Massive Black Friday Lines" 81 mil, 3,6×. Sem número, mas no molde: VPBpBG6ss84 "Every Childhood Snack That Was Actually Dangerous" 25,6× |
| **"X Parents Fought Over / Toys That Caused Riots"** (ou similar) | FEZNGINqmps "…Gifts That Caused Massive Black Friday Lines" 3,6×; MVaRbqJnKfk "Cabbage Patch Kid riots, Elmo mania, Furby furor" 37 mil, 3,8× (canal de notícia pequeno); 0Q5aXI4LEzE "The NeeDoh Craze Is Getting Out of Control" 317 mil, 5,6×; adjacente: 44OfAzugpJI "1980s Christmas Toys Every Kid Wanted But NEVER Got" 203 mil, 3,8×. Fora da janela: Papa Meat "The Cabbage Patch Kid Riots" 2,08 mi (2023). **Contra (dez/2026):** "The Christmas Toys That Caused Actual Riots" 402 v; "'80s Christmas Toys Parents Literally FOUGHT Over" 15 v; "9 Christmas Toys Parents Fought Over" 13 v |
| **"Christmas Toys That Were Banned/Recalled"** | GyYCeVybpcg "…That Are Illegal Now!" 46×; gv6AGsCF2lw "Every Worst Banned Toy Explained in 7 Minutes" 72×; ec_Gc2uigZo "The Most Dangerous Products Companies Had to Recall" 265 mil, 3,4×; z0_wrQ0_ZDA "Kids Toy BANNED For Obvious Reasons" 2,2×; D-x7bNXYHJw "Dangerous 1970s Britain Christmas Toys Banned Today" 1,8×; b5-7OreGEbw "Why Were These Toys Banned?" 1,4×. **Contra:** G9NDyFCFCYQ "Every Banned Christmas Toy Explained" 1,1 mil (1,3× de canal minúsculo); 7tkEs2IPnxU "25 Dangerous Christmas Gifts … You Can't Buy Anymore" 0,4×; ZocABJA5-p4 "40 Christmas Toys That Got Banned" 482 v |

## 6. Nossos vídeos no mosaico (come-again)

`5VbgQq8fhyI` ("too late." com etiquetas "WARNING 1994", "BANNED 1988", "SEIZED 1985") e `vErS2TingNE` ("lead." pote de balas + "1906"): ambos still-life-palavra com etiqueta de ano, fundo colorido. Se o 003 também usar ano ou carimbo em etiqueta, fica coerente com a série e se diferencia das etiquetas de papel rasgado do ToyAutopsy.

## Resumo para a embalagem

1. Evitar o título "Most Controversial Christmas Toys Ever Sold" como está: já existe idêntico (03/12) e há 15+ clones de "Christmas toys dangerous/banned/fought over" com ~0 views. O ToyAutopsy, com o mesmo formato, ficou em 0,4×.
2. O formato forte é "The Most Controversial/Deadliest **[categoria estreita]** Ever Sold/Made". "Christmas" funciona melhor como recorte de tempo, não como categoria (ex.: um Natal específico, um ano, uma loja), ou o título vira clone.
3. Na thumb, fugir do trio Cabbage Patch + Furby + Elmo e da grade Furby/Gilbert/Snacktime/Aqua Dots, porque é exatamente o que os clones de dezembro mostram.
