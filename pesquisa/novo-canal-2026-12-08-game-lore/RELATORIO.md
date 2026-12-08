# Análise: "história completa de personagem de game" (08/12/2026)

## Resumo (5 linhas)
1. **Decisão: TESTAR**, canal em **inglês**, faixa estreita: **vida inteira de 1 personagem, 8–12 min, animação 2D própria** (não "STORY EXPLAINED" com footage, que está lotado).
2. A abertura existe, mas é de semanas: o formato animado nasceu em 07–11/2026 (KinoMakesSense, Born in Lore, Story of X) e já está sendo clonado (a thumb do Story of X copia a do Born in Lore).
3. O Story of X não foi sorte pura: o **formato** já estava provado (Born in Lore, 13 vídeos, mediana 721 mil). O que foi sorte/timing é o tamanho do 1º vídeo (Niko Bellic, semana do GTA VI).
4. Nosso gargalo é a **animação**: o pipeline faz stills. Proposta: rig *cutout* simples no Remotion (poses + partes recortadas + parallax já testado), com vídeo de IA só em 1–2 planos-chave.
5. Risco de direitos médio: arte própria + aviso fan-made é o que os grandes fazem; escolher editoras com política escrita de monetização (Microsoft, Square Enix) para os primeiros vídeos.

**Por que TESTAR e não INVESTIR:** formato novo com clones chegando, IP de terceiros (a editora pode reivindicar) e qualidade de animação acima do que já fazemos. **Por que não DESCARTAR:** demanda enorme e provada (6 canais pequenos com vídeos de 0,3–1,7 M em 2026) e custo direto baixo.
**Critério para virar INVESTIR:** 3 vídeos; 1 vídeo ≥ 50 mil views em 14 dias **ou** mediana ≥ 15 mil, com % assistido ≥ 40%. Abaixo de 3 mil de mediana → DESCARTAR.

---

## 1. Ainda tem abertura?

### Saturação por idioma (amostra da coleta, `canais.csv`, `saturacao_franquia_idioma.csv`)
| idioma | oferta | demanda | leitura |
|---|---|---|---|
| en | alta no "STORY EXPLAINED"/lore longo com footage (Neddy 332 mil inscr., Gaming Harry 566 mil, JarGames). **Animado de personagem: 3 canais, todos com < 6 meses** | a maior (Neddy RE 3,3 M; Kino GoW 1,7 M; Born in Lore 1,66 M) | lotado no formato velho, aberto (por pouco) no animado |
| es | ENMINUTOS (3,81 M inscr., footage), Creepy Squad, IamZarok; **nenhum animado próprio** na amostra | alta (Poppy 3,0 M; GTA V 925 mil) | aberto, mas ENMINUTOS domina a busca "historia completa" |
| pt | Terrorizando, Clark Games (45,8 mil inscr. em 3 meses, "A História em 1 Vídeo"), Um Cara que Analisa; **nenhum animado** | média-alta (GTA 502 mil, GoW 334 mil) | aberto, RPM baixo |
| fr | Nzo, Nibor, Exitium (longos, footage) | média (Gears 495 mil) | pouca oferta de personagem; GoW fr = 0 vídeos |
| de | Xander, MadMars | baixa (topo 4–10× abaixo) | descartável |

### Saturação por franquia (n de vídeos "entire/complete/explained" achados)
| franquia | en | es | pt | fr | de | leitura |
|---|---|---|---|---|---|---|
| Resident Evil | 24 | 3 | 1 | 0 | 12 | en lotado |
| GTA | 19 | 2 | 2 | 1 | 2 | en lotado; GTA VI puxa |
| God of War | 9 | 2 | 4 | 0 | 0 | **Kratos já tem 2 animados virais**: evitar |
| Halo | 6 | 0 | 0 | 0 | 0 | demanda (autocomplete "entire story of master chief"), oferta só en |
| Hitman | 7 | 1 | 0 | 0 | 0 | Story of X já fez |
| Zelda | 3 | 0 | 0 | 0 | 0 | Nintendo = risco alto |
| Gears of War | 3 | 0 | 0 | 0 | 0 | fr 495 mil; poucos em en |

**Demanda com pouca oferta (idioma × franquia):** Halo/Master Chief, Gears/Marcus Fenix, Final Fantasy (Cloud), Witcher/Geralt e personagem individual de RE (Leon, Wesker: de 90 mil só com Wesker) — em **en no formato animado** e em **es/pt em qualquer formato animado**. Certeza: média (amostra de busca, não censo).

