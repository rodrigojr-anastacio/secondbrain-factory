# Playbook: mineração navegada (padrão da fábrica desde 08/12/2026)

Decisão do Rodrigo (08/12/2026): o método usado no **Come Again?** é o padrão para **todo pedido de mineração de canal ou nicho novo**, **além** das rotinas que já rodam (garimpo `trends.py`, `keywords.py`, `manada.py`, tendências seg/qui). As rotinas automáticas **não mudam**: a mineração navegada é complementar (sob demanda), porque mostra o que o YouTube **recomenda de verdade** a um perfil novo (busca, relacionados, home), que a Data API não mostra.

Ferramenta: `tools/mineracao/` (`minerar.py`). Exemplo completo: `pesquisa/come-again-palavras-chave-2026-12-08/` (coleta: `COLETA.md`; análise: `RELATORIO.md`, `PROPOSTAS.md`; briefs `referencias/BRIEF-comeagain-keywords-coleta.md` e `-analise.md`). Os scripts originais ficam em `tools/coleta_ca/` (não use em canal novo).

## Quando usar
Canal ou nicho novo (skill `novo-canal`, etapa de levantamento), ou nicho existente em que o Rodrigo pede "o que está bombando nos títulos". Não use para métricas dos nossos canais nem para o que as rotinas já cobrem.

## Limites (não negociáveis)
- **Um navegador por vez** (`pgrep -fa camoufox` vazio antes de começar; ~700 MB de RAM). Pausas aleatórias já embutidas; ~50–60 páginas por mineração; nunca paralelizar.
- **WARP só como proxy** `socks5://127.0.0.1:40000` (já no `_infra/navegador/comum.py`); nunca modo túnel.
- **Perfil novo, sem login**, um por nicho (`~/.segredos/navegador/youtube-<nicho>/`, fora do git). Nunca a conta do Rodrigo; nunca pedir login.
- `TMPDIR=$HOME/cache/tmp` (nunca `/tmp`). Custo pago US$ 0. Cota da API ~200–400 unidades (sem `search.list`).
- Tudo em primeiro plano. Cada chamada de `navegar` tem orçamento (padrão 540 s) e sai com código 3 se faltar tempo: **rode de novo** (retomável, não repete o que já gravou).

## Passo a passo
```
cd ~/workspace/fabrica-youtube/tools/mineracao
NAV=~/workspace/_infra/navegador/.venv/bin/python     # navegador
FAB=../.venv/bin/python                                # API/CSVs
export TMPDIR=$HOME/cache/tmp
# 1. config (termos: 1 por linha, 15–30; hl/gl = idioma/país do nicho)
$NAV minerar.py init --saida ../../pesquisa/<slug>-<AAAA-MM-DD> --nicho "<nome>" --termos termos.txt \
     --hl en --gl US --n-assistir 17 --seg 75 --rodadas-home 3 --raizes "raiz1,raiz2" --sufixos "a,b,most,never" [--regex "<RE do nicho>"]
# 2. navegador: busca → home R1 → assistir 1/3 → home R2 → assistir 2/3 → home R3 → assistir resto
$NAV minerar.py navegar ../../pesquisa/<slug>-<data> 480     # repita enquanto sair com código 3
# 3. dados: autocomplete, vídeos, API (canais e medianas), CSVs, palavras (lift), home, mosaicos, COLETA.md
$FAB minerar.py dados ../../pesquisa/<slug>-<data>           # ou etapa solta: autocomplete|montar|api|tabelas|palavras|home|thumbs|coleta
```
O `autocomplete` roda por `curl` via WARP (`client=youtube`). O `api` usa o token de um canal nosso (`--canal-api`, padrão `lugares-guerra-en`) só para `videos.list`/`channels.list`/`playlistItems.list`.

### Reprodução (`player.py`, corrigido em 08/12/2026)
Causa da falha antiga (só 10 de 17 tocavam ≥ 60 s): em headless o **autoplay não começa** (`paused` + `unstarted-mode`, `currentTime` 0) e, às vezes, um **pré-roll fica parado** (`.ad-showing`). O módulo agora: dá `video.play()` mudo e, se não pegar, clica no player; se há anúncio, clica em pular (`.ytp-skip-ad-button`, `.ytp-ad-skip-button*`) ou espera o não pulável terminar; só conta como tocou quando `currentTime` ≥ alvo **fora de anúncio**. Registra por vídeo: `status` = `tocou` | `tocou_apos_anuncio` | `anuncio_pulado` | `falhou_anuncio` | `falhou_autoplay` | `erro_player`, mais `anuncios`/`pulados`. Meta ≥ 90% (conferir em `COLETA.md`, linha "Reprodução").

