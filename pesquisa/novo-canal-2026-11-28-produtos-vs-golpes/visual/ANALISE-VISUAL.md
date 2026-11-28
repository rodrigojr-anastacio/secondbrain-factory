# Pulled From Shelves: análise do visual dos modelos e do que dá para replicar (28/11/2026)

Análise de **custo US$ 0**: não houve geração nem download novo. A única chamada externa foi um `yt-dlp --print` (só metadados, via WARP) para identificar o canal do `bEzHN6CNrIo`.
**Material:** contact sheets (hook de 0 a 90 s a cada 2 s; vídeo inteiro a cada 15 s, só a p1 de cada), 20 quadros por vídeo (abri 6 em tamanho cheio), `cortes.csv` e as transcrições em `../anexos/transcricoes/`.
**Comparativo:** `comparativo-modelos.jpg` (6 quadros lado a lado).

| ID | Canal | Vídeo | Views | Duração |
|---|---|---|---|---|
| `PZxGZWeoNXE` | ToyAutopsy | Deadliest Squishy & Fidget Toys | 1,09 mi | 16:46 |
| `ot51FtzLbK8` | ToyAutopsy | Deadliest 90s Toys | 187 mil | 17:08 |
| `3Ika6QR1TPE` | Steve Talks Food | Deadliest Candy | 6,0 mi | 14:12 |
| `30jxZ2CMUHc` | Steve Talks Food | Deadliest Snacks | 2,8 mi | 19:20 |
| `bEzHN6CNrIo` | Crunchy History (originador) | Most Dangerous Toys for Children Ever Made | 166 mil | 24:18 |

**Graus de certeza:** **[O]** = vi no quadro (com o tempo); **[C]** = contagem minha sobre a amostra de 15 s (±10 p.p., porque é amostragem); **[E]** = inferência; **[H]** = hipótese sem prova.
**Limite principal:** só tenho **quadros parados**. Movimento, música e SFX são deduzidos de quadros vizinhos (de 2 em 2 s) e do texto do áudio, não vistos nem ouvidos. Onde isso pesa, digo.

---

## 0. Resposta curta
1. **O que o Rodrigo chamou de "animação" quase nunca é animação de personagem.** É **motion graphics 2D vetorial** (objetos chapados que entram, crescem, explodem, balançam), rótulos que "pulam", contadores, texto datilografado e cenários cartoon. Tudo dentro de um **cenário/moldura que não para de se mexer**. [E, alta]
2. **As "imagens/vídeos reais" do ToyAutopsy são, em sua maioria, vídeo de terceiros:** YouTubers ("Source: Puzzle Spoilers, 2022", 00:27), telejornal ("Source: WWLP-22News, July 2017", 05:57), comercial antigo ("Source: Furby commercial, 1998", 90s 00:21). Ocupam **~35–40% do tempo** [C] e vivem de fair use. **Isso não dá para copiar.**
3. **O Steve Talks Food é outra receita:** um **apresentador real na câmera** em 32–42% do tempo [C], com legenda palavra a palavra, alternado com motion graphics chapados e fotos (Wikimedia com crédito). Vídeo de terceiros só aparece pontualmente (MythBusters, 00:54–01:04).
4. **Dá para chegar a ~65–70% do "feel" do ToyAutopsy** com o Remotion (biblioteca de componentes) + Codex (cenários e objetos chapados) + material público (CPSC, NARA, Federal Register). A diferença está nos **20–30% de vídeo real em movimento**: o caminho é vídeo IA image-to-video (~US$ 0,25–0,50 por clipe de 5 s **[E, conferir preço no fal]**) e filme público.

---

## 1. Gramática visual de cada modelo

### 1.1 ToyAutopsy (o mais próximo do que queremos)
**Distribuição do tempo** [C, 57 quadros de 15 em 15 s do `PZxGZWeoNXE`; o `ot51` dá parecido]:

