# 011 Templarios · reembalagem para REPOST · 12/12/2026

Vídeo: `canais/dossie-es/videos/011-templarios` · `youtube.videos.id = 49` · no ar como **YKZ-ZPk5TNM** desde 20/11/2026 · 759 s (12:39).
O Rodrigo deixa o vídeo atual **não listado** e sobe o **mesmo arquivo** com título e thumb novos (3 pares A/B/C no "Testar e comparar"). Nada no vídeo muda: toda promessa abaixo está paga com timestamp da `out/legendas.srt`.

Arquivos desta pasta: `thumb-A.jpg`, `thumb-B.jpg`, `thumb-C.jpg` (1280×720, sem metadado de IA) · `PRANCHA.jpg` (3 grandes com título + faixa a 168×94) · `mosaico-168.jpg` + `mosaico-168-legenda.md` (as 3 entre 8 reais do tema) · `youtube-repost.txt` (títulos, descrição sem a HQ, capítulos idênticos, tags) · `variantes.json` · `thumb-cenas.json` + `bases/` (bases Codex A e C; base B gerada em código por `mapa.py`) · `dados/` (buscas yt-dlp e medianas de 12/12).

## 1. O que o vídeo realmente cobre (SCRIPT.md + legendas.srt)
Não é "toda a história dos templários" neutra: é a história da ordem **contada a partir da Península Ibérica (Coroa de Aragão)**, com o arco geral só como moldura.
- Geral (≈ 2,5 min de 12:39): origem em Jerusalém e regra de Troyes (0:36–1:17); prisão na França e bula papal (6:03–6:30); Chinon, dissolução em Vienne e Molay na fogueira (7:39–8:54).
- Ibérico (≈ 9 min): Ramón Berenguer III entra na ordem (1:23); testamento de Alfonso I e o castelo de Monzón (2:06–2:56); Calatrava (2:57–3:44); Jaime I criado em Monzón (3:45–4:45); Mallorca e Valência (4:46–5:33); Jaime II manda prender, os templários se trancam nos castelos, cerco de Monzón e Miravet (5:38–7:38); Salamanca e Tarragona os declaram inocentes (8:07; 8:37–8:41); Montesa e Peñíscola/papa Luna (9:05–10:43); a herdeira portuguesa leva a cruz ao Brasil (10:44–11:46); fecho "En Francia… una hoguera. En Aragón… un asedio, un juicio y un reparto de castillos" (12:10–12:25).
- O hook diz literalmente "Esta es TODA la historia de los Templarios. Y de cómo terminó en Aragón." (0:31). **Por isso os 3 títulos dizem "templarios" + "España"**: amplo e famoso, mas honesto sobre o recorte. Nenhum promete "toda la historia de los templarios" sem o recorte.

## 2. Histórico do vídeo (o que já teve e os números)
| quando | título | thumb | resultado |
|---|---|---|---|
| 20/11 (no ar) | A "Cómo los templarios criaron a un rey… y su nieto los asedió" | A `objeto-simbolo`: coroa de menino sobre o manto dobrado, "TEMPLARIOS" + sello HUÉRFANO | título principal no ar |
| idem (A/B) | B "TEMPLARIOS: declarados inocentes cuando la orden ya no existía" | B `documento-evidencia`: sentença com selos, "TARRAGONA" | sem vencedor registrado |
| idem (A/B) | C "Monzón, 1309: los últimos templarios en armas" | C `cena-acao`: trabuco contra a lua, "¿HEREJES?" | sem vencedor registrado |

