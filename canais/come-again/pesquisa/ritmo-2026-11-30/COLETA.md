# COLETA · ritmo, estrutura de roteiro e retenção vs. canais modelados (30/11/2026)

Só dados medidos, sem recomendação (a análise é do job `come-again-ritmo-analise`). Coleta feita em 30/11/2026 por yt-dlp via WARP, ffmpeg local e API do próprio canal. Custo pago: US$ 0.
Certeza: **[M]** = medido por script/arquivo meu; **[O]** = observado (olhei frames/texto); **[E]** = estimativa/inferência.

## 0. Amostra e limites (leia antes das tabelas)
- 8 vídeos dos modelos + o nosso 001. **Steve Talks Food (S1–S6)**: os 4 de mais views de "produtos perigosos" (Candy 6,1 mi, Snacks 2,9 mi, Fast Food 1,4 mi, Cereals 637 mil) + os 2 mais recentes (Happy Meal, 27/11; Thanksgiving, 20/11; este último é comida caseira, não produto, e foi o de menor desempenho). **ToyAutopsy (T1–T2)**: o hit (Squishy, 1,4 mi em 4 dias) e o de brinquedos 90s (338 mil). Crunchy History não entrou: o RELATORIO.md o cita como originador, mas a fórmula/ritmo medido aqui é só dos dois que o Rodrigo citou.
- **Contagem de trocas de plano** = ffmpeg `scene > 0.3` em 360p, **só cortes duros**. Não conta animação dentro do plano (zoom, carimbo entrando, barra crescendo, overlay), que o Steve usa muito (O). Por isso o número do Steve (~10–13/min) **subestima o movimento percebido**; compare só como "cortes duros". No 001 o storyboard planeja **23,1 planos/min** (367 planos) e o ffmpeg mediu 18,5 cortes/min (**[M]**).
- **WPM** = palavras da legenda automática en (modelos) ÷ duração; no 001, palavras do `legendas.srt` ÷ 954,8 s. A legenda automática pode errar nomes, mas o total de palavras é confiável (**[M]**, ±3%).
- **Heatmap "most replayed"**: o YouTube só devolveu para 5 de 8 (S1, S2, S3, S4, S6). T1, T2 e S5 voltaram `heatmap: null` mesmo após 2 tentativas (vídeo novo demais ou poucas views por segmento). O heatmap é **relativo ao próprio vídeo** (1,0 = trecho mais re-assistido), não é retenção absoluta.
- **Retenção real do 001: sem dados.** `report.py come-again --retencao 5VbgQq8fhyI` → "Sem dados de retenção ainda"; consulta direta à Analytics API (por vídeo, por dia, por fonte de tráfego) devolve vazio para o 001 (publicado 29/11; atraso de 1–3 dias). Tem 229 views na Data API (tempo real), 0 likes, 2 comentários. CTR: não há na API.
- Os 5 vídeos anteriores do mesmo canal (formato antigo "Clearance Required", outros temas, tinham 16–122 views) dão uma referência fraca da **duração média do canal**: ver §6.

