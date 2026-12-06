# QA · Em Relevo 010 · Por que o calor do Super El Niño parou antes de São Paulo (05/12/2026)

**Veredito: APROVADO** (1ª rodada de QA; correções do pré-QA feitas antes do render final).

## Objetivo (`tools/qa.sh`)
690,33 s (11:30) · 1920×1080 · 30 fps · H.264+AAC · −15,2 LUFS (LRA 2,3, pico −1,4 dBFS) · 0 quadros pretos · 0 silêncios · 5 cortes no 1º minuto · SSIM das 7 partes ≥ 0,987 (render Runpod, Pods destruídos).

## Voz × roteiro (Whisper, `qa/voz_diff.txt`)
Similaridade média 0,966; piores: b34 0,84, b14 0,91, b29 0,92, b40 0,92 (grafias INMET/INPE/nomes, sem frase faltando nem tag falada).

## Itens do brief
| item | resultado |
|---|---|
| 6b `SIMILARIDADE.md` | 12/100 (< 30) |
| 6c `CRIVO-ANGULO.md` | aprovado (r1) |
| Promessa paga em `legendas.srt` | **0:28–0:38** (b03: "Era para o El Niño mais forte em décadas esquentar o Sudeste. Em São Paulo, o calor da estação não veio. Ficou do outro lado de uma linha, em Brasília, Goiânia e Palmas."); número da linha (SP −0,7 × Goiânia +1,3) em 1:44–2:00; T3 "o dobro" já em b05 (~1:00) |
| A/B/C = T1/T2/T3 | sim (`youtube.embalagem_variantes` vídeo 77) |
| Thumbs = conceito | A cena-acao (Brasília, "AQUI, SIM"), B documento-evidencia (IMERG, "SÃO PAULO"), C numero-estatistica ("2×" + "DIAS QUENTES?"); 3 padrões diferentes, < 500 KB |
| Sem IA/"morte"/gancho de próximo vídeo | ok |

## Pré-QA visual (`PREQA-visual.md`, US$ 1,25 em 3 rodadas)
16 bloqueantes corrigidos (bordas de camada, rótulos cortados, fichas sobre pinos, títulos sobrepostos). Sobrou 1 apontamento ("2023: FAIXA NO RS" cortado), corrigido sem nova rodada. "Barra de 2024 ausente" é intencional (crescimento "solo" em b30).

## Pendências/ressalvas para o Rodrigo
- Rondonópolis 42,3 °C (INMET via Climatempo) não reconferido no portal INMET.
- Niño 3.4 de 03/12 (+3,68 °C) fica com a data na fala.
- Painel El Niño nº 6: cartão feito no código, PDF não baixado.
- Fotos sem licença confirmada (Rondonópolis, BH, Palmas, Cantareira, enchente 1983, Campo Grande) foram trocadas por satélite/mapa/GOES (plano B). Thumb A usa `pzzb5237` (`pzzb5391` não testada).
- Foto Piracicaba rotulada "PIRACICABA (SP) · 13 NOV 2023" (muro de cemitério, sem vítimas).

## Custo (banco: `financas.consumo`, ref 77)
Runpod ≈ US$ 0,14 (7 partes) + pré-QA US$ 1,25 = **≈ US$ 1,4** (teto US$ 3); voz ElevenLabs pelo plano.
