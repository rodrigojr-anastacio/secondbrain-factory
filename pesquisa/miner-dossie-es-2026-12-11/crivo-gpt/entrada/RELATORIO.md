# Dossier en Minutos (`dossie-es`) · mineração · RELATÓRIO (11/12/2026)

Base: coleta em `COLETA.md` (1.232 vídeos vistos, 5.996 vídeos de 40 canais em 12 m, 20 assistidos, 4 rodadas de home, 13 fichas) + Parte A (`nossos-*.csv`, Studio/Analytics). Legenda: **[O]** observado (id, número) · **[I]** inferência · **Hipótese**. "×med" = views ÷ mediana do canal.

## Resumo em 4 linhas
- **[O]** O canal não "cai": ele viveu de 1 onda. Cosa Nostra + KGB + SS = ~74 mil das ~88 mil views. Quando a onda acabou (semana de 30/11), os vídeos novos não seguraram nada.
- **[O]** Os vídeos novos **recebem impressões** (4–8 mil cada em 7 dias, mais que Templarios/MI6), mas **perdem o teste**: CTR 1,1–2,9% (antes 3–4,6%) e retenção aos 60 s **55–63%** (antes **76–84%**).
- **Gargalo principal:** embalagem + 1º minuto dos vídeos desde 25/11 (o algoritmo testa e desiste). Certeza **média**: as duas quedas são claras, a causa de cada uma ainda não.
- **Lacuna estrutural** (certeza média-alta): no nicho em espanhol, 30–45 min rende **2,25× a mediana** do próprio canal (44% outliers); 12–20 min (o nosso) rende **0,93×** (23%). Todos os canais novos/pequenos que pegaram fazem 35–110 min. → **mudança → amostra**.

---

## 1. Diagnóstico do nosso canal (Parte A)

### 1.1 Curva semana a semana [O] (`nossos-tendencia.csv`)
| semana | views | impressões | CTR % | inscritos + | vídeos publ. |
|---|---|---|---|---|---|
| 02/11 | 249 | 6.218 | 2,32 | 2 | 3 |
| 09/11 | 636 | 2.303 | 4,43 | 1 | 5 |
| 16/11 | **31.957** | 96.207 | 4,02 | 137 | 4 |
| 23/11 | **48.320** | 191.100 | 3,44 | 138 | 5 |
| 30/11 | 5.671 | 33.900 | 3,34 | 19 | 5 |
| 07/12 (parcial) | 382 | 10.879 | 2,56 | 2 | 2 |

**Quem marca a subida e a queda** (`nossos-videos-curva-semanal.csv`, views por semana de vida):
- Subida: **Cosa Nostra** `gmA0LkJqf_U` (sem2 14.271, sem3 **34.705**, sem4 1.097), **KGB** `I_ehrH5Yrak` (sem2 12.447), **SS** `KxSpEtRs_h0` (sem2 6.923). As três morrem na 4ª semana. A queda de 30/11 é o **fim dessa onda**, não um castigo ao canal.
- Queda sem reposição: a partir de **Medellín** `XYhZGpBGjQ0` (18/11) nenhum vídeo passou de 1.100 views. Pior trecho: **Yakuza** (2 uploads, `Donlim7AJMg` e `1TwfmhQiMY8`), **ODESSA** `F0q0ugmydSA` (67 views), **Capone** `gVFo1GQ38VM` (74), **Provenzano** `UShDJ0vGlgM` (55 no contador).

### 1.2 Vídeo a vídeo: os dois números que mudaram [O] (`nossos-videos.csv`)
| bloco | vídeos | CTR % | retenção aos 60 s | % média assistida | tráfego dominante |
|---|---|---|---|---|---|
| 04–23/11 (1–13) | CIA … Núremberg | 2,3–6,3 (mediana ~3,9) | **0,69–0,84** | **49–65%** | sugeridos 50–90% (vizinho da Cosa Nostra) |
| 25/11–09/12 (14–24) | Yakuza … Provenzano | **0,96–4,8** (mediana ~2,0) | **0,46–0,68** | **26–39%** | **navegação/home 52–92%** |

Exemplos: Yakuza `Donlim7AJMg` CTR 0,96%, 60 s = 0,46, 26% assistido; GRU `7fvdCeXaag0` 2,53% / 0,54 / 29%; 'Ndrangheta `NxbsgyBJePg` 2,89% / 0,59 / 39%; Mafia rusa `L2GJEcyPlvM` 1,75% / 0,57 / 32%; 5 Familias `KE8V4SOVzXk` 2,08% / 0,62 / 36%. Exceção de CTR: Mafia siciliana 1962 `4F8D2ewEXbM` 4,83% (1.034 views, o melhor do bloco).