- Números (`pesquisa/miner-dossie-es-2026-12-11/nossos-videos.csv`, 11/12): **669 impressões** em 3 semanas (559 nos 7 primeiros dias), CTR 3,89% (7 d: 4,29%), 140 views (contador hoje: 145), 55,6% assistido (422 s de 759), retenção aos 60 s ~71%; tráfego: navegação 40%, sugeridos 20%, canal 14%, busca 5,7%. Studio: 455 → 575 impressões entre 24/11 e 28/11 (`nossos-studio-snapshots.csv`).
- `youtube.embalagem_variantes` (id 28–30): os 3 pares acima, **vencedora e share vazios**. `youtube.reembalagem`: nenhuma linha para o vídeo.
- Leitura [I]: o vídeo segura quem entra (55,6% assistido é dos melhores do canal), mas quase ninguém o viu: o YouTube mostrou 669 vezes. A mineração liga isso ao **título-recorte** (Templarios e MI6 foram os de menos impressões, 669 e 570, contra 5–6 mil dos vizinhos da máfia; RELATORIO §1.5) e à regra que saiu dela: **nome famoso e amplo na frente** (A/B Inquisición A 50,8% e Gestapo C 57,8%; nicho "| Documental" 1,98× vs 1,16×).
- **O que não repito:** nenhum dos 3 títulos antigos (paradoxo "criaron a un rey", "declarados inocentes", "Monzón, 1309") nem as 3 thumbs (coroa+manto, pergaminho com selos, trabuco+lua). Também ficam fora "TARRAGONA", "HUÉRFANO" e "¿HEREJES?" como texto. Só 1 das 3 antigas tinha o nome do tema escrito.

## 3. Evidência (medida; nada da cabeça)
Fontes: mineração de 11/12 (`videos-canais-12m.csv`, `vencedores.csv`, ×med = views ÷ mediana do canal) e yt-dlp via WARP em 12/12 (10 buscas, 161 vídeos únicos em `dados/busca-yt-dlp-2026-12-12.json`; medianas dos últimos ≤ 60 vídeos do canal em `dados/med-*.json`). `search.list` da API: zero.

**Colisões no tema:** "✅ La historia de los CABALLEROS TEMPLARIOS en 10 minutos" (Memorias de Pez, `texESpZIJDg`, 1,36 mi) e "Templarios: La Historia Completa de los Monjes Guerreros Más Temidos" (Imperios y Misterios, `texOJSfFH-Q`) → a fórmula "TODA/La historia (completa) de los templarios en N minutos" fica **fora**. "Los Templarios en España: El Imperio Secreto…" (`scxPjNurQkw`) e "El Secreto de los Templarios en España…" (`g2yfzIg6KA0`) usam "secreto/imperio" (aposto gasto, como já dizia a embalagem de 17/11): o nosso B abre igual ("Los templarios en España:") mas o aposto é outro, factual.

**Demanda do recorte "templarios + España" (para o título amplo e honesto):** `scxPjNurQkw` 97.092 · 20/07/2026 · 7,47× (Imperios y Misterios, med 13.000); `g2yfzIg6KA0` 22.599 · 12/07/2026 · 7,53× (Grandes Relatos, med 3.000); `fqVJa6dBYJA` "Los Caballeros Templarios (1119-1312) | Documental Histórico" 104.478 · 14/11/2025 · 16,85× (El Diario de Tutankamón, med 6.200).

