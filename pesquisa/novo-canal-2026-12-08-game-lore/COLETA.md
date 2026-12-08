# COLETA: nicho "história completa de personagem/franquia de game" (08/12/2026)
Só números e arquivos brutos, sem conclusão (a análise é de outro job). Custo pago: US$ 0 (Data API ≈ 500 un.; yt-dlp via WARP).

## Arquivos
| arquivo | conteúdo |
|---|---|
| `canais.csv` | 50 canais (en 19, es 8, pt 8, fr 7, de 8): inscritos, nº de vídeos, 1º vídeo, views totais, vídeos em 12 m, por mês, mediana das últimas 10 views (longos), VPH mediano dos 5 últimos, outliers ≥ 3× |
| `videos.csv` | 272 vídeos de game (até 60 por idioma: en 60, es 44, pt 60, fr 48, de 60), 12 m: views, VPH, duração, data, ×mediana do canal, jogo/franquia (regex), tipo (personagem/jogo, franquia/lore, elenco) |
| `videos_canais_12m.csv` | 747 vídeos longos dos 50 canais (12 m) antes do filtro de game |
| `saturacao_franquia_idioma.csv` | franquia × idioma: nº de vídeos "entire/complete/explained/timeline" e maior view |
| `titulos.md`, `autocomplete.json` | estatística de títulos por idioma; autocomplete YouTube (hl por idioma, 08/12) |
| `thumbs/` + `thumbs.md` | mosaicos por idioma (49 thumbs) e padrões visuais |
| `visual/<id>/`, `visual/NOTAS.md` | 3 vídeos: cortes, contact sheets, quadros, 3 clipes de 8 s cada; frame sheet de 2 referências |
| `transcricoes/` | legenda automática de 13 vídeos (3 do pedido + 10 maiores; ids em `videos.csv`) |
| `direitos.json`, `comentarios_filtrados.json` | descrição/licença/avisos de 34 vídeos; comentários filtrados de 3 vídeos |
| `en/ es/ pt/ fr/ de/` | busca bruta (yt-dlp) e `refs.csv` por idioma (medianas reais) |
| `scripts/` | scripts usados (reprodutível) |

## Story of X (`UCpYlbN5NYXLT6TXxuLAef5A`)
- 1.460 inscritos, 3 vídeos, 1º vídeo 27/11/2026. Mediana das últimas 10 views: 190.257.
- Vídeos: *Story of Niko Bellic in 12 Minutes* (27/11) **291.028** views (719 s; 1.102× a mediana do canal); *The ENTIRE Story of Agent 47 | HITMAN* (02/12) **89.484** views em 6 dias (661 s; 35 planos no 1º min; 127 cortes; 11,6 planos/min); o 3º vídeo é < 3 min (filtrado como não-longo, provavelmente short).
- Descrição do Agent 47: "fan-made animated retelling… not affiliated with IO Interactive". Hook = cena do funeral (final) → volta ao início; capítulos "PROLOGUE/CHAPTER I"; marca d'água no canto.
- Thumb: "AGE 0 | HITMAN" (split bebê no tubo × adulto), mesma fórmula do Born in Lore ("AGE 0 | GOD KILLER", 1,66 M views, canal de 13 vídeos, 1º em 28/10/2026).