| Tipo de plano | % | Exemplos (mm:ss) |
|---|---|---|
| Vídeo real de terceiros (YouTuber/mãos manuseando o produto, produto em uso) | ~23% | 00:15–00:45 (mãos com o labirinto de mercúrio), 01:45, 05:30, 09:30, 13:15 |
| Telejornal / clipe de TV / YouTuber falando | ~5% | 01:30 (YouTuber de webcam), 03:00 (NBC), 06:00 (âncora) |
| Arquivo P&B e VHS (comercial antigo) dentro de uma TV retrô | ~9% | 03:30, 04:15, 07:15, 12:30; 90s: 00:21 (Furby 1998), 05:15 |
| Foto real (produto, prédio, pessoa) em polaroid com legenda manuscrita | ~12% | 00:00, 05:15, 08:15 ("A PARKING LOT"), 08:30 |
| Ilustração vetorial chapada (cenários e objetos) | ~18% | 02:30, 06:30 ("35 TONS"), 08:00 ("A MOUNTAIN OF FLUBBER"), 13:30 |
| Motion graphics de dado (cartão do item, contador, blueprint, mapa, ranking) | ~21% | 01:00 (cartão "10 TARGET FIDGET SPINNERS"), 01:15 ("33,000 / LIMIT: 100"), 07:45 ("1,600 REPORTS"), 10:15 (blueprint), 11:15 (mapa) |
| Documento / manchete / processo com marca-texto | ~12% | 02:00, 05:00 (benzeno grifado), 10:45, 13:00 ("U.S. v. 50,000 Cardboard Boxes") |

- **Assinatura do canal [O]:**
  - O fundo é sempre um **cenário cartoon temático** com o vídeo ou a foto por cima: sala retrô com TV de tubo (00:02, 03:30), laboratório com prateleiras de frascos (00:32), loja de brinquedos (90s 00:21), padrão anos 90 estilo Memphis (90s 00:15, 03:00), cidade à noite vista da janela (90s 08:45, 09:15).
  - **Moldura em cima de moldura:** polaroid com fita adesiva, TV retrô, ficha de colecionador, pasta de arquivo.
- **Como mostram cada produto [O]:**
  - **Cartão do item** em estilo embalagem de brinquedo: número enorme + nome + ano + selo de aviso ("11 MERCURY MAZE · 1970s · DON'T DROP IT", 00:16; "2 CLACKERS", 11:30; 90s "2 REALISTIC TOY GUNS", 12:45).
  - Depois vem o produto real em vídeo nas mãos de alguém (00:20–00:38), o diagrama "blueprint" de como machuca (00:48, 10:15, 12:00), a evidência (eBay "$20", 00:56; manchete, 01:24) e a consequência (contador, lei).
  - **Selo fixo do item** no canto superior esquerdo ("No. 11 MERCURY MAZE", quadro 00:27) e um letreiro correndo no topo ("FIDGET TOYS SQUISHY…", 00:27).
- **Hook (0–15 s) [O]:**
  - 00:00: arquivo P&B dentro da TV.
  - 00:02: clackers vetoriais balançando na sala ("IN PEOPLE'S FACES").
  - 00:04: squishy vetorial + texto datilografado.
  - 00:06–00:08: foto em polaroid + "BURN CENTERS right now".
  - 00:10–00:12: **cartela-título** ("THE DEADLIEST SQUISHY & FIDGET TOYS EVER SOLD") com mascote squishy de carinha.
  - 00:14: "BUT FIRST…" sobre vídeo de mercúrio escorrendo.
  - 00:16: cartão do item 11.
  - Ou seja: **cada extremo do hook ganha 1 plano próprio** e a cartela-título entra no 10º segundo. Ritmo: 20/min (Squishy) e 40/min (90s) nos primeiros 15 s.
