# Coleta para reembalagem · Yakuza (014) e GRU (015) · 30/11/2026

Fase de coleta (Sonnet); a análise e as propostas são da fase Opus. Dados brutos em `dados/`; mosaicos `mosaico-yakuza.jpg`, `mosaico-gru.jpg`, `mosaico-dossier.jpg`; thumbs em `thumbs/` (480×270).

## Como foi coletado (e limites)
- Busca yt-dlp via WARP (`youtube.com/results` com filtro "este ano" + ordem por views, 6 consultas es/en por tema, `dados/ano-*.jsonl`, `dados/busca-*.jsonl`). Curadoria manual tirando filmes, jogos, minisséries de drama e conteúdo infantil. **Janela = 2026 inteiro (idade ≤ 365 d, conferida pela data da página).**
- yt-dlp por vídeo individual está **bloqueado pelo YouTube** ("confirme que não é bot") no IP do WARP hoje, e a Data API está morta (projeto GCP apagado, 23/11). Views = contador da busca em 30/11/2026; **data e inscritos = HTML da página do vídeo via curl+WARP** (inscritos são o texto arredondado do YouTube, ex. "4,71 mi"). ×insc = views ÷ inscritos do canal **hoje** (não a mediana do canal).
- Títulos: o YouTube devolveu muitos em inglês (tradução automática pelo idioma do proxy); onde a busca em es trouxe o título original, está em es. Títulos originais já conhecidos em `014-yakuza/EMBALAGEM.md` e `015-gru/EMBALAGEM.md`.
- **Hooks dos 10 s não foram assistidos de novo** (página de vídeo bloqueada); usei as transcrições da "manada" já gravadas em `videos/014-yakuza/ref/` e `videos/015-gru/ref/` (20–22/11) — seção 4.
- Cota Data API: 0. Nada gerado/pago.

## 1. Tabelas (cada linha com link e data)
- **Yakuza / mafia japonesa: 32 vídeos de terceiros** + o nosso 014 → `dados/tabela-yakuza.md` (`tabela-yak2.json`). Idiomas: es 12, en 15, outros (fr, de, pt, tr, bn, ja, el) 5.
- **Espiões / GRU / Orquesta Roja / espião hispano / "engañó a Hitler": 29 vídeos de terceiros** + o nosso 015 → `dados/tabela-gru.md`. es 17, en 12.
- Comparativo do nosso: 014 no ar = 229 views (30/11), 293 inscritos; 015 = 473 (BD diz 423 às 06:30). O 014 está em 0,8× inscritos; o 015 em 1,6×.

### Yakuza, top por views (resumo; ver tabela completa)
| views | canal | ×insc | título | data |
|---|---|---|---|---|
| 5,9 mi | Beta Squad | 0,5 | We Investigated Japan's Most Dangerous Gang | 21/12/2025 |
| 4,5 mi | The Gaurav Thakur Show | 3,7 | The Secret Lives of Japan's Yakuza Women | 10/10/2026 |
| 2,0 mi | Hiroyuki (JP) | **147** | Tudo sobre a Yakuza em 40 min (JP) | 31/05/2026 |
| 1,9 mi | Hypothetically | 5,6 | What It's Like to be Every Yakuza Rank | 06/01/2026 |
| 1,5 mi | Lucas Bigodinho | 4,1 | Entrei no bairro PROIBIDO da YAKUZA no Japão | 14/06/2026 |
| 1,3 mi | **Te lo Pinto (es)** | 2,1 | Cómo es Ser Cada Rango de la Yakuza | 08/02/2026 |
| 754 k | Deniz Taylan (tr) | 14 | Japonya'nın En Büyük Mafyası \| Yamaguchi Gumi | 06/09/2026 |
| 506 k | POVrank | 6,7 | Tu vida en cada rango de la Yakuza | 02/08/2026 |
| 413 k | ミーム (JP) | 24 | [Actual Footage] The Moment in Yakuza History That Shocked the World | 17/11/2026 |
| 200 k | Mafia Secrets | 18 | La verdadera razón por la que la Yakuza nunca se expandió a Estados Unidos | 07/11/2026 |
| 196 k | Rastros de la Humanidad (es) | 12,9 | ¿La Yakuza nació para enfrentar a los samuráis del Japón feudal? | 20/09/2026 |
| 184 k | El mundo al revés (es) | 0,8 | SECRETOS DE LA YAKUZA y el festival más peligroso de Japón | 29/05/2026 |
| 179 k | ARTE.tv Documentales (es) | 0,3 | Japón: la jubilación de los yakuzas | 03/10/2026 |
| 139 k | Level 8 (es) | 9,5 | Los 8 Rangos más peligrosos de los Yakuza | 16/06/2026 |
| 30 k | El Historiador Nocturno (es) | 0,1 | La YAKUZA: ¿Cómo es la mafia más extraña y peligrosa del mundo? | 09/10/2026 |
| 29 k | Código Rojo Global (es) | 7,3 | Yakuza: auge y caída de la mafia más famosa de Japón | 25/09/2026 |
| 13 k | CÓDIGO OSCURO (es) | 3,1 | LA YAKUZA: LA MAFIA JAPONESA QUE ATERRORIZÓ A JAPÓN | 21/08/2026 |