### Padrões de título
| par | padrão | referências (id · views · data · ×med do canal) |
|---|---|---|
| A | **NOME: de A a B** (trajetória; o nosso vencedor Gestapo C "GESTAPO: del sótano de Berlín a Sudamérica", 57,8%) | `Eu-b8AhBnvw` "LOS ZETAS: DE SOLDADOS DE ÉLITE AL CÁRTEL…" 234.184 · 31/08/2026 · 29,13× (CÓDIGO OSCURO); `pB1nktC34_s` "Caza de nazis: de Núremberg a la fuga de Eichmann \| SLICE Iberia" 173.330 · 09/05/2026 · 16,93×; `qU0CKmiZKvk` "Napoleón en Rusia: de la invasión de 1812 al incendio de Moscú" 130.606 · 21/03/2026 · 12,76×; apoio `RrfD_fTnWpk` "CIA: de la Guerra Fría a la guerra contra el terror… \| Documental" 130.149 · 03/12/2026 · 3,12× (canal de 01/12). Fonte: `videos-canais-12m.csv`. |
| B | **NOME en lugar: aposto + "\| Documental"** (nome famoso + aposto descritivo; padrão dos canais pequenos que pegaram) | `scxPjNurQkw` "Los Templarios en España: …" 7,47× e `g2yfzIg6KA0` 7,53× (acima); `fqVJa6dBYJA` "…(1119-1312) \| Documental Histórico" 16,85×; `AzSw50JE94s` "Los Rosenberg: la historia completa de los espías atómicos \| Documental" 185.993 · 20/10/2026 · 10,82×; `mCLpf_FwLdk` "El Padrino: la historia real… \| Documental" 229.382 · 04/12/2026 · 6,42×. Nicho: subtítulo após "\|" 1,98× vs 1,16× (n = 254). |
| C | **Cómo + agente + verbo concreto + alvo** | `fEd3XjdeQGE` "Cómo una Agente del Mossad Cazó al Cerebro…" 278.229 · 20/12/2025 · 24,56× (Dossier Global); `auxFOGVrS4Q` "Cómo un francotirador del Mossad pasó 4 horas bajo el agua…" 394.963 · 29/04/2026 · 18,0× (Espía Real); `t3Ypr_Hvs9U` "Cómo los agentes del Mossad rescataron…" 321.320 · 30/04/2026 · 14,64×. Nicho: "Cómo…" no início 2,23× vs 1,29× (n = 68). |

### Padrões de thumb
| par | padrão | referências |
|---|---|---|
| A | `rosto-emocao` (cavaleiro templário em meio corpo + castelo + nome grande) = **o ícone do tema** | 8 de 8 thumbs reais do tema fazem isto (mosaico 1, 3, 5, 6, 8, 11): `fqVJa6dBYJA` 16,85×, `scxPjNurQkw` 7,47×, `g2yfzIg6KA0` 7,53×, `G7VYGchTvjs` 2.412.347 · 29/05/2026 · 15,17× (Mr Sticky, ex-Te lo Pinto, cavaleiros cartoon). Bíblia: "pôster de expediente" (personagem à esquerda + sigla + sello + aba) e regra do Rodrigo de 23/11 (ícone do tema prevalece sobre fugir do mosaico); 008 Inquisición A (monge + nome) ganhou com 50,8%. |
| B | `mapa-lugar` (forma do país reconhecível + nome) — evidência de nicho amplo (história em es) | Memorium `aRZhNjh7kVE` "La Historia Completa De México…" (mapa do México dominante) 1.265.380 · 30/07/2026 · 32,36×; `7hxGrXUJZ60` "Cómo Nació República Dominicana…" (mapa da ilha) 789.425 · 04/09/2026 · 20,19×; `0bUrJCGx_2s` "Cómo Nació Argentina…" (mapa + rosto) 418.872 · 18/07/2026 · 10,71×. Nosso: 019 A (mapa da Itália) liderava o seu A/B com 44,6% (parcial). Não existe no tema templários (0 de 8 no mosaico). |
| C | `conflito-xvy` (X contra Y frente a frente) — evidência de nicho amplo | `qRcT3yuqDok` "Mao contra Deng Xiaoping…" (2 rostos frente a frente) 221.426 · 14/03/2026 · 8,1× (SLICE Historia); `kl8R69HUtr0` "Röhm Contra Hitler" ("De amigos a rivales", 2 figuras) 347.329 · 23/05/2026 · 12,7×; `OPrIIjNL0gI` "CHAPITOS vs EL MAYO" (2 rostos) 92.350 · 07/01/2026 · 56,23×. **Adaptação declarada:** as refs usam 2 rostos; a nossa usa os 2 **símbolos** (coroa de Aragão × elmo templário), porque não há rosto conhecido de Jaime II e "rosto desconhecido ilustrado" já falhou no canal (`thumb.md`). Não existe no tema (0 de 8). |