### Por que o Story of X explodiu com 2 vídeos
| fator | evidência | certeza |
|---|---|---|
| **Formato já provado na mesma audiência** | Born in Lore (1º vídeo 28/10/2026) mediana 721 mil; mesmo molde (bonecos flat, vida inteira, thumb "AGE 0 \| X") | alta |
| **Timing de franquia** | Niko Bellic (GTA IV) publicado 27/11, dias depois da janela de lançamento do GTA VI (Rockstar anunciou 19/11/2026 em nov/2025); 291 mil em 11 dias | média (não confirmei o lançamento efetivo) |
| **Título curto com nome do personagem** | "Story of Niko Bellic in 12 Minutes" (35 car.); "The ENTIRE Story of Agent 47 \| HITMAN" | alta |
| **Thumb** | split bebê × adulto, 2 palavras ("AGE 0 \| HITMAN"), cópia da fórmula do Born in Lore | alta |
| **Retenção provável alta** | hook de 24 s com promessa cronometrada ("60 seconds from now, every witness in this room will be dead"), loops "Remember that number/the girl", 11,6 planos/min; não temos o dado real | baixa (inferência) |
| **Sugerido de quem** | 1.460 inscritos e 89 mil views no Agent 47 em 6 dias = tráfego quase todo de sugerido; mais provável vindo de Born in Lore/Kino (mesmo público, mesmo visual) | baixa (sem Studio) |

**Replicável?** O formato sim (Born in Lore com 13 vídeos não é sorte; JarGames teve 15 outliers ≥ 3×). O 1º vídeo de 291 mil exige casar personagem com notícia; isso se planeja (calendário de lançamentos), mas não se garante. O risco é chegar como o 10º clone: precisamos de ângulo próprio (§7).

## 2. Estrutura de roteiro

### Referência: Story of X, *The ENTIRE Story of Agent 47* (11:00, `transcricoes/J05aisOkqzI.txt`)
| tempo | bloco | técnica |
|---|---|---|
| 0:00–0:16 | cena do **fim** (funeral, a mulher que o matou o beija) | in medias res, frases de 3–6 palavras |
| 0:17–0:24 | **promessa com relógio**: "60 seconds from now, every witness in this room will be dead. The corpse will do it. To see how, go back to the beginning." | loop aberto principal |
| 0:24–2:04 | PROLOGUE "The Basement": origem, 2 loops plantados ("Remember that number" 0:38; "Remember the girl" 1:40) | cronológico a partir daqui |
| 2:11 | CHAPTER I + cartão de ano "1999" | capítulos por era/jogo |
| 6:03–6:06 | **paga o loop do hook**: "Now you know whose funeral it is" | o hook volta na metade, não no fim |
| 9:38–10:19 | final do último jogo, as 2 escolhas do jogador | |
| 10:25–10:52 | **"Counted up."**: placar da vida (1 amigo morto, 1 criador morto, morto 2× pela mesma mulher…) | recapitulação emocional |
| 10:52–11:00 | **pergunta ao público**: "If you could forget everything you have ever done, would you?" | gera comentário |

Ritmo: ~1.900 palavras em 11 min ≈ **170 ppm**; frases curtíssimas, presente do indicativo, voz limpa.

### Os outros grandes
| vídeo | dur | hook | estrutura | fecho |
|---|---|---|---|---|
| Born in Lore, *Born as Kratos* (1,66 M) | 8:06 | **2ª pessoa + spoiler do arco inteiro** em 10 s: "you'd kill the God of War, then your own father, then… Olympus. And it all starts with one really bad deal" | idade a idade (bebê → 13 → capitão → deus), loops "Remember that. It matters later" (0:20), "Hold that thought" (0:29) | "Would you still make that deal with Ares?" |
| KinoMakesSense, *GoW pt.1* (1,7 M) | 17:22 | tela "New Game" de menu de jogo | "Chapter 1 Before Kratos", começa antes do herói (titãs), série em partes | gancho para a parte 2 |
| JarGames GTA (1,3 M), Neddy RE (3,3 M) | 40–110 min | panorama da franquia | ordem cronológica por jogo | — (formato longo, outro jogo) |

**Molde comum aos animados que explodiram:** fim ou arco inteiro em ≤ 25 s → volta à origem → cronologia por idade/era com 2–3 "lembre disso" → paga o hook no meio → placar da vida → pergunta. 8–12 min. **Lição da casa:** biografia linear sem hook ("L'histoire complète de Legolas", lotr-fr: 408 views, 41%) — o que salva o formato é o loop, não a cronologia.

