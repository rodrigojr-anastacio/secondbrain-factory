# Le Gardien de Valinor (`lotr-fr`) · Relatório da mineração · 11/12/2026

Entrada: `COLETA.md` (mesma pasta). Legenda: **[O]** observado (id, número, timestamp) · **[I]** inferência · **Hipótese** (sem dado causal). Bíblia do canal (v2, 04/12/2026) prevalece; aqui só proponho, e o que mexe em formato vai marcado **mudança → amostra**.

## Resumo em 4 linhas
- **Gargalo principal: o 1º minuto + tema periférico.** O 002 Radagast perde 2/3 da audiência em 60 s e fica abaixo de vídeos parecidos; e os dois temas da v2 (cidades, Radagast) estão fora do que o nicho francês empurra (Sauron/Anel/Gandalf/Nazgûl).
- Distribuição é consequência: 94% das views vêm de "recursos de navegação" (home), **0 de sugeridos** e 3 de busca.
- Certeza: **média** (2 vídeos v2, 69 e 170 views, sem CTR do Studio).
- O que funciona no nicho FR, inclusive para canais minúsculos: **vilão/personagem-ícone + pergunta ou "vraie" verdade + tese na 1ª frase + thumb quente (fogo/laranja) com 2–3 palavras.**

---

## 1. Diagnóstico do nosso canal (Parte A)

### Números [O] (`nossos-videos.csv`, `nossos-alcance.csv`)
| Vídeo | Dur. | Views | % média vista | Ret. 30 s / 60 s | Ret. relativa 1º min* | Home / Busca / Sugeridos |
|---|---|---|---|---|---|---|
| 002 Radagast `UqKUo74RA2Q` (05/12) | 11:46 | 170 | **18,7%** (~2:12) | 55,8% / **32,6%** | **0,225** | 160 / 3 / **0** |
| 001 Cidades `87BdomKxa-M` (02/11) | 8:19 | 69 | **13,2%** | 41,7% / **25,0%** | **0,106** | 61 / 5 / **0** |
| (2024) Orcs após o Anel `3Rs8TDi95Vc` | ~15 min | 16.386 | 35,9% | — | — | 13.258 / 146 / 2.303 |
| (2024) Pourquoi Frodon… `uET6k2KugaE` | ~8,5 min | 7.453 | 41,9% | — | — | 4.149 / 1.657 / 1.055 |
| (2024) Nazgûl `RUnESUR7EGc` | ~8,8 min | 1.771 | 24,5% | — | — | 1.314 / 46 / 44 |

*`ret_rel_media_primeiros60s` (relativeRetentionPerformance da Analytics API: 0,5 = igual a vídeos de duração parecida). "Home" = `trafego_SUBSCRIBER`, que na API é *Browse features* (home + inscrições).

- [O] Impressões (`alcance_diario`, total): Radagast **1.077**, cidades 299; no acervo, Frodon 2.763. A origem "3" (maior volume, CTR calculado 25–33%) não tem código documentado, então **não uso CTR** para concluir.
- [O] Canal: 292 inscritos, 28.958 views totais (11/12), quase tudo do acervo 2024.
- [O] A/B do 002: 3 títulos (A "La vraie mission…", B "Pourquoi Tolkien dit que Radagast a échoué", C "…expliqué"), **sem vencedora registrada** (`nossos-ab.csv`).

### Leitura por eixo
| Eixo | Veredito | Evidência |
|---|---|---|
| **Retenção do 1º minuto** | **gargalo nº 1** | [O] 60 s: 33% (002) e 25% (001); relativa 0,23 e 0,11 (bem abaixo de 0,5). Os vídeos de 2024 seguravam 36–42% de média com 8–15 min. [I] Quem chega pela home sai antes de 1 min → o YouTube não testa o vídeo em mais telas nem o põe nos sugeridos. |
| **Tema** | **gargalo nº 2** | [O] Família Gandalf/Istari tem mediana alta no nicho (168 mil), mas Radagast é personagem secundário; cidades não está em nenhuma família forte. Nosso maior (16 mil) e 2º (7,4 mil) são "depois do Anel" e "Frodon": ícones. Nos vencedores FR pequenos, **Sauron** está no título de 5 dos 12 maiores múltiplos (6 contando o Anel; tabela §2.1). |
| Embalagem | provável, não medida | [O] Thumb do 002 verde/fria, cajado + árvore, "CHOISI PAR ELLE" (abstrato; `mosaico-nossas.jpg`). Vencedores: fogo/laranja + figura-ícone + 2–3 palavras de choque (`mosaico-vencedores-pequenos.jpg`). Sem CTR do Studio: **Hipótese**. |
| Distribuição | consequência | [O] 0 views de sugeridos nos dois vídeos v2 contra 2.303 e 1.055 nos de 2024. [I] O acervo ainda é sugerido ao lado de Terres Oubliées, Mémoires, Mestre Thibaut (`nossos-trafego-detalhe.csv`); os vídeos novos não. |
| Duração | não é o problema | [O] 001 tinha 8 min e reteve pior que o 002 de 12 min. |