## 4. Os 3 pares
Os 3 vendem a mesma promessa: **a história dos templários na Espanha, da origem ao fim sem fogueira** (servos dos reis → cercados e desarmados por eles). Nome do tema nas primeiras palavras do título **e** grande na thumb nas 3 (regra provisória de 04/12 da `thumb.md`).

### Par A · controle — `NOME: de A a B` + `rosto-emocao`
- **Título:** `TEMPLARIOS: de Jerusalén a los castillos de España` (50 caracteres; nome na 1ª palavra; o mais curto, como os vencedores Gestapo C/Inquisición A).
- **Thumb A** (`thumb-A.jpg`): cavaleiro templário de meio corpo à esquerda (~45% da largura, rosto ≥ 40% da altura), cota de malha, manto branco com a cruz vermelha grande, mãos no punho da espada, expressão dura e tensa olhando para a câmera; atrás, as ameias de um castelo num rochedo à noite; embaixo, à direita, as fogueiras do exército que cerca. Texto: "TEMPLARIOS" Bebas cor papel à direita + **sello vermelho "SITIADOS"** + aba "EXPEDIENTE Nº 011". 5 palavras: "cavaleiro templário cercado à noite".
- **Par:** o título dá a trajetória (Jerusalém → Espanha); a thumb mostra o fim dela (cercados no castelo) → pergunta: quem cercou os templários na Espanha, e por quê? A thumb não repete a ideia do título (só o nome do tema).
- **Onde o vídeo paga:** "TEMPLARIOS" 0:31 ("Esta es TODA la historia de los Templarios"); "de Jerusalén" 0:36–1:05 (votos ante o patriarca de Jerusalém, palácio no monte do Templo); "castillos de España": Grañena 1:23, Monzón 2:39, Calatrava 2:57, Monzón do menino rei 4:17, "se encierran en sus castillos" 6:35–6:38, Miravet 7:00, Peñíscola 9:52–10:30; **SITIADOS** 0:05 ("llevan meses asediando este castillo") e 6:49–7:38 (El Asedio).

### Par B · exploração — `NOME en lugar: aposto | Documental` + `mapa-lugar`
- **Título:** `Los templarios en España: el final que no fue en la hoguera | Documental` (72 caracteres).
- **Thumb B** (`thumb-B.jpg`): mapa da Península Ibérica em traço de tinta sobre papel pautado (contorno real Natural Earth, Espanha em ocre-pasta com contorno preto grosso, Portugal e França em papel claro), **6 cruzes templárias vermelhas** nos lugares do vídeo (Monzón maior; Miravet, Peñíscola, Calatrava, Mallorca, Barcelona). Texto: "TEMPLARIOS" em fonte de **máquina de escrever** (Special Elite) preta embaixo, com halo de papel. Sem sello, sem aba. 5 palavras: "Espanha cravada de cruzes templárias".
- **Par:** a thumb diz onde (a Espanha dos templários, castelo por castelo); o título diz que o fim ali não foi a fogueira famosa → pergunta: então como acabou? Não repete palavra além do tema.
- **Onde o vídeo paga:** "en España" o vídeo inteiro (seção 1); "el final que no fue en la hoguera": 0:21–0:30 ("Se rinden… un concilio en Tarragona los declara inocentes"), 8:07 (Salamanca, inocentes), 8:37–8:41 (Tarragona, inocentes), 8:49–8:54 (Molay "va a la hoguera" em Paris: o contraste), 12:10–12:16 ("En Francia, el final de los templarios fue una hoguera. En Aragón fue más lento y más frío: un asedio, un juicio y un reparto de castillos"). Cruzes do mapa: Barcelona 1:23, Monzón 2:39/4:17/6:49, Calatrava 2:57, Mallorca 4:46, Miravet 7:00, Peñíscola 9:52.