## 3. Títulos e palavras-chave (`titulos.md`, `autocomplete.json`)
| idioma | fórmula que aparece no topo | exemplos (views) |
|---|---|---|
| en | **"The ENTIRE/Complete Story of {personagem} \| {JOGO}"**, "Story of {X} in {N} Minutes", "What If You Were Born as {X}?", "{X} STORY EXPLAINED" | Born as Kratos 1,66 M; Niko in 12 Minutes 291 mil; Entire Story of GTA in 101 minutes.. 1,3 M |
| es | "{JOGO}: Toda la HISTORIA COMPLETA \| EN MINUTOS", "TODA la HISTORIA & LORE hasta hoy" (mediana 65 car., caixa alta em 35/44) | ENMINUTOS GTA V 925 mil; IamZarok RE 855 mil |
| pt | "A História COMPLETA de {X} em 1 vídeo", "Toda a Saga em Ordem Cronológica", emoji + caixa alta (53/60 com caixa alta) | Clark GoW 334 mil; Porão GoW 252 mil |
| fr | "Lore" (30/48), "Toute l'histoire de…" | DOKII GTA 198 mil |

- en: mediana 50 caracteres; o personagem vem **antes** do jogo; "ENTIRE" em caixa alta; número de minutos funciona (14/60 títulos).
- Autocomplete en (08/12): god of war, kingdom hearts, silent hill, zelda, hollow knight, half life, elden ring, dark souls, **master chief** (termo coletado), outlast. Certeza alta (dado coletado).
- **Para nós (en):** "The ENTIRE Story of Master Chief | HALO" (título de busca) ou "Story of Master Chief in 11 Minutes". Evitar "What If You Were Born as" (marca do Born in Lore).

## 4. Thumbs (`thumbs.md`, mosaicos)
| padrão | quem | força |
|---|---|---|
| **Split idade: bebê × adulto + "AGE 0 \| NOME"** | Born in Lore 1,66 M; Story of X | promessa de "vida inteira" em 0,5 s; já virou clichê de 2 canais |
| "STORY EXPLAINED" gigante + render oficial | Neddy, Gingy | dono do formato footage; usa arte oficial (risco) |
| Personagem cartoon com sangue/ação + logo do jogo | Kino GoW 1,7 M | logo oficial na thumb |
| Linha do tempo de versões com anos | JarGames GTA | bom para franquia, não personagem |

Regra geral vista: personagem reconhecível < 1 s, ≤ 4 palavras, fundo saturado (vermelho/laranja), rosto com emoção. **Para nós:** 3 padrões A/B/C no crivo: (A) **antes × depois** sem copiar "AGE 0" (ex.: "No. 117" criança × armadura); (B) personagem cartoon + **1 objeto-símbolo** + 2 palavras; (C) placar/contador ("6 → 46"). Certeza média (sem CTR dos concorrentes).

## 5. Edição

### Números (`visual/NOTAS.md`)
| canal | planos/min | mediana do plano | técnica observada |
|---|---|---|---|
| Story of X | 11,6 (35 no 1º min) | 2,8 s | vetor 2D flat, **cutout**: troca de pose/expressão, braço/mão como peça separada, zoom de câmera, cartões de capítulo |
| Born in Lore | 22,9 | 2,0 s | chibi cabeça redonda, cada elemento anima (balão, seta-rótulo, lousa, contador "841+") |
| Kino | 12,8 | 3,6 s | sprites com contorno à mão, fundos pintados (IA só na coloração, declarado), sprites de combate |

**Tipos de plano (contact sheets):** ~50% personagem em cenário fixo com troca de pose; ~20% objeto-conceito (mapa com alfinete, prancheta, foto); ~10% cartões (capítulo, ano); ~20% plano de ação curto (tiro, golpe). A "animação" é **limitada** (2–4 quadros-chave por plano + tween de câmera), não animação quadro a quadro. Técnica provável: After Effects/Moho/Toon Boom com rig de recorte; Born in Lore talvez Vyond-like (certeza baixa).

