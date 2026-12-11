# história mundial pt-BR · COLETA (11/12/2026)

Só coleta, sem conclusão (a análise é outro job). Ferramenta: `tools/mineracao/` (`minerar.py`); método em `playbooks/mineracao-navegada.md`.

## Parâmetros

- nicho `história mundial pt-BR` · idioma/país `pt-BR` · perfil de navegador novo `youtube-miner-historia-ptbr`, sem login, WARP proxy · 27 termos de busca · 20 vídeos a assistir (≥ 75s) · 4 rodadas de home

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `videos.csv` | 1036 vídeos vistos (busca, relacionados, home) com dados da API: views, data, duração, VPH, mediana do canal, × mediana, outlier, origem, termo |
| `videos-canais-12m.csv` | 5339 vídeos dos últimos 12 meses dos canais selecionados |
| `canais.csv` | 40 canais: inscritos, mediana, longos 12 m, máximo, % ≥ 3× a mediana, aparições |
| `autocomplete.json` | 67 consultas, 577 sugestões distintas |
| `home-rodadas.md/.csv` | o que a home recomendou em cada rodada + vídeos assistidos |
| `palavras.csv` | palavras/bigramas (≥ 4 ocorrências em outliers): frequência em outliers × comuns e lift (corpora `todos` e `titulos_de_nicho`) |
| `thumbs.csv` + `thumbs/mosaico-N.jpg` | outliers de nicho em mosaicos numerados; **texto_thumb a preencher na análise** (ler os mosaicos) |
| `bruto/` | busca, assistidos, home, API |

## Números brutos

- **Busca:** 27 termos, 463 resultados únicos.
- **Reprodução:** 20 vídeos abertos, 19 com ≥ 60 s de reprodução confirmada (95%). Status: tocou 17, tocou_apos_anuncio 2, falhou_autoplay 1.
- **Relacionados coletados:** 455 itens únicos (total de vídeos vistos: 1036).
- **Home:** R1: 0 itens; R2: 198 itens; R3: 198 itens; R4: 242 itens (detalhe em `home-rodadas.md`).
- **Autocomplete, palavras mais frequentes** (nº de sugestões que contêm): história 121, guerra 100, resumo 83, historia 70, completa 64, porque 60, império 60, minutos 57, imperio 46, idade 43, brasil 38, civilização 34, curiosidades 33, media 25, que 20.

## Limitações

- VPH = views ÷ horas desde a publicação (média de vida inteira). Mediana do canal = últimos 30 vídeos longos (> 180 s), só para os canais selecionados.
- Canais grandes fora do nicho entram pela regra de frequência: usar o corpus `titulos_de_nicho` de `palavras.csv`.
- Home sem login depende do histórico: R1 pode vir vazia; R2+ refletem os vídeos assistidos (viés proposital).
- Texto das thumbs sem OCR (ler os mosaicos). Cota da API: poucas centenas de unidades, sem `search.list`. Custo pago: US$ 0.

---
# ACRÉSCIMO do job miner3-historia-coleta (11/12/2026) — Partes A, B (resumo) e C

Só fatos e números, **sem conclusão**. Perfil `youtube-miner-historia-ptbr`, `--hl pt --gl BR`, sem login, WARP proxy. Custo pago US$ 0.

## Parte A · Diagnóstico interno do `historia-ptbr` (banco `vida`, só leitura)
Arquivos: `nossos-videos.csv` (1 linha por vídeo com `youtube_id`: 16), `nossos-tendencia.csv` (views por semana e inscritos), `nossos-trafego-detalhe.csv` (top 60 de relacionados/busca/canal por vídeo de origem), `parteA.py` (reproduz).

Fontes: `youtube.videos` (título, data, duração, bíblia v1/v2), `analytics_video_dia` (views 48 h/7 d/28 d, minutos, inscritos), `analytics_retencao` (curva por ratio, última rodada; "aud. 30 s/60 s" = audiência relativa no ponto mais próximo de 30/60 s ÷ duração), `studio_video` (CTR, impressões, % visualizada), `analytics_trafego`, `analytics_trafego_detalhe`, `embalagem_variantes`, `metricas_canal`.

