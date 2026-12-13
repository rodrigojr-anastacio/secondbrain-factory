# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-haiku-5-5` (API) · custo US$ 0.011 · 12/12/2026 21:32 · `tools/lore_check.py prompts`
- Resultado: passa 2 · corrigir 7 · bloqueio 1
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Armenelos
- Fichas recomendadas (entidade só de fundo, não bloqueia): Armenelos, Ilha verde com montanha isolada (Númenor), navio/frota númenórean

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I058 | 9 | passa | sauron | — |
| I061 | 6 | corrigir | numenor | ilha vista como estrela de cinco pontas (o prompt mostra uma costa genérica, não a forma da ilha); montanha alta e íngreme isolada no centro (Meneltarma), cume aberto e sem templo; cidade identificada como Armenelos no monte junto à montanha, com tumbas dos reis aos pés da montanha; 'a great harbour city... on a green coast' sem ligar à ilha-estrela pode virar cidade de costa genérica (Atlântida ou porto mediterrâneo); 'a lone tall steep mountain far inland' contradiz o texto: o Meneltarma fica no centro da ilha, não longe no interior de uma costa; a cena deve mostrar a ilha inteira de cima ou de perfil aéreo; 'tall towers' sem indicar a cidade no monte pode levar a templo no topo; o cume deve ficar aberto |
| I062 | 8 | passa | anneau-unique, orodruin, sauron | — |
| I063 | 6 | bloqueio | ar-pharazon, gandalf, numenor, sauron | Armenelos como cidade de pedra no monte junto ao Meneltarma (a cena mostra um salão sem situar a cidade nem a ilha); Ar-Pharazôn em Umbar: pavilhão e trono no alto de um morro com tendas azuis, douradas e brancas em volta (a cena situa o trono em salão fechado, o que não é o texto); Sauron presente de forma fiel (aparência nobre, de longe, sem rosto) como o livro indica, se a cena o incluir; Salão de mármore fechado: o Akallabêth situa o trono de Ar-Pharazôn ao ar livre, num morro em Umbar, com tendas em volta; a cena trocou isso por interior de palácio; Narração diz que ele 'fica furioso' e a cena mostra raiva, mas o texto do Akallabêth mostra Sauron se humilhando sem batalha; a cena precisa deixar claro que não há confronto; Armenelos ainda sem ficha: a cidade é central à cena e precisa ser descrita visualmente como cidade branca/dourada de pedra no monte, sem ser uma cidade real |
| I065 | 7 | corrigir | numenor, sauron | Ilha vista como contorno de estrela de cinco pontas; a cena mostra apenas uma frota, sem a ilha nem o Meneltarma (montanha isolada no centro) e Armenelos com torres de pedra; Frota 'with white sails' sem a cor dourada e negra da bandeira; a ficha de Númenor não proíbe velas brancas, mas a frota final de Ar-Pharazôn tem velas e bandeiras douradas e negras, e o prompt não as cita; Costa escura genérica sem identidade de Númenor (pode ser lido como terra qualquer); Narração diz que Ar-Pharazôn marcha sobre Sauron e que Sauron deve virar vassalo; a cena não mostra Sauron, o que está correto, mas não deve sugerir batalha |
| I067 | 7 | corrigir | ar-pharazon, numenor | Ar-Pharazôn como figura visível: rei de grande porte e majestade, com insígnias de ouro, sentado no trono do pavilhão (a ficha exige o rei, não só o trono); Cor dourada do rei e das insígnias, que marca o epíteto 'o Dourado' |
| I069 | 7 | corrigir | ar-pharazon, numenor, sauron | Pavilhão e trono de Ar-Pharazôn no alto de um morro, com tendas azuis, douradas e brancas em volta como um campo de flores (o prompt diz 'tents of blue, gold and white', mas não fixa o morro nem o pavilhão); Descrição de Númenor como ilha-estrela ao fundo, se a cena quiser situar a terra, ou ao menos evitar cidade real; a cena atual se passa em Umbar e não precisa de Númenor visível; Prompt diz 'the shining host of Númenor in silver mail' e 'golden robes and a golden crown': aceitável, mas 'shining host' e a armadura prateada não estão no texto; mantenha como livre; Prompt diz 'no spiked armour' e 'not a monster', o que está correto; porém 'tall figure of noble and fair bearing' com 'rich dark robes' é livre, sem problema; Narração N063 fala em humilhação, não em combate: o prompt está fiel, mas a cena deve deixar explícito que Sauron chega sozinho e sem exército |
| I070 | 7 | corrigir | ar-pharazon, morgoth, numenor, sauron | Sauron deve aparecer como figura nobre e bela de longe, encapuzado ou de costas, sem rosto (ok no prompt), mas a cena deve deixar claro que ele vem sozinho e sem batalha, desarmado, em submissão; Ar-Pharazôn sentado no trono no alto do morro, pavilhão e tendas azuis, douradas e brancas em volta como campo de flores (ok no prompt, mantido); Narração N064 diz 'à genoux, sans un seul coup d'épée' e 'vaincre Sauron par la peur': o prompt pinta a submissão como vitória por medo, o que sugere uma cena de vitória de Ar-Pharazôn sobre Sauron, não humilhação voluntária; o livro diz que Sauron se humilhou e 'smoothed his tongue', assentindo como quem é constrangido mas gosta no íntimo; Prompt diz 'bows low in submission' sem deixar claro que é a Sauron que se curva; a leitura pode virar a imagem de um vencido acorrentado, o que é proibido; Ambiguidade de Morgoth na narração (Le Seigneur des Ténèbres): a cena não deve mostrá-lo, e o prompt não o mostra, mas a narração nomeia Morgoth como o 'Seigneur des Ténèbres' ao referir-se a Sauron; isso é ok como contexto, mas Morgoth não está na cena e não deve ser listado como entidade visível |
| I071 | 7 | corrigir | ar-pharazon, numenor, sauron | Ar-Pharazôn ausente da cena: a narração é sobre ele levar Sauron; o rei deveria estar visível (grande porte, insígnias douradas), e o desembarque/cena em Umbar com pavilhão e trono no alto de um morro, tendas azuis, douradas e brancas; Descrição da ilha de Númenor ou da frota dourada e negra quando a cena é a viagem para Númenor (a Ficha numenor descreve a frota com bandeiras douradas e negras); Cena no navio a caminho de Númenor, sem Ar-Pharazôn, não mostra a humilhação em Umbar; sugere que Sauron foi levado por vontade própria ao mar sem a rendição, o que é aceitável, mas a cena não mostra o rei; Sauron figurado com 'guards in shining mail' e 'rich dark robes' é aceitável, mas a expressão 'sailing west' sem referência à ilha pode levar a um mar genérico; não há proibido explícito |
| I072 | 7 | corrigir | sauron | Ilha verde com a montanha alta e íngreme no horizonte é o que identifica Númenor, mas o prompt só diz 'green island', o que pode gerar qualquer ilha; a cena deveria indicar a costa de Númenor como terra de Ar-Pharazôn/Westernesse; Sauron em Segunda Era deve aparecer com aparência nobre e bela, o que o prompt já cobre com figura alta e vestes escuras, porém 'rich dark robes' pode ser lido como sombrio; manter a forma bela; A narração diz que Sauron se submeteu fingindo coação, mas o prompt mostra-o no convés de um navio como se partisse ativamente; a cena deveria mostrar a chegada a Númenor, não a viagem, e o livro não descreve navio de Sauron com proa (Akallabêth fala em sua vinda a Númenor, sem barco descrito); Cena do pôr do sol com ele na proa é detalhe não atestado pelo livro; livre, mas não deve cravar navio de guerra; Sem proibição de forma monstruosa, pois o prompt já a veta |