**Conclusão (certeza média):** o canal não tem problema de "nicho morto": canais com 320–2.820 inscritos fazem 39–343 mil views em francês. O problema é **tema periférico + abertura que não segura**; com a home testando e rejeitando, nada chega aos sugeridos.

---

## 2. O que funciona no nicho (francês primeiro; inglês e pt como forma)

### 2.1 Vencedores de canais pequenos/novos em **francês** [O] (`vencedores.csv`)
| id | Canal (inscritos) | Título | Views | × mediana | VPH | Min |
|---|---|---|---|---|---|---|
| `GZLIhx8-C1M` | D.C. Arthur (2,8 mil) | La vraie fin du Seigneur des Anneaux : ce qui arrive après le couronnement d'Aragorn | 343.108 | 276× | 122 | 15,7 |
| `_uSTsJwzmeE` | D.C. Arthur | Pourquoi Gandalf utilise-t-il si peu sa magie ? | 335.145 | 270× | 157 | 12,4 |
| `ntRf5tgINkU` | D.C. Arthur | Le VRAI pouvoir de l'Anneau Unique (vous ne l'avez jamais vraiment compris) | 78.804 | 63× | 58 | 26,7 |
| `mHFsU0LqjqM` | Ledy (1,5 mil, canal de 11/2026) | L'ascension et la chute de Sauron au Deuxième Âge | 78.499 | 48× | **248** | 13,7 |
| `mY58Py8WUEM` | Ledy | POURQUOI C'EST L'ENFER D'ÊTRE SAURON DURANT LE PREMIER ÂGE | 67.365 | 42× | 120 | 13,6 |
| `2vkl34VMGEU` | Ledy | … SAURON DURANT LE TROISIÈME ÂGE | 48.021 | 30× | **241** | 14,6 |
| `PbWE4yIYC0g` | Les Chroniques d'Arda (**320**, canal de 19/11/2026) | Sauron : toute son histoire, de Mairon à l'Œil | 39.221 | 28× | 108 | 13,3 |
| `GwNhWtZCnU0` | Chroniques de la TdM (5,1 mil) | Pourquoi Sauron craignait Aragorn plus que quiconque avec l'Anneau ? | 37.648 | 15× | 3 | 18,6 |
| `zJvev017RLA` | Mémoires de la TdM (24,7 mil) | LE ROI SORCIER D'ANGMAR | 43.679 | 15× | 4 | 42,9 |
| `hegIh91Wrxk` | LudoVerse (41 mil) | GOTHMOG : LE BALROG le PLUS DANGEREUX … enfin EXPLIQUÉ | 352.451 | 14× | 261 | 24,5 |
| `Ru89sa_9pj0` | D.C. Arthur | Les Anneaux de Pouvoir S3 : Khamûl et la naissance des NAZGÛL | 17.056 | 14× | 13 | 20,6 |
| `h10Kocuf80w` | Mémoires de la TdM | La Véritable Histoire de SARUMAN LE BLANC | 33.850 | 12× | 3 | 54,6 |

Mesma forma em outros idiomas (só como forma): Tolkien's Legacy (11,7 mil, novo) "The Terrifying Truth of Sauron's Fate After Mount Doom" `MkfL9w5zZ20` 512 mil, 31×; "Where Did All of Sauron's Orcs Go?" `CH8tseVXPps` 271 mil, 17×; Além do Bolsão (8,4 mil, pt) "Sauron deu 7 anéis aos anãos. Nenhum funcionou." `KJQx48pbwio` 149 mil, 23×; "Gandalf recusou o Anel porque ele venceria." `9AGGcjOyW8M` 13,6×; Nerd of the Rings "Life of the Witch-king of Angmar" `h8haT1tLqfo` 2,09 mi, 18×; In Deep Geek "Who Were The Nazgûl Before They Became Wraiths?" `GsZgXgAEDrk` VPH **1.832**.

