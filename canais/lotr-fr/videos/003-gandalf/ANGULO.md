# Ângulo lotr-fr/003-gandalf · 12/12/2026

Manada levantada com `tools/manada.py` (WARP, US$ 0): busca fr+en ("Pourquoi Gandalf utilise si peu sa magie", "Gandalf pouvoir", "Gandalf Istari", "why doesn't Gandalf use more magic", "how powerful is Gandalf", "Istari rules Valar forbidden", "Gandalf vs Sauron"), 60 vídeos ≥ 5 min. Transcritos os 6 de lore mais próximos da pergunta (`ref/manada-*.txt`, fora do git), lidos inteiros por um subagente analista + conferência nossa por grep.

## A manada (vídeos transcritos)
| id | canal | views | idioma | hook (1 linha) | fio condutor |
|---|---|---|---|---|---|
| kSlpedkCsWU | The Broken Sword | 1,66 mi | en | "por que ele não explode os orcs em Moria?" | "magic of restraint": ele se mede pelo que recusa; vitórias são decisões dos outros |
| I7mdWnAjL3g | Nerd of the Rings | 1,76 mi | en | "cinco seres misteriosos enviados contra Sauron" | catálogo dos poderes dos Istari (soft magic) |
| Wp0H4rzD48s | In Deep Geek | 1,33 mi | en | "quase nunca o vemos usar todo o poder" | inventário de magias + "apoiar, não liderar" |
| CtiwIH3EKVI | Nerd of the Rings | 610 mil | en | "não quis ir, por uma razão surpreendente" | o medo de Gandalf (Olórin "fraco demais") |
| _uSTsJwzmeE | D.C. Arthur | 335 mil | **fr** | "por que um mago passa o livro aconselhando e fumando?" | **resistir a Sauron sem virar um novo Sauron**; o poder é o que ele escolhe não fazer |
| T0PeU0QXdwI | Chroniques de la TdM | 16,5 mil | fr | "nem Gandalf está a salvo do medo" | Gandalf × Sauron, mesma origem, caminhos opostos |

## Consenso da manada (o que NÃO fazer)
- **Hook repetido:** o paradoxo "mago poderoso que quase não usa magia" (US, KS, WP) e "ele teve medo de ir" (CT, I7, T0).
- **Sequência de beats comum:** Gandalf é Maia → corpo real e limitado → a missão "aconselhar, não dominar" → Saroumane como contraexemplo → Frodo oferece o Anel → **lista de magias** (pinhas/Wargs, Amon Sûl, Bruinen, porta de Mazarbul, ponte do Balrog, luz contra os Nazgûl salvando Faramir, cajado de Saroumane quebrado) → Gandalf o Branco mais direto → "as vitórias são decisões dos outros" → fecho moral.
- **Anedotas/citações que 2+ repetem (cena principal proibida; citação breve permitida, fora da ordem):** Maia (6/6); corpo real/fraco (5); missão aconselhar e unir (6); Saroumane contraexemplo (4); cajado quebrado (4); Narya "rekindle hearts" (4); ponte/Balrog (5); Mazarbul (4); Wargs/pinhas (4); Weathertop (3); luz contra os Nazgûl/Faramir (4); Bruinen (3); fogos de artifício (4); Frodo oferece o Anel (2–3, **sem** citar "Do not tempt me… pity"); Théoden/Gríma (4); Denethor (4); Conselho de Elrond (2); Gollum/piedade (3); medo de ir (3); a citação "forbidden to reveal… majesty" (I7, US parafraseado).
- **Tese que é do D.C. Arthur (FR, 335 mil) e que não podemos repetir como tese:** "a missão é resistir sem virar um novo Sauron; o maior poder é o que ele escolhe não fazer". O nosso título promete o "porquê" da recusa; a resposta tem de ser **outra**.

## Ângulos propostos
1. **"Les erreurs des Valar" — a regra tem uma história (escolhido).** Tese: Gandalf não se contém por modéstia nem só por medo de virar Sauron; ele cumpre uma ordem que os Valar escreveram **depois de vencer pela força três vezes e quebrar o mundo em cada uma**. Utumno (a Terra-média muda de forma; os Elfos só conhecem os Valar "na ira" e a convocação a Valinor traz "muitas desgraças"), a Guerra da Cólera (Beleriand afunda; Sauron escapa), Númenor (Ar-Pharazôn vence Sauron sem batalha, pelo puro poderio, e o leva para casa: o reino afunda, os Valar depõem o governo de Arda). O próprio texto dos Contos Inacabados dá o motivo: "emendar os erros de outrora… guardar e isolar os Elfos pelo próprio poderio e glória plenamente revelados". Gandalf é o 4º método. E quando ele mesmo pede força (Dol Guldur, 2851), o resultado repete o padrão (2941: o Necromante só se muda para Mordor).
   - Paga a demanda: responde exatamente "pourquoi refuse-t-il de vaincre comme Sauron ?" com o texto da ordem e o porquê escrito por Tolkien.
   - Cabe na forma v2 (exceção longa): promessa ≤ 15 s ("trois fois les Valar ont vaincu par la force, et trois fois le monde s'est brisé"); 5 loops numerados; um mini-clímax por era (Utumno, Colère, Númenor = 3 catástrofes visuais); pico no meio (Númenor: a vitória mais total vira a maior derrota); cartões de citação.
   - Fontes: Silmarillion (cap. 3 "De la venue des Elfes", cap. 24, Akallabêth, Valaquenta, "Des Anneaux de Pouvoir"), UT "Les Istari", Apêndice B, SdA I,2, II,2, V,1, VI,9; Carta 156 (paráfrase).
   - Ninguém da manada faz: grep em `ref/`: Guerra da Cólera/Beleriand afundado 0; Utumno/forma do mundo 0; convocação dos Elfos 0; Ar-Pharazôn 0; "laid down their government" 0; Dol Guldur/Conselho Branco/2851/2941 0; Nienna 0; "I also am a steward"/"rule of no realm" 0; "Do not tempt me… pity" (citação) 0; Carta 156 com número 0; Narya revelado nos Portos como fecho 0. A frase "amend the errors of old" é **lida de passagem** por I7 (2 linhas, sem desenvolver) → [M], mas a história das três vitórias que ela resume é toda nossa.
