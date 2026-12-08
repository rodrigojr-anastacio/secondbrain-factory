# Diagnóstico: borrão, mídia pequena, pouca mídia e repetição (001 e 002) · 08/12/2026

Pedido do Rodrigo (08/12/2026), assistindo ao 001 (80s Toys) e ao 002 (Vintage Candy): (1) "numa tentativa de colocar animação nas imagens, fica com um borrão"; (2) "as imagens e os vídeos que passam ficam num tamanho muito pequeno"; (3) "estamos usando pouco ainda imagens e vídeos, e por vezes repetindo as mesmas imagens e os mesmos vídeos; fica maçante"; (4) trocar para a voz Ethan.

**Fonte das medidas.** Os `out/video.mp4` do 001 e do 002 não estão mais na VPS nem no Drive (a pasta `Youtube/"Come Again?"/` só tem uma amostra de outro canal). Medi pela **fonte do render**: `src/timeline.json` (cada plano, tipo, duração e asset), a geometria dos componentes em `src/pfs/` (1920×1080), a resolução nativa de cada arquivo em `public/` (ffprobe), os stills do pré-QA do 002 (`videos/002-vintage-candy/preqa/<quadro>.png`, 1 a cada 10 s) e **quadros renderizados de novo hoje** a partir do mesmo projeto do 002 (Remotion na VPS, `$TMPDIR`). Ferramentas: `tools/medir_timeline.py` (área, ampliação, repetição), `tools/medir_modelo.py` (modelos), `../../remotion/tools/checar_midia.py` (o pré-QA novo). Números brutos: `medida-*.json`, `checar-*.json`, `modelos.json`.
Certeza: **[M]** medido · **[P]** provável · **[H]** hipótese.

## 1. Borrão: 3 efeitos borram, 1 amolece

| # | efeito (componente) | o que faz | onde | prova |
|---|---|---|---|---|
| 1 | **StillParallax** (`ClipeIA.jsx`) | "parallax falso": uma **cópia do still desfocada (blur 5 px) e ampliada (z×1,18 → até 1,42×)** na faixa de baixo (máscara 62–82%), andando 1,9× mais rápido que a imagem. É a "tentativa de animar a imagem": o rodapé vira um fantasma duplicado e borrado | 001: 16 planos (4,6% do tempo) · 002: 17 planos (4,1%) **[M]** | `quadros/sp-faixa.jpg` (002 C6-4, q18120: cigarros duplicados e borrados embaixo), `quadros/sp-moldura-002.jpg` |
| 2 | **ObjetoAnimado `girar`** (`Cenario.jsx`) | recorte girando **6°/quadro = 180°/s**; a ponta de um objeto de 1.100 px anda ~57 px por quadro → rastro/fantasma no vídeo (o encoder e o olho fundem os quadros) | 001: 15 planos (4,0%) · 002: **34 planos (8,8%)** **[M]** | `quadros/girar-3quadros.jpg` (002 K1-4, média de 3 quadros seguidos = 1/10 s) |
| 3 | **Whip** (`Whip.jsx`) | transição com **feGaussianBlur horizontal de 90 px** nos 6 primeiros quadros | 001: 14 · 002: 19 transições **[M]** | `quadros/whip.jpg` (002 H1-6, q209) |
| 4 | vídeo real em baixa resolução na TV | 5 dos 30 recortes do 002 têm **400×300** (ampliados **2,4×** na tela da TV) e 22 têm 640×480 (1,4×), mais scanlines | 002: rv_courthouse, rv_chocolate, rv_candyfactory_b **[M]** | `quadros/tv400.jpg` |
| — | KenBurns (stills 1536×864 em 1920×1080) | 1,25× para cobrir + zoom 1,10–1,22 = **1,4–1,5× o nativo**: amolece um pouco, não borra | 85 planos no 002 | `videos/002-vintage-candy/preqa/1560.png` (nítido o bastante) |

**Causa principal do "borrão" que o Rodrigo descreveu ("tentativa de colocar animação nas imagens"): o StillParallax (1) e o giro rápido (2)**, os dois únicos efeitos que tentam animar uma imagem parada; o whip (3) soma um borrão de 0,2 s a cada virada de bloco. **[P]** (atribuição: é o que bate com a frase dele; os 3 efeitos existem e borram **[M]**).

O que sai e o que entra (já no Remotion-base, `canais/come-again/remotion/`):
- StillParallax: **sem a cópia desfocada**; Ken Burns limpo em **tela cheia por padrão**, zoom da câmera **≤ 1,3×** (travado no componente); parallax só com camada `frente` própria (PNG com alfa), sem blur. Prova: `quadros/depois-grade.jpg` (alto à esquerda).
- `girar` agora = `flutuar` (sobe/desce devagar, balanço ±5°). Prova: `quadros/flutuar-3quadros.jpg` (3 quadros seguidos sem rastro).
- Whip: só o deslize, sem blur.
- KenBurns: zoom travado em ≤ 1,3×; `Fundo` ignora `desfoque`.

## 2. Tamanho: a mídia ocupa ~1/3 da tela

Área da janela onde a foto/vídeo/ilustração aparece, em % de 1920×1080 (geometria do código) **[M]**:

