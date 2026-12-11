# lore Tolkien fr · COLETA (11/12/2026)

Só coleta, sem conclusão (a análise é outro job). Ferramenta: `tools/mineracao/` (`minerar.py`); método em `playbooks/mineracao-navegada.md`.

## Parâmetros

- nicho `lore Tolkien fr` · idioma/país `fr-FR` · perfil de navegador novo `youtube-miner-lotr-fr`, sem login, WARP proxy · 27 termos de busca · 20 vídeos a assistir (≥ 75s) · 4 rodadas de home

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `videos.csv` | 953 vídeos vistos (busca, relacionados, home) com dados da API: views, data, duração, VPH, mediana do canal, × mediana, outlier, origem, termo |
| `videos-canais-12m.csv` | 4954 vídeos dos últimos 12 meses dos canais selecionados |
| `canais.csv` | 40 canais: inscritos, mediana, longos 12 m, máximo, % ≥ 3× a mediana, aparições |
| `autocomplete.json` | 76 consultas, 433 sugestões distintas |
| `home-rodadas.md/.csv` | o que a home recomendou em cada rodada + vídeos assistidos |
| `palavras.csv` | palavras/bigramas (≥ 4 ocorrências em outliers): frequência em outliers × comuns e lift (corpora `todos` e `titulos_de_nicho`) |
| `thumbs.csv` + `thumbs/mosaico-N.jpg` | outliers de nicho em mosaicos numerados; **texto_thumb a preencher na análise** (ler os mosaicos) |
| `bruto/` | busca, assistidos, home, API |

## Números brutos

- **Busca:** 27 termos, 392 resultados únicos.
- **Reprodução:** 20 vídeos abertos, 20 com ≥ 60 s de reprodução confirmada (100%). Status: tocou 17, anuncio_pulado 3.
- **Relacionados coletados:** 429 itens únicos (total de vídeos vistos: 953).
- **Home (atenção):** R1 (home fria, sem login, fr-FR) veio **vazia** (a página só mostrou o menu e o convite a entrar); não há dado de home fria. R1: 0 itens; R2: 196 itens; R3: 244 itens; R4: 196 itens (detalhe em `home-rodadas.md`).
- **Autocomplete, palavras mais frequentes** (nº de sugestões que contêm): anneaux 77, tolkien 72, sauron 63, des 62, gandalf 61, seigneur 59, lore 46, silmarillion 36, elf 33, terre 25, milieu 25, balrog 25, rings 19, pouvoir 18, histoire 18.

## Limitações

- VPH = views ÷ horas desde a publicação (média de vida inteira). Mediana do canal = últimos 30 vídeos longos (> 180 s), só para os canais selecionados.
- Canais grandes fora do nicho entram pela regra de frequência: usar o corpus `titulos_de_nicho` de `palavras.csv`.
- Home sem login depende do histórico: R1 pode vir vazia; R2+ refletem os vídeos assistidos (viés proposital).
- Texto das thumbs sem OCR (ler os mosaicos). Cota da API: poucas centenas de unidades, sem `search.list`. Custo pago: US$ 0.


## Parte A · nossos vídeos (banco `vida`, só leitura)
Arquivos: `nossos-videos.csv` (todas as colunas), `nossos-tendencia.csv` (views por semana e inscritos), `nossos-trafego-detalhe.csv`, `nossos-alcance.csv` (impressões e views por vídeo × origem, tabela `alcance_diario`; os códigos de `origem` não estão documentados, `''` é o total de impressões), `nossos-ab.csv` (A/B: só o 002 tem 3 variantes A/B/C, sem vencedora marcada). **11 vídeos publicados** (2 da v2 do canal relançado em 11/2026 e 9 antigos de 09–10/2024; os antigos não têm `numero`/duração no banco).

