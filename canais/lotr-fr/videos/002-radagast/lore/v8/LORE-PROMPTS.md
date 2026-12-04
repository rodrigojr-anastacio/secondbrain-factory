# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/002-radagast/cenas.json` · canal `lotr-fr` · 34 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.002 · 04/12/2026 18:06 · `tools/lore_check.py prompts`
- Resultado: passa 0 · corrigir 1 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Carcharoth

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I032 | 7 | corrigir | angband, beren, luthien, thangorodrim | Carcharoth, o grande lobo de Angband, no limiar do portão, visível ao fundo (ficha de angband: portão 'guardado (Carcharoth, orcs)'; ficha de beren: fuga com 'Carcharoth ao fundo'); Limiar vazio com 'no wolf' contradiz o cap. 19: Carcharoth 'stood now in wrath upon the threshold of Angband' e foi onde arrancou a mão de Beren, perto do portão. A cena deve mostrá-lo à distância, sem close. |

## Cena I032 · corrigir (7/10)

Está certo: Thangorodrim com três picos negros e fumaça, o portão de ferro de Angband em planície cinzenta, Beren caído com cabelo castanho escuro e mão oculta, Lúthien de cabelo escuro e manto sombrio, sem close de rosto. Errado: o prompt apaga Carcharoth, que a ficha de Angband lista como guarda do portão e que o texto põe no limiar no momento da fuga; corrigir com ele distante, em silhueta, sem close.

**Falta do obrigatório:**
- Carcharoth, o grande lobo de Angband, no limiar do portão, visível ao fundo (ficha de angband: portão 'guardado (Carcharoth, orcs)'; ficha de beren: fuga com 'Carcharoth ao fundo')

**Induz ao proibido / contradiz o livro:**
- Limiar vazio com 'no wolf' contradiz o cap. 19: Carcharoth 'stood now in wrath upon the threshold of Angband' e foi onde arrancou a mão de Beren, perto do portão. A cena deve mostrá-lo à distância, sem close.

**Sem ficha:** Carcharoth (fundo)

Prompt original:
```
Romantic 19th-century oil painting, night scene of the First Age seen from far away: a blasted ash-grey plain before the colossal black iron gate of Angband, set deep beneath the three towering black peaks of Thangorodrim, mountains of ash and slag with thick dark smoke pouring from their tops and faint red firelight glowing from the gate. In the foreground, small in the frame, Beren, a weary mortal man with dark brown hair in a ragged hunter's cloak, lies fallen and exhausted on the scorched ground, his right hand hidden under his cloak; beside him kneels Lúthien, a slender elf-maiden with very long dark hair in a dark shadowy cloak, seen from behind. The gate threshold is empty: no wolf, no beast and no other creature anywhere in the scene. No wound visible, no blood, no close-up of any face, no armor, no text, no letters, no frame, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, night scene of the First Age seen from far away: a blasted ash-grey plain before the colossal black iron gate of Angband, set deep beneath the three towering black peaks of Thangorodrim, mountains of ash and slag with thick dark smoke pouring from their tops and faint red firelight glowing from the gate. At the gate threshold, far in the distance and small against the firelight, a huge dark shadowy wolf, Carcharoth, stands watch in the doorway. In the foreground, small in the frame, Beren, a weary mortal man with dark brown hair in a ragged hunter's cloak, lies fallen and exhausted on the scorched ground, his right arm hidden under his cloak; beside him kneels Lúthien, a slender elf-maiden with very long dark hair in a dark shadowy cloak, seen from behind. No close-up of any face, no visible wound, no blood, no armor, no text, no letters, no frame, no film or actor likeness
```