### GRU / espiões, top por views (resumo)
| views | canal | ×insc | título | data |
|---|---|---|---|---|
| 6,6 mi | fern | 1,2 | The CIA's Most Valuable Spy (thumb "GENIUS") | 10/05/2026 |
| 5,0 mi | The Christo Files | **14,8** | How I caught an Illegal Russian Spy (a "peruana") | 26/02/2026 |
| 675 k | Armapedia | 0,14 | 🇷🇺🇵🇪 La "JOYERA PERUANA" que en REALIDAD era una ESPÍA del GRU | 23/03/2026 |
| 477 k | ago. and Rox | — | The Spy Who Outsmarted Hitler (Garbo) | 11/01/2026 |
| 360 k | SLICE Historia | 1,6 | Klaus Fuchs: el espía que entregó la bomba atómica a la Unión Soviética | 03/02/2026 |
| 350 k | Philip Thompson | 2,1 | Diary Of A KGB Assassin | 01/05/2026 |
| 323 k | Armapedia | 0,07 | GRU (Inteligencia Militar): La MÁQUINA DE MATAR del KREMLIN… | 17/06/2026 |
| 298 k | Armapedia | 0,06 | El PERIODISTA ESPAÑOL que en REALIDAD era un ESPÍA del GRU | 01/06/2026 |
| 233 k | Get.history | 1,3 | La peor pesadilla de la KGB: Penkovsky ayuda a EE.UU. | 30/11/2025 |
| 215 k | Скрытая папка | 20,7 | A SPY IN A PARTISAN CAMP – SMERSH | 11/03/2026 |
| 185 k | Philip Thompson | 1,1 | El espía al que Stalin no le creyó (Sorge) | 30/01/2026 |
| 145 k | Archivo Desclasificado | **16,3** | Richard Sorge: el espía que avisó a Stalin de la invasión nazi | 27/10/2026 |
| 44 k | Crónicas de la Historia | 0,15 | Juan Pujol "Garbo": el espía español que engañó a Hitler en el Día D | 23/02/2026 |
| 31 k | ESPIA INFILTRADO (1,2 mil insc.) | **24,9** | El ESPAÑOL que engañó a Hitler con 27 espías inventados | 12/08/2026 |
| 4,9 k | Zapiski Kustosza | 0,9 | RED ORCHESTRA SPY NETWORK | 26/02/2026 |

**Orquesta Roja em 2026 é tema morto:** o maior vídeo do ano tem 4,9 mil views; nenhum canal ≥ 100 mil inscritos passa de 25 mil. **"El espía que engañó a Hitler" (Garbo)**: 8 vídeos em es entre 12 mil e 44 mil (canais de 225–287 mil inscritos), 1 em en com 477 mil.

## 2. Mosaicos
`mosaico-yakuza.jpg` (32 thumbs), `mosaico-gru.jpg` (30), cada uma legendada com views · ×insc · canal · data · título. `mosaico-dossier.jpg`: 16 vídeos nossos por views (as thumbs no ar, baixadas do YouTube porque 001–008 não têm `entrega/thumbnail.jpg`).