## Cena I058 · passa (9/10)

O prompt está fiel à ficha: Sauron retoma a forma bela ("fair hue") após a queda de Thangorodrim, é mostrado de longe, encapuzado, sem rosto, e não aparece monstruoso nem em batalha. A direção "rumo ao leste" e a noite não são ditas pelo livro, por isso são detalhes livres que não contradizem o texto.

## Cena I061 · corrigir (6/10)

Acerta o auge do reino, a cidade de pedra clara, os grandes navios com velas brancas e a luz dourada do fim de tarde. Erra ao pôr a montanha 'far inland' e sem a forma de estrela da ilha, e não nomeia Armenelos nem a relação com o Meneltarma, que a ficha exige como obrigatório visível.

**Falta do obrigatório:**
- ilha vista como estrela de cinco pontas (o prompt mostra uma costa genérica, não a forma da ilha)
- montanha alta e íngreme isolada no centro (Meneltarma), cume aberto e sem templo
- cidade identificada como Armenelos no monte junto à montanha, com tumbas dos reis aos pés da montanha

**Induz ao proibido / contradiz o livro:**
- 'a great harbour city... on a green coast' sem ligar à ilha-estrela pode virar cidade de costa genérica (Atlântida ou porto mediterrâneo)
- 'a lone tall steep mountain far inland' contradiz o texto: o Meneltarma fica no centro da ilha, não longe no interior de uma costa; a cena deve mostrar a ilha inteira de cima ou de perfil aéreo
- 'tall towers' sem indicar a cidade no monte pode levar a templo no topo; o cume deve ficar aberto

