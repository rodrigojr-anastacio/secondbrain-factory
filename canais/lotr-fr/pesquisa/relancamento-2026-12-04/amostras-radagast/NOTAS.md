# Amostras Radagast (lotr-fr) · Codex, 04/12/2026

Ferramenta: `tools/img_codex.py lotr-fr cenas.json . --ignorar-portao --sem-fallback` (1536×864). **Custo: US$ 0** (Codex/ChatGPT Plus; cota usada ~1% 5h). Sem fal, sem Gemini. Prompts completos em `cenas.json` (conteúdo + estilo: pintura a óleo romântica, Cole/Bierstadt/Lorrain/Friedrich).
O canal.yaml do lotr-fr não tem bloco `visual`, então o estilo foi escrito dentro de cada prompt.

| # | Cena | Resultado |
|---|---|---|
| 1 | Rhosgobel vazia, porta aberta, pássaros saindo, outono, Mirkwood | Bom: luz de fim de tarde, floresta sombria, pássaros. Porta bem aberta (não "entreaberta"). |
| 2 | Radagast de costas, cajado, pássaros, entrando na floresta | Bom: manto roto, rosto oculto (capuz e barba), sem cara de ator. Cortado nos pés; trilha para a floresta ao fundo. |
| 3 | 5 Istari nos Portos Cinzentos, Círdan | Bom: barco branco, cais, Círdan barbudo recebendo, luz dourada. Os 5 magos (azul, marrom, branco, 2 cinza) estão pequenos, mas legíveis. Cidade élfica mais "Rivendell/Gondor" que fiorde. |
| 4 | Gwaihir e águias sobre Orthanc, noite, lua | Bom (v1, usada): torre preta, muralha circular de Isengard, lua, águias. A torre parece 1 prisma facetado, não 4 pilares nítidos. Refeita 1× pedindo "4 pilares": pilares melhores, mas enquadramento ruim (torre cortada, sem lua, Gwaihir fora) → guardada como `4-v2-recortada.jpg`, não usada. |
| 5 | Yavanna e Manwë em Valinor | Muito bom: Yavanna com frutas e flores sob árvore, Manwë de azul com vento, Taniquetil nevado e cidade branca ao fundo. Estilo mais "pintura sagrada pré-rafaelita" que Cole. |

Geral: sem moldura, sem letras, sem sangue. Estilo coerente entre as 5.
Arquivos: `img-1.jpg`…`img-5.jpg` (< 560 KB cada), `mosaico.jpg`.