## 3. Padrões
### 3a. Títulos Yakuza (32)
| padrão | n | exemplos de alto ×insc |
|---|---|---|
| **"cada rango / em cada nível da Yakuza"** (explora a hierarquia) | 4 | Hypothetically 1,9 mi · Te lo Pinto 1,27 mi (es) · POVrank 506 k · Level 8 139 k (es "Los 8 rangos") |
| **Experiência em 1ª pessoa** ("Entrei…", "Eu fui…", "I investigated…", "Ich treffe…") | 6 | Beta Squad 5,9 mi · Bigodinho 1,5 mi · Daniel Ngl 881 k |
| **Pergunta/"Why" com contra-intuitivo** ("Why Japan once loved…", "La verdadera razón… nunca se expandió a EE.UU.", "¿Nació para enfrentar a los samuráis?") | 5 | Mafia Secrets 18× · Rastros 12,9× · Imtinan |
| **Queda/aposentadoria/fim** ("La jubilación", "Fall", "Entmachtet", "auge y caída") | 6 | ARTE 179 k–402 k (canal grande; ×0,1–0,3) · Código Rojo 7,3× |
| **Mulheres / mundo escondido** | 2 | Gaurav 4,5 mi · Louis-San 598 k |
| **"Toda/Entire/Complete History"** | 0 entre os 32 (3 clones fora da janela: ANIKI "ENTIRE History" 660 k, ~960 d) | — |
| "LA YAKUZA: …mafia + adjetivo" (títulos tipo o nosso) | 3 | **os piores**: Historiador Nocturno 0,1× · Código Oscuro 3× · nosso 014 0,8× |
- Palavras repetidas: **Yakuza** (100%), "Japan's most dangerous", "rango/rank", "secretos". **Números**: só "40 minutes", "8 rangos", "25 cosas". **Idioma**: sem es nos 5 maiores; os es mais fortes são os de formato lista/rango (Te lo Pinto, Level 8) e o pintado Rastros.
- **Colisão com o nosso título atual** ("YAKUZA: TODA la historia de la mafia japonesa en 13 minutos"): é a fórmula do clone Era Span ("Toda la historia de la Yakuza en 13 minutos", 46 views) e dos clones en; é também o padrão "LA YAKUZA: mafia + adjetivo", o de pior ×insc da lista.

### 3b. Thumbs Yakuza (32; contagem pelo mosaico)
| elemento | n/32 | observação |
|---|---|---|
| **Rosto humano real em 1º plano** (do apresentador ou de yakuza), expressão forte | 20 | quase sempre com tatuagem visível ao lado |
| **Irezumi/tatuagem à mostra** | 15 | é o "mosaico do tema"; Rastros/Hiroyuki fogem dele e saem com ×12–147 |
| **Vermelho + preto dominante** | 19 | texto branco/amarelo/vermelho em caixa |
| **Texto: 1–3 palavras, ≥ 25% da área** | 24 | "YAKUZA" sozinho em 8; "LEGAL MAFIA", "FEMALE MAFIA", "Entmachtet", "Dead Man Walking" |
| **Ilustração/cartoon** (não foto) | 4 | Hypothetically (1,9 mi) e Te lo Pinto (1,3 mi): rosto cartoon com **bandana vermelha + tatuagem + texto ("Dead Man Walking"/"Eres Basura")**; POVrank; Rastros (cena pintada, "YA KU ZA" vertical, 12,9×) |
| **Objeto sem pessoa** | 2 | Level 8 (máscaras de teatro Noh/oni em fio vermelho, fundo branco, "CLAN YAKUZA") 9,5×; Wrestling (colagem pinboard) |
| Seta/círculo vermelho apontando | 4 | "YAKUZA FEARED THIS" (18×), "Entmachtet", "Dead Man Walking" |
| Ícone do Japão explícito (sol, caracteres, lanterna, katana) | 14 | kanji gigante (Hiroyuki 147×), neons, lanternas |
- **Alto ×insc (≥ 10×):** Hiroyuki (kanji ヤクザ vermelho enorme + rosto), Mafia Secrets (5 anciões + seta + "YAKUZA FEARED THIS"), Rastros (samurai/yakuza tatuado pintado + "YA KU ZA"), Deniz Taylan (chefe + "YAKUZA KLANI"), ミーム (cortejo fúnebre real + texto japonês), Te lo Pinto (cartoon + "Eres Basura").
- **O nosso 014 no ar** (costas tatuadas escuras, katana, "YAKUZA" vermelho pincelado, 組 e selo "¿LEGAL?", fundo quase preto): é o único **escuro e sem rosto** do mosaico; tem o ícone certo, mas a palavra do selo (¿LEGAL?) é pequena e o fundo preto some na grade.