**Sem ficha:** Armenelos (fundo)

Prompt original:
```
Númenor at its height: a great harbour city of pale stone with tall towers on a green coast, many large ships with white sails in the bay, a lone tall steep mountain far inland, golden afternoon light; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Númenor at its height, seen from above as a five-pointed star-shaped island in the Great Sea, its outline a star with five long points; at the centre of the island a single tall, steep, isolated mountain (Meneltarma) with an open unroofed summit and no temple on top; on a hill beside the mountain the fair white-and-pale-stone city of Armenelos with tall towers and terraced streets, its tombs of the kings at the foot of the mountain; a harbour with many large ships with white sails in the bay, a broad green coast; golden afternoon light over the sea; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness, no Atlantis rings, no real city such as Venice or Mont-Saint-Michel
```

## Cena I062 · passa (8/10)

Está certo: o cenário é o interior do Orodruin com fogo e abismo, a mão aparece sem rosto, e o anel é de ouro liso sem pedra, como manda a ficha do Anel. A manga escura não contradiz a ficha, que pede só aparência nobre e bela na Segunda Era, mas uma manga de tecido fino ou nobre encaixaria melhor nessa forma. O prompt não cita Sauron nem o Orodruin pelo nome, mas a narração e a cena os tornam identificáveis.

## Cena I063 · bloqueio (6/10)

Está certo o uso de figura de costas, sem rosto, e a coroa dourada do Dourado, conforme a ficha de Ar-Pharazôn. Está errado situar a cena num salão fechado de mármore: o livro põe o trono num morro em Umbar, com tendas em volta, e a cidade de Armenelos no monte junto ao Meneltarma, em ilha de estrela de cinco pontas.

**Falta do obrigatório:**
- Armenelos como cidade de pedra no monte junto ao Meneltarma (a cena mostra um salão sem situar a cidade nem a ilha)
- Ar-Pharazôn em Umbar: pavilhão e trono no alto de um morro com tendas azuis, douradas e brancas em volta (a cena situa o trono em salão fechado, o que não é o texto)
- Sauron presente de forma fiel (aparência nobre, de longe, sem rosto) como o livro indica, se a cena o incluir

**Induz ao proibido / contradiz o livro:**
- Salão de mármore fechado: o Akallabêth situa o trono de Ar-Pharazôn ao ar livre, num morro em Umbar, com tendas em volta; a cena trocou isso por interior de palácio
- Narração diz que ele 'fica furioso' e a cena mostra raiva, mas o texto do Akallabêth mostra Sauron se humilhando sem batalha; a cena precisa deixar claro que não há confronto
- Armenelos ainda sem ficha: a cidade é central à cena e precisa ser descrita visualmente como cidade branca/dourada de pedra no monte, sem ser uma cidade real

**Sem ficha:** Armenelos

