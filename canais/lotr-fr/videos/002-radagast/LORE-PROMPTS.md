# Portão de lore: prompts · lotr-fr/002-radagast · 04/12/2026

- `tools/lore_check.py prompts` em 41 das 53 cenas novas (as 12 sem entidade de Tolkien: I001, I002, I005, I006, I010, I011, I016, I019, I021, I022, I052, I053 — papéis, livros, clima, tocos, caminho de floresta, anel liso — ficam para a eval de imagem do e2).
- Rodadas: b1 (Opus, 10 cenas) + b2 (Sonnet, 31) → correções do juiz aplicadas → v1–v3 (Sonnet) → v4–v10 (Haiku, só as pendentes) → v11–v13 (Sonnet, I032). Custo total do juiz: **US$ 3.18** (grupo qa).
- Fichas criadas nesta etapa (19): aule, nains, ents, thorondor, fingon, maedhros, thangorodrim, angband, beren, luthien, huan, bree, nazgul, orodruin, hobbits, zirakzigil, morgoth, carcharoth, silmarils.
- **Resultado final: passa 40 · corrigir 1 (ajuste do juiz aplicado) · bloqueio 0.**
- Prompts aprovados: `lore/prompts_lore.json` (aplicado pelo `storyboard.py` → `cenas.json` já é a versão do portão). Relatórios de cada rodada em `lore/<rodada>/LORE-PROMPTS.md`.
- Pendência para o e2: I032 (fuga de Beren e Lúthien, plano aberto) ficou em 'corrigir' nota 7 com a última correção do juiz aplicada e sem nova conferência (teto do juiz). Na eval de imagem, refazer até 2× ou reenquadrar.

