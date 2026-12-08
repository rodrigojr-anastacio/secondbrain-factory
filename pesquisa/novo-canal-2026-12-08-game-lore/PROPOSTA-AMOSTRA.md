# Proposta de amostra: take de 20 s com personagem em movimento

**Para:** o Rodrigo ver o estilo antes de qualquer canal (fase 1, regra 7). **Teto: US$ 1,50** (limite dado: US$ 3).

## O quê
| item | escolha | porquê |
|---|---|---|
| Personagem | **Master Chief (John-117)**, Halo | demanda en sem animado; Microsoft permite monetizar fan content; ninguém do formato fez |
| Idioma | inglês (+ versão B em espanhol, mesma imagem) | matriz: en 1º, es 2º; testa o "dublar barato" |
| Estilo | 2D flat, contorno fino, bonecos de cabeça grande **mas sem copiar** o chibi do Born in Lore nem o vetor do Story of X: paleta fria (verde-oliva, aço, laranja de alerta), textura leve de papel | identidade própria |
| Ângulo | **contador na tela** ("AGE 6", depois "No. 117") que muda no meio do take | é o elemento novo do canal |

## Roteiro (20 s, ~55 palavras, ~165 ppm)
> **[0–5 s]** This helmet has never been taken off on camera. The face inside belongs to a six-year-old.
> **[5–11 s]** In 2517, a scientist named Halsey picks him from a schoolyard on Eridanus Two. **[contador: AGE 6]**
> **[11–16 s]** That night, a copy sleeps in his bed. It's built to die within months, so nobody comes looking. Remember that copy.
> **[16–20 s]** The boy gets a number instead of a name. **[contador vira: No. 117]**

(Fatos: programa SPARTAN-II, John nascido em 2511, levado aos 6 anos em 2517, substituído por um clone "flash" que morreu; fonte: *Halo: The Fall of Reach*, Eric Nylund, 2001. Certeza alta. Conferir com a wiki antes de gravar.)

## Planos (4)
| # | dur | imagem | movimento |
|---|---|---|---|
| 1 | 5 s | capacete do Chief numa mesa escura, luz no visor | parallax (Depth Anything, como o lotr-fr) + reflexo correndo no visor |
| 2 | 6 s | pátio de escola; menino John (cutout) e Halsey (cutout) | **rig**: Halsey entra andando (troca de 3 poses + bob), aponta (braço em pivô); John vira a cabeça (2 poses) e pisca; contador "AGE 6" entra com tique |
| 3 | 5 s | quarto à noite, cama com o clone | olhos do clone abrem/fecham, cortina mexendo; câmera empurra; **plano B: o mesmo still em image-to-video (Kling 2.6 Pro, 5 s)** para comparar |
| 4 | 4 s | menino de costas diante de porta com "117" | contador rola de "AGE 6" para "No. 117"; porta abre (peça separada), luz entra |

## Como gerar no nosso stack
1. **Imagens (~12):** 4 fundos sem personagem + folha de poses do John criança (3 poses + olhos abertos/fechados) + Halsey (3 poses + braço separado) + capacete + porta (peça). Gerador: **Codex** (US$ 0) se houver janela livre de dia; senão fal nano-banana 1536×864 (~US$ 0,05 cada ≈ US$ 0,60). Personagens em fundo chapado → alfa por recorte (rembg/limiar) → PNGs.
2. **Profundidade:** `scripts/depth.py`/`camadas.py` do teste do lotr-fr nos planos 1 e 3 (US$ 0).
3. **Animação:** Remotion, componente `Rig` (troca de pose por quadro-chave, pivô de braço com `rotate`, piscar, respiração 1%, entrada com spring) + contador tipográfico. Sem quadro a quadro.
4. **i2v (só plano 3, variante B):** Kling 2.6 Pro 5 s ≈ US$ 0,35 (`--video` do teste).
5. **Voz:** Fish, voz masculina en grave (≈ US$ 0,05); versão es com voz es (≈ US$ 0,05). Música livre de royalties, nada de áudio do jogo.
6. **Render:** 20 s 1920×1080 na VPS (teste de segundos é permitido) ou Runpod (≈ US$ 0,05).

## Saída esperada
`amostra/take-A-rig.mp4` (en), `take-A-rig-es.mp4`, `take-B-i2v.mp4` (plano 3 com IA), `frames.jpg`, `LEIA.md` com custo real. MP4 ao Drive, nunca pelo chat.

## Custo
| item | US$ |
|---|---|
| imagens (fal, se Codex indisponível) | 0,60 |
| Kling 2.6 Pro 5 s | 0,35 |
| voz en + es | 0,10 |
| render | 0–0,05 |
| **total** | **≤ 1,10** |

## O que o Rodrigo decide olhando
1. Rig (A) convence como "personagem se mexendo" ou precisa de i2v (B)?
2. O traço é próprio o bastante (não parece Story of X/Born in Lore)?
3. en ou es soa melhor para abrir o canal?