- **Ritmo [O, `cortes.csv`]:**
  - Squishy: 409 cortes, mediana de 2,33 s, 24,4/min, constante do início ao fim (15–60 s: 25/min; 3–10 min: 25/min). Só 4 planos ≥ 6 s.
  - 90s: 22,4/min, mediana de 2,27 s.
  - O detector só conta troca de cena. As entradas de rótulo dentro do plano não contam, então **a sensação é de algo novo a cada ~1 s** [E].
- **Texto na tela [O]:**
  - Rótulos curtos de 2–4 palavras em caixa colorida inclinada ("REAL MERCURY", "THIS IS IT", "SILVER BLOB", "MADE OF MERCURY", 01:02).
  - Legendas manuscritas na polaroid ("TILT IT / AROUND", 00:27).
  - Máquina de escrever para narrativa e pessoas ("her five-year-old almost didn't make it", 11:00; 90s "Jeff White is sent to prison", 09:15).
  - Números grandes com contador ("3,206,104 TUBES", 04:00; "236 TIMES THE LIMIT", 02:00).
  - **Crédito da fonte em tela, pequeno, no canto inferior direito** em todo clipe ("Source: …").
- **Transições [E, média]:** corte seco, ou o objeto troca dentro do mesmo cenário (00:42 → 00:44: as duas polaroids continuam e entram ✓/✗). Não vi transição vistosa.
- **Paleta [O]:** cores saturadas de brinquedo (magenta, ciano, amarelo, roxo), vermelho nos selos e azul "blueprint" nos diagramas. Squishy é mais quente (madeira, laranja); 90s é mais neon/Memphis.
- **Música/SFX [H]:** não ouvi. Pelo tipo de edição (rótulo que pula, ✓/✗, contador), quase certamente há "pop/whoosh/ding" a cada rótulo e trilha leve de fundo. Confirmar ouvindo 30 s.

### 1.2 Steve Talks Food
**Distribuição do tempo** [C]:

| Tipo | Candy (57 quadros) | Snacks (60 quadros) |
|---|---|---|
| Apresentador real na câmera (meio corpo, microfone, luz de LED roxa) com legenda palavra a palavra (palavra-chave em amarelo) e anotação manuscrita animada ao lado | **42%** | **32%** |
| Motion graphics chapados: cartão "#N" vermelho com fita zebrada, mapa com pino, linha do tempo, barra de dado, ícones vetoriais, "NEXT UP ?" | 39% | 38% |
| Foto real em polaroid/ficha de processo ("THE LAWSUIT · FILED BY · AGAINST"), produto ou lugar | 10% | 30% |
| Manchete recriada (cartão branco: veículo + data + título com marca-texto) | 7% | (dentro dos motion) |
| Clipe de terceiros | ~2% (MythBusters 00:54–01:04, "Video: MythBusters (Discovery) via YouTube Shorts") | ~2% (vídeo viral, 00:45) |

- **Hook [O, Candy]:**
  - 00:00–00:04: um ícone vetorial por extremo (pacote "STONEY PATCH" + bebê vetorial "TODDLERS" + "GOT HIGH"; boca vetorial com "BURNED A HOLE").
  - 00:06–00:08: fita zebrada + "THE DEADLIEST CANDY EVER SOLD".
  - 00:10–00:12: "#1 WONKA EVERLASTING GOBSTOPPER 2003".
  - 00:14: foto do produto.
  - 00:16: **o apresentador entra**.
  - Ritmo: 36/min nos primeiros 15 s; depois 20/min até 1 min e **~10/min no resto** (o rosto segura o plano).
- **Mecanismo explicado em vetor animado [O]:**
  - Camadas do gobstopper crescendo (00:24–00:28) e o caso Starke (FL) com o Estado que acende no mapa (00:34–00:42).
  - Ciclo geladeira → sol → geladeira (00:44–00:50) e o gobstopper que racha e solta "SCALDING LIQUID SUGAR" (01:12–01:18).
  - Ficha do processo com carimbo "SETTLED" (01:20–01:24).