### 2.2 Famílias de tema [O] (`familias.csv`; comparar entre si, há viés de seleção)
| Família | Vistos | Busca / Relac. / Home | Mediana | % outlier |
|---|---|---|---|---|
| **Sauron/Anel/Nazgûl** | **308** | 197 / 135 / 48 | 106 mil | 56% |
| Silmarillion/Morgoth | 143 | 106 / 53 / 12 | 86 mil | 58% |
| Rings of Power/filmes | 118 | 79 / 41 / 17 | 71 mil | **39%** (pior) |
| Histoire complète/long | 110 | 76 / 49 / 13 | 192 mil | 67% |
| Gandalf/Istari | 31 | 19 / 11 / 3 | 168 mil | 68% |
| Hobbits/Frodon | 40 | 25 / 12 / 10 | **228 mil** | 63% (n=8) |
| Théories/Pourquoi | 45 | 29 / 19 / 13 | 135 mil | 60% |
| Nains/Moria | 41 | 26 / 17 / 4 | 106 mil | 61% |
| Númenor | 32 | 30 / 4 / **1** | 79 mil | 58% |
- [I] **Sauron/Anel** = maior oferta **e** maior presença em relacionados e home (motor de distribuição). Saturado em volume, mas os pequenos que entraram nele ganharam (§2.1) → saturação não impede.
- [I] Númenor é quase só busca (4 relacionados, 1 home): bom para cauda longa, fraco para explodir.
- [I] Rings of Power (série) tem a pior taxa de outlier e briga com canais de cinema grandes; e a bíblia proíbe frames de série. Só vale como **gancho de calendário** com conteúdo do livro.

### 2.3 Palavras (corpus `titulos_de_nicho`, lift; ressalva da coleta: muitos padrões são de canal)
- [O] Sobem: `le plus` 9,0×, `l'histoire des` 5,8×, `valinor` 5,4×, `anneaux enfin` 4,8× / `expliqué` 4,5× (fórmula LudoVerse), `lore of` 7,1×, `history of` 6,7×.
- [O] Descem: `seigneur des anneaux` 0,65, `silmarillion` 0,63, `lotr` 0,62 → nome genérico da obra não vende; **nome do personagem** vende.
- [O] Autocomplete (433 sugestões): anneaux 77, sauron **63**, gandalf **61**, silmarillion 36, balrog 25.

### 2.4 Fórmulas de título que ganharam em FR [O]
1. **"Pourquoi [ícone] [comportamento estranho] ?"**: Gandalf magie (270×), Sauron craignait Aragorn (15×). Nosso "Pourquoi Frodon…" (7,4 mil) é o mesmo molde.
2. **"La vraie / Le VRAI [coisa conhecida]"**: vraie fin (276×), VRAI pouvoir de l'Anneau (63×), Véritable Histoire de Saruman (12×).
3. **"[Vilão] : toute son histoire, de A à B"**: Chroniques d'Arda (28×).
4. **Situação emocional do vilão em CAIXA ALTA**: "POURQUOI C'EST L'ENFER D'ÊTRE SAURON…" (Ledy, 30–42×).
5. **"X : le plus dangereux … enfin expliqué"** (LudoVerse, 4–14×).
- [O] Floppados em FR: Fantasy pour Dormir "Où Était Faramir Pendant Que…" (17 views), "Qu'Est-Il Arrivé À Éowyn Après…" (14 views), "Où Étaient Les Ents…" (25): **"où était / qu'est devenu" com personagem secundário e pergunta longa na thumb falha**, mesmo canal que acerta com Nazgûl/Balrogs (12×/9,6×). [I] Isso fala direto da nossa série "Après l'Anneau": funciona com **ícone** (Sauron, orcs, Aragorn), não com secundário (Radagast).

### 2.5 Thumbs [O] (`thumbs-vencedores.csv`, mosaicos)
- Vencedores pequenos (24): **paleta quente (fogo, laranja, vermelho, dourado) em ~14/24**; figura-ícone grande (Sauron, Gandalf, Anel, Nazgûl, Balrog); **2–3 palavras** em serifa dourada ou sans branca/amarela ("IL ÉTAIT BON", "SON VRAI POUVOIR", "LE MONDE S'ÉTEINT", "TROP PUISSANT POUR SAURON").
- Floppados pequenos (12): pintura IA bonita mas **pergunta inteira na thumb** (9–12 palavras) ou paisagem verde sem conflito.
- Nossas: 4 de 11 sem texto; o 002 é verde/frio e com texto abstrato ("CHOISI PAR ELLE").
- [I] Rosto: vários vencedores usam rosto de ator (proibido aqui). Os que provam o caminho sem ator: `PbWE4yIYC0g` (Annatar + Olho, pintura), `MkfL9w5zZ20` (Barad-dûr sem figura), `sS5ugRCnTDo` (9 reis pequenos), `4YWOoACpvyo` (Laracna). → cabe na nossa pintura a óleo.