### 3c. Títulos GRU/espiões (29)
| padrão | n | exemplos |
|---|---|---|
| **Pessoa + papel/ação** ("El espía que…", "El espía al que Stalin no le creyó", "Klaus Fuchs: el espía que entregó…") | 11 | Fuchs 360 k · Sorge 145 k (16×) · Garbo 31–44 k |
| **"X que en REALIDAD era un ESPÍA del GRU"** (revelação de identidade falsa) | 2 (Armapedia) | joyera peruana 675 k · periodista español 298 k |
| **"How I caught…" / 1ª pessoa de caso real** | 3 | Christo Files 5,0 mi (14,8×) |
| **"Unidade/máquina secreta"** (GRU 29155, "máquina de matar") | 3 | Armapedia 323 k (0,07×) |
| Fórmula "TODA/COMPLETA/ENTIRE history" | 0 na janela (clones: Archive in Minutes 33 k, Civilizations 819, Classified Atlas 1 k) | — |
- **O que puxa não é "GRU": é o caso de pessoa com identidade falsa hispano-americana** (joyera peruana 675 k; periodista español 298 k; "vivieron 20 años como…" 19 k; CNN Buenos Aires 374 k em 2025). "GRU (Inteligencia Militar)" genérico: 0,07×.
- **Colisão com o nosso título:** "El Empresario Uruguayo que Espiaba para Moscú \| Expedientes Secretos del GRU" — nenhum título do tema tem "uruguayo"; a parte "Secretos"/"Operaciones Secretas" é do Mossad/FrontAtlas (outro tema). A estrutura "[pessoa + papel] + que + verbo" é comum e boa (Sorge, Garbo, Fuchs). Não há colisão literal.

### 3d. Thumbs GRU/espiões (30)
| elemento | n/30 |
|---|---|
| **Foto de rosto do espião em preto e branco/sépia, grande, com 1–3 palavras em inglês** ("GENIUS", "KGB ASSASSIN", "STALIN'S BEST SPY", "BURNT ALIVE", "THE TRAITOR INSIDE") | 11 |
| Rostos recortados + emblema dourado do GRU + bandeiras (Armapedia, 5) | 5 |
| Chapéu/trench em sombra, título dourado em es ("EL ESPÍA DE STALIN", "EL ESPAÑOL QUE ENGAÑÓ A HITLER" — Archivo Desclasificado) | 3 |
| Cena de época gerada por IA + palavra-chave | 6 |
| **Ilustração em tinta/flat** | **1 (a nossa)** |
- Alto ×insc: Christo (foto noturna + rosto circulado em vermelho, 14,8×), Sorge (silhueta + "EL ESPÍA DE STALIN", 16×), Garbo ESPIA INFILTRADO (retrato + bandeira britânica/cruz alemã, 24,9×), SMERSH (cena + texto russo grande, 20,7×).
- A nossa 015 no ar (ilustração dos 2 personagens + "GRU" gigante + selo "GULAG") é **a única ilustrada e sem rosto real**; o tema "empresário uruguaio" não aparece (sem "URUGUAY", sem bandeira, sem rosto), e o selo "GULAG" não casa com o título.