## Modo "sementes de canal" (08/12/2026, `sem.py`)
Quando o Rodrigo traz canais (não termos): em `config.json` ponha `"sementes": [urls]` (e `n_pop`, `n_rec`, `n_rel`) depois do `init`, e rode `minerar.py navegar PASTA 500 --fase sementes` (R1 → canais → assistir → R2 → relacionados → R3; repita se sair com 3), escreva os termos de busca a partir dos títulos (registre a origem em `termos-origem.md`) e rode `--fase busca`; depois `dados` e `--fase top` (assiste os 3 mais vistos de cada semente pela API; **`sort=p` na URL e o chip "Popular" não funcionam em headless**). `ficha_video.py ID rotulo PASTA/fichas` faz contact sheets + transcrição (download completo pelo yt-dlp: o ffmpeg não usa o proxy e leva 403). Exemplo: `pesquisa/psicologia-canais-2026-12-08/`.

## Critérios de análise (mentoria, `relatorios/mentoria/ROTEIRO-MENTORIA.md`)
- **VPH > 500** (`vph_gt_500` em `videos.csv`; VPH = views ÷ horas desde a publicação, média da vida inteira).
- **Outlier ≥ 3× a mediana do canal** (`outlier`/`x_mediana`; mediana = últimos 30 vídeos longos > 180 s; só para os canais de `canais.csv`).
- **Lift de palavras** nos títulos de outliers × comuns (`palavras.csv`; usar o corpus `titulos_de_nicho`, o `todos` tem ruído de canais grandes fora do nicho).
- **Texto da thumb ≤ 3 palavras**: ler os mosaicos `thumbs/mosaico-N.jpg` (≤ 1 MB, numerados como `thumbs.csv`) e preencher `texto_thumb`/`palavras_thumb` (sem OCR).
- Home: nicho na R2/R3 (após assistir) vs R1 fria (`home-rodadas.md`); autocomplete = demanda declarada.

## Saída padrão da coleta
`videos.csv`, `videos-canais-12m.csv`, `canais.csv`, `autocomplete.json`, `home-rodadas.md/.csv`, `palavras.csv`, `thumbs.csv` + `thumbs/mosaico-N.jpg`, `COLETA.md` (parâmetros, números brutos, limitações), `config.json`, `bruto/`. Só coleta, sem conclusão.

## Modelo de brief em 2 jobs (pesquisa → API, regra de 28/11/2026)
Cada um com teto de custo, "não pare por pendência menor", tudo em primeiro plano, caminhos permitidos (`pesquisa/<slug>-<data>/` e `referencias/`), resposta final curta.
1. **`<nome>-coleta`** (`--motor api --modelo sonnet`): roda os passos 1–3 acima (o navegador roda na VPS mesmo com o motor API), confere a taxa de reprodução (≥ 90%; se menor, investiga e registra em `COLETA.md`), lê os mosaicos e preenche o texto das thumbs, commit.
2. **`<nome>-analise`** (`--motor api --modelo opus --depende-de <nome>-coleta`): lê só a pasta da coleta; aplica os critérios; `RELATORIO.md` (padrões de título/thumb, palavras com lift, canais-modelo, lacunas) e `PROPOSTAS.md` (vídeos/temas), cada proposta passando pelo **crivo** (`skills/embalagem/CRIVO.md`; reprovada é descartada com o motivo); sem dado = **Hipótese**.
Fila: `tools/fila.sh add <nome>-coleta <brief> --motor api --modelo sonnet` e `... add <nome>-analise <brief> --motor api --modelo opus --depende-de <nome>-coleta`. Modelos: `referencias/BRIEF-comeagain-keywords-coleta.md` e `-analise.md`.

## Depois
Aprendizado geral (armadilha de ferramenta, limite do YouTube) → este playbook com data; aprendizado do nicho → bíblia do canal (`canais/<slug>/biblia/`); o que mudar procedimento → playbook/skill. Commit descritivo.