## 1. Tabela comparativa (medido)
| vídeo | views (30/11) | pub. | dur | palavras | WPM | cortes duros/min | cortes 0–30 s / 30–60 s | 1º item (s) | nº itens | s/item (mediana · mín–máx)¹ | CTA final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [S1 Candy](https://youtu.be/3Ika6QR1TPE) | 6.079.061 | 31/10 | 14:12 | 2.542 | 179 | 11.1 | 14 / 10 | 10 | 9 | 92 · 85–112 | 14:09 |
| [S2 Snacks](https://youtu.be/30jxZ2CMUHc) | 2.921.488 | 28/10 | 19:21 | 3.250 | 168 | 10.0 | 9 / 6 | 12 | 12 | 98 · 57–117 | 19:16 |
| [S3 Fast Food](https://youtu.be/GgmUXIcYshE) | 1.416.692 | 21/10 | 17:01 | 2.886 | 170 | 10.6 | 18 / 6 | 12 | 12 | 89 · 44–110 | 16:57 |
| [S4 Cereals](https://youtu.be/GI_cNBkEc-E) | 637.101 | 18/11 | 15:48 | 2.660 | 168 | 12.2 | 14 / 13 | 13 | 10 | 89 · 66–105 | 15:44 |
| [S5 Happy Meal](https://youtu.be/2P87ieWQpRU) | 513.900 | 27/11 | 17:05 | 2.917 | 171 | 13.1 | 19 / 13 | 13 | 10 | 108 · 73–126 | 17:01 |
| [S6 Thanksgiving](https://youtu.be/Wjq6nIOg0w4) | 148.803 | 20/11 | 15:33 | 2.718 | 175 | 13.6 | 12 / 11 | 12 | 8 | 114 · 95–129 | 15:27 |
| [T1 Squishy&Fidget](https://youtu.be/PZxGZWeoNXE) | 1.399.337 | 26/11 | 16:46 | 3.031 | 181 | 24.4 | 12 / 12 | 14 | 11 | 80 · 65–142 | 16:45 |
| [T2 90s Toys](https://youtu.be/ot51FtzLbK8) | 338.456 | 27/11 | 17:08 | 3.091 | 180 | 22.4 | 18 / 11 | 13 | 11 | 90 · 63–106 | 16:58 |
| [**001 nosso**](https://youtu.be/5VbgQq8fhyI) | 229 | 29/11 | 15:54 | 2.431 | 153 | 18.5 | 15 / 8 | 13 | 8 | 114 · 101–129 | nenhum falado; "Next up… we open another aisle." |

¹ Sem o último item (que inclui a lição final + CTA, 86–167 s). Itens do Steve vêm dos capítulos do próprio criador (descrição); T1 vem dos capítulos auto-gerados do YouTube (11 capítulos, o 1º é o item "mercury maze" que começa a 0:00 e só "paga" o 1º item em ~0:14: o capítulo mistura hook + item 1); T2 não tem capítulos: reconstruí pelas frases "Number N is…" (**[M]** com 1 item inferido). 001: `capitulos.json`.

Medianas por canal (**[M]**): **Steve** WPM 168–179 (mediana ~170), cortes duros 10–13,6/min, itens 8–12 de ~90–120 s. **ToyAutopsy** WPM ~180, cortes duros 22–24/min, itens de ~60–90 s numerados em contagem regressiva. **Nosso 001** WPM 153, cortes duros 18,5/min, 8 itens de ~100–144 s.

### 1.1 Onde a promessa é paga (título "The Deadliest/Most Dangerous X Ever Sold")
Todos os 8 modelos e o 001 usam o mesmo esquema: o hook nomeia 2–3 extremos ("From A… to B… these are the … ever sold") e **o 1º item começa no "But first, we're starting with…" entre 9,5 s e 14 s** (S1 9,5 · S2 10,8 · S3 12,5 · S4 10,4 · S5 11,6 · S6 10,4 · T1 14,0 · T2 13,2 · 001 12,9 **[M]**). A primeira consequência dura (queimadura, ferimento, morte, processo) vem dentro do item 1, no **mesmo** minuto inicial em todos. Nos modelos, o item 1 é uma **anedota narrada com personagem e cidade/ano** (S1: "In 2003, a 9-year-old girl named Takwanda Diggs in Starke, Florida…"; S6: "Ryan Cushing… Victoria Ruvolo"); no 001, o item 1 abre por categoria ("Number one. The realistic toy gun. If you were a kid in the eighties, you probably had one.") e traz o 1º número em 0:34,7 (1.902 prisões em NYC 1982–86), as 20 mortes em ~0:50, a lei de 5/11/1988 em 1:10, o plugue laranja em 1:32 e o fecho "So that little orange tip you've seen your whole life?" em 2:02 (**[M]**, `legendas.srt`). O item 1 do 001 dura 123 s; no Steve o item 1 dura 73–95 s (Candy 87, Happy Meal 73, Thanksgiving 95).

Thumb × título (**[O]**, `dados/thumbs/mosaico-ordem.jpg`): modelos = **1 palavra + ponto** ("poison.", "banned.", "radioactive.", "not for kids.", "deep fried.", "burned.", "killed.") com 3 produtos reais (logos visíveis) sobre fundo escuro; a palavra promete o dano e o vídeo o entrega no 1º item. 001: "too late." + balão, dardo, clacker genéricos + 3 etiquetas com ano (WARNING 1994, BANNED 1988, SEIZED 1985): a promessa "regra que veio tarde" é paga com a lei de 1988 em 1:10 e a ponta laranja em 1:32–2:02; o documento real (Federal Register) aparece na folha de contato em ~1:30.

## 2. Hooks literais (primeiros ~60 s; legenda automática, pontuação do YouTube)

**S1 Candy** (14:12):
> From fake sour patch kids that got toddlers high to a candy that burned a hole through a young boy's tongue, this is the deadliest candy ever sold. But first, we're starting with the Wonka Everlasting Gobstopper because this is a real-life candy inspired by Willy Wonka and the Chocolate Factory. And while it doesn't actually last forever, it does something much worse. These jawbreakers are made by coating a tiny core with layer after layer of liquid sugar inside giant heated spinning pans. And it's those very layers that make the candy so dangerous. Because in 2003, a 9-year-old girl named Takwanda Diggs in Stark, Florida, bit into a Gobstopper that allegedly exploded in her mouth and burned her face. And according to reports, the candy had been refrigerated, then left out in the sun, and then put back in the fridge before she ate it. Sounds fake, right? Candy doesn't just explode. Well, a year later, MythBusters tested it. They microwaved the jawbreaker, crushed it in a fake

**S2 Snacks** (19:21):
> From a peanut butter cracker that sent a CEO to prison [music] to a bag of Frito-Lay chips that caused explosive diarrhea, these are the most dangerous snacks ever sold. But first, we're starting with the Paqui One Chip Challenge because this isn't your average bag of chips. It's a single tortilla chip packaged inside a coffin-shaped box with a red skull on it. And there's a reason for that. It's made with two of the hottest peppers on Earth, the Carolina Reaper and the Naga Viper. And to put that in perspective, a jalapeno tops out at around 8,000 Scoville units, but the Carolina Reaper is over 2 million. And the challenge was simple. Eat the entire chip, go as long as you can without eating or drinking anything, and then post your reaction online. It was the perfect recipe for a viral challenge with thousands of people posting themselves doing the One Chip Challenge on TikTok until things took a deadly turn. Because in California, three high schoolers were hospitalized from the One Chip Challenge.

**S3 Fast Food** (17:01):
> From a burger so dangerous people drop-dead mid-meal, a restaurant outbreak so deadly it forced the entire chain to go bankrupt. These are the deadliest fast food items ever sold. But first, we're starting with lemonade cuz in 2022, Panera rolled out something called charged lemonade and put it right in the self-serve station right next to the regular lemonade and iced tea. The only difference is that the charged lemonade had 390 mg of caffeine in it. And for reference, the FDA says 400 mg is the daily limit for a healthy adult. In other words, it had more caffeine than four cans of Red Bull. And on top of the caffeine, it also contained guarana, which is a second stimulant. And because employees mixed it by hand, the actual amount varied from cup to cup. So, this charged lemonade drink was basically dynamite waiting to explode. And in 2022, it finally did. Because Sarah Katz, a 21-year-old

**S4 Cereals** (15:48):
> From school boys who were fed radioactive oatmeal to a Captain Crunch toy that destroyed a kid's eyeball. These are the most dangerous breakfast cereals ever sold. But first we're starting with the monster cereals cuz back in the 1970s General Mills launched Count Chocula, Boo Berry, and Franken Berry. And to make Franken Berry bright pink they had to use red food dye, which turned out to be a disgusting problem cuz the dye didn't break down in your stomach. It passed straight through your body and came out the same color it went in. And that's exactly what happened to a 12-year-old boy in Maryland. For two days he'd been passing red stool and his mom was terrified that he was bleeding internally. So he was admitted to the hospital for four days until doctors finally asked, what have you been eating, son? And the answer was Franken Berry. So to test it they fed him four bowls of it and sure enough his stool came out bright pink again. Doctors said it looked like strawberry ice cream. Then his mom found

**S5 Happy Meal** (17:05):
> From a Hello Kitty doll that started a riot in Singapore to a Happy Meal toy that burned a child's wrist in eight minutes. These are the most controversial Happy Meal toys ever sold. But first, we're starting with the Minions caveman toy cuz in the summer of 2015, McDonald's handed out these little guys to promote the new Minions movie. And the idea was simple. You tap it on the table and it responds with one of three phrases. Pretty harmless, right? Well, that was until parents started listening to what the Minions were actually saying because some claimed they could hear the toys saying what the F and I'll be damned. And before long, videos of the foul-mouthed Minions started going viral. So how did McDonald's respond to this? Well, they claimed the toy only said three things, para la buke, hahaha, and ee ee. And any resemblance to English was purely coincidental

**S6 Thanksgiving** (15:33):
> From a turkey fire that burned down three homes to an undercooked meal that left four children with kidney damage. These are the deadliest Thanksgiving meals ever made. But first, we're starting with a frozen turkey through the windshield cuz every Thanksgiving, millions of Americans lug a turkey home from the grocery store. It's basically a bowling ball with wings, right? Well, in November 2004 on Long Island, six teenagers bought a 20-lb frozen turkey with a stolen credit card. And while driving down the highway, 18-year-old Ryan Cushing threw it at the back window just for a thrill. And the turkey flew straight into an oncoming car, smashed through the windshield, and hit a woman square in the face. But this wasn't a joke. The impact was so violent, it broke every single bone in her face. As a result, the woman, Victoria Ruvolo, spent a month in a medically induced coma. And when she finally woke up, she had no memory of what happened. Doctors had to rebuild her face in a 10-hour

**T1 Squishy&Fidget** (16:46):
> From a fidget toy that blew up in people's faces to a squishy ball that wrapped around hundreds of kids' necks, to the squeeze cube that's putting children in burn centers right now, these are the deadliest squishy and fidget toys ever sold. But first, we're starting with a toy that was full of mercury. Because if you were a kid in the 1970s, this is what you got to fidget with. It's a flat plastic case with a maze inside of it, and you tilt it around and try to get the little silver blob to the middle. And that blob is real [music] mercury. It's liquid metal, and it breaks apart into tiny balls and then comes back together. So, honestly, it's kind of incredible. There's one in a museum in London right now, and they say the dad who owned it could solve it, but the mom never could. The whole plan was just don't drop it. Because if the case cracked, the mercury got out, and now you've got mercury in your carpet. Nobody's on record getting hurt by one, so it's at the bottom of the list. But in 2009, a collector got one on eBay for 20 bucks, and [music] he called

**T2 90s Toys** (17:08):
> From a cartoon that put hundreds of kids in ambulances in one night to a Beanie Baby deal that ended in a murder, to a water gun a mayor tried to pull off the shelves. These are the deadliest '90s toys ever sold. But first, we're starting with a toy the government was scared of. Because in December of 1998, the hottest toy in America was a $30 robot owl with giant eyes that wouldn't stop talking. And the National Security Agency, the people who spy on everybody else, sent out something called a Furby alert. They banned it from the building. And the rule they put out actually says that photo, video, and audio recording equipment is prohibited. And this includes toys such as Furbies. [music] They thought it could sit on somebody's desk, hear something classified, and then repeat it. And there was one problem, which is that people at the NSA had already bought them. A former lawyer for the agency said getting the Furbies out was going to be almost harder than getting them in. It couldn't record anything. It never could.

****001 nosso**** (15:54):
> From a toy gun law inside an energy bill, to a machine legally labeled "not a toy"… these are the most dangerous eighties toys ever sold. Each one left a rule behind. But first… Number one. The realistic toy gun. If you were a kid in the eighties, you probably had one. Dark plastic, the weight and outline of the real thing. From across a parking lot, nobody could tell the difference. And that was the danger. Not the toy itself. The one second someone had to decide whether it was real. Between 1982 and 1986, New York City alone recorded one thousand, nine hundred and two felony arrests involving a toy or imitation gun. That's from a police inspector's testimony to the state senate. A federal review of news reports from late 1985 to late 1988 found forty-one toy gun incidents, and twenty deaths. The report itself warned that a


Padrão do hook (**[M]** nos 8 modelos): frase única de ~25–35 palavras no formato "From X to Y [to Z], this is the … ever sold." (T1 e T2 usam 3 extremos; S1–S6 usam 2) → "But first, we're starting with [objeto]" (9,5–14 s) → anedota com personagem. No 001: 2 extremos (da lei dentro de uma conta de energia ao aparelho legalmente "not a toy") + "Each one left a rule behind. But first…" → item 1 aos 12,9 s.

## 3. Esqueleto de cada vídeo (minutagem; `dados/*.analise.json` tem abre/fecha de cada item)

### S1 Candy · The Deadliest Candy Ever Sold · 14:12
| ini | item | dur | WPM | cortes/min |
|---|---|---|---|---|
| 0:00 | Intro | 10 s | 180 | 36.0 |
| 0:10 | Wonka Everlasting Gobstopper | 87 s | 177 | 19.3 |
| 1:37 | Black Licorice | 103 s | 185 | 12.2 |
| 3:20 | Warheads Extreme Sour Candy | 88 s | 179 | 10.9 |
| 4:48 | Stoney Patch | 112 s | 174 | 8.0 |
| 6:40 | Bradford Peppermint Humbugs | 97 s | 184 | 9.3 |
| 8:17 | Cocco Rolling Candy | 85 s | 174 | 12.0 |
| 9:42 | White Rabbit Creamy Candy | 88 s | 183 | 9.5 |
| 11:10 | Lucas Limón & Mexican Chili Candy | 96 s | 172 | 8.8 |
| 12:46 | Konjac Mini Fruit Jelly Cups | 86 s | 184 | 7.7 |

### S2 Snacks · The Deadliest Snacks Ever Sold · 19:21
| ini | item | dur | WPM | cortes/min |
|---|---|---|---|---|
| 0:00 | Intro | 12 s | 175 | 10.0 |
| 0:12 | Paqui One Chip Challenge | 117 s | 168 | 12.8 |
| 2:09 | Peanut Corporation of America | 99 s | 158 | 9.7 |
| 3:48 | Diamond Shruumz Chocolate Bars | 88 s | 158 | 10.2 |
| 5:16 | Pixy Stix & the Candy Man Murder | 112 s | 178 | 8.6 |
| 7:08 | Kinder Surprise | 112 s | 160 | 10.7 |
| 9:00 | Konjac Mini Fruit Jelly Cups | 90 s | 171 | 7.3 |
| 10:30 | Wanabana Apple Cinnamon Fruit Puree | 98 s | 181 | 8.0 |
| 12:08 | Frito-Lay WOW Chips | 105 s | 157 | 10.3 |
| 13:53 | Kellogg's Honey Smacks | 87 s | 166 | 12.4 |
| 15:20 | Hot Pockets | 86 s | 156 | 9.1 |
| 16:46 | Toxic Waste Nuclear Sludge | 57 s | 179 | 9.5 |
| 17:43 | Cadbury Dairy Milk | 98 s | 185 | 10.4 |

### S3 Fast Food · The Deadliest Fast Food Items Ever Sold · 17:01
| ini | item | dur | WPM | cortes/min |
|---|---|---|---|---|
| 0:00 | Intro | 12 s | 150 | 45.0 |
| 0:12 | Panera Charged Lemonade | 96 s | 169 | 16.2 |
| 1:48 | Jack in the Box Burgers | 110 s | 178 | 10.4 |
| 3:38 | Hardee's Monster Thickburger | 89 s | 167 | 9.4 |
| 5:07 | Heart Attack Grill | 107 s | 172 | 10.1 |
| 6:54 | McDonald's Coffee | 108 s | 173 | 7.8 |
| 8:42 | Chi-Chi's Green Onions | 92 s | 170 | 11.1 |
| 10:14 | Taco Bell | 44 s | 169 | 8.2 |
| 10:58 | McDonald's Super Size Fries | 88 s | 168 | 8.2 |
| 12:26 | McDonald's Quarter Pounder | 63 s | 157 | 9.5 |
| 13:29 | Starbucks Venti Medicine Ball | 69 s | 174 | 10.4 |
| 14:38 | Tropical Smoothie Café Strawberry Smoothies | 82 s | 167 | 8.8 |
| 16:00 | Chipotle | 61 s | 168 | 11.8 |

### S4 Cereals · The Most Dangerous Breakfast Cereals Ever Sold · 15:48
| ini | item | dur | WPM | cortes/min |
|---|---|---|---|---|
| 0:00 | Intro | 13 s | 148 | 32.3 |
| 0:13 | The Monster Cereals | 105 s | 182 | 18.9 |
| 1:58 | Cinnamon Toast Crunch | 78 s | 183 | 12.3 |
| 3:16 | Cap'n Crunch | 80 s | 163 | 15.0 |
| 4:36 | Froot Loops | 88 s | 164 | 14.3 |
| 6:04 | Corn Pops | 66 s | 173 | 10.9 |
| 7:10 | Cheerios | 105 s | 167 | 10.3 |
| 8:55 | Quaker Oats | 105 s | 163 | 11.4 |
| 10:40 | Honey Smacks | 102 s | 166 | 8.2 |
| 12:22 | Post Grape-Nuts | 89 s | 160 | 10.1 |
| 13:51 | Malt-O-Meal | 117 s | 168 | 8.2 |

### S5 Happy Meal · The Most Controversial Happy Meal Toys Ever Sold · 17:05
| ini | item | dur | WPM | cortes/min |
|---|---|---|---|---|
| 0:00 | Intro | 13 s | 166 | 32.3 |
| 0:13 | 1) The Minions "Caveman" toy | 73 s | 159 | 25.5 |
| 1:26 | 2) The Step-iT activity band | 87 s | 174 | 14.5 |
| 2:53 | 3) Pokémon Happy Sets in Japan | 109 s | 165 | 16.0 |
| 4:42 | 4) Teenie Beanie Babies | 83 s | 181 | 15.2 |
| 6:05 | 5) Batman Returns | 126 s | 167 | 13.3 |
| 8:11 | 6) Hello Kitty dolls in Singapore | 90 s | 173 | 11.3 |
| 9:41 | 7) Snoopy figures in Hong Kong | 116 s | 171 | 9.3 |
| 11:37 | 8) San Francisco's Happy Meal toy ban | 108 s | 170 | 10.6 |
| 13:25 | 9) The plastic toy petition | 110 s | 179 | 9.3 |
| 15:15 | 10) Playmobil and the choking recalls | 110 s | 170 | 8.2 |