### Par C · exploração — `Cómo + agente + verbo + alvo` + `conflito-xvy`
- **Título:** `Cómo los reyes de España desarmaron a los templarios que les servían` (68 caracteres; o alvo "templarios que les servían" cobre o vídeo inteiro: 1:23–5:33 servem; 5:38–9:51 são presos, cercados e repartidos).
- **Thumb C** (`thumb-C.jpg`): sobre uma mesa de pedra clara, luz fria de dia: à esquerda, **coroa real dourada sobre um pano de listras vermelhas e amarelas** (as barras da Coroa de Aragão); à direita, frente a frente, **o elmo templário** (elmo de cilindro com a cruz vermelha) sobre o manto branco; entre os dois, a espada deitada apontando para o elmo. Texto: "TEMPLARIOS" Bebas **preto direto sobre a parede clara**, no alto, sem sello. 5 palavras: "coroa de Aragão contra elmo".
- **Par:** a thumb põe o conflito (rei × templário, a espada entre os dois); o título diz quem venceu e o paradoxo (desarmaram os próprios servidores) → pergunta: por que os reis se voltaram contra quem os servia?
- **Onde o vídeo paga:** reis que se apoiaram neles: Ramón Berenguer III 1:23–2:02, Alfonso I (testamento) 2:06–2:56, Alfonso VII (Calatrava) 2:57–3:31, Jaime I criado pela ordem 3:45–4:45 e com ela em Mallorca/Valência 4:46–5:33; "desarmaron": Jaime II manda prender e tomar os bens 5:43–5:52, cerco 6:49–7:38, rendição 7:21, bens a Montesa/hospitalários 9:10–9:29, fecho literal "Los desarmaron los reyes a quienes habían servido" 12:22–12:25. Coroa de Aragão: 5:38 ("Corona de Aragón… Jaime Segundo").

### Diferença entre as 3 thumbs (item 8)
| | elemento dominante | composição | tratamento do texto | fundo |
|---|---|---|---|---|
| A | rosto/meio corpo do cavaleiro | figura à esquerda, texto à direita | Bebas cor papel + sello vermelho + aba | noite ardósia |
| B | forma da Península com cruzes | mapa ocupando ~75% do quadro | máquina de escrever preta com halo | papel pautado claro |
| C | 2 objetos frente a frente (coroa × elmo) | simétrica, texto no alto | Bebas preto direto, sem sello | pedra clara, luz de dia |

Grade do canal (001–025 conferida em `grade-canal` 012–025 e `embalagem/grade-canal.jpg`): A retoma o "pôster de expediente" da bíblia (personagem + sigla + sello vermelho + aba), que na grade 009–025 só reaparece com rosto em 012 B (Roosevelt + "¿SABÍA?") e 021 C (Perón + tira datilografada); aqui o personagem é anônimo-icônico (o cavaleiro) e o sello é um fato do vídeo, não pergunta; B lembra 012 C (mapa sobre papel), mas com outro país, cruzes em vez de traço vermelho e texto datilografado em vez de "14 → 5"; C (`conflito-xvy`) é inédito no canal. 2 de 3 (B e C) fogem do padrão dominante do tema (cavaleiro + castelo dourado).

## 5. Qual eu poria como A (principal) e por quê
**Par A.** (1) O nome do tema é a 1ª palavra e o título é o mais curto (50 car.), o perfil dos 2 vencedores dos nossos A/B (Gestapo C 41 car., Inquisición A); (2) "NOME: de A a B" é a mesma estrutura do Gestapo C (57,8%) e mede 12,8–29,1× no nicho; (3) a thumb tem o ícone que o público do tema reconhece em < 1 s (o cavaleiro de manto branco e cruz vermelha, 8 de 8 do mosaico), no nosso traço e com o sello que conta o fim. B e C exploram (mapa; conflito de símbolos) para medir se sair do mosaico paga.