- **Fotos com crédito em tela [O]:** "Photo: Antarctic96 / Wikimedia Commons, CC BY-SA 3.0" (Snacks 01:57). Ele usa Commons e credita.
- **Paleta [O]:** fundo vinho/carvão escuro, vermelho, amarelo, branco, fita zebrada amarelo/preto, e creme nas explicações.
- **Lição [E, alta]:** metade da retenção do Steve é **pessoa na câmera**. Não temos isso; o nosso modelo de edição é o ToyAutopsy.

### 1.3 Crunchy History (originador; o pobre da turma)
- **[O]** Fundo **branco**, fotos achadas na web (produto, notícia, família), recortes de banco ("homem pensativo", 00:10), logos (CPSC 01:02, Galoob 01:26, Mattel/Hasbro 10:30), legenda grande palavra a palavra embaixo e capítulo no canto superior esquerdo ("LAWN DARTS - JARTS").
- **[C]** ~85–90% são fotos paradas que "pulam" na tela (pop-in) e ~10% são clipes (hoverboard pegando fogo, 14:15).
- **Ritmo [O]:** 5/min de troca de cena, mas é ilusão do detector, porque os pop-ins em fundo branco não contam [E].
- **Lição [E]:** tem 166 mil views mesmo com visual de slideshow. O tema carrega muito; o visual do ToyAutopsy é o diferencial de quem entra agora.

---

## 2. O que é animação de verdade (a dúvida do Rodrigo)

| Categoria | Existe nos modelos? | Onde (mm:ss) | Certeza |
|---|---|---|---|
| **Animação quadro a quadro / personagem animado** (anda, fala, expressão muda) | **Praticamente não.** O mais perto são mascotes e bonecos vetoriais (squishy de carinha 00:10, bebê vetorial do Steve 00:02, ursinho 90s 09:00) que no máximo balançam ou piscam | ToyAutopsy 00:10; Steve Candy 00:02 | média (só quadros parados) |
| **Objeto vetorial animado por keyframes** (balança, cresce, racha, explode, gota que corre: "animação" de After Effects) | **Sim, muito.** É o que parece "animação" | Clackers balançando com raios (ToyAutopsy 11:45, 00:02), gotas de mercúrio (00:32–00:36), camadas do gobstopper (Steve 00:24–00:28, 01:12–01:18), ✓/✗ entrando (ToyAutopsy 00:44), água/gel correndo (14:30) | alta |
| **Motion graphics de informação** (cartão, contador, barra, mapa que acende, linha do tempo, letreiro, marca-texto, máquina de escrever) | **Sim, o tempo todo** | ToyAutopsy 01:00, 01:15, 04:00, 07:45, 08:45; Steve 00:34–00:42, 05:30, 06:00 | alta |
| **Imagem parada com movimento** (pan/zoom, polaroid que entra girando, parallax do cenário) | Sim, nas fotos e nos cenários | Polaroids (ToyAutopsy 00:27, 05:15; Steve Snacks 01:57) | média-alta |
| **Vídeo real** | Sim: ToyAutopsy ~35–40% (terceiros); Steve 32–42% (o próprio rosto) + ~2% de terceiros | ver §1 | alta |

**Conclusão [E, alta]:** o "bastante animação" é **edição de motion design densa**: cenário cartoon + rótulos que pulam + objetos vetoriais com keyframes + vídeo real dentro de molduras. Animação de personagem de verdade **não é o que segura esses vídeos**. Isso é boa notícia: o Remotion faz tudo isso com código (SVG/CSS animado), sem gerador de vídeo.

---

## 3. Replicabilidade, item por item