**Faltas de dado:** (1) `studio_video` só tem export até **19/11/2026** (3 exportações: 09/11, 14/11 e 20/11; 10 vídeos na última) e só para os vídeos 1–9; vídeos 10–17 não têm CTR/impressões (`*` = CTR/impressões de 20/11, período 23/10–19/11, não é vida inteira). (2) `alcance_diario` (impressões por origem) está no banco mas `origem` vem como código numérico/nulo sem tabela de tradução; não usei. (3) `embalagem_variantes`: 5 vídeos têm as 3 variantes A/B/C (EUA, Portugal, URSS, Inglaterra, Espanha, Cuba, Argentina), **nenhuma com `vencedora` nem `share_pct` preenchidos** (nenhum resultado do "Testar e comparar" registrado). (4) Vídeo 15 (Argentina) não tem `youtube_id`; vídeos 9, 10, 11, 13–17 estão `pronto` no banco sem `publicado_em` (mas têm `youtube_id` e views no Analytics). (5) Os títulos do banco são os de produção; a tabela `reembalagem` (14/11/2026, `pesquisa/reembalagem-2026-11-14/PROPOSTAS.md`) tem as trocas de título dos 001–007 (ex.: Egito → "Como um RIO manteve o Egito vivo por 7.000 anos", Índia → "5.000 ANOS de Índia em 19 minutos"); o `analytics_trafego_detalhe` mostra esses títulos novos no ar. As views abaixo juntam a vida inteira de cada vídeo sob o mesmo `youtube_id`.

Canal (`metricas_canal`): 11/12/2026 = **29 inscritos**, 2.711 views totais, 16 vídeos (39 snapshots desde 02/11). Views por semana (Analytics, soma dos vídeos): semana de 02/11 = 284; 09/11 = 893; 16/11 = 502 (demais semanas em `nossos-tendencia.csv`). Tráfego total do canal (soma `analytics_trafego`): inscritos 1.469; relacionados 937; busca 117; sem link/outro 52; página do canal 41; outras páginas 40; tela final 5; playlist 3; URL externa 2.

Tabela por vídeo (`*` = Studio, 23/10–19/11; aud. = fração da audiência ainda assistindo; tráfego = views de inscritos / relacionados / busca / outros):

| # | bíblia | título (banco) | 1ª data c/ views | min | views | 48h | 7d | 28d | CTR* | impr.* | % visualiz.* | aud. 30 s | aud. 60 s | inscr. | tráfego: inscritos/relac./busca/outros |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | v1 | A história INTEIRA do Egito em 17 minutos | 11-03 | 17 | 602 | 29 | 191 | 580 | 5.58 | 3421 | 44.49 | 0.761 | 0.654 | 6 | 336/229/13/24 |
| 2 | v1 | A HISTÓRIA COMPLETA da Índia em 19 minutos | 11-03 | 19 | 306 | 28 | 163 | 301 | 3.99 | 2707 | 41.79 | 0.744 | 0.646 | 3 | 111/170/12/13 |
| 3 | v1 | A história INTEIRA do Irã em 18 minutos | 11-07 | 18 | 45 | 7 | 23 | 45 | 4.88 | 287 | 42.89 | 0.886 | 0.686 | 1 | 12/23/5/5 |
| 4 | v1 | A história INTEIRA da China em 16 minutos | 11-08 | 16 | 449 | 7 | 318 | 447 | 4.09 | 2397 | 39.84 | 0.706 | 0.578 | 4 | 299/130/3/17 |
| 5 | v1 | A história INTEIRA do Brasil em 17 minutos | 11-09 | 17 | 135 | 26 | 82 | 134 | 3.60 | 749 | 43.00 | 0.708 | 0.584 | 4 | 34/73/16/12 |
| 6 | v2 | A história INTEIRA de Roma em 17 minutos | 11-12 | 17 | 6 | 1 | 3 | 6 | 1.33 | 75 | 80.57 |  |  | 0 | 0/2/0/4 |
| 7 | v2 | A história INTEIRA da Rússia em 17 minutos | 11-13 | 17 | 127 | 19 | 39 | 127 | 7.49 | 227 | 42.64 | 0.699 | 0.518 | 3 | 26/68/15/18 |
| 8 | v2 | A história INTEIRA da França em 15 minutos | 11-15 | 15 | 56 | 12 | 22 | 56 | 2.63 | 114 | 67.20 | 0.667 | 0.444 | 1 | 17/19/15/6 |
| 9 | v2 | A história INTEIRA da Alemanha em 17 minutos | 11-16 | 17 | 100 | 19 | 39 | 100 | 3.36 | 149 | 31.60 | 0.722 | 0.667 | 0 | 43/42/9/6 |
| 10 | v2 | O Japão COPIAVA todo mundo. Por que ninguém o  | 11-18 |  | 28 | 1 | 12 | 28 | 0.00 | 15 |  |  |  | 0 | 15/5/6/2 |
| 11 | v2 | Os EUA prometeram o que NÃO cumpriam. Como vir | 11-20 | 16 | 15 | 12 | 13 | 15 |  |  |  |  |  | 1 | 3/8/3/1 |
| 12 | v2 | A fronteira de Portugal é QUASE a mesma desde  | 11-21 | 16 | 212 | 147 | 209 | 212 |  |  |  | 0.711 | 0.615 | 0 | 135/66/6/5 |
| 13 | v2 | A URSS chegou ao ESPAÇO. Por que faltava comid | 11-23 | 16 | 11 | 4 | 8 | 11 |  |  |  |  |  | 0 | 1/5/4/1 |
| 14 | v2 | A Inglaterra IMPORTAVA reis. Como mandou em 1/ | 11-25 |  | 281 | 136 | 266 | 281 |  |  |  |  |  | 1 | 213/46/6/16 |
| 16 | v2 | A Espanha juntou meio mundo. Por que não junta | 11-27 | 17 | 262 | 45 | 255 | 262 |  |  |  | 0.536 | 0.42 | 1 | 213/34/3/13 |
| 17 | v2 | Cuba adoçava o MUNDO. Por que dependia de um p | 11-29 | 17 | 29 | 22 | 23 | 29 |  |  |  | 0.929 | 0.643 | 1 | 11/17/1/0 |

