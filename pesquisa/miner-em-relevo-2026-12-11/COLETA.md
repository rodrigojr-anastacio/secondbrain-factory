# geografia e clima Brasil/mundo pt-BR · COLETA (11/12/2026)

Só coleta, sem conclusão (a análise é outro job). Ferramenta: `tools/mineracao/` (`minerar.py`); método em `playbooks/mineracao-navegada.md`.

## Parâmetros

- nicho `geografia e clima Brasil/mundo pt-BR` · idioma/país `pt-BR` · perfil de navegador novo `youtube-miner-em-relevo`, sem login, WARP proxy · 28 termos de busca · 20 vídeos a assistir (≥ 75s) · 4 rodadas de home

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `videos.csv` | 1288 vídeos vistos (busca, relacionados, home) com dados da API: views, data, duração, VPH, mediana do canal, × mediana, outlier, origem, termo |
| `videos-canais-12m.csv` | 8016 vídeos dos últimos 12 meses dos canais selecionados |
| `canais.csv` | 40 canais: inscritos, mediana, longos 12 m, máximo, % ≥ 3× a mediana, aparições |
| `autocomplete.json` | 70 consultas, 487 sugestões distintas |
| `home-rodadas.md/.csv` | o que a home recomendou em cada rodada + vídeos assistidos |
| `palavras.csv` | palavras/bigramas (≥ 4 ocorrências em outliers): frequência em outliers × comuns e lift (corpora `todos` e `titulos_de_nicho`) |
| `thumbs.csv` + `thumbs/mosaico-N.jpg` | outliers de nicho em mosaicos numerados; **texto_thumb a preencher na análise** (ler os mosaicos) |
| `bruto/` | busca, assistidos, home, API |

## Números brutos

- **Busca:** 28 termos, 499 resultados únicos.
- **Reprodução:** 20 vídeos abertos, 19 com ≥ 60 s de reprodução confirmada (95%). Status: tocou 16, anuncio_pulado 2, falhou_autoplay 1, tocou_apos_anuncio 1.
- **Relacionados coletados:** 619 itens únicos (total de vídeos vistos: 1288).
- **Home:** R1: 0 itens; R2: 196 itens; R3: 244 itens; R4: 195 itens (detalhe em `home-rodadas.md`).
- **Autocomplete, palavras mais frequentes** (nº de sugestões que contêm): brasil 108, mundo 77, geografia 74, maior 59, niño 58, relevo 48, terra 39, porque 28, que 25, 2026 24, nino 22, brasileiro 18, terremotos 17, ano 16, mapa 16.

## Limitações

- VPH = views ÷ horas desde a publicação (média de vida inteira). Mediana do canal = últimos 30 vídeos longos (> 180 s), só para os canais selecionados.
- Canais grandes fora do nicho entram pela regra de frequência: usar o corpus `titulos_de_nicho` de `palavras.csv`.
- Home sem login depende do histórico: R1 pode vir vazia; R2+ refletem os vídeos assistidos (viés proposital).
- Texto das thumbs sem OCR (ler os mosaicos). Cota da API: poucas centenas de unidades, sem `search.list`. Custo pago: US$ 0.


---

# Complemento da coleta (miner3, 11/12/2026): Partes A, B e C

Só números e caminhos, **sem conclusão**.