Prompt original:
```
Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from behind or far away, face not visible, seated on a high throne at the end of a vast pale marble hall in Armenelos, seen from the far end of the hall, his posture tense with anger; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from behind and far away, face not visible, seated on a high throne on the crest of a hill at Umbar, a vast camp of tents spread around the hill in blue, gold and white like a field of tall flowers, banners of gold and black, pale sky and distant sea, his posture tense with anger; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I065 · corrigir (7/10)

Certo: a frota de Númenor cruzando o mar, sem close de rosto e sem texto, está em linha com a ficha numenor e com a estética do canal. Errado: falta o contorno insular em estrela de cinco pontas e o Meneltarma, que identificam Númenor, e as velas deveriam ser douradas e negras, como no livro ('golden and black'). Sauron não aparece e assim deve permanecer, pois ele se rendeu sem batalha.

**Falta do obrigatório:**
- Ilha vista como contorno de estrela de cinco pontas; a cena mostra apenas uma frota, sem a ilha nem o Meneltarma (montanha isolada no centro) e Armenelos com torres de pedra

**Induz ao proibido / contradiz o livro:**
- Frota 'with white sails' sem a cor dourada e negra da bandeira; a ficha de Númenor não proíbe velas brancas, mas a frota final de Ar-Pharazôn tem velas e bandeiras douradas e negras, e o prompt não as cita
- Costa escura genérica sem identidade de Númenor (pode ser lido como terra qualquer)
- Narração diz que Ar-Pharazôn marcha sobre Sauron e que Sauron deve virar vassalo; a cena não mostra Sauron, o que está correto, mas não deve sugerir batalha

Prompt original:
```
A vast fleet of tall Númenórean ships with white sails crossing the sea toward a dark coast, hundreds of ships to the horizon; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A vast fleet of tall Númenórean ships with masts like a forest and sails of gold and black, crossing the open sea toward the distant shore of a five-pointed star-shaped island, its central mountain Meneltarma rising steep and isolated above white stone towers of the city Armenelos; hundreds of ships to the horizon; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I067 · corrigir (7/10)

Acerto: o pavilhão e o trono no alto de um morro, com tendas azuis, douradas e brancas em volta como um campo de flores, seguem a ficha de Ar-Pharazôn e o texto do Silmarillion. Falta o obrigatório da ficha: o próprio rei, de porte majestoso e com insígnias de ouro, visível no trono; sem ele a cena mostra um acampamento sem protagonista. A narração cita Umbar, mas o prompt não nomeia o lugar, o que é aceitável.

**Falta do obrigatório:**
- Ar-Pharazôn como figura visível: rei de grande porte e majestade, com insígnias de ouro, sentado no trono do pavilhão (a ficha exige o rei, não só o trono)
- Cor dourada do rei e das insígnias, que marca o epíteto 'o Dourado'

Prompt original:
```
On a hill in an empty land near a great haven, the shining host of Númenor with banners; at the top a pavilion and a throne, the tents of the host ranged all around in blue, gold and white like a field of tall flowers, seen from far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
On a bare hill in an empty land beside a distant haven, seen from far away, Ar-Pharazôn the Golden, a tall and majestic human king, seated upon a throne in a pavilion at the summit, small against the sky, golden regalia catching the light; the tents of his host ranged all around the hill in blue, gold and white like a field of tall flowers; a fleet of ships with golden and black banners in the harbour below; soft late light over the plain; no close-up of any face, figures small and distant; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I069 · corrigir (7/10)

O prompt acerta ao mostrar Sauron sozinho, de longe, encapuzado e sem rosto, e Ar-Pharazôn de costas em trono sobre um morro com tendas azuis, douradas e brancas, como manda a ficha. Falta fixar a geografia do morro e das tendas (o texto fala de um morro em Umbar, não de uma cidade) e não há nada de Númenor visível, o que é aceitável para esta cena. Nenhum elemento de filme aparece, e a cena não induz batalha.

**Falta do obrigatório:**
- Pavilhão e trono de Ar-Pharazôn no alto de um morro, com tendas azuis, douradas e brancas em volta como um campo de flores (o prompt diz 'tents of blue, gold and white', mas não fixa o morro nem o pavilhão)
- Descrição de Númenor como ilha-estrela ao fundo, se a cena quiser situar a terra, ou ao menos evitar cidade real; a cena atual se passa em Umbar e não precisa de Númenor visível

**Induz ao proibido / contradiz o livro:**
- Prompt diz 'the shining host of Númenor in silver mail' e 'golden robes and a golden crown': aceitável, mas 'shining host' e a armadura prateada não estão no texto; mantenha como livre
- Prompt diz 'no spiked armour' e 'not a monster', o que está correto; porém 'tall figure of noble and fair bearing' com 'rich dark robes' é livre, sem problema
- Narração N063 fala em humilhação, não em combate: o prompt está fiel, mas a cena deve deixar explícito que Sauron chega sozinho e sem exército

Prompt original:
```
Sauron in the Second Age, a tall figure of noble and fair bearing in rich dark robes with the hood up, no face visible, seen small and far away (not a monster, no spiked armour), approaching alone on foot a hill where Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from behind or far away, face not visible sits on a throne before his pavilion, the shining host of Númenor in silver mail and tents of blue, gold and white all around, the lone figure tiny; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Sauron in the Second Age, a tall figure of noble and fair bearing in rich dark robes with the hood up, no face visible, seen small and far away on a grassy slope, not a monster and wearing no spiked armour, approaching alone on foot, unarmed, with no host behind him; on a hill in the midst of the land, Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from behind or far away with face not visible, sits on a throne before his pavilion; the tents of his host are ranged all around the hill, blue, golden and white, like a field of tall flowers, with ranks of men in silver mail in the distance; the lone figure is tiny against the slope; no close-up of any face; romantic 19th-century oil painting, dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I070 · corrigir (7/10)

