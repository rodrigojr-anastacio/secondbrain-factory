# ETAPA 2 PRONTA — amostra "Pulled From Shelves" (29/11/2026)
Entrega em `entrega/` (mp4 fora do git; **não subi ao Drive**, o orquestrador sobe): `amostra-A.mp4` e `amostra-B.mp4` (2:06,33 cada), `contact-sheet-A/B.jpg`. Detalhes: `QA.md`, `CUSTOS.md` (**US$ 1,47** de US$ 4). 22,8 trocas/min (meta 22–25), −15,4 LUFS.
Reproduzir: `tools/voz_pfs.py` → `tools/qa_voz.py` → `python3 roteiro.py` → `tools/ancorar.py` → `remotion/tools/sfx_hooks.mjs` → `tools/mix.py A|B` → `tools/render_runpod.sh` (ver QA.md).
Mídia (fora do git): `fonte-img/` (jpg do Codex), `audio/`, `audio-mix/`, `remotion/public/{img,clips}`. Recortes dos PDFs: `tools/prep_assets.py` (PDFs em `~/cache/tmp/pfs-docs`, pymupdf em `~/cache/tmp/pymupdf`).