### O que dá para fazer no nosso stack
| opção | como | custo/vídeo | qualidade | automatizável |
|---|---|---|---|---|
| **A. Rig cutout em Remotion (recomendada)** | Codex/fal gera por personagem uma **folha de poses** (4–6 poses + 3 expressões) e peças (braço, arma, olhos) em fundo chapado → recorte com alfa (rembg/limiar) → Remotion anima: troca de pose em 2–3 fps, piscar, respiração (escala 1–2%), braço girando no pivô, entrada/saída, câmera | ~US$ 0–3 (Codex US$ 0; fal ~US$ 0,04/img × 60) | o mais perto do Story of X; consistência do personagem é o risco | alto: biblioteca de poses reaproveitada no vídeo todo |
| B. Parallax 2.5D | Depth Anything V2 + camadas (já feito no lotr-fr, `teste-parallax/`, US$ 0, ~1 s/imagem) | US$ 0 | dá vida ao cenário, não ao personagem | alto (já existe) |
| C. Image-to-video de IA | fal: Wan 2.5 480p ~US$ 0,05/s; Kling 2.6 Pro ~US$ 0,07/s; Seedance muito mais caro | 20 planos × 5 s ≈ US$ 5–7 | movimento real, mas deforma traço/rosto e puxa a regra de "inauthentic"; precisa QA | médio |

**Recomendação:** A + B em todos os planos, C só em 1–3 planos de ação por vídeo. Custo direto estimado por vídeo de 11 min: **US$ 2–5** (voz Fish ~1, imagens 0–2,5, i2v 0–1, Runpod ~0,2). Certeza média (preços fal da busca de 08/12, ver refs).

## 6. Riscos
| risco | nível | o que fazer |
|---|---|---|
| **Copyright do personagem** (fan art é obra derivada) | médio | arte própria estilizada, nada de render/cinematic/logo oficial no vídeo; aviso "fan-made, not affiliated with {editora}" (como Story of X) |
| **Política da editora** | varia | Microsoft (Game Content Usage Rules) e Square Enix (Material Usage Policy, 07/2024) **permitem monetizar por anúncio**; Rockstar diz que a política é para uso **não comercial**; Nintendo é a mais agressiva. Começar por Microsoft/Square Enix. Certeza: alta para SE (página oficial), média para MS (conhecimento, não reli), média para Rockstar |
| **Content ID** | baixo com arte e música próprias | nunca usar trilha ou áudio dos jogos (o Content ID pega áudio primeiro) |
| **Conteúdo reutilizado** | baixo | roteiro e arte nossos; footage alheio (Neddy) é o caso de risco, não o nosso |
| **Inautêntico/IA em massa** | médio | a regra de 15/07/2025 mira "narrated stories with superficial differences" e slideshows; YouTube diz que IA não desmonetiza por si. Variar estrutura, voz com interpretação, animação de verdade (não só zoom). Divulgação de IA: marcar quando houver i2v realista |
| Comentários "is this AI?" | baixo-médio | aconteceu com Born in Lore sem frear views |

Como os maiores fazem: Story of X e Born in Lore = arte e música próprias + aviso; Kino declara uso parcial de IA; Neddy/Arcyst usam footage oficial e cinematics (sem aviso; risco maior, mas canais vivos). Não há na amostra comentário sobre claim/strike (amostra pequena; claims reais só no Studio).

## 7. Ângulo e onde testar

### Matriz de idioma (pesos 30/25/20/15/10)
| idioma | demanda | concorrência | RPM | viabilidade | risco | **nota** |
|---|---|---|---|---|---|---|
| **en** | 10 | 3 | 9 | 7 | 5 | **7,10** |
| es | 8 | 7 | 5 | 8 | 5 | 6,85 |
| fr | 5 | 7 | 6 | 7 | 5 | 6,00 |
| pt | 7 | 6 | 3 | 8 | 5 | 5,90 |
| de | 3 | 7 | 7 | 5 | 5 | 5,30 |
Critérios: demanda = maiores views do idioma; concorrência = canais animados de personagem (en 3 com < 6 meses, sem trava ≤ 2); RPM = fator de idioma da fábrica (gaming paga menos que história; certeza baixa); viabilidade = voz Fish + Codex já prontos.
Diferença en × es = 0,25 (< 0,3) → **desempate pela ordem: en**. Sensibilidade: pesos iguais en 6,8 × es 6,6; RPM 30%/demanda 20% en 7,0 × es 6,55. en vence nas três. **2º idioma: es** — e barato: o mesmo vídeo com outra voz (+US$ ~1). Sugestão: faixa de **áudio em espanhol** no mesmo vídeo (recurso de múltiplas faixas do YouTube; confirmar no Studio se o canal tem) antes de abrir canal es.