## 6. Riscos
- **A copia o ícone da manada** (cavaleiro + castelo + nome): é proposital (regra do Rodrigo de 23/11 e lição 2.4 da mineração: o ícone muda, o traço fica), mas pode sumir entre as 8 iguais; o que a separa é a paleta fria de tinta e o sello. No mosaico-168 (nº 2) ela se destaca pela cor fria; julgue.
- **B: mapa feito em código**, sem hachura de graphic novel (traço chapado de contorno). Pode ler "infográfico" e não "dossiê". A forma da Espanha lê a 168 px; as cruzes da costa aragonesa ficam agrupadas. O título B é o mais longo (72) e "hoguera" remete à execução de Molay: não é palavra da lista de políticas, mas é perto; se o crivo achar arriscado, troca por "el final que no fue en París".
- **C:** a coroa saiu com flores-de-lis (lê "coroa real" genérica; as listras vermelho-amarelas é que dizem Aragão/Espanha) e o elmo está cortado na borda direita. "Reyes de España" é anacrônico (Aragão e Castela), aceitável para o público e corrigido na descrição ("Corona de Aragón"); o vídeo cita **um** rei que desarma (Jaime II) e vários que se serviram deles, e o fecho diz "los reyes a quienes habían servido" (plural).
- "España" nos 3 títulos: o vídeo também passa por Portugal/Brasil (10:44–11:46) e pela França (≈ 2,5 min); o recorte é fiel a ~75% do tempo, e a descrição avisa o resto.
- Repost: o mesmo arquivo pode ser lido como duplicado pelo YouTube; a mineração registrou a Yakuza subida 2× como possível sinal ruim (Hipótese). O antigo fica não listado, não apagado.
- Nenhum A/B anterior deste vídeo tem resultado: não há como dizer qual dos antigos "falhou mais"; o que se sabe é o total (669 impressões).

## 7. Custo
US$ 0: 2 bases pelo Codex (`img_codex.py … --sem-fallback`, 81 s, cota 5 h 1%); base B em código (`mapa.py`, Natural Earth local); textos no Remotion (`src/Thumbnail.jsx`, variantes RA/RB/RC). Gemini não usado.

## Rodada 2: correções do crivo (12/12/2026)
Crivo r1 (`CRIVO.md`): 0 de 3 (A 69, B 58, C 56). Todas as correções pedidas foram aplicadas; as seções 1–7 acima ficam como registro da rodada 1. **Valem os pares abaixo** (também em `variantes.json`, `youtube-repost.txt`, `PRANCHA.jpg` e `mosaico-168.jpg`, reembaralhado: nossas em 1 = B, 5 = C, 9 = A).

| par | título r2 (car.) | thumb r2 | padrão título / thumb |
|---|---|---|---|
| A | **TEMPLARIOS: de Jerusalén a sus últimos castillos en España** (58) | mesma base, rosto, TEMPLARIOS, sello SITIADOS e aba; o cerco agora lê a 168: anel de ~20 fogueiras grandes no vale (faixa inferior direita, ~25% da altura) contra o vale escurecido | NOME: de A a B / `rosto-emocao` |
| B | **Los templarios en España: el final que no fue en la hoguera** (59) | mapa em **fundo escuro** (ardósia), Península em cor papel (Portugal um tom abaixo), **uma** cruz grande em Monzón dentro de um anel de 12 fogueiras com brilho; só 2 cruzes pequenas e afastadas (Calatrava, Mallorca); TEMPLARIOS datilografado **grosso** (Courier Prime 700) cor papel embaixo | NOME en lugar: aposto / `mapa-lugar` |
| C | **Cómo los reyes de España desarmaron a sus propios templarios** (60) | refeita como o **gesto de desarmar**, de dia, parede de pedra clara: a mão enluvada do rei (manga com as barras vermelho-amarelas de Aragão) recebe pelo punho a espada que o braço do templário (malha + manto branco com cruz vermelha) entrega na horizontal; ponta para a borda direita, nada apontado para pessoa; sem coroa, sem flor-de-lis, sem pano dobrado; TEMPLARIOS Bebas preto no alto | Cómo + agente + verbo + alvo / `conflito-xvy` |