| Item | Nível | Como, na nossa fábrica | Custo |
|---|---|---|---|
| Foto em polaroid/TV/ficha com Ken Burns, legenda curta, ficha de data e lugar | **Fácil (já fazemos)** | `KenBurns`, `Ficha`, `DocGrifo` do lugares-guerra-en; trocar a pele | US$ 0 |
| Documento/manchete/processo com marca-texto | **Fácil** | `DocGrifo` (lugares-guerra-en), sobre página real do Federal Register / release da CPSC | US$ 0 |
| Contadores, mapas que acendem, linha do tempo "sold → incident → law" | **Fácil** | `Número`, `Mapa2D`, `EntaoAgora` | US$ 0 |
| Ritmo de 22–25 trocas/min, hook a 30–40/min | **Fácil** | o dossie-es já roda 15–20/min; é storyboard mais denso (~400 planos/vídeo) | US$ 0 |
| **Cartão do item** (número + nome + ano + selo de aviso), selo fixo no canto, letreiro correndo | **Possível com esforço** | componentes novos no Remotion (~1 job de dev) | US$ 0 |
| **Cenários cartoon temáticos** (sala retrô, loja, laboratório, padrão anos 80) | **Possível com esforço** | Codex gera o fundo chapado sem texto (US$ 0); parallax de 2–3 camadas gerando o fundo e os objetos separados | US$ 0 |
| **Objetos vetoriais animados** (dardo caindo, clackers batendo, rachadura, fumaça) | **Possível com esforço** | objeto do Codex em fundo liso → recorte → keyframes no Remotion (rotação, escala, mola, partículas). Para forma simples, SVG à mão no código | US$ 0 |
| Blueprint "como machuca" | **Possível com esforço** | SVG desenhado em código, linhas que se traçam (estilo dos rótulos de mapa) | US$ 0 |
| SFX (pop/whoosh/ding) e trilha leve | **Possível com esforço** | biblioteca CC0 (o dossie-es já usa SFX nas transições); conferir licença | US$ 0 |
| **Vídeo "de mãos com o produto"** (o que mais passa sensação de real) | **Possível pagando** | image-to-video a partir de still do Codex do produto **genérico** (Kling/Seedance/Wan no fal) | **~US$ 0,25–0,50 por clipe de 5 s [E, conferir no fal antes]**; 15–25 clipes/vídeo ≈ US$ 5–10. Rótulo "AI RECREATION" pequeno para não parecer prova |
| Filme de arquivo real (anos 50–80) | **Possível com triagem** | NARA (cópia do governo), PSAs e vídeos da **CPSC** (obra federal, em regra domínio público **[E, conferir cada um]**), FedFlix no archive.org | US$ 0; risco de Content ID em reupload de terceiros |
| Banco gratuito (Pexels/Pixabay: crianças no quintal, gramado, pronto-socorro) | **Possível, com cuidado** | licença permite uso comercial sem crédito; risco de **Content ID de uploader** e de pessoa reconhecível; só para planos genéricos, nunca como "a vítima" | US$ 0 |
| Wikimedia Commons | **Possível** | PD/CC0 livre; **CC BY** com crédito; **CC BY-SA não** (regra da fábrica no lugares-guerra-en; o Steve usa, nós não) | US$ 0 |
| **Clipe de telejornal, YouTuber, comercial de marca, MythBusters** | **Não replicável (arriscado)** | é ~40% do ToyAutopsy; claim/strike, fair use que não queremos testar num canal novo; já decidido no relatório §8 | — |
| **Apresentador na câmera** (Steve) | **Não replicável** | o Rodrigo não aparece; avatar IA não convence e é arriscado (política de conteúdo sintético) | — |
| Embalagem/logo real em destaque (NeeDoh, Target, Wonka) | **Arriscado, evitar** | produto **genérico** do Codex + foto oficial de recall da CPSC (que mostra o produto real como prova) | — |
| Foto de vítima / família (Crunchy 00:48–00:58) | **Não** | direito de imagem + política "nada apelativo"; usar objeto/lugar/documento | — |

