# Manual "apelativo": o que o YouTube entrega em título e thumb · 12/12/2026

Pedido do Rodrigo (12/12): sair do "bom moço" e ir para a linha que o YouTube de fato entrega. Ponto de partida a superar: `pesquisa/embalagem-padrao-ouro-2026-11/PADRAO-OURO.md` (17/11). As bíblias dos canais seguem valendo no **estilo** (traço, paleta, voz); este manual sobe o **tom** da embalagem.

## 0. Resumo para celular (6 linhas)
1. Base: **2.248 outliers** (≥ 5× a mediana do próprio canal, longos ≥ 4 min, 2025–26) em 207 canais e 8 nichos, nos 4 idiomas, contra 10.574 vídeos comuns dos **mesmos** canais.
2. O que mais entrega no título: **identidade do espectador** ("People who…", "Se você nasceu entre…") **2,1×**, **número chocante** 2,1×, **geração/época** 2,0×, **perda/proibido/sumiu** ("ILLEGAL now", "Disappeared") 1,8×, **tempo comprimido** ("3.000 anos em 25 min") 1,7×.
3. O que **não** entrega sozinho: pergunta genérica (0,9×), "você" solto (0,85×), "a verdade/o segredo" (0,96×), "mentira/mito" (0,8×), título curto de rótulo (0,6×). Apelativo vazio não vira; apelativo **concreto** vira.
4. Thumb dos outliers: **2–5 palavras gigantes que provocam** (86% têm texto), personagem com emoção forte, **seta/círculo/X vermelho**, objeto real absurdo, catástrofe em escala, vilão em ficha policial. Borrão/censura: 0 em 72.
5. "Parei de X porque Y" (confissão/troca) quase não existe nos nossos nichos (4 casos em 2.248): é formato de finanças/tecnologia; uso pontual, não base.
6. Linha vermelha real: thumb sexual/violenta gráfica/enganosa e título que o vídeo não paga. Fora isso, **apelativo é o padrão**; morte/matar continua fora do título/thumb pela decisão de 14/11 (dá para ser agressivo sem essas palavras, §4).

## 1. Coleta e método
- **Fontes (todas reais, medidas):** as minerações de dez/2026 (`miner-dossie-es`, `miner-em-relevo`, `miner-historia-ptbr`, `miner-lotr-fr` de 11/12; `come-again-palavras-chave` de 08/12; `psico-sensivel` de 09/12: abas de canais, relacionados, home navegada sem login, via WARP) + coleta nova de **finanças, tecnologia e games** (`scripts/coleta_extra.sh`: yt-dlp via WARP `socks5://127.0.0.1:40000`, últimos 60 vídeos de 21 canais, 0 `search.list`).
- **Base:** 21.729 vídeos longos (≥ 4 min) de 2025–26 em 207 canais com ≥ 15 vídeos medidos; fora TV/notícia/música/TEDx/clipe. **Outlier** = views ≥ 5× a mediana do próprio canal (mediana dos outliers: 9,7×). **Comum** = 0,3–1,5× **nos mesmos canais que tiveram outlier** (controla o tamanho do canal: comparo o canal com ele mesmo).
- **Lift** = % dos outliers com o gatilho ÷ % dos comuns com o gatilho (regex em en/es/pt/fr, `scripts/analise.py`). Lift por idioma e em canais pequenos (mediana < 50 mil) em `lift-por-grupo.json`.
- **Arquivos:** `outliers.csv` (os 2.248, com link, views, mediana, ×mediana, data), `outliers-selecao.csv` (330 diversos, máx. 2 por canal), `lift-titulos.json`, `mosaicos/mosaico-1..3.jpg` (72 thumbs numeradas; índice em `mosaicos/indice.csv`; imagens ficam fora do git pela regra `*.jpg`, só na VPS).
- **Limites:** regex mede a forma, não a ideia (o tema continua decidindo a ordem de grandeza: padrão-ouro §0). Finanças/tecnologia têm amostra pequena (29 outliers) e sem data exata (últimos 60 vídeos). Gatilhos de thumb são frequência nos outliers (leitura visual de 72 thumbs, 1 leitor), não lift.