## Parte A · nosso canal (em-relevo)
- `nossos-videos.csv`: 8 vídeos com `youtube_id` no banco (001, 002, 003, 004 (id 2WH4ducITO0, sem data no banco), 005, 008, 009, 010). `nossos-tendencia.csv`: views por semana (Analytics) e snapshot diário do canal. `nossos-trafego-detalhe.csv`: detalhe do tráfego (último `lido_em`).
- Views por semana (Analytics): 59 (09/11), 190 (16/11), 199 (23/11), 119 (30/11), 51 (07/12, parcial). Snapshot de 06/12: 529 views no total do canal, 4 inscritos.
- Views totais por vídeo (Analytics): 001 = 73, 002 = 175, 003 = 34, 004 = 32, 005 = 168, 008 = 119, 009 = 15, 010 = 2.
- **Faltando:** CTR/impressões (`studio_video`) só existem para o 001 (CTR 2,72%, 184 imp.) e o 002 (1,68%, 179 imp.); `duracao_s` vazia no banco para 001, 004, 005 e 009; curva de retenção só em 002, 003, 004, 005, 008, 009; A/B (`embalagem_variantes`) só em 008–010 (3 variantes, sem vencedora gravada); `alcance_diario` sem linhas para esses vídeos.

## Parte B · mineração navegada
- Perfil novo `youtube-miner-em-relevo`, `--hl pt --gl BR`, sem login, WARP proxy; 28 termos (`termos.txt`, origem em `termos-origem.md`); `init --n-assistir 20 --seg 75 --rodadas-home 4`.
- **Reprodução: 19/20 = 95%** (meta ≥ 90%): tocou 16, anúncio pulado 2, tocou após anúncio 1, falhou_autoplay 1.
- **Home R1 (fria) veio vazia** (0 itens: a página trouxe só o menu e "Fazer login"). R2 = 196 itens (45 de nicho, 23%), R3 = 244 (45, 18%), R4 = 195 (22, 11%). Canais mais recorrentes: R2 Jazzghost, ZoológicoExtinto, Professor Ricardo Marcílio, Ilha Grande, AGF, Quadro Livre; R3 Manual do Mundo (8), g1 (6), Professor Ricardo Marcílio (6), BBC News Brasil, Você Sabia?, Daily Mail World; R4 g1 (6), Kompas.com, Professor Ricardo Marcílio, Manual do Mundo. Detalhe em `home-rodadas.md`.
- Relacionados dos 20 assistidos em `bruto/assistidos.json`: o 1º vídeo (aula de geografia do Brasil) trouxe majoritariamente aulas de vestibular do Quadro Livre; o vídeo de El Niño trouxe Manual do Mundo.
- Referências pedidas no brief: RealLifeLore aparece na busca "real life lore geography" (19 vídeos em `videos.csv`, todos antigos, fora dos últimos 18 meses, logo fora de `vencedores.csv`). Geography by Geographer não apareceu nos resultados.
- 40 canais em `canais.csv` (mediana = últimos 30 vídeos longos > 180 s). **Limitação:** a mediana de canais de TV/notícia/ao vivo (g1, CNN Brasil, Canal History Brasil) é muito baixa por causa de cortes, então o "× mediana" deles fica inflado (ex.: g1 226×).

