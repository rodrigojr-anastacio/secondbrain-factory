# ETAPA 3 · lotr-fr/002-radagast · 04/12/2026

- **Código:** Remotion em `src/` (`Video.jsx` câmera + legendas, `Atmos.jsx` 11 camadas de atmosfera, `Telas.jsx` cartões/HUD/contadores, `MapBase.jsx` mapas (base do 001 + rotas/marcadores/pontos), `config.jsx` HUDs e mapas por plano, `Thumbnail.jsx`); `tools/build.py` (tempos reais, mix com ducking, srt, capítulos). Sem parallax, sem vídeo de IA.
- **Pré-QA:** 91 stills (um por plano) + grade + `preqa_visual.py` (US$ 0,225, bloqueante 0); 3 rodadas de ajuste de layout (HUD, mapas, molduras).
- **Render:** Runpod 3 partes de ~7.050 quadros (RTX 3090/A4000), ~9 min cada, **US$ 0,085 total**; juntado com `-c copy` + `mix.wav` (AAC 192k). Duração 11:46,4.
- **Título/capítulos (A, B, C):** ver `out/youtube.txt`; capítulos 0:00 · 0:31 · 2:32 · 4:22 · 6:10 · 9:07 · 10:46 · 11:21.
- **Pacote:** `entrega/` (video.mp4, thumb-A/B/C, thumbnail, youtube.txt, legendas.srt). Não enviado ao Drive.
