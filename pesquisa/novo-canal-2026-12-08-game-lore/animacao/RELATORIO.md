# Animação para o canal de game lore: análise (08/12/2026)

## Resumo (5 linhas)
1. **Os concorrentes também fazem cutout** (personagem quase parado, câmera andando, rótulos e ícones surgindo). Só o Kino anima de verdade, com sprites desenhados à mão. Não há sinal de IA de vídeo nas grades (certeza média).
2. **A nossa amostra perdeu por 3 motivos, não pela técnica:** traço de ilustração pintada (lê como "slide de imagem de IA", não como desenho animado), pouco movimento (17–43% dos quadros em movimento contínuo, contra 48–86% neles) e planos longos (4–5 s, contra 2–3 s).
3. **Alternativas:** (A) cutout "nível concorrente", US$ 0,4/vídeo; (B) **híbrido: A + Wan 2.2 open-source no Runpod** só nos ~25 planos com ação, ≈ US$ 2–3/vídeo; (C) o mesmo híbrido por API paga (Kling), ≈ US$ 9–10; (D) IA de vídeo em tudo, US$ 10–50 e risco de "AI slop"; (E) animador humano, US$ 50 a 1.000+.
4. **Recomendação: B.** É tudo controlado por código pelo agente (ComfyUI API no Runpod, que já usamos) e o personagem fica consistente, porque o Wan parte das poses do Codex e anima entre elas.
5. **Fase 1:** 3 takes do mesmo trecho do Master Chief (22 s), lado a lado: A, B (Wan no Runpod) e C (Kling, como teto de qualidade). Custo total ≈ US$ 3, sem conta nova (fal e Runpod já existem). Detalhes em `PLANO-TESTE.md`.

Fontes internas: `COLETA.md`, `metricas.json`, `grades/*.jpg` (inspecionei 6 das 11: bil_a, bil_b, kino_a, kino_b, nik_a e sox_c), `../amostra/` (`quadros.jpg` e a nossa medição abaixo).

---

## 1. Como os concorrentes fazem
| canal | o que se vê nos quadros | o que eles dizem | ferramenta | certeza |
|---|---|---|---|---|
| **Born in Lore** (72 mil inscritos) | personagens vetoriais chapados em **pose fixa** (corpo inteiro), que entram e saem do quadro; o movimento vem de **rótulos com seta** ("CALLIOPE", "RARE SMILE"), ícone em círculo (flauta), notas musicais subindo, painel fixo da marca no canto e push/pan lento; corte a cada ~2 s | "drawn and animated from scratch" | não divulgada; o resultado é típico de After Effects/Moho com bonecos recortados | alta (técnica) / baixa (ferramenta) |
| **Story of X** (1,5 mil inscritos, 291 mil views) | o mesmo molde: bustos quase parados (piscada, respiração), **câmera que viaja** (desce da casa até o bunker em corte transversal), polaroids que deslizam, bilhetes que caem, balões com ícone; transições por dissolve e wipe | "animated from the ground up"; 1 comentário "Ai slop" em 109 | não divulgada; o traço e a gramática são quase iguais aos do Born in Lore (há comentário perguntando "why do so many channels use the same exact animation?") | alta (técnica) / baixa (ferramenta) |
| **KinoMakesSense** (35 mil inscritos) | fundo pintado + **sprites chibi com animação de verdade**: criança cai, rola e levanta; Kratos × Ares com golpe, efeito e queda; rótulo amarelo com nome | "Every black outline is hand-drawn. AI only for SOME background coloring… created by a human, me Kino" | desenho à mão quadro a quadro (1 pessoa) + IA só para colorir fundo | alta (declarado na descrição) |

**Medição com a mesma régua** (diferença quadro a quadro a 30 fps; "movimento" = sequências de 3 quadros ou mais mudando sem corte):
| trechos de 10 s | % de quadros em movimento contínuo | diferença média por quadro |
|---|---|---|
| Born in Lore (3) | 69–86% | 1,7–5,8 |
| Story of X + Niko (5) | 23–66% (mediana 48%) | 0,8–6,2 |
| Kino (3) | 56–86% | 1,3–2,8 |
| **Nossa amostra** (0–10 s / 10–20 s) | **43% / 17%** | **1,35 / 0,86** |

**Leitura:** a técnica deles não é melhor que a nossa (Born in Lore e Story of X são cutout, como o nosso). O que muda é a **densidade**: sempre há algo entrando, saindo ou andando na tela, e o traço vetorial chapado lê como "desenho animado". O nosso take tinha cenário pintado e detalhado, personagem parado por 5 s e só 2 cortes a cada 10 s: por isso "não parece vídeo".

---