## Números principais
- **Canais pequenos/novos com outlier (en):** Born in Lore 72,2 k inscr., 13 vídeos, mediana 721 k; KinoMakesSense 35,5 k, 11 vídeos desde 07/2026, mediana 216 k (God of War pt.1 1,71 M = 667× a mediana de 12 m; pt.3 157 k); Arcyst 3,98 k inscr., 5 vídeos, *Every GOD OF WAR explained in under 30 min* 1,17 M (295×); JarGames 26 k inscr., 34 vídeos desde 01/2026 (média da série "The ENTIRE Story of X in N minutes", 15 outliers ≥ 3×; GTA 1,30 M, AC 584 k, Elder Scrolls 510 k, Zelda 442 k, 40–110 min); TheStoryofGames 10,6 k; Lore Speedrun (66 inscr., 90 vídeos, "The Entire Story of Hitman: Contracts/Absolution", 21–39 views).
- **Grandes (en):** NeddyTheNoodle 332 k (mediana 584 k; "STORY EXPLAINED"), Gaming Harry 566 k (mediana 240 k; vídeos 1,5–5 h "ENTIRE X Story… So Far…"), Gingy 530 k (mediana 294 k).
- **es:** ENMINUTOS 3,81 M (183 outliers; "EN MINUTOS"), Creepy Squad 220 k (Poppy Playtime 3,0 M), Cultura VJ 653 k, IamZarok 128 k (RE 855 k), sotfer 40 k (RE 257 k), LABRA SAN 139 k.
- **pt:** Terrorizando 1,83 M (Poppy Playtime 5: 634 k), Nerd All Stars 743 k, Um Cara que Analisa 164 k (Dark Souls 484 k, Silksong, God of War), Porão do OrdJogos 198 k (God of War 252 k), Clark Games 45,8 k inscr. com 14 vídeos desde 09/2026 (God of War 334 k, GTA 502 k).
- **fr:** Mont Corvo (One Piece 965 k), Mush 347 k, Exitium 111 k (Gears 495 k), Nzo 86 k (65 vídeos, 472 k), Nibor 83 k (26 vídeos, 256 k), Alex HDH 78 k (RE 499 k, Kingdom Hearts).
- **de:** Xander 57,8 k (RE 76 k; Silent Hill 64 k), MadMars 35 k (God of War 178 k/83 k), Amemos 60 k (Elder Scrolls 70 k), Game Two/GameStar (GTA 284 k, Mephisto 265 k). Maiores views de de ficam 4–10× abaixo de en/es/pt.
- **Saturação (franquia × idioma, `saturacao_franquia_idioma.csv`; só vídeos coletados):** Resident Evil en 24 / es 3 / pt 1 / fr 0 / de 12; God of War en 9 / es 2 / pt 4 / fr 0 / de 0; GTA en 19 / es 2 / pt 2 / fr 1 / de 2; Poppy Playtime en 2 / pt 9; Hitman en 7 / es 1 (filme) / pt 0 / fr 0 / de 0; Zelda en 3 e zero nos outros; Halo en 6, zero nos outros; Fallout en 8 / es 2 / de 2; Kingdom Hearts fr 4. Vídeos "Agent 47/Hitman" em en no período: JarGames 49 min (17 k views), Gaming Harry (2023, 4,7 M, fora da janela), Lore Speedrun (2 de 4), OBOT pt (2025, 176), Story of X (89 k).
- Autocomplete: ver `autocomplete.json`. Jogos sugeridos por idioma — en: god of war, kingdom hearts, silent hill, zelda, control, hollow knight, half life, warframe, elden ring, dark souls, genshin, outlast, fnaf; es: god of war, fortnite, fnaf, resident evil, deltarune, poppy playtime, mortal kombat; pt: fnaf, resident evil, god of war, zelda, mortal kombat, devil may cry, elden ring, hollow knight; fr: god of war, kingdom hearts, resident evil, fortnite, fnaf, kratos; de: star wars, poppy playtime, fnaf, resident evil, halo, assassin's creed, wow. "the entire story of hitman" sugere só "the entire story of hitman · assassin's creed · hitman lore explained".
- Títulos (`titulos.md`): en mediana 50 car.; es 65; "ENTIRE/COMPLETE/Full story", "in N minutes..", "Explained", "Lore" dominam.

## Direitos
- Story of X: arte própria (animação vetorial); aviso de fan-made, sem gameplay/cinematic visíveis nos 90 s iniciais. KinoMakesSense: contorno "desenhado à mão", IA só em coloração de alguns fundos (declarado). Born in Lore: "todas as ilustrações, animação e música originais"; comentários perguntam "is this AI?". JarGames/Gaming Harry/NeddyTheNoodle/Arcyst: descrições sem aviso de direitos; Arcyst usa cinematics/gameplay oficiais; Neddy usa filmagens/CGI de terceiros (watermarks de outros criadores nos frames), thumbs com render oficial.
- Todos os 34 vídeos checados: licença "youtube padrão", sem restrição regional na Data API. Nenhum comentário dos 3 vídeos sobre claim/strike/desmonetização (amostra de 30/150/150 comentários; `comentarios_filtrados.json`). Não verificado: vídeos removidos ou claims reais (inacessíveis sem o Studio dos canais). A API de comentários (commentThreads) deu 403 com o token do repo; usei yt-dlp.
- Central de Ajuda (lidas em 08/12/2026): política de monetização, conteúdo reutilizado e "inauthentic content": https://support.google.com/youtube/answer/1311392 (reused content: comentário, clipes, compilações, reações; separada do copyright; "inauthentic/repetitive or mass-produced" inelegível); fair use e crédito não bastam ("all rights go to…" não transforma cópia): https://support.google.com/youtube/answer/9783148; claims de copyright (bloqueio, monetização pelo dono, restrição de plataforma): https://support.google.com/youtube/answer/6013276. Não consegui localizar nesta coleta a página específica de "conteúdo de videogame" (fica para o job de análise).

## Limites desta coleta
- Busca por `yt-dlp ytsearch` (25 resultados por termo, 4–8 termos por idioma): amostra, não censo; o mapa de saturação só cobre vídeos achados e os dos 50 canais. Idioma do canal definido pelo termo de busca (corrigido à mão para Born in Lore/Story of X/Kino).
- Franquia/tipo por regex de título (erra em vídeos sem o nome do jogo; `jogo_franquia` vazio = não mapeado).
- Transcrições = legenda automática do YouTube (tempos em m:ss). VPH = views / horas desde a publicação (médias, não curva).
- Thumbs: "40 maiores" = 16 en (+Story of X) e 8 por outro idioma (49), por menos vídeos com views altas fora de en.
- 20 quadros: uniformes, sem classificação por tipo de plano. Pasta de saída ≈ 9 MB; vídeos baixados ficaram em `$TMPDIR` e foram apagados.
