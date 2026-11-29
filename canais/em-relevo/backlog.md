# Backlog — Em Relevo

Canal no padrão desde 16/11/2026: `canal.yaml`, bíblia em `biblia/`, vídeos em `videos/NNN-slug/` (os antigos `pesquisa/canal-clima-2026-11/longo-NN` são symlinks para cá). Este arquivo guarda o espelho do backlog vivo.

<!-- backlog-vivo:inicio (gerado por tools/rotinas/backlog.py; não edite à mão) -->

## Backlog vivo (28/11/2026 20:00)

Fonte da verdade: tabela `youtube.backlog` (DDL `tools/db/schema_backlog.sql`); esta seção é espelho, gerada por `tools/rotinas/backlog.py md`. Reordenação seg/qui depois do garimpo (rotina `backlog`); a produção noturna (`tools/rotinas/noturna.py`) produz 1 vídeo por canal nas noites de sáb, dom, seg e ter (20:00), pegando o 1º item agendado; a data abaixo é a **noite de produção**; quem escolhe o dia de ir ao ar é o Rodrigo (a fábrica só sugere a janela). Nota = (demanda × encaixe × urgência)^(1/3). Item em produção ou além é congelado.

### Noites de produção (próximos 14 dias)

| noite | pode ir ao ar | tema | status |
|---|---|---|---|
| sáb 28/11 | dom ou seg | Super El Niño: o Pacífico passou 1997 e 2015 — o que isso já faz com o Brasil | em_producao |
| ter 01/12 | sex ou sáb | Super El Niño: a Amazônia seca e pega fogo enquanto o Sul alaga | agendado |
| sáb 05/12 | dom ou seg | O calor do verão do Super El Niño no Sudeste e no Centro-Oeste (frente fria que não chega) | agendado |
| ter 08/12 | sex ou sáb | Super El Niño: o que te contaram está errado (termômetro novo, 'super' não é termo oficial, ainda não é o maior) | agendado |
| sáb 12/12 | dom ou seg | Vai faltar luz no Brasil com o Super El Niño? (reservatórios bacia por bacia) | agendado |

### Temas (ordem da fila)

| id | tema | nota (D·E·U) | status | noite (ao ar) | janela do tema | evidência principal |
|---|---|---|---|---|---|---|
| 66 | Super El Niño: o Pacífico passou 1997 e 2015 — o que isso já faz com o Brasil | 9.3 (9·9·10) | em_producao | sáb 28/11 (dom ou seg) | 15/01 |  |
| 67 | Super El Niño: a Amazônia seca e pega fogo enquanto o Sul alaga | 7.6 (6·8·9) | agendado | ter 01/12 (sex ou sáb) | 28/02 |  |
| 68 | O calor do verão do Super El Niño no Sudeste e no Centro-Oeste (frente fria que não chega) | 8.0 (8·7·9) | agendado | sáb 05/12 (dom ou seg) | 28/02 |  |
| 72 | Super El Niño: o que te contaram está errado (termômetro novo, 'super' não é termo oficial, ainda não é o maior) | 8.3 (8·9·8) | agendado | ter 08/12 (sex ou sáb) | perene | Miranda Verso: O El Niño NÃO é o Que Pensávamos Que Fosse (thumb A CIÊNCIA ESTAVA ERRADA): 1,7 mi views |
| 70 | Vai faltar luz no Brasil com o Super El Niño? (reservatórios bacia por bacia) | 7.0 (6·7·8) | agendado | sáb 12/12 (dom ou seg) | 28/02 |  |
| 71 | Por que o Sertão fica sem chuva quando o Pacífico esquenta (quadra chuvosa de 2027) | 7.3 (7·8·7) | proposto | - | 31/03 |  |
| 30 | O litoral do Rio Grande do Sul: 600 km de praia reta | 6.8 (8·8·5) | proposto | - | 15/12 | [Capital Financeiro: Por que tão poucos brasileiros vivem no litoral do RS?: 1.380.178 views (pub. 16/02/2025)](https://youtu.be/tJaKMpSbnwc) |
| 31 | Neve no Brasil: por que só o Sul tem | 6.6 (8·9·4) | proposto | - | perene | [yt-dlp ytsearch via WARP (gap demanda-temas.json): mediana dos longos 65.543; 4 vídeos ≥ 100 mil](https://www.youtube.com/results?search_query=por+que+neva+no+sul+do+brasil) |
| 32 | Os cânions do Sul (Aparados da Serra) | 6.2 (6·10·4) | proposto | - | perene | [yt-dlp ytsearch via WARP (gap demanda-temas.json): mediana dos longos 56.600; 5 vídeos ≥ 100 mil (doc. de Cambará do Sul do Elzinga com 1,65 mi)](https://www.youtube.com/results?search_query=c%C3%A2nions+do+sul+do+brasil) |
| 33 | Geada negra de 1975: a noite em que o café saiu do Paraná | 5.8 (6·8·4) | proposto | - | perene | [AntigamenteBR: Londrina instantes antes da geada negra devorar os cafezais (1975): 418 mil views em ~1 mês (pub. ~15/10/2026)](https://youtu.be/NBR5XGW42Yk) |

Descartados recentes: Rio Iguaçu: por que o El Niño enche o Iguaçu (1983 e a cheia de set–out/2026) (Rodrigo 28/11: sai o Rio Iguaçu (demanda fraca em pt, reprovado 3/3 no crivo); entra 'El Niño NÃO é o que te contaram' no lugar, 28/11); O calor do verão do Super El Niño, no mapa (Rodrigo 28/11: calor do verão absorvido pelo el-nino-calor-sudeste (temporada El Niño), 28/11); Granizo e as tempestades gigantes da Bacia do Prata (Rodrigo 28/11: Granizo descartado (recusou em 17/11; temporada El Niño aprovada), 28/11)

<!-- backlog-vivo:fim -->

