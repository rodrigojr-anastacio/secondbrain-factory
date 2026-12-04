# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/002-radagast/cenas.json` · canal `lotr-fr` · 34 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.003 · 04/12/2026 18:06 · `tools/lore_check.py prompts`
- Resultado: passa 0 · corrigir 1 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Carcharoth, orcs

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I032 | 6 | corrigir | angband, beren, luthien, thangorodrim | Angband deve ser um grande portão de ferro (a ficha cita 'a mighty gate' e a guarda), não um túnel baixo; o prompt diz 'low dark tunnel mouth'; Lúthien com o traje padrão visível (vestido azul como o céu limpo e manto bordado de flores douradas); o prompt só cita 'dark cloak', que é o disfarce; Silmaril na mão direita de Beren na saída de Angband, ao menos como brilho branco que vaza pela capa (ficha: obrigatório na saída); Guarda de orcs no portão (ficha: 'guardado (Carcharoth, orcs)'); O manto escuro de Lúthien induz ao disfarce de pele de morcego; na ficha, ela o tira no portão e aparece com o traje azul e dourado |

## Cena I032 · corrigir (6/10)

Thangorodrim está bem descrito: três picos negros de escória com fumaça no topo, sob o céu do norte, sem neve nem olho de Sauron. Angband e Lúthien precisam de ajuste: o portão deve ser grande e de ferro, e Lúthien deve aparecer com o traje azul e o manto de flores douradas (o disfarce fica no chão), além de faltar o brilho do Silmaril e a guarda de orcs.

**Falta do obrigatório:**
- Angband deve ser um grande portão de ferro (a ficha cita 'a mighty gate' e a guarda), não um túnel baixo; o prompt diz 'low dark tunnel mouth'
- Lúthien com o traje padrão visível (vestido azul como o céu limpo e manto bordado de flores douradas); o prompt só cita 'dark cloak', que é o disfarce
- Silmaril na mão direita de Beren na saída de Angband, ao menos como brilho branco que vaza pela capa (ficha: obrigatório na saída)
- Guarda de orcs no portão (ficha: 'guardado (Carcharoth, orcs)')

**Induz ao proibido / contradiz o livro:**
- O manto escuro de Lúthien induz ao disfarce de pele de morcego; na ficha, ela o tira no portão e aparece com o traje azul e dourado

**Sem ficha:** Carcharoth (fundo), orcs (fundo)

Prompt original:
```
Romantic 19th-century oil painting, night scene of the First Age seen from far away: a blasted ash-grey plain (Ard-galen) of filth and desolation before the plain black iron gate of Angband, a low dark tunnel mouth cut into the foot of the Iron Mountains, unadorned, no carving, no ornament, dim red firelight spilling from within; above it the three black peaks of Thangorodrim, towering mountains of ash and slag with thick dark smoke pouring from their tops across the northern sky. In the foreground, small in the frame, Beren, a weary mortal man with dark brown hair and a torn ragged hunter's cloak, staggering out from the gate, his right arm held hidden under the cloak, face marked by suffering but not shown in close-up; beside him Lúthien, a slender elf-maiden with very long dark hair in a dark cloak, seen from behind, supporting him. Far behind them at the threshold of the gate, the great wolf Carcharoth is only a dark distant silhouette, larger than a horse, no detail visible. No wound visible, no blood, no close-up of any face, no armor, no text, no letters, no frame, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, night scene of the First Age seen from far away: a blasted ash-grey plain (Ard-galen) of filth and desolation before a great black iron gate of Angband, a towering iron gateway cut into the foot of the Iron Mountains, unadorned, no carving, no ornament, dim red firelight spilling from within, a few small dark orc silhouettes guarding the threshold; above it the three black peaks of Thangorodrim, towering mountains of ash and slag with thick dark smoke pouring from their tops across the northern sky. In the foreground, small in the frame, Beren, a weary mortal man with dark brown hair and a torn ragged hunter's cloak, staggering out from the gate, his right arm held hidden under the cloak with a faint white glimmer of the Silmaril showing through the fabric, face marked by suffering but not shown in close-up; beside him Lúthien, a slender elf-maiden with very long dark hair, seen from behind, supporting him, wearing a blue gown and a mantle embroidered with golden flowers, the dark bat-skin disguise cast off on the ground. Far behind them at the threshold, the great wolf Carcharoth is only a dark distant silhouette, larger than a horse, no detail visible. No wound visible, no blood, no close-up of any face, no armor, no text, no letters, no frame, no film or actor likeness
```