- **v1 (001–005, 03–09/11)**, só os com views (n=5): mediana de views 306.0; mediana 7 d 163.0; mediana CTR Studio* 4.09; mediana de audiência a 30 s 0.744; a 60 s 0.646; mediana de views vindas de relacionados 130.0, de busca 12.0

- **v2 (006+)**, só os com views (n=11): mediana de views 56.0; mediana 7 d 23.0; mediana CTR Studio* 2.63; mediana de audiência a 30 s 0.705; a 60 s 0.567; mediana de views vindas de relacionados 19.0, de busca 6.0

Comparação v1 × v2 (só observação numérica; os v2 estão online há menos tempo e os v1 foram reembalados em 14/11; n pequeno).

## Parte B · Mineração navegada
- **Termos:** 27 em `termos.txt`, origem em `termos-origem.md`. Autocomplete: 67 consultas, 577 sugestões distintas (`autocomplete.json`).
- **Busca:** 463 resultados únicos; **vistos 1.036 vídeos** (busca 321, relacionados 331, abas de canal e combinações o resto, home); **40 canais** em `canais.csv` (+ 5.339 vídeos de 12 m em `videos-canais-12m.csv`).
- **Reprodução: 19/20 = 95%** (≥ 60 s confirmados; `tocou` 17, `tocou_apos_anuncio` 2, `falhou_autoplay` 1: `tZ1dZu7Cv0U` "Por que as Civilizações Caem?" (título com hashtags), ficou em 0 s; os relacionados dele foram coletados normalmente).
- **Home:** R1 (fria) vazia; R2 198, R3 198, R4 242 itens (resumo por rodada no fim de `home-rodadas.md`).
- **Termos assistidos (20):** Brasil (2), Roma (3), império mongol/otomano/persa, Egito, Mesopotâmia, Idade Média (2), guerras mundiais (2), etc. (lista em `home-rodadas.md`, seção "Vídeos assistidos").
- **Observação de ferramenta:** a lista de "vencedores" do `minerar.py` (`outlier`) só existe para os 40 canais selecionados (viés: canais escolhidos por terem aparições); por isso `% outlier` na tabela abaixo é alta e não representa o nicho inteiro.
- **Homônimo:** existem **dois** canais chamados "História em Minutos/minutos" que não são o nosso nem o History in Minutes (em inglês, que não apareceu na busca em pt-BR): `UC7OaGukuW-WoPt83vmNPyPg` (48 mil inscritos; histórias de terror "ENTERREI MINHA NOIVA EM 1984…", mediana de 29 mil, uma de 685 mil) e `UCuquAW2-sxlV0G4N9RuvqaQ` (6,1 mil inscritos, criado 23/08/2026; "Toda a história da Rússia em 37 minutos" 277 mil views, "…da França em 38 minutos" 208 mil). Nosso canal: `UCpw08sVZG1QZp-3spPcwWxQ`.

