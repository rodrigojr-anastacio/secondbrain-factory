# ANÁLISE: relançamento do Le Gardien de Valinor (lotr-fr) · 04/12/2026

Base: `COLETA.md` + `dados/` (job `lotr-relancamento-coleta`), recorte novo de `dados/canais-api.json` (canais em francês ativos, feito neste job), 5 buscas `ytsearch12` em francês via WARP (04/12), `relatorios/algoritmo-yt-2026-12-03/RELATORIO.md`, a segunda opinião do Codex, `conhecimento/decisao-do-clique.md` e `politicas-youtube.md`, e a bíblia do canal.
Legenda: **[A]** medido · **[B]** medido com ressalva · **[I]** inferência nossa · **Hipótese** = a testar.

---
## 1. Diagnóstico: por que o 001 não rodou

**Números do 001** [A]: 69 views em 33 dias, 88% vindos de `SUBSCRIBER` (na API isso é **home + feed**, não "inscritos": correção do relatório de 03/12), 5 de busca, 0 inscritos ganhos. **293 impressões, CTR 2,05%.** Impressões por dia: 144 → 72 → 1 a 7. Retenção relativa: **42% aos ~25 s** (5% do vídeo) e 25% no meio (amostra de 6 a 12 pessoas [B]).

Pelo modelo do relatório de 03/12 (vídeo novo ganha um lote de impressões de teste; quem falha em CTR **ou** nos 30 s perde o lote), o 001 **falhou nos dois portões**: CTR 2,05% (o piso dos que rodaram no Dossier é 3,0%) e retenção aos 30 s em torno de 0,4 (o piso é 0,86). O sistema encerrou o teste no 3º dia, o mesmo padrão da Yakuza.

| Fator | Peso no fracasso | Evidência |
|---|---|---|
| **Hook** | **alto** | 120 palavras (~50 s) listando 4 nomes antes da pergunta; a promessa só aparece aos ~35 s e o pagamento fica "para o fim". Perdeu 58% até os 25 s [A/B]. Nos mergulhos, a cena ou a tese chega em 0–15 s (Bombadil: "What do you call a being the One Ring cannot touch?") [A]. |
| **Tema e embalagem** | **alto** | "Cidades" sem vilão, sem Anel e sem mistério. Em francês o tema tem mediana de 27 mil, contra 299 mil dos Nazgûl e 153 mil de Gandalf/Istari [B]. Pela lente da decisão do clique, "a maior cidade" dá pouco atalho: a thumb mostra um lugar bonito, mas nenhum conflito. 6 dos 10 mergulhos citam Sauron no título [A]. |
| **Canal frio** | médio | 2 anos parado; 291 inscritos que não respondem. Os 16 mil do vídeo dos orques vieram 81% de home/feed **quando o canal estava vivo** [A]. Hoje não há vizinho nosso para puxar sugerido (o motor nº 1 no Dossier: 41–94% do sugerido vem de vídeos nossos) [A, outro canal]. |
| **Voz** | médio | Kokoro `ff_siwis`, "um pouco robótica" (Rodrigo). Os mergulhos têm 138–236 wpm com voz natural; nós, 145 wpm sintéticos [B]. Pesa mais nos 30 s iniciais, onde o espectador decide por atalho. |
| **Ritmo visual** | baixo | 12,7 planos/min, **mais** que a mediana dos mergulhos (4,75) [B]. O problema não foi falta de corte; 29 de 104 planos eram mapa esquemático em código, mais pobre que pintura. |
| **Duração** | baixo/indeterminado | 8:19 contra ~21 min de mediana nos mergulhos. Com 69 views, não dá para medir o efeito. |
| **Capítulos fora de ordem** | baixo | Sem capítulos válidos na descrição (o YouTube ignora a lista inteira). |

**Em uma linha:** o 001 perdeu o teste de impressões porque o tema não dava clique e o hook demorava 50 s para prometer algo. Voz e canal frio agravaram. Faltou pouco corte? Não: o ritmo de planos era alto.

**O que o acervo de 2024 já dizia** [A]: os 2 maiores vídeos do canal são da família **"o que aconteceu depois"/"por quê"**: orques depois do Anel (16 mil) e Frodon deixando a Terra-média (7,4 mil, **1.613 views de busca** e CTR 5,74%). Esse é o único sinal de busca orgânica que o canal tem.

---
## 2. Bombando × grandes: o que cada lado faz

| | Bombando (< 300 mil inscritos, 2025–26) | Grandes (Nerd of the Rings, In Deep Geek, Glaz…) |
|---|---|---|
| Formato | 15–35 min de narração sobre arte IA/pintura + **citação do livro em tela**; ou "sleep" de 1–3 h | 8–13 min (In Deep Geek, Broken Sword, Darth Gandalf) ou compilações de 2–4 h (Nerd of the Rings) |
| Título | **pergunta de mistério** ("What happened to X after…", "What became of…") ou **tese contrária** ("Shockingly Reasonable", "Most Dangerous") | pergunta curta e seca ("Why not attack Mordor from the East?"), sem CAPS |
| Hook | cena concreta ou tese em 0–15 s | autoridade do canal + pergunta |
| Ritmo | 3,6–8,7 trocas/min, 1 pico de replay no meio (6–12 min) | variado |
| Volume | publicam muito (Fellowship Geek: 100 vídeos em 90 dias) | 15–40 vídeos em 90 dias |

