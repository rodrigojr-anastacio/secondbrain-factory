# ETAPA 2 · dossie-es 023 Provenzano (id 78) · 08/12/2026
Voz Fish s2.1-pro (67 blocos, US$ 0,15; respellings em `tools/gera_blocos_voz.py`), 195 imagens (193 cenas + 2 bases de thumb) **todas Codex, 0 fallback pago** (a etapa pausou 1× no reset do Codex, 07/12 22:30; 1 imagem regerada por faixa preta), build 11:55 (236 planos), pré-QA US$ 0,17, render Runpod 2× (RTX 3090; o 1º sem CTA de inscrição, ~US$ 0,07 perdidos + o 2º ~US$ 0,05), QA, 2 thumbs (A e C), pacote em `entrega/` (`video.mp4` em `out/`; a rotina noturna sobe ao Drive).
- **Promessa paga:** frase-âncora 0:26,9–0:33,0 (`legendas.srt`).
- Teto US$ 12: gasto ≈ US$ 0,6 (voz 0,15 + pré-QA 0,17 + render ≈ 0,17 + imagens US$ 0).
- Lição: depois do `build.py`, rode `inscricao.py montar` **antes** do render; e o `render_runpod.sh` leva ~20–25 min, mais que os 10 min de um comando em segundo plano padrão: rodar com `run_in_background` e timeout longo.
