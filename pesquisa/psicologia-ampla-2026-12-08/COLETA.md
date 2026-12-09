# psicologia (ampla) · COLETA (08/12/2026)

Só coleta, sem conclusão (a análise é outro job). Ferramenta: `tools/mineracao/` (`minerar.py`); método em `playbooks/mineracao-navegada.md`.

## Parâmetros

- nicho `psicologia (ampla)` · idioma/país `en-US` · perfil de navegador novo `youtube-psico-ampla`, sem login, WARP proxy · 33 termos de busca · 20 vídeos a assistir (≥ 75s) · 4 rodadas de home

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `videos.csv` | 1413 vídeos vistos (busca, relacionados, home) com dados da API: views, data, duração, VPH, mediana do canal, × mediana, outlier, origem, termo |
| `videos-canais-12m.csv` | 8602 vídeos dos últimos 12 meses dos canais selecionados |
| `canais.csv` | 40 canais: inscritos, mediana, longos 12 m, máximo, % ≥ 3× a mediana, aparições |
| `autocomplete.json` | 69 consultas, 703 sugestões distintas |
| `home-rodadas.md/.csv` | o que a home recomendou em cada rodada + vídeos assistidos |
| `palavras.csv` | palavras/bigramas (≥ 4 ocorrências em outliers): frequência em outliers × comuns e lift (corpora `todos` e `titulos_de_nicho`) |
| `thumbs.csv` + `thumbs/mosaico-N.jpg` | outliers de nicho em mosaicos numerados; **texto_thumb a preencher na análise** (ler os mosaicos) |
| `bruto/` | busca, assistidos, home, API |

## Números brutos

- **Busca:** 33 termos, 625 resultados únicos.
- **Reprodução:** 20 vídeos abertos, 20 com ≥ 60 s de reprodução confirmada (100%). Status: tocou 20.
- **Relacionados coletados:** 598 itens únicos (total de vídeos vistos: 1412).
- **Home:** R1: 0 itens; R2: 246 itens; R3: 242 itens; R4: 246 itens (detalhe em `home-rodadas.md`).
- **Autocomplete, palavras mais frequentes** (nº de sugestões que contêm): psychology 158, signs 123, never 105, people 89, dark 89, explained 43, facts 18, alone 18, behavior 17, ever 17, attraction 17, zodiac 17, human 16, narcissist 16, likes 16.

## Limitações

- VPH = views ÷ horas desde a publicação (média de vida inteira). Mediana do canal = últimos 30 vídeos longos (> 180 s), só para os canais selecionados.
- Canais grandes fora do nicho entram pela regra de frequência: usar o corpus `titulos_de_nicho` de `palavras.csv`.
- Home sem login depende do histórico: R1 pode vir vazia; R2+ refletem os vídeos assistidos (viés proposital).
- Texto das thumbs sem OCR (ler os mosaicos). Cota da API: poucas centenas de unidades, sem `search.list`. Custo pago: US$ 0.

## Adendos da coleta (08/12/2026)

- Termos e porquê: `termos-origem.md`. Famílias de subnicho × origem × mediana × % outlier e home por rodada: `familias.md` (script `familias.py`, regex no título; classificação grosseira, "outros/fora do nicho" é grande porque relacionados e home trazem muito conteúdo geral).
- **Reprodução: 20/20 (100%) ≥ 75 s, meta ≥ 90% cumprida.**
- **Home R1 veio vazia** (perfil sem histórico, sem login: página só com menu e "Sign in"); igual ao que ocorreu na coleta psicologia-canais. R2 após 5 assistidos, R3 após 10, R4 após 15 (a rodada registra os assistidos até ali). Itens únicos: R2 129, R3 127, R4 130.
- Mosaicos lidos e `thumbs.csv` preenchido: 48 thumbs, 19 com ≤ 3 palavras, dos quais 7 sem texto algum (palestras TED/TEDx com palestrante no palco). Dominam os mosaicos TED-Ed, Crash Course, MedCircle (Dr. Ramani), WIRED Tradecraft, Psych2Go e animações de bonequinho.
- Canais com mediana alta puxados por WIRED/TED (grandes, fora do formato faceless): usar `titulos_de_nicho` em `palavras.csv`.