O que os grandes **não** fazem e os bombando fazem: a série **"depois do Anel"** (Radagast 291 mil, o destino de Sauron 496 mil, Laracna/Arachné 149 mil, os orques de Sauron 266 mil) e a tese provocadora sobre um personagem secundário (Bombadil, 2,15 milhões com 8 mil inscritos) [A].
O que os grandes fazem e os pequenos não: biografias completas com autoridade (Witch-king, 2 milhões). **Isso exige marca**, e não é a nossa entrada.

### 2.1 A lacuna em francês (achado deste job)
Recorte dos canais em francês de `canais-api.json`, com vídeos ≥ 3 min [A]:

| Canal FR | Inscritos | Situação | Melhor de 2026 |
|---|---|---|---|
| Glaz | 121 mil | **parado desde 2020** | — |
| Terres Oubliées | 35,6 mil | **parado desde 03/2025** | — |
| Godot s.t.r | 11,6 mil | **parado desde 10/2025** | — |
| Mémoires de la TdM | 24,7 mil | 2 vídeos desde 06/2026; mediana 3,5 mil | — |
| Échos d'Imladris | 15,6 mil | 2 desde 06/2026 | "SAURON n'est PAS MORGOTH" 76 mil (28 min) |
| **D.C. Arthur** | **2.790** | ativo | **"Pourquoi Gandalf utilise-t-il si peu sa magie ?" 333 mil (12 min)** · **"La vraie fin du SdA : ce qui arrive après le couronnement d'Aragorn" 330 mil (15 min)** |
| **Ledy** | **1.110 (canal de 10/11/2026)** | ativo | "L'ascension et la chute de Sauron au Deuxième Âge" 57 mil (13 min), "Pourquoi c'est l'enfer d'être Sauron…" 51 mil |
| LudoVerse | 40,9 mil (geek geral) | ativo | "GOTHMOG : le Balrog le plus dangereux… enfin expliqué" 337 mil (24 min) |
| Nibor | 82,7 mil | 3 em 90 dias, apresentador + humor | "Pourquoi Saroumane est un gros bébé" 353 mil |

