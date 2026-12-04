# Amostras Radagast v2 · portão de lore (04/12/2026)

Validação do portão de lore (`tools/lore_check.py`, fichas em `canais/lotr-fr/biblia/canon/`) nas 5 amostras aprovadas em estilo. **Antes × depois: [`comparativo.jpg`](comparativo.jpg).** Finais: `img/1.jpg`…`img/5.jpg` (< 610 KB). Custo: juiz pela API (Opus 5.5, chave qa) **US$ 1,81** em 7 chamadas de lote; Codex US$ 0.

| Passo | Arquivo | Resultado |
|---|---|---|
| Eval dos prompts v1 | `LORE-PROMPTS-r1.md` | 0 passa · 3 corrigir · 2 bloqueio (fichas faltando: Narya, Valinor, Ered Luin → criadas) |
| Eval dos prompts corrigidos | `LORE-PROMPTS-r2.md` → `cenas-r2.json` | 2 passa · 2 corrigir (nota 8, ajustes finos aplicados) · 1 "bloqueio" falso (Montanhas Sombrias só no horizonte → a ferramenta passou a separar entidade de fundo, que não bloqueia) |
| Eval das imagens v1 (controle) | `eval-v1/LORE-IMAGENS.md` | 1 passa · 4 refaz (Radagast maltrapilho, 5 Istari juntos, Orthanc sem pilares, Yavanna sem verde) |
| Geração v2 (Codex) | `img/` | 5/5 (2 bloqueios de moderação do Codex na cena 4, passaram na 2ª tentativa) |
| Eval das imagens v2 | `LORE-IMAGENS.md` (+ histórico em `.json`) | 5/5 passa. Orthanc refeita 2×: `4-r1.jpg` (bloco quadrado com pontas), `4-r2.jpg` (terraço largo), `4.jpg` final (4 pilares fundidos abrindo em chifres) |

O que o portão pegou que não estava nas NOTAS v1: os 5 Istari chegando juntos (o texto diz chegadas separadas, Saruman primeiro e sozinho, Gandalf por último); "bando" de águias (Gwaihir veio só); luz acesa na casa "vazia" de Rhosgobel; navio branco (é o da última partida; os de Mithlond são cinzentos); Yavanna sem verde; Duas Árvores luminosas fora de época.
Lição do juiz de imagem: na 1ª versão ele passou a Orthanc com "leitura discutível"; agora item parcial = ✗ e o traço que define a entidade principal reprova.