### 2.6 Duração [O] (`duracao.csv`)
- 20–30 min: 25,6% ≥ 3× (melhor faixa); 12–20 min: 9,8%; <12: 11,9%. Mas **os vencedores FR pequenos ficam em 12–16 min** (D.C. Arthur 12,4/15,7; Ledy 13,6–14,6; Chroniques d'Arda 13,3).
- [I] Manter 12–14 min agora; 20–25 min fica como teste futuro (**Hipótese**; mais custo de imagem e roteiro).

### 2.7 Ganchos literais (Whisper; `fichas/*.txt`)
- `GZLIhx8-C1M` 0:00–0:20: "Le Seigneur des anneaux ne se termine pas vraiment avec la destruction de l'anneau. Il ne se termine même pas avec le couronnement d'Aragorn. En fait, si on regarde ce que Tolkien raconte dans les appendices… la victoire contre Sauron ne sauve pas l'ancien monde." → **tese contrária na 1ª frase + fonte aos 7 s.**
- `_uSTsJwzmeE` 0:00–0:31: "Lorsque l'on décrit Gandalf, il y a un mot qui revient… magicien. Et pourtant… Gandalf passe beaucoup plus de temps à voyager… qu'à lancer des sorts. … pourquoi ? Parce que Gandalf manque de puissance ? … Ou parce qu'il possède… beaucoup plus de pouvoir ? La réponse est beaucoup plus intéressante." → **contraste familiar + pergunta aos 15 s + 3 hipóteses.**
- `mHFsU0LqjqM` 0:00–0:12: "Tu tiens le monde entier au creux de ta main… un homme, à genoux devant toi, est en train de te le couper. Comment en es-tu arrivé là ?" → **cena in medias res em 2ª pessoa**, cartão "ACTE 1" aos ~8 s.
- `PbWE4yIYC0g` 0:00–0:19: "Avant d'être un œil de feu au sommet d'une tour, il était un artisan… Avant de s'appeler Sauron… il portait un autre nom. Mairon, ce qui veut dire l'admirable." → **anáfora "avant d'être…" + revelação do nome.**
- `KJQx48pbwio` (pt) 0:09–0:55: "Sauron distribuiu 16 anéis… 9 foram para os homens e funcionou… 7 foram para os anãos e não funcionou… zero espectros, zero conversões… A razão está numa decisão que um deus tomou…" → **número + contraste + loop para a causa.**
- Floppado `f1` (Wizards and Warriors, 0,28×): "In the vast landscape of fantasy literature…" → abertura genérica, 0 cortes no 1º minuto.
- [I] Padrão comum: **em ≤ 5 s o espectador ouve uma afirmação que contradiz o que ele acha que sabe sobre um ícone.** O nosso 002 abria com contexto de personagem secundário (Radagast já exige explicação antes do mistério).

### 2.8 Edição [O] (`fichas/*.md`; áudio não analisado)
| Vídeo | Cortes/min | Planos no 1º min | Imagem |
|---|---|---|---|
| Ledy `mHFsU0LqjqM` | **12,2** | 11 | cartoon próprio, legenda queimada com palavra em dourado, cartões de ato |
| LudoVerse `hegIh91Wrxk` | 11,1 | 14 | filme + fan art + apresentador |
| Tolkien's Legacy `MkfL9w5zZ20` | 6,6 | 8 | **pintura digital com zoom (o mais parecido com o nosso)** |
| D.C. Arthur `GZLIhx8-C1M` / `_uSTsJwzmeE` | 3,7 / 3,4 | 6 / 3 | stills de filme fixos |
| Floppado W&W `f1` | 1,3 | 0 | render 3D estático |
- [I] Densidade de cortes não é o que decide (D.C. Arthur ganha com 3,4/min): o que decide é **tema-ícone + tese em ≤ 5 s**. Mas abaixo de ~2/min o floppado mostra o teto.

## 3. Canais pequenos/novos que pegaram
- **D.C. Arthur** (2,8 mil insc.): 2 vídeos acima de 330 mil. Pergunta sobre ícone (Gandalf, Anel, fim do SdA), 12–16 min, narração calma com tese na 1ª frase, stills de filme (não copiável por nós), thumb com ator + 2–3 palavras.
- **Ledy** (1,5 mil, canal de 11/2026): 3 vídeos de Sauron 48–78 mil em 3 semanas, VPH 120–248. Série por Era do mesmo vilão, **2ª pessoa**, cartoon próprio, 12 cortes/min, legenda queimada. É a prova francesa de que a ideia do Rodrigo de 02/11 (lore em cartoon) tem público. → **mudança → amostra**.
- **Les Chroniques d'Arda** (320 insc., canal de 19/11/2026): Sauron 39 mil (28×) e Galadriel 6,3 mil (4,4×): "toute son histoire, de A à B", 13 min, pintura, "Ce soir je vous raconte…".
- **Tolkien's Legacy** (11,7 mil, novo, EN): pintura digital parecida com a nossa, série "o que aconteceu depois" (Sauron após o Orodruin 512 mil; orcs 271 mil; Laracna 159 mil): **prova de que "Après l'Anneau" funciona com ícone e com o nosso tipo de imagem.**
- **Além do Bolsão** (8,4 mil, pt): título-afirmação com número ("Sauron deu 7 anéis aos anãos. Nenhum funcionou.") 149 mil.

## 4. Lacuna: vencedores × nós
| # | O que eles fazem e nós não | Evidência | Cabe hoje? |
|---|---|---|---|
| 1 | **Ícone no título** (Sauron, Gandalf, Anel, Roi-Sorcier), não secundário | §2.1, §2.4 floppados FPD; nosso Radagast 170 | **Sim** (pauta) |
| 2 | **Tese contrária na 1ª frase (≤ 5 s)**; nosso v2 pede promessa em ≤ 15 s | ganchos §2.7; ret. 60 s 33%/25% | **Sim** (endurecer o checklist: 1ª frase = tese) |
| 3 | Thumb **quente** (fogo/dourado) + ícone grande + 2–3 palavras de choque | mosaico vencedores ~14/24 quentes; nossa verde | **Sim** (pintura a óleo, figura pequena/silhueta/objeto; sem ator) |
| 4 | Série com **o mesmo vilão** (Ledy: Sauron por Era) | Ledy 3 vídeos 48–78 mil seguidos | **Sim** (2 vídeos de Sauron no backlog, com encadeamento) |
| 5 | Planos mais curtos (6–12 cortes/min) | §2.8 | **Sim, em parte**: subir para ~6–8 planos/min com Codex (US$ 0, mais tempo de imagem) |
| 6 | Legenda queimada com palavra-chave destacada | Ledy, D.C. Arthur 0:15 | **mudança → amostra** (muda o visual da bíblia) |
| 7 | Narração em 2ª pessoa / cena in medias res | Ledy `mHFsU0LqjqM` 0:00 | **mudança → amostra** (muda o molde de roteiro) |
| 8 | Cartoon próprio (Ledy) | VPH 248 com 1,5 mil insc. | **mudança → amostra** (é a ideia de 02/11 do Rodrigo) |
| 9 | Vídeos 20–30 min (faixa com mais outliers) | `duracao.csv` 25,6% | **mudança → amostra** (custo/tempo; testar depois) |
| 10 | Gancho de calendário (Rings of Power S3 acabou em 11/2026) com conteúdo **do livro** | D.C. Arthur Khamûl 14×, "avant la saison 3" 11×/6× | Sim (título neutro, sem frame da série) |

## 5. Riscos e o que não fazer
- Não copiar: o hook em 2ª pessoa da Ledy e o "de Mairon à l'Œil" das Chroniques d'Arda ficam como **forma**; nosso ângulo e cenas precisam ser outros (CRIVO-ANGULO e detector de cópia).
- Sem rosto de ator, sem frame de filme/série (bíblia). Título sem "mort/mourir/tué" (Sauron "vaincu", "chute", "disparu").
- **Faltam fichas canônicas** em `biblia/canon/` para **Sauron/Mairon, Roi-Sorcier/Angmar, Barad-dûr, Sept Anneaux** (existem `nazgul.md`, `orodruin.md`, `morgoth.md`, `gandalf.md`, `istari.md`, `nains.md`, `aule.md`). O e1 de cada vídeo deve criar a ficha antes do storyboard.
- Amostras pequenas: as conclusões sobre o nosso canal valem para 2 vídeos; o próximo vídeo é o teste.
