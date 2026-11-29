# SETUP: canal Come Again? (`come-again`), 29/11/2026

Job `come-again-setup` (brief `~/workspace/referencias/BRIEF-come-again-setup.md`). Gasto pago: **US$ 0**.

## O que foi feito
| Item | Onde | Nota |
|---|---|---|
| Configuração | `canal.yaml` | en; voz Fish **Verity** `8d21b053…` s2.1-pro por frase (~158 ppm), reserva **Ethan** `536d3a5e…`; `visual.gerador: codex` (fallback gemini só pontual), estilo cartoon + `biblia/visual-foto.yaml` (foto vintage p/ StillParallax); render Runpod; teto US$ 4/vídeo |
| Bíblia | `biblia/` | README (marca, série, eixo, o que NÃO fazer, políticas, teste), roteiro (hook dos modelos, item de ~1,7 min, ordem, fecho), titulo (3 fórmulas), thumb (3 padrões A/B/C), visual (B2 como gabarito, ritmo 22–25/min, crédito, som com stamp 0.45), voz, **fair-use** (vídeo real, ≤ 5 s, ≤ 15–20% medido, crédito em tela e descrição, "Verificações") |
| Remotion base | `remotion/` | cópia dos componentes PFS da amostra B2 (crédito `Cred` 25 px com filete amarelo, `SeloItem`, letreiro, 20 tipos); composições `Video`, `GabaritoB2` (não editar), `Demo`; **`ClipeIA` fora do mapa** (sem clipe de IA); `gabarito-b2/` = ferramentas da amostra (b2.py, mix.py, voz, âncora, QA de voz) para adaptar; testado: 40 stills da Demo + 3 do GabaritoB2 na VPS, sem erro |
| Banco | `youtube.canais` | `come-again` inserido com o **mesmo channel id** `UCou1N3ySJ_9mX6NY_pIM0Aw` (status `ativo`); `lugares-guerra-en` → `channel_id NULL`, status `arquivado`, nicho com nota "ENCERRADO 29/11/2026". Solução mínima por causa do `UNIQUE (channel_id)`. Vídeos antigos continuam com `canal_slug = lugares-guerra-en` (nada apagado) |
| Métricas | `metricas_canal` (por channel_id) segue contínua | `report.py come-again` leu o canal (título "Come Again?", 5 vídeos antigos) ✓; `reporting.py --criar-jobs/--baixar --canal come-again` reaproveitou os 3 jobs e 0 relatórios novos (sem duplicar) ✓ |
| Reporting | `reporting_jobs` (3) e `reporting_relatorios` (165) | `canal_slug` passou de `lugares-guerra-en` para `come-again` (os jobs são do canal do YouTube; sem isso o próximo `--baixar` rebaixaria tudo em duplicata). `alcance_diario` antigo (207 linhas) ficou com o slug antigo |
| Token | `~/.segredos/youtube/tokens/come-again.json` | **symlink** para `lugares-guerra-en.json` (mesmo OAuth; nada copiado nem impresso). As tools acham o token pelo slug |
| Código | `tools/analytics_completo.py` (PADRAO), `tools/rotinas/reembalagem.py` (CANAIS), `tools/rotinas/backlog.py` (CANAIS + `SEM_AGENDA`), `tools/rotinas/backlog.sh` (espelho), `tools/rotinas/noturna.py` (NECESSIDADE, TETO, REGRAS_CANAL) | `lugares-guerra-en` trocado por `come-again` onde roda coleta (senão o analytics tentaria regravar o channel id no slug arquivado e bateria no UNIQUE). `noturna.py` só ganhou a config do canal; **não** foi para o `noturna.env` |
| Backlog | `youtube.backlog` ids 73–82, `backlog.md`, `backlog-inicial.json` | 10 temas do §8, todos `proposto`; 1º = **80s Toys** (nota 9,0). `SEM_AGENDA` impede o agendar de distribuir em noites. Os 6 itens `agendado` do Clearance voltaram a `proposto` (histórico no `historico` jsonb) |
| Mapa | `MAPA.md` | linhas do `come-again` e do `lugares-guerra-en` (arquivado); `canais/lugares-guerra-en/canal.yaml` com status ARQUIVADO |

## Decisões (fonte: RELATORIO §8/§12 e brief de 29/11/2026)
Nome Come Again?/@ComeAgainFiles; "Pulled From Shelves" = série (letreiro), fora do título; eixo "o que mudou depois"; hook dos modelos; visual = B2 (sem clipe de IA); vídeo real com a regra de fair use; Verity no teste, Ethan reserva; stamp 0.45.

## Pendências / riscos
- **Cadência** na fábrica noturna: decisão do Rodrigo. Para ligar: pôr `come-again` no `CANAIS` do `~/.config/fabrica/noturna.env`, tirar de `SEM_AGENDA` no `backlog.py` e decidir se entra no portão de imagens do Codex (`ORDEM_IMAGENS` do `noturna.py`/`codex_janela.py`, hoje Dossier → História).
- **Vídeos antigos do Clearance** no canal: o Rodrigo passa para privado. Enquanto públicos, aparecem nas métricas do `come-again` (analytics por vídeo grava com `canal_slug = come-again`; `youtube.videos` deles segue no slug antigo).
- `alcance_diario` do mesmo canal fica dividido entre os dois slugs (antes/depois de 29/11): some por `video_id` ou junte os dois slugs em análise histórica.
- O `noturna.py` ainda tem `lugares-guerra-en` no `PADRAO["CANAIS"]` (o `noturna.env` sobrescreve e não o inclui); não mexi para não alterar a cadência.
- `node_modules` do Remotion é symlink para `dossie-es/videos/017-gulag/node_modules`: se a limpeza apagar, `npm ci`.
- Mapa2D só tem polígono da Califórnia (README do Remotion, Limitações).
