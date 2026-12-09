# QA · come-again/003-christmas-toys · 09/12/2026 (Sonnet, etapa 2)

Render final: `out/video.mp4` = `entrega/video.mp4` (1920×1080, 30 fps, 29.819 quadros = **16:33,97**, 624 MB, H.264 + AAC; 9 partes no Runpod). Roteiro 2.591 palavras, voz Verity s2.1-pro (~162 ppm medidos; abaixo dos 165–175 mirados, mantidos os parâmetros do 002 por decisão do Rodrigo: `--velocidade 0.93`, `--pausa-frase 0.14`).

## Métricas pedidas (da `src/timeline.json` final + `midia/checar_midia-real.json`)
| critério | resultado | regra |
|---|---|---|
| terceiros (fair use) | **106,6 s = 10,7%** (45 trechos) | ≤ 20% |
| maior trecho de terceiro | **2,93 s** | ≤ 5 s |
| crédito em tela em todo trecho real | 100% (o callback L7-1 estava sem crédito: corrigido e re-renderizadas as partes 8 e 9) | obrigatório |
| áudio original dos trechos | nenhum (render mudo + `mix.wav`) | sem áudio original |
| **promessa paga** | hook em `legendas.srt` **0:00,0–0:09,7** ("From a science kit with real uranium inside, to craft beads that became a knockout drug when swallowed… these are the most controversial Christmas toys ever made."); item 1 começa em 0:10,4 | ≤ 10 s |
| assets distintos | **347 = 20,9/min** | piso 12, meta 18–23 |
| repetições | **0** + 1 callback marcado (`rv_gilbert_6` em L7-1, "REMEMBER?") | 0 + 1 |
| planos de mídia em tela cheia | **85,2%** | ≥ 80% |
| tempo com mídia na tela | **89,1%** | ≥ 75% |
| planos | 351 (21,2 trocas/min); nenhum > 4,0 s | — |
| borrão | sem cópia desfocada, sem giro rápido, sem blur no whip, zoom ≤ 1,3× (`checar_midia.py`: APROVADO) | bíblia 08/12 |
| tela preta | `blackdetect` 0 ocorrências; loudness LRA 2,7 LU, pico −3,7 dBFS, 0 silêncios > 1,5 s | — |

## Voz × roteiro (Whisper small, bloco a bloco, `audio/qa_whisper.json`)
90 blocos, 957,1 s de voz. Nenhuma frase faltando. Blocos < 93% (K3, E3, S3, F5, W3, W4, W6, P7, A2, A3, A4b, A7, M5, L8): diferenças de número/nome próprio (o Whisper small escreve "zerry", "wilkesbury", "4 2 million", "1 1 million"), nenhuma tag falada. Voz s2.1-pro confirmada na cobrança: 14.474 bytes × US$ 15/M = US$ 0,2171.

## Pré-QA visual (Claude, 1 quadro a cada 10 s)
- Antes do re-render (`PREQA-visual.md`): 1 bloqueante (quadro preto em 16:25, o clipe `rv_cpsia_5` congelado no 1º quadro preto) → causa = bug do `Loop` (ver abaixo).
- Render final (`qa/final/PREQA-visual.md`): **0 bloqueante**, 7 altos (texto/etiqueta sobrepondo: "CRUSHED." sob a fita do NextUp, rótulo do item sobre o cabeçalho de documento, selo "WARNING" no cartão do Furby, aberturas de animação de digitação em fundo escuro, faixa preta de 25 px num clipe de 1945, selo vazio no objeto da etiqueta). São do desenho dos componentes do canal (intencionais ou de 1 quadro de transição), não bloqueiam; ficam para o ajuste do Remotion-base.

## Problemas achados e corrigidos nesta etapa
1. **Vídeos congelados (bug do `clip_dur`)**: ver `biblia/visual.md` §Lição técnica do 003. Corrigido em `base.jsx`; as 9 partes foram renderizadas de novo (as primeiras 9 partes, congeladas, ficaram em `out/v1-congelado/`, fora do git; custo extra ~US$ 0,5).
2. Clipe `rv_furby_4` (filmagem de 1947 no item do Furby de 1998): trocado por um still novo do Codex (`C122`, loja de brinquedos de 1998) em F2-2.
3. Callback L7-1 sem crédito: crédito + moldura adicionados.
4. `node_modules` do projeto-base `canais/come-again/remotion` era symlink para a pasta do 017-gulag (removida): `npm ci` refeito (real, 329 MB, fora do git).
5. Datas: 44 FR 34892 é de 15/06/1979 (o storyboard dizia 13/06; só aparece no `STORYBOARD.md`, não na narração).

## Pendências (não bloqueiam)
- Rostos de crianças nos clipes de arquivo públicos (newsreel de 1945, comerciais): conferidos por amostragem; não há criança vítima nem ferimento. Se o Rodrigo quiser zero rosto de criança, trocar `rv_natal_12`/`rv_pw_*` por still.
- Content ID provável nos clipes da WTOL, KFMB e telejornal de 1983: subir privado e conferir "Verificações".
- `rv_cpsia_5` (Times Square, 2009) mostra letreiro do musical "The Lion King" ao fundo (obra de rua, 2 s); trocar se a verificação reclamar.
- Pendências do crivo de ângulo (f, g, h, j) seguem registradas no `SOURCES.md`; nenhuma bloqueia.