## 4. Ganchos (hooks) que funcionam no tema (transcrições da manada, primeiros ~10 s)
**Yakuza**
- **Te lo Pinto 1,27 mi (es):** "El camino para ser respetado en la yakuza empieza siendo tratado como basura… no empiezas con catanas ni pistolas, sino con algo humillante: tu vida como Coboon" (promessa de hierarquia + humilhação, 0:00–0:13).
- **Rastros 196 k (es):** cena datada com ação: "En 1657, en Edo, un hombre entró solo en la casa de su enemigo…" (anedota-faca em 0:01–0:10).
- **VICE Asia 7,8 mi (en, 2021):** ex-membro de gangue em primeira pessoa: "violence has always been part of my life".
- **Insider 9,3 mi (en, 2022):** ex-yakuza com 11 prisões explica "como o crime funciona" (voz de insider).
- **Era Span (clone do nosso título, 46 views):** "Existe una mafia que tuvo oficinas con su nombre en la puerta, repartía tarjetas y publicaba revistas para fans" — **é o mesmo ângulo do nosso 014**, então o ângulo "legal/escritório" já está queimado no hook.
- Promessas por tema nos títulos grandes: hierarquia/rituais (rangos), "entrar no território", mulheres, o fim/aposentadoria, "por que não expandiu". **Dedo cortado (yubitsume) e irezumi aparecem como imagem, não como pergunta**; o dedo cortado está em thumbs só do Insider e do ARTE (fora da janela/baixo ×).
**GRU / espião**
- **Christo / Armapedia joyera (en/es):** "El 15 de septiembre de 2018, una mujer supuestamente de origen peruano abordó un vuelo de Nápoles a Moscú y dejó atrás su negocio, amigos…" — data + gesto + "nadie reparó".
- **Armapedia periodista:** "En la madrugada del 28 de febrero de 2022 este hombre fue capturado en la frontera…".
- **CNN / LeanRiccio:** "Sus padres le revelaron a 10.000 m de altura que no eran argentinos, sino espías rusos" (revelação íntima; família).
- **Penkovsky (ESPIA INFILTRADO):** "Sobre la mesa hay dos cosas: una foto aérea… y un manual de misil" (objeto + mesa).
- O "GRU genérico" (Armapedia 29155, Task & Purpose) abre com definição de unidade; rende ×0,07 e 0,0x.

## 5. Dossier: rodaram × não rodaram (`mosaico-dossier.jpg`, 30/11/2026)
| views | vídeo | título | thumb (padrão) |
|---|---|---|---|
| 49.005 | 004 Cosa Nostra | TODA la historia de la Cosa Nostra en 15 minutos | mãos segurando santinho em chamas + "COSA NOSTRA" + selo TRAIDOR |
| 13.512 | 005 KGB (v2) | La historia COMPLETA de la KGB en 14 minutos | objeto (bengala-guarda-chuva) + "KGB" + SIN CULPABLE |
| 9.542 | 007 SS | TODA la historia de las SS en 14 minutos | personagem + "LAS SS 1925–1945" + faixa LA ORDEN NEGRA |
| 3.024 | 009 Gestapo | GESTAPO: La policía secreta de Hitler… | casaco de couro + "GESTAPO" + selo LA PAZ 1983 |
| 1.567 | 008 Inquisición | TODA la historia de la Inquisición | monge + selo 1478–1834 |
| 1.293 / 584 / 512 | FBI / Mossad / Masones | TODA / COMPLETA… | objeto + sigla |
| 423 | 015 GRU | El Empresario Uruguayo… \| Expedientes Secretos del GRU | personagens + "GRU" + selo GULAG |
| 362 / 307 / 208 / 192 / 135 | CIA / Medellín / Núremberg / MI6 / Templarios | | |
| 229 | 014 Yakuza | YAKUZA: TODA la historia de la mafia japonesa en 13 minutos | costas tatuadas escuras + "YAKUZA" + ¿LEGAL? |
- **Quem rodou** = organização **conhecida por nome em 1 palavra** (Cosa Nostra, KGB, SS, Gestapo, Inquisición); thumb = objeto/personagem + **a palavra enorme** + selo de 1–2 palavras com **emoção/gancho** (TRAIDOR, SIN CULPABLE). Os 5 melhores têm o nome como a maior peça, em preto sobre fundo creme/claro.
- **Quem não rodou** = nome menos conhecido ou "caso" (GRU, Yakuza, Templarios, MI6 caso, Núremberg). Yakuza e GRU também têm as **thumbs mais diferentes do padrão**: Yakuza é a única preta/escura, GRU a única com personagens sem o nome do tema reconhecível (o selo diz GULAG).
- Yakuza 7.913 impressões / CTR 1,3% e GRU 5.153 / 2,15% (números do brief); 014 com retenção 28,5% (62% aos 0:48) — a queda de retenção é do conteúdo/hook, não da embalagem.

## Arquivos
`dados/` (buscas brutas `.jsonl`, `meta-*.jsonl` com data/inscritos, `tabela-yakuza|gru.{md,json}`, `dossier-views.psv`), `thumbs/`, mosaicos.