### Ângulo próprio (fora da manada)
- A manada: "vida inteira" com "AGE 0" e o herói contado de fora.
- **Nosso:** **"o número"** — todo personagem é contado por um **contador na tela** (idade ou número/ano) que corre o vídeo todo, e cada capítulo abre no **custo** daquela fase ("Age 6. Cost: his name."). O fecho é o placar do que ele **perdeu × ganhou**. Hook sempre por um objeto da última cena (o capacete, o crachá, a carta), não pelo funeral. Personagens só de editoras com política favorável; **nenhum Kratos, Niko ou Agent 47** (já feitos).
- Cadência: 1 vídeo/semana nos 3 do teste (noite livre: qua/qui), depois 2/semana se passar no critério. Datar personagem com lançamento/notícia (GTA VI mostrou o efeito).

### Backlog de 15 (os 5 primeiros = teste)
| # | personagem | jogo/editora | por quê | certeza |
|---|---|---|---|---|
| 1 | **Master Chief** | Halo / Microsoft | autocomplete en; Halo en 6 vídeos, zero animado; política MS permite monetizar; remake da campanha anunciado para 2026 | média |
| 2 | Marcus Fenix | Gears of War / Microsoft | Gears fr 495 mil, en 3 vídeos; Gears E-Day em 2026 | média |
| 3 | Cloud Strife | Final Fantasy VII / Square Enix | política SE permite; quase zero oferta na amostra | média |
| 4 | Leon S. Kennedy | Resident Evil / Capcom | RE é a maior demanda; personagem (não franquia) foge dos 24 vídeos de franquia | média |
| 5 | Geralt | Witcher / CD Projekt | Witcher fr 15 títulos; Witcher 4 no radar | média |
| 6 | Arthur Morgan | RDR2 / Rockstar | demanda enorme; política Rockstar = risco → depois do teste | baixa |
| 7 | Solid Snake / Big Boss | Metal Gear / Konami | | baixa |
| 8 | Joel | The Last of Us / Sony | | média |
| 9 | Albert Wesker | RE / Capcom | de 90 mil só com ele | média |
| 10 | Lara Croft | Tomb Raider | | baixa |
| 11 | Ezio Auditore | Assassin's Creed / Ubisoft | AC en 584 mil | média |
| 12 | Doom Slayer | DOOM / Microsoft | DOOM en 4 vídeos, 535 mil | média |
| 13 | Dante | Devil May Cry / Capcom | autocomplete pt | média |
| 14 | Sephiroth | FFVII / Square Enix | vilão: variação do formato | baixa |
| 15 | Jill Valentine | RE / Capcom | | baixa |

## Referências
- Coleta: `COLETA.md`, `canais.csv`, `videos.csv`, `saturacao_franquia_idioma.csv`, `titulos.md`, `thumbs.md`, `visual/NOTAS.md`, `transcricoes/` (08/12/2026).
- Story of X Agent 47: https://youtu.be/J05aisOkqzI · Niko Bellic: https://youtu.be/ySkFwNVdsPo · Born in Lore Kratos: https://youtu.be/cB5AnPSKXr8 · Kino GoW: https://youtu.be/7faIg38uyCQ
- YouTube, monetização/conteúdo reutilizado e inautêntico: https://support.google.com/youtube/answer/1311392 · fair use: https://support.google.com/youtube/answer/9783148 · claims: https://support.google.com/youtube/answer/6013276
- Atualização "inauthentic content" (15/07/2025): https://techcrunch.com/2025/07/09/youtube-prepares-crackdown-on-mass-produced-and-repetitive-videos-as-concern-over-ai-slop-grows · https://www.socialmediatoday.com/news/youtube-clarifies-monetization-update-inauthentic-repeated-content/752892/
- Square Enix Material Usage Policy: https://square-enix-games.com/documents/materialusagepolicy · Rockstar: https://support.rockstargames.com/articles/200153756/Policy-on-posting-copyrighted-Rockstar-Games-material · estudo sobre políticas de UGC de games: https://policyreview.info/articles/analysis/merit-and-monetisation-video-game-user-generated-content-policies
- Preços fal (08/12/2026): https://fal.ai/models/fal-ai/kling-video/v2.6/pro/image-to-video · https://fal.ai/learn/tools/best-image-to-video-apis-2026 · https://fal.ai/pricing
- Casa: parallax `canais/lotr-fr/pesquisa/relancamento-2026-12-04/teste-parallax/NOTAS.md`; lição da biografia linear em `canais/lotr-fr/biblia/README.md`.