| tipo de plano | área da mídia | 001 (% do tempo) | 002 (% do tempo) |
|---|---|---|---|
| KenBurns (tela cheia) | **100%** | 21,2% | 17,6% |
| StillParallax (moldura 1504×846 sobre fundo) | **61%** | 4,6% | 4,1% |
| DocGrifo (página inclinada, antes do zoom) | ~33% | 4,7% | 9,7% |
| Polaroid (1 foto 900×760) | ~33% | 1,6% | — |
| **TVRetro** (tela da TV 880×660) | **27%** | 16,2% | 12,7% |
| **ObjetoAnimado** (recorte sobre fundo desenhado) | **~27%** | 12,8% | 20,1% |
| CartaoItem (janela da foto 520×470) | 12% | 2,5% | 3,2% |
| Datilo, Numero, CheckX, LinhaTempo, Grade, Blueprint, Título (só grafismo, sem mídia) | 0% | 35,8% | 29,5% |

- **Área média da mídia quando há mídia:** 001 **54%**, 002 **47%**. No vídeo inteiro (contando os planos só de grafismo): **34% e 33%**.
- **Planos com mídia em tela cheia (≥ 85% da área):** 001 **49%**, 002 **38%**. Todo vídeo real passou dentro da TV (61 e 62 planos = 27% da tela), porque a bíblia mandava "vídeo real sempre em moldura" (fair-use.md, 29/11).
- **Tempo com alguma mídia na tela:** 001 65%, 002 74%; o resto é grafismo puro em fundo Memphis.

## 3. Densidade e repetição

| | 001 | 002 | ToyAutopsy (90s Toys, 17 min) | Steve Talks Food (Deadliest Candy, 14 min) |
|---|---|---|---|---|
| planos (trocas) | 367 (23,1/min) | 397 (23,3/min) | 384 cortes duros | 158 cortes duros |
| **assets distintos** | 98 | 116 | 399 | 145 |
| **assets distintos/min** | **6,2** | **6,8** | **23,3** | **10,2** |
| assets usados 2+ vezes | 62 | 71 | — | — |
| máx. aparições do mesmo asset | 7 (O19) | **11** (S60: 11 planos KenBurns no último item) | 7 | 16 (o rosto do apresentador) |
| **% do tempo com asset já visto** | **36%** | **40%** | **3,4%** | 25% (= face-cam; b-roll quase sem repetição) |

- Nosso: contagem exata por arquivo na timeline **[M]**. O `checar_midia.py` conta também os fundos de imagem e os quase-iguais e acha **170 (001) e 199 (002) usos repetidos** **[M]**.
- Vídeo real do 002: **30 recortes de 3 s para 62 planos**, cada um repetido até 4× e sempre do quadro 0 (o mesmo trecho) **[M]** (`midia/clips.json`).
- Modelos: 1 quadro por plano (cortes do `pesquisa/ritmo-2026-11-30/dados/cortes/`, +1 a cada 3 s em plano longo), dHash 16×16, mesmo asset se distância ≤ 40/256 **[M]**; "reaparição" = igual a um plano anterior não vizinho. No Steve, o grupo que mais repete é o rosto dele na câmera (`quadros/steve-repeticao-host.jpg`), que nós não temos. O método só vê cortes duros, então subestima um pouco o Steve (anima dentro do plano) **[P]**.
- **Conclusão:** trocamos de plano no ritmo do ToyAutopsy (23/min), mas com **um terço dos assets** dele; a diferença vira repetição (36–40% do tempo) e grafismo puro (30–35%). É o "maçante" **[P]**.

## 4. O pré-QA novo reprova os dois vídeos (como deveria)
`../../remotion/tools/checar_midia.py` **[M]**:
- 001: REPROVADO · 49% dos planos de mídia em tela cheia · mídia em 65% do tempo · 6,3 assets distintos/min · 170 repetições.
- 002: REPROVADO · 38% · 74% · 6,8/min · 199 repetições.

## 5. O que muda (regras em `biblia/visual.md` §"Ajustes de 08/12/2026")
1. Sem StillParallax com cópia desfocada, sem giro rápido, sem blur no whip, zoom ≤ 1,3×, still ≤ 1,65× o nativo, vídeo real ≥ 640 px de largura.
2. **≥ 80% dos planos com mídia em tela cheia (≥ 85% da área)**; vídeo real liberado em `VideoCheio` sem moldura; terceiro (fair use) em `VideoCheio` com **moldura fina de 86%**; TVRetro/Polaroid/StillParallax em moldura só como exceção (≤ 1 por item). Grafismo (Numero, Datilo, CheckX…) **sobre foto de fundo**, não sobre Memphis: mídia em ≥ 75% do tempo.
3. **Nenhum asset repetido** (1 callback marcado, no máximo); **piso de 12 assets distintos/min, meta 18–23** (ToyAutopsy 23,3). Vídeo real: o mesmo arquivo só volta em trecho não sobreposto.
4. Gabarito: `canais/come-again/remotion/` (o 003 parte dele, não do 002) + `DemoAjustes`; checagem `checar_midia.py` no pré-QA (reprova = refazer o storyboard antes do render).

**Custo para cumprir a meta [P]:** ~250–350 assets por vídeo de 15 min (contra ~100). Fontes: mais recortes distintos de vídeo liberado (um filme rende vários trechos não sobrepostos), mais páginas de documento e fotos de arquivo, e ~80–120 stills do Codex (US$ 0, mas pesa na cota do ChatGPT Plus, dividida com os outros canais).