**[I] Leitura.** Desde 25/11 o YouTube mostra os vídeos na **home** (navegação 67–92%) para gente que não estava vendo máfia; eles clicam pouco (CTR ~2%) e saem cedo (40% saem no 1º minuto). Com isso o teste para em 2–3 dias (sem2 ≈ 0 em todos). Antes, o tráfego vinha de **sugeridos** ao lado da Cosa Nostra, público quente, que perdoava título e hook.

### 1.3 Por que o 1º minuto piorou: hipóteses em ordem
1. **Hipótese (forte): mudança simultânea de várias coisas a partir de 23–28/11** sem controle: imagens trocadas de fal/nano-banana para **Codex/Gemini** a partir do MKUltra (`biblia/visual.md`, 23/11), regra "nome pouco conhecido" no título e na thumb (24/11), CTA fixo (27/11), ramo "Expediente de ingreso" (28/11). A retenção caiu justo nesse corte, inclusive com tráfego de sugeridos (ODESSA: 88% sugeridos e ainda só 38,5% assistido, 60 s = 0,68). A bíblia já pedia "comparar retenção/CTR com 005–015 nano-banana": a comparação está aqui e é **desfavorável** ao bloco novo. Não dá para isolar a causa sem a curva do Studio vídeo a vídeo.
2. **Hipótese: promessa do título mais estreita que o hook.** Títulos "SIGLA: aposto com lacuna" sobre recortes ("los 70 años que siguió sin él", "la mafia que tenía su nombre en la puerta") atraem quem quer o tema amplo; o hook abre num caso lateral e o espectador frio sai.
3. **[O] Yakuza subiu 2×** com o mesmo título (25 e 27/11). **Hipótese:** duplicata dividiu sinais e pode ter pesado contra o canal.

### 1.4 A/B (`embalagem_variantes`, `nossos-ab-variantes.csv`) [O]
| vídeo | vencedor declarado | share |
|---|---|---|
| Inquisición `111PXDNOmCU` | **A: "TODA la historia de la Inquisición en 14 minutos"** | 50,8% (B 27,4, C 21,8) |
| Gestapo `CbpoFdrqEBk` | **C: "GESTAPO: del sótano de Berlín a Sudamérica"** | 57,8% (A 17,1, B 25,1) |
| Masones `DBLonwmeQ7c` | sem vencedor (A "TODA la historia" 52,6 × B 47,4) | — |
| SS `KxSpEtRs_h0` | sem vencedor (C "La Orden Negra…" 38,3; A "TODA la historia" 28,8) | — |
| Mafia siciliana `4F8D2ewEXbM` | sem vencedor (B "Cómo te reclutaba…" 36,8) | — |
| demais 14 vídeos (Medellín → Calvi) | **resultado não registrado** no banco | — |

**[I]** Nos 2 testes decididos ganhou o **título curto e amplo** (fórmula "TODA la historia" ou "NOME: de A a B"), nunca o título-recorte/curiosidade. Isso converge com o nicho (seção 2.3). 14 vídeos sem vencedor gravado: pedir ao Rodrigo os resultados do Studio para fechar a série.

