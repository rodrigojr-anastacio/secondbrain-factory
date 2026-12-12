# Repost · dossie-es/003-fbi · proposta de embalagem · 12/12/2026

Vídeo: `youtube.videos.id = 9`, `E1Rgm7jbE0g`, publicado 08/11/2026, 797 s (13:17). O Rodrigo deixa o antigo **não listado** e sobe o **mesmo arquivo** com título e thumb novos (3 pares A/B/C para o "Testar e comparar"). Nada do vídeo muda: toda promessa abaixo tem timestamp da `out/legendas.srt` (igual a `entrega/legendas.srt`).

Arquivos nesta pasta: `thumb-A.jpg`, `thumb-B.jpg`, `thumb-C.jpg` (1280×720, 119–186 KB, sem EXIF; grep c2pa/openai/gemini/google/jumbf/trainedAlgorithmic = 0) · `PRANCHA.jpg` · `mosaico-168.jpg` + `mosaico-168-legenda.md` (as 3 nossas no meio de 8 reais do tema) · `youtube-repost.txt` · `cenas-thumbs.json` (prompts) · `base/T{A,B,C}.jpg` (Codex) · `busca/` (yt-dlp: 8 buscas × 30 + 5 listas de canal; `refs-busca.csv`) · `refs-thumbs/`. Composição: `../src/ThumbRepost.jsx` + `../src/repost-index.jsx` (bases copiadas em `../public/img/repost/`, pasta ignorada pelo git).

## 1. Histórico do vídeo (o que já teve e os números)
| fase | título no ar | thumb(s) | números |
|---|---|---|---|
| 08/11–14/11 (upload) | "TODA la historia del FBI en 13 minutos" / B "La historia COMPLETA del FBI en 13 minutos" (`entrega/pacote.md`) | 3 pôsteres (`entrega/thumb-A/B/C.jpg`): agente de terno com pasta + Capitólio + "FBI 1908-2001"; ladrão de chapéu com lanterna e maleta no arquivo + "LE ROBARON SUS SECRETOS"; Hoover no fichário + faixa "48 AÑOS DE SECRETOS" | Studio 14/11: 566 impr., CTR **4,06%**, 51,8% assistido |
| 14/11→hoje (reembalagem, `reembalagem-2026-11-14/`, `youtube.reembalagem` id 10) | **"FBI: la Agencia que Espiaba a Su Propio País… Hasta que Abrieron sus Archivos"** (no ar) + T2 "Cómo 8 Desconocidos Robaron los Secretos del FBI y Nunca Fueron Atrapados" | porta arrombada com lanterna + sello "¿QUIÉNES?" + "FBI" | 15/11–02/12 (Reporting API): 2.479 impr., CTR **3,83%**, 66,1% assistido · status `nao_melhorou` |
| vida inteira (`miner-dossie-es-2026-12-11/nossos-videos.csv`) | — | — | 1.297 views · 3.140 impr. · CTR 3,85% · **retenção aos 60 s 81%** (a melhor do canal) · 64,5% assistido · sugeridos 78,7%, navegação 19,6%, busca 1,2% |

**Leitura.** O vídeo segura muito bem (81% aos 60 s), mas as 4 embalagens deram o mesmo CTR (3,8–4,1%) e as impressões secaram (curva semanal 122 → 489 → 681 → ~0). Vencedora dos testes antigos **não registrada** (`embalagem_variantes` vazio para o id 9).

**Já testado e que não repito:** "TODA/COMPLETA la historia del FBI en 13 minutos" (e hoje há clone: Archivo en Minutos `ZKHvuyvfdPE` com o mesmo título); "la Agencia que Espiaba a Su Propio País"; "Cómo 8 Desconocidos Robaron…" (o roubo como título); thumb do **ladrão com lanterna**, da **porta arrombada**, do **agente de terno com pasta** e do **Hoover no fichário com faixa**. O roubo de Media continua no vídeo (hook), mas nas thumbs novas só entra como **objeto** (a maleta, sem gente, sem porta), no par B.