| nº | título | publicado | dur (s) | views (analytics) | 48h / 7d / 28d | % média vista | origem: busca / relacionados / outros / inscritos |
|---|---|---|---|---|---|---|---|
| 1 | Quelles étaient les plus grandes villes de la Terre du Milie | 2026-11-02 | 499 | 69 | 36 / 61 / 68 | 13.2% | 0.417 | 5 / 0 / 1 / 61 |
| 2 | La vraie mission de Radagast le Brun | 2026-12-05 | 706 | 170 | 89 / 170 / 170 | 18.7% | 0.558 | 3 / 0 / 1 / 160 |
| (canal antigo) | L'Histoire De La Moria (Khazad-Dûm) - Le royaume des nains | 2024-10-21 |  | 547 | 303 / 393 / 407 | 41.7% |  | 54 / 18 / 14 / 379 |
| (canal antigo) | L'histoire complète de Legolas | 2024-10-16 |  | 434 | 66 / 120 / 129 | 40.4% |  | 82 / 45 / 6 / 253 |
| (canal antigo) | Les voyages complets de Legolas | 2024-10-12 |  | 80 | 52 / 79 / 80 | 27.2% |  | 0 / 3 / 1 / 56 |
| (canal antigo) | L'histoire complète des Nazgûl | J.R.R Tolkien | 2024-10-09 |  | 1771 | 399 / 1366 / 1517 | 24.5% |  | 46 / 44 / 48 / 1314 |
| (canal antigo) | Pourquoi Frodon a-t-il dû quitter la Terre du Milieu ? | 2024-10-05 |  | 7453 | 653 / 3465 / 4525 | 41.9% |  | 1657 / 1055 / 136 / 4149 |
| (canal antigo) | L'histoire de l'anneau de pouvoir | 2024-09-30 |  | 1983 | 1273 / 1725 / 1929 | 35.6% |  | 39 / 349 / 47 / 1407 |
| (canal antigo) | L'HISTOIRE DE L'ANNEAU | 2024-09-28 |  | 34 | 33 / 34 / 34 | 72.9% |  | 0 / 0 / 0 / 14 |
| (canal antigo) | Que s'est il passé avec les orcs après que l'Anneau a été dé | 2024-09-22 |  | 16386 | 351 / 6124 / 15841 | 35.9% |  | 146 / 2303 / 238 / 13258 |
| (canal antigo) | Que s'est-il passé avec les orcs après que l'Anneau a été dé | 2024-09-04 |  | 10 | 6 / 8 / 10 | 23.2% |  | 1 / 0 / 1 / 5 |

Notas: CTR e impressões por **Studio** (`studio_video`) não existem para estes vídeos (0 linhas); as impressões vêm de `alcance_diario` (ver `nossos-alcance.csv`; CTR calculado views/impressões na origem '3'/'5' = 18–33%, mas o código da origem não é documentado). Curva dos primeiros 60 s: só dos vídeos 001 e 002 há `analytics_retencao` com `audiencia_10s/30s/60s` em `nossos-videos.csv`. Dados de tráfego por vídeo estão nas colunas `trafego_*`. Inscritos ganhos/perdidos: colunas `insc_ganhos`/`insc_perdidos`. Evolução semanal e inscritos (snapshots de `metricas_canal`, 158 linhas): `nossos-tendencia.csv`.

## Parte C · números
- `vencedores.csv`: **138 vencedores** e 280 floppados (longos ≥ 8 min, ≤ 18 meses, tema Tolkien por regex de título; exclui trailers/clips/música/sono por regex). Vencedores de canais **< 50 mil inscritos ou < 12 meses**: ver coluna `destaque_pequeno_novo` (241 linhas no total entre as duas classes). Atenção: canais sem mediana na lista de 40 entram só por VPH > 500 e podem ser de fora do nicho (ruído); as linhas com `x_mediana` preenchida são as confiáveis.
- `duracao.csv` (últimos 12 meses): `<12` min 134 vídeos, mediana 22 mil views, 11,9% ≥ 3×; `12–20` 264, 18 mil, 9,8%; `20–30` 151, 25 mil, 25,6%; `30–45` 102, 22 mil, 14,9%; `45+` 297, mediana **885** views, 7,5% (puxada para baixo por audiobooks/leituras e vídeos de sono de 2–3 h: Fausthea 137 vídeos 45+, Fantasy pour Dormir).
- `palavras.csv`: o lift do corpus `titulos_de_nicho` está dominado por padrões de **canal** (séries de títulos de Nerd of the Rings, ClipZone, "Lecture : Le Hobbit, chapitre N"); ler com essa ressalva. Palavras com lift > 5 e n ≥ 6: `travels`/`complete travels` (40×; todos de um canal), `the history of`/`history of` (7×), `lore of` (7,1×), `4k` (6,7×; JoBlo), `l'histoire des` (5,8×). Palavras com lift < 1: `seigneur des anneaux` (0,65), `silmarillion` (0,63), `lotr` (0,62).
- **Fichas:** `fichas/` com 13 (10 vencedores + 3 floppados): transcrição Whisper small até 15 min com timestamps, contact sheets (1º minuto a cada 2 s; até 15 min a cada 15 s), cortes (scene > 0,3) e `.md` com anotações. Música e SFX não foram analisados (só imagem e texto). Lista em `lista-fichas.txt`; o download do LudoVerse falhou na 1ª tentativa e funcionou na 2ª.
- **Thumbs:** `thumbs/mosaico-1..4.jpg` (48 maiores outliers absolutos, `thumbs.csv` com texto/tipo/rosto/cor preenchidos), `thumbs/mosaico-vencedores-pequenos.jpg` (24 vencedores de canais pequenos/novos), `thumbs/mosaico-floppados-pequenos.jpg` (12), `thumbs/mosaico-nossas.jpg` (as 11 nossas), todos em `thumbs-vencedores.csv` (texto, nº de palavras, tipo de imagem, rosto, cor, composição).