### Tabela família de tema × (busca, relacionados, home, mediana, % outlier) — `familias.csv`
Vídeos longos únicos de título de nicho, `videos.csv`; uma família por título pode se sobrepor (um título casa mais de uma). `% outlier` só entre os que têm mediana de canal.

| Família | vídeos | busca | relacionados | home R2 | R3 | R4 | mediana views | % outlier (n com mediana) |
|---|---|---|---|---|---|---|---|---|
| Formato "toda a história/em X minutos" | 166 | 113 | 58 | 15 | 12 | 16 | 114.189 | 73.4 (79) |
| Impérios (otomano/mongol/persa/inca…) | 136 | 96 | 40 | 9 | 8 | 13 | 74.062 | 63.1 (65) |
| Egito/Mesopotâmia/Antiguidade | 117 | 92 | 25 | 8 | 6 | 10 | 131.100 | 76.9 (52) |
| Brasil | 88 | 38 | 43 | 11 | 7 | 10 | 239.077 | 72.2 (36) |
| Roma/Grécia | 88 | 44 | 42 | 12 | 11 | 15 | 90.391 | 65.7 (35) |
| Mistérios/curiosidades | 73 | 48 | 23 | 6 | 3 | 6 | 77.295 | 68.4 (19) |
| Guerras mundiais/Nazismo | 66 | 40 | 36 | 1 | 1 | 3 | 377.970 | 73.7 (38) |
| (outros do nicho) | 63 | 20 | 42 | 1 | 3 | 2 | 185.222 | 32.3 (31) |
| Reis/rainhas/pessoas | 48 | 24 | 20 | 9 | 6 | 8 | 74.804 | 50.0 (12) |
| Idade Média/Cruzadas/Vikings | 48 | 32 | 18 | 1 | 0 | 3 | 135.371 | 54.5 (22) |
| Revoluções | 40 | 37 | 3 | 2 | 2 | 1 | 170.919 | 68.2 (22) |
| Mapas | 25 | 21 | 4 | 0 | 0 | 0 | 56.818 | 25.0 (4) |
| Guerra Fria/URSS/Rússia | 11 | 5 | 7 | 1 | 1 | 1 | 392.324 | 85.7 (7) |

## Parte C · Vencedores × floppados
Arquivos: `vencedores.csv`, `duracao.csv`, `palavras.csv`, `fichas/`, `thumbs/`, `thumbs.csv`, `thumbs-vencedores.csv`, `vencedores.py`.

### Palavras (lift em títulos de outliers × comuns; corpus `titulos_de_nicho`, n_outliers ≥ 6, top 22 por lift) — `palavras.csv`
| termo | tipo | n outliers | % outl. | n comuns | % comuns | lift |
|---|---|---|---|---|---|---|
| saber | palavra | 8 | 2.1 | 0 | 0.0 | 42.65 |
| você precisa | bigrama | 7 | 1.8 | 0 | 0.0 | 37.32 |
| precisa | palavra | 7 | 1.8 | 0 | 0.0 | 37.32 |
| desenhe | palavra | 7 | 1.8 | 0 | 0.0 | 37.32 |
| que desenhe | bigrama | 7 | 1.8 | 0 | 0.0 | 37.32 |
| quer que | bigrama | 7 | 1.8 | 0 | 0.0 | 37.32 |
| precisa saber | bigrama | 6 | 1.5 | 0 | 0.0 | 31.99 |
| história quer | bigrama | 6 | 1.5 | 0 | 0.0 | 31.99 |
| matéria | palavra | 6 | 1.5 | 0 | 0.0 | 31.99 |
| toda matéria | bigrama | 6 | 1.5 | 0 | 0.0 | 31.99 |
| temporada 1 | bigrama | 6 | 1.5 | 0 | 0.0 | 31.99 |
| sob fogo | bigrama | 6 | 1.5 | 0 | 0.0 | 31.99 |
| fogo américa | bigrama | 6 | 1.5 | 0 | 0.0 | 31.99 |
| 1 ep | bigrama | 6 | 1.5 | 0 | 0.0 | 31.99 |
| latina temporada | bigrama | 6 | 1.5 | 0 | 0.0 | 31.99 |
| desafio | palavra | 6 | 1.5 | 0 | 0.0 | 31.99 |
| desafio sob | bigrama | 6 | 1.5 | 0 | 0.0 | 31.99 |
| temporada | palavra | 6 | 1.5 | 0 | 0.0 | 31.99 |
| latina | palavra | 7 | 1.8 | 1 | 0.1 | 12.44 |
| américa latina | bigrama | 7 | 1.8 | 1 | 0.1 | 12.44 |
| episódio completo | bigrama | 6 | 1.5 | 1 | 0.1 | 10.66 |
| episódio | palavra | 9 | 2.3 | 2 | 0.19 | 9.6 |