**Fontes legais, com o risco [E, média; conferir arquivo por arquivo e registrar em `licencas.md` como o lugares-guerra-en]:**
- **CPSC** (cpsc.gov: releases de recall, fotos de recall, vídeos/PSAs; o canal oficial no YouTube publica PSAs):
  - obra do governo federal costuma ser domínio público;
  - **mas a foto de recall muitas vezes vem da empresa**: creditar "Photo: CPSC" na descrição e usar só como prova.
- **FDA** (fotos de produto apreendido, avisos) e o **Federal Register** (texto da proibição): domínio público.
- **NARA / FedFlix**: filmes do governo; confira "Unrestricted".
- **Prelinger** (archive.org): em geral PD, mas **há cópias com dono reclamando Content ID**. A regra da fábrica já é "nunca cópias Prelinger com dono": usar só com checagem.
- **Comercial de brinquedo antigo no archive.org**: **não** é livre (marca e direito da empresa). Fora.
- **Pexels/Pixabay**: só planos genéricos; guardar a página da licença no dia do download.

---

## 4. Nota honesta

| Contra quem | Quanto do visual alcançamos | Por quê |
|---|---|---|
| Crunchy History | **110%** (passamos) | slideshow em fundo branco; já fazemos melhor |
| Steve Talks Food | **~55%** | os motion graphics chapados dão 100%; falta o rosto (32–42% do tempo), que é insubstituível |
| ToyAutopsy | **~65–70%** com biblioteca nova + vídeo IA; **~50–55%** só com stills + motion | falta o vídeo real de terceiros (~35–40%); o resto é copiável em código |

**O que faria a diferença, em ordem [E]:**
1. **Biblioteca "PFS" no Remotion** (cartão do item, polaroid, TV retrô, selo fixo, letreiro, rótulo que pula, ✓/✗, contador, blueprint, SFX amarrado ao rótulo). Isso entrega a sensação de "tudo se mexe".
2. **Cenários cartoon por década** gerados no Codex (anos 50/60/70/80), cada vídeo com 2–3 cenários fixos. É a assinatura do ToyAutopsy, e é barata.
3. **Movimento real a cada ~10–15 s:** 1 filme público (CPSC/NARA) ou 1 clipe IA de mãos/produto. Sem isso, o vídeo fica "animação de PowerPoint bonita".
4. **Ritmo:** 22–25 trocas/min do começo ao fim (não só no hook).

---

## 5. Plano da amostra de 45 s: "Lawn Darts" (item de "80s Toys")
**Fatos a conferir na pesquisa antes do roteiro [E]:**
- proibição da venda pela CPSC em **dez/1988**, depois da morte de uma menina de 7 anos em Riverside (CA) em **1987**;
- regra anterior de **1970** (só venda "para adultos", fora das lojas de brinquedo);
- ~6.000–7.000 idas ao pronto-socorro entre 1978 e 1988 (número do Crunchy, 00:36–00:42: confirmar na CPSC);
- o pai da vítima pressionou pela proibição.

Hook dos modelos já decidido no relatório §12; aqui é **um item** (não o hook do vídeo).

**Narração** (~115 palavras em en, voz Fish, ~45 s): "Number 8. If you grew up in the 80s, you might remember these… [objeto familiar] → caso → mecanismo em 1 frase → o que mudou (1988) → ponte 'But while lawn darts were finally gone…'".