## 2. Gatilhos de título (lift medido)
| # | Gatilho | Lift geral | en | es | pt | fr | pequenos | Leitura |
|---|---|---|---|---|---|---|---|---|
| 1 | **Identidade do espectador** ("People who…", "Psychology of…", "Se você é…") | **2,12** | 2,51 | 0,93 | 0,41 | – | 2,01 | o espectador se vê no título; forte em en |
| 2 | **Número chocante** (US$, mil, milhões, anos) | **2,08** | 2,65 | 0,53 | 1,97 | 1,25 | 2,25 | número grande e específico; em es o número solto não ajuda |
| 3 | **Geração/época** ("1970s kids", "born between", "anos 80") | **2,03** | 2,20 | – | 1,71 | – | 1,77 | nostalgia + identidade |
| 4 | **Perda/proibido/sumiu** (illegal now, banned, disappeared) | **1,80** | 2,18 | 0,82 | 1,33 | – | 1,76 | algo que existia e foi tirado de você |
| 5 | **Tempo comprimido / cronologia** ("em 25 minutos", "1914–1918") | **1,70** | 1,88 | 1,19 | 1,70 | 0,82 | 1,57 | promessa de tudo de uma vez |
| 6 | Emoji no título | 2,00 | 3,08 | 0,59 | 1,99 | 0,69 | 2,20 | confundido por canais de clipe; **não** usar como gatilho |
| 7 | "O que aconteceu com…" | 1,30 | 0,93 | 0,93 | **2,99** | – | 1,72 | forte em pt (n pequeno: 13) |
| 8 | Proibido/escondido ("they don't want you to see", "ocultos") | 1,28 | 1,05 | **1,47** | 0,84 | 0,80 | 1,20 | funciona com objeto concreto, não com "segredo" vago |
| 9 | "Por que…" | 0,95 | 0,84 | **1,33** | **1,38** | 0,97 | 1,07 | bom em es/pt quando é paradoxo concreto |
| 10 | Negatividade/medo/perigo | 1,19 | 1,15 | 1,22 | 1,02 | 1,25 | 1,18 | positivo em todos; "dangerous" > "death" |
| 11 | CAIXA ALTA em 1–3 palavras | 1,17 | 1,29 | 1,04 | 0,98 | 0,72 | 1,23 | ênfase na palavra-gatilho, não no título todo |
| 12 | Estaca extrema (maior, pior, único, nunca) | 1,14 | 1,14 | 0,99 | 1,23 | **5,38** | 1,11 | fr: "le plus dangereux", "seul" |
| 13 | Mistério sem resposta (sumiu, inexplicável) | 1,14 | 0,99 | 1,13 | 1,24 | – | 1,14 | |
| 14 | Lista/ranking ("10 coisas") | 1,03 | 1,12 | 0,61 | 1,07 | – | 1,17 | só vale com gatilho 3/4 junto |
| 15 | Pergunta (?) genérica | **0,91** | 0,72 | 0,99 | 1,16 | 0,89 | 0,96 | **sozinha não entrega** |
| 16 | 2ª pessoa ("você/you") solta | **0,85** | 0,91 | 0,87 | 0,76 | 1,75 | 0,87 | só funciona amarrada à identidade (#1) |
| 17 | "A verdade/o segredo/isso" | **0,96** | 1,01 | 0,87 | 1,01 | – | 0,98 | lacuna vaga = neutra |
| 18 | Contradição ("mito", "mentira", "not what") | **0,79** | 0,90 | 0,70 | – | – | 0,96 | o "não é o que te contaram" escrito não entrega |
| 19 | Confissão/troca ("I quit/I tested/parei de") | 1,18 | 1,26 | – | – | – | – | **raro** (4 de 2.248): formato de finanças/tech |
| 20 | Título-rótulo curto (≤ 6 palavras) | **0,61** | 0,64 | 0,37 | 0,89 | 1,09 | 0,61 | o "sóbrio documental" perde |

**Exemplos reais (views ÷ mediana do canal):**
- **#1 Identidade:** "If You Were Born Between 1976–1985, This Video Will Finally Make Sense of You" (Mr Psychology Talks, 626×, youtu.be/oCbxtjStZ6E) · "Psychology of People Who Don't Use Social Media" (Mr Psychology Talks, 536×) · "Psychology of Gen X" (Psychology Simplified, 277×).
- **#2 Número chocante:** "3.000 Anos em 25 Minutos: Toda a História do Egito Antigo" (Atlas das Eras, 453×, youtu.be/alBh1Urra80) · "¡Piden $800,000 por MONEDAS de los PADRES FUNDADORES!" (History Latinoamérica, 72×) · "FENTANILO… 4,500 MUERTOS" na thumb de "CHAPITOS vs EL MAYO" (Poder Criminal, 74×).
- **#3 Geração/época:** "30 Candies From the 1970s That Are ILLEGAL Now" (How It Used to Be, 695×, youtu.be/STlfs00FkxQ) · "25 Things 1970s Kids Could Do by Age 10 That Kids Today Can't" (390×) · "10 Cereals Every 1960s Kid Remembers — But Can Never Eat Again" (Throwback America, 132×).
- **#4 Perda/proibido:** "These 10 Candy Bars Disappeared and Nobody Noticed" (Throwback America, 634×) · "25 BANNED Commercials From the 1970s the Government Doesn't Want You to See Again" (Forgotten Banned America, 213×) · "25 BANNED Mascots From the 1990s and the Lawsuits That Killed Each One" (63×).
- **#5 Tempo comprimido:** "500 Anos em 25 Minutos: Toda a História do Brasil" (Atlas das Eras, 331×) · "A Primeira Guerra Mundial em 17 minutos (1914–1918)" (History Easy Guide, 37×) · "Cada DROGA y sus EFECTOS SECUNDARIOS Explicados En 22 Minutos" (Explicando Ando, 31×).
- **#7 O que aconteceu:** "EX-COVEIRO RELATA O QUE ACONTECEU APÓS O ENTERRO DE UM JOVEM EM 1996" (História em Minutos, 38×) · "¿Qué pasó con Jacobo Grinberg y la familia Gill?" (History Latinoamérica, 35×) · "La vraie fin du Seigneur des Anneaux : ce qui arrive après le couronnement d'Aragorn" (D.C. Arthur, 445×).
- **#8 Proibido/escondido:** "Aragorn: The 87 Lost Years Tolkien Hid From You" (Ranger of the Realm, 30×) · "5000 Anos de Segredos: A Verdade Proibida do Egito Antigo" (Atlas das Civilizações, 46×) · "Secretos ocultos de la Biblia" (NatGeo España, 54×).
- **#9 Por que (paradoxo concreto):** "Pourquoi Gandalf utilise-t-il si peu sa magie ?" (D.C. Arthur, 435×) · "PORQUE O EXÉRCITO ROMANO NÃO USAVA ARQUEIROS?" (Histórias Romanas, 29×) · "Why You Avoid the Things You Actually Love Doing" (UnordinaryMind, 415×).
- **#10 Perigo/medo:** "Why a Fed-Up Empath Is More Dangerous Than the Narcissist" (Inspire and Thrive, 64×) · "SUPER EL NIÑO ASSUSTADOR — O BRASIL PODE SOFRER MAIS DO QUE SE ESPERAVA" (100% Atômico, 84×) · "GOTHMOG : LE BALROG le PLUS DANGEREUX du SEIGNEUR DES ANNEAUX" (LudoVerse, 29×).
- **#12 Estaca extrema:** "TU ES LE SEUL SAMURAI NOIR - YASUKE" (Ledy, 64×) · "Los 7 Narcos Que Su Propio Cártel Mandó Ejecutar" (Relato Mafioso, 71×) · "10 Places Humans SEALED SHUT" (Top Fives, 58×).
- **#13 Mistério:** "Desapariciones Inexplicables de Turistas en los Apalaches" (Zona X, 54×) · "Por que o Mar Cáspio é o mar mais misterioso do mundo?" (PIPA, 24×) · "10 Times AI Said Things That Scientists Still Can't Explain" (MostAmazingTop10, 43×).
- **Escalada de conflito (dossiê):** "FITO ORDENÓ MATAR AL PRESIDENTE! Superó a Pablo Escobar…" (Poder Criminal, 67×) · "Trump sequestrou Maduro? O ato que pode incendiar a América Latina" (Geobrasil, 59×) · "MILEI ESTÁ DESTRUINDO A ARGENTINA?" (Geobrasil, 64×): pergunta que **acusa**, não pergunta de aula.
- **#19 Confissão/troca:** "Tesouro Reserva or Selic? I tested it with R$9,000" (Me Poupe!, 7,8×) · "I Tried AI Dropshipping For 7 Days…" (Mark Tilbury, 6,6×) · "I Tested Discontinued Food Products" (Addie Bowley, 5,8×).

**A regra que sai dos números:** apelativo que entrega = **o espectador (ou algo que ele conhece) + uma perda, ameaça, proibição ou número absurdo + especificidade**. Pergunta, "você", "a verdade" e "mentira" são embalagem do gatilho, não o gatilho: só valem amarradas a um desses. A pergunta que funciona **acusa** ("Milei está destruindo…?", "Trump sequestrou Maduro?") ou expõe um **paradoxo** ("Por que Gandalf quase não usa magia?"), nunca pergunta de aula.

## 3. Gatilhos de thumb (72 thumbs de outliers, mosaicos 1–3)
| Gatilho | Frequência | Exemplos (mosaico-posição, ×med) |
|---|---|---|
| **Texto gigante de 2–5 palavras** que repete o gatilho do título | ~62/72 (86%) | "ILLEGAL CANDY 1970s" (1-1, 695×), "PEOPLE WHO DON'T USE SOCIAL MEDIA" (1-6, 536×), "BANNED MASCOTS" (3-6) |
| **Personagem com emoção forte** (rosto real ou bonequinho de cabeça redonda) | ~22/72 | bonequinho cético (1-4, 626×; 1-18, 277×; 2-12, 94×), Milei de punho fechado (3-3), Maduro atrás das grades (3-10), Sacani alarmado (2-4) |
| **Texto que provoca/contradiz** a imagem ou o senso comum | ~7/72 | "DO IT ANYWAY" (1-2, 655×), "I LOVE IT. SO I AVOID IT." (1-12, 415×), "KIDS TODAY AREN'T ALLOWED" + criança cortando grama (1-13, 390×), "NEVER SHARE THIS" (3-8), "IMPOSSÍVEL PARA A ÉPOCA" (3-24) |
| **Seta / círculo / X vermelho** | ~7/72 | X vermelho nos ícones de rede social (1-6), círculo em "EMPATH" (3-2), seta "You?" (1-21), seta vermelha (2-5, 2-14) |
| **Pergunta escrita na thumb** | ~5/72 | "POURQUOI IL SE RETIENT ?" (1-10, 435×), "MILEI QUEBROU A ARGENTINA?" (3-3), "O FIM DO MUNDO EM 2032?" (2-13) |
| **Objeto real absurdo** (foto do produto, peça estranha) | ~6/72 | balas de cigarro (1-1), Sea-Monkeys (3-20), Pocket Fisherman (3-13), escotilha lacrada no chão (3-11), a casa mais fina (3-15) |
| **Escala/catástrofe** | ~5/72 | asteroide sobre cidade (2-13), vulcão em erupção (2-9), mapa do Brasil em alerta vermelho (2-16), garra + garrafa "1 milhão de anos depois" (3-12) |
| **Vilão em ficha policial / grade de rostos** (true crime) | ~5/72 | "EJECUTADOS POR SU PROPIO CÁRTEL" (2-20, 71×), "Ordenó matar al PRESIDENTE" com régua de altura (2-24, 67×), "SANGRE Y TRAICIÓN" (2-19, 74×) |
| **Split antes×depois / produto × pessoa** | ~5/72 | criança + balas (1-1), produto × garoto (3-20), bonequinho triste × feliz (3-22) |
| **Paleta saturada (vermelho/amarelo/fogo) com 1 cor dominante** | maioria | lore em fogo (2-23, 3-19), dossiê vermelho/preto |
| Close extremo de rosto | ~3/72 | "THE DEEP THINKER" (1-23), Fito (2-24) |
| Censura/borrão | **0/72** | não aparece nos nossos nichos: não é gatilho aqui |

**A thumb que entrega:** 1 imagem que é o conflito ou o objeto + **2–5 palavras que dizem o gatilho** (perda, perigo, identidade, número) + 1 marcador de atenção (seta, círculo, X, alerta vermelho) quando houver um detalhe para apontar. Texto e título se completam: o título diz o tema, a thumb diz a emoção.

## 4. Linha vermelha (só o que é regra de fato)
| Regra | Fonte | Na prática |
|---|---|---|
| Thumb **sexual**, de **violência gráfica** (sangue, ferimento, cadáver), **vulgar** ou que **engana** sobre o conteúdo pode ser removida e gerar aviso | Política de miniaturas, support.google.com/youtube/answer/9229980 · Diretrizes da comunidade | mugshot, arma, grade, fogo, vilão bravo: **pode**. Corpo, sangue, ferimento: **não** |
| **Metadados enganosos**: título/thumb que fazem o espectador crer numa coisa que o vídeo não tem | Política de spam, práticas enganosas e golpes, support.google.com/youtube/answer/2801973 · campanha contra "clickbait grave" (blog do YouTube, dez/2024) | toda promessa do título/thumb precisa ser **paga no vídeo**, de preferência nos primeiros 60 s. Exagero de tom pode; promessa falsa não |
| Violência/tragédia em **destaque no título/thumb** limita anúncios (ícone amarelo) | Diretrizes de conteúdo adequado para anunciantes, support.google.com/youtube/answer/6162278 · exceção EDCA, answer/6345162 | mantida a **decisão do Rodrigo de 14/11** (`conhecimento/politicas-youtube.md`): sem morte/matar/assassinato e sinônimos chocantes no título, tags e texto da thumb. Apelativo por outro caminho: **traição, caçada, sumiu, proibido, ordenou, executado → "eliminado", perigoso, o mais temido, o preço, a queda** |
| Palavrão no título/thumb | adequado para anunciantes, answer/6162278 | fora |

**Fora disso, ser apelativo é o padrão**: pergunta que acusa, vilão em destaque, X vermelho, "proibido", "ninguém percebeu", número gritado, caixa alta em 1–3 palavras, personagem com raiva/medo. Não há regra de gosto acima disso.

## 5. Tradução por canal (3 títulos + 2 thumbs)
Os títulos são **modelos**: cada um só vale se o vídeo pagar a promessa (§4). Idioma e estilo visual seguem a bíblia do canal.

### dossie-es (Dossier en Minutos)
Gatilhos que mais rendem em es: proibido/escondido (1,47×), "por qué" (1,33×), perigo (1,22×), vilão/traição. Número solto em es não ajuda (0,53×).
1. "El Agente Que La CIA Borró de Sus Propios Archivos"
2. "¿Por Qué El Vaticano Escondió A Los Nazis? (Las Ratlines)"
3. "Los 5 Capos Que Su Propia Mafia Traicionó"
- **Thumb A:** grade de fichas policiais de época com carimbo "CLASIFICADO" e um rosto com **X vermelho**; texto "TRAICIONADOS" (2 palavras máx.).
- **Thumb B:** vilão em close com raiva, documento em chamas ao lado, seta vermelha para um nome riscado; texto "LO BORRARON".

### historia-ptbr (molde History in Minutes, bonequinhos)
Em pt: "o que aconteceu" (2,99×), tempo comprimido (1,70×), número (1,97×), "por que" (1,38×). Os bonequinhos já são um gatilho que entrega (1-4, 1-18, 2-12): falta **emoção extrema** neles.
1. "Por Que o Brasil Quase Virou Dois Países?"
2. "3.000 Anos de Pérsia em 20 Minutos (E o Erro Que Destruiu Tudo)"
3. "O Que Aconteceu Com o Império Que Ninguém Conseguia Derrotar?"
- **Thumb A:** dois bonequinhos cara a cara, um com raiva e outro em pânico, raio no meio, mapa rachando em dois; texto "QUASE DOIS".
- **Thumb B:** bonequinho rei despencando do trono, coroa voando, seta vermelha para a coroa; texto "PERDEU TUDO".

### em-relevo (clima e geografia do Brasil, mapa 3D)
Em pt: perigo/ameaça direta ao espectador ("o Brasil pode sofrer…"), mapa em alerta, número (1,97×), pergunta que **acusa** (Geobrasil 59–64×, 100% Atômico 84×).
1. "SUPER El Niño: a Sua Cidade Vai Secar ou Alagar?"
2. "O Rio Que o Brasil Está Perdendo (e Ninguém Percebeu)"
3. "Por Que Chove 4.000 mm Aqui e Quase Nada a 300 km?"
- **Thumb A:** mapa 3D do Brasil em vermelho/laranja de alerta, ícone ⚠ e seta para a região; texto "VAI SECAR?".
- **Thumb B:** split antes×depois por satélite (rio cheio × leito seco), círculo vermelho no trecho; texto "SUMIU".

### sensitive-en (Feels Too Deeply)
O nicho mais forte da amostra para **identidade** (en 2,51×): "People who…", "Psychology of…", "The most dangerous…", "Never…". Os outliers do nicho são quase todos faceless com personagem e 3–5 palavras grandes.
1. "Psychology of People Who Feel Everything Too Deeply"
2. "Why a Quiet Sensitive Person Is More Dangerous Than You Think"
3. "If You Cried Easily as a Kid, This Will Finally Make Sense"
- **Thumb A:** a Mira em close com olhar firme (não triste), fundo escuro, círculo vermelho nos olhos; texto "TOO AWARE".
- **Thumb B:** Mira de costas para um grupo de pessoas, **X vermelho** no grupo; texto "STOP EXPLAINING".

### come-again (Pulled From Shelves)
É o nicho dos maiores outliers (695×, 634×, 213×): **época + perda + proibido + número**. É exatamente o eixo do canal.
1. "25 Toys From the 1980s That Are ILLEGAL Now"
2. "This Toy Hurt Thousands of Kids. The Company Knew."
3. "10 Products Your Parents Bought That Got BANNED"
- **Thumb A:** foto real do produto + criança de época brincando, carimbo "BANNED" vermelho; texto "ILLEGAL NOW".
- **Thumb B:** produto em close com **círculo e seta vermelhos** no defeito; texto "THEY KNEW".

### lotr-fr (Le Gardien de Valinor)
Em fr: estaca extrema 5,38× ("le plus dangereux", "le seul"), "pourquoi" com paradoxo (D.C. Arthur 435×), "la vraie fin" (445×), "toute l'histoire" (Fantasy pour Dormir 67×).
1. "Pourquoi Sauron N'a Jamais Pu Vaincre Tom Bombadil ?" ("vaincre", não "tuer": decisão de 14/11)
2. "Le Maia Le Plus Dangereux Que Tolkien a Caché"
3. "La Vraie Fin de Frodon : Ce Que Les Films Ne Montrent Pas"
- **Thumb A:** pintura a óleo com Sauron gigante em fogo × Bombadil pequeno sorrindo (escala absurda); texto "POURQUOI ?".
- **Thumb B:** personagem conhecido em close com expressão de medo, seta vermelha para um detalhe (anel, carta); texto "CACHÉ".

## 6. Como usar já
- Na skill `embalagem`, as 3 variantes A/B/C passam a ser **3 gatilhos diferentes da tabela §2** (ex.: A = identidade/perda, B = pergunta que acusa, C = número/tempo comprimido), e o crivo reprova título-rótulo curto e pergunta de aula.
- Thumb: 2–5 palavras com o gatilho + 1 emoção forte + 1 marcador vermelho quando houver o que apontar.
- Medir no "Testar e comparar" (`youtube.embalagem_variantes`): registrar o gatilho de cada variante para o placar mostrar qual ganha por canal.
- Mudança de padrão nas bíblias é decisão do Rodrigo (este manual não as altera).
