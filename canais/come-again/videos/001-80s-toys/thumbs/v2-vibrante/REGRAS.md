# Thumbs v2 "vibrante" (estilo MrBeast): 001-80s-toys · 29/11/2026

Pedido do Rodrigo (29/11/2026): mais contraste, cores mais vibrantes, estilo MrBeast. **Mesmos conceitos e textos** do `EMBALAGEM.md` r3 (A `still-life-palavra`, B `grade-produtos`, C `antes-depois`); as v1 em `thumbs/thumb-*.jpg` não mudaram.

## Regras aplicadas (pesquisa curta, 29/11/2026)
Não existe guia oficial do MrBeast; as fontes são análises de terceiros. Tratar números como heurística.
1. **Contraste alto entre foco e fundo**, com cores opostas no círculo cromático (objetos vermelhos/pretos sobre amarelo ou azul saturado). Fonte: [podcastle.ai](https://podcastle.ai/blog/mrbeast-thumbnails), [1of10](https://1of10.com/blog/how-to-make-thumbnails-like-mrbeast).
2. **Saturação mais alta, sem exagero** (subir ~20–30%, não 200%). Aqui: objetos ×1,15–1,35 e fundo chapado vivo. Fonte: [wildandfreetools](https://wildandfreetools.com/blog/mrBeast-thumbnail-style-formula/) (heurística, fonte fraca).
3. **Objeto recortado com contorno** (branco ou preto) **+ sombra dura** para descolar do fundo. Aqui: contorno branco 10–16 px + filete carvão 5 px + sombra dura deslocada (é também a assinatura "adesivo" do canal, `biblia/visual.md`). Fonte: [1of10](https://1of10.com/blog/youtube-thumbnail-design/), [Toptal](https://www.toptal.com/creator/post/thumbnail-for-youtube-guide).
4. **Texto enorme ou nenhum**, poucas palavras (3–4 no máx.), fonte grossa com **contorno grosso + sombra**. Aqui: Anton com contorno carvão 14–15 px e sombra dura. Fonte: [1of10](https://1of10.com/blog/how-to-make-thumbnails-like-mrbeast), [vidIQ](https://vidiq.com/blog/post/youtube-thumbnail-design-tips/).
5. **1 foco gigante** e fundo que não compete (gradiente radial + raios suaves, sem cenário). Fonte: [Buffer](https://buffer.com/library/youtube-thumbnails/), [Snappa](https://snappa.com/blog/youtube-thumbnail-best-practices/).
6. **Seta/círculo vermelho** apontando o detalhe que gera a pergunta (ponta laranja na C, baú/maior atraso na B). Fonte: padrão observado nas thumbs de curiosidade (CACTUS "rótulo + seta", `EMBALAGEM.md`).
7. **Teste em tamanho pequeno** (~130–160 px de largura) e em modo escuro antes de fechar. Fonte: [TechSmith](https://www.techsmith.com/blog/youtube-thumbnail-sizes/), [vidIQ](https://vidiq.com/blog/post/youtube-thumbnail-tips/). → `feed.jpg` (320 px) e `feed-160.jpg`.

## As 6 thumbs (1280×720, < 300 KB cada)
| arquivo | conceito | o que muda da v1 |
|---|---|---|
| `A1.jpg` | A · "too late." | dardo gigante recortado (Codex novo, fundo verde → alfa) inclinado, balão e clackers em adesivo, fundo amarelo-laranja com raios; mesmas 3 etiquetas |
| `A2.jpg` | A | igual, fundo azul-ciano |
| `B1.jpg` | B · grade de atrasos | objetos da v1 saturados com contorno branco, anos maiores com contorno, fundo amarelo com raios, baú em moldura vermelha (no lugar do círculo amarelo) |
| `B2.jpg` | B | fundo azul com 6 cartões brancos |
| `C1.jpg` | C · "WHY ORANGE?" | **a mesma pistola grande dos dois lados**: esquerda sem ponta sobre a cozinha 1987 apagada/desfocada; direita com ponta laranja (glow laranja) em azul saturado + círculo vermelho na ponta |
| `C2.jpg` | C | esquerda = foto da cozinha 1987 (F01, levemente apagada); direita pistola em amarelo-laranja + seta vermelha na ponta |

Restrições mantidas: sem rosto (nem de criança), sem marca/logo, na C sem mão e cano de lado (nunca para a câmera); texto composto no código (`thumbs_v2.py`, PIL), nunca pelo gerador.

## Autocrítica (leitura < 1 s a 160 px, `feed-160.jpg`)
- **A1/A2 ganham da v1:** na v1 o dardo some no fundo escuro; na v2 dardo vermelho + "too late." leem de imediato. A2 (azul) destaca mais o vermelho que A1.
- **C1/C2 ganham:** a pistola na v1 ocupava ~1/4 do painel; na v2 ocupa o painel e o laranja é marcado. **C1 é a mais clara** (mesmo objeto, só muda a ponta); C2 mantém a "foto dos anos 80" à esquerda, mas a pistola dela fica escura.
- **B empata ou ganha pouco:** com 6 itens, a 160 px os anos viram manchas de cor em qualquer versão; a v2 separa melhor os objetos (contorno) e B2 (cartões brancos) lê melhor que B1 (vermelho/verde sobre amarelo). Ajuste feito 1×: contorno dos anos 9 → 11 px.
- Sugestão para o "Testar e comparar": **A2, B2, C1**.

## Arquivos
`base/` (4 objetos do Codex, fundo verde), `cenas-v2.json` + `visual-produto.yaml` (prompts), `thumbs_v2.py` (composição), `comparativo.py` → `comparativo.jpg` (v1 × v2), `feed.jpg`, `feed-160.jpg` (home simulada, modo escuro, com 6 thumbs reais de concorrentes de `embalagem/thumbs/`).
Custo: US$ 0 (4 imagens pelo Codex/ChatGPT Plus; nenhum fallback pago).