| Cena | Veredito final | Nota | Última rodada | Entidades | Histórico |
|---|---|---|---|---|---|
| I003 | passa | 9 | v7 (claude-haiku-5-5) | radagast | b1:corrigir(7) → v1:corrigir(6) → v3:corrigir(7) → v4:corrigir(6) → v5:corrigir(8) → v6:corrigir(7) → v7:passa(9) |
| I004 | passa | 9 | v4 (claude-haiku-5-5) | gandalf, gwaihir, isengard, orthanc | b1:corrigir(7) → v1:corrigir(7) → v3:corrigir(8) → v4:passa(9) |
| I007 | passa | 8 | v3 (claude-sonnet-5-5) | cirdan, gandalf, mithlond, narya | b1:corrigir(4) → v1:corrigir(5) → v3:passa(8) |
| I008 | passa | 8 | v3 (claude-sonnet-5-5) | mirkwood, radagast | b1:corrigir(7) → v1:corrigir(7) → v3:passa(8) |
| I009 | passa | 8 | v1 (claude-sonnet-5-5) | gwaihir, manwe, taniquetil | b1:corrigir(7) → v1:passa(8) |
| I012 | passa | 8 | v1 (claude-sonnet-5-5) | radagast, yavanna | b1:corrigir(7) → v1:passa(8) |
| I013 | passa | 9 | v5 (claude-haiku-5-5) | radagast, saroumane, valinor | b1:corrigir(6) → v1:corrigir(7) → v3:corrigir(6) → v4:corrigir(5) → v5:passa(9) |
| I014 | passa | 9 | v1 (claude-sonnet-5-5) | radagast | b1:corrigir(7) → v1:passa(9) |
| I015 | passa | 9 | v3 (claude-sonnet-5-5) | radagast | b1:corrigir(7) → v1:corrigir(7) → v3:passa(9) |
| I017 | passa | 8 | v1 (claude-sonnet-5-5) | aule, nains | b1:corrigir(7) → v1:passa(8) |
| I018 | passa | 9 | v1 (claude-sonnet-5-5) | yavanna | b2:corrigir(7) → v1:passa(9) |
| I020 | passa | 8 | v1 (claude-sonnet-5-5) | ents | b2:corrigir(6) → v1:passa(8) |
| I023 | passa | 9 | v4 (claude-haiku-5-5) | taniquetil, valinor | b2:corrigir(6) → v1:corrigir(7) → v3:corrigir(6) → v4:passa(9) |
| I024 | passa | 8 | v1 (claude-sonnet-5-5) | manwe, taniquetil, valinor | b2:bloqueio(5) → v1:passa(8) |
| I025 | passa | 9 | v1 (claude-sonnet-5-5) | gwaihir | b2:corrigir(7) → v1:passa(9) |
| I026 | passa | 8 | v1 (claude-sonnet-5-5) | gwaihir | b2:corrigir(7) → v1:passa(8) |
| I027 | passa | 8 | v3 (claude-sonnet-5-5) | maedhros, thangorodrim | b2:corrigir(6) → v1:corrigir(7) → v3:passa(8) |
| I028 | passa | 8 | v1 (claude-sonnet-5-5) | fingon, thangorodrim | b2:corrigir(6) → v1:passa(8) |
| I029 | passa | 9 | v7 (claude-haiku-5-5) | fingon, gwaihir, maedhros, manwe, thangorodrim, thorondor | b2:corrigir(5) → v1:corrigir(7) → v3:corrigir(7) → v4:corrigir(7) → v5:corrigir(8) → v6:corrigir(7) → v7:passa(9) |
| I030 | passa | 9 | v5 (claude-haiku-5-5) | fingon, gwaihir, maedhros, thangorodrim, thorondor | b2:corrigir(6) → v1:bloqueio(6) → v3:bloqueio(4) → v4:corrigir(7) → v5:passa(9) |
| I031 | passa | 8 | v2 (claude-sonnet-5-5) | angband, thangorodrim, thorondor | b2:corrigir(5) → v2:passa(8) |
| I032 | corrigir | 7 | v13 (claude-sonnet-5-5) | angband, beren, carcharoth, luthien, silmarils, thangorodrim | b2:corrigir(4) → v2:corrigir(5) → v3:bloqueio(6) → v4:bloqueio(7) → v5:corrigir(7) → v6:corrigir(6) → v7:corrigir(6) → v8:corrigir(7) → v9:corrigir(7) → v10:corrigir(6) → v11:bloqueio(6) → v12:corrigir(6) → v13:corrigir(7) |
| I033 | passa | 8 | v2 (claude-sonnet-5-5) | huan | b2:corrigir(6) → v2:passa(8) |
| I034 | passa | 9 | v6 (claude-haiku-5-5) | angband, beren, gwaihir, luthien, thangorodrim, thorondor | b2:bloqueio(5) → v2:corrigir(5) → v3:corrigir(7) → v4:corrigir(6) → v5:corrigir(8) → v6:passa(9) |
| I035 | passa | 9 | v2 (claude-sonnet-5-5) | gwaihir | b2:corrigir(6) → v2:passa(9) |
| I036 | passa | 8 | v2 (claude-sonnet-5-5) | mirkwood, radagast, rhosgobel | b2:corrigir(6) → v2:passa(8) |
| I037 | passa | 8 | v7 (claude-haiku-5-5) | isengard, orthanc, saroumane | b2:corrigir(4) → v2:corrigir(7) → v3:corrigir(6) → v4:corrigir(8) → v5:corrigir(7) → v6:corrigir(7) → v7:passa(8) |
| I038 | passa | 8 | v2 (claude-sonnet-5-5) | radagast | b2:passa(9) → v2:passa(8) |
| I039 | passa | 8 | v4 (claude-haiku-5-5) | bree, gandalf, hobbits, radagast | b2:corrigir(6) → v2:corrigir(5) → v3:corrigir(6) → v4:passa(8) |
| I040 | passa | 8 | v3 (claude-sonnet-5-5) | nazgul | b2:corrigir(7) → v2:corrigir(7) → v3:passa(8) |
| I041 | passa | 8 | v3 (claude-sonnet-5-5) | mirkwood, radagast | b2:passa(8) → v2:corrigir(6) → v3:passa(8) |
| I042 | passa | 9 | v2 (claude-sonnet-5-5) | gandalf, isengard, orthanc | b2:corrigir(7) → v2:passa(9) |
| I043 | passa | 8 | v2 (claude-sonnet-5-5) | gwaihir | b2:bloqueio(5) → v2:passa(8) |
| I044 | passa | 8 | v2 (claude-sonnet-5-5) | gandalf, gwaihir, isengard, orthanc | b2:corrigir(6) → v2:passa(8) |
| I045 | passa | 9 | v4 (claude-haiku-5-5) | gandalf, gwaihir, isengard, orthanc | b2:corrigir(6) → v2:corrigir(5) → v3:corrigir(8) → v4:passa(9) |
| I046 | passa | 9 | v4 (claude-haiku-5-5) | gandalf, gwaihir, isengard, orthanc | b2:corrigir(6) → v2:corrigir(6) → v3:corrigir(8) → v4:passa(9) |
| I047 | passa | 8 | v2 (claude-sonnet-5-5) | istari | b2:passa(8) → v2:passa(8) |
| I048 | passa | 8 | v3 (claude-sonnet-5-5) | gwaihir, zirakzigil | b2:corrigir(4) → v2:corrigir(8) → v3:passa(8) |
| I049 | passa | 9 | v3 (claude-sonnet-5-5) | gwaihir, hobbits, orodruin | b2:corrigir(5) → v2:corrigir(8) → v3:passa(9) |
| I050 | passa | 8 | v2 (claude-sonnet-5-5) | mirkwood, radagast, rhosgobel | b2:corrigir(6) → v2:passa(8) |
| I051 | passa | 8 | v2 (claude-sonnet-5-5) | radagast | b2:corrigir(7) → v2:passa(8) |
