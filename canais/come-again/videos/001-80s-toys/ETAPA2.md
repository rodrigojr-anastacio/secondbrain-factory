# ETAPA 2 · come-again/001-80s-toys · 29/11/2026 (Sonnet)

Entrega em `entrega/` (video.mp4 494 MB, legendas.srt, thumbnail-A/B/C.jpg, youtube.txt, descricao.txt, capitulos.json). **Não subi ao Drive** (o orquestrador sobe com `tools/entregar_drive.sh come-again 001-80s-toys`).

- **Voz:** Fish Verity s2.1-pro por frase, 87 blocos, 13.541 bytes = US$ 0,203; 914 s de fala; Whisper ok (`audio/qa_whisper.json`, `sim2` = similaridade sem números).
- **Imagens:** 43 cartoon + 8 foto pelo Codex (US$ 0, 0 fallback), +8 reaproveitadas da B2; 2 bases de thumb (Codex). Objetos recortados (`tools/prep_img.py`, proporção em `midia/aspectos.json`).
- **Montagem:** `roteiro.py` agora usa a duração real da voz (`audio/qa_whisper.json`) → `src/timeline.json` (367 planos, 23,1 trocas/min); SFX `tools/sfx_hooks.mjs` + `tools/mix.py` (stamp 0,45, trilha com ducking, −15 LUFS); `tools/legendas.py` → `.srt` + capítulos.
- **Correções na base do canal** (`canais/come-again/remotion/`): `Polaroid` aceita `clip`; `ObjetoAnimado` aceita `aspecto` (objetos largos eram minúsculos); `Numero` com `decimais`.
- **Render:** Runpod em 8 partes (limite de 10 min por comando), depois `concat` + mix.wav; ~US$ 0,78 no total (inclui 1 render descartado por timeout e 2 partes refeitas por timeout).
- **Custo real do vídeo nesta etapa:** Fish 0,20 + Runpod 0,78 + pré-QA visual API 0,55 (2 rodadas) = **≈ US$ 1,53** (teto 4).
- **Lições** (para a bíblia/anti-padrões, Hipótese até confirmar): (1) `render_runpod.sh` leva 7–10 min por parte de 3.600 quadros num Pod lento; partes ≤ 1.800 quadros quando o setup passa de 6 min; (2) componente com `objeto` precisa da proporção real da imagem; (3) rótulo de `Numero` não leva "%"/"$" quando há `sufixo`/`prefixo`.
