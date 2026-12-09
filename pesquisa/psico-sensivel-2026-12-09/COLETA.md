# psicologia sensitive person · COLETA (09/12/2026)

Só coleta, sem conclusão (a análise é outro job). Ferramenta: `tools/mineracao/` (`minerar.py`); método em `playbooks/mineracao-navegada.md`.

## Parâmetros

- nicho `psicologia sensitive person` · idioma/país `en-US` · perfil de navegador novo `youtube-psico-sensivel`, sem login, WARP proxy · 21 termos de busca · 20 vídeos a assistir (≥ 75s) · 4 rodadas de home

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `videos.csv` | 823 vídeos vistos (busca, relacionados, home) com dados da API: views, data, duração, VPH, mediana do canal, × mediana, outlier, origem, termo |
| `videos-canais-12m.csv` | 8269 vídeos dos últimos 12 meses dos canais selecionados |
| `canais.csv` | 40 canais: inscritos, mediana, longos 12 m, máximo, % ≥ 3× a mediana, aparições |
| `autocomplete.json` | 21 consultas, 137 sugestões distintas |
| `home-rodadas.md/.csv` | o que a home recomendou em cada rodada + vídeos assistidos |
| `palavras.csv` | palavras/bigramas (≥ 4 ocorrências em outliers): frequência em outliers × comuns e lift (corpora `todos` e `titulos_de_nicho`) |
| `thumbs.csv` + `thumbs/mosaico-N.jpg` | outliers de nicho em mosaicos numerados; **texto_thumb a preencher na análise** (ler os mosaicos) |
| `bruto/` | busca, assistidos, home, API |

## Números brutos

- **Busca:** 21 termos, 302 resultados únicos.
- **Reprodução:** 20 vídeos abertos, 20 com ≥ 60 s de reprodução confirmada (100%). Status: tocou 17, anuncio_pulado 3.
- **Relacionados coletados:** 507 itens únicos (total de vídeos vistos: 823).
- **Home:** R1: 0 itens; R2: 40 itens; R3: 40 itens; R4: 46 itens (detalhe em `home-rodadas.md`).
- **Autocomplete, palavras mais frequentes** (nº de sugestões que contêm): sensitive 36, people 36, empath 29, psychology 26, person 21, highly 20, dark 16, too 12, empathy 11, deeply 11, much 11, feel 9, healed 7, signs 7, think 7.

## Limitações

- VPH = views ÷ horas desde a publicação (média de vida inteira). Mediana do canal = últimos 30 vídeos longos (> 180 s), só para os canais selecionados.
- Canais grandes fora do nicho entram pela regra de frequência: usar o corpus `titulos_de_nicho` de `palavras.csv`.
- Home sem login depende do histórico: R1 pode vir vazia; R2+ refletem os vídeos assistidos (viés proposital).
- Texto das thumbs sem OCR (ler os mosaicos). Cota da API: poucas centenas de unidades, sem `search.list`. Custo pago: US$ 0.
