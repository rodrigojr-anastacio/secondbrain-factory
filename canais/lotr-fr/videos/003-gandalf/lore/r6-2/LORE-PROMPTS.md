# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 65 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-sonnet-5-5` (API) · custo US$ 0.061 · 12/12/2026 21:49 · `tools/lore_check.py prompts`
- Resultado: passa 2 · corrigir 0 · bloqueio 1
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Meneltarma
- Fichas recomendadas (entidade só de fundo, não bloqueia): tumbas dos reis de Númenor

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I067 | 8 | passa | ar-pharazon, numenor, sauron, umbar | — |
| I079 | 6 | bloqueio | numenor, taniquetil, valar | Númenor vista de longe deve mostrar o contorno de estrela de cinco pontas da ilha (ficha numenor); a ilha deve ter cidades de pedra com torres e grandes navios (ficha numenor); o abismo no mar engolindo a frota, que a narração nomeia (ficha numenor); a onda deve vir do mar, com a montanha como pilar isolado no centro da ilha; 'seen from far away' com uma onda subindo pelas encostas é contraditório: a ilha vista de longe não mostra uma onda escalando a montanha, e o gerador tende a fazer uma ilha redonda genérica (proibido na ficha numenor); 'island' sem descrição de forma tende a ilha redonda genérica; risco de gerar corpos ou afogados em destaque ao descrever o naufrágio, se não forem excluídos |
| I100 | 8 | passa | dard, hobbits, monts-brumeux | — |

## Cena I067 · passa (8/10)

O prompt cumpre as fichas: Ar-Pharazôn dourado e majestoso em pavilhão e trono no morro, tendas azuis, douradas e brancas como campo de flores, terras vazias, Sauron sozinho, de costas, de aparência nobre e sem batalha, e a frota com estandartes dourados e negros (ficha de Númenor) no grande porto natural de Umbar. Não há batalha, corsários, rosto nem elementos de filme. Um pequeno reforço de 'baía natural' e de silêncio é opcional, mas não necessário.

## Cena I079 · bloqueio (6/10)

A ficha numenor dá a descrição certa do Meneltarma (alto, íngreme, isolado, cume aberto, sem templo) e da onda 'green and cold and plumed with foam', e o prompt acerta nisso. Falta, porém, o que a ficha exige da Queda: o abismo que engole a frota e as cidades de pedra com torres, e a cena precisa de um enquadramento coerente (vista elevada e distante, ilha em estrela, sem afogados). 'Meneltarma' e 'tombs of the kings' são entidades sem ficha própria; os dados foram tirados da ficha numenor e da minha memória do Akallabêth. Como a ficha numenor cobre a montanha, não há bloqueio.

**Falta do obrigatório:**
- Númenor vista de longe deve mostrar o contorno de estrela de cinco pontas da ilha (ficha numenor)
- a ilha deve ter cidades de pedra com torres e grandes navios (ficha numenor)
- o abismo no mar engolindo a frota, que a narração nomeia (ficha numenor)
- a onda deve vir do mar, com a montanha como pilar isolado no centro da ilha

**Induz ao proibido / contradiz o livro:**
- 'seen from far away' com uma onda subindo pelas encostas é contraditório: a ilha vista de longe não mostra uma onda escalando a montanha, e o gerador tende a fazer uma ilha redonda genérica (proibido na ficha numenor)
- 'island' sem descrição de forma tende a ilha redonda genérica
- risco de gerar corpos ou afogados em destaque ao descrever o naufrágio, se não forem excluídos

**Sem ficha:** Meneltarma, tumbas dos reis de Númenor (fundo)

Prompt original:
```
The Meneltarma, the tombs of the kings at its feet, a lone tall steep mountain with a bare open summit and no building, at the centre of an island, as a huge wave, green and cold and plumed with foam, climbs its slopes under a dark storm sky, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
The doom of Númenor, seen from a high distant vantage over the Great Sea: a five-pointed star-shaped island with white stone towered cities and harbours along its coasts, and at its centre the Meneltarma, a single tall steep isolated mountain with a bare, open, unroofed summit and no building at all, with low stone tombs of kings at its foot. A colossal wave, green and cold and plumed with white foam, rises from the sea and sweeps in over the island and climbs the slopes of the mountain. Out at sea a great chasm has opened, a vast whirling hollow in the waters, drawing down a fleet of tall ships with golden and black banners, tiny and distant, with no bodies or drowning people visible. Dark storm sky of heavy black clouds with a single break of cold light; no close-up of any face; romantic 19th-century oil painting in the style of Thomas Cole and Bierstadt, dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I100 · passa (8/10)

O prompt cumpre a ficha hobbits (pequeno, pés descalços e peludos, sem barba, roupa verde e amarela, de costas) e a ficha monts-brumeux (rocha bruta, escuridão quase total, sem túnel polido). Sting é descrita como lâmina élfica pequena, sem brilho azul, o que é correto porque não há orcs por perto. Pelo livro (The Hobbit, cap. 4–5), Bilbo estava de fato sem luz nos túneis, e o casaco verde e o colete amarelo são razoáveis, embora o livro não os cravasse nessa cena. Ajuste leve: mencionar que a lâmina é polida e curta, do tamanho de um punhal para um homem.
