# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/002-radagast/cenas.json` · canal `lotr-fr` · 36 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-sonnet-5-5` (API) · custo US$ 0.056 · 04/12/2026 18:08 · `tools/lore_check.py prompts`
- Resultado: passa 0 · corrigir 1 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Ard-galen (planície)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I032 | 6 | corrigir | angband, beren, carcharoth, luthien, silmarils, thangorodrim | Beren: sofrimento visível, ferimento apenas sugerido (braço sob a capa, mão fora de quadro) e Silmaril na mão direita, como a ficha exige; Lúthien: traje azul como o céu e manto bordado de flores douradas, ou o manto escuro de sombra; olhos cinzentos não são visíveis nesta distância; Thangorodrim: rochedo/precipício na face e céu escurecido sobre o norte; Angband: entrada como grande portão em túnel sob as montanhas, com fumaça e fogo, guardada; Carcharoth: lobo gigantesco e escuro no limiar, com olhos acesos (livre), mas sem sugerir mordida; O 'faint white starlike glimmer near them' é ambíguo e não sai da mão direita de Beren; pode ser lido como Silmaril nas mãos de Lúthien ou fora de lugar; Beren e Lúthien não são identificados pelos traços da ficha; 'a man' e 'a slender woman' genéricos podem virar elfa genérica sem o azul e as flores, ou até loira; O 'plain dark iron gate set in a sheer cliff' sugere um portão de ferro simples numa falésia, não um túnel sob montanhas; o risco é uma fortaleza de pedra ao ar livre; Cena de fuga: o livro diz que Carcharoth estava no limiar e o portão foi barrado; se o lobo aparece 'far behind' sem sugerir perseguição, tudo bem, mas a posição correta é na entrada |

## Cena I032 · corrigir (6/10)

Boa composição geral: três picos de cinza e escória com fumaça, planície cinza, lobo no limiar, sem sangue. Falta fidelidade nos detalhes que o gerador não conhece: o brilho do Silmaril na mão direita de Beren, as roupas de Lúthien (azul e flores douradas, ou manto escuro de sombra), o portão como boca de túnel sob a montanha e o rochedo na face. A fuga é em escala distante, então esses detalhes precisam ser descritos como cor e silhueta legíveis.

**Falta do obrigatório:**
- Beren: sofrimento visível, ferimento apenas sugerido (braço sob a capa, mão fora de quadro) e Silmaril na mão direita, como a ficha exige
- Lúthien: traje azul como o céu e manto bordado de flores douradas, ou o manto escuro de sombra; olhos cinzentos não são visíveis nesta distância
- Thangorodrim: rochedo/precipício na face e céu escurecido sobre o norte
- Angband: entrada como grande portão em túnel sob as montanhas, com fumaça e fogo, guardada
- Carcharoth: lobo gigantesco e escuro no limiar, com olhos acesos (livre), mas sem sugerir mordida

**Induz ao proibido / contradiz o livro:**
- O 'faint white starlike glimmer near them' é ambíguo e não sai da mão direita de Beren; pode ser lido como Silmaril nas mãos de Lúthien ou fora de lugar
- Beren e Lúthien não são identificados pelos traços da ficha; 'a man' e 'a slender woman' genéricos podem virar elfa genérica sem o azul e as flores, ou até loira
- O 'plain dark iron gate set in a sheer cliff' sugere um portão de ferro simples numa falésia, não um túnel sob montanhas; o risco é uma fortaleza de pedra ao ar livre
- Cena de fuga: o livro diz que Carcharoth estava no limiar e o portão foi barrado; se o lobo aparece 'far behind' sem sugerir perseguição, tudo bem, mas a posição correta é na entrada

**Sem ficha:** Ard-galen (planície) (fundo)

Prompt original:
```
Romantic 19th-century oil painting, night, extreme wide shot of the First Age: the three towering black peaks of Thangorodrim, mountains of ash and slag pouring dark smoke, and beneath them the plain dark iron gate of Angband glowing faintly red, set in a sheer cliff above a desolate ash-grey plain. On the vast plain, very small and far from the camera, two tiny figures flee away from the gate: a man stumbling and a slender woman with long dark hair in a dark cloak supporting him; a faint white starlike glimmer near them. Far behind them, on the threshold of the gate, the dark silhouette of a monstrous wolf larger than a horse. Everything at great distance, no detail of faces, no wound, no blood, no text, no letters, no frame, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, night, extreme wide shot of the First Age: the three towering black peaks of Thangorodrim, artificial mountains of ash and slag, exceedingly lofty, dense dark foul smoke pouring from their summits and darkening the northern sky, no snow, no single lava cone. At their foot a sheer black cliff face, and in it a great dark iron gateway like the mouth of a tunnel driven beneath the mountains, glowing faintly red with fire from within, wreathed in smoke. Before it stretches a vast desolate plain of ash-grey dust, barren, with no vegetation. On the plain, very small and far from the camera, two tiny figures flee away from the gate: a weary dark-haired mortal man in a rough tattered hunter's cloak, stumbling, his right arm hidden under his cloak and held against his chest, from which a tiny white-gold starlike point of light shines through the cloth; supporting him a slender elfin woman with long dark hair, in a sky-blue gown with a few golden embroidered flowers under a dark mantle, seen from behind. Far behind them, on the threshold of the gate, the dark silhouette of a gigantic black wolf, much larger than a horse, with two faint ember-red eyes, standing in wrath and not yet pursuing. Everything at great distance, back or profile views only, no detail of faces, no wound, no blood, no severed hand, no text, no letters, no frame, no film or actor likeness
```
