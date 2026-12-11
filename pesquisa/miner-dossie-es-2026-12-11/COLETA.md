# dossie-es historia secreta mafia espionagem · COLETA (11/12/2026)

Só coleta, sem conclusão (a análise é outro job). Ferramenta: `tools/mineracao/` (`minerar.py`); método em `playbooks/mineracao-navegada.md`.

## Parâmetros

- nicho `dossie-es historia secreta mafia espionagem` · idioma/país `es-MX` · perfil de navegador novo `youtube-miner-dossie-es`, sem login, WARP proxy · 26 termos de busca · 20 vídeos a assistir (≥ 75s) · 4 rodadas de home

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `videos.csv` | 1232 vídeos vistos (busca, relacionados, home) com dados da API: views, data, duração, VPH, mediana do canal, × mediana, outlier, origem, termo |
| `videos-canais-12m.csv` | 5996 vídeos dos últimos 12 meses dos canais selecionados |
| `canais.csv` | 40 canais: inscritos, mediana, longos 12 m, máximo, % ≥ 3× a mediana, aparições |
| `autocomplete.json` | 58 consultas, 319 sugestões distintas |
| `home-rodadas.md/.csv` | o que a home recomendou em cada rodada + vídeos assistidos |
| `palavras.csv` | palavras/bigramas (≥ 4 ocorrências em outliers): frequência em outliers × comuns e lift (corpora `todos` e `titulos_de_nicho`) |
| `thumbs.csv` + `thumbs/mosaico-N.jpg` | outliers de nicho em mosaicos numerados; **texto_thumb a preencher na análise** (ler os mosaicos) |
| `bruto/` | busca, assistidos, home, API |

## Números brutos

- **Busca:** 26 termos, 489 resultados únicos.
- **Reprodução:** 20 vídeos abertos, 20 com ≥ 60 s de reprodução confirmada (100%). Status: tocou 20.
- **Relacionados coletados:** 570 itens únicos (total de vídeos vistos: 1233).
- **Home:** R1: 0 itens; R2: 198 itens; R3: 194 itens; R4: 196 itens (detalhe em `home-rodadas.md`).
- **Autocomplete, palavras mais frequentes** (nº de sugestões que contêm): historia 66, guerra 46, narcos 45, resolver 40, sin 40, casos 39, mas 39, fria 36, dictadores 34, espias 21, mafia 17, espías 16, del 15, desclasificados 14, archivos 14.

## Limitações

- VPH = views ÷ horas desde a publicação (média de vida inteira). Mediana do canal = últimos 30 vídeos longos (> 180 s), só para os canais selecionados.
- Canais grandes fora do nicho entram pela regra de frequência: usar o corpus `titulos_de_nicho` de `palavras.csv`.
- Home sem login depende do histórico: R1 pode vir vazia; R2+ refletem os vídeos assistidos (viés proposital).
- Texto das thumbs sem OCR (ler os mosaicos). Cota da API: poucas centenas de unidades, sem `search.list`. Custo pago: US$ 0.
