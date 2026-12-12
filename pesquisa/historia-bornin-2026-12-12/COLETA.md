# historia bornin · COLETA (12/12/2026)

Só coleta, sem conclusão (a análise é outro job). Ferramenta: `tools/mineracao/` (`minerar.py`); método em `playbooks/mineracao-navegada.md`.

## Parâmetros

- nicho `historia bornin` · idioma/país `en-US` · perfil de navegador novo `youtube-historia-bornin`, sem login, WARP proxy · 19 termos de busca · 14 vídeos a assistir (≥ 75s) · 2 rodadas de home

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `videos.csv` | 643 vídeos vistos (busca, relacionados, home) com dados da API: views, data, duração, VPH, mediana do canal, × mediana, outlier, origem, termo |
| `videos-canais-12m.csv` | 1884 vídeos dos últimos 12 meses dos canais selecionados |
| `canais.csv` | 25 canais: inscritos, mediana, longos 12 m, máximo, % ≥ 3× a mediana, aparições |
| `autocomplete.json` | 30 consultas, 137 sugestões distintas |
| `home-rodadas.md/.csv` | o que a home recomendou em cada rodada + vídeos assistidos |
| `palavras.csv` | palavras/bigramas (≥ 4 ocorrências em outliers): frequência em outliers × comuns e lift (corpora `todos` e `titulos_de_nicho`) |
| `thumbs.csv` + `thumbs/mosaico-N.jpg` | outliers de nicho em mosaicos numerados; **texto_thumb a preencher na análise** (ler os mosaicos) |
| `bruto/` | busca, assistidos, home, API |

## Números brutos

- **Busca:** 19 termos, 302 resultados únicos.
- **Reprodução:** 8 vídeos abertos, 8 com ≥ 60 s de reprodução confirmada (100%). Status: tocou 8.
- **Relacionados coletados:** 250 itens únicos (total de vídeos vistos: 643).
- **Home:** R1: 0 itens; R2: 244 itens (detalhe em `home-rodadas.md`).
- **Autocomplete, palavras mais frequentes** (nº de sugestões que contêm): life 61, born 50, lore 13, samurai 12, viking 11, every 9, ancient 6, hubieras 6, ghost 6, vida 5, como 5, nacido 5, medieval 5, kratos 5, korea 4.

## Limitações

- VPH = views ÷ horas desde a publicação (média de vida inteira). Mediana do canal = últimos 30 vídeos longos (> 180 s), só para os canais selecionados.
- Canais grandes fora do nicho entram pela regra de frequência: usar o corpus `titulos_de_nicho` de `palavras.csv`.
- Home sem login depende do histórico: R1 pode vir vazia; R2+ refletem os vídeos assistidos (viés proposital).
- Texto das thumbs sem OCR (ler os mosaicos). Cota da API: poucas centenas de unidades, sem `search.list`. Custo pago: US$ 0.

---
# Complemento da coleta (12/12/2026): anatomia, concorrentes, demanda pt-BR, candidatos
Só dados e observação; a conclusão é do job de análise. Certeza: **alta** = número da API/legenda coletada hoje; **média** = leitura visual; **baixa** = inferência (marcada Hipótese).

## 1. Anatomia do Born in Lore (UCBV6H_ZzQHW8O1h7NoiaW_w)
Canal 78,2 mil inscritos, criado 28/10/2026, 15 vídeos, mediana últimos 30 longos 721 mil (API, alta). Legendas automáticas em `anatomia/<id>.txt` (texto completo, com tempo; baixadas via yt-dlp + WARP).

| Vídeo | Views | Publicado | Duração | × mediana |
|---|---|---|---|---|
| Ghost / Call of Duty (`pVUgJt1sDmI`) | 7.408.701 | 18/11/2026 | 13,3 min | 10,3 |
| CJ / GTA San Andreas (`vZ2eX-tIBDI`) | 3.029.136 | 12/11 | 11,2 | 4,2 |
| Kratos / God of War (`cB5AnPSKXr8`) | 1.736.532 | 30/10 | 8,1 | 2,4 |
| Master Chief / Halo (`q8JM9uxkPFc`) | 1.599.583 | 07/11 | 12,9 | 2,2 |
| Geralt / Witcher (`yLXdl9RUwPI`, **o fraco**) | 69.966 | 28/10 | 6,9 | 0,1 |
| Leon Kennedy / RE (`7lpQJks2LAo`) | 10.251 | 12/12 (hoje) | 12,8 | 0,01 |

(O número da pesquisa de 10/12, 7,1 mi, era anterior; hoje 7,41 mi. Alta.)

