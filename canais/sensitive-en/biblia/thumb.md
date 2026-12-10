# Thumb: canal sensitive-en

Base: `pesquisa/psico-sensivel-2026-12-09/RELATORIO.md` §5 (mosaicos `thumbs/mosaico-nicho-venc.jpg` × `mosaico-nicho-flop.jpg`, 16 cada). Layout, fontes e cores: `visual.md` §Thumb (design system). Regras gerais: `conhecimento/thumbnails/README.md`.

## Lição do Rodrigo (09/12/2026, não reabrir)
**As thumbs seguem o padrão das vencedoras do nicho, não invenção.** O 1º trio do piloto (aquarela bonita, Mira serena, texto creme pequeno em Liberation Narrow, poste na chuva, "Was it me?" em itálico) foi reprovado por ele: *"não gostei de nenhuma, fogem muito do padrão das vencedoras que identificamos"*. O trio refeito (`videos/001-notice-everything/embalagem/thumb-{A,B,C}-r3.jpg`) copia a **gramática** do mosaico vencedor (`pesquisa/psico-sensivel-2026-12-09/thumbs/mosaico-nicho-venc.jpg`), nunca a arte:
- fundo **quase preto** (tinta/navy), 1 luz só; nada de cor viva, nada de "bonito/aconchegante";
- **emoção forte e legível a 160 px**: chorando, rosto escondido nos joelhos, sorriso forçado com lágrima (nunca expressão serena/pensativa);
- texto **grande** (3–5 palavras, 2–3 linhas ocupando ~metade da largura) em **Anton** caixa alta, **branco + 1 linha amarela**, contorno escuro e sombra; é o **núcleo do título**;
- antes de propor, coloque as 3 no mosaico vencedor (`mosaico-com-nossas.jpg`) e veja se parecem da mesma família.
- Crivo r3 (09/12): reprovou a thumb que **repetia a frase literal do título** ("I'M FINE." com título "…Hears 'I'm Fine'…"): núcleo do título sim, frase literal não; e a lágrima precisa ler a 320 px (senão "sorriso forçado" vira "sorriso").

## Regras do canal
1. **O texto nunca cobre o rosto da Mira** (Rodrigo, 09/12/2026). O rosto fica numa metade/terço; o texto na outra zona (layouts em `visual.md` §Thumb). Conferir no QA a 320×180.
2. **3–5 palavras** (vencedores: mediana 4,5; ≤ 3 palavras não separa aqui), texto = **núcleo do título sem repetir a frase literal** (13/16 vencedores; crivo r3 do piloto).
3. **Fundo escuro** (9/16 vencedores; floppados usam cores vivas): fundo tinta/navy quase preto; texto **branco `#F6F3EC` com 1 linha amarela `#F4B840`** em Anton (desde 09/12/2026; antes creme/ocre em Liberation Narrow, reprovado pelo Rodrigo por ficar pequeno e apagado no feed).
4. **Emoção legível** na Mira: triste/sobrecarregada vence (4 de 5 personagens ilustrados vencedores estavam tristes).
5. Sem rosto real, sem terapeuta, sem apresentador IA, sem emoji, sem seta vermelha, sem moldura.
6. Base gerada **sem texto** (Codex) e texto composto no código (Pillow/Remotion), sempre.

