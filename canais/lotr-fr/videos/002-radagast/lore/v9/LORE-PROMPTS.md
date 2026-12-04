# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/002-radagast/cenas.json` · canal `lotr-fr` · 34 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.001 · 04/12/2026 18:06 · `tools/lore_check.py prompts`
- Resultado: passa 0 · corrigir 1 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Ard-galen, Carcharoth

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I032 | 7 | corrigir | angband, beren, luthien, thangorodrim | Ferimento de Beren sugerido sem sangue: o prompt diz 'right hand hidden under his cloak', o que está ok, mas não indica a manga rasgada nem o braço sob a capa de forma visível; Silmaril na mão direita ou luz branca-cintilante como elemento da cena de saída de Angband, se a cena é a fuga; o prompt atual mostra Beren caído sem a joia; Planície de Ard-galen descrita como devastada e cinza-cinza, com filth e desolação, como o livro diz; o prompt diz 'blasted ash-grey plain', o que é aceitável; 'Colossal black iron gate' com 'threshold' e 'great wolf' como silhueta grande: a ficha de Angband proíbe portão ornamentado; o 'black iron' é aceitável, mas 'colossal' sugere monumento; descrever como portão de ferro escuro, sem ornamento, dentes ou runas, é mais fiel; Cena noturna com Beren caído e Lúthien ajoelhada é coerente com o texto, mas o livro coloca os dois saindo de Angband em fuga, não em repouso na planície; a imagem deve deixar claro que é a fuga, com Carcharoth no limiar; Lúthien 'in a dark shadowy cloak' e 'seen from behind': cabelo escuro está certo; a ficha pede o azul e as flores douradas do traje padrão, mas o disfarce de Angband (pele de morcego) é válido; porém o prompt não deixa claro qual dos dois, e a ficha diz que as roupas de morcego são tiradas no portão, então a versão escura é plausível apenas se for a cena do disfarce; Beren 'weary mortal man with dark brown hair in a ragged hunter's cloak': cabelo castanho escuro é inferência da casa de Bëor, aceitável, mas o prompt não cita 'graven' face nem sofrimento marcado no rosto, o que a ficha pede como obrigatório |

## Cena I032 · corrigir (7/10)

O prompt acerta a identidade das quatro entidades (Angband pelo portão sob Thangorodrim, Beren mortal cansado com a mão escondida, Lúthien de cabelo escuro, Thangorodrim com fumaça no topo) e respeita as negativas de sangue e de rosto em close. Falha em tornar visível a fuga: a ficha de Beren e de Angband descreve o momento de saída pelo Portão, com Carcharoth no limiar, e o prompt o reduz a um quadro estático; também sugere um portão 'colossal' que pode ser lido como monumento ornamentado.

**Falta do obrigatório:**
- Ferimento de Beren sugerido sem sangue: o prompt diz 'right hand hidden under his cloak', o que está ok, mas não indica a manga rasgada nem o braço sob a capa de forma visível
- Silmaril na mão direita ou luz branca-cintilante como elemento da cena de saída de Angband, se a cena é a fuga; o prompt atual mostra Beren caído sem a joia
- Planície de Ard-galen descrita como devastada e cinza-cinza, com filth e desolação, como o livro diz; o prompt diz 'blasted ash-grey plain', o que é aceitável

**Induz ao proibido / contradiz o livro:**
- 'Colossal black iron gate' com 'threshold' e 'great wolf' como silhueta grande: a ficha de Angband proíbe portão ornamentado; o 'black iron' é aceitável, mas 'colossal' sugere monumento; descrever como portão de ferro escuro, sem ornamento, dentes ou runas, é mais fiel
- Cena noturna com Beren caído e Lúthien ajoelhada é coerente com o texto, mas o livro coloca os dois saindo de Angband em fuga, não em repouso na planície; a imagem deve deixar claro que é a fuga, com Carcharoth no limiar
- Lúthien 'in a dark shadowy cloak' e 'seen from behind': cabelo escuro está certo; a ficha pede o azul e as flores douradas do traje padrão, mas o disfarce de Angband (pele de morcego) é válido; porém o prompt não deixa claro qual dos dois, e a ficha diz que as roupas de morcego são tiradas no portão, então a versão escura é plausível apenas se for a cena do disfarce
- Beren 'weary mortal man with dark brown hair in a ragged hunter's cloak': cabelo castanho escuro é inferência da casa de Bëor, aceitável, mas o prompt não cita 'graven' face nem sofrimento marcado no rosto, o que a ficha pede como obrigatório

**Sem ficha:** Carcharoth (fundo), Ard-galen (fundo)

Prompt original:
```
Romantic 19th-century oil painting, night scene of the First Age seen from far away: a blasted ash-grey plain before the colossal black iron gate of Angband, set deep beneath the three towering black peaks of Thangorodrim, mountains of ash and slag with thick dark smoke pouring from their tops and faint red firelight glowing from the gate. In the foreground, small in the frame, Beren, a weary mortal man with dark brown hair in a ragged hunter's cloak, lies fallen and exhausted on the scorched ground, his right hand hidden under his cloak; beside him kneels Lúthien, a slender elf-maiden with very long dark hair in a dark shadowy cloak, seen from behind. Far in the background, upon the threshold of the gate, the great wolf Carcharoth is only a dark distant silhouette, much larger than a horse, no detail visible. No wound visible, no blood, no close-up of any face, no armor, no text, no letters, no frame, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, night scene of the First Age seen from far away: a blasted ash-grey plain (Ard-galen) of filth and desolation before the plain black iron gate of Angband, a low dark tunnel mouth cut into the foot of the Iron Mountains, unadorned, no carving, no ornament, dim red firelight spilling from within; above it the three black peaks of Thangorodrim, towering mountains of ash and slag with thick dark smoke pouring from their tops across the northern sky. In the foreground, small in the frame, Beren, a weary mortal man with dark brown hair and a torn ragged hunter's cloak, staggering out from the gate, his right arm held hidden under the cloak, face marked by suffering but not shown in close-up; beside him Lúthien, a slender elf-maiden with very long dark hair in a dark cloak, seen from behind, supporting him. Far behind them at the threshold of the gate, the great wolf Carcharoth is only a dark distant silhouette, larger than a horse, no detail visible. No wound visible, no blood, no close-up of any face, no armor, no text, no letters, no frame, no film or actor likeness
```