## 2. Alternativas para nós (vídeo de 12 min ≈ 140 planos)
| | técnica | qualidade vs. concorrentes | custo direto/vídeo | automatiza? | consistência do personagem | risco principal |
|---|---|---|---|---|---|---|
| **A** | **Cutout denso**: traço vetorial chapado (estilo novo no Codex + vetorização com `vtracer`), plano de 2–3 s, rótulo/ícone/objeto a cada 1–2 s, câmera sempre andando, transições de "viagem" (corte transversal, polaroid, wipe), piscada e respiração automáticas | igual a Born in Lore/Story of X (média) | Codex US$ 0 (~130 imagens) + voz 0,20 + render 0,15 = **≈ US$ 0,4** | sim, depois de 1 job de desenvolvimento (componentes Remotion) | alta (poses editadas do mesmo desenho) | luta e ação ficam duras; parece "mais um clone" |
| **B** | **Híbrido A + Wan 2.2 no Runpod**: os ~25 planos com ação (andar, lutar, cair) viram vídeo de 5 s, por i2v ou **primeiro e último quadro** (duas poses do Codex e o Wan anima entre elas); o resto como em A | acima de Born in Lore e perto do Kino nas cenas de ação (hipótese) | A + GPU: 25 planos × ~1 min de H100 (Wan com destilação de 4 passos) + ~10 min de pod para carregar o modelo ≈ **US$ 1,5–3** | sim (ComfyUI API, script no padrão do `render_runpod.sh`) | alta no início e no fim do plano (são nossas poses); o meio pode "derreter" | traço 2D pode ganhar volume "3D" e tremer; ~2–3 refações por vídeo |
| **C** | Híbrido por **API paga** (Kling 2.6 i2v pelo fal) | um pouco acima de B em movimento (hipótese) | A + 25 × US$ 0,35 ≈ **US$ 9–10** (Hailuo 02 ≈ US$ 1–2; LTX-2 Fast ≈ US$ 5) | sim (fal já integrado) | igual a B (Kling aceita quadro final na versão pro) | custo 4× o de B; filtro de conteúdo em cena de violência |
| **D** | IA de vídeo em **todos** os planos | fluido, mas com cara de IA | Wan/Runpod ≈ US$ 8–15; Kling ≈ US$ 50 | sim | média: o rosto deriva entre planos | comentários "AI slop", política de **conteúdo inautêntico** do YouTube (jul/2025), refações |
| **E** | Animador humano (Upwork/Fiverr) | igual ou acima do Kino | US$ 50–300 (barato) a US$ 1.000+/min | não | alta | prazo, custo, depender de pessoa |

Tempo de produção: A, B e C cabem numa noite (e2) com Codex + Runpod; D fica na fila do Runpod de 1–2 h; E leva dias.
Direitos: valem para todas o que já está em `../RELATORIO.md` (arte própria, aviso fan-made, editoras com política escrita). IA de vídeo não muda o risco de IP, mas aumenta o de "inautêntico" se o canal virar só clipes de IA (D). Animação 2D não exige o rótulo de conteúdo sintético realista (certeza média: a regra fala de conteúdo que parece real).

