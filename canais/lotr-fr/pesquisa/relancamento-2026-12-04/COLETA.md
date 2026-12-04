# COLETA — relançamento do lotr-fr (Le Gardien de Valinor) · 2026-12-04

Só dados medidos, **sem recomendações** (a análise é do job `lotr-relancamento-analise`). Coletado em 2026-12-04 via YouTube Data API (leitura, canal lotr-fr), yt-dlp pelo proxy WARP, ffmpeg e o banco `vida` (somente leitura). Custo pago: US$ 0.
**Certeza:** [A] medido por API/banco/arquivo · [B] medido com ressalva (amostra pequena, legenda automática, janela de 100 últimos vídeos) · [C] inferido.
Dados brutos: `dados/` (`canais-api.json` = 108 canais com os 100 últimos vídeos de cada; `videos/<id>.json|.txt` = resumo e transcrição; `thumbs/`, `frames/`, `mosaico-thumbs-mergulho.jpg`; `padroes-saturacao.txt`). Scripts: `scripts/`.

---
## 1. Nosso canal (Le Gardien de Valinor)

**Canal** [A: `youtube.metricas_canal` 2026-12-04]: 291 inscritos, 28.570 views totais, 7 vídeos públicos (o piloto 000 foi arquivado). Views da Analytics API desde 01/10/2026 (todo o canal): **829 em 2 meses**.

| Vídeo | Views | Duração | % assistido (Analytics) | Impressões / CTR (Reporting API) | Tráfego dominante | Fonte |
|---|---|---|---|---|---|---|
| Que s'est il passé avec les orcs après que l'Anneau a été détruit (`3Rs8TDi95Vc`, 2024) | 16.361 | 15:10 | 10,0 (média da API, dia a dia) | 682 imp. · CTR 10,56% (janela curta) | SUBSCRIBER 13.237 · RELATED 2.302 · SEARCH 145 | `analytics_trafego`, `alcance_diario` [B] |
| Pourquoi Frodon a-t-il dû quitter la Terre du Milieu ? (`uET6k2KugaE`, 2024) | 7.385 | 8:29 | 35,9 | 4.878 imp. · CTR 5,74% | SUBSCRIBER 4.131 · **YT_SEARCH 1.613** · RELATED 1.050 | idem [B] |
| L'histoire de l'anneau de pouvoir (`EL_SPvh0gco`) | 1.983 | 7:43 | 3,1 | 118 imp. · 6,78% | — | idem |
| L'histoire complète des Nazgûl (`RUnESUR7EGc`) | 1.768 | 8:50 | 6,1 | 144 imp. · 2,78% | — | idem |
| Moria (`wpukFodf_Dg`) | 541 | 12:53 | 6,5 | 210 · 3,81% | — | idem |
| L'histoire complète de Legolas (`AC8ZSIiXrEY`) | 427 | 15:20 | 10,7 | 330 · 4,24% | — | idem |
| **001 Quelles étaient les plus grandes villes de la Terre du Milieu ? (`87BdomKxa-M`, 02/11/2026)** | **69** | 8:19 (499 s) | **21,4** (média 106 s); 49,7% só no 1º dia (n=54) | **293 imp. · CTR 2,05%** (soma das duas fontes duplica; 2,05% em ambas) | **SUBSCRIBER 61 de 69 (88%)**, YT_SEARCH 5, notificação 1, playlist 1, outros 1 | `metricas_video`, `analytics_trafego`, `alcance_diario` [A] |

**Detalhes do 001** [A]: views 11 → 36 → 54 (02–04/11) → 61 (05/11) → 69 (04/12); 1 like, 1 comentário, 0 inscritos ganhos. Impressões por dia: 13 (01/11), 144 (02/11, CTR 1,39%), 72 (03/11, CTR 2,78%), depois 1–7/dia com CTR 0%. Dispositivo: MOBILE 44, DESKTOP 25. Curva de retenção (Analytics, amostra ≈ 6–12 espectadores, **[B] ruído alto**): audiência relativa 100% em 1%, 42% em 5%, 33% em 10%, 25% em 25–75%, 17% no fim. Dados: `dados/retencao-001.csv`, `dados/nosso-canal-banco.txt`, `dados/alcance-lotr-fr.txt`.
**Pergunta aberta:** a thumb v1 do 001 teve CTR 1,7% (Rodrigo, via BRIEF-fase1); a v2 (A) mede 2,05% pela Reporting API. [A]
**Fonte dos 16 mil do vídeo de orcs:** 81% vem de inscritos (13.237 de 16.361) [A]; o canal tinha na época uma base maior de inscritos que hoje não aparece (291). Hipótese não verificada (sem dado histórico de inscritos).

### O que fizemos no 001 [A: arquivos do vídeo]
| Item | Valor |
|---|---|
| Duração / palavras / WPM | 8:18 (498,5 s); ~1.200 palavras ⇒ **~145 wpm** (Kokoro `ff_siwis` 0,92) [B: WPM calculado do alvo de 1.150–1.250 palavras do BRIEF] |
| Voz | Kokoro `ff_siwis`, "aceitável, mas um pouco robótica" (Rodrigo) |
| Visual | pinturas/ilustrações geradas ("illustration générée"), pinturas de domínio público (Cole, Piranesi, Lorrain, Bierstadt, Martin, Aivazovsky), **29 de 104 cenas são mapa esquemático em código**; storyboard de 104 planos em 493 s ≈ **12,7 planos/min** (por projeto, não detecção); placar "LA COURONNE" |
| Estrutura | Hook 0:00–0:45 → corpo por Eras (Primeiro: Falas, Nogrod/Belegost, Menegroth, Nargothrond, Gondolin; Segundo: Khazad-dûm, portos númenóreanos; Terceiro: Osgiliath, Minas Tirith, Umbar/Pelargir) → récapitulatif → payoff "toute Arda" (Númenor/Armenelos) → pergunta nos comentários |
| Título | « Quelles étaient les plus grandes villes de la Terre du Milieu ? » (pergunta; **sem Sauron/Gandalf/Anel**) |
| Thumb (A) | Minas Tirith pintada à esquerda + "LA PLUS GRANDE / VILLE ?" em branco e amarelo |
| Capítulos (description) | 6 marcações; **fora de ordem** ("6:38 La plus grande ville" antes de "6:23 Récapitulatif") |
| Modelo | "What were Middle-earth's largest cities?" (Darth Gandalf) |

**Hook literal do 001 (0:00–0:45)** [A: `SCRIPT_FR.md` P01–P02]:
> Minas Tirith, la cité blanche adossée à la montagne. Khazad-dûm, l'immense royaume des Nains. Osgiliath, la capitale coupée en deux par le Grand Fleuve. Umbar, le repaire des corsaires. Ces noms, vous les connaissez. Mais il y a un piège. On les découvre presque toujours au pire moment de leur histoire. Minas Tirith à moitié vide. La Moria abandonnée. Osgiliath en ruines. Alors, quelle a été la plus grande ville de la Terre du Milieu ? Et à quelle époque ? Tolkien ne donne presque jamais de chiffres. Pas de recensement. Alors on va estimer, avec ce que les textes permettent vraiment de dire. Et quand c'est une estimation, je vous le dirai. On va suivre une couronne, qui passe d'une cité à l'autre au fil des Âges. Et la plus grande cité de toute Arda… je vous la révèle à la fin.