### S6 Thanksgiving · The Deadliest Thanksgiving Food Ever Made · 15:33
| ini | item | dur | WPM | cortes/min |
|---|---|---|---|---|
| 0:00 | Intro | 12 s | 170 | 40.0 |
| 0:12 | Turkey through a windshield | 95 s | 179 | 17.1 |
| 1:47 | The Turkey Fryer | 129 s | 172 | 17.7 |
| 3:56 | Antioch Church Dinner | 119 s | 174 | 13.6 |
| 5:55 | Poisoned Wine | 122 s | 168 | 9.3 |
| 7:57 | Half-Frozen Turkey | 114 s | 177 | 12.6 |
| 9:51 | Bad Gravy | 101 s | 170 | 11.9 |
| 11:32 | Pilgrim Butter | 100 s | 178 | 12.0 |
| 13:12 | Butterball Turkey Talk-line | 141 s | 182 | 11.9 |

### T1 Squishy&Fidget · The Deadliest Squishy and Fidget Toys Ever Sold · 16:46
| ini | item | dur | WPM | cortes/min |
|---|---|---|---|---|
| 0:00 | The mercury maze | 65 s | 196 | 23.1 |
| 1:05 | Fidget spinner lead | 72 s | 178 | 27.5 |
| 2:17 | Slime health risks | 67 s | 183 | 26.0 |
| 3:24 | Toxic balloon goo | 67 s | 170 | 23.3 |
| 4:31 | Hazardous foam squishies | 78 s | 192 | 27.7 |
| 5:49 | Exploding fidget spinners | 82 s | 181 | 26.3 |
| 7:11 | The mystery of Flubber | 81 s | 184 | 23.7 |
| 8:32 | Asbestos in craft sand | 92 s | 174 | 25.4 |
| 10:04 | Yo-yo water ball danger | 93 s | 178 | 19.4 |
| 11:37 | The fatal clacker balls | 142 s | 166 | 24.5 |
| 13:59 | Microwaved gel cubes | 167 s | 190 | 23.4 |