Leitura [I]:
1. **Os três maiores fornecedores de lore em francês pararam.** A demanda continua (a busca FR de Nazgûl tem mediana de 299 mil) e quem chega agora com regularidade é premiado.
2. **Canal pequeno estoura em francês, com o nosso formato:** D.C. Arthur (2,8 mil inscritos) fez 333 mil e 330 mil com **pergunta + 12–15 min + "depois do fim"**. A Ledy, com 3 semanas de vida, passa de 50 mil. Esse é o melhor dado do research: o formato "pergunta curiosa" da bíblia funciona em francês; o 001 falhou por tema e execução.
3. **Lacuna concreta:** "o que aconteceu depois do Anel" tem em francês **14 vídeos ≥ 5 min e 1 acima de 100 mil**, contra 23 > 100 mil em inglês [B]. Nas buscas de hoje por Radagast e Arachné em francês, os resultados com views são **vídeos ingleses com título traduzido automaticamente** (Realms Unravelled, The Broken Sword, Tolkien's Legacy), nenhum nativo [B].
4. **Risco novo:** os canais ingleses aparecem em francês com título traduzido e talvez áudio dublado [B: o áudio não foi verificado]. A vantagem do nativo é real (Nerd of the Rings tem canal ES separado com 82 mil), mas a busca já não está vazia. Por isso o diferencial precisa ser **francês natural com nomes de Lauzon** (Arachné, Grands-Pas, Fondcombe), algo que a tradução automática erra.

---
## 3. Decisões de base

### 3.1 Idioma: **manter o francês** (empate técnico com o inglês; o francês vence nos critérios do teste)
Matriz do `playbooks/novo-canal.md` (pesos 30/25/20/15/10), notas [I] a partir da coleta:

| Idioma | Demanda | Concorrência | RPM | Viabilidade | Risco | **Nota** |
|---|---|---|---|---|---|---|
| en | 10 | 3 (≥ 9 canais novos de 2025–26 + In Deep Geek/NotR publicando 30–40 por trimestre) | 10 | 5 (canal novo do zero) | 6 | **6,80** |
| **fr** | 6 (Nazgûl 299 mil, Gandalf 153 mil de mediana; 3–10× abaixo do en) | **8** (3 maiores parados; recém-chegados estourando) | 6 (0,5–0,7× en) | **8** (canal, 291 inscritos e acervo FR já existem) | 6 | **6,80** |
| de | 4 | 6 | 8 | 3 | 6 | 5,35 |
| es | 6 | 5 (Somnaria 88 mil, NotR Español 82 mil, El Bardo ativo) | 4 | 5 | 6 | 5,20 |
| pt | 5 (Aquele Hobbit 34 mil, 36 vídeos em 90 dias) | 6 | 3 | 6 | 6 | 5,10 |

Diferença < 0,3, então vale o desempate: a ordem favorece o inglês, **mas a regra seguinte é "a prova do formato no idioma"**, e essa prova existe em francês com canal pequeno (D.C. Arthur, Ledy) e não existe para um canal inglês novo nosso. Na sensibilidade com RPM em 30%, o inglês passa à frente (7,1 × 6,8). Com pesos iguais, empata de novo (6,8 × 6,8) e o desempate volta para a prova do formato.
**Recomendação:** o teste pedido (mais 1 vídeo **neste** canal) fica em francês. Um canal de Tolkien em inglês é outra decisão, de canal novo; só vale reabrir se os 3 vídeos em francês falharem no critério do fim da `PROPOSTA.md`.

### 3.2 Duração: **~12 min** (faixa 11–13), em vez de 8
- Os outliers em francês de canal pequeno têm 12–15 min (D.C. Arthur 12 e 15; Ledy 13) [A]; os mergulhos, 13–38 [A].
- O argumento da bíblia ("8 min retém 47–50%") virou ruído: o próprio 001 caiu para 16% e o registro de 09/11 já o põe em xeque [A].
- Não vamos a 20+ min: o relatório de 03/12 manda **não** mexer em duração "pelo algoritmo" sem teste, e 12 min é o ponto mais curto em que o formato já provou funcionar em francês. **É Hipótese**; o critério de sucesso mede.
- Alvo: ~1.850–1.950 palavras a ~155 wpm.

### 3.3 Voz: **Fish, com voz francesa nova** (amostra antes)
- Kokoro foi "aceitável, um pouco robótica", e os 30 s iniciais são o portão que mais pesou no fracasso [A]. Custa ~US$ 1,2 por vídeo de 12 min (base de ~US$ 1 por vídeo no historia-ptbr) [I].
- Regra 7 do Rodrigo: **fase 1** = 3 vozes francesas do Fish (masculina grave, masculina média, feminina) lendo o mesmo hook do vídeo 1. Ele escolhe; voz diferente da dos outros canais (bíblia de voz). Custo da fase 1 < US$ 0,10.
- Fallback: se ele não gostar de nenhuma, Kokoro com o hook regravado mais curto (o problema maior era o hook, não só a voz).

### 3.4 Visual: **manter a pintura a óleo romântica**, mais "página do livro"
- Ela diferencia o canal da arte IA genérica dos bombando e o Rodrigo gosta [bíblia]. Nada indica que a pintura derrubou o 001; derrubaram tema e hook.
- **Somar** o que todos os bombando fazem e nós não: **cartão de citação do livro** (trecho curto em francês com referência, efeito máquina de escrever) nos pontos de prova (Godot, Fellowship Geek, Realms Unravelled) [A]. Isso também dá credibilidade de "lore de verdade".
- **Menos mapa em código** (29 planos no 001 → no máximo 6–8 por vídeo, só onde a geografia é o argumento).
- Ritmo: hook a 10–12 planos/min; corpo a 5–7/min com Ken Burns lento (a mediana dos mergulhos é 4,75; os de 2 milhões, 7–9).
- Retrato fiel ao livro, **nunca parecido com ator** (bíblia: nada de frame de filme; isso vale também para "rosto de ator" gerado).

### 3.5 Tema: a família **"Après l'Anneau" / mistério de personagem**, com Sauron ou o Anel por perto
Os 3 vídeos da proposta formam um **agrupamento** (ação 4 do relatório de 03/12: o sugerido vem dos nossos próprios vizinhos). Fecho de cada vídeo aponta para o seguinte; tela final e playlist "Après l'Anneau".

### 3.6 Embalagem e regras do relatório de 03/12 aplicadas
- Promessa do título paga ou **mostrada em ≤ 15 s** (ação 3).
- Portão de 72 h por **CTR + retenção aos 30 s**, não por views; nada de julgar em 48 h (ações 1 e 6).
- "Testar e comparar" com as 3 variantes de thumb (ação 2).
- Capítulos em ordem crescente desde 0:00 (erro do 001).

---
## 4. O que fica fora (e por quê)
- **Vídeos "sleep" de 1–3 h** (Mordoze, Sleepless Rohirrim): mediana de 9 mil no padrão de título "sleep" [B], RPM de áudio de fundo e outro produto. Não é o teste pedido.
- **Fórmula "L'HISTOIRE COMPLÈTE de X" com bonequinhos** (ideia de 02/11): o padrão "complet" tem a maior mediana (43 mil) [B], mas em francês ele é o terreno de Godot/Terres Oubliées/Mémoires (biografias de 30–85 min), e a bíblia exige decisão do Rodrigo. Fica para depois do teste.
- **Refazer "cidades"**: a mediana de "cidades/lugares" em inglês é alta (42,9 mil), mas em francês é 27 mil e os "What's inside X" do Campfire já aparecem traduzidos em francês (Barad-dûr 249 mil, Gundabad 290 mil). Colisão alta.
- **Sauron depois da queda**: o tema mais forte, mas em francês já tem Terres Oubliées (342 mil), Godot (632 mil), Ledy (11/2026) e Nibor. Seríamos o 5º.