Palavras no hook ≈ 120 (≈ 50 s de narração).

### Acervo do canal (títulos, `youtube.metricas_video`/`titulos.md`)
Maiores: orcs (16 mil, ~15 min), Frodo (7,4 mil, 8,5 min, 5,74% CTR, **búsqueda 1.613 views**), anel (2 mil), Nazgûl (1,8 mil). Todos de 2024; os 3 de 2024 de maior volume têm título em pergunta/"o que aconteceu" ou "histoire complète". [A]

---
## 2. Canais de LOTR que estão bombando (inspiração)
Critério: < 300 mil inscritos; criados ou acelerados desde 2025; ≥ 1 outlier (top ≥ ~10× inscritos ou ≥ ~100 mil views). Origem: 35 buscas `ytsearch` (en/fr/es/de/pt) + Data API (`scripts/coleta_canais.py`). Mediana = últimos 20 vídeos ≥ 3 min. **Janela = últimos 100 vídeos do canal** (top 5 só dentro dessa janela) [B]. Faceless = narração sobre arte; "sleep" = vídeos de 1–3 h.

| Canal (país) | Inscritos | Vídeos | Canal criado / 1º vídeo (nos últimos 100) | Vídeos nos últimos 90 d | Mediana views últimos 20 (≥3 min) | Top 5 (views/duração/mês/título) |
|---|---|---|---|---|---|---|
| [Mordoze](https://www.youtube.com/channel/UC6uDrnHYRkssToAmvdtxiqw) (US) | 6.880 | 34 | 2026-05-10 / 2026-07-15 | 11 | 29.612 | 472k/119min/2026-07 «Fall Asleep To The Entire History Of Middle Eart»; 451k/152min/2026-08 «3 Hours Of LOTR Lore To Fall Asleep To»; 412k/101min/2026-08 «The Lore of the Nameless Things is HORRIFYING»; 220k/107min/2026-08 «The Entire Story Of Melkor (Morgoth) To Fall Asl»; 198k/101min/2026-10 «The COMPLETE History Of The Silmarillion To Fall» |
| [The Fellowship Geek](https://www.youtube.com/channel/UCQXo8nTgGGwjjxyHwa7uHUA) (US) | 8.290 | 114 | 2026-05-28 / n/d (>100 vídeos) | 100 | 38.812 | 2155k/19min/2026-11 «Tom Bombadil Is the Most Dangerous Being in Midd»; 455k/14min/2026-10 «The Blue Wizards: What Tolkien Never Told You Ab»; 291k/19min/2026-10 «What Happened to Radagast After the Ring Was Des»; 256k/18min/2026-11 «The Ring of Power Gandalf Wore for 2000 Years»; 253k/19min/2026-11 «What Happened to Sauron After the Ring Was Destr» |
| [Tolkien's Legacy](https://www.youtube.com/channel/UCp_F4U3_vZ-UHkA1iXa8U1A) (?) | 11.600 | 45 | 2026-03-02 / 2026-03-12 | 9 | 12.540 | 496k/19min/2026-04 «The Terrifying Truth of Sauron's Fate After Moun»; 266k/25min/2026-04 «Where Did All of Sauron's Orcs Go?»; 149k/12min/2026-11 «What Became of Shelob When Sauron Fell?»; 121k/15min/2026-08 «Tolkien's Final Nightmare | The Story He Refused»; 79k/23min/2026-05 «The Dark History of the Black Númenóreans Explai» |
| [Tolkien Reflections](https://www.youtube.com/channel/UCw5kqPjVhYO_xyrstceJHKA) (ZA) | 24.100 | 29 | 2025-11-04 / 2026-01-29 | 5 | 20.885 | 759k/22min/2026-03 «10 Creatures That Terrified Middle-Earth»; 446k/25min/2026-05 «The 17 Years That Saved Middle-earth | The Hunt »; 321k/26min/2026-06 «Is the Silmarillion Unfilmable?»; 300k/24min/2026-03 «Before the One Ring: When Sauron Served Morgoth»; 207k/17min/2026-04 «Even Sauron doesn't know» |
| [Ranger of the Realms](https://www.youtube.com/channel/UC7-a8NrX3zb8_pWE2a0N92A) (US) | 9.820 | 84 | 2025-10-29 / 2025-11-13 | 35 | 13.111 | 352k/34min/2026-07 «Aragorn: The 87 Lost Years Tolkien Hid From You »; 229k/31min/2026-04 «The War of Wrath: How Morgoth Finally Fell | Sil»; 161k/25min/2026-06 «The Five Wizards of Middle-earth: Istari Ranked »; 69k/36min/2026-06 «The One Ring: How It Actually Works»; 60k/35min/2026-11 «Why the Valar Stopped Intervening» |
| [Campfire Dúnedain](https://www.youtube.com/channel/UC67zM6OoMcIiF_PWhxmkhHQ) (?) | 29.400 | 69 | 2025-04-17 / 2025-04-17 | 3 | 29.445 | 605k/31min/2025-07 «What's Inside Minas Morgul?»; 416k/33min/2026-08 «The Difference in Power Between Sauron and Morgo»; 408k/29min/2025-11 «The Silmarillion Explained: The Complete Story»; 290k/27min/2026-04 «What's Inside Gundabad?»; 249k/19min/2025-05 «What's Inside Barad-dûr?» |
| [Sleepless Rohirrim](https://www.youtube.com/channel/UCzF19sn_2kiTOGmqfWKBwEQ) (IT) | 3.050 | 20 | 2026-10-07 / 2026-10-13 | 20 | 18.937 | 128k/106min/2026-10 «What Happened To The REST Of Middle-earth During»; 100k/101min/2026-10 «The FATE Of Every Major Character After The Lord»; 54k/125min/2026-10 «Boring LOTR Lore for Sleep | The Entire Silmaril»; 48k/101min/2026-11 «How Tom Bombadil Secretly Helped Kill the Witch »; 43k/112min/2026-10 «The Complete Travels Of Aragorn | LOTR Lore For » |
| [Lord Of The Rings Explained](https://www.youtube.com/channel/UCM1M1adukcobtYXsrxtVmGQ) (?) | 15.200 | 79 | 2026-03-25 / 2026-03-30 | 27 | 13.262 | 250k/15min/2026-09 «What Gandalf Was REALLY Saying to the Balrog in »; 153k/16min/2026-10 «Every Ring of Power Explained: The Three. Seven.»; 123k/15min/2026-11 «Why 63% of People STOPPED Watching The Rings of »; 109k/20min/2026-10 «My BIGGEST Problems With The Rings of Power - Lo»; 63k/13min/2026-10 «Why Aragorn Wanted Sauron to See Him in the Pala» |
| [Sauron The White](https://www.youtube.com/channel/UCmswCtt5aDnRq48rzwowrdg) (US) | 8.970 | 36 | 2020-08-12 / 2026-07-10 | 28 | 36.807 | 661k/28min/2026-08 «Every Version of Sauron in Lord of The Rings Exp»; 504k/21min/2026-09 «Why Aragorn’s Fighting Style Was the DEADLIEST i»; 447k/30min/2026-10 «The Real Reason Galadriel Was WAY More Powerful »; 349k/30min/2026-11 «What Lived Outside Middle Earth in Lord of The R»; 321k/23min/2026-07 «The 10 Most POWERFUL Creatures in Middle-Earth E» |
| [VOICES OF ARDA](https://www.youtube.com/channel/UCw1qBPyc1trSYJmazNWJkBg) (?) | 2.620 | 44 | 2025-11-21 / 2026-01-03 | 0 | 5.667 | 88k/122min/2026-01 «The Silmarillion — The Time of Darkness | LOTR L»; 30k/198min/2026-02 «The Silmarillion — No One Should Wield This Powe»; 28k/212min/2026-03 «The Silmarillion — The Blood of the Ancestors | »; 12k/213min/2026-02 «Moria — The Children of the Deep | LOTR Sleep St»; 10k/212min/2026-02 «Gandalf — Where the Light Ends | LOTR Sleep Stor» |
| [Realms Unravelled](https://www.youtube.com/channel/UCTGawHS-MUVEEKll4KIKQFg) (GB) | 219.000 | 106 | 2023-12-13 / n/d (>100 vídeos) | 13 | 45.145 | 1775k/24min/2024-02 «What Do the Rings of Power Do? Middle-Earth Expl»; 1057k/12min/2024-02 «Why Didn't Sauron Use the Balrog? Middle-Earth L»; 990k/15min/2025-08 «There was Another Way to Destroy the Ring and De»; 886k/19min/2026-05 «Sauron's Peace Terms Were Shockingly Reasonable»; 884k/17min/2025-04 «Peter Jackson Removed the Scene that Made Tolkie» |
| [Godot s.t.r](https://www.youtube.com/channel/UCybYbgwob0tjeK32JXKp1ng) (FR) | 11.600 | 4 | 2024-07-31 / 2024-10-08 | 0 | 267.176 | 632k/33min/2024-10 «La véritable histoire de SAURON ( lore complet )»; 457k/43min/2025-10 «La véritable histoire de MORGOTH (lore complet)»; 77k/35min/2025-04 «La véritable histoire du ROHAN ( lore COMPLET )»; 31k/11min/2025-03 «Les anneaux de pouvoir c'est mauvais ?» |
| [Terres Oubliées](https://www.youtube.com/channel/UCiKGlo-obx_C1O8I4_HH3mQ) (?) | 35.600 | 74 | 2024-05-26 / 2024-05-29 | 0 | 21.550 | 342k/37min/2024-08 «Qu'est-Il Arrivé à Sauron Après La Destruction D»; 164k/19min/2024-08 «La Vraie Histoire Des Istari»; 144k/31min/2024-08 «La Véritable Histoire De Legolas»; 143k/10min/2024-07 «Pourquoi Gimli Ne Savait Pas Ce Qu'il S'était Pa»; 136k/21min/2024-08 «L'Histoire De La Moria (Khazad-Dûm)» |
| [Nibor](https://www.youtube.com/channel/UCg7vRHG37uNfdHFx7aiAumw) (FR) | 82.700 | 26 | 2023-09-08 / 2023-09-11 | 7 | 440.187 | 916k/29min/2024-01 «Pourquoi Sauron est une (grosse) victime»; 781k/26min/2024-09 «Pourquoi Gandalf doit arrêter la fumette»; 722k/26min/2024-12 «J'ai essayé de comprendre Elden Ring (c'est dégu»; 696k/32min/2024-03 «Pourquoi les elfes sont la pire des races»; 662k/14min/2023-10 «Pourquoi Voldemort est nul comparé à ces sorcier» |
| [Mémoires De La Terre Du Milieu](https://www.youtube.com/channel/UC0HaUucJQmCGQ6zXwOSWujw) (CH) | 24.700 | 398 | 2011-07-18 / n/d (>100 vídeos) | 0 | 2.510 | 43k/42min/2025-11 «LE ROI SORCIER D'ANGMAR - Mémoires de la Terre d»; 35k/85min/2025-12 «MORGOTH Le plus PUISSANT Seigneur des Ténèbres -»; 33k/54min/2025-12 «La Véritable Histoire de SARUMAN LE BLANC - Mémo»; 22k/54min/2025-01 «GALADRIEL Grande descendante des Noldor - Mémoir»; 22k/29min/2025-02 «THRANDUIL - Le Roi méconnu Ft. @LeTropeur et @Ch» |
| [Lore der Ringe](https://www.youtube.com/channel/UCNLjcwm5TE_rT0q1fgabe0A) (DE) | 3.670 | 61 | 2025-03-07 / 2025-03-07 | 0 | 15.984 | 65k/64min/2025-08 «Morgoth und seine Schlachten des ersten Zeitalte»; 58k/66min/2025-06 «Der Hexenkönig von Angmar - Herr der Ringe Lore»; 54k/66min/2025-03 «Aragorns Geschichte komplett erzählt Herr der Ri»; 50k/63min/2025-03 «Gandalf vom Anfang bis Ende - Herr der Ringe Lor»; 46k/62min/2025-08 «Die Istari - De 5 Zauberer Gandalf. Radagast. Sa» |
| [Somnaria](https://www.youtube.com/channel/UC9syL7MQ4u5v7g6ZwGedozg) (ES) | 88.000 | 75 | 2024-04-08 / 2024-10-29 | 9 | 48.715 | 643k/80min/2025-01 «ORIGEN COMPLETO [RECOPILACIÓN]: La GRAN BATALLA »; 331k/229min/2025-12 «HISTORIA COMPLETA [Recopilación] | La Guerra de »; 310k/60min/2024-12 «Origen Completo: GANDALF EL GRIS | Audiolibro AD»; 266k/127min/2025-11 «AUDIOPELÍCULA | Ancalagon y la Guerra de la Cóle»; 244k/54min/2025-04 «Tierra Media & Morgoth: El Día Más Desgarrador d» |
| [Aquele Hobbit](https://www.youtube.com/channel/UCSj5qoX5jQKt2LtZJHzuQvA) (BR) | 34.500 | 274 | 2023-12-04 / n/d (>100 vídeos) | 36 | 28.453 | 182k/13min/2026-11 «GALADRIEL era realmente a elfa MAIS PODEROSA da »; 165k/14min/2026-09 «O BALROG NÃO ERA O MAIOR PERIGO das MINAS DE MOR»; 154k/56min/2026-09 «Os OBJETOS mais PERIGOSOS e AMALDIÇOADOS de O Se»; 132k/41min/2026-07 «OS MAIORES MISTÉRIOS SEM SOLUÇÃO de O Senhor dos»; 99k/52min/2026-09 «05 MISTÉRIOS SEM SOLUÇÃO de O Senhor dos Anéis |» |

**Formato observado nos bombando** (do mosaico de frames e do título; [B]): Mordoze / Sleepless Rohirrim / VOICES OF ARDA / Lore der Ringe / Midnight Lorekeeper (GoT) / Somnaria = **vídeos longos de dormir (1–3,5 h)**, arte estática IA, voz calma. The Fellowship Geek / Tolkien's Legacy / Tolkien Reflections / Ranger of the Realms / Lord of the Rings Explained / Realms Unravelled / Sauron The White = **vídeos de 15–35 min**, narração + arte IA + páginas de livro/citações na tela, trocas de plano 3,6–8,7/min. Terres Oubliées / Godot s.t.r / Nibor / Mémoires de la TdM = **FR**, 28–85 min, ilustrações + texto; Nibor com apresentador em câmera + humor. The Sevenfold Sundering = shorts de 1–3 min (176 mil views em 1 dia de vida) [A].
Notas: Midnight Lorekeeper é Game of Thrones (só referência de formato "sleep lore"). The Fellowship Geek (criado 28/05/2026) tem 114 vídeos, 100 nos últimos 90 dias, inclui shorts; o outlier de 2,15 M é de 19 min [A].

---
## 3. Grandes canais de referência
Mesmas métricas (mediana dos últimos 20; top 5 na janela de 100 vídeos).

| Canal (país) | Inscritos | Vídeos | Canal criado / 1º vídeo (nos últimos 100) | Vídeos nos últimos 90 d | Mediana views últimos 20 (≥3 min) | Top 5 (views/duração/mês/título) |
|---|---|---|---|---|---|---|
| [Nerd of the Rings](https://www.youtube.com/channel/UCW0gH2G-cMKAEjEkI4YhnPA) (US) | 1.320.000 | 722 | 2020-01-15 / n/d (>100 vídeos) | 38 | 159.066 | 1996k/33min/2026-08 «Life of the Witch-king of Angmar | Tolkien Expla»; 1189k/238min/2026-04 «The Kingdoms of Men in Middle-earth | Tolkien Co»; 537k/166min/2026-07 «The Kingdoms of Elves in Middle-earth | Tolkien »; 464k/24min/2026-06 «Morgoth's Ring | Tolkien Explained»; 460k/29min/2026-07 «The Rings of Power Season 3 Teaser BREAKDOWN» |
| [In Deep Geek](https://www.youtube.com/channel/UCVg2AVe6eTCTVoWQ9AwrIHg) (GB) | 1.020.000 | 925 | 2016-11-22 / n/d (>100 vídeos) | 29 | 188.911 | 1320k/11min/2026-05 «Why not attack Mordor from the East?»; 1027k/10min/2026-09 «What did Bilbo do with all his Gold?»; 846k/12min/2026-11 «Who Were The Nazgûl Before They Became Wraiths?»; 778k/8min/2026-11 «What's so Special about Gundabad?»; 652k/9min/2026-10 «What's So Special About Weathertop?» |
| [Men of the West](https://www.youtube.com/channel/UCItHdUEqlpfvDlcCeyZwH6w) (US) | 386.000 | 608 | 2014-12-29 / n/d (>100 vídeos) | 20 | 20.825 | 224k/25min/2025-07 «Aragorn vs Jaime Lannister Debate | Proving Geor»; 122k/10min/2025-08 «Every Fellowship Member was a Noble/Rich (Except»; 83k/34min/2025-06 «Elves Ranked by Power (Using Lore) - Tier List (»; 80k/10min/2025-07 «Why Did the Balrog (Durin's Bane) Stay in Moria?»; 78k/13min/2026-05 «Sauron's Surrender Terms at the Black Gate Expla» |
| [Darth Gandalf](https://www.youtube.com/channel/UCI_cJJ-biRbtG2-OEs2JPfQ) (AU) | 60.900 | 377 | 2019-04-01 / n/d (>100 vídeos) | 16 | 26.084 | 727k/11min/2025-11 «Why does Middle-earth feel so empty?»; 467k/12min/2025-09 «What if the Fellowship followed Aragorn's plan?»; 232k/9min/2025-10 «Five Ways You Can Simply Walk Into Mordor»; 141k/13min/2025-11 «The Iron Hills - The Longest Surviving Dwarf-Rea»; 115k/10min/2026-05 «What was Gandalf's actual plan to kill Smaug?» |
| [Wizards and Warriors](https://www.youtube.com/channel/UCwqY9GjXBdSYeUZiinbFXyQ) (CA) | 495.000 | 343 | 2021-06-15 / n/d (>100 vídeos) | 17 | 81.337 | 637k/55min/2026-01 «A Knight of the Seven Kingdoms - Full Story of D»; 461k/18min/2025-08 «How Orks Ruined Abaddon's War - The Worst Black »; 366k/19min/2026-03 «The Siege of Terra Begins - Warhammer 40k LORE D»; 331k/19min/2025-05 «Star Wars' Darkest War: The Yuuzhan Vong Invasio»; 235k/176min/2025-09 «Elder Scrolls Lore: All Races EXPLAINED - Comple» |
| [The Vile Eye](https://www.youtube.com/channel/UCxNlX8AUIh2nlLf4IL1DWzg) (US) | 1.000.000 | 392 | 2019-07-17 / n/d (>100 vídeos) | 14 | 132.618 | 572k/102min/2026-08 «Analyzing Evil: Animal Farm»; 568k/27min/2026-07 «Analyzing Evil: Obsession»; 461k/42min/2026-05 «Analyzing Evil: Homelander From The Boys»; 413k/23min/2026-11 «Analyzing Evil: Franklin. Michael. & Trevor From»; 310k/16min/2026-09 «Analyzing Evil: Buddy» |
| [The Broken Sword](https://www.youtube.com/channel/UCv7bt2mYkNRehF5uvKHEHVQ) (GB) | 285.000 | 616 | 2021-06-01 / n/d (>100 vídeos) | 14 | 82.531 | 1603k/12min/2026-09 «Everyone Gets Gandalf’s Magic Wrong.»; 446k/12min/2026-10 «What Was Saruman REALLY Breeding at Isengard?»; 356k/11min/2026-07 «Why Was Sauron Hiding In Mirkwood During The Hob»; 316k/9min/2025-10 «Did Sauron Really Know What Gandalf Was? | Middl»; 297k/10min/2025-12 «What Do The Wizards Colours REALLY Mean?» |
| [Jess of the Shire](https://www.youtube.com/channel/UCqBrzhj6ci7NdwTCK-YN2fA) (?) | 250.000 | 197 | 2021-12-10 / n/d (>100 vídeos) | 7 | 46.121 | 1337k/34min/2025-07 «The Silmarillion in 30(ish) Minutes»; 1018k/66min/2025-06 «Discworld: A Complete(ish) Guide»; 519k/224min/2026-04 «A Complete Guide to the Vampire Chronicles»; 435k/102min/2025-04 «How Discworld Changed Fantasy»; 432k/24min/2024-08 «What Did the Ring Actually Do??» |
| [Glaz](https://www.youtube.com/channel/UCOwuxI6Z3uLANkwER-ZPM5Q) (FR) | 121.000 | 28 | 2015-12-30 / 2016-02-26 | 0 | 380.516 | 1663k/13min/2019-05 «L'histoire de SAURON | J.R.R. TOLKIEN lore»; 853k/18min/2019-02 «MORGOTH | J.R.R TOLKIEN lore»; 712k/7min/2016-05 «Les races d'Orques | J.R.R. TOLKIEN lore»; 684k/11min/2018-08 «Les DRAGONS (Smaug. Glaurung. Ancalagon...) | J.»; 628k/10min/2018-06 «Les BALROGS | J.R.R TOLKIEN lore» |
| [Mythen aus Westernis](https://www.youtube.com/channel/UC0sD7NjEczsUeeqA74-aV6w) (DE) | 105.000 | 150 | 2018-01-04 / n/d (>100 vídeos) | 7 | 49.833 | 481k/11min/2022-05 «Warum wurde Saruman böse?»; 451k/9min/2022-01 «Warum die Zwerge nicht zu Nazgûl wurden!»; 378k/6min/2023-08 «Wer war der mächtigste Ork?»; 377k/10min/2021-10 «War Tom Bombadil mächtiger als Sauron?»; 368k/12min/2021-11 «Legolas - der stärkste der Gefährten» |
| [Nerd of the Rings Español](https://www.youtube.com/channel/UCmMs2gC2jJIeP22SdFaqcbg) (MX) | 82.100 | 228 | 2022-08-10 / n/d (>100 vídeos) | 22 | 21.558 | 180k/32min/2026-09 «La vida del Rey Brujo de Angmar | Tolkien explic»; 172k/238min/2026-05 «El Reino de los Hombres en la Tierra media | Com»; 127k/13min/2025-09 «Por qué Gandalf teme a Sauron | Tolkien explicad»; 118k/15min/2026-06 «¿Cuándo supo Gandalf que Bilbo tenía el Anillo Ú»; 80k/78min/2026-01 «Los reinos enanos de la Tierra Media [Recopilaci» |
| [Tolkien Untangled](https://www.youtube.com/channel/UCy_g32mFqxga8YMNhUKKl-Q) (GB) | 159.000 | 161 | 2020-02-12 / n/d (>100 vídeos) | 4 | 21.929 | 1281k/56min/2022-11 «Top Ten Middle-earth Misconceptions»; 1121k/58min/2022-05 «Top Ten Facts about the Wizards»; 913k/38min/2023-03 «Durin's Bane | The Balrog of Moria Explained»; 774k/35min/2022-04 «The One Ring: How Does it Work? | Middle-earth L»; 759k/15min/2025-11 «What About the Other Continents? | The Rest of T» |

**Outliers por canal de referência** [B]: Nerd of the Rings — "Life of the Witch-king" (2,0 M, 33 min), reuniões de 2,7–4 h ("Kingdoms of Men/Elves") com 0,5–1,2 M; Darth Gandalf (nosso modelo) — vídeos de **9–13 min** com 115–727 k: "Why does Middle-earth feel so empty?" 727 k, "What if the Fellowship followed Aragorn's plan?" 467 k, "Five Ways You Can Simply Walk Into Mordor" 232 k (**perguntas/hipóteses "e se", não biografias**); Glaz (FR, 121 mil inscritos, 28 vídeos, **parado desde 2019–2020**) — "L'histoire de SAURON" 1,66 M (13 min), "MORGOTH" 853 k, "Races d'Orques" 712 k, "Dragons" 684 k: vídeos curtos de biografia/espécie com mediana de 380 mil. Maiores em francês de lore Tolkien encontrados na busca: **Glaz (121 mil)**, **Nibor (82,7 mil)**, Fausthea (11 mil, shorts), Godot s.t.r (11,6 mil), Terres Oubliées (35,6 mil), Mémoires de la Terre du Milieu (24,7 mil, existe desde 2011), Absolute – Histoires Fantastiques (45 mil, geral). Nenhum canal FR de lore ultrapassa ~125 mil inscritos [B: só os encontrados em 55 buscas].
Em francês de gamers/cultura (não só Tolkien): Nzo (86 mil) e DATMAN (147 mil) têm milhões de views, fora do nicho.

---
## 4. Mergulho em 10 vídeos
Escolha: maiores outliers do item 2–3 com **5 em francês** (Godot, Terres Oubliées, Glaz, Nibor) + 6 em inglês. Todos baixados em 360p via proxy (em `~/cache/tmp`, fora do git). \* WPM = palavras da legenda automática ÷ minutos totais [B]. \*\* Trocas/min = `ffmpeg select='gt(scene,0.3)'`; **crossfades/zoom lento não contam**, vídeos de imagem estática marcam ~0 [B]. Heatmap = "most replayed" do yt-dlp (valor 1,0 = trecho mais reassistido; últimos segundos costumam ser tela final).

| Vídeo (id) | Canal | Views | Duração | WPM* | Trocas/min** | Padrão de título | Promessa → segundo em que é paga | Heatmap: picos (valor) / vales |
|---|---|---|---|---|---|---|---|---|
| [Tom Bombadil Is the Most Dangerous Being in Middle Eart](https://youtu.be/xXr4rg6cA_E) | The Fellowship Geek | 2,154,720 | 19:00 | 184 | 8.7 | superlativo ("Most Dangerous") | 0:00–0:55 (cena do anel) · tese final 15:46 | picos 2:39, 5:08, 8:56, 11:13, 16:21 (0.46, 0.92, 0.73, 0.84, 1.0) / vales 1:08, 3:02, 3:13 |
| [What Happened to Radagast After the Ring Was Destroyed?](https://youtu.be/JfPzfnaItB8) | The Fellowship Geek | 291,462 | 19:32 | 177 | 7.3 | pergunta + "after the Ring was destroyed" | pergunta no 0:00; resposta 15:47 (cap. "Where Did Radagast Go?") | picos 6:15, 9:58, 14:04, 17:00, 17:12 (1.0, 0.71, 0.66, 0.54, 0.56) / vales 18:46, 18:57, 19:09 |
| [The Terrifying Truth of Sauron's Fate After Mount Doom](https://youtu.be/MkfL9w5zZ20) | Tolkien's Legacy | 495,919 | 19:58 | 138 | 6.1 | "Truth" + "Fate After Mount Doom" | virada 0:35 ("Sauron died. But that is a comfortable lie"); resposta 9:18 ("What Was Left of Sauron") | picos 3:35, 6:11, 9:47, 12:22, 17:46 (0.39, 1.0, 0.55, 0.59, 0.62) / vales 0:35, 0:47, 8:35 |
| [10 Creatures That Terrified Middle-Earth](https://youtu.be/zQiHFZX0__E) | Tolkien Reflections | 759,463 | 22:00 | 149 | 8.6 | lista ("10 Creatures") + "terrified" | 1:23 (1ª criatura); promessa "Sauron nem top 5" no 0:50; Morgoth fecha 19:14 | picos 6:36, 9:14, 11:13, 12:32, 19:08 (1.0, 0.65, 0.71, 0.79, 0.73) / vales 0:39, 21:33, 21:46 |
| [Sauron's Peace Terms Were Shockingly Reasonable](https://youtu.be/uGTH4QlQZmU) | Realms Unravelled | 885,922 | 19:37 | 174 | 3.6 | "Shockingly Reasonable" (tese contrária) | cena do Mouth of Sauron 0:00–1:00; os termos de paz são detalhados a partir de ~3:08 | picos 5:06, 5:41, 7:03, 11:46, 17:03 (0.43, 0.51, 0.29, 1.0, 0.41) / vales 16:05, 19:01, 19:13 |
| [What's Inside Minas Morgul?](https://youtu.be/gxQfVIOdVD8) | Campfire Dúnedain | 605,483 | 31:20 | 170 | 0.3 | pergunta "What's Inside…?" (tour) | pago em capítulos: 0:41 → 27:59 (9 capítulos por lugar) | picos 0:00, 10:20, 16:17, 25:22, 27:53 (0.68, 0.81, 1.0, 0.84, 0.87) / vales 29:46, 30:04, 30:23 |
| [La véritable histoire de SAURON ( lore complet )](https://youtu.be/wmHR9SFXO4I) | Godot s.t.r | 631,556 | 33:08 | 236 | 4.9 | "La véritable histoire" + "lore complet" | Cap. I 0:43 → IV 23:31 (cronologia pelas Eras) | picos 3:58, 11:16, 11:36, 23:12, 23:32 (0.6, 0.71, 1.0, 0.69, 0.66) / vales 31:29, 32:09, 32:29 |
| [Qu'est-Il Arrivé à Sauron Après La Destruction De L' An](https://youtu.be/wpms4nPyCsc) | Terres Oubliées | 341,848 | 37:58 | 165 | 0.5 | pergunta FR "Qu'est-il arrivé… après…" | 1:42 (esprit immortel); "persistance de l'esprit" 28:18; tese paga só no último terço | picos 0:00, 3:47, 18:36, 18:59, 30:45 (0.5, 0.5, 1.0, 0.68, 0.51) / vales 1:08, 3:02, 12:31 |
| [L'histoire de SAURON | J.R.R. TOLKIEN lore](https://youtu.be/iBTuGo8RVUE) | Glaz | 1,662,652 | 13:30 | 162 | 0.0 | "L'histoire de X | J.R.R. TOLKIEN lore" | biografia linear 0:00–13:30, sem capítulos | picos 0:00, 0:16, 0:24, 7:34, 13:22 (0.86, 0.98, 0.93, 0.69, 1.0) / vales 12:26, 12:34, 13:14 |
| [Pourquoi Sauron est une (grosse) victime](https://youtu.be/DjbWUmiKDTU) | Nibor | 916,299 | 29:03 | 218 | 4.6 | "Pourquoi X est une (grosse) victime" (tese+humor) | tese dita no 0:00; capítulo "Victime ou pas ?" 28:02 | picos 0:00, 1:09, 1:27, 1:44, 25:52 (0.75, 0.95, 1.0, 0.96, 0.74) / vales 27:54, 28:11, 28:29 |

### 4.1 O que aparece na tela (frames em `dados/frames/<id>.jpg`) [B: inspeção visual de 8 quadros por vídeo]
| Vídeo | Visual predominante |
|---|---|
| Fellowship Geek (Bombadil, Radagast) | arte IA/ilustrada estilizada por cena, páginas de livro com citação em tela, marca d'água de logo, zoom lento; 7–9 trocas/min |
| Tolkien's Legacy | pinturas IA sombrias, objetos (anel, livro, pergaminho), título de capítulo sobreposto; 6 trocas/min |
| Tolkien Reflections | ilustrações IA por criatura, capítulo por criatura; 8,6/min |
| Realms Unravelled | arte pintada estilo aquarela/IA + páginas de texto do livro; 3,6/min |
| Campfire Dúnedain | arte verde de Minas Morgul, ambiência, capítulos numerados com emblema; **0,3 trocas/min** (quase estático) |
| Terres Oubliées (FR) | arte IA com poucos cortes; **0,5/min** |
| Godot s.t.r (FR) | ilustrações de fãs + **citações do livro em tela (máquina de escrever)**; 4,9/min |
| Glaz (FR) | fan art com crédito do artista + mapas do livro + lista de ilustradores; **0 cortes** (fade) |
| Nibor (FR) | **apresentador em câmera** + arte IA + atores/figuras; 4,6/min |
| Thumbs | **vários usam imagens de atores/filme** (Nibor: Sauron + rosto de homem; Godot: Sauron/Annatar louro de aparência de ator ou série; Radagast: foto do personagem do filme) [B, origem exata das imagens não verificada]; outros: pintura IA com 2–4 palavras (≤ 4 palavras) em fonte grande |

### 4.2 Hooks literais lado a lado
(Frases em francês via legenda automática com erros: "saon" = Sauron, "Mirador" = Mordor.)

| Vídeo | Hook literal (primeiros 60 s, legenda automática; FR com erros de ASR) |
|---|---|
| The Fellowship Geek · Tom Bombadil Is the Most Dangerous Being | What do you call a being the one ring cannot touch? Sauron's ring bent kings, [music] broke Boromir, and frightened Gandalf himself. Tom Bombadil put it on his little finger and laughed. He did not vanish. He did not feel its pull. He spun it in the air, made it disappear, and handed it back as if it were a toy. And when Frodo slipped it on to test him, Tom looked [music] straight at the invisible hobbit and told him to come back and sit down. Peter Jackson cut him from the films entirely, and most fans remember him as the singing man in yellow boots, an odd [music] detour before the real stor |
| The Fellowship Geek · What Happened to Radagast After the Ring | When the ring was destroyed, Gandalf sailed into the west [music] and Saruman's spirit was blown away on the wind. But the third wizard of the west, Radagast the Brown, simply disappears. So, what happened to him? Tolkien never wrote a single scene for him after the War of the Ring. He's not at the Field of Cormallen, not at the crowning of Aragorn, and not on the key at the Grey Havens. The [music] last time anyone in The Lord of the Rings goes looking for him, they find his house empty. If you only know the films, you might not even know he's in the story at all. [music] The Lord of the Ring |
| Tolkien's Legacy · The Terrifying Truth of Sauron's Fate Af | The mountain explodes. The ground of Mordor cracks like shattered glass. Towers fall. The eye, that vertical flame, that pupil of pure hate, blinks, trembles, and vanishes. The movies gave us that moment, [music] that glorious catharsis. And for decades, billions of people left the theater with [music] the exact same certainty etched into their minds. Sauron died. But that is [music] a comfortable lie. And Tolkien was never an author of comfort. Because if you have read his letters, if you have dug deep into the [music] texts he never meant to publish, if you have stopped to ask, wait, what ex |
| Tolkien Reflections · 10 Creatures That Terrified Middle-Earth | Middle Earth is incredible, like genuinely one of the most detailed, most thought-through fictional worlds ever created. The history, the languages, the mythology, the man spent decades building this thing. And when you're watching the films for the first time, it just feels like this grand epic adventure. Heroes, dark lords, magic rings. Classic stuff. But here's the thing nobody tells you before you go deep on the lore. Sauron is not even close to the most terrifying thing in this world. Like not even top five. And I say that as someone who spent years thinking the Eye of Mordor was the peak |
| Realms Unravelled · Sauron's Peace Terms Were Shockingly Rea | From out of the black gate of Mordor, where the ash-choked winds hissed across the barren earth, there came forth a rider, the Mouth of Sauron, the Dark Lord's herald. Every word that passed his lips dripped with scorn. He mocked Aragorn openly, sneered at Gandalf, and spoke to the captains of the West as though they were beggars at the door. Then, with deliberate malice, he revealed the tokens of Frodo Baggins, his grey cloak, his Elven brooch, and worst of all, the small shirt of mithril that had been gifted to him by Bilbo. Yet, for all his arrogance and cruelty, the peace offer that he bor |
| Campfire Dúnedain · What's Inside Minas Morgul? | Minus Morgal, once the radiant Minus Eithil, is one of the darkest and most haunting locations in Middle Earth. This fortress, nestled in the Morgal Veil on Mordor's western border, was for centuries the stronghold of the ring wraiths and their servants. Tolken's cannon gives only glimpses of its appearance, but those few details paint a chilling picture. A corpse-lit citadel emanating dread filled with sorcery and decay. In this deep dive, we'll explore what might have been inside Minus Morgle, starting with known lore and gradually venturing into logical speculation. Each section will examin |
| Godot s.t.r · La véritable histoire de SAURON ( lore c | dans tous les grands mythes il y a un univers cohérent des protagonistes attachants et surtout un antagoniste fort qui représente un challenge donc quand les héros sont des petit obit qui vivent d'amour de bière et de six repas par jour quoi de mieux qu'un méchant super méchant et super cruel c'est comme ça que John Ronald rouell tolken a imaginé son Ron un personnage super dark qui porte une armure noire à pointe qui vit dans les flammes d'un volcan et qui n'hésite pas à sacrifier un très grand nombre de vies pour atteindre ses objectifs ce qui explique son nom qui signifie le détestable en h |
| Terres Oubliées · Qu'est-Il Arrivé à Sauron Après La Destr | [Applaudissements] c'était une guerre pour le contrôle de l'avenir de ce monde opposant les peuples libres aux armées de saoron le Seigneur Ténébreux qui cherchait à plonger le monde dans les ténèbres éternelles la Guerre de l'Anneau représente l'apogé du conflit épique qui a façonné la destinée de la Terre du Milieu ce conflit titanesque opposant les forces du bien et du mal a rassemblé des personnages emblématiques des royaumes anciens et des créatures mythiques dans une lutte désespérée pour la survie la guerre s'est déroulée à travers les vastes étendues de la terre du milieu des collines  |
| Glaz · L'histoire de SAURON | J.R.R. TOLKIEN lo | [Musique] où jadis il lui sauront le maya que les sinndar de belles et riant d' appeler rgo record le détester le plus grand des serviteurs de mails corps était à l'origine un des mayas au lait et les récits de ce peuple raconte sa grandeur au commencement du monde puis il suivit melkor dans le mal et devint son fidèle lieutenant il prit part au complot aux trahisons et autre ruse et fut moins mauvais que melkor que dans le sens où il en resservir un autre pendant un temps on le connaît d'abord pour avoir été un grand sorcier mettre des ombres et des fantômes seigneur des loups garous il prit  |
| Nibor · Pourquoi Sauron est une (grosse) victime | mais en fait saon c'est une grosse victime quand j'ai vu la dobe des anneaux de pouvoir là ça m'a fait me questionner sur l'histoire de saon est-ce que les scénaristes ont fait n'importe quoi ou alors est-ce qu'ils ont respecté l'histoire du Seigneur des Ténèbres parce que d'un côté j'ai le souvenir de mes lectures et de la trilogie de Jackson dans laquelle saon c'est le méchant badass bon il ressemble à mirador la plupart du temps mais il est badasse quand même mais de l'autre côté j'ai cette nouvelle image de saoron vous savez ce petit fragile là le gars qui a failli se noyer dans les unutre |

### 4.3 Esqueletos (capítulos publicados pelo autor, mm:ss) [A]
- **Bombadil (19:00):** 0:00 O anel que não o toca · 1:26 Quem é Bombadil · 5:12 Mestre da Velha Floresta · 8:39 O Anel não tem poder sobre ele · 10:50 Por que não dar o Anel a ele? · 13:51 O que ele é, de fato? · 15:46 O perigo de nada querer. Loop: "o que ele é?" aberto em 1:26, respondido 13:51–15:46. Pico de replay 16:21.
- **Radagast (19:33):** 0:00 O mago que sumiu · 1:17 Aiwendil · 3:42 O eremita de Rhosgobel · 6:08 O recado a Bree (pico 6:15 = 1,0) · 9:52 Radagast não estava lá · 12:59 O mago que falhou · 15:47 Para onde Radagast foi?
- **Sauron's Fate (19:58):** 0:00 O final confortável · 1:22 O que Sauron era (espírito e veste) · 3:11 Annatar · 5:05 O Anel cai · 6:32 A Sombra e o Grande Vento (pico 6:11) · 9:18 O que restou · 13:16 Por que os Poderes não o acabam · 16:07 Desfeito pelo próprio plano · 18:58 O que foi dos orques. **Fecho abre o vídeo seguinte ("orcs")**.
- **10 Creatures (22:00):** lista de 10, do mais fraco ao mais terrível, com Morgoth em 19:14; pico 6:36 (Smaug/Durin's Bane).
- **Minas Morgul (31:20):** tour por lugares: cidade lunar → ponte e portões → pátios → torre → armarias → masmorras → terrores → fé. Tudo em capítulos de 3–6 min, ambientação.
- **Godot (33:09, FR):** Intro 0:00 · I Mairon 0:43 · II Primeiro Âge 4:14 · III Segundo Âge 11:39 (pico 11:36) · IV Terceiro Âge 23:31 — cronológico por Eras.
- **Terres Oubliées (37:58, FR):** Introdução 0:00 · esprit immortel 1:42 · allégeance 8:23 · formes physiques 9:54 · Melkor 15:26 · parallèle Sauron/Melkor 18:41 (pico 18:36) · persistance de l'esprit 28:18 · vide 33:14 · reflexão final 37:15.
- **Nibor (29:04, FR):** 13 capítulos curtos com títulos de piada; tese "victime" a cada 2–4 min; pico de replay nos 1:09–1:44 (humor) e 25:52.
- **Glaz (13:30, FR):** biografia linear, sem capítulos; fade/estático; pico de replay no início (0:16) e no fim.
- CTA: Godot só em 32:48 ("abonner"); Fellowship Geek, Legacy, Nibor não têm CTA verbal explícito nos primeiros minutos (busca por "subscribe/abonn" nos transcritos) [B].

**Padrão de retenção (heatmap)** [B]: em quase todos os vídeos o replay é **baixo no início (0,0–0,2 nos primeiros 30 s, exceto Nibor/Glaz/Campfire que começam em 0,7–0,86 por serem "intro" reassistida)** e tem **1 pico dominante no meio (6:11–6:36 nos de 19–22 min; 11:36 no Godot; 16:17 no Campfire)**; os vales (0,0) são os últimos 60 s (tela final). Os vales de 3:02–3:13 (Bombadil) e 0:35–0:47 (Legacy) são trechos de menor replay; o heatmap não mede saída de espectadores.

### 4.4 Promessa título/thumb × segundo em que é paga — ver coluna da tabela 4 (valores acima).

---
## 5. Padrões de embalagem
**Mosaico das 10 thumbs analisadas:** `dados/mosaico-thumbs-mergulho.jpg`. Padrões visuais [B]: (a) **rosto/figura-ator + 2–3 palavras** (Nibor, Glaz, Radagast); (b) **pintura IA dramática + pergunta curta** ("WHERE DID HE GO?", "WHAT IS THIS?", "QU'EST-IL DEVENU ?"); (c) **tese de 3–4 palavras sobre a figura** ("SAURON'S FATE IS PURE HORROR", "HE IS NOT HARMLESS", "QUITE A REASONABLE GUY ↗"); (d) **só nome** ("SAURON", em fundo escuro). Todas com ≤ 4 palavras, contraste alto, sem texto pequeno.

**Padrões de título** (1.853 vídeos ≥ 5 min publicados desde 01/01/2025 de 34 canais de LOTR/Tolkien da coleta; regex em `dados/padroes-saturacao.txt`; uma mesma linha pode contar em vários padrões) [B]:
| Padrão | n | Views médias | Mediana | % > 100 mil |
|---|---|---|---|---|
| (todos) | 1.853 | 73.488 | 23.457 | 20% |
| "complete / entire / full / lore complet" | 109 | **113.747** | **43.133** | **30%** |
| "explained / expliqué" | 222 | 83.698 | 24.276 | 25% |
| pergunta (?, Why/What/Pourquoi/Que) | 546 | 80.326 | 20.874 | 22% |
| lista / número / "every" | 229 | 82.186 | 28.542 | 21% |
| superlativo (most/deadliest/plus…) | 89 | 87.697 | 22.571 | 16% |
| "truth / real / hidden / never told" | 120 | 75.693 | 19.569 | 18% |
| after / fate / what happened to | 80 | 79.255 | 25.336 | 21% |
| sleep / dormir / ambience | 83 | 36.334 | 9.002 | 8% |
| Sauron/Morgoth no título | 260 | 75.889 | 24.566 | 19% |

**Temas nos 363 outliers ≥ 100 mil** (n por tema; mediana de views de **todos** os vídeos do tema) [B]: Anel(s) 51 (mediana 14 k) · Sauron 38 (24,6 k) · Gandalf/Istari/magos/Bombadil 28 (14,4 k) · Silmarillion/Primeira Era 17 (28,3 k) · Elfos 16 (24,2 k) · Nazgûl/Witch-king 15 (29,8 k) · Orques/criaturas/dragões 15 (23,6 k) · Morgoth 14 (27,6 k) · Balrog 13 (19,8 k) · Depois do Anel/"fate" 13 (25,4 k) · Aragorn/Gondor/Rohan 13 (12,2 k) · Anões/Moria 9 (13,9 k) · **Cidades/lugares 9 de 28 vídeos (mediana 42,9 k, a maior do quadro)** · **Númenor 2 de 23 (mediana 7,3 k, a menor)**.

**Saturação fr × en** (`ytsearch40` por tema; vídeos ≥ 5 min; ">100k" = resultados com mais de 100 mil views; mediana de views dos resultados) [B: busca ranqueada, não censo]:
| Tema | FR: >100k / >1M / mediana / canais | EN: >100k / >1M / mediana / canais |
|---|---|---|
| Nazgûl | 26 / 9 / 299 k / 24 | 29 / 14 / 582 k / 19 |
| Gandalf/Istari | 22 / 5 / 153 k / 25 | 26 / 9 / 455 k / 24 |
| Balrog | 19 / 6 / 123 k / 25 | 24 / 10 / 250 k / 19 |
| Morgoth | 20 / 10 / 106 k / 29 | 29 / 12 / 453 k / 19 |
| Saruman | 18 / 3 / 75 k / 27 | 27 / 10 / 372 k / 19 |
| Gondolin | 17 / 2 / 55 k / 26 | 20 / 7 / 193 k / 24 |
| Anneaux de pouvoir | 11 / 1 / 73 k / 21 | 32 / 14 / 397 k / 21 |
| Elfos | 9 / 1 / 46 k / 31 | 32 / 10 / 483 k / 16 |
| Númenor | 11 / 1 / 23 k / 31 | 20 / 6 / 102 k / 24 |
| Silmarillion | 10 / 2 / 23 k / 23 | 22 / 10 / 198 k / 27 |
| Orques | 11 / 0 / 22 k / 19 | 20 / 6 / 110 k / 22 |
| Cidades da TdM | 9 / 1 / 27 k / 32 | 20 / 8 / 96 k / 24 |
| "O que aconteceu depois do Anel" | **1 / 0 / 2,5 k / 12 (só 14 resultados ≥ 5 min)** | **23 / 9 / 199 k / 24 (40)** |
| Sauron | **dado inválido** (busca FR devolveu 1 canal sem views) | 31 / 15 / 475 k / 20 |
Leitura de dados apenas: em quase todos os temas a busca em inglês tem **3–10× a mediana** e mais vídeos >100 mil que a francesa; a busca FR "o que aconteceu depois" teve só 14 vídeos ≥ 5 min.
Resultados FR >100 mil mais recentes no tema Sauron: Terres Oubliées (342 k, 2024), Godot (632 k, 2024), Nibor (916 k, 2024); Glaz (1,66 M, 2019) [A].

---
## 6. Nosso 001 lado a lado com os mergulhos
| Métrica | Nosso 001 | Mediana dos 10 mergulhos | Faixa |
|---|---|---|---|
| Duração | 8:19 | ~21 min | 13:30 – 37:58 |
| WPM | ~145 [B] | ~172 | 138 – 236 |
| Trocas de plano / min (detecção) | 12,7 planos/min (por projeto, não detecção) | 4,75 | 0 – 8,7 |
| Título | pergunta sobre cidades, sem vilão nem Anel | 6 de 10 citam Sauron; 3 de 10 com "?" | — |
| Thumb | pintura + 2 linhas ("LA PLUS GRANDE VILLE ?") | pintura IA/ator + 2–4 palavras | — |
| Hook | familiar → virada → pergunta → loop | tese/cena imediata (Bombadil, Mouth of Sauron) ou tese "comfortable lie" | — |
| Capítulos | 6 (fora de ordem) | 5–13, ordem correta | — |
| Voz | Kokoro robótica | humana/TTS natural (não verificado por canal) [C] | — |
| Views em 33 dias | 69 (88% inscritos) | 291 k–2,15 M | — |
| Idade/inscritos do canal | 291 | 3 k – 121 k (excl. Fellowship Geek: 8,3 k) | — |

## Limites e lacunas
- CTR/impressões de concorrentes: **inacessíveis**. Inscritos de concorrentes: contagem pública arredondada pela API.
- Top 5 por canal só dentro dos 100 últimos vídeos (canais com >100 vídeos podem ter hits antigos fora da janela).
- A busca por "bombando" depende de resultados de search ordenados por relevância (viés de popularidade); canais minúsculos sem busca não aparecem.
- Sem Whisper: transcrições = legendas automáticas do YouTube (FR com erros de nomes).
- Não foram baixadas/medidas as sessões de 1–3,5 h (Mordoze, Sleepless Rohirrim) além de metadados e título.
- Impressões do 001 duplicadas entre duas fontes do banco (basic e combined); usei 293 (uma fonte) como valor.
