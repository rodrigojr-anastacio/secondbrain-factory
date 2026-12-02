# ETAPA 2 PRONTA · Em Relevo 009 (02/12/2026) · `youtube.videos` id 74 → `pronto`
Duração **10:00**, entrega em `entrega/` (video.mp4 588 MB, legendas.srt, thumb-A/B/C.jpg, thumbnail.jpg = A, pacote/youtube.txt). Nada no Drive nem no YouTube (a rotina noturna sobe).
**Promessa paga em 0:12,1** (frase-âncora na `legendas.srt`; gancho do rio em 0:00). Pares A/B/C = T1/T2/T3 registrados em `youtube.embalagem_variantes`. QA em `QA.md`.
## Decisões do job
- Motor 2D `remotion/src/Video9.jsx` (base do Video8) + `shared/cenas9.py` → `cues9.json`; focos INPE desenhados em canvas a partir de `dados/scripts/pontos_json.py` (pontos únicos a 0,01° do AQUA_M-T; média 2003–2025 em células de 0,25° com jitter); séries em `dados/series-009.json`.
- Voz ElevenLabs (hook ×1,23/1,16, corpo ×1,05 ≈ 172 pal/min); Niño 3.4 de 28/11 e rio Negro de 1/12 mantidos (a fala traz a data).
- Fotos: só Marco Zero (GEA, CC BY 3.0) e lavrado (CC BY 4.0) de Commons; resto satélite NASA/Copernicus. Gancho em satélite HLS (sem foto licenciada do leito seco).
## Custo
Voz ~9.000 caracteres do plano ElevenLabs; pré-QA US$ 0,77 (3 rodadas); Runpod ≈ US$ 0,15 (1 passagem de 33 min + 2 tentativas abortadas por falta do `package-lock.json`); thumbs em código US$ 0. **Total ≈ US$ 0,92** (teto US$ 3).
## Pendências para o Rodrigo
- Conferir a sincronia da legenda no Studio; ver os selos REPRESENTAÇÃO nas manchas de 1997–98 e 2027.
- Fotos reais (rio Branco seco, queimada) ficaram de fora por licença: se quiser, buscar com crédito (Agência Brasil/GEA) numa v2.