**Estrutura repetida (as 5 legendas lidas):**
- **Hook 0:00–0:13 em 3 golpes + promessa**: "If you were born as X, you'd [feito absurdo 1], then [feito 2], and the man who finally kills you, you'll call him sir." Termina com "But right now, you're a baby…" (puxa para a origem). Kratos: "…it all starts with one really, really bad deal."
- **Linha do tempo em 2ª pessoa, presente, por idade** ("When you're eight…", "In 2004…"); vida inteira do nascimento ao desfecho em ~7–13 min; ~300 palavras/min (Ghost: 4.069 palavras em 13,3 min; Kratos: 2.400 em 8,1). Frases curtas, humor seco ("Thanks, Mom", "Cute, right? Hold that thought").
- **"Remember that" / "Hold that thought" = loops plantados** e pagos adiante (risada do pai no Ghost; "Remember that. It matters later" no Kratos).
- **Pausa de engajamento ~3:08–4:56** ("Quick pause. You asked for Ghost in the comments… Who's next? Drop a name… most liked is next"; membros + like). Vídeo 4:48–4:59 no Ghost.
- **Fecho: pergunta de escolha** ("So, tell me, would you still make that deal with Ares?" / "would you have gone back to Grove Street?" / "would you still take the trial of the grasses?"). Todos os 4 grandes terminam assim; o Ghost termina em lacuna de lore ("how do you think Ghost got it?").
- **Fonte de pauta = comentários** ("You asked for ghost in the comments") → o canal pega o personagem pedido.
- **Título**: `What If You Were Born as {Personagem}? | {Jogo}` (idêntico nos 15). **Thumb** (mosaico 1, nº 3 e 7; média): split-screen; à esquerda **bebê zangado "AGE 0"** (ícone de raiva), à direita o adulto no auge com **1 palavra vermelha** ("BURIED ALIVE", "BETRAYED"). ≤ 3 palavras por lado. Cartoon 2D de traço limpo, fundo plano.
- **Visual** (inferência dos frames do mosaico e do nome; não assistido quadro a quadro, **Hipótese** para cortes/min): ilustrações 2D estáticas/animadas curtas por beat, música de fundo.
- **Fraco** (Geralt): 6,9 min, abre com "Okay, picture this" e descrição de cenário (sem a fórmula "you'd… then… then…"), personagem de menor demanda; sem a pausa de comentário. Hipótese: hook fora da fórmula + tema.
- **Cópias**: a busca mostra 100+ clones em semanas (`Born as Them`, `BornDark`, `Born on Tape`, `Cradle to GOAT`, `Dark Spartanz`…), quase todos < 1 mil views; os que passam de 100 mil usam o mesmo título mas **personagem de jogo/horror** (BornDark, Kratos ~ 2,4×). Existem tutoriais "How to make What If You Were Born As videos using Claude" (`sjWBcL3w_Yo` 11 mil; `fnJBhl6LdOU` 7 mil): o formato está sendo industrializado (**risco de saturação**).

## 2. Quem já faz com história (pt/en/es). Fonte: `videos.csv` (API), filtro de título; tabela completa por candidato em §4
Maiores com **pessoa/era histórica real, 2ª pessoa, longo** (alta):

| Vídeo | Canal | Views | Data | Dur. | × mediana canal |
|---|---|---|---|---|---|
| Your Life as **Miyamoto Musashi** (`WolmBrbo9-U`) | Serious History | 4.180.641 | 07/04/2025 | 12,6 min | — (canal fora da amostra) |
| Your Life As **North Korean** (`koPMMTk-Plg`) | Lost Legacy | 1.787.665 | 04/02/2026 | 11,1 | 7,0 |
| Your Life as a **Samurai Swordsmith** (`DpXAD0VBxKo`) | Lost Legacy | 962.513 | 08/11/2025 | 11,7 | 3,8 |
| Your Life as a **Roman Legionary** (Britain) (`88bnw-gS9C4`) | Yore History | 762.481 | 03/12/2020 | 104 min | — |
| Your Life as **Every Rank** in the Mafia (`y6MPv0BFjc8`) | POVrank | 629.363 | 17/07/2026 | 24,8 | 12,1 |
| Your Life as a **Samurai's Wife** (`sSvYYutQRIM`) | Lost Legacy | 374.418 | 10/04/2026 | 12,0 | 1,5 |
| Every Rank in **Ancient Egypt** (`aEzITJdMBeM`) | POVrank | 363.583 | 17/08/2026 | 24,5 | 7,0 |
| Every Rank in a **Samurai Clan** (`Rp-iUgqu5kQ`) | POVrank | 328.097 | 12/08/2026 | 23,6 | 6,3 |
| Your Life as a **Viking Shieldmaiden** (`_9xmTcBmT0g`) | Lost Legacy | 301.465 | 03/03/2026 | 11,2 | 1,2 |
| Your Life as **Genghis Khan** (`2x_RuB6SaTI`) | POVrank | 69.903 | 11/07/2026 | 24,6 | 1,3 |