## 3 padrões (RELATORIO §5, adaptados ao estilo; vocabulário da skill `embalagem`)
| padrão | `padrao_thumb` | composição | evidência |
|---|---|---|---|
| **P1 Mira emocionada + "quem"** | `rosto-emocao` | close da Mira no terço direito (olhos marejados/sobrecarga), metade esquerda lavada escura com 2–4 palavras | venc #1, #9, #14, #15; "cry easily" venceu em 3 canais (Elevate 1.991×) |
| **P2 Silhueta solitária no escuro + consequência curta** | `cena-acao` | Mira encolhida/de costas (≥ 35–50% da altura) num lugar quase preto sob 1 luz (luar, janela), rosto escondido; texto Anton no escuro |  5/16 venc × 0/16 flop (#4, #5, #6, #12, #13) |
| **P3 Fala interior / frase que contradiz** | `objeto-simbolo` | cena escura com a frase dominante no topo (Anton branco); a frase **contradiz ou responde** o título, nunca o repete (ex. testado: título "…Hears 'I'm Fine.'…" + thumb "SHE'S NOT.") | 4/16 venc × 1/16 flop; **Hipótese** (n pequeno) |
O **controle** (até haver placar do canal) = P1. P2 e P3 exploram. Os 3 padrões nunca se repetem no mesmo vídeo.

## Bases de referência (Codex, 09/12/2026)
`refs/thumb-P1.jpg` (P1), `refs/thumb-P2.jpg` (P2), `refs/thumb-P3.jpg` (P3 canto) e `refs/thumb-P3-cima.jpg` (P3 plongée, a do piloto); prévias com texto e a 320 px em `refs/thumb-layouts.jpg` (`../remotion/tools/thumb_texto.py`).
- Nota do crivo r2 do piloto: no P2 a Mira tem de ocupar ≥ 35% da altura (a 12–15% some no feed); no P3 em plongée ela tem de ler como **insônia** (olhos abertos, travesseiro, celular), nunca como corpo deitado.

## Aprendizados
- 09/12/2026 · piloto: trio 1 reprovado pelo Rodrigo (fora do padrão vencedor); trio r3 → crivo da casa aprovou A (`rosto-emocao`, "SENSITIVE PEOPLE HEAR IT") e C (`cena-acao`, "THEY NOTICE FIRST"), reprovou B ("“I'M FINE.”" repetia o título; 2 mulheres parecidas). Bases Codex em `videos/001-notice-everything/thumbs/bases*.json`.
- 10/12/2026 · piloto: Rodrigo pediu uma 3ª thumb no padrão vencedor → **D** (`videos/001-notice-everything/thumbs/D-CONCEITO.md`): silhueta contraluz de verdade (a C é `cena-acao` com a Mira iluminada), figura à esquerda, texto à direita, "YOU REPLAY IT ALL NIGHT" (consequência em 2ª pessoa que **responde** o T2 "…What Happens Next?" sem repetir a frase). Crivo: D1 (mesa, cabeça na mão) aprovada; D2 (em pé na porta) reprovada: corpo inteiro com rosto coberto lê como "cansada chegando", não angústia, e a bolsa/porta não casam com "ALL NIGHT". Gesto de angústia (cabeça na mão) > pose de corpo inteiro.
- 10/12/2026 · piloto, **thumbs v2** (`videos/001-notice-everything/thumbs/v2/`, `CRIVO.md` lá): 3 conceitos aprovados pelo Rodrigo a partir das refs dele (T1 "you can tell" máscara × rosto rachado; T2 "I'M FINE." giz no preto, sombra chorando; T3 "you feel too much" festa de silhuetas × Mira real sobrecarregada). Bases Codex sem texto (US$ 0); faixa/texto/marca em Pillow (`thumbs/v2/compor.py`).
  - Lições do crivo: a testemunha pequena (T1) some a 168 px se não for ≥ ~35% da altura e recortada por uma luz atrás; ondas finas em tom sobre tom (T3) não leem no feed: pedir no prompt "clearly visible pale pink lines… converge from both sides… do not surround her head" (arco desenhado no código pareceu risco/chuva, descartado); faixa branca no topo exige que a cabeça da figura comece abaixo de ~25% da altura (reduzir a base ou pedir no prompt).

## Hipótese 10/12/2026 (refs do Rodrigo): padrão "metáfora + frase ao espectador"
Fonte: 6 thumbs de vídeos com muitas views no nicho mandadas pelo Rodrigo (cópias em `videos/001-notice-everything/thumbs/v2/refs/`: Surreal Mind "you see too much", "final message to empaths", "extreme rare personality"; "Let It Die"; "DREAMS ARE REAL"; "I STOPPED CHASING LOVE."). Sem placar nosso ainda: é **Hipótese** até o "Testar e comparar".
- Fundo escuro e **uma cor forte dominante** (vermelho em 4 de 6).
- Texto de **2–4 palavras no topo**, de borda a borda, contraste máximo: **faixa branca com preto minúsculo serifado** (Surreal Mind; nosso: Cormorant Garamond 700) **ou** caixa-alta amarela/branca (Anton).
- O texto é **uma frase dita ao espectador** ("you see too much", "you can tell").
- **Uma metáfora visual central, nunca literal** (máscara, sombra, olho chorando, multidão).
- Figuras **sem rosto detalhado** (silhueta, forma, traço) em relação **1 × muitos** ou **gigante × pequeno**; quando a Mira aparece, ela é a única "real" (T3).
- **Marca pequena no canto inferior esquerdo** ("feels too / deeply", Cormorant 700 papel, 2 linhas), como o "surreal / mind".
- Convive com as regras 1–6 acima: esta família troca o Anton branco+amarelo pelo par faixa branca/Anton amarelo e aceita fundo vermelho escuro; o resto (escuro, emoção legível, texto fora do rosto, base sem texto) vale igual. **Risco** (crivo): texto a uma palavra de uma ref ("you feel too much" × "you see too much") com a mesma faixa e o mesmo vermelho pode parecer derivado no feed.

(placar `embalagem_variantes.py placar --canal <slug>` e CTR do Studio, com data)