### T2 90s Toys · The Deadliest 90s Toys Ever Sold · 17:08
| ini | item | dur | WPM | cortes/min |
|---|---|---|---|---|
| 0:00 | Intro | 13 s | 191 | 40.9 |
| 0:13 | Furby (abre após "But first") | 92 s | 165 | 25.5 |
| 1:45 | #10 Mario Party | 78 s | 190 | 26.9 |
| 3:03 | #9 Slap bracelet | 68 s | 197 | 27.4 |
| 4:11 | #8 Tamagotchi | 63 s | 184 | 19.0 |
| 5:14 | #7 Roller blades | 74 s | 167 | 19.5 |
| 6:28 | #6 Dive sticks | 88 s | 178 | 19.1 |
| 7:56 | #5 | 99 s | 165 | 21.2 |
| 9:35 | #4 chair | 98 s | 181 | 15.3 |
| 11:13 | #3 Pokémon | 99 s | 165 | 22.4 |
| 12:52 | #2 Toy gun | 106 s | 185 | 22.1 |
| 14:38 | #1 Lonnie Johnson | 150 s | 200 | 24.4 |

### **001 nosso** · The Most Dangerous 80s Toys Ever Sold · 15:54
| ini | item | dur | WPM | cortes/min |
|---|---|---|---|---|
| 0:00 | Intro | 13 s | 158 | 32.6 |
| 0:12 | No. 1 REALISTIC TOY GUNS | 123 s | 154 | 19.6 |
| 2:15 | No. 2 ROBOT LION TOYS | 108 s | 163 | 18.4 |
| 4:03 | No. 3 BACKYARD TRAMPOLINES | 120 s | 144 | 16.0 |
| 6:03 | No. 4 TOY CHESTS | 101 s | 162 | 19.5 |
| 7:44 | No. 5 LAWN DARTS | 103 s | 155 | 18.6 |
| 9:28 | No. 6 BALLOONS & MARBLES | 129 s | 153 | 19.1 |
| 11:36 | No. 7 THREE-WHEELERS | 114 s | 147 | 14.7 |
| 13:31 | No. 8 CLACKERS | 144 s | 148 | 20.0 |

