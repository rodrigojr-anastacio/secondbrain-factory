# COLETA: como os canais de game lore animado fazem a animação (08/12/2026)
Só achados brutos, sem conclusão. Custo pago US$ 0. Vídeos baixados em 480p via WARP para `$TMPDIR` (não versionados); `analisa.py` reproduz as medidas.

## Índice
1. Medição quadro a quadro (11 trechos de 10 s) → `metricas.json` (diferença quadro a quadro a 30 fps), `grades/*.jpg` (grade 12 fps, 10×12 quadros numerados)
2. Pistas públicas por canal
3. Tabela de ferramentas (preço, API, exemplos)
4. Tutoriais/cases e vagas
5. Lacunas

## 1. Medição quadro a quadro
Fonte 480p, 30 fps nativos. Para cada trecho: diferença média absoluta entre quadros consecutivos (cinza 214×120). "Corte" = diff > 12; "parado" = diff < 0,15 (quadro idêntico ao anterior); "movimento contínuo" = fração de quadros em sequências ≥ 3 quadros com diff entre 0,5 e 12; "mudança isolada" = mudança de 1 quadro cercada de quadros parados (assinatura de animação "em 2s/3s", troca seca de pose).

| trecho | vídeo @ início (s) | cortes em 10 s | % quadros parados | % movimento contínuo | % mudanças isoladas | o que se vê na grade |
|---|---|---|---|---|---|---|
| sox_a | Story of X Agent 47 @38 | 59* | 4 | 61 | 1 | fades/transições rápidas e empurrões |
| sox_b | Story of X Agent 47 @358 | 64* | 33 | 38 | 0 | sequência de planos curtos |
| sox_c | Story of X Agent 47 @131 | 10 | 11 | 66 | 1 | cartão de capítulo → casa → **câmera desce em corte transversal até o bunker** → rosto do personagem parado com ícones/balões surgindo (câmera em zoom lento) |
| sox_d | Story of X Agent 47 @500 | 1 | 65 | 23 | 0 | plano quase estático |
| nik_a | Story of Niko Bellic @200 | 41* | 10 | 48 | 2 | idem sox |
| bil_a | Born in Lore (Kratos) @397 | 11 | 6 | 71 | 0 | — |
| bil_b | Born in Lore @100 | 5 | 2 | 86 | 0 | ver abaixo |
| bil_c | Born in Lore @300 | 49* | 7 | 69 | 0 | — |
| kino_a | KinoMakesSense GoW pt.1 @992 | 3 | 7 | 56 | 12 | — |
| kino_b | KinoMakesSense @859 | 0 | 5 | 86 | 0 | sprites de combate animados |
| kino_c | KinoMakesSense @437 | 2 | 17 | 79 | 0 | — |
\* contagem alta = muitos quadros de fade/dissolve que passam do limiar 12; não são 59 cortes secos (a mediana de plano medida antes em `../visual/NOTAS.md` é 2,0–3,6 s).

Resultados agregados (todos os 11 trechos): quadros idênticos ao anterior só 2–17% (exceto sox_b 33% e sox_d 65%, planos estáticos); mudanças isoladas ≈ 0–12% (só Kino 12% no kino_a). Ou seja: o movimento é **contínuo a 30 fps (animação "em 1s" ou deslocamento de câmera/camada), não troca de pose em 2s/3s**.

