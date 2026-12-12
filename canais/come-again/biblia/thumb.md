# Thumb: Come Again? · Pulled From Shelves

Fonte: RELATORIO §8 (thumb) e `pesquisa/novo-canal-2026-11-28-produtos-vs-golpes/visual/ANALISE-VISUAL.md` (ToyAutopsy, Steve Talks Food, Crunchy History; `comparativo-modelos.jpg`). 3 padrões **visuais** diferentes por vídeo (regra da fábrica de 16/11/2026); texto composto no código (`src/Thumbnail.jsx`), nunca desenhado pelo gerador.

## Padrão A (principal): still life escuro + palavra com ponto
- Fundo escuro (carvão `#15121C` com gradiente), **3 produtos genéricos** do tema em still life (Codex, sem marca), com **1 efeito** (brilho, fumaça ou rachadura).
- **1 palavra minúscula com ponto**, enorme: "recalled.", "radioactive.", "banned.", "shatterproof?" (Anton ou Bowlby One da identidade; branco ou amarelo `#FFD23F` com contorno carvão).
- **2–3 etiquetas tortas com ano** (estilo rótulo do Remotion: "banned 1988", "adults only 1970").

## Padrão B (molde Crunchy): grade de produtos
- Fundo **claro** (papel `#F4EBDD`), **grade de 6–8 produtos** genéricos recortados, legenda curta embaixo de cada ("1970", "1988"), 1 deles com X vermelho `#E63946`.

## Padrão C: prova real + carimbo
- **Foto de recall da CPSC** (CC BY/obra federal, com crédito na descrição) ou recorte do Federal Register, com **carimbo "RECALLED" / "BANNED"** vermelho torto por cima e 1 palavra.

## Regras
- **Sem logo/marca real**, sem rosto de criança, sem sangue/ferimento, sem "deadliest", sem nome do canal.
- Legível a 168×94: no máximo 1 palavra grande + etiquetas pequenas.
- 1280×720, `out/thumbnail.jpg` < 2 MB; as 3 variantes para o "Testar e comparar" com o padrão anotado (`youtube.embalagem_variantes`: `padrao_thumb` = `still-life-palavra` | `grade-produtos` | `prova-carimbo`).
- Hipótese (sem dado ainda): A ganha em tema "mistério do objeto"; B em categoria com muitos itens reconhecíveis (doces, salgadinhos).

## Lição da pesquisa de 08/12/2026 (`pesquisa/come-again-palavras-chave-2026-12-08/RELATORIO.md`)
- Com o título dos clones saturado, a thumb tem de mostrar **a categoria estreita em menos de 1 s** (o presente de Natal, a garrafa, o escorregador) e **a palavra** do problema ("naughty list.", "2024?", "too hot."), sem repetir o título. Still life + 1 palavra segue o padrão mais forte dos modelos (Steve "poison." 6,3 mi; ToyAutopsy "burned." 2,1 mi). Grade de produtos rotulados funcionou no outlier "Most Controversial Candy Ever Made!" (1,1 mi, 20,9×). Hipótese até o CTR por par do 003+.

## Hipótese 12/12/2026 (repost dos 001–003, linha apelativa do Rodrigo)
Fonte: `pesquisa/apelativo-2026-12-12/MANUAL.md` §3 + mosaico dos concorrentes de 12/12 (`videos/00X/repost-2026-12-12/refs/mosaico-refs.jpg`) + crivo r1/r2. Sem CTR ainda.
- O nicho que entrega usa **rosto em choque** (criança de época, foto) + produto + 1–3 palavras gigantes ("BANNED", "ILLEGAL NOW"). Para nós: **personagem de anúncio de gibi anos 50** em pânico (ilustração, não foto; criança só assustada, nunca em perigo: desvio declarado da regra "sem rosto de criança", ordem apelativa de 12/12) ou adulto ilustrado.
- 3 padrões por vídeo: `personagem-emocao` (gibi), `grade-produtos` com etiqueta-choque embaixo de cada item ("LEAD", "REAL COIN", "WHISKEY", "STILL SOLD"; molde Controversy Explained 1,1 mi) e `cena`/`split` com **carimbo, círculo, seta ou X vermelho** apontando o detalhe (cama elástica "STILL LEGAL", ponta laranja, lata de tinta).
- Texto 1–3 palavras que **não repete** o título: "REAL URANIUM", "HOUSE PAINT", "196 SICK", "RIOT.", "WE PLAYED WITH THIS?!".
- Linha vermelha que pegou no crivo: objeto que **aponta para a pessoa** (pistola de brinquedo mirando o menino) = reprovado; arma de brinquedo só de lado e marcada "TOY". Coruja robô genérica que lembra marca viva = risco aceito só se o vídeo falar do produto.
- Bases pelo Codex (US$ 0) com `videos/001-80s-toys/repost-2026-12-12/visual-thumb.yaml` (estilo no prompt) e texto no Remotion (`repost-2026-12-12/src/Thumbnail.jsx`).
