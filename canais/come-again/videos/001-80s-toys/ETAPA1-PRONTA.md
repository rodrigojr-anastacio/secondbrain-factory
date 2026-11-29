# ETAPA1-PRONTA · come-again/001-80s-toys · 29/11/2026 · video_id 68

**Crivos:** embalagem r3 **APROVADO** (`CRIVO.md`) · ângulo r2 **APROVADO** (`CRIVO-ANGULO.md`) · similaridade **4/100**. Pares registrados em `youtube.embalagem_variantes` (vídeo 68).

## 3 pares aprovados
| par | título | padrão do título | thumb (padrão) | texto |
|---|---|---|---|---|
| A | The Most Dangerous 80s Toys Ever Sold | fórmula 2 da bíblia (controle) | `still-life-palavra`: dardo grande brilhando + balão + clackers rachados, etiquetas pequenas BANNED 1988 / WARNING 1994 / SEIZED 1985 | "too late." |
| B | 8 Popular 80s Toys Regulators Caught Too Late | N + década + consequência | `grade-produtos`: 6 objetos em papel claro com o atraso ('85→'89, '70→'88, '77→'99, '82→'88, '83→'09, '80→'94), baú circulado | pares de anos |
| C | The 80s Toys Behind Today's Safety Rules | origem das regras | `antes-depois` (desvio declarado da bíblia C): pistola preta em foto vintage "1987" × com ponta laranja "TODAY" | "WHY ORANGE?" |

**Promessa:** oito coisas que crianças tinham nos anos 80, que machucaram gente de verdade, e a regra exata que cada uma deixou (ponta laranja, aviso de engasgo, dobradiça da tampa), com os documentos reais na tela. **Paga:** hook (0:00–0:12, "Each one left a rule behind.") + item 1 (até ~2:05 est.: lei de 1988, regra de 1989, plugue laranja). Itens 3/4/6 dizem "too late" (T2).

**Ângulo:** "a regra que cada um deixou" (ANGULO.md), década de 80 completa, fora do consenso da manada (lawn darts sem Riverside/David Snow; arma sem Quantico/BJS; nada de Sky Dancers/Snacktime/Aqua Dots). Cota própria 84%.

**Duração estimada:** 16:55 (2.431 palavras). **Terceiros previstos:** 1,5% (15,7 s; maior 3,47 s; teto 15–20%).

## O que a etapa 2 precisa saber
1. **Fonte única:** `roteiro.py` (texto) + `storyboard_plan.py` (planos). `python3 roteiro.py` regenera `SCRIPT.md`, `blocos.json`, `storyboard.json`, `cenas.json`, `cenas-foto.json`, `STORYBOARD.md`, `src/timeline-est.json`, `midia/medicao-prevista.json`. Depois da voz, ancore os tempos no Whisper (modelo: `canais/come-again/remotion/gabarito-b2/` → `ancorar.py`, `b2.py`, `mix_b2.py`) e gere `src/timeline.json`.
2. **Voz:** Fish Verity por frase (`canal.yaml`), 87 blocos; números já por extenso, anos em dígitos (como a B2). Conferir com Whisper "Voltron", "Pediatrics", "seventy to ninety cc", "four thousand, six hundred".
3. **Imagens (Codex, US$ 0):** 43 cartoon (`cenas.json`, estilo do `canal.yaml`; `O1x`/`O2x` = objetos isolados para recorte) + 8 foto (`cenas-foto.json`, `--visual canais/come-again/biblia/visual-foto.yaml`). **Copiar da amostra B2** (`pesquisa/novo-canal-2026-11-28-produtos-vs-golpes/amostra-2min/remotion/public/img/`): C01, C02, C04, C07, C08, C09, O01, O02. Sem rosto de criança, sem marca, sem texto.
4. **Vídeo real e documentos já cortados** em `public/clips/` (28) e `public/img/doc_*.png` (14) — fora do git (`public/` no .gitignore); brutos em `midia/` (1,1 GB, fora do git). Licenças e créditos: `licencas.md` + `midia/clips.json` (o crédito de cada plano já está no storyboard). Grifo dos docs: `midia/docs_pos.json`.
5. **Remotion:** copie a base `canais/come-again/remotion/` (README, "Como um vídeo usa isto"). `CartaoItem` com `img` (produto na bolha), `TVRetro`/`Polaroid` com `clip` + `cred`, `DocGrifo` com `docs_pos`. Letreiro "80s TOYS · PULLED FROM SHELVES · " e selo por item já no `timeline-est.json`. Tipos usados existem todos na base (sem `ClipeIA`; `Mapa2D` não usado).
6. **Thumbs:** 3 artes, uma por conceito (EMBALAGEM.md: A still life, B grade, C antes/depois). Na C: nada de mão segurando a arma nem cano para a câmera. Base da C esquerda = mesmo prompt do `F01`.
7. **QA:** promessa na `legendas.srt` (hook e fim do item 1); etiquetas da Thumb A (L7, B6, C4b); % de terceiros medido ≤ 20% e crédito do 1º ao último quadro; subir **privado** e conferir "Verificações" antes de abrir (Rodrigo).
8. **Atenções de fato:** `rv_toystore_80s` é a oficina do Papai Noel de um PSA da FDA (usado só como "brinquedos, anos 70" com o crédito do ano); ATVs dos clipes são de 2018 (ano no crédito); `rv_smallparts` é webcam de baixa qualidade (vai em Polaroid). B5 ("evenly divided") foi confirmado no crivo de ângulo r2.
9. Teto do vídeo: US$ 4 (Fish ~US$ 0,30–1 + Runpod ~US$ 0,1–0,3).