### O que mudou, item por item
- **Título A:** "a los castillos de España" → "a sus últimos castillos en España" (destino com fim, pedido do crivo; plural, porque o vídeo diz "entre los últimos").
- **Thumb A:** base nova pelo Codex usando a base r1 como referência (`bases/repost-A2.jpg`: mesmo cavaleiro, castelo e enquadramento; o vale virou um acampamento com fogueiras maiores) + brilho laranja em código sobre os pixels das chamas e vale escurecido 35% (`bases/repost-A2-fogo.jpg`, a que entra no Remotion). Rosto, nome, sello e aba sem mudança. A 168 px o anel de luzes lê como "exército acampado lá embaixo".
- **Título B:** sem "| Documental" (72 → 59 car.).
- **Thumb B:** `mapa.py` reescrito (base `bases/repost-B2.jpg`): inverte a receita 019 A/012 C (clara) para fundo escuro; cerco visível em Monzón; tiradas Barcelona, Miravet e também **Peñíscola** (a 168 px encostava no anel de Monzón); a chama opcional em Paris ficou de fora (Paris cai fora do quadro e não ficaria legível). Fonte trocada de Special Elite (fina) para Courier Prime 700 com contorno, mantendo a máquina de escrever.
- **Título C:** "a los templarios que les servían" → "a sus propios templarios" (68 → 60 car.).
- **Thumb C:** conceito refeito pelo Codex (`bases/repost-C2.jpg`, prompt em `thumb-cenas-r2.json`): massa dominante = as duas mãos + espada (> 40% do quadro), tratamento do texto diferente de A (cor papel + sello) e de B (datilografado claro sobre escuro). Não repete a coroa no pano da thumb antiga A.

### Onde o vídeo paga as promessas novas (`out/legendas.srt`)
- **"sus últimos castillos"** (A): 0:09–0:14 "Dentro resisten, en armas, los últimos templarios del reino"; 6:38–6:40 "se encierran en sus castillos"; 7:05–7:10 Miravet aguenta ~10 meses; 7:21–7:28 "Monzón y Chalamera, entre los últimos, se rinden"; 7:29–7:33 "Los últimos templarios en armas del reino salen como prisioneros". "de Jerusalén": 0:37–0:40, 0:46–0:50, 0:58–1:03.
- **SITIADOS / anel de fogueiras** (A e B): 0:05–0:09 "Las tropas del rey Jaime Segundo llevan meses asediando este castillo"; 6:49 "El Asedio"; 6:53–6:57 "Las tropas de Jaime Segundo rodean la roca sobre el Cinca" (Monzón); rendição 7:10–7:12.
- **"el final que no fue en la hoguera"** (B): 0:21–0:27 "Se rinden… un concilio en Tarragona los declara inocentes"; 8:07–8:13 Salamanca; 8:41 "Los declara inocentes"; 8:54–8:57 Molay "va a la hoguera" (o contraste, em Paris); 12:10–12:20 "En Francia, el final de los templarios fue una hoguera. En Aragón… un asedio, un juicio y un reparto de castillos".
- **"desarmaron a sus propios templarios"** (C) e o gesto de entregar a espada: reis que se serviram deles 1:23–5:33; 5:43–5:48 Jaime II "firma una orden" (prisão); 7:10–7:12 "Se rinden el doce de diciembre"; 7:29–7:33 saem como prisioneros; 9:10–9:16 bens para a ordem nova (Montesa); fecho literal **12:25–12:28 "Los desarmaron los reyes a quienes habían servido"** (na rodada 1 eu tinha anotado 12:22; o certo é 12:25).

