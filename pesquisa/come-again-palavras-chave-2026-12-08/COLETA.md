# Come Again? · palavras-chave e padrões do nicho · COLETA (08/12/2026)

Só coleta, sem conclusão (a análise é outro job). Scripts em `tools/coleta_ca/` (`yt_nav.py` navegador, `api_enriquecer.py`, `tabelas.py`, `palavras.py`, `home_md.py`, `parse.py`).

## Arquivos
| Arquivo | Conteúdo |
|---|---|
| `videos.csv` | 869 vídeos vistos pelo navegador (busca, relacionados, home), com dados exatos da Data API: views, data, duração, VPH, mediana do canal, × mediana, outlier, origem, termo |
| `videos-canais-12m.csv` | 5.254 vídeos dos últimos 12 meses (aba Vídeos via uploads da API) dos 40 canais mais frequentes |
| `canais.csv` | 40 canais: inscritos, mediana das views dos últimos 30 longos, nº longos 12 m, mediana 12 m, máximo 12 m, % dos longos ≥ 3× a mediana, aparições |
| `autocomplete.json` | sugestões do autocomplete (en-US) para 120 consultas (20 raízes × 6 sufixos): 1.204 sugestões distintas |
| `home-rodadas.md` / `.csv` | o que a home recomendou em cada rodada + vídeos assistidos |
| `palavras.csv` | palavras e bigramas (≥ 4 ocorrências em outliers): frequência em títulos de outliers × comuns e lift; dois corpora: `todos` e `titulos_de_nicho` |
| `thumbs.csv` + `thumbs/mosaico-1..4.jpg` | 48 thumbs de outliers de nicho (ordem do CSV, número no canto), texto da thumb transcrito e nº de palavras |
| `bruto/` | busca.json, assistidos.json (relacionados), home.json, respostas da API, ac.tsv |

## Números brutos
- **Busca (navegador, perfil novo `youtube-comeagain`, sem login, en-US, WARP):** 30 termos (24 do brief + 3 nomes dos modelos + 3 extras), 11–22 resultados cada, ~3 rolagens. 389 resultados únicos de busca.
- **Assistidos:** 17 vídeos abertos, mute; **só 10 tocaram ≥ 60 s** (nos outros o contador ficou em 0: pré-roll de anúncio ou autoplay não confirmado). Relacionados coletados de todos (453 itens únicos novos). Inclui Steve Talks Food, ToyAutopsy, Crunchy History, GMM, WatchMojo, Throwback America, The Yesterday Vault, Becker Law Office, PhantomStrider, The Feathered Friend.
- **Home:** 3 rodadas. R1 (fria) veio **vazia** (só menu/"Sign in"). R2 (após 6 assistidos): 40 itens válidos, 4 de nicho (10 %), 10 shorts. R3 (após 11): 30 itens válidos, 12 de nicho (40 %), Steve Talks Food 6×. Muitos cartões da home vêm vazios (lazy-load) ou são anúncios: descartados.
- **Autocomplete:** 1.204 sugestões. Palavras mais frequentes nelas (nº de sugestões distintas que contêm): banned 198, toys 181, dangerous 148, 90s 93, candy 88, discontinued 88, forgotten 83, 80s 82, most 80, kids 77, deadliest 75, recalled 64, snacks 53, again 33, never 31, removed 16.
- **Vídeos com dados da API:** 869 (todos que o navegador viu e tinham título). Longos (> 180 s) com mediana de canal conhecida: 211 outliers (≥ 3× mediana) × restantes (ver `palavras.csv`, colunas N_outliers/N_comuns). VPH > 500: 283 vídeos de `videos.csv`.
- **Canais:** 40 selecionados (≥ 2 aparições de longos com termos de nicho nos títulos). Modelos: **Steve Talks Food** 24,3 mil inscritos, 10 vídeos, mediana 779 mil (máx. 6,3 mi, "The Deadliest Candy Ever Sold", 8,1× a mediana); **ToyAutopsy** 5 mil inscritos, 21 vídeos, mediana 88 mil (máx. 2,1 mi, "The Deadliest Squishy and Fidget Toys Ever Sold", 23,8×); **Crunchy History** 98 mil, 101 longos em 12 m, mediana 77 mil (máx. 948 mil; "Most Dangerous Halloween Candy Ever Given" 806 mil, "Most Dangerous Snacks Ever Sold" 773 mil, "Most Dangerous Candy Ever Made" 758 mil).
- **Thumbs (48 outliers de nicho, ≥ 100 mil views):** 12 sem texto, 27 com 1–3 palavras, 5 com > 3 palavras; 4 mosaicos de produtos rotulados sem texto de título (conferir em `thumbs.csv`, linhas com parênteses não entram na contagem).

## Limitações
- **Idade/VPH:** a Data API dá `publishedAt` exato; VPH = views atuais ÷ horas desde a publicação (média de vida inteira, não do 1º dia).
- **Mediana do canal** = mediana das views dos últimos 30 vídeos longos (> 180 s) disponíveis, calculada só para os 40 canais; vídeos de outros canais não têm outlier calculado. Canais grandes e fora do nicho (WatchMojo, GMM, HISTORY, Dr. Eric Berg, Stokes Twins) entraram pela regra de frequência: o corpus `todos` de `palavras.csv` tem ruído (ex.: "ancient aliens" do HISTORY); `titulos_de_nicho` é mais limpo. Playlists de canais com muitos vídeos foram lidas até ~400 uploads ou 400 dias.
- ToyAutopsy tem só 21 vídeos e Steve Talks Food 10 (canais jovens): medianas pouco robustas.
- Home sem login depende de histórico: R1 vazia; R2/R3 refletem os vídeos que assistimos (viés proposital de treino).
- O texto das thumbs foi transcrito à mão a partir dos mosaicos (sem OCR); thumbs `hqdefault` 480×360.
- Cota da API: ~200 unidades (videos.list, playlistItems.list, channels.list), sem `search.list`. Custo pago: US$ 0.
- Páginas carregadas no navegador: ~54 (30 buscas, 17 vídeos, 3 homes + reinícios), perfil novo, um navegador por vez, com pausas.