Notas por trecho (observação das grades 12 fps; só 3 grades foram inspecionadas visualmente em detalhe: bil_b, kino_b, sox_c):
- **Born in Lore (bil_b, 10 s):** 5 planos (sala de Kratos com 2 personagens; cozinha à noite; sala com a menina; fileira de soldados espartanos; soldado erguendo escudo). Os **personagens ficam em pose praticamente fixa** (corpo inteiro como cutout recortado); o que se move: entrada/saída de personagem (a menina aparece no quadro ~14), **rótulos pop-up** ("LYSANDRA", "CALLIOPE", "WOODEN FLUTE", "RARE SMILE", "YOUNG SOLDIER") com seta, **ícone de objeto em círculo que surge** (flauta), **notas musicais que sobem**, painel "Born in Lore" no canto com marcador que muda, **push/zoom lento** de câmera e deslocamento horizontal. Fundo = ilustração plana com gradiente (roxo/entardecer nos planos de soldados). Sem lip-sync (narração off). Sem sinal de morphing/mão derretendo/flicker de IA de vídeo nesses 10 s; cortes secos a cada ~2 s.
- **KinoMakesSense (kino_b, 10 s):** fundo = pintura de cenário (templo, grama) com **sprites desenhados à mão que animam de verdade** (personagem de armadura branca de pé quase parado; criança que **cai, rola e se levanta**: movimento de ciclo de várias poses), depois **cena de combate em arena com ataques e efeitos** (anel de fogo, harpia batendo asas), com legenda amarela/branca "STOPPED PERSEPHONE". Transição por **wipe horizontal** (tela preta que varre). Animação limitada com poses distintas (frame-a-frame), não malha deformada. Câmera estática no plano de personagens; movimento vem dos sprites e efeitos.
- **Story of X (sox_c, 10 s):** cartão de capítulo ("CHAPTER II · THE AGENCY") com raios, **fade para casa noturna com janelas acesas**, **câmera desce em corte transversal** (casa → terra → bunker) por parallax vertical, **dissolve** para um quarto branco com **rosto de personagem (busto) quase parado** (respiração/leve deslocamento), câmera em zoom lento, **balões de fala com ícones** (janela, cadeado) surgindo/dissolvendo. Sombra suave nas bordas (vinheta). Sem lip-sync, sem IA visível.
- Em todos: nenhum dos trechos inspecionados mostrou os sinais clássicos de i2v (rosto mudando, mãos derretendo, fundo "respirando"); mas **não foi feito teste forense**; o aspecto é de arte vetorial/ilustração plana com cutout + animação de câmera + elementos que entram (pop-ups, mapas, balões). Confirmação de ferramenta (After Effects etc.) **não encontrada** (ver §2).

## 2. Pistas públicas por canal
| canal | inscritos | pistas de equipe/ferramenta | afirmações públicas |
|---|---|---|---|
| Story of X | 1,46 k (nasc. 27/11/2026) | Nenhum nome de ferramenta/equipe achado; descrição do canal: "Every story is checked against the source and animated from the ground up"; vídeos: "fan-made animated retelling… not affiliated with Rockstar/IO Interactive" (descr. Niko e Agent 47). Sem links externos nas descrições (nenhuma URL). Pedido padrão: "leave a name: the most requested character gets the next Story" | 1 comentário no Niko: "Ai slop" (0 likes), entre 109 coletados |
| Born in Lore | 72,3 k | About: "drawn and animated from scratch"; descrição: "Sources: God of War (2005), Ghost of Sparta…" (lista de fontes); sem links externos; capítulos numerados com romanos no vídeo | comentários perguntam se é IA (coleta anterior, `../COLETA.md`) |
| KinoMakesSense | 35,5 k | **Disclaimer na descrição do GoW pt.1: "Every black outline in this video is hand-drawn. AI was used only for SOME complicated background coloring assistance. The script, editing, animation, pacing, and overall production were created entirely by a human aka me Kino."** → 1 pessoa. About: "Easy to Understand Complex Ideas" | 1 comentário no GoW pt.1: "How do so many of these channels use the same exact animation?" (1 like) — sugere conjunto de animação/estilo semelhante entre canais do nicho |

Não achado (buscas web): perguntas "what software do you use" respondidas, Twitter/X, Patreon, vagas ligadas diretamente a esses 3 canais (busca por nome retornou zero). Comentários coletados: 30 (Agent 47), 109 (Niko), 200 (Born in Lore), 200 (Kino); só os trechos acima casaram com o filtro por software/AI/animação.