Acerto: Ar-Pharazôn no morro com pavilhão e tendas azuis, douradas e brancas, e Sauron de longe, sem rosto e sem batalha, seguem a ficha Akallabêth. Erro: a narração pinta a cena como vitória pela força/medo e o prompt diz 'bows low in submission' sem explicitar que é Sauron que se humilha voluntariamente, o que pode sugerir derrota forçada, proibida pela ficha de Sauron (ele 'assentiu'). Corrija a leitura para submissão voluntária e fiel ao texto.

**Falta do obrigatório:**
- Sauron deve aparecer como figura nobre e bela de longe, encapuzado ou de costas, sem rosto (ok no prompt), mas a cena deve deixar claro que ele vem sozinho e sem batalha, desarmado, em submissão
- Ar-Pharazôn sentado no trono no alto do morro, pavilhão e tendas azuis, douradas e brancas em volta como campo de flores (ok no prompt, mantido)

**Induz ao proibido / contradiz o livro:**
- Narração N064 diz 'à genoux, sans un seul coup d'épée' e 'vaincre Sauron par la peur': o prompt pinta a submissão como vitória por medo, o que sugere uma cena de vitória de Ar-Pharazôn sobre Sauron, não humilhação voluntária; o livro diz que Sauron se humilhou e 'smoothed his tongue', assentindo como quem é constrangido mas gosta no íntimo
- Prompt diz 'bows low in submission' sem deixar claro que é a Sauron que se curva; a leitura pode virar a imagem de um vencido acorrentado, o que é proibido
- Ambiguidade de Morgoth na narração (Le Seigneur des Ténèbres): a cena não deve mostrá-lo, e o prompt não o mostra, mas a narração nomeia Morgoth como o 'Seigneur des Ténèbres' ao referir-se a Sauron; isso é ok como contexto, mas Morgoth não está na cena e não deve ser listado como entidade visível

