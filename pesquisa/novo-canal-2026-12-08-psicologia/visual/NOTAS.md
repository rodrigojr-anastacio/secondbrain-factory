# Estilo de edição: 8 vídeos baixados em 480p (só vídeo, no $TMPDIR; apagados depois) · 08/12/2026

Método: `ffmpeg` scene > 0.3 (`cortes.csv`: id, duração s, cortes no vídeo todo, cortes nos 90 s iniciais), contact sheets (2 s nos 90 s iniciais; 15 s no vídeo todo). **Os cortes por scene-detect subestimam** quando a troca é fade/zoom lento (wi-6K = 0). Proporções de plano são **estimativa visual [O] a partir das contact sheets**, não contagem quadro a quadro. Voz: não ouvida (sem áudio baixado); legendas automáticas indicam locução contínua. Assistidos no navegador 70–75 s cada, tocaram em todos.

| id | canal (idioma) | views | dur | cortes/min (90 s) | formato visual [O] | stock real | IA/ilustração | texto/motion |
|---|---|---|---|---|---|---|---|---|
| p6YEoI7HPt8 | Dinguerie Psychologie (fr) | 473 mil | 19:43 | 28,7 | **mistura**: stock real (pessoas, lojas, escritório) + mascote cartoon de camisa azul/verde (IA) + infográficos + cartões de texto com legenda grande | ~40% | ~35% | ~25% |
| GrdWK-0USDM | Jung Thoughts (en) | 3,1 mi | 22:29 | 12 | maior parte do vídeo = retratos de pintura (provável domínio público) em sequência, cada um repetido ~2 quadros da sheet; os 90 s iniciais misturam foto de arquivo de Jung, clipes de vídeo escuros (mulher rezando, silhueta em cadeira = parece stock), ilustração tinta/IA, cartões de texto preto com palavra em vermelho | ~15% (só no início) | ~25% | ~10% + ~50% pintura/arquivo |
| wi-6K_cRV7o | Explorar la Mente del Universo (es) | 252 mil | 33:58 | 0 | **uma foto em PB de Jung** com fundo de estrelas animado + legenda verde o vídeo inteiro (~34 min) | 0 | 0 | 100% foto estática + legenda |
| N81Nrt6cQXk | The Psychology of Mindset (fr) | 409 mil | 18:29 | 8 | 100% ilustração IA (mesmo personagem branco de moletom, estilo cartoon/storyboard) + legenda | 0 | ~95% | ~5% |
| CkP_8bkjf1E | PsychToons (en) | 5,8 mi | 14:44 | 17 | ilustração estilo palito/rabisco, paleta suave, cena a cada ~3 s | 0 | ~100% (ilustração) | cartões "FORTY SECONDS", "THREE DAYS" |
| 5VSvPrCEAS8 | Mentes Estóicas (es/pt) | 255 mil | 20:58 | 17 | doodle de bonequinhos + ícones + cartões de uma palavra ("FRACASO"); fundos coloridos alternados | 0 | ~100% | texto/rótulos em muitos quadros |
| ngLEMxVl1fI | Inner Lens (en) | 596 mil | 14:35 | 4 | ícones/vetor planos (porta, lupa, balão) com legenda amarela pequena | 0 | ~100% (vetor) | legenda |
| Rb-qF1_S-yE | Inner Lens (en) | 202 mil | 19:44 | 4 | idem acima | 0 | ~100% | legenda |

**Achados [O]:** (1) dos 8, só **1 mistura stock real + IA + texto** de verdade (Dinguerie, fr); os demais são 100% ilustração/IA ou arquivo. (2) Cortes: 4–29 por min nos 90 s iniciais. (3) Todos usam **legenda queimada** grande. (4) Jung (domínio público + legendas) é um **gênero próprio**: "Carl Jung" aparece em 147 títulos de outliers en. (5) Contact sheets: `visual/<id>/`. Vídeos não são guardados no repo.
**Limitação:** o 5º "IA + stock" que o brief pedia não apareceu entre os destaques buscados; Dinguerie é o único exemplo claro. Buscar mais exemplos (ex.: canais de psicologia sombria com B-roll) é trabalho da análise.