### Duração (vídeos longos de tema, 12 m, todos os canais) — `duracao.csv`
- <12 min: n=295. mediana de views 8.995. % ≥ 3× a mediana do canal 9.9 (27/272)
- 12-20 min: n=396. mediana de views 45.399. % ≥ 3× a mediana do canal 13.1 (44/337)
- 20-30 min: n=250. mediana de views 85.833. % ≥ 3× a mediana do canal 21.3 (43/202)
- 30-45 min: n=175. mediana de views 42.135. % ≥ 3× a mediana do canal 36.8 (49/133)
- 45+ min: n=339. mediana de views 13.271. % ≥ 3× a mediana do canal 32.1 (98/305)

### Vencedores × floppados — `vencedores.csv`
- vencedores (≥ 3× a mediana ou VPH > 500; ≥ 8 min; ≤ 18 meses; título de tema): 327; floppados (≤ 0,5×): 265
- vencedores de canais pequenos/novos (< 50 mil inscritos ou canal < 12 meses, só canais de `canais.csv`): 104
- limitação: vencedores de canais fora de `canais.csv` não têm mediana nem inscritos (entram só por VPH > 500)

Canais pequenos/novos que pegam (maior × mediana, 1 por canal):

| canal | inscritos | título | views | × mediana | dur. (min) | publicado |
|---|---|---|---|---|---|---|
| Atlas das Eras | 3140 | 3.000 Anos em 25 Minutos: Toda a História do Egito Antigo | 311006 | 451.39 | 24.9 | 2026-11-05 |
| História em minutos | 6130 | Toda a história da Rússia em 37 minutos | 277326 | 86.34 | 37.4 | 2026-10-19 |
| La Historia del Mundo | 80900 | Cómo Fue La Caída De Roma: El Colapso De Un Imperio Milenario | 2807220 | 69.33 | 27.0 | 2026-02-21 |
| Atlas das Civilizações | 8080 | 5000 Anos de Segredos: A Verdade Proibida do Egito Antigo (Reconstitui | 143627 | 59.2 | 43.0 | 2026-01-29 |
| History Easy Guide | 5090 | A Primeira Guerra Mundial em 17 minutos (1914–1918) | 279740 | 36.57 | 17.5 | 2026-10-28 |
| História do Mundo | 18200 | A Queda do Império Inca. O Final Que Ninguém Esperava | 472846 | 25.28 | 82.6 | 2026-06-06 |
| História em Minutos | 48000 | ENTERREI MINHA NOIVA EM 1984... UMA SEMANA DEPOIS, RECEBI UM RECADO DE | 685346 | 23.4 | 23.0 | 2026-05-26 |
| Ampulheta | 41200 | SEGUNDA GUERRA MUNDIAL: do primeiro tiro ao último dia | 1756265 | 20.72 | 49.0 | 2026-10-26 |
| Era Humana | 18500 | Toda a História das Civilizações Antigas | Documentário | 538568 | 20.12 | 134.5 | 2025-08-25 |
| História do Mundo em HQ | 30200 | Rússia: 1.200 Anos de Conquistas, Guerras e Poder que Mudaram o Mundo | 205029 | 16.95 | 141.1 | 2026-03-26 |
| Epopeia | 4120 | PRIMEIRA GUERRA MUNDIAL: a história completa | 182918 | 15.24 | 60.1 | 2026-11-07 |
| Descanse com Histórias | 30700 | Durma Com História | Como os mercadores medievais dormiam nas estradas | 88993 | 8.63 | 177.1 | 2025-12-24 |
| História na Marra | 18300 | Como a dinastia MAIS PODEROSA da Europa perdeu tudo | 206680 | 7.37 | 24.9 | 2026-10-12 |

Lift de palavras: o topo é dominado por ruído de séries/canais grandes ("quer que desenhe", "toda matéria", "temporada", "sob fogo", "história quer"). Termos com `n_outliers` ≥ 6 e lift útil estão no CSV; use o filtro por canal pequeno para a análise.

### Fichas (13, em `fichas/`): 10 vencedores + 3 floppados
Transcrição pt (Whisper small) e cortes só dos **primeiros 15 min** (`--max-min 15`; orçamento do job), 480p. Áudio (música/SFX) **não foi ouvido**: marcado "não avaliado". Pranchas v04, v06 e f3 não foram abertas (só cortes e transcrição).

| ficha | canal (inscritos) | min | × mediana | cortes/min (15 min) | cortes nos 60 s | molde visual |
|---|---|---|---|---|---|---|
| v01 | Atlas das Eras (3,1 mil) | 25 | 451 | 0 | 0 | colagem 2D sobre papel pardo, carimbos, linha do tempo |
| v02 | Atlas das Eras | 28 | 330 | 0,3 | 0 | idem (calendário, retrato, carimbo) |
| v03 | História em minutos (6,1 mil) | 37 | 86 | 21,9 | 17 | desenho aquarela, mapa + dedo, quadros em grade |
| v04 | idem | 38 | 65 | 21,9 | 22 | idem |
| v05 | History Easy Guide (5,1 mil) | 17,5 | 37 | 0,1 | 0 | bonequinho cabeça redonda sobre cena realista IA |
| v06 | idem | 12,6 | 22 | 0 | 0 | idem |
| v07 | Histórias Milenares (71 mil) | 21 | 17 | 0,7 | 5 | vídeo IA fotorrealista + livro físico |
| v08 | Histórias Romanas (296 mil) | 9,4 | 30 | 1,1 | 4 | cenas IA realistas + livro físico |
| v09 | Ampulheta (41 mil) | 49 | 21 | 1,7 | 14 | animação vetorial 2D escura, datas/relógio |
| v10 | Atlas das Civilizações (8 mil) | 43 | 59 | 8,6 | 8 | IA fotorrealista cinematográfica |
| f1 | Histórias Milenares | 17 | 0,46 | 0,2 | 0 | mapa animado pergaminho |
| f2 | História na Marra (18 mil) | 27 | 0,48 | 0,8 | 1 | mapa estilo Hearts of Iron + countryballs |
| f3 | Histórias Milenares | 12 | 0,46 | 0,3 | 1 | (não vista) |

### Thumbs
- `thumbs/mosaico-1..4.jpg` (48 outliers de nicho dos canais selecionados) → texto/palavras/tipo/rosto/cor em `thumbs.csv` (palavras = contagem simples do texto visível; números contam como palavra só se isolados).
- `thumbs/mosaico-vencedores-pequenos.jpg` (24 vencedores de canais pequenos/novos), `thumbs/mosaico-floppados-pequenos.jpg` (12 floppados) e `thumbs/mosaico-nossas.jpg` (as nossas 16, thumbs ao vivo no YouTube) → `thumbs-vencedores.csv`.

## Observações brutas (sem conclusão)
1. Todos os canais pequenos/novos de "toda a história de X" que pegam têm **título com N minutos explícitos ou "Toda a história"** (25/37/38/17/12/15 min) e os maiores × mediana (451×, 330×, 86×, 65×, 37×) têm 3 a 11 mil inscritos; na tabela de duração, o % de ≥ 3× da mediana sobe de 9,9% (< 12 min) para 36,8% (30–45 min) e 32,1% (45+).
2. A fatia v1 (001–005) tem mediana de 306 views e CTR Studio mediano 4,09%; a v2 (006+, 11 vídeos com views) tem mediana de 56 views e CTR mediano 2,63% nas poucas leituras do Studio (n pequeno, tempo no ar diferente); dos v2, Portugal (212 views, 135 de inscritos), Inglaterra (281, 213 de inscritos) e Espanha (262, 213 de inscritos) vieram sobretudo de **inscritos** e não de busca (busca total do canal: 117 views).
3. O que a home empurrou depois de 5/10/15 vídeos assistidos foi de forma estável ~35–43% de nicho, com **Tinocando TV, Toda Matéria, Ampulheta, Mitos Sombrios, Débora Aladim, Canal Nostalgia** repetidos; **Ampulheta** (41 mil inscritos, 49 min) apareceu a partir da R3 e **History Easy Guide** (5 mil) a partir da R2 com o mesmo molde bonequinho do nosso.