## 4. Heatmap "most replayed" (só S1, S2, S3, S4, S6; T1, T2, S5 = `null`; arquivos em `dados/<id>.heatmap.json`, 100 segmentos)
Picos = segmentos ≥ 0,8 e máximo local; vales = ≤ 0,2 e mínimo local. Escala relativa (1,0 = trecho mais re-assistido do próprio vídeo).
| vídeo | média | 1º 10% do vídeo | meio (1/3–2/3) | último 10% | picos (mm:ss · valor) | vales (mm:ss · valor) |
|---|---|---|---|---|---|---|
| S1 Candy | 0.21 | 0.31 | 0.24 | 0.09 | 6:32 · 1.0 | 1:16 · 0.2, 2:59 · 0.08, 3:50 · 0.14, 6:06 · 0.11, 7:57 · 0.1, 9:05 · 0.09, 10:39 · 0.16, 12:13 · 0.06, 14:04 · 0.0 |
| S2 Snacks | 0.36 | 0.40 | 0.35 | 0.11 | 5:01 · 0.84, 8:54 · 1.0, 16:03 · 0.81 | 8:30 · 0.14, 10:03 · 0.18, 16:26 · 0.19, 19:09 · 0.0 |
| S3 Fast Food | 0.31 | 0.40 | 0.29 | 0.08 | 5:16 · 0.86, 8:40 · 1.0 | 3:13 · 0.19, 7:59 · 0.07, 9:41 · 0.16, 10:43 · 0.18, 11:44 · 0.13, 12:55 · 0.11, 14:17 · 0.15, 15:39 · 0.02, 16:50 · 0.0 |
| S4 Cereals | 0.32 | 0.46 | 0.35 | 0.06 | 0:00 · 0.98, 3:09 · 0.83, 7:06 · 1.0, 8:50 · 0.96 | 10:16 · 0.14, 11:41 · 0.14, 13:25 · 0.09, 14:41 · 0.04, 15:38 · 0.0 |
| S6 Thanksgiving | 0.35 | 0.64 | 0.34 | 0.11 | 0:00 · 1.0, 3:53 · 0.85, 7:55 · 0.88, 11:30 · 0.91 | 3:25 · 0.2, 5:26 · 0.15, 7:27 · 0.13, 9:19 · 0.1, 11:02 · 0.17, 12:45 · 0.16, 15:23 · 0.0 |

