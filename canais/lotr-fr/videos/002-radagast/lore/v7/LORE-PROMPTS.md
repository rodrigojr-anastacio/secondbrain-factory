# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/002-radagast/cenas.json` · canal `lotr-fr` · 34 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.009 · 04/12/2026 18:05 · `tools/lore_check.py prompts`
- Resultado: passa 3 · corrigir 1 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Carcharoth

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I003 | 9 | passa | radagast | — |
| I029 | 9 | passa | fingon, gwaihir, maedhros, manwe, thangorodrim, thorondor | — |
| I032 | 6 | corrigir | angband, beren, luthien, thangorodrim | Beren como homem mortal de aspecto cansado e marcado pelo sofrimento, sem orelhas élficas (a ficha pede isso e o prompt já descreve orelhas humanas); Lúthien com o cabelo escuro 'as the shadows of twilight' e manto escuro, sem o vestido azul e as flores douradas do traje padrão, o que é aceitável só porque a cena é o disfarce ou a fuga sob o manto de sombra; o prompt deve dizer isso; Carcharoth visível como forma distante de lobo no limiar do portão (a ficha pede o 'threshold of Angband' com ele ao fundo); O prompt se contradiz: descreve uma forma enorme de lobo no portão e termina com 'No wolf or beast in the scene'; a negativa precisa sair, senão o gerador fica sem saber o que pintar; A fumaça e a cor do céu estão dentro do livre, mas a iluminação vermelha da soleira deve ficar baixa para não sugerir lava em erupção (proibida como cenário padrão) |
| I037 | 8 | passa | isengard, orthanc, saroumane | — |

## Cena I003 · passa (9/10)

O prompt descreve o obrigatório da ficha: Radagast como homem velho, de costas e encapuzado, em vestes castanho-terra, com aves, ervas e a borda de uma floresta antiga, sem close de rosto e sem elementos do filme. O único ponto a observar é o coelho, que aqui é só um animal da mata e não um trenó puxado por lapins, como proíbe a ficha. A cena não contradiz o livro e não cita Mirkwood, então não exige ficha extra.

## Cena I029 · passa (9/10)

Cena fiel às fichas: Fingon sozinho, de costas, com arco, flecha e harpa; Maedhros preso pelo pulso direito numa faixa de aço na face do precipício; Thorondor com envergadura de cerca de 30 braças, plumagem natural e sem sela; Thangorodrim com três picos de cinza e escória e fumaça escura. Gwaihir foi detectado pelo nome, mas não aparece na cena (a águia é Thorondor), por isso ficou fora das entidades; Manwë é só invocado, o que é correto.

## Cena I032 · corrigir (6/10)

Os três picos de cinza e escória com fumaça escura sobre o céu do norte, a planície devastada de Ard-galen e o portão num túnel sob as montanhas estão fiéis às fichas de Thangorodrim e Angband. O erro está na negativa final 'No wolf or beast in the scene', que anula a forma de lobo distante descrita antes; Carcharoth deve permanecer como silhueta distante, sem rosto nem detalhe de criatura, e a figura de Lúthien precisa de referência explícita ao manto de sombra.

**Falta do obrigatório:**
- Beren como homem mortal de aspecto cansado e marcado pelo sofrimento, sem orelhas élficas (a ficha pede isso e o prompt já descreve orelhas humanas)
- Lúthien com o cabelo escuro 'as the shadows of twilight' e manto escuro, sem o vestido azul e as flores douradas do traje padrão, o que é aceitável só porque a cena é o disfarce ou a fuga sob o manto de sombra; o prompt deve dizer isso
- Carcharoth visível como forma distante de lobo no limiar do portão (a ficha pede o 'threshold of Angband' com ele ao fundo)

**Induz ao proibido / contradiz o livro:**
- O prompt se contradiz: descreve uma forma enorme de lobo no portão e termina com 'No wolf or beast in the scene'; a negativa precisa sair, senão o gerador fica sem saber o que pintar
- A fumaça e a cor do céu estão dentro do livre, mas a iluminação vermelha da soleira deve ficar baixa para não sugerir lava em erupção (proibida como cenário padrão)

**Sem ficha:** Carcharoth (fundo)

Prompt original:
```
Romantic 19th-century oil painting, night scene seen from far away: a vast desolate plain of scorched ash-grey earth and filth (Ard-galen) stretches before the colossal black iron gate set in a tunnel mouth at the foot of the Iron Mountains; three towering black peaks of piled ash and slag (Thangorodrim) rise above the gate, jagged and sheer, with a steep cliff face on their flank, thick dark foul smoke pouring from their summits against a darkened northern sky, faint red firelight glowing from the gate threshold. In the foreground a weary adult mortal man with dark brown hair, plain ragged hunter's clothes and a torn sleeve, lies fallen on the scorched ground, his right arm folded under his dark cloak with the hand out of frame, exhaustion in his posture, rounded human ears, no blood; beside him kneels a slender elf-maiden with long dark hair as dark as twilight shadows, wrapped in a heavy dark cloak, seen from behind or in distant profile, no jewel held in her hands. Far in the gloom at the gate threshold, a huge dark wolf-shaped shape, small and distant, half-hidden in smoke. No close-up of any face, faces generic, no armor, no weapons, no horns, no demon wings, no text, no letters, no frame, no blood, no film or actor likeness. No wolf or beast in the scene.
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, night scene seen from far away: a vast desolate plain of scorched ash-grey earth and filth (Ard-galen) stretches before a colossal black iron gate set in a tunnel mouth at the foot of the Iron Mountains, the gate of Angband; three towering black peaks of piled ash and slag (Thangorodrim) rise above the gate, jagged and sheer, with a steep cliff face on their flank, thick dark foul smoke pouring from their summits against a darkened northern sky, no snow, no lava flow, faint dim red firelight glowing low from the gate threshold. In the foreground a weary adult mortal man, Beren, with dark brown hair, plain ragged hunter's clothes and a torn sleeve, lies fallen on the scorched ground, his right arm folded under his dark cloak with the hand out of frame, exhaustion in his posture, rounded human ears, no blood. Beside him kneels a slender elf-maiden, Lúthien, with long dark hair as dark as twilight shadows, wrapped in a heavy dark cloak like a shadow, seen from behind or in distant profile, her face not visible, no jewel held in her hands. Far in the gloom at the gate threshold, a huge dark wolf-shaped shape, small and distant, half-hidden in smoke, a silhouette only, no detail of face or fangs. No close-up of any face, faces generic, no armor, no weapons, no horns, no demon wings, no text, no letters, no frame, no blood, no film or actor likeness.
```

## Cena I037 · passa (8/10)

A cena acerta o essencial da ficha de Isengard (tigela sem verde, colunas de marmore, cobre e ferro com correntes, poços com vapor iluminados de vermelho e verde, muralha de rocha com um único arco no sul) e de Orthanc (quatro pilares fundidos, quatro chifres, plataforma estreita, porta alta no leste com 27 degraus, janelas como olhos). Saruman está corretamente em 3018, com o manto de muitas cores que muda de tom, anel e cajado simples, sem rosto de close. A multidão de homens rudes e o púlpito de pedra não estão no livro, mas a ficha deixa esse tipo de figurante como livre e não contradizem o texto; o prompt já evita rosto e o figurino de filme.
