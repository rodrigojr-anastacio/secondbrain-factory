# Roteiro: Come Again? · Pulled From Shelves

Fontes: `pesquisa/novo-canal-2026-11-28-produtos-vs-golpes/RELATORIO.md` §8 (esqueleto) e §12 (hook, decisão do Rodrigo de 28/11/2026); gabarito de texto: `amostra-2min/SCRIPT.md` (itens 1–2 do tema "80s Toys", 320 palavras, 2:06).

## Tamanho e ritmo
- **15–18 min, ~2.400–2.800 palavras, 8–9 itens** (~1,7 min/item, ~270–300 palavras). Verity fala **~158 ppm** (medido na amostra; recalibrar no 1º vídeo).
- Frases curtas, fala americana casual. Números escritos por extenso no texto que vai à voz ("six thousand, one hundred"); na tela, o numeral.
- Um fato com **nome, lugar e ano** por item, no mínimo. Todo número tem fonte em `SOURCES.md`.

## Esqueleto
1. **0:00 Hook (≈10 s), padrão dos modelos (Steve Talks Food / ToyAutopsy):** 2–3 extremos concretos numa frase → título falado → "But first…" → item 1. **Sem intro, sem "welcome", sem nome do canal.**
   - Gabarito B2: *"From a lawn game that rained metal tips, to plastic balls that could shatter at eye level… these are the most dangerous eighties toys ever sold. But first…"*
   - Fórmula: *"From [extremo A concreto], to [extremo B concreto]… these are the most dangerous [X] ever sold. But first…"*. Os extremos são **objetos e mecanismos** (o que machucava), não números de mortos.
   - A nostalgia ("you probably had this one…") **não** vai no hook; só como abertura de item, se couber.
2. **Cada item (~1,7 min):**
   1. **Abertura:** "Number N. [Nome]." + objeto familiar em 1–2 frases (nostalgia: "if you had one, you remember the smell"; "every playground sounded like a typewriter").
   2. **Mecanismo** em 1 frase ("You lobbed them high, and they came down tip first. That wasn't a flaw. That was the game.").
   3. **Caso** com nome do lugar, ano e número (ER visits, recalls, apreensões). Vítima sem nome de criança e sem detalhe de ferimento; idade e cidade bastam.
   4. **O que mudou** (o eixo do canal): lei/recall/norma/aviso, **com data** e o órgão (FDA, CPSC, Congresso). É o fecho de todo item.
   5. **1 comentário seco/espirituoso** escrito ("Turns out a warning label can't argue with gravity.").
   6. **Ponte** para o próximo: *"But while [X]…, this next one…"* (gabarito: "But while lawn darts at least looked dangerous, this next one came in a box that said shatterproof.").
3. **Ordem dos itens:** abre com um **chocante e curioso** (não o mais grave), sobe até o **mais grave no penúltimo** e **fecha com um item "consertado"** (final de resolução).
4. **Fecho (≈30–40 s):** 1 lição transversal ("almost every fix came after the damage") + CTA para o vídeo anterior do canal (ou "Next up…", como o N1 da B2, enquanto não houver anterior). Sem "like and subscribe" longo.

## Blocos (para voz e storyboard)
- `H1` hook; por item `<Letra><n>` (L1…L6 = lawn darts, C1…C4 = clackers na B2); `P<n>` ponte; `N1`/`F1` fecho. Marque `IDEIA` nos blocos que abrem ideia nova (o storyboard troca de componente ali).
- Cada bloco ≤ ~45 palavras (1 respiro da voz).

## Fidelidade
- Material ilustrativo moderno (CPSC 2018/2022) para fato antigo: a narração não diz que é a cena da época; o **ano no crédito** resolve (QA da B2).
- Teste de laboratório genérico ≠ teste do brinquedo: nunca dizer "this is the clacker test" sobre um pêndulo quebrando vidro (licencas.md da amostra).
- Item fora da década do título só com motivo dito ("Here's why it's on an eighties list…", B2 C4).

## Crivos (regras da fábrica)
`ANGULO.md` (manada transcrita com `tools/manada.py`) → embalagem com crivo → roteiro → `tools/similaridade_roteiro.py` (< 30) e `skills/roteiro/CRIVO-ANGULO.md` antes da voz. O ângulo próprio é o **"o que mudou depois"** + provas na tela.
