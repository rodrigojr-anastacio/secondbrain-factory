# Algoritmo do YouTube × nossos canais: COLETA (03/12/2026)
Só coleta. Sem conclusões (ficam para a análise). Dados: `dados/videos.csv` (1 linha por vídeo publicado). Resumos dos papers: `papers/resumos.md`. Script de coleta (somente leitura no banco): `dados/coleta.py`.

## Parte 1: literatura
Referências confirmadas = existência checada (Crossref/arXiv/página oficial: título, autores, ano, DOI). "Lido" = texto do PDF lido com citação de página.

| # | Referência | DOI / link | Confirmada | Lido | O que importa (3 linhas) |
|---|---|---|---|---|---|
| 1 | Covington, Adams, Sargin. *Deep Neural Networks for YouTube Recommendations*. RecSys 2016 | 10.1145/2959100.2959190 | sim | PDF completo | Objetivo = tempo de exibição esperado por impressão (weighted logistic regression, p.7).<br>CTR puro "promove clickbait"; watch time capta melhor engajamento (p.5).<br>Feature "example age" para dar chance a vídeo novo (p.3). |
| 2 | Zhao et al. *Recommending What Video to Watch Next: A Multitask Ranking System*. RecSys 2019 | 10.1145/3298689.3346997 | sim | PDF completo (cópia de terceiro) | Objetivos separados de engajamento e satisfação (like, dispensa, nota de pesquisa), combinados por pesos manuais (p.4–5).<br>Shallow tower remove viés de posição (+0,24% engajamento ao vivo, Tab. 2).<br>"Clicar e não gostar" é o motivo de existir o termo de satisfação (p.3). |
| 3 | Chen et al. *Top-K Off-Policy Correction for a REINFORCE Recommender System*. WSDM 2019 | 10.1145/3289600.3290999 · arXiv 1812.02353 | sim | PDF completo (`papers/`) | Satisfação de longo prazo (horizonte 4–10 h); não clicado = recompensa 0 (p.7).<br>Dados de log só cobrem o que a política antiga mostrou; exploração Boltzmann com 5% dos usuários: ViewTime +0,07% (p.7).<br>Correção top-K virou o modelo de produção (p.8). |
| 4 | Ie et al. *SlateQ*. IJCAI 2019 (versão longa arXiv 1905.12767) | 10.24963/ijcai.2019/360 | sim | PDF (versão longa, `papers/`) | Valor de longo prazo do slate decomposto por item, com modelo de escolha do usuário.<br>Itens do mesmo slate competem entre si.<br>Experimento no YouTube com ganho de engajamento sobre recomendação míope (números não extraídos). |
| 5 | Wang et al. *Surrogate for Long-Term User Experience in Recommender Systems*. KDD 2022 | 10.1145/3534678.3539073 | sim | só resumo (PDF do autor truncado) | Experiência de longo prazo = retorno à plataforma.<br>Sinais imediatos que predizem visitas ~5 meses depois viram recompensa de RL.<br>Corpo do paper (cold start, posição) não verificado. |
| 6 | Singh et al. *Better Generalization with Semantic IDs*. arXiv 2306.08121 / RecSys 2024 | 10.1145/3640457.3688190 | sim | PDF completo | ID de vídeo trocado por ID semântico do conteúdo (RQ-VAE).<br>Melhora generalização em vídeos novos e de cauda longa sem perder qualidade geral.<br>Métrica de ranking: CTR (AUC). |
| 7 | Wang, Lu et al. (c/ Goodrow) *Fresh Content Needs More Attention*. KDD 2023 | 10.1145/3580305.3599826 · arXiv 2306.01720 | sim (plataforma não nomeada) | PDF completo | Pilha dedicada a conteúdo novo: nomeação multi-funil + Thompson Sampling com prior global (≥ 100 impressões), "slot dedicado" (p.3).<br>Mais conteúdos atingem X interações positivas em 7 dias (Tab. 1).<br>Métrica de curto prazo: clique com ≥ 10 s. |
| 8 | Wang et al. (Google). *Learning from Negative User Feedback…*. RecSys 2023 | 10.1145/3604915.3610244 · arXiv 2308.12256 | sim (plataforma não nomeada) | PDF completo | Dislike/dispensa entram no objetivo; dislike cai 2,44%, mesmo criador 9,6% (p.3).<br>Quase nenhuma perda de viewers (−0,14%).<br>Feedback negativo reduz recomendações do mesmo criador. |
| 9 | Haroon et al. *Auditing YouTube's recommendation system…*. PNAS 120(50), 2023 | 10.1073/pnas.2213020120 | sim | só resumo | Auditoria externa (sock puppets), conteúdo político.<br>Recomendações personalizadas pelo histórico; "problemáticas" raras.<br>Não informa objetivo nem cold start. |
| 10 | Hosseinmardi et al. *Causally estimating the effect of YouTube's recommender…*. PNAS 121(8), 2024 | 10.1073/pnas.2313377121 · arXiv 2308.10398 | sim | só resumo | Bots contrafactuais; seguir só recomendação = menos partidário.<br>Barra lateral "esquece" em ~30 vídeos; home mais lenta.<br>Auditoria externa; não informa objetivo/cold start. |
| 11 | Goodrow. *On YouTube's recommendation system*. blog.youtube, 15/09/2021 | [link](https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/) | sim | página | Cliques, watch time, pesquisas 1–5 estrelas ("valued watch time" = 4–5), likes/shares/dislikes.<br>Sensacionalismo demovido desde 2015.<br>Não descreve cold start. |
| 12 | Central de Ajuda: *How YouTube recommendations work* | [link](https://support.google.com/youtube/answer/16089387?hl=en) | sim | página | Sinais incluem "Não tenho interesse", "Não recomendar canal", pesquisas.<br>Home ≈ histórico; Up Next ≈ vídeo atual.<br>Sem texto sobre vídeos novos. |
| 13 | Central de Ajuda: *Impressions and CTR FAQ* | [link](https://support.google.com/youtube/answer/7628154?hl=en) | sim | página | Metade dos vídeos entre 2–10% de CTR; < 1 semana pode fugir da faixa.<br>CTR alto + duração baixa = menos recomendado.<br>Home tem CTR menor. |
| 14 | Central de Ajuda: *A/B test titles & thumbnails* (Test & Compare) | [link](https://support.google.com/youtube/answer/16391400?hl=en) | sim | página | Até 3 variantes; vencedor por watch time share, não CTR.<br>Resultados: Winner / Performed Same / Inconclusive.<br>Desktop; ≤ ~2 semanas. |

**Não achados / não verificados (honestidade):**
- Creator Insider / Todd Beaupré sobre impressões e CTR: nenhuma fonte primária (vídeo/transcrição) localizada; só resumos de terceiros.
- Paper YouTube/Google descrevendo como "valued watch time" e "Não tenho interesse" entram na fórmula: **não existe nas buscas**; só descrição oficial.
- "Surveys with viewers" 2022–26: só o paper #2 (pesquisa com nota) e o blog #11. O trabalho de Wang 2022 (#5) foi lido só em resumo.
- #7 e #8 não nomeiam o YouTube no texto; a ligação com o YouTube é inferida pelos autores (Goodrow em #7) e **não** está escrita.
- Também baixei o paper Tang et al. 2023 (arXiv 2302.09178, estabilidade de treino multitarefa) mas não extraí; USM (2412.10674) e conformal (2507.16829) não parecem ser do YouTube.

## Parte 2: dados dos nossos canais
`dados/videos.csv`: 30 linhas, 47 colunas. Escopo: os 3 canais em produção + o histórico do mesmo canal do YouTube do Come Again (os 5 vídeos do antigo Clearance Required, slug `lugares-guerra-en`, mesmo `channel_id`). Em `canal` aparece o slug do banco.

| Canal (slug) | Vídeos no CSV | Observações |
|---|---|---|
| dossie-es | 19 (16 numerados + I_ehrH5Yrak KGB, lypeCOdLxjA MI6, 1TwfmhQiMY8 Yakuza, lznXz53WRo8 Núremberg, 7fvdCeXaag0 e Donlim7AJMg (GRU) + 1 Short) | Dois ids (GRU 7fvdCeXaag0 e Donlim7AJMg) vieram só do CSV do Studio: não estão em `youtube.videos`. `Donlim7AJMg` = vídeo errado que o Rodrigo subiu (conteúdo GRU com título de Yakuza); ficou público de 25/11 até a troca. `1_84PKeDlLc` é um Short (sem duração/analytics); a linha de `lznXz53WRo8` (Núremberg) é o vídeo 013. 018 e 019 não têm analytics (publicados 29–30/11). |
| em-relevo | 5 | CTR/impressões só para 2 (CSV de 14/11). |
| come-again | 1 (5VbgQq8fhyI, 29/11) | Sem analytics nem CTR; só Data API (253 views em 03/12). |
| lugares-guerra-en (= mesmo canal YT do Come Again) | 5 | CTR/impressões só do Midway (CSV 14/11). |

### CSVs do Studio (`~/.claude/uploads/c02cdd42-…/`)
Identificados pelo conteúdo (vídeo/título); período não vem dentro do arquivo (as datas de export vêm do mtime do arquivo; o banco `studio_video` guarda período = 28 dias terminando na véspera do export).
| Arquivo | Canal | Export | Notas |
|---|---|---|---|
| `81bca5c7-Dados_da_tabela.csv` | Dossier | 30/11 | O mais completo: 18 vídeos + total (impressões, CTR, % visualizada, espectadores únicos/novos/recorrentes, alcance único, inscritos). Usado para o `videos.csv`. |
| `4a6d7491`, `411e636e`, `1fc48f12`, `4dcfab4d`, `31cea5d5`, `b9ab098e`, `13390f02` | Dossier ou História (ver título dentro) | 09–28/11 | Exports anteriores (a maioria já carregada em `youtube.studio_video`); servem para a evolução de CTR. Mais recente prevalece no CSV de saída. |
| `1ffd8db6`, `d5b372a6`, `1a4909bd` | História em minutos | 14–20/11 | Fora do escopo desta coleta. |
| `79a7e772` | Em Relevo (2 vídeos) | 14/11 | Únicos números de CTR do Em Relevo. |
| `7b27961e` | Clearance Required/Come Again (Midway) | 14/11 | Único CTR desse canal. |
| `2cbf2c5a`, `801f669f`, `8e2bd698`, `5a8a58fe`, `5389ddd1`, `915380b4` | gráficos/totais diários (Dossier, História) | 09/11 | Séries diárias de views/duração média; não usadas. |

### Cobertura por métrica (n com valor / n do canal)
| Métrica | dossie-es (19) | em-relevo (5) | come-again (1) | lugares-guerra-en (5) |
|---|---|---|---|---|
| views (analytics) | 16 | 4 | 0 (só Data API) | 5 |
| impressões e CTR (Studio) | 17 | 2 | 0 | 1 |
| duração média / % assistido | 16 (analytics) + 17 (Studio) | 4 | 0 | 5 |
| retenção 30 s, 60 s, 50% | 16 | 4 | 0 | 5 |
| inscritos por mil views | 16 | 4 | 0 | 5 |
| tráfego (origem) | 16 | 4 | 0 | 5 |
| padrão do título/thumb (casado com o publicado) | 4 | 1 | 1 | 1 |
| tema "conhecido em ≤ 2 palavras" (manual) | 17 | 0 | 0 | 0 |
| WPM (da legendas.srt) | 12 | 5 | 1 | 5 |
| segundo em que a promessa é paga (texto do QA.md) | 5 | 1 | 0 | 0 |

Colunas principais (`dados/videos.csv`): `dias_desde_pub` (até 03/12/2026), `views_analytics` (soma de `analytics_video_dia`, só até `analytics_ate` = 28/11), `views_dataapi_hoje`, `dur_video_s`, `dur_media_s` e `pct_assistido_calc` (minutos ÷ views, analytics), `studio_*` (CTR, impressões, % visualizada, duração média, espectadores), `ret_30s`/`ret_60s`/`ret_50pct_video` (fração do público ainda assistindo; `analytics_retencao` com 100 pontos, na última leitura `ret_lido_em`), `inscritos_por_mil_views`, `likes_por_mil`, `compart_por_mil`, `trf_*` (% das views por origem; ver nota), `padrao_titulo`/`padrao_thumb`/`variante`/`embalagem_casada`, `tema_conhecido_2palavras`, `wpm`, `promessa_paga_qa_texto`.

### Lacunas e cuidados (não corrigidos, só registrados)
1. **CTR/impressões:** não vêm pela API; só nos CSVs que o Rodrigo mandou. Em Relevo: 2 de 5 (14/11, vídeos com ≤ 3 dias, CTR muito instável); Come Again: nenhum; Clearance Required: 1 de 5. Nenhum CSV do Studio exportado depois de 14/11 cobre esses canais.
2. **Período do CTR:** o CSV de 30/11 (Dossier) cobre aproximadamente 28 dias até 29/11 (inferido: não está no arquivo). Para vídeo novo, a CTR é de poucos dias; o Studio avisa que < 1 semana pode ter CTR fora da faixa. Não é a CTR do mesmo intervalo das views da API.
3. **Analytics pára em 28/11** (última coleta com dado fechado); 018 e 019 do Dossier e o Come Again (29/11+) não têm nada de analytics. `views_dataapi_hoje` (Data API, 03/12) é cumulativa e difere da soma até 28/11.
4. **Tráfego:** a API só dá `SUBSCRIBER`, `YT_OTHER_PAGE`, `YT_CHANNEL`, `RELATED_VIDEO`, `YT_SEARCH`, `NO_LINK_OTHER` etc.; **não existe coluna "Browse/Home" nem "Shorts" separada**: home/browse aparecem misturados em `YT_OTHER_PAGE`/`SUBSCRIBER`. Isso precisa ser lido com cuidado na análise.
5. **Retenção:** é a curva de audiência pública (100 pontos); 30 s e 60 s são aproximados para o ponto percentual mais próximo (resolução de 1% do vídeo ≈ 8 s em vídeos de ~14 min).
6. **Padrão de título/thumb:** `embalagem_variantes` tem 90 linhas (3 por vídeo) mas nenhuma `vencedora` marcada; casei a variante cujo título é igual ao título no ar (`embalagem_snapshot`). 7 casaram, 3 não (título mudou depois), 20 sem variantes (vídeos anteriores ao `EMBALAGEM.md`). Ou seja, o padrão é conhecido só para uma minoria. `reembalagem` e `padrao_thumb_placar` não têm resultados (todos `com_resultado = 0`).
7. **Tema conhecido em ≤ 2 palavras:** classificação **manual** minha, só para o Dossier (CIA, Mossad, FBI, Cosa Nostra, Masones, Inquisição, Gestapo, KGB, MI6, Núremberg, Yakuza, 'Ndrangheta = sim; SS e "Mafia siciliana 1962" = parcial). Critério subjetivo; deve ser revisto na análise.
8. **Promessa paga:** só aparece em prosa nos `QA.md` recentes (campo livre copiado em `promessa_paga_qa_texto`; não parseei o segundo). `legendas.srt` existe para quase todos, mas ancorar o segundo exige leitura caso a caso. Não feito para os 5 sem QA.
9. **WPM:** palavras da `legendas.srt` ÷ duração total (inclui pausas; só vídeos com `pasta`). Dossier ≈ 137–147 (12 de 19); Em Relevo ≈ 144–164; Clearance/Come Again ≈ 153–177.
10. **Amostra muito pequena** e heterogênea: 28 dias de vida, Dossier com vídeos de 45 a 49 mil views e vários com < 300 views; Em Relevo e Come Again com 4–253 views. Sem N suficiente para correlação robusta por canal.
11. **Vídeo "errado" (Donlim7AJMg) e Yakuza/GRU:** títulos trocados e republicações. Os metadados do CSV de 30/11 refletem os títulos atuais; cuidado na análise de título × desempenho.
12. **Reporting API** (impressões diárias por vídeo) existe no banco (`alcance_diario`, `reporting_*`) mas **não foi cruzada** nesta coleta; vale checar na análise se cobre CTR diário.

### Reprodução
Script: `dados/coleta.py` (lê o banco só com SELECT, os CSVs do Studio e os `QA.md`/`legendas.srt` dos vídeos; grava `dados/videos.csv`). Refazer: `tools/.venv/bin/python -I relatorios/algoritmo-yt-2026-12-03/dados/coleta.py` a partir de `fabrica-youtube/`.
