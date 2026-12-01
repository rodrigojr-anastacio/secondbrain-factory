# ETAPA 2 · come-again/002-vintage-candy · 30/11/2026 (Sonnet)

Entrega em `entrega/` (video.mp4 567 MB, legendas.srt, thumbnail-A/B/C.jpg + thumbnail-A/B/C-vibrante.jpg, thumbs-comparativo.jpg, youtube.txt, descricao.txt, comentario-fijado.txt, capitulos.json). **Não subi ao Drive** (o orquestrador sobe: `tools/entregar_drive.sh come-again 002-vintage-candy`). Detalhes e métricas no `QA.md`.

- **Voz:** Fish Verity, por frase, `--pausa-frase 0.14 --velocidade 0.93` (173 ppm). 92 blocos, 14.900 bytes = US$ 0,22 (+ US$ 0,03 em 2 testes de 60 s).
- **Imagens:** 45 cartoon + 10 foto vintage pelo Codex (US$ 0, 0 fallback) + 8 reaproveitadas do 001; 3 bases de thumb (Codex). Objetos recortados por `tools/prep_img.py`.
- **Montagem:** `roteiro.py` com a duração real (`audio/qa_whisper.json`) → `src/timeline.json` (397 planos, 23,3 trocas/min, 17:00,5); SFX `tools/sfx_hooks.mjs`, `tools/mix.py`; componentes ajustados neste vídeo: `CartaoItem`/`SeloItem` sem número, `NextUp` com `img`+`palavra`, novo `CartaoVideo`, `Datilo` com texto escuro em fundo claro, rótulo do `TVRetro` acima do crédito.
- **Render:** Runpod em 9 partes de 3.600 quadros (`tools/parte.sh N`); ~US$ 0,21 no total. Uma parte caiu no limite de tempo do job em segundo plano e foi refeita.
- **Custo real:** Fish 0,25 + Runpod 0,21 + pré-QA 0,34 = **≈ US$ 0,81** (teto 4). Codex US$ 0.
- **Lições (Hipótese até confirmar):** (1) a Verity a `velocidade 1.0` fala ~185 ppm: para 165–175 use 0,93; (2) recortes de vídeo real podem começar com pessoa identificada fora do quadro que a miniatura mostra: ver o 1º segundo de cada clipe; (3) dois renders no mesmo comando passam dos 10 min e o job vai para o fundo: uma parte por comando; (4) `Datilo` com `fundo` claro precisava de texto escuro.