## Tabela família de tema × canais (vídeos distintos de nicho vistos; regex do título; um vídeo pode estar em mais de uma família)
| Família | vídeos | busca | relacionados | home R2 / R3 / R4 | mediana de views | % outlier ≥ 3× (n com mediana do canal) |
|---|---|---|---|---|---|---|
| Sauron/Anneau/Nazgûl | 308 | 197 | 135 | 15 / 21 / 12 | 105.769 | 56.0 (n=150) |
| Silmarillion/Premier Âge/Valar/Morgoth | 143 | 106 | 53 | 5 / 6 / 1 | 86.450 | 57.5 (n=73) |
| Rings of Power (série)/films/différences | 118 | 79 | 41 | 5 / 9 / 3 | 71.034 | 38.8 (n=49) |
| Histoire complète/Compilation/Long format | 110 | 76 | 49 | 3 / 7 / 3 | 192.264 | 67.1 (n=82) |
| Elfes (Galadriel/Elrond/Legolas…) | 47 | 36 | 17 | 0 / 1 / 1 | 126.263 | 68.0 (n=25) |
| Théories/Et si/Pourquoi (mystère) | 45 | 29 | 19 | 3 / 5 / 5 | 135.467 | 60.0 (n=25) |
| Nains/Moria/Erebor | 41 | 26 | 17 | 1 / 1 / 2 | 105.549 | 60.9 (n=23) |
| Hobbits/Frodon/Bilbo | 40 | 25 | 12 | 3 / 4 / 3 | 227.605 | 62.5 (n=8) |
| Númenor/Second Âge | 32 | 30 | 4 | 1 / 0 / 0 | 78.627 | 58.3 (n=12) |
| Gandalf/Istari/Radagast | 31 | 19 | 11 | 1 / 1 / 1 | 168.482 | 68.4 (n=19) |
| Gondor/Rohan/Hommes/Rois | 25 | 10 | 18 | 2 / 0 / 1 | 100.566 | 66.7 (n=21) |
| (outros do nicho) | 22 | 13 | 7 | 0 / 2 / 2 | 59.129 | 54.5 (n=11) |
| Sommeil/ambiance (long) | 19 | 10 | 11 | 0 / 0 / 0 | 96.773 | 50.0 (n=4) |

Script: `familias.py`. "% outlier" usa só vídeos de canais com mediana calculada (40 canais) e esses canais foram selecionados por aparecerem como nicho, então a % é alta em todas as famílias (viés de seleção); comparar famílias entre si, não com 3×.

## Home por rodada (detalhe em `home-rodadas.md`)
R1 vazia (ver acima). R2 (após 5 vídeos de Tolkien assistidos): 196 itens, 39 de nicho (20%), canais recorrentes Thérapie Geek, Nerd Curioso, Ledy, FILMEJA1, Think Story; títulos de nicho: Saroumane devenu méchant (Thérapie Geek 324 mil), Anneau Unique (DATMAN 316 mil), Ledy Sauron 2º Âge (78 mil), Création de la Terre du Milieu (Les Objets Fantastiques 79 mil). R3 (10 assistidos): 244 itens, 62 de nicho (25%), recorrentes LudoVerse (6), Glaz (6), Thérapie Geek, Mestre Thibaut. R4 (15): 196 itens, 33 de nicho (17%); recorrentes fora do nicho (Le Parisien, DATMAN, Amixem), com Rings And Revalations (4) no nicho. Os 20 vídeos assistidos tocaram ≥ 60 s (reprodução 100%).

## Arquivos adicionais
`parteA.py`, `vencedores.py`, `familias.py`, `ficha2.py`, `rodar-fichas.sh`, `mosaicos_extra.py` (scripts usados), `termos-origem.md`, `termos.txt`.