Observado (**[M]**): nos 5 vídeos com heatmap o último 10% fica em 0,06–0,11 (o CTA final cai nesse trecho) e o 1º 10% em 0,31–0,64 (Thanksgiving, 0,64, o mais alto: o hook é a anedota do peru no para-brisa). Os picos dos vídeos de maior view (S1 6:32, S2 8:54, S3 8:40) caem em **itens do meio**, não no início.  S6 tem o pico máximo em 0:00 (hook/anedota do peru). Não classifiquei o conteúdo dos demais picos.

## 5. Ritmo detalhado (cortes duros por minuto; WPM por trecho de 30 s)
| vídeo | cortes por minuto (min 0,1,2…) | WPM por 30 s (mín–máx) |
|---|---|---|
| S1 Candy | 24, 18, 10, 10, 12, 9, 6, 10, 13, 11, 8, 8, 11, 6 | 154–202 (desvio 13) |
| S2 Snacks | 15, 9, 10, 11, 10, 9, 8, 11, 11, 7, 9, 7, 11, 11, 11, 12, 7, 12, 10 | 140–188 (desvio 12) |
| S3 Fast Food | 24, 15, 7, 13, 9, 10, 9, 11, 6, 11, 9, 6, 11, 10, 12, 6, 12 | 142–190 (desvio 11) |
| S4 Cereals | 27, 15, 12, 14, 13, 15, 12, 9, 12, 13, 10, 7, 10, 9, 9 | 148–190 (desvio 10) |
| S5 Happy Meal | 32, 17, 15, 19, 12, 13, 20, 7, 13, 11, 7, 11, 9, 11, 9, 10, 7 | 122–186 (desvio 12) |
| S6 Thanksgiving | 23, 18, 20, 13, 14, 13, 11, 8, 12, 14, 12, 12, 11, 12, 13 | 148–204 (desvio 12) |
| T1 Squishy&Fidget | 24, 24, 30, 23, 24, 29, 27, 23, 27, 24, 16, 26, 26, 21, 24, 22 | 146–214 (desvio 17) |
| T2 90s Toys | 29, 27, 27, 26, 25, 18, 14, 22, 21, 22, 12, 21, 24, 22, 24, 24, 24 | 138–216 (desvio 20) |
| **001 nosso** | 23, 20, 17, 19, 18, 15, 20, 18, 17, 21, 18, 17, 12, 19, 19 | 124–182 (desvio 12) |

Observado (**[M]**): o minuto 0 tem mais cortes que o resto em todos os modelos (S: 15–32; T: 24–29) e cai para 5–20 (maioria 6–13) nos minutos 5–15 do Steve; ToyAutopsy fica em 12–30/min (maioria ≥ 21) do começo ao fim. O 001 fica entre 12 e 23/min sem queda de ritmo no fim.