Prompt original:
```
Seen from far behind the host of Númenor, Sauron in the Second Age, a tall figure of noble and fair bearing in rich dark robes with the hood up, no face visible, seen small and far away (not a monster, no spiked armour), bows low in submission before Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from behind or far away, face not visible seated on a throne before his pavilion at the top of a hill, tents of blue, gold and white around like a field of flowers; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Seen from far behind the host of Númenor, Sauron in the Second Age, a tall figure of noble and fair bearing in rich dark robes with the hood up, no face visible, seen small and far away, alone and unarmed, not a monster, no spiked armour, no horns, approaching on foot to humble himself before Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from behind or far away, face not visible, seated on a throne before his pavilion at the top of a hill, tents of blue, gold and white spread around the hill like a field of tall flowers; the Númenórean host in the distance, no battle, no chains, no duel; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I071 · corrigir (7/10)

Acerta ao mostrar Sauron de longe, encapuzado e sem rosto, na Segunda Era, como manda a ficha, e evita monstro ou armadura de filme. Falta o protagonista da frase, Ar-Pharazôn, que a ficha exige visível (dourado, grande porte), e a cena não situa Númenor nem Umbar, citados na narração.

**Falta do obrigatório:**
- Ar-Pharazôn ausente da cena: a narração é sobre ele levar Sauron; o rei deveria estar visível (grande porte, insígnias douradas), e o desembarque/cena em Umbar com pavilhão e trono no alto de um morro, tendas azuis, douradas e brancas
- Descrição da ilha de Númenor ou da frota dourada e negra quando a cena é a viagem para Númenor (a Ficha numenor descreve a frota com bandeiras douradas e negras)

**Induz ao proibido / contradiz o livro:**
- Cena no navio a caminho de Númenor, sem Ar-Pharazôn, não mostra a humilhação em Umbar; sugere que Sauron foi levado por vontade própria ao mar sem a rendição, o que é aceitável, mas a cena não mostra o rei
- Sauron figurado com 'guards in shining mail' e 'rich dark robes' é aceitável, mas a expressão 'sailing west' sem referência à ilha pode levar a um mar genérico; não há proibido explícito

**Sem ficha:** navio/frota númenórean (fundo)

Prompt original:
```
Sauron in the Second Age, a tall figure of noble and fair bearing in rich dark robes with the hood up, no face visible, seen small and far away (not a monster, no spiked armour), standing on the deck of a great Númenórean ship among guards in shining mail, sailing west across the sea; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness. Foreground: Ar-Pharazôn the Golden, a tall human king of great stature and majesty in rich robes with gold insignia and a golden crown, standing on the deck of a great Númenórean ship with golden and black banners, flanked by guards in shining mail. Behind him, a figure of Sauron, tall and noble in dark robes with the hood up, no face visible, seen small and far away, not a monster and without spiked armour, walking as one constrained. Ship sailing across a grey-green sea toward the west, the island of Númenor visible on the horizon as a star-shaped outline, with a tall isolated mountain at its centre, under a cloud shaped like an eagle. No close-up of any face.
```

## Cena I072 · corrigir (7/10)

Está certo: Sauron na Segunda Era como figura nobre, encapuzada, de costas, sem rosto e sem monstro, conforme a ficha. Falta situar a cena em Númenor: a ilha verde com montanha isolada precisa ser a terra de Númenor e a figura deve ser recebida por Ar-Pharazôn, sem navio de guerra nem combate.

**Falta do obrigatório:**
- Ilha verde com a montanha alta e íngreme no horizonte é o que identifica Númenor, mas o prompt só diz 'green island', o que pode gerar qualquer ilha; a cena deveria indicar a costa de Númenor como terra de Ar-Pharazôn/Westernesse
- Sauron em Segunda Era deve aparecer com aparência nobre e bela, o que o prompt já cobre com figura alta e vestes escuras, porém 'rich dark robes' pode ser lido como sombrio; manter a forma bela

**Induz ao proibido / contradiz o livro:**
- A narração diz que Sauron se submeteu fingindo coação, mas o prompt mostra-o no convés de um navio como se partisse ativamente; a cena deveria mostrar a chegada a Númenor, não a viagem, e o livro não descreve navio de Sauron com proa (Akallabêth fala em sua vinda a Númenor, sem barco descrito)
- Cena do pôr do sol com ele na proa é detalhe não atestado pelo livro; livre, mas não deve cravar navio de guerra
- Sem proibição de forma monstruosa, pois o prompt já a veta

**Sem ficha:** Ilha verde com montanha isolada (Númenor) (fundo)

Prompt original:
```
Sauron in the Second Age, a tall figure of noble and fair bearing in rich dark robes with the hood up, no face visible, seen small and far away (not a monster, no spiked armour), standing at the prow of a great ship at sunset, seen from behind, looking toward a green island with a lone tall steep mountain on the horizon; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Sauron in the Second Age, a tall figure of noble and fair bearing in dark flowing robes with the hood raised, no face visible, seen small and far away and not monstrous, not armoured, standing on a stone quay of a white-walled harbour city of Númenor at dusk, seen from behind, looking across calm water toward the green coast of Númenor with a lone tall steep mountain rising on the horizon; a few distant towers and a royal fleet at anchor, soft golden light of sunset; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