### 1.5 Tema [O]
- Bolha (regra de 24/11, `biblia/temas.md`): os vizinhos da Cosa Nostra **receberam** ≥ 3× as impressões de Templarios/MI6 ('Ndrangheta 5.055, Mafia rusa 5.659, 5 Familias 6.048 vs Templarios 669, MI6 570) mas converteram mal. **A regra cumpriu a meta de impressões e falhou em views**: tema não é o gargalo primário.
- No nicho em espanhol, a família **máfia é das mais fracas** em ×med (1,21×, 23% outliers; n = 96), abaixo de **agências** (1,89×, 39%; n = 185) e **ditadores/golpes** (2,21×, 44%; n = 39). [O, `videos-canais-12m.csv`, títulos de nicho, longos > 3 min]. 8 dos últimos 10 vídeos foram máfia: concentramos na família de menor rendimento relativo.

**Gargalo (2 linhas):** os vídeos desde 25/11 perdem o teste na home: CTR ~2% e 40% de saída no 1º minuto (antes 3,9% e 20%). Por cima disso, o formato de 14 min está na faixa de duração mais fraca do nicho em espanhol.

---

## 2. O que funciona no nicho

### 2.1 Famílias de tema (`familias.md`)
| família | busca | relac. | home | mediana views | % outlier |
|---|---|---|---|---|---|
| ditadores / golpes | 43 | 20 | 4 | **151.868** | **51** |
| CIA / FBI / agências | 42 | 24 | 8 | 120.748 | 44 |
| arquivos desclassificados | 24 | 8 | 8 | 90.282 | 40 |
| máfia italiana | 21 | 20 | 18 | 80.041 | 32 |
| máfia rusa/yakuza/tríades | 34 | 16 | 10 | 54.594 | 63 (n = 46, poucos canais) |
| nazismo/pós-guerra | 25 | 41 | 16 | 47.228 | 36 |
| KGB/URSS | 22 | 14 | 8 | 33.448 | 33 |
| narcos/cartéis | 41 | 29 | 18 | 22.624 | 32 (saturado: 313 longos) |
**[I]** Busca e home favorecem agências/ditadores/desclassificados; relacionados favorecem nazismo e máfia (onde já estamos). Narcos: muita oferta, mediana baixa, mas nomes-ímã (Escobar: Dieck Docs `aUMcUbijZug` 15,4 mi, 4,4×).

### 2.2 Duração [O] (×med no próprio canal, títulos de nicho, n = 872)
| faixa | n | ×med mediana | % ≥ 3× |
|---|---|---|---|
| < 12 min | 77 | 0,73 | 9 |
| 12–20 min (**nós**) | 122 | 0,93 | 23 |
| 20–30 | 113 | 1,02 | 16 |
| **30–45** | 176 | **2,25** | **44** |
| 45–70 | 302 | 1,68 | 37 |
| 70+ | 82 | 1,40 | 32 |
Mesma direção em `duracao.csv` (views absolutas: 30–45 min mediana 66,5 mil vs 40 mil em 12–20). **Exceção** [O]: Archive in Minutes (inglês) ganha com 10–16 min (SS `PmpWyltn08s` 980 mil, 25×). Em espanhol, quem copia esse tamanho fica abaixo; a "La Historia Completa" (clone nosso, de 05/11) faz 15 min e 40 min: Mafia 40 min `BOyp8rD3FLI` 6,8×, Stasi 41 min `hLlmDfDZabo` 7,5×, KGB 15 min `YeurgXrQJYE` 9,2×.

### 2.3 Fórmulas de título [O] (mesmo corpus; ×med com × sem)
- **Subtítulo após "|"** ("… | Documental", "… | La STASI"): **1,98× vs 1,16×**, 41% vs 27% outliers (n = 254).
- **"Cómo …"** no início: 2,23× vs 1,29× (n = 68).
- **"el/la hombre/espía/jefe que …"**: 1,84× (n = 17).
- **Números no título**: 1,18× vs 1,44× (piores). **"Así …"**: 0,74× (n = 31). "en N minutos" em espanhol: n = 9, inconclusivo.
- Padrão dos canais pequenos que pegaram: **nome famoso + aposto descritivo + "| Documental"**: "El Padrino: la historia real detrás de la familia Corleone | Documental" (`mCLpf_FwLdk`, Crónicas del Hampa, 2,2 mil inscritos, 229 mil, 6,4×, **VPH 1.274**); "CIA: de la Guerra Fría a la guerra contra el terror (1947–hoy) | Documental" (`RrfD_fTnWpk`, ARCHIVO CLASIFICADO, canal de **01/12/2026**, 1,4 mil inscritos, 130 mil, VPH 707); "Los Rosenberg: la historia completa de los espías atómicos | Documental" (`AzSw50JE94s`, 10,8×).
- **[I]** O vencedor nomeia o assunto **conhecido** por inteiro; o nosso bloco novo nomeia um recorte de assunto pouco conhecido. Isso bate com os A/B (1.4).

### 2.4 Thumbs (mosaicos 1–4)
[O] DW, Dieck, SLICE, Historias Vivas, History: **foto/realista**, assunto reconhecível em < 1 s (rosto famoso: Pinochet #32, Bin Salman #35; grupo icônico: SS em fileira #29, Yakuza em ternos #27), **2–4 palavras** grandes ou nenhuma, logo do canal pequeno no canto. Dieck: palavras em CAPS no título, thumb limpa. [I] Nossa graphic novel em tinta é diferencial e não precisa mudar; o que muda é o **ícone**: rosto/grupo reconhecível + 1–2 palavras com o nome do assunto.

### 2.5 Gancho (literal, fichas)
- Archive SS `PmpWyltn08s` 0:00–0:16: "In the spring of 1945, on Heinrich Himmler's orders, thousands of silver rings with a skull … are hidden inside a hillside … They have never been found." → "This is the entire history of the SS" aos 18 s.
- La Historia Completa KGB `YeurgXrQJYE` 0:00–0:22: "El 24 de marzo de 1992, en Vilna … Un hombre de 70 años entra en la embajada británica con una bolsa de viaje llena de papeles … Esta es la historia completa del KGB y de por qué nunca llegó a desaparecer." (é o nosso molde).
- La Historia Completa Mafia `BOyp8rD3FLI` 0:00–0:28: Apalachin, 14/11/1957, carniceiro, carros de luxo, sargento desconfia.
- Dossier Global Mossad `cHsBPTUGEG0` (32×, 35 min): "Roma, 1982. A man with a clerical dress walks … below the black sotana, he carries a 9 mm".
- Explicando Ando `mHG4vyOu7WU` (52,8×): nome famoso na 1ª palavra ("Ted Bundy.") + resultado.
- **Flops com o mesmo formato:** Archive SAVAK `lmR_ToJRCvY` (0,42×) tem hook igualmente bom: perdeu por **tema regional pouco conhecido + 21 min** (ficha f01). La Historia Completa "Lo que pasaba cuando el KGB llamaba a tu puerta" `jq9SyJOdyO0` (0,23×) = mesmo tema que deu 9,2×, com título-recorte e hook sem pessoa.
**[I]** Nosso hook já é o certo (anedota datada + "Esta es TODA la historia de X"). O que derruba é o **tema/recorte pouco conhecido** e o título que não diz o assunto amplo.

### 2.6 Edição [O] (cortes/min, ffmpeg)
Archive 18–21 cortes/min (planos de 3 s); canais longos em espanhol 0–1,4 cortes/min (movimento contínuo sobre imagem, planos de 40–300 s); Historias Reales de Espías 10/min com rosto. **[I]** Ritmo de corte não explica o sucesso em espanhol; o nosso (~19 planos/min) já é do lado rápido. Música/SFX não inspecionados.

## 3. Canais pequenos/novos que pegaram
| canal | criado | inscritos | o que faz | exemplo |
|---|---|---|---|---|
| ARCHIVO CLASIFICADO | **01/12/2026** | 1,4 mil | agências, 108–111 min, "SIGLA: de A a B (anos) \| Documental" | CIA `RrfD_fTnWpk` 130 mil em 8 dias; KGB `5MIItQ1IcTw` 67 mil |
| Crónicas del Hampa | 06/2026 | 2,2 mil | máfia por **personagem famoso/filme**, ~50 min, "\| Documental" | Padrino `mCLpf_FwLdk` 229 mil (VPH 1.274); Gambino `GP-7keOsBCY` 69 mil |
| La Historia Completa | **05/11/2026** | 4,3 mil | **clone do nosso molde**, 15 e 40 min | KGB 77 mil 9,2×; Stasi 63 mil 7,5×; Mafia 57 mil 6,8×; SS 70 mil 8,3× |
| CÓDIGO OSCURO | 08/2026 | 4,7 mil | narcos por nome, CAPS, ~50 min | Iván Archivaldo `tMWvCvkf4lk` 159 mil, 19,7× |
| Archivo Desclasificado | 2015 (32 vídeos) | 9,3 mil | espiões famosos, ~50 min | Rosenberg 186 mil 10,8×; Sorge 154 mil 8,9×; Paperclip 89 mil |
| Dossier Global | 11/2025 | 7,5 mil | operações do Mossad, 35 min | Roma `cHsBPTUGEG0` 367 mil, 32× |
**[I]** Ponto em comum: assunto famoso + duração longa + "| Documental". O clone de 05/11 aparece nos nossos relacionados (Mafia Siciliana 1962 recebeu tráfego de "De Sicilia a Nueva York" dele) e já nos passa em views por vídeo.

## 4. Lacuna (o que eles fazem e nós não)
| # | lacuna | evidência | cabe hoje? |
|---|---|---|---|
| 1 | Título nomeia o **assunto amplo e famoso** (não o recorte) | A/B: Inquisición A e Gestapo C; nicho "\|" 1,98×; flop `jq9SyJOdyO0` | **cabe hoje** (regra de título) |
| 2 | Escolher **personagens/organizações famosas** fora da máfia (agências, ditadores, espiões célebres) | famílias 2.1; máfia 1,21× vs agências 1,89× | **cabe hoje** (backlog) |
| 3 | Subtítulo "\| Documental" ou "\| [NOME]" | 254 títulos, 1,98× vs 1,16× | cabe hoje (Hipótese a testar no A/B) |
| 4 | Thumb com **ícone reconhecível** (rosto famoso/grupo) + nome | mosaicos 1–4 | cabe hoje no nosso traço |
| 5 | Voltar o visual que retinha (nano-banana) ou provar o Codex | retenção 60 s 0,76–0,84 → 0,46–0,68 após 23/11 | cabe hoje como teste (custo ~US$ 10/vídeo no fal) — **decisão do Rodrigo** |
| 6 | **Duração 30–45 min** | 2,25× vs 0,93×; todos os pequenos que pegaram | **mudança → amostra** |
| 7 | Compilação longa de expedientes já produzidos ("TODA la historia de la mafia" 40–45 min) | clone `BOyp8rD3FLI` 6,8×; Crónicas 229 mil | **mudança → amostra** (barata: reaproveita mídia própria) |
| 8 | Não duplicar upload; registrar vencedor de todo A/B | Yakuza 2×; 14 A/B sem vencedor | cabe hoje (processo) |