- **Padrões de título**: `Your Life as {a|Every Rank in} {papel/era}` (Lost Legacy, POVrank, Baldy POV) e `Why It Sucked to Be a {papel}` (Lost Legacy: Samurai 1,12 mi/4,4×; Viking 383 mil; Bernard 407 mil inscritos usa "Why It Sucks…"). **Thumb**: personagem cartoon (cara, emoção) + 1–3 palavras (`SHARED WIFE`, `DEVADASI`, `Less than a SLAVE`, `Dead Man Walking`, `Born in a Prison`), fundo branco ou cena colorida; setas.
- **"What If You Were Born in {era}" genérico** (Roma antiga, Egito, gladiador, camponês, 1920): dezenas de uploads, **quase todos < 500 views** (ex.: Rome 4–93 views; `1GyNMd9fdW4` 432). O tema-era sozinho sem fórmula/embalagem não performa (alta; 100+ vídeos checados).
- **pt-BR**: `9 VIDAS em 9 países: e se você tivesse nascido lá?` (Imagina Só, `gtLFKOpcBPk`, 39.550 views, 30/11/2026, 11,2 min); `E se você nascesse como Neymar` 187; `E Se Você Tivesse Nascido um Neandertal?` 184. **Nenhum** longo pt-BR de "sua vida como [papel histórico]" acima de 40 mil. es: `Así habría sido tu vida si hubieras nacido en la antigua Roma` 4.089 (46 min), outros ~10 views.
- Mosaicos: `thumbs/mosaico-1..4.jpg` (48 outliers de nicho; `thumbs.csv`, coluna texto_thumb **ainda a preencher na análise**; lidos 1 e 2 hoje: padrão acima).

## 3. Demanda em pt-BR
Autocomplete (`autocomplete-ptbr.json`, 20 raízes, via WARP, hl=pt gl=BR, 12/12/2026, alta) e `search.list` ×3 (300 un.; `busca-ptbr-api.json`).
- **"e se você nascesse como…"** → *kratos, ghost, cj, gato, no espaço, na coreia do norte, com qi infinito* (o formato Born in Lore **já está no autocomplete pt-BR**; é de games).
- **"como era a vida de um…"** → *faraó, cavaleiro medieval, escravo, samurai, camponês na idade média, rei na idade média, pirata, gladiador*; **"…de uma"** → *criança na Revolução Industrial*, *vida em 1900/1920/1940*.
- **"como era viver…"** → *na Idade Média, na ditadura militar no Brasil, na União Soviética, nos anos 80/90, na Grécia antiga*; **"como era ser…"** → *pirata, viking, criança nos anos 80/90/2000, gay em cada época*.
- **"como seria sua vida…"** → *na Idade Média, na Segunda Guerra Mundial, em Naruto/Demon Slayer/One Piece, como jogador de futebol, no BOPE*; **"sua vida como…"** → *soldado brasileiro na Segunda Guerra, agente do BOPE, PM, PRF, hacker*.
- **search.list pt-BR (alta):** o que existe com tração é **curto**: Duduto Tomahawk "Como seria a sua vida se você nascesse no período medieval?" 3,39 mi (2:13, 28/08/2026), "Como seria ter a vida de um Samurai?" 1,57 mi (21/09), "Como seria a vida de um pirata" 610 mil (24/10), "Como seria ser um gladiador?" 1,19 mi; shorts de "Na Roma antiga você seria rico ou pobre?" 23,6 mi. Longo: **E Se Você… "E se você fosse IMORTAL desde a PRÉ-HISTÓRIA?" 1,85 mi (12 min, 13/11/2026)**; Ancestralis "Como seria sua vida se você fosse um {dinossauro}" 120–200 mil (8 min, jul–set/2026).
- **Leitura de dado (sem conclusão)**: demanda pt-BR por "vida como [papel histórico]" é provada no formato curto e em games; o formato longo narrado com a vida inteira de personagem **histórico** em pt-BR não tem concorrente acima de 40 mil nesta amostra.