Fontes de preço: Kling 2.6 no fal, US$ 0,07/s sem áudio ([fal.ai](https://fal.ai/models/fal-ai/kling-video/v2.6/pro/image-to-video)); LTX-2 Fast i2v, US$ 0,04/s em 1080p ([fal.ai](https://fal.ai/models/fal-ai/ltx-2/image-to-video/fast)); Hailuo e Seedance ([openrouter](https://openrouter.ai/blog/insights/ai-video-generation-api-pricing/)); Wan 2.2 i2v no endpoint público do Runpod, US$ 0,30 por 5 s ([docs.runpod.io](https://docs.runpod.io/public-endpoints/models/wan-2-2-i2v)); animador ([fiverr](https://www.fiverr.com/resources/guides/costs/2d-animation)). Certeza média: preços de agregador mudam todo mês.

---

## 3. Pergunta do Rodrigo: ferramenta que o agente controla por código
**Sim: o Wan 2.2 (open-source) no Runpod, controlado pela API do ComfyUI ou por script Python.** Na VPS (2 vCPU, 8 GB, sem GPU) nenhum modelo de vídeo roda em tempo útil; tudo que é IA vai para o Runpod, que já usamos no render.

GPU no Runpod: H100 ≈ US$ 2,7–4,4/h, A100 80 GB ≈ US$ 1,2–1,8/h, RTX 4090 ≈ US$ 0,34–0,89/h, com cobrança por segundo ([runpod](https://www.runpod.io/pricing); [thundercompute](https://www.thundercompute.com/blog/Runpod-pricing-vs-thunder-compute)). Certeza média.

| ferramenta | o que faz | qualidade provável no nosso 2D | GPU por plano de 5 s | por vídeo (25 planos) | esforço de montar | ponta a ponta pelo agente |
|---|---|---|---|---|---|---|
| **Wan 2.2 i2v 14B + LightX2V (4 passos)** | anima a partir de 1 imagem, ou do 1º e do último quadro | **a melhor open-source** para 2D estilizado (média) | ~27 s em 720p numa RTX 5090 ([BAAI](https://hub.baai.ac.cn/view/56970); [LightX2V](https://huggingface.co/lightx2v/Wan2.2-Distill-Models)); estimo 30–60 s numa H100 ≈ **US$ 0,03–0,06** | US$ 1–1,5 + carga do modelo (~US$ 0,5) | 1–2 dias (imagem Docker com os pesos, workflow ComfyUI em JSON, script) | **sim** |
| Wan 2.2 Animate 14B | transfere o movimento de um vídeo-guia para o nosso personagem | boa em corpo inteiro; exige vídeo-guia (banco grátis tipo Pexels ou o Rodrigo gravando; **nunca** gameplay) | sem medição pública; fp8 ~18 GB; estimo 2–5 min numa H100 ≈ US$ 0,10–0,35 ([HF](https://huggingface.co/wan-ai/wan2.2-animate-14b); [ComfyUI](https://docs.comfy.org/tutorials/video/wan/wan2-2-animate.md)) | US$ 3–9 | 2–3 dias + achar um vídeo-guia por ação | parcial (o vídeo-guia é o gargalo) |
| LTX-2 / 2.5 (Lightricks, open-weights) | i2v muito rápido | média; mais "mole" que o Wan em traço chapado (baixa) | ~6 s para 5 s em 720p numa 4090 ([banodoco](https://nathanshipley.github.io/banodoco-kb/kb/ltx2/index.html)) ≈ **US$ 0,002** | < US$ 0,5 | 1 dia | sim |
| HunyuanVideo i2v | i2v 13B | boa, mais lenta e mais pesada que o Wan (média) | ~5–10 min numa H100 sem aceleração ≈ US$ 0,3–0,6 | US$ 8–15 | 2 dias | sim |
| LivePortrait | mexe rosto e expressão (piscar, falar, olhar) a partir de 1 retrato | boa em busto (plano de rosto do Story of X); falha em rosto muito estilizado (baixa) | segundos na GPU; roda na VPS em CPU, devagar | < US$ 0,1 | meio dia | sim |
| Blender headless 3D toon (Hunyuan3D-2/TripoSR → malha → auto-rig → contorno toon) | personagem 3D com cara de 2D | baixa–média: malha de imagem→3D ainda sai mole em rosto e mão | render na GPU, centavos | < US$ 1 | **semanas** (rig automático é o ponto fraco) | sim, depois de pronto; consistência perfeita |
| Blender Grease Pencil por Python | 2D vetorial com bones | = cutout do Remotion, com deformação melhor | — | — | semanas | sim, mas é reinventar o Remotion |
| Synfig CLI | renderiza arquivo .sif gerado por código, na VPS | = cutout | 0 | 0 | dias | sim; não ganha do Remotion |
| Spine / Live2D / Rive | rig 2D de qualidade, com runtime | alta | 0 | 0 | **horas a dias de editor manual por personagem** (licença Spine US$ 69–369) | não: cada personagem novo exige rig feito à mão |

**Veredito:** Wan 2.2 i2v com primeiro e último quadro (destilado em 4 passos) no Runpod é a que entra no teste. LivePortrait é um extra barato para os planos de rosto (fica para a fase 2). Animate só se B convencer e faltar movimento de corpo inteiro.

---

## 4. Recomendação
**B (híbrido): cutout denso como base e Wan 2.2 no Runpod nos planos de ação.**
- **Por quê:** a lacuna real é de densidade e traço (que A resolve de graça), e o que ninguém do nicho tem fora o Kino é **ação animada de verdade**. O Wan dá isso por centavos por plano, controlado pelo agente, sem conta nova e partindo das nossas poses (consistência).
- **Se B não convencer:** A puro (empata com Born in Lore e Story of X) ou C, se a diferença de qualidade do Kling justificar ~US$ 7 a mais por vídeo.
- **Não recomendo** D (risco de "slop" e de "inautêntico") nem E (não escala com a fábrica).
- Para escalar (depois da aprovação): 1 job de desenvolvimento com o estilo vetorial na bíblia, os componentes Remotion (rótulo com seta, ícone em círculo, corte transversal, polaroid, piscada e respiração) e `tools/video_wan_runpod.sh` (pod, ComfyUI, lote de planos, conferência e destruição do pod, custo em `financas.consumo`).

## Lacunas
- A ferramenta exata do Born in Lore e do Story of X continua sem confirmação pública.
- O tempo do Wan numa H100 é estimado (o número publicado é de RTX 5090); a fase 1 mede.
- Não há teste forense de IA nos vídeos deles; só inspeção visual das grades.