**O que aparece na tela [O]** (folhas de contato dos 12 primeiros ×10 s: `dados/thumbs/sheet_*.jpg`):
- **Steve (S1)**: ilustração/infográfico 2D plano em fundo escuro ou creme, com **etiqueta amarela de 2–4 palavras** em quase todo plano ("A REAL-LIFE CANDY", "HOW JAWBREAKERS ARE MADE", "2003 · STARKE, FLORIDA"), carimbos ("SETTLED", "BURNED A HOLE"), **foto real em moldura polaroid** sobre fundo desfocado, **trechos de TV** (MythBusters, com nome na tela) e **cartão de processo** (pasta "THE LAWSUIT"). Tela de transição "NEXT UP" com faixa de perigo. **Aparece o rosto do apresentador** (em estúdio, com microfone e luz LED) em momentos (frame 110 s) → o Steve usa o próprio rosto, falando à câmera.
- **ToyAutopsy (T1)**: mistura de **cenário 2D colorido com fotos reais em polaroid**, manchetes de jornal reais em tela cheia (Target "Fidget Spinners Reportedly Contain Too Much Lead"), **entrevista real recortada em janela** (mulher do grupo que testou), laudo com números ("33.000 ppm of lead"), barra de ranking numerada (#11…) e "BUT FIRST…" em letreiro. Citações de CBS/NBC etc. na descrição (clipes de TV, ~25 por vídeo, segundo o RELATORIO.md).
- **Nosso 001**: ilustração Codex de cenário (quarto/loja/estacionamento em estilo anos 80, brinquedos genéricos), **cartão numerado "No. 1"**, **linha do tempo** (1982/1985/1988 + etiqueta "TOO LATE"), **contador** ("40 INCIDENTS"), TV com clipe de domínio público, **documento real** (Federal Register com destaque) e fundo de confete roxo. Fonte da tela (storyboard): Codex+Remotion 407 s, liberado 153 s, Remotion 334 s, documento 44 s, terceiro 15,5 s (`storyboard.json`; 367 planos). **Não aparece rosto de apresentador.** Plano de confete/vazio visto em ~110 s no frame amostrado (intervalo entre planos).

## 6. Nosso 001: retenção, canal e entrega
- **Retenção/duração média/% visualizado/CTR do 001: sem dados** (ver §0). Reconsulte em 2–3 dias com `report.py come-again --retencao 5VbgQq8fhyI`.
- Referência do **mesmo canal, formato antigo** (Analytics API, 30/11/2026, **[M]**): duração média / % visualizado: Gettysburg 4:29 / 29,7% (122 views) · Bikini 6:12 / 38,6% (52) · Pearl Harbor 3:49 / 25,4% (47) · Midway 5:09 / 30,4% (19) · Chernobyl 6:24 / 38,6% (16). Amostras pequeníssimas; mesmo canal, outro formato, outro título. **Nenhum modelo (S/T) expõe média/% de visualização**: só o heatmap.
- Views do 001 em 30/11 (Data API): **229** em ~1 dia; Steve Talks Food tinha 22,7 mil inscritos e o ToyAutopsy 2,8 mil; o canal Come Again tem **1 inscrito** (**[M]**, `report.py`).
- Título/thumb A/B/C: o canal sobe o par A; `EMBALAGEM.md` registra B e C como alternativas (`entrega/youtube.txt`).
- Descrição do 001 (`entrega/youtube.txt`): resumo + capítulos + fontes; **não tem "Watch next"/CTA de comentário** nas primeiras linhas (T1 e T2 têm "📺 Watch next: <link>" e "Which one of these did you have? Tell me in the comments." no início da descrição [O], `descricao_ini` nos json).

## 7. Estrutura do roteiro: transições, abertura/fecho de item, perguntas, humor, CTA
Contagens por `grep` na legenda (**[M]**; "but" = palavra "but"; "but while" = a ponte "But while X, this next…"; perguntas = contagem aproximada de frases interrogativas com palavras de pergunta; a legenda automática pontua pouco, então **perguntas está subestimado** nos modelos):
| vídeo | "but" | "but while" | perguntas retóricas (aprox.) | observação |
|---|---|---|---|---|
| S1 Candy | 32 | 1 | 2 | ponte fixa ao fim de cada item: "But while the Gobstopper did its damage in a split second, this next candy took its time." |
| S2 Snacks | 38 | 2 | 2 |  |
| S3 Fast Food | 26 | 2 | 3 |  |
| S4 Cereals | 40 | 2 | 4 |  |
| S5 Happy Meal | 26 | 0 | 3 | ponte: "But at least nobody got hurt… cuz this next toy…"; fecha com piada + isca do próximo vídeo ("…ate something from this next video") |
| S6 Thanksgiving | 24 | 2 | 7 | ponte: "But at least that turkey was a stupid prank cuz this next one…"; humor: "Respect, Victoria"; moral final geral (termômetro de carne) |
| T1 Squishy&Fidget | 12 | 0 | 1 | itens numerados em contagem regressiva ("Number 10 is…"); fala de pessoa real em janela; sem "But while", usa "Number N" |
| T2 90s Toys | 15 | 0 | 3 | contagem regressiva; pede o comentário "which one of these you had? I know you had at least three" aos 1018 s |
| **001 nosso** | 10 | 7 | 0 | ponte "But while X, this next one…" em 7 dos 7 fins de item (fixa, igual à do Steve); sem pergunta retórica detectada pela regex; tom de narrador neutro (`SCRIPT.md`) |

**Como cada item abre e fecha (Steve, S1/S5/S6, transcrição literal em `dados/*.analise.json` → capitulos[].abre/fecha) [O]:**
- **Abre** com o objeto familiar + pergunta/afirmação inocente ("black licorice is one of those candies that everyone has an opinion on… But either way, it's still edible, right? Well,…"; "It's basically a bowling ball with wings, right?") → caso com **nome, cidade, ano** → mecanismo em 1 frase → consequência (recall/lei/processo, "settled out of court").
- **Fecha** com a ponte "But while…/at least…, this next one…" que **antecipa o dano do próximo** (S1: "this next candy starts hurting the second it touches your tongue. This is Warheads").
- **Fecho do vídeo**: Steve S6 dá lição prática (termômetro de carne) e isca o próximo vídeo com um número chocante ("one of those restaurants literally named itself after a heart attack"); todos os 6 Steve terminam com "So click this video right here and I'll catch you in the next one." (a frase começa 2–6 s antes do fim). ToyAutopsy T2 pede comentário, e T1 só aponta "right here" para outro vídeo.
- **Nosso 001, como abre/fecha** (`dados/001-nosso.analise.json`): abre cada item com "Number N. <categoria>. <situação do dia a dia>" e fecha com a ponte "But while…, this next one…"; o último fecha com lição transversal ("Almost every fix came after the damage. Some took one bad year. Some took twenty-six.") e "Next up… we open another aisle." (sem link/CTA falado).

**Fecho/CTA (posição, falado):**

- S1 Candy: 14:09 (“click this video right here”, ~99%)
- S2 Snacks: 19:16 (99%)
- S3 Fast Food: 16:57 (99%)
- S4 Cereals: 15:44 (99%)
- S5 Happy Meal: 17:01 (99%)
- S6 Thanksgiving: 15:27 (99%)
- T1 Squishy&Fidget: 16:45 ("…that's the most dangerous toys ever hidden in food, and it's right here.")
- T2 90s Toys: 16:58 (“tell me in the comments…”, ~99%)
- **001 nosso**: nenhum falado; "Next up… we open another aisle." (~15:50); "Watch next"/pergunta de comentário: não achei na descrição

## 8. Lista de fatos medidos (fonte · certeza)
1. Os 6 Steve têm 168–179 WPM (mediana ~170), T1/T2 180–181, o 001 **153** WPM (legendas: `dados/*.analise.json` → wpm; 001: `canais/come-again/videos/001-80s-toys/out/legendas.srt`) **[M]**.
2. Cortes duros/min: Steve 10,0–13,6; ToyAutopsy 22,4–24,4; 001 **18,5** (ffmpeg scene>0,3, 360p; `dados/cortes/*.cuts.txt`) **[M]**; planos planejados no 001: 23,1/min (`storyboard.json` stats) **[M]**.
3. O 1º item começa entre 9,5 e 14 s em todos os 9 vídeos (frase "But first") **[M]**.
4. Nos 5 vídeos com heatmap (S1, S2, S3, S4, S6) o último 10% do vídeo fica em 0,06–0,11 **[M]**; o 1º 10% fica em 0,31–0,64.
5. Os itens dos modelos duram 44–142 s (mediana por vídeo 81–114 s); no 001, 101–144 s (mediana 114 s) **[M]**.
6. O vídeo 001 tem 8 itens e 2.431 palavras; os modelos 8–12 itens e 2.542–3.250 palavras **[M]**.
7. Nos Steve S1, S5 e S6 (itens lidos um a um) a ponte "But while…/But at least…, this next one…" fecha os itens; "but while" literal: S1 1, S2 2, S3 2, S4 2, S5 0, S6 2; no 001, 7 (um em cada fecho dos 7 primeiros itens) **[M/O]**.
8. Palavras "but" por vídeo: Steve 24–40 (S1 32, S2 38, S3 26, S4 40, S5 26, S6 24), T2 15, T1 12, 001 **10** (contagem sobre legenda; legenda automática do YouTube não distorce "but") **[M]**.
9. Na folha de contato do S1 (0–120 s) aparece o **rosto do apresentador** (frame de 110 s); na do T1 (0–120 s) não, só polaroids/entrevista; o 001 (0–120 s) não tem rosto, tem ilustração Codex + documentos reais **[O]** (3 folhas; não varri o vídeo inteiro).
10. Descrição: Steve S1–S4 e S6 = frase-hook de extremos + capítulos; S5 = frase de contexto + hook; T1 e T2 = hook/pergunta + "📺 Watch next: <link>" + "Which one of these did you have? Tell me in the comments."; o 001 não tem "Watch next" nem pergunta de comentário **[O]** (`descricao_ini` nos json).
11. Retenção/média/CTR do 001: sem dados da API em 30/11 (publicado 29/11) **[M]**.
12. O canal já tinha 5 vídeos do formato antigo com 25–39% de visualização média (3:49–6:24 em 15–17 min) **[M]**, amostra de 16–122 views.
13. Thumbs dos modelos: 1 palavra com ponto + 3 produtos reais com logo; a nossa usa 3 produtos genéricos + 3 etiquetas com ano e a palavra "too late." **[O]** (`dados/thumbs/mosaico-ordem.jpg`; ordem: S1 S2 S3 / S4 S5 S6 / T1 T2 001).

## 9. Arquivos
`dados/<id>.info*.json` não foram copiados (grandes); ficam `dados/<id>.analise.json` (métricas, hook, capítulos com abre/fecha, CTA), `<id>.transcricao.txt` (legenda em blocos de 25 palavras com tempo), `<id>.heatmap.json`, `thumbs/` (thumbs reais, folhas de contato, mosaico). Vídeos 360p baixados ficam em `$TMPDIR` (fora do git) e foram apagados ao fim. Scripts: `dados/analise.py`, `dados/escreve.py`.
