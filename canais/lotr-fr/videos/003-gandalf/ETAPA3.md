# ETAPA 3 · lotr-fr/003-gandalf · 13/12/2026

- **Código:** Remotion em `src/` copiado do 002 e adaptado: `Telas.jsx` ganhou `Placar` (HUD « VICTOIRES PAR LA FORCE / LE PRIX », com contador, ✓ por linha, preço que entra contando, seta « MÊME PENTE », 4ª linha GANDALF vazia de propósito) e `Anos` (contador de anos 2063→2850 e 2851→2941); `MapBase.jsx` ganhou views (estrelas, mundo, aman, erebor, dg_mordor, eriador_l), extras `shadow` (sombra que se espalha) e `ship` (navio na rota), `night` (céu estrelado) e `nolabels` (sem rótulos anacrônicos); `config.jsx` com os 10 HUDs e 8 mapas; `Atmos.jsx` com a lista de imagens escuras calculada pela luminância (`src/lum.json`). Sem parallax, sem vídeo de IA.
- **Build:** `tools/build.py` (ppm nominal 156): 169 planos, 359 legendas, 11 capítulos, 24:05,0 (43.349 quadros).
- **Pré-QA:** 169 stills + `preqa_visual.py` (US$ 0,70 em 2 rodadas; bloqueante 0); ver `QA.md`.
- **Render:** Runpod, 5 partes (RTX 3090/4090), ~US$ 0,35 no total; juntado com `-c copy` + `mix.wav` (AAC 192k). Lição: com ~25 min de vídeo, cada comando passa de 10 min (envio do bundle + stills + boot) mesmo com 5.000 quadros; partes de ~9.600 quadros e 2–3 em paralelo dão o mesmo resultado em menos tempo.
- **Thumbs:** A (Gandalf minúsculo × Olho, « ORDRE DES DIEUX ») e C (luz dourada gigante → velho curvado, seta, « RÉDUIT À ÇA »), base Codex + texto em `src/Thumbnail.jsx`. Par B reprovado no crivo r3 (não existe).
- **Título/capítulos:** `entrega/youtube.txt`; capítulos 0:00 · 0:59 · 3:53 · 6:36 · 8:45 · 12:25 · 14:40 · 17:31 · 19:22 · 20:46 · 23:32.
- **Pacote:** `entrega/` (video.mp4, thumb-A/C, thumbnail, youtube.txt, legendas.srt). Não enviado ao Drive. Banco: `youtube.videos` 85 = pronto; backlog 87 = pronto; `embalagem_variantes` A/C com arquivo das thumbs.
- **Custo e2 (US$):** Fish 1,104 + Runpod 0,35 + juiz de lore das imagens ~0,15 + pré-QA visual 0,70 ≈ **2,3** (teto 5). Codex US$ 0.
