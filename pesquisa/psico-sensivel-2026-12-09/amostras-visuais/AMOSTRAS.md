# Amostras visuais · canal "sensitive person" (fase 1) · 09/12/2026

Modelo: Codex CLI (ChatGPT Plus, `tools/img_codex.py`, canal `lotr-fr` só como carcaça com `--visual` sobrepondo estilo, sem refs, sem fallback). 15 imagens, 1536×864; **custo US$ 0** (nada pago). Texto das thumbs composto no código (Pillow, Liberation Serif, 1280×720). Scripts temporários em `$TMPDIR`.

Cenas iguais nas 3 direções: q1 olhar desviado na sala · q2 deitada no escuro, mente acelerada · q3 sozinha na multidão · q4 janela ao amanhecer. Prompt de cena (comum): ver `cenas` abaixo; prompt final = cena + estilo da direção.

- q1 "a person walks into a dimly lit room full of people and notices, with a tense posture, one person glancing away"
- q2 "a person lying awake in bed in a dark bedroom, eyes open, thoughts racing, faint light from a window"
- q3 "a lone person standing still in the middle of a crowded busy street, overwhelmed, people blurred as motion around them"
- q4 "a person at peace standing alone by a window at sunrise, soft golden light, quiet calm morning"

## D1 · Pintura escura com silhueta
Estilo: "Dark moody oil painting, heavy visible brushwork, deep warm palette of umber, ochre and burnt orange with black shadows, a single solitary human figure as a faceless silhouette, chiaroscuro, no text, no frame, no real person likeness". Thumb: "THEY STOPPED EXPLAINING" serifa branca.
- Prós: clima forte, coeso, paleta quente reconhecível. Contras: a silhueta da thumb ficou minúscula (refazer a base com figura maior); q1 tem várias figuras (foge de "1 figura"); estilo pintado escuro é o mais saturado de clones no nicho (risco de clone: **alto**).

## D2 · Personagem recorrente (tinta + aquarela)
Estilo: traço fino, aquarela dessaturada, personagem fixo (jovem de bob castanho, cardigã mostarda). Thumb: "PEOPLE WHO FEEL TOO MUCH" (serifa creme com contorno).
- Prós: personagem mantido nas 4 cenas, emoção legível, melhor em miniatura (cardigã mostarda é âncora visual). Contras: consistência veio do prompt, não de referência (testar 10+ cenas); texto da thumb disputa com o rosto da base (afastar o texto/personagem); parece "livro infantil", risco médio de clone.

## D3 · Fala interior (cinematográfico, espaço negativo)
Estilo: tom foto-realista discreto, grão, dessaturado, figura minúscula. Thumb: "“I Notice Everything”" em serifa itálica.
- Prós: muito espaço negativo (cabe legenda/texto), barato de variar, risco de clone baixo. Contras: pouca emoção legível em miniatura; q2 e q1 quase escuras demais no celular; thumb sem figura forte (base precisa de um ponto focal).

Arquivos: `D<n>/D<n>-q1..q4.jpg`, `D<n>/D<n>-thumbbase.jpg`, `D<n>/D<n>-thumb.jpg`, `D<n>-sheet.jpg`, `PAINEL.jpg` (linhas = D1, D2, D3).