## 4. Candidatos (15) com demanda medida (`bruto/candidatos-agregado.json`; agregado = vídeos da amostra com título no formato "your life / born as / sucked to be / every rank" por tema, excluindo Born in Lore)
| # | Candidato | Evidência en (maior · nº≥100 mil · mediana de views dos do tema) | Evidência pt-BR | Encaixe bonequinho / contínuo | Obs. |
|---|---|---|---|---|---|
| 1 | **Miyamoto Musashi** (nascimento a Dokkodo) | 4,18 mi (Serious History, 12,6 min) | autocomplete "samurai" ✔; Duduto samurai 1,57 mi (curto) | pessoa real, arco claro (duelos, enteado, retiro) | maior prova de história real; 2025 (idade ≠ viral recente) |
| 2 | Ferreiro de katana / camponês-samurai | 962 mil (3,8×) | idem | vida por ofício, causa→consequência | |
| 3 | Samurai: esposa / onna-bugeisha | 374 mil; 30 mil (Brass & Blood) | — | mulher (ângulo "Why It Sucked") | |
| 4 | Viking (guerreiro / shieldmaiden / berserker) | 383 mil "Sucked to Be"; 301 mil; mediana 1.002 | autocomplete "como era ser um viking" ✔ | forte | tema saturado de baixa qualidade |
| 5 | Legionário romano (da recruta ao fim do serviço) | 762 mil (Yore, 2020, 104 min); POVrank/Baldy 150–170 mil; JakesEmpire 57 mil | autocomplete "soldado romano" ✔ (EN auto: "a day as a roman soldier") | forte; "25 anos de serviço" é arco natural | vários ranks, poucos "uma vida" |
| 6 | Gladiador (de capturado a rudiarius) | EN quase só amadores (≤ 80 mil, mediana 10) | autocomplete "gladiador" ✔; Duduto "ser um gladiador?" 1,19 mi (curto) | forte | **lacuna longa** |
| 7 | Camponês medieval (servo inglês 1300) | 824 mil (Fuzzy & Nutz); "What if peasant" amadores 4–432 | autocomplete "camponês na idade média", "rei", "cavaleiro"; Duduto medieval 3,39 mi (curto) | forte | saturado com "peasant" genérico |
| 8 | Faraó / egípcio comum (Egito antigo) | 364 mil POVrank ranks | autocomplete "faraó" 1º lugar | médio | |
| 9 | Pirata (Idade de Ouro, Caribe) | **0 longos** na amostra | autocomplete "pirata" ×2; Duduto 610 mil (curto) | forte | **lacuna longa** (Hipótese: sem concorrente longo) |
| 10 | Cavaleiro / templário | POVrank Templários 105 mil | autocomplete "cavaleiro medieval" | forte | dossie-es já faz Templários (colisão de canal) |
| 11 | Gengis Khan / guerreiro mongol | 70 mil (1,3×) | — | médio | fraco como "vida de" |
| 12 | **Soldado brasileiro na 2ª Guerra (FEB, Monte Castelo)** | sem concorrente na amostra | autocomplete "sua vida como soldado brasileiro na segunda guerra mundial" ✔ (já sugerido) | forte, único | **só pt**; Brasil ≈ mediana menor (ver bíblia `BRASIL-x-MUNDO`) |
| 13 | Vida na União Soviética / Coreia do Norte | 1,79 mi (Lost Legacy, Coreia do Norte); Spetsnaz 87 mil | autocomplete "como era viver na União Soviética" ✔, "na Coreia do Norte" ✔ | médio (Coreia = moderno, política) | políticas do YT: cuidado com morte |
| 14 | Espartano (agoge à Termópilas) | **0 longos** | — (autocomplete "espartano" só em BioSombria curto 2,1 mi) | forte | lacuna longa (Hipótese) |
| 15 | Asteca/Inca/Zulu/Mughal "every rank" | 24–120 mil | — | médio | fraco (< 1,3×) |

Não coletado: cortes/min e quadros dos vídeos do Born in Lore (assistido só pela legenda/mosaico); texto das thumbs dos mosaicos 3 e 4; "Candidatos" de figuras individuais (Cleopatra, Leonardo) sem prova de demanda no formato.

## Limitações do complemento
Legendas automáticas (tempo aproximado, erros de nome); `search.list` pt-BR mistura shorts e longos (filtrados à mão pela duração em `busca-ptbr-api.json`); "demanda" é views de vídeos existentes + autocomplete, não volume de busca. Reprodução dos 8 vídeos assistidos: 100%. Custo pago: US$ 0 (300 un. de cota).
