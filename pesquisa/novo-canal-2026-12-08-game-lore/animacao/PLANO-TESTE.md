# Plano de teste, fase 1: 3 takes lado a lado (08/12/2026)

Mesmo trecho e mesma voz da amostra reprovada (`../amostra/`, Master Chief, 22 s, en; reusar `voz/` e os tempos das palavras do Whisper). O Rodrigo assiste aos 3 e escolhe. **Teto total: US$ 5. Previsto: ≈ US$ 3.**

## Os takes
| take | técnica | o que muda em relação à amostra | custo |
|---|---|---|---|
| **T1: cutout denso** (alternativa A) | Remotion | estilo novo **vetorial chapado** (Codex com `--visual` "flat vector, contorno uniforme, 3–4 tons por cor, sem textura" + `vtracer` para limpar), 8–9 planos em vez de 5 (2–3 s cada), algo entrando ou saindo a cada 1–2 s (rótulo com seta "HALSEY", ícone em círculo, ficha "SUBJECT 117" que desliza, mapa de Eridanus com zoom), **viagem de câmera** (do capacete para o planeta e para o pátio), piscada e respiração automáticas | US$ 0 (Codex) |
| **T2: híbrido Wan 2.2 no Runpod** (alternativa B, a recomendada) | T1 + 4 planos de 5 s em Wan 2.2 i2v 14B destilado (LightX2V, 4 passos, 720p, depois upscale para 1080p) | os planos de ação viram vídeo: **Halsey anda e aponta** (1º e último quadro = poses H1 e H3), **John vira a cabeça e recua**, **clone abre os olhos e senta na cama**, **porta abre e o menino entra** | pod H100 ou A100 por ~30–40 min (subir o ComfyUI, baixar ~30 GB de pesos, 4 planos × 2 tentativas) ≈ **US$ 1,5–2** |
| **T3: híbrido Kling** (alternativa C, teto de qualidade paga) | T1 + os mesmos 4 planos em Kling 2.6 pro i2v (fal, sem áudio, 5 s) | igual a T2, trocando o motor | 4 × 2 tentativas × US$ 0,35 ≈ **US$ 2,8**; se passar do teto, 1 tentativa (US$ 1,4) |

Extra opcional, se sobrar teto: plano de rosto do John com **LivePortrait** no mesmo pod do T2 (≈ US$ 0,05).

## Como rodar (1 job, Sonnet, ~2–3 h)
1. Pasta `../amostra-v2/` (não mexer em `amostra/`). Gerar as imagens no estilo novo pelo Codex (respeitar `codex_janela.py`: fora da noite da fábrica).
2. T1 no Remotion (render na VPS: são 22 s; `TMPDIR=$HOME/cache/tmp`).
3. T2: subir pod no Runpod (template ComfyUI, A100 80 GB ou H100), enviar o workflow Wan 2.2 i2v/FLF2V em JSON pela API do ComfyUI, baixar os 4 mp4, **destruir o pod sempre** (trap), lançar o custo em `financas.consumo`. Medir o tempo por plano (dado que falta no relatório).
4. T3: `fal-ai/kling-video/v2.6/pro/image-to-video`, mesmas imagens e prompts curtos de movimento; custo em `financas.consumo`.
5. Montar os 3 mp4 com o mesmo áudio e gerar `lado-a-lado.mp4` (3 linhas, 1080p) + `quadros-T1/T2/T3.jpg`. Medir o "% de movimento contínuo" com a régua de `animacao/analisa.py` (meta ≥ 50%).
6. Entrega: Drive em `Youtube/_testes/game-lore-animacao/` (só os mp4; pelo chat, só os quadros).

## Contas e chaves
- **Nada novo.** fal e Runpod já têm chave em `~/.segredos/` (o job usa, nunca imprime). Confirmar saldo antes: `select * from financas.saldo_pre_pago` (Runpod ≥ US$ 3, fal ≥ US$ 3).
- Se o saldo do fal não der, pular o T3 e avisar; recarga é decisão do Rodrigo.

## O que o Rodrigo decide
1. T1 já "parece vídeo"? Se sim, o canal pode sair a US$ 0,4/vídeo.
2. T2 compensa os ~US$ 2/vídeo a mais? O traço aguenta o Wan sem "derreter"?
3. T3 é visivelmente melhor que T2? Só vale se for, porque custa ~4× mais por vídeo.