## Parte C · vencedores × floppados
- `vencedores.csv`: 398 vencedores e 312 floppados (longos ≥ 8 min, ≤ 18 meses, ≥ 3× a mediana do canal ou VPH > 500; floppado ≤ 0,5×). Filtro de tema por regex (geografia/clima/natureza/Brasil/mundo) com exclusões de música/finanças. Destaque `pequeno(<50k)`: **15 vídeos, todos do Professor Vulcano** (31,6 mil inscritos; 11 vencedores e 4 floppados). Os outros canais pequenos da lista (100% Atômico 71,6 mil, Vitamina Cerebral 104 mil) passam de 50 mil inscritos.
- `duracao.csv` (todos os canais, vídeos de tema ≤ 12 meses): <12 min: n=349. mediana 29.847 views. 17.5% ≥ 3×; 12-20 min: n=424. mediana 66.751 views. 20.9% ≥ 3×; 20-30 min: n=319. mediana 109.273 views. 24.5% ≥ 3×; 30-45 min: n=133. mediana 157.716 views. 29.2% ≥ 3×; 45+ min: n=328. mediana 104.101 views. 18.7% ≥ 3×. Por canal (≥ 8 vídeos): demais linhas do CSV.
- `palavras.csv`: lift de palavras e bigramas (corpus `titulos_de_nicho`, 542 outliers × 1.566 comuns). Lifts com ≥ 30 outliers: `cnn` 3,76, `super` 1,86, `super el` 1,83, `se` 1,79, `os` 1,71, `terra` 1,68, `do brasil` 1,61, `el niño` 1,52, `mais` 1,44, `mundo` 1,30; `brasil` 0,80.
- **Fichas** (`fichas/`): 13 (10 vencedores + 3 floppados): `.txt` (transcrição Whisper small com timestamps, primeiros 15 min), `.md` (anotações), `-cortes.json` (scene detect 480p, limiar 0,3), `-abertura-2s.jpg`, `-trecho-15s.jpg`. Lista em `lista-fichas.txt`. Só 15 min por vídeo (`--max-min 15`, como em História), não 35. Música/SFX não analisados. Em `v02` e `f1` o scene detect marcou 0 cortes (motion design com dissolve): conferir os mosaicos.
- **Thumbs:** em `thumbs/`: `mosaico-fichas-e-extras.jpg` (18: 10 vencedores das fichas, 3 floppados, 5 extras do Professor Vulcano), `mosaico-nossas.jpg` (8 nossas), `mosaico-vencedores-pequenos.jpg`, `mosaico-floppados-pequenos.jpg` e os 4 mosaicos numerados de outliers (`mosaico-1..4.jpg`, `thumbs.csv`, texto não preenchido, lista ruidosa). Texto, tipo de imagem, rosto, cor e composição em `thumbs-analisadas.csv` (26 linhas: 18 + 8 nossas).

## Tabela família de tema × (busca, relacionados, home R2–R4, mediana, % outlier)
Fonte: `familias.csv` (vídeos distintos de tema; famílias por regex, um vídeo pode estar em mais de uma). `% outlier` = % ≥ 3× a mediana do canal entre os vídeos com mediana (n entre parênteses).

| Família | vídeos | busca | relacionados | home R2 | R3 | R4 | mediana de views | % outlier (n) |
|---|---|---|---|---|---|---|---|---|
| Brasil (geografia/relevo/regiões) | 295 | 192 | 114 | 9 | 10 | 5 | 158.146 | 69.4 (111) |
| "O maior/mais/por que" (curiosidade) | 139 | 90 | 49 | 3 | 7 | 2 | 282.279 | 66.7 (48) |
| Rios/oceanos/ilhas | 117 | 73 | 45 | 4 | 4 | 3 | 150.689 | 65.0 (20) |
| El Niño / clima / aquecimento | 93 | 67 | 34 | 1 | 2 | 1 | 87.764 | 57.1 (42) |
| Países/fronteiras/mapas | 90 | 55 | 39 | 1 | 2 | 0 | 174.685 | 50.0 (34) |
| Terra/planeta/espaço | 70 | 34 | 36 | 1 | 1 | 1 | 196.686 | 68.6 (35) |
| Vulcões/terremotos/geologia | 62 | 54 | 11 | 0 | 0 | 0 | 281.863 | 62.5 (16) |
| Desertos/natureza/biomas | 58 | 38 | 21 | 0 | 0 | 0 | 380.723 | 64.7 (17) |
| (outros do nicho) | 55 | 23 | 34 | 3 | 2 | 1 | 310.632 | 52.6 (19) |
| Desastres/enchentes/tornados/furacões | 52 | 45 | 6 | 1 | 2 | 0 | 290.431 | 71.4 (14) |
| Cidades/população | 51 | 41 | 9 | 1 | 0 | 1 | 104.028 | 85.0 (20) |
| Recursos/economia geográfica | 28 | 25 | 4 | 0 | 0 | 0 | 65.333 | 85.7 (7) |

Limitações: famílias por regex (sobreposição); o % outlier depende da mediana dos 40 canais selecionados (mistura canais de notícia e vestibular); só o Professor Vulcano entra como canal pequeno.