2. **"Le seul qui a voulu frapper": Gandalf × Dol Guldur.** A única vez que ele pediu força e o que aconteceu. Forte como cena, curto como tese (vira o loop 2 do escolhido).
3. **"Intendant, pas roi".** Gandalf se define como intendente diante de Denethor; o Anel escondido como prova. Bom fecho, fraco para 20 min (vira o loop 5).

## Escolhido: 1 — justificativa
É o único que responde ao título com o **motivo escrito por Tolkien** (os erros de outrora) em vez da moral que a manada repete; rende 20+ min porque cada era é um capítulo com catástrofe própria (atende a exceção longa e os mini-clímax a cada ~4 min); e quase tudo vem de fontes que nenhuma transcrição usa.

## Anedotas e dados próprios previstos (fora da manada) — meta da bíblia: ≥ 50% das cenas principais
| anedota/dado | fonte | aparece em alguma transcrição? |
|---|---|---|
| A ordem literal "forbidden to match his power with power… by force or fear" | Apêndice B | sentido sim (I7, US, KS), citação literal **não** → [M] |
| "Emendar os erros de outrora… guardar e isolar os Elfos pelo poderio revelado" | UT "Les Istari" | lido de passagem por I7 → [M] |
| Guerra de Utumno: o mar se alarga, a Terra-média muda de forma; os Elfos ouvem a terra gemer | Silm. cap. 3 | **não** |
| O debate dos Valar: Ulmo quer os Quendi livres; a convocação; "muitas desgraças"; os Elfos só tinham visto os Valar "na ira" | Silm. cap. 3 | **não** |
| A Guerra da Cólera: Beleriand quebrada e afundada; Sauron escapa e se esconde | Silm. cap. 24 | **não** |
| Ar-Pharazôn: Sauron vem sem batalha, se humilha, vira refém e corrompe Númenor | Akallabêth | **não** (T0 cita Númenor "caiu pela palavra", sem a cena) |
| "Manwë chama Ilúvatar e os Valar depõem o governo de Arda"; o mundo muda de forma | Akallabêth | **não** |
| Gandalf "parecia o menor"; Círdan percebe que é o maior | UT | "o menor" não; Círdan/Narya sim (I7, US) → [M] |
| Dol Guldur: 2850 Gandalf entra; 2851 pede o ataque e Saruman veta; 2941 a força expulsa o Necromante… que vai para Mordor | Apêndice B, UT, SdA II,2 | **não** |
| Olórin aprende "piedade e paciência" com Nienna | Valaquenta | **não** |
| "Do not tempt me… the way of the Ring to my heart is by pity" | SdA I,2 | ideia sim (US, KS), citação **não** → [M] |
| Saroumane "quis impor a própria vontade pela força e expulsar Sauron" | UT | contraexemplo sim (4) → [M], breve |
| "La domination d'aucun royaume n'est mienne… Moi aussi, je suis un intendant" | SdA V,1 | **não** |
| Carta 156: não fazer o trabalho por eles | Cartas | "carta de 1954" vaga em US → [M] |
| Narya revelado só nos Havres Gris, "raviver les cœurs" como payoff do loop 5 | SdA VI,9; Silm. | Narya/rekindle sim (4) → [M], só como fecho |
Previsão: ~9 de 15 cenas principais **[P]** (60%).

## Ordem prevista dos capítulos (≠ da manada) e onde o ângulo aparece no hook
0. Hook (0:00–0:40): o paradoxo em 5 s (o maior dos magos, um Anel escondido, um Balrog derrotado) → a ordem → "trois fois, les Valar ont vaincu par la force. Trois fois, le monde s'est brisé." (≤ 15 s) → abre os loops 1–5.
1. L'ordre (Apêndice B, UT, Carta 156): o que é proibido, exatamente.
2. Première victoire : Utumno (e a convocação dos Elfos).
3. Deuxième victoire : la Guerre de la Colère.
4. Troisième victoire : Númenor (pico ~10–11 min).
5. La quatrième méthode: "emendar os erros de outrora" (paga loop 1) — o mago que parecia o menor.
6. La seule fois où Gandalf a voulu frapper: Dol Guldur (paga loop 2).
7. Le piège de la pitié: Nienna e "Do not tempt me" (paga loop 3).
8. Celui qui a désobéi: Saroumane (paga loop 4).
9. « Moi aussi, je suis un intendant »: Minas Tirith → Havres Gris (paga loop 5).
10. Fecho: próximo vídeo (Galadriel recusa o Anel, backlog #3) + pergunta.
A manada vai Maia → missão → lista de magias → Balrog → Branco; nós vamos **história da regra (3 eras) → Gandalf como resposta**. As magias famosas aparecem no máximo como 1 frase de contraste (hook), nunca como cena.
