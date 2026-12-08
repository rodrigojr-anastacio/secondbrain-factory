# psicologia canais · COLETA (08/12/2026)

Só coleta, sem conclusão (a análise é outro job). Ferramenta: `tools/mineracao/` (`minerar.py`); método em `playbooks/mineracao-navegada.md`.

## Parâmetros

- nicho `psicologia canais` · idioma/país `en-US` · perfil de navegador novo `youtube-psico-canais`, sem login, WARP proxy · 21 termos de busca · 17 vídeos a assistir (≥ 75s) · 3 rodadas de home

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `videos.csv` | 1191 vídeos vistos (busca, relacionados, home) com dados da API: views, data, duração, VPH, mediana do canal, × mediana, outlier, origem, termo |
| `videos-canais-12m.csv` | 3229 vídeos dos últimos 12 meses dos canais selecionados |
| `canais.csv` | 25 canais: inscritos, mediana, longos 12 m, máximo, % ≥ 3× a mediana, aparições |
| `autocomplete.json` | 51 consultas, 491 sugestões distintas |
| `home-rodadas.md/.csv` | o que a home recomendou em cada rodada + vídeos assistidos |
| `palavras.csv` | palavras/bigramas (≥ 4 ocorrências em outliers): frequência em outliers × comuns e lift (corpora `todos` e `titulos_de_nicho`) |
| `thumbs.csv` + `thumbs/mosaico-N.jpg` | outliers de nicho em mosaicos numerados; **texto_thumb a preencher na análise** (ler os mosaicos) |
| `bruto/` | busca, assistidos, home, API |

## Números brutos

- **Busca:** 21 termos, 389 resultados únicos.
- **Reprodução:** 37 vídeos abertos, 37 com ≥ 60 s de reprodução confirmada (100%). Status: tocou 35, anuncio_pulado 2.
- **Relacionados coletados:** 648 itens únicos (total de vídeos vistos: 1188).
- **Home:** R1: 0 itens; R2: 40 itens; R3: 42 itens; R4: 40 itens (detalhe em `home-rodadas.md`).
- **Autocomplete, palavras mais frequentes** (nº de sugestões que contêm): jung 103, carl 98, psychology 94, signs 67, explained 55, never 48, shadow 41, stoic 38, people 36, audiobook 24, law 22, detachment 17, attraction 16, work 16, letting 16.

## Limitações

- VPH = views ÷ horas desde a publicação (média de vida inteira). Mediana do canal = últimos 30 vídeos longos (> 180 s), só para os canais selecionados.
- Canais grandes fora do nicho entram pela regra de frequência: usar o corpus `titulos_de_nicho` de `palavras.csv`.
- Home sem login depende do histórico: R1 pode vir vazia; R2+ refletem os vídeos assistidos (viés proposital).
- Texto das thumbs sem OCR (ler os mosaicos). Cota da API: poucas centenas de unidades, sem `search.list`. Custo pago: US$ 0.

## Modo "sementes de canal" (este job, 08/12/2026)
- Sequência: home R1 fria (**veio vazia: perfil novo sem histórico**) → 4 canais (home + aba Vídeos, recentes) → assistir 2 populares/recentes de cada + 3 maiores por views da API → R2 → seguir 8 relacionados do nicho (outros canais) → R3 → busca (21 termos, origem em `termos-origem.md`) → R4 → `dados`. Total 37 vídeos assistidos ≥ 75 s: **reprodução 37/37 = 100%** (35 `tocou`, 2 `anuncio_pulado`), meta ≥ 90% cumprida.
- Home: R1 0 itens; R2 40; R3 42; R4 40. A home recomendou o nicho (Jung, estoicismo, "psychology of…") já na R2.
- `sort=p` na URL da aba Vídeos é **ignorado** pelo YouTube; o clique no chip "Popular" via JS também não reordenou (a lista saiu igual à de recentes). Solução usada: ordenar pelas views da API (`bruto/api-canais-videos.json`, fase `navegar --fase top`). QuiteSolace tem 6 vídeos e não mostra chips.
- Transcrição e contact sheets: só o trecho inicial (8–16 min; Whisper small CPU) dos vídeos longos (45 min): "a cada 15 s no todo" foi reduzido a 10–16 min iniciais. Sheets: 1 vídeo (o outlier) por canal; transcrição: outlier + 1 comum. A voz (IA ou humana) **não** foi verificada por áudio: marcada Hipótese.
- Mediana do canal = últimos 30 longos: nos canais que postam 1–2 vídeos/dia a mediana é recente, e o "× mediana" do maior vídeo compara um vídeo de meses atrás com os de agora. Contagem de outliers do `videos*.csv` (763) está inflada por canais de baixa mediana (frequência, sono, Bíblia): usar `canais.csv` e `titulos_de_nicho`.
- A lista de 48 thumbs (`thumbs.csv`) mistura música de frequência/sono/Bíblia (Healing Energy for Soul, Divine Rest) com o nicho; `texto_thumb` preenchido lendo os mosaicos (17 com ≤ 3 palavras, 19 com mais, 12 sem texto).
- Código novo: `tools/mineracao/sem.py` (fases `sementes`, `populares`, `top`, `busca` via `minerar.py navegar PASTA --fase …`), `ficha_video.py` (sheets + transcrição); `dados.py` passa a forçar os canais-semente em `canais.csv` e a incluir as listas da aba Vídeos em `videos.csv` (origem `semente`).