## 3. Tabela de ferramentas (preços de agregadores/vendors, consulta 08/12/2026; confirmar na página do vendor antes de orçar)
| ferramenta / técnica | custo | API | automação | qualidade observada / exemplo real | fonte |
|---|---|---|---|---|---|
| **Veo 3.1** (Google Gemini API) | Lite US$ 0,05/s (720p), 0,08 (1080p); Fast 0,10/0,12 (4K 0,30); Standard 0,40/s (4K 0,60) → 5 s = US$ 0,25–2,00 | sim | sim | citada em workflow de freelancer (Veo 3.1 + Kling 3.0 + Seedance 1.5 + Nano Banana Pro + After Effects); Google "Dear Upstairs Neighbors": Veo mantém estilo, mas movimento "aleatório e estranho" sem animador guiando | [openrouter.ai](https://openrouter.ai/blog/insights/ai-video-generation-api-pricing/), [contra.com](https://contra.com/p/3YqOAFWo-this-entirely-video-was-made), [blog.google](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/dear-upstairs-neighbors/) |
| **Kling 2.6 i2v** | fal: US$ 0,07/s sem áudio, 0,14 com áudio (5 s ≈ US$ 0,35); Atlas Cloud 0,06/s; Kling 3.0 via fal ≈ 0,029/s (um agregador) | sim (fal, Atlas, direto) | sim | "Kling 3.0": 3–15 s, multi-shot; preço de elements/multi-imagem 3.0 não achado | [fal.ai](https://fal.ai/models/fal-ai/kling-video/v2.6/pro/image-to-video), [revid.ai](https://www.revid.ai/case-studies/ai-video-price-index) |
| **Seedance (ByteDance)** | 2.0: US$ 0,02–0,09/s (ModelArk); agregadores 0,20–0,36/s (2.5) | sim | sim | sem exemplo de canal de lore | [seeddance.io](https://www.seeddance.io/blog/ai-video-api-pricing-comparison), [openrouter.ai](https://openrouter.ai/blog/insights/ai-video-generation-api-pricing/) |
| **Hailuo / MiniMax** | Hailuo 02: US$ 0,017–0,045/s | sim | sim | "rápido e barato" (guia de vendor) | [openrouter.ai](https://openrouter.ai/blog/insights/ai-video-generation-api-pricing/) |
| **Runway** Gen-4 Turbo | US$ 0,05/s (1 crédito = US$ 0,01); Gen-4/4.5 0,05–0,25/s | sim (API de dev) | sim | exemplos genéricos | [docs.dev.runwayml.com](https://docs.dev.runwayml.com/guides/pricing/) |
| **Runway Act-Two** (motion transfer, vídeo-guia → personagem) | 5 créditos/s = US$ 0,05/s | sim | sim | sem exemplo de canal | [docs.dev.runwayml.com](https://docs.dev.runwayml.com/guides/pricing/) |
| **Luma Ray-3** | ≈ US$ 0,08/s (1 fonte) | sim | sim | — | [openrouter.ai](https://openrouter.ai/blog/insights/ai-video-generation-api-pricing/) |
| **Wan 2.2 i2v** (open-source) | RunPod endpoint público: US$ 0,30 / 5 s 720p; pod próprio ≥ US$ 0,34/h; estimativa de blog 2025 US$ 0,10–0,25 por 10 s (não verificada) | sim (RunPod, fal, Replicate) ou GPU própria | sim | — | [docs.runpod.io](https://docs.runpod.io/public-endpoints/models/wan-2-2-i2v), [runpod.io](https://www.runpod.io/articles/guides/comfyui-wan-2-2) |
| **Wan 2.2 Animate** (motion transfer, open-source) | preço por vídeo **não achado** (existe em WaveSpeed e RunPod pod; medir tempo × US$/h) | sim (WaveSpeed) | sim | — | [wavespeed.ai](https://wavespeed.ai/ja/models/wavespeed-ai/wan-2.2/animate) |
| **Viggle** (motion transfer) | app Pro US$ 7,99–9,99/mês; plano Max US$ 63,99/mês; API relatada ≈ US$ 0,01/crédito ou /s (fontes conflitam; 1 diz que não há API) | incerto | — | — | [flowith.io](https://flowith.io/blog/viggle-ai-pricing-2026-free-vs-premium-credits), [tooliverse.ai](https://tooliverse.ai/tools/viggle) |
| Personagem consistente (refs/LoRA, Kling elements) | custo depende da plataforma; guia: travar o design do personagem e reusar | — | — | sem exemplo de canal do nicho; "image-first" (imagem preparada → Kling/Higgsfield) é o padrão relatado | [easyviral.ai](https://easyviral.ai/blog/how-to-make-ai-animated-series), [contra.com](https://contra.com/p/3YqOAFWo-this-entirely-video-was-made) |
| **Adobe Character Animator** | incluído no Creative Cloud (preço regional; fonte JP: ¥9.080/mês normal) | não (app desktop) | pouca | — | [adobe.com](https://www.adobe.com/products/character-animator.html) |
| **Moho** (Smith Micro) | perpétua: Debut US$ 59,99; Pro US$ 399,99 | não | script Lua | usada pela Riot em "Come Home" (2D) e Wolfwalkers (secundária) | [alphonsolabs.com](https://www.alphonsolabs.com/best-2d-animation-software-independent-animators-2026/amp/) |
| **Spine 2D** | Essential ≈ US$ 69–99, Professional ≈ US$ 369–449 (uma vez só; fontes divergem pelo desconto); runtimes para jogo | CLI de exportação | sim | — | [esotericsoftware.com](https://esotericsoftware.com/spine-purchase) |
| **Live2D Cubism PRO** | só assinatura; ref. US$ 230 / 3 anos (preço de tabela citado pela página de estudante) | SDK | pouca | — | [student.live2d.com](https://student.live2d.com/student-discount/en/) |
| **Cartoon Animator (Reallusion)** | Pro ≈ US$ 63 perpétua; EX ≈ US$ 277; assinatura a partir de ≈ US$ 4,49/mês (não verificado) | não | pouca | — | [alphonsolabs.com](https://www.alphonsolabs.com/best-2d-animation-software-independent-animators-2026/amp/) |
| After Effects + Duik / RubberHose | não pesquisado (Duik gratuita, RubberHose pago: **lacuna**) | script (ExtendScript) | sim | usado como pós-produção em fluxos AI+AE | [contra.com](https://contra.com/p/3YqOAFWo-this-entirely-video-was-made) |
| **Terceirizado 2D** | Fiverr (guia 2026): projeto US$ 40–467; US$ 50–300/min (low) até US$ 1.000–5.000/min (freelancer), US$ 3.000–10.000/min (estúdio); vaga Upwork US$ 50–60/vídeo; OnlineJobs ≈ US$ 3,75/h | — | — | — | [fiverr.com](https://www.fiverr.com/resources/guides/costs/2d-animation), [twine.net](https://www.twine.net/blog/freelance-animation-rates-explainer-video/) |
| Higgsfield "Faceless Studio" (produto fechado) | não coletado | ? | — | "episódio animado até 5 min com roteiro, voz, animação, música, legenda" | [higgsfield.ai](https://higgsfield.ai/blog/faceless-youtube-videos-faceless-studio) |

Referência média de mercado: mediana de 27 modelos em 26/11/2026 ≈ US$ 0,10/s (720p com áudio; faixa 0,03–0,40) — [kreatorflow/openrouter agregadores](https://openrouter.ai/blog/insights/ai-video-generation-api-pricing/).

## 4. Tutoriais, cases e vagas
- **Case de freelancer** (Contra, "Daniel Marc"): vídeo feito com Kling 3.0 + Veo 3.1 + Seedance 1.5 (vídeo), Nano Banana Pro (imagem), ElevenLabs (voz), After Effects (animação/pós) e Premiere (edição) — sem views, não é canal de lore.
- Google DeepMind: *Dear Upstairs Neighbors* e *ANCESTRA* (Veo + animadores / live action) como exemplos de híbrido humano + IA.
- Guias de vendor (Kling, invideo, Opus, Higgsfield, Pictory…): padrão "roteiro → voz → imagem consistente → i2v → edição"; **nenhum com views de canal específico nem do nicho de game lore**. Custo "US$ 2–5 por vídeo em 2 h" (aivoraai.github.io, sem verificação).
- **Vagas** (Upwork/OnlineJobs, consulta 08/12): "2D Storytime-Style Animator for Tech/Gaming YouTube Channel" (canal de 1,6 M inscritos); "YouTube Documentary Animator Needed"; "2D Animation Editor for Faceless YouTube Channel"; "Experienced 2D Animator/Editor for YouTube Videos (30 Min+)" (stickman); OnlineJobs "2D Animator" para canal de história/mitologia (40 h/semana; jun/2026); "2D Animator / Dark POV Explainer"; vaga Blenderartists "2D/3D Animator for YouTube Documentary & Wojak-Style". Sinal de que o nicho adjacente contrata humano; **nenhuma vaga identificada como dos 3 canais**.
- Estimativas pagas: US$ 50–60/vídeo (Upwork), ≈ US$ 3,75/h (OnlineJobs.ph).

## 5. Lacunas
- Nenhuma confissão pública de ferramenta/equipe de Story of X e Born in Lore (sem links, sem Patreon/X encontrados; não busquei na rede social por falta de resultado na web).
- Inspeção visual detalhada só de 3 grades (bil_b, kino_b, sox_c); as outras 8 têm só as métricas numéricas e as grades salvas.
- Sem teste forense de IA (consistência de rosto em sequência longa, "flicker").
- Faltam: preço oficial atual de Kling 3.0 elements/multi-reference, Wan Animate por vídeo, Duik/RubberHose, Moho/Spine/Live2D na página do vendor (WebFetch indisponível neste job; só buscas), views de tutoriais de YouTube; r/NewTubers e r/AnimationJobs não apareceram nas buscas.
