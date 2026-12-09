# Thumb: canal sensitive-en

Base: `pesquisa/psico-sensivel-2026-12-09/RELATORIO.md` §5 (mosaicos `thumbs/mosaico-nicho-venc.jpg` × `mosaico-nicho-flop.jpg`, 16 cada). Layout, fontes e cores: `visual.md` §Thumb (design system). Regras gerais: `conhecimento/thumbnails/README.md`.

## Regras do canal
1. **O texto nunca cobre o rosto da Mira** (Rodrigo, 09/12/2026). O rosto fica numa metade/terço; o texto na outra zona (layouts em `visual.md` §Thumb). Conferir no QA a 320×180.
2. **2–4 palavras** (vencedores: mediana 4,5; ≤ 3 palavras não separa aqui), texto = **núcleo do título sem repetir a frase** (13/16 vencedores).
3. **Fundo escuro** (9/16 vencedores; floppados usam cores vivas): fundo ardósia/tinta da paleta; texto creme `#EDE6D8` com 1 palavra em ocre `#C9962E`.
4. **Emoção legível** na Mira: triste/sobrecarregada vence (4 de 5 personagens ilustrados vencedores estavam tristes).
5. Sem rosto real, sem terapeuta, sem apresentador IA, sem emoji, sem seta vermelha, sem moldura.
6. Base gerada **sem texto** (Codex) e texto composto no código (Pillow/Remotion), sempre.

## 3 padrões (RELATORIO §5, adaptados ao estilo; vocabulário da skill `embalagem`)
| padrão | `padrao_thumb` | composição | evidência |
|---|---|---|---|
| **P1 Mira emocionada + "quem"** | `rosto-emocao` | close da Mira no terço direito (olhos marejados/sobrecarga), metade esquerda lavada escura com 2–4 palavras | venc #1, #9, #14, #15; "cry easily" venceu em 3 canais (Elevate 1.991×) |
| **P2 Silhueta solitária no escuro + consequência curta** | `cena-acao` | Mira de costas (≥ 35% da altura) sob 1 luz (poste, janela), cardigã = única cor quente; texto no escuro | 5/16 venc × 0/16 flop (#4, #5, #6, #12, #13) |
| **P3 Fala interior entre aspas + espaço vazio** | `objeto-simbolo` | quarto/parede quase vazio ou plongée da cama, Mira pequena num canto ou embaixo; frase em 1ª pessoa entre aspas em itálico | 4/16 venc × 1/16 flop; **Hipótese** (n pequeno) |
O **controle** (até haver placar do canal) = P1. P2 e P3 exploram. Os 3 padrões nunca se repetem no mesmo vídeo.

## Bases de referência (Codex, 09/12/2026)
`refs/thumb-P1.jpg` (P1), `refs/thumb-P2.jpg` (P2), `refs/thumb-P3.jpg` (P3 canto) e `refs/thumb-P3-cima.jpg` (P3 plongée, a do piloto); prévias com texto e a 320 px em `refs/thumb-layouts.jpg` (`../remotion/tools/thumb_texto.py`).
- Nota do crivo r2 do piloto: no P2 a Mira tem de ocupar ≥ 35% da altura (a 12–15% some no feed); no P3 em plongée ela tem de ler como **insônia** (olhos abertos, travesseiro, celular), nunca como corpo deitado.

## Aprendizados
(placar `embalagem_variantes.py placar --canal <slug>` e CTR do Studio, com data)