### Riscos que sobram
- B: as fogueiras em volta da cruz podem ser lidas como "fogo/hoguera" e não como cerco por quem não leu o título; o título diz justamente que o fim **não** foi a fogueira, então a leitura certa depende do par. O sello SITIADOS fica só no A (de propósito, para os 3 tratamentos de texto não se repetirem).
- C: sem rosto; a tensão vem do gesto (entrega da espada) e das barras de Aragão. A 168 px leem as listras, a espada e a cruz no manto; quem não conhece as barras lê "um nobre recebe a espada de um templário", o que ainda paga o título.
- Custo da rodada 2: US$ 0 (2 imagens Codex, 65 s + 45 s; mapa e brilho em código).

## Rodada 3: título B (12/12/2026)
O crivo r2 aprovou A (75) e C (77) e a thumb B; pediu trocar só o aposto do título B ("el final que no fue en la hoguera" parafraseia a thumb "NO LOS QUEMARON" do CÓDIGO `BcoBMD2AQZI` e o aposto gasto proibido em `EMBALAGEM.md` l. 25 / bíblia `titulo.md` l. 107).

| par | título novo | car. | padrão |
|---|---|---|---|
| B | **Los templarios en España: un asedio, un juicio y un reparto** | 59 | NOME en lugar: aposto (lista de 3) |

**Por que esta e não "el rey que los cercó en Monzón":** as duas são pagas e factuais (Jaime II sitiou Monzón: SCRIPT N002/N039, SOURCES "8. El Asedio" — Monzón e Chalamera caem em maio de 1309, TU Dresden). Mas "el rey que los cercó" repete a ideia do título C ("los reyes… desarmaron a sus propios templarios": rei contra os templários) e o "Testar e comparar" perderia um ângulo distinto. A lista de 3 é o resumo literal do vídeo, tem formato diferente de A ("de A a B") e de C ("Cómo…"), não tem hoguera/quemar/fuego/París e casa com a thumb B (o anel de fogueiras passa a ler como "asedio", 1º item do título).

**Onde o vídeo paga (`out/legendas.srt`):**
- "un asedio": 0:05–0:09 "Las tropas del rey Jaime Segundo llevan meses asediando este castillo"; 6:49 "El Asedio"; 6:53–6:57 "Las tropas de Jaime Segundo rodean la roca sobre el Cinca"; 7:05–7:12 Miravet, rendição.
- "un juicio": 0:22–0:27 "un concilio en Tarragona los declara inocentes"; 8:07–8:14 Salamanca; 8:32–8:42 "el concilio de Tarragona juzga a los templarios de la Corona de Aragón. Los declara inocentes".
- "un reparto": 8:59–9:04 "Quedan sus castillos. Y dos reyes de la Península no quieren perderlos"; 9:10–9:28 Montesa recebe os bens em Valência, em Aragão e Catalunha passam aos hospitalarios; 11:48–11:53 Monzón com os hospitalarios.
- Frase literal do fecho: **12:16–12:20 "un asedio, un juicio y un reparto de castillos"**.

**Colisão:** a tríade não aparece no `EMBALAGEM.md` nem na busca de 12/12 (`dados/busca-yt-dlp-2026-12-12.json`: zero "reparto"; o único "juicio" é "El juicio y la caída de los Caballeros Templarios: documental completo…", outra estrutura e sem "en España"); o prefixo "Los templarios en España:" é mantido por ser a demanda medida (o crivo r2 pediu manter).
**Atualizados:** `variantes.json` (B, rodada 3), `youtube-repost.txt` (tabela e cabeçalho), `PRANCHA.jpg` (título embaixo da thumb B). Thumbs, mosaico e descrição sem mudança. Custo da rodada 3: US$ 0.