| # | Tempo | Plano | Fonte | Igual ao modelo / nosso |
|---|---|---|---|---|
| 1 | 0,0–2,0 | **Cartão do item** "8 · LAWN DARTS · 1970s–1988 · selo DON'T THROW UP" entrando com mola sobre cenário "quintal suburbano anos 80" | Codex (cenário) + Remotion (cartão) | igual (cartão do ToyAutopsy 00:16) / cenário nosso |
| 2 | 2,0–4,5 | Dardo genérico (sem marca) girando no ar em loop e cravando na grama, com rótulo "1/2 POUND · STEEL TIP" | Codex (objeto recortado) + keyframes Remotion | igual (objeto vetorial animado) |
| 3 | 4,5–7,5 | **Clipe IA**: mãos de adulto segurando um dardo genérico, luz de fim de tarde, rótulo pequeno "AI RECREATION" | still Codex → image-to-video 5 s | igual em função (vídeo das mãos, 00:20) / fonte nossa |
| 4 | 7,5–10,0 | Polaroid "1970s" com família jogando no gramado (silhuetas de longe), legenda manuscrita "BACKYARD FUN" | Codex (estilo foto de época, sem rosto) | igual (polaroid) |
| 5 | 10,0–13,0 | **Blueprint**: arco de lançamento → queda → ponta; linhas se traçando, "falls tip-first" | SVG no Remotion | igual (blueprint 00:48) |
| 6 | 13,0–16,0 | Contador "6,700 ER VISITS" + "1978–1988" | Remotion `Número` | igual |
| 7 | 16,0–19,0 | Mapa dos EUA com a Califórnia acendendo, pino "RIVERSIDE · 1987" | Remotion `Mapa2D` | igual (Steve 00:34–00:42) |
| 8 | 19,0–23,0 | Máquina de escrever sobre a cidade à noite: "a 7-year-old girl was playing in her own yard." Sem foto da vítima | Codex (cenário) + Remotion | igual (ToyAutopsy 11:00) / sem vítima: nosso |
| 9 | 23,0–26,0 | Dardo de frente com o brilho da ponta, rótulo "NO SAFETY STANDARD" (segundo dardo genérico, sem sangue) | Codex + keyframes | igual |
| 10 | 26,0–30,0 | **Filme público**: PSA/vídeo da CPSC sobre lawn darts, ou plano de quintal do banco (Pexels) se não houver PD | CPSC (conferir PD) / Pexels | parecido (filme real dentro da TV retrô) |
| 11 | 30,0–35,0 | **O que mudou** (o eixo nosso): página do Federal Register/release da CPSC de dez/1988 com marca-texto na frase da proibição + carimbo "BANNED · DEC 1988" | domínio público + `DocGrifo` | **nosso** (o modelo raramente fecha na lei) |
| 12 | 35,0–39,0 | Linha do tempo "SOLD 1950s → LIMITED 1970 → BANNED 1988 → still on eBay?" | Remotion `EntaoAgora`/linha do tempo | **nosso** |
| 13 | 39,0–42,0 | Grade de dardos com ✗ vermelho entrando um a um | Codex + Remotion | igual (✓/✗, 00:44) |
| 14 | 42,0–45,0 | Ponte: o próximo item aparece como silhueta "?" sob a fita, "NEXT UP" | Remotion | igual (Steve "NEXT UP ?") |

- **Ritmo:** 14 planos + ~10 rótulos internos ≈ 19 trocas/min de cena e algo novo a cada ~1,5–2 s (meta ToyAutopsy).
- **Composição:** 1 clipe IA, 1 filme real, 4–5 stills do Codex, o resto em código.
- **Custo estimado [E]:**
  - Codex: US$ 0;
  - Fish (45 s): ~US$ 0,05;
  - clipe IA: ~US$ 0,25–0,50 (2 clipes, para ter opção: ≤ US$ 1);
  - render no Runpod: ~US$ 0,05.
  - **Total ≤ US$ 1,10.** Sem o clipe IA (variante B para comparar), ~US$ 0,10.
- **Pré-requisito:** 1 job de dev para os componentes novos (cartão do item, polaroid/TV retrô, letreiro, rótulo com SFX, blueprint), reaproveitando o Remotion do lugares-guerra-en.
- **Sugestão:** produzir **A (com clipe IA) × B (sem)** para o Rodrigo ver se o vídeo IA vale o custo.