## 2. Evidência (pesquisa de 12/12/2026)
Busca yt-dlp via WARP, 8 termos × 30 ("historia del FBI", "FBI documental", "FBI secretos documental español", "Hoover FBI", "J. Edgar Hoover documental", "COINTELPRO", "Robert Hanssen espía FBI", "robo oficina FBI Media 1971") → 210 vídeos (`busca/refs-busca.csv`); medianas pela lista do canal no yt-dlp (≤ 60 vídeos) ou pela mineração de 11/12. **search.list: 0.** Canal de cada referência conferido por yt-dlp.

**Top do tema em es (≤ 12 meses):** Relato Mafioso "El Azul: Por qué el FBI sigue buscando a un hombre muerto" [`DxtHA6twa7o`](https://youtu.be/DxtHA6twa7o) 338.878 · 15/10/2026 · **13,8×** (med. 24.500, conferida) · Anatomía de un Hackeo "El FBI vendió 12.000 móviles a narcos…" `EMwcgIjImMc` 620.470 · 31/10/2026 · Dustmind "Robert Hanssen: el espía del FBI que vendió a Estados Unidos durante 22 años | Documental" [`fUHOKTP87gM`](https://youtu.be/fUHOKTP87gM) 121.237 · 12/11/2026 · ~5,0× (med. 24.000) · Archive in Minutes (en, canal-modelo) "The ENTIRE History of the FBI in 17 Minutes" [`gEOavheqCKM`](https://youtu.be/gEOavheqCKM) 109.299 · 12/11/2026 · 2,81× · Crónicas del Hampa "Los Intocables: la verdad sobre Eliot Ness | Documental" `dpO-58Jh1MM` 54.448 · 1,52×.
**Leitura:** o FBI em es puxa por **caso concreto com rosto** (El Azul 13,8×, Hanssen 5,0×), não pela "história completa" (os 2 clones da história inteira: ARCHIVO CLASIFICADO 0,09× em 2 dias; Archivo en Minutos 2,4× sobre mediana de 1.950). Por isso os 3 títulos nomeiam casos/pessoas do vídeo (Dillinger, topo de Moscú, Hoover/arquivos, espías, Martin Luther King) em vez de "toda la historia".

**Colisões (não repetir):** ARCHIVO CLASIFICADO "FBI: Toda su Historia, Operaciones y Secretos - Documental Completo" (`dyy2-UwE7Pc`): nenhum título nosso usa "| Documental" nem "Toda su historia" (lição do crivo do 001-cia: "SIGLA: aposto | Documental" = esqueleto do clone). Archivo en Minutos "La historia COMPLETA del FBI en 13 minutos": fórmula fora. Thumbs (ver `mosaico-168.jpg`): o mosaico é **foto/realista de rosto** (Hanssen ×2, Ames, El Azul, Hoover foto) ou colagem de emblema + arquivos (ARCHIVO CLASIFICADO); a nº 6 (Archivo en Minutos) já imita o nosso traço com agente + pasta + fichários (por isso nada de agente com pasta). Ninguém faz objeto isolado nem cena do espelho.

**Mineração (palavras, `palavras.csv`, lift outliers/comuns nos títulos do nicho):** "toda" 7,05 (já usada aqui), "secretos" **1,89**, "espía" **1,43**, "cia" 1,60; "documental" 0,71, "nazis" **0,51** (por isso o C diz "espías", não "espías nazis"), "cómo" 0,85 (fraco no agregado, forte no Espía Real).

## 3. Promessa (uma só, nos 3 pares)
**Os casos reais que fizeram o FBI, de 1908 a 2001: o que ele caçou, o que ele espiou e o que escondeu nos arquivos.** É o vídeo inteiro: 13 expedientes, com Hoover de 1:22 a 9:33.

## 4. Os 3 pares
| par | título (car.) | padrão do título | padrão da thumb | elemento dominante | texto da thumb |
|---|---|---|---|---|---|
| **A** | FBI: de John Dillinger al topo de Moscú (39) | SIGLA: de A a B | `rosto-emocao` | rosto de J. Edgar Hoover em close, à direita | "FBI" gigante **cor papel sobre ardósia** |
| **B** | FBI: lo que ocho ladrones hallaron en sus archivos (50) · *r3* | SIGLA: lo que [agente concreto] encontró en [lugar] | `objeto-simbolo` | maleta de couro aberta, lotada de pastas, no escuro | "FBI" **preto numa pasta parda** (etiqueta de arquivo) |
| **C** | Cómo el FBI pasó de cazar espías a espiar a Luther King (55) · *r2* | Cómo + SIGLA + pasó de A a B | `cena-acao` | agente de chapéu filmando atrás do espelho falso; do outro lado, 1 homem com um envelope de papéis (base nova TC2) | "FBI" **em estêncil cor papel na parede escura do lado do agente**, abaixo do espelho |

Em 5 palavras: A "Hoover encara, FBI enorme"; B "maleta de pastas, pasta FBI"; C "agente filma atrás do espelho". (Tabela já com os títulos e a thumb C da rodada 2.) Elemento dominante, composição e tratamento de texto distintos entre si; 1 palavra de texto em cada (a aba "EXPEDIENTE Nº 003" é a assinatura). Contra a grade do canal (001–025 + reposts de 12/12): nenhuma tem rosto de Hoover nem espelho; a maleta existe na 021 A (fechada, com etiquetas de viagem e sello vermelho "APÁTRIDA"): a nossa é **aberta, lotada de pastas, sem etiqueta e sem sello vermelho** (texto numa pasta parda). Nome do tema grande na thumb e no início do título nas 3 (regra provisória dos A/B de 04/12; "FBI" é a 3ª palavra no C).

### Par A · controle · "FBI: de John Dillinger al topo de Moscú"
- **Título:** "SIGLA: de A a B", o padrão do nosso único A/B com vencedora clara ("GESTAPO: del sótano de Berlín a Sudamérica", 57,8%) e do nicho: La Historia Completa "Las SS: de guardaespaldas de Hitler al cuerpo más temido del Reich" `YoKhypfeF6U` 69.866 · 20/11/2026 · **8,31×**; ARCHIVO CLASIFICADO "CIA: de la Guerra Fría a la guerra contra el terror (1947–hoy) | Documental" [`RrfD_fTnWpk`](https://youtu.be/RrfD_fTnWpk) 130.149 · 03/12/2026 · 3,12×; mesmo canal "KGB: de la Cheka a la caída de la URSS" `5MIItQ1IcTw` 66.570 · 1,6×. Sem "| Documental" e sem datas entre parênteses (≠ esqueleto do ARCHIVO CLASIFICADO). Dois nomes que o público hispano conhece (Dillinger; "topo de Moscú" = a palavra do nicho para Hanssen/Ames, cf. Archivo Desclasificado `GHUppbg31lQ` "el topo de la CIA que entregó a diez agentes a Moscú", ~1,6×). 39 caracteres (o mais curto e concreto ganhou o A/B do Gestapo).
- **Thumb `rosto-emocao`:** J. Edgar Hoover (rosto de buldogue, cabelo para trás, terno escuro) em close à direita, olhar frio e desconfiado direto para a câmera, luz lateral dura; esquerda em ardósia lisa com "FBI" gigante cor papel. Sem objeto, sem faixa, sem sello: 1 rosto + 1 palavra (o "pôster de filme" da bíblia, [I]).
  - Refs do padrão: Relato Mafioso `DxtHA6twa7o` (rosto grande + cartaz WANTED do FBI) 13,8×; Dustmind `fUHOKTP87gM` (rosto + "EL AGENTE «B»") ~5,0×; Archive in Minutes `gEOavheqCKM` (**Hoover** em cartoon + "HOOVER'S FILES") 2,81×.
  - **Desvio da bíblia, com dado:** `thumb.md` lista "rosto de Hoover" em "O que NÃO funciona" citando o Archive FBI com 16.479 views (0,3×). O mesmo vídeo está hoje com **109.299 (2,81×)**: a premissa caiu. O Hoover do nosso upload original (thumb C) era meio corpo, mexendo no fichário, com sello de período e faixa vermelha; aqui é só o rosto em close, olhando para a câmera, sem mais nada. **Hipótese** até o teste.
- **Onde o vídeo paga:** Hoover "Se llama John Edgar Hoover" **1:20–1:22**, fichário 1:42–1:51, diretor aos 29 anos 2:33–2:51 ("Se quedará cuarenta y ocho años"), e segue até 9:24–9:33 (morte e arquivos destruídos). Dillinger: 2:55–3:44 (~50 s: "El más famoso es John Dillinger" 3:00, Biograph, "la mujer de rojo" 3:21). Topo de Moscú: 11:17–12:34 (~75 s: "el peor enemigo del FBI… estaba adentro" 11:17–11:20, "vende secretos a Moscú" 11:42, "Durante veintidós años" 11:58).

### Par B · r1 "FBI: los secretos que escondía en sus archivos" (REPROVADO no crivo r1; título final na seção 8)
- **Título:** "SIGLA: aposto descritivo", com a palavra de maior lift do nicho depois de "toda/completa" ("secretos", 1,89). É quase a frase do próprio hook (0:27: "Y de los secretos que guardaba en esos archivos"). Refs: History Latinoamérica "Los secretos que el Pentágono intentó enterrar" `hFsqOywNoGQ` 449.394 · 15/11/2026 · **56,6×**; Detrás De La Historia "Archivos Secretos del Vaticano DESCLASIFICADOS…" `NdQ9WZ8InOk` 548.455 · 13/03/2026 · 22,1×; Dustmind "Robert Hanssen: el espía del FBI que…" (SIGLA/NOME: aposto) ~5,0×. Contra: La Historia Completa "Los secretos mejor guardados de la CIA" `rwr5n--tsPg` 1.875 · 0,22× (secretos genéricos, sem objeto; o nosso aponta "os arquivos" que o hook mostra).
- **Thumb `objeto-simbolo`:** maleta de couro gasta, aberta, lotada de pastas pardas e folhas datilografadas (linhas ilegíveis), visto de cima, um facho frio de lanterna; à direita, no escuro, uma **pasta parda grande com "FBI" em preto** (a etiqueta do arquivo roubado). Sem gente, sem porta, sem vermelho.
  - Refs do padrão (bíblia H2, objeto do caso dominante, 0–3 palavras): History Latinoamérica "El Robo del MiG-21 Ruso" [`gutXBSXvOTk`](https://youtu.be/gutXBSXvOTk) (MiG visto de cima, 1 objeto) 125.627 · 08/10/2025 · ~15,8× (um pouco fora da janela; a outra ref da bíblia, `GUtFyu4d9bE`, foi **removida** pelo autor: conferido 12/12); La Nueva Enciclopedia `1XUIvH4qmSM` (emblema dominante, 1 objeto) 251.089 · 2,6× (PROPOSTA do 002-mossad); no nosso canal, o microfone sozinho do 001-cia (reembalagem) levou o CTR de 3,17% para 7,34% (654 impr.).
- **Onde o vídeo paga (no hook):** "Llenan maletas con todos los documentos que encuentran" **0:15–0:19**, "La oficina era del FBI" 0:23, "los secretos que guardaba en esos archivos" **0:27–0:31**; e de novo no exp. 10 "Las Maletas" 8:19–9:20 (o que havia nos papéis: COINTELPRO 9:00–9:04, "cuatro de cada diez tratan de vigilancia política" 8:34), fichário de 100 mil nomes 1:44–1:51, arquivos de Hoover destruídos por Helen Gandy 9:27–9:33, fecho 12:56–13:03 ("Lo que lo cambió fue que alguien abriera los suyos").

### Par C · r1 "Cómo el FBI pasó de cazar espías a espiar a Martin Luther King" (AJUSTAR no crivo r1; versão final na seção 8)
- **Título:** "Cómo + org + verbo + transformação", com o contraste que o vídeo sustenta (caçador de espiões → espião de um Nobel da Paz) e um nome mundialmente famoso. Refs: Espía Real "Cómo el Mossad envenenó a los financieros de Hezbolá…" `TMhmqZTrChc` 212.577 · 13/08/2026 · 9,69×; Espía Real "Cómo un agente del Mosad se hizo pasar por barbero…" `Yjn_r6kCguU` 145.933 · 02/08/2026 · 6,65×; "espía" tem lift 1,43 no nicho. Ressalva: "cómo" sozinho tem lift 0,85 no agregado.
- **Thumb `cena-acao`:** Nova York, 1941: agente do FBI de chapéu, meio corpo em primeiro plano à esquerda, filmando com uma câmera 16 mm atrás do espelho falso; do outro lado do vidro claro, 2 homens de terno trocam um envelope sem saber que são filmados; "FBI" preto, direto na parede clara atrás do vidro. Momento antes do desfecho (as prisões), sem arma, sem insígnia, sem suástica.
  - Refs do padrão (cena de espionagem em andamento): Dossier Global "El Disfraz Perfecto: Así Operó el Mossad en Roma" [`cHsBPTUGEG0`](https://youtu.be/cHsBPTUGEG0) 367.791 · 18/12/2025 · 32,4×; Der Kommandant Español "Así Fueron las Brutales Venganzas del Mossad…" [`voB5-JDMmC8`](https://youtu.be/voB5-JDMmC8) 453.088 · 15/07/2026 · 22,3× (medianas da PROPOSTA do 002-mossad, 12/12; canais conferidos por yt-dlp).
- **Onde o vídeo paga:** caçar espiões = exp. 5 "El Espejo" **3:53–4:36** ("Recibe a los espías nazis en una oficina cerca de Times Square" 4:10, "**Detrás de un espejo, el FBI los filma**" 4:14, 33 espiões presos 4:23) + exp. 6 4:46–5:16 (800 espiões do Eixo na América Latina) + Hanssen "su oficio es cazar espías soviéticos" 11:38. Espiar Martin Luther King: 7:17–8:10 (~55 s: grampos 7:24–7:30, micrófonos 7:31, Nobel 7:35, a carta 7:50–8:07).

## 5. Qual eu poria como A, e por quê
**A = o par Hoover/Dillinger** (controle). É o padrão de título com a única vitória clara nos nossos A/B ("de A a B", Gestapo 57,8%) e o mais curto (39 car.), nomeia 2 casos famosos com ≥ 50 s cada, e a thumb é o ícone humano do FBI em close (o padrão do top do tema em es: rosto grande, 13,8× e 5,0×). Hoover é nomeado aos 1:22 e aparece em 9 dos 13 expedientes (1–7, 10, 11). Se o Studio aceitar só 1 título, usar o A e testar as 3 thumbs.
Ressalva honesta: o **B** é o que o vídeo paga mais cedo (maletas aos 0:15, "secretos… archivos" aos 0:27). Se o A ganhar no clique e perder retenção aos 60 s, o B é a troca.

## 6. Riscos
- **Rosto de Hoover** contraria uma linha da bíblia (ver o desvio no par A); a evidência que a sustentava virou (0,3× → 2,81×). Hoover também é a thumb do Archive em inglês (canal-modelo): a nossa não copia a composição (close realista em tinta, sem pilha de pastas, sem carro, sem texto "FILES").
- **"de A a B" em vários reposts da mesma leva:** CIA (B corrigido), Mossad (A) e agora FBI (A) usam o esqueleto. Na grade de títulos do canal isso pode ficar repetitivo; o crivo decide se troca o A daqui pelo B.
- **Dillinger aos 3:00 e topo aos 11:17:** nenhum polo do título A está no 1º minuto (o hook é o roubo de Media); a thumb A paga Hoover aos 1:22.
- **Thumb C paga aos 3:53–4:36** (43 s), não no 1º–2º minuto; é a cena mais forte que liga ao 1º polo do título. "Martin Luther King" aparece só aos 7:17. Título de 62 car.: no celular corta perto de "espiar a Martin…".
- **Par B e o roubo:** o roubo de Media já foi título (T2 de 14/11, sem melhora). Aqui ele volta só como objeto, com promessa diferente ("secretos… archivos", não "quién robó"). "archivos" também estava no T1 de 14/11 ("…Hasta que Abrieron sus Archivos").
- **Maleta × 021 A:** objeto da mesma família; diferença na forma (aberta e lotada × fechada com etiquetas) e no texto (pasta parda preta × sello vermelho). O crivo deve olhar na grade.
- **Repost do mesmo arquivo:** o relatório de 11/12 levantou a Hipótese de que a duplicata da Yakuza pesou contra o canal; deixar o antigo não listado reduz o risco, mas a decisão é do Rodrigo.
- **Bases do Codex com "refs 0":** saíram no traço do canal mesmo assim (conferido a 1280 e a 168 px), como nos outros reposts da leva.
- Descrição: 1º parágrafo reescrito para a nova promessa (Dillinger → topo, espelho, King, arquivos); capítulos e fontes **idênticos** ao `entrega/pacote.md` (conferido por diff); sem linha 📘 da HQ, sem link de venda, sem nota de IA no texto; nenhuma palavra proibida (muerte/matar/asesinato/ejecución/tortura) no texto nem nas fontes.

## 7. Custo
Codex: 3 bases (TA, TB, TC), 1 tentativa cada, **US$ 0** (`--video 9`). Gemini: não usado. YouTube Data API: 0 unidades (tudo por yt-dlp via WARP); `search.list` 0.

## 8. Rodada 2: correções do crivo (12/12/2026)
Crivo r1 (`CRIVO.md`): A aprovado · B reprovado · C ajustar. Tudo o que foi pedido foi aplicado; o A não mudou.

### Par B: título novo, thumb mantida
- **Título final:** **"FBI: lo que ocho ladrones encontraron en sus archivos"** (53 car.), a sugestão do crivo. A thumb mostra **o recipiente** (maleta cheia + pasta "FBI"); o título pergunta **pelo conteúdo**, com agente concreto ("ocho ladrones"). A thumb não desenha mais o substantivo do título: completa a pergunta "o que havia ali dentro?".
- **Onde o vídeo paga (legendas.srt):**
  - setup no hook: "ocho personas fuerzan la cerradura" **0:10,9–0:15,7**, "Llenan maletas con todos los documentos" 0:15,7–0:19,1, "Nunca los atraparán" 0:21,3, "La oficina era del FBI" 0:23,2, "los secretos que guardaba en esos archivos" 0:27,9–0:31,0;
  - resposta no exp. 10 "Las Maletas": "Los ocho de Media son pacifistas" **8:20,4**, "solo uno de cada cien documentos trata del crimen organizado" 8:27,5–8:34,0, "Cuatro de cada diez tratan de vigilancia política" 8:34,0–8:37,3, memorando "para aumentar la paranoia… un agente del FBI detrás de cada buzón" 8:51,1–9:00,1, "una palabra que nadie conocía: COINTELPRO" **9:00,5–9:05,1**, "el secreto ya se escapó" 9:07,6;
  - fecho: "El FBI pasó medio siglo abriendo los archivos de los demás. Lo que lo cambió fue que alguien abriera los suyos" **12:56,1–13:03,2**.
- **Não repete o título no ar desde 14/11** ("FBI: la Agencia que Espiaba a Su Propio País… Hasta que Abrieron sus Archivos": promessa = "espiava o próprio país") nem o T2 testado em 14/11 ("Cómo 8 Desconocidos Robaron los Secretos del FBI y Nunca Fueron Atrapados": promessa = o roubo e a impunidade). O novo título promete **o que estava nos papéis** (vigilância política, COINTELPRO), coisa que nenhum dos dois prometia. Sem "secretos" (palavra gasta no tema, apontada pelo crivo). "Ladrones" é o termo factual para quem arromba (o vídeo diz "fuerzan la cerradura"); alternativa se o Rodrigo preferir: "ocho intrusos" (51).
- **Padrão:** "SIGLA: lo que [agente concreto] encontró en [lugar]", lacuna de conteúdo com quem descobriu. Evidência herdada da r1 (SIGLA: aposto, Dustmind Hanssen ~5,0×) e do nosso canal: o 001-cia (reembalagem) subiu o CTR de 3,17% para 7,34% com objeto isolado + título de conteúdo. **Hipótese**, sem referência externa de "lo que X encontraron" medida nesta rodada.
- **Risco de retenção (do crivo):** a resposta está aos 8:19. O hook (0:27, "los secretos que guardaba en esos archivos") funciona como teaser; se o B ganhar no clique e cair aos 60 s, trocar pelo A.

### Par C: "FBI" do lado de quem filma, título encurtado, sala simplificada
- **Thumb nova** (`thumb-C.jpg`): base nova pelo Codex `base/TC2.jpg` (US$ 0, 1 tentativa, prompt em `cenas-thumbs-r2.json`; a TC da r1 fica guardada). O "FBI" saiu da parede da sala vigiada e foi para a **parede escura do lado do agente, abaixo do espelho**, em estêncil cor papel (Allerta Stencil): agora se lê "o FBI filma", não "alguém filma o FBI". A sala vigiada ficou **sem rótulo e com 1 homem só** segurando um envelope de papéis (o opcional 3 do crivo: sobe o H1; eram 3 figuras + mesa cheia). A frente da caixa de equipamento ficou sem texto (testei o estêncil na câmera e na caixa: a 168 px sumia).
  - Conferida a 1280 e a 168 px: "FBI" legível no celular, contraste papel × ardósia; 2 figuras + câmera.
- **Título final:** **"Cómo el FBI pasó de cazar espías a espiar a Luther King"** (55 car.; opcional 2 do crivo), para "King" não sumir no corte do celular. "Luther King" é a forma corrente em espanhol.
- **Onde o vídeo paga:** igual à r1. Caçar espiões: exp. 5 "El Espejo" 3:53–4:36 ("Detrás de un espejo, el FBI los filma" 4:14) + exp. 6 4:46–5:16 + Hanssen 11:38. Espiar King: 7:17–8:10 (grampos 7:24–7:31, micrófonos 7:31–7:34, Nobel 7:35, a carta 7:41–8:09).

### Outras correções
- **PRANCHA.jpg** refeita com os 3 títulos finais (a r1 mostrava um título B diferente, "…que Hoover guardaba en sus archivos"); agora PRANCHA = PROPOSTA = `youtube-repost.txt`.
- **mosaico-168.jpg** refeito e **reembaralhado** (nossas agora em 2, 5 e 11; legenda em `mosaico-168-legenda.md`); as refs foram recortadas para 16:9 (sem as faixas pretas do hqdefault).
- **youtube-repost.txt:** títulos B e C novos; 1º parágrafo da descrição fecha com "…hasta que ocho ladrones se los llevaron en maletas" (paga o B) e corrigi "al mismo tiempo" → "dos décadas después" (espelho 1941 × King 1964). Capítulos idênticos aos de `entrega/pacote.md` (conferido por diff); grep de palavras proibidas = 0.
- Composição: `../src/ThumbRepost.jsx` (só a variante C mudou; `public/img/repost/C.jpg` = `base/TC2.jpg`). Thumbs reencodadas sem metadado (grep c2pa/openai/gemini/google/jumbf/trainedAlgorithmic = 0 nas 3, na PRANCHA e no mosaico).
- Recomendações não bloqueantes do crivo para o A (não publicar no mesmo dia do 010 B/002 A; tratamento alternativo do "FBI") ficam para o Rodrigo/orquestrador; o A não foi mexido.

### Pares finais
| par | título | thumb |
|---|---|---|
| A | FBI: de John Dillinger al topo de Moscú | Hoover em close + "FBI" cor papel (inalterada) |
| B | FBI: lo que ocho ladrones hallaron en sus archivos | maleta aberta de pastas + pasta parda "FBI" (inalterada) |
| C | Cómo el FBI pasó de cazar espías a espiar a Luther King | agente filma atrás do espelho, 1 homem com envelope; "FBI" em estêncil do lado do agente (nova) |

**Custo da r2:** Codex 1 imagem (TC2), US$ 0. Gemini não usado.

## 9. Rodada 3: título B (12/12/2026)
Crivo r2: A e C aprovados; B AJUSTAR só pelo comprimento (53 car., T3 7, total 74/100). Aplicada a troca pedida, que aprova o par sem nova rodada:
- **Título B final:** **"FBI: lo que ocho ladrones hallaron en sus archivos"** (50 car.; T3 → 10, total 77). "Ocho" segue por extenso (evita lembrar o "Cómo 8 Desconocidos…" de 14/11). Thumb B inalterada.
- Atualizados `youtube-repost.txt`, a tabela da seção 4 e a de "Pares finais" (seção 8) e a **PRANCHA.jpg** (mesmo layout; grep c2pa/openai/gemini/google/jumbf/trainedAlgorithmic = 0). O `mosaico-168` não muda (só imagens; a legenda guarda o título da r2).
- Status: **A, B e C aprovados**. Custo da r3: US$ 0.
