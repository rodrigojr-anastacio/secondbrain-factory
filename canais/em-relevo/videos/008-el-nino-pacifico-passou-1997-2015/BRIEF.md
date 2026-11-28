# BRIEF · Em Relevo 008 · Super El Niño: o Pacífico passou 1997 e 2015 (28/11/2026)

`youtube.videos` **id 67** (em-relevo, nº 8). Pasta `canais/em-relevo/videos/008-el-nino-pacifico-passou-1997-2015/`. Lote noturno de 28/11 (briefs `~/workspace/referencias/BRIEF-lote-relevo-008-…[-ETAPA1/2].md`). Episódio **E1** da temporada "Super El Niño no mapa" (aprovada pelo Rodrigo em 28/11/2026: `../../temporada-el-nino/PROPOSTA.md`).

## Tema e título de trabalho
- Tema (backlog vivo id 66, nota 9,3): **Super El Niño: o Pacífico passou 1997 e 2015 — o que isso já faz com o Brasil**.
- Título de trabalho (provisório; o real sai do `EMBALAGEM.md` aprovado): "O Pacífico passou 1997 e 2015: o que o Super El Niño já faz com o Brasil".
- Idioma pt-BR. **Duração-alvo 10–12 min** (esqueleto da temporada, `biblia/roteiro.md`); **1.750–2.000 palavras**, 40–46 blocos, ≤ 11.000 caracteres para o TTS (`canal.yaml`: 1.700–1.900 palavras ≈ 10–11 min).

## Bíblia (prevalece): `canais/em-relevo/biblia/`
As 3 regras que mais pesam aqui:
1. **Sem alarmismo em previsão:** probabilidade dita como probabilidade, com fonte e data (NOAA/CPC, INMET, BoM); nada de "o pior ainda vem"; "nunca" só com "desde 1981" (início do satélite). Nunca dizer "não é recorde" nem "é o maior da história" sem dizer **qual régua** (`titulo.md`, lições do crivo 28/11).
2. **Esqueleto da temporada** (`roteiro.md`, "Temporada El Niño — aprovada"): cena física + número em 0:15, "você" até 0:30, pergunta + loop adiado até 0:50, **1ª resposta com número até 1:30**, mecanismo ≤ 75 s, CTA ponte ~4:00, título fechado só depois de ~75%, sem cardápio de capítulos nem "mas antes", termômetro do Pacífico no 1º capítulo, callback de 1 frase + card para o 002 (publicado, explica o mecanismo).
3. **Sem IA de cena; crédito só na descrição; sem TV/Globo; sem próximo vídeo.** Mapa 3D/satélite + dados NOAA/NASA + fotos reais com licença.

## Referência de forma (molde, nunca conteúdo)
- **CanalSingularidade · "O Pacífico está PARTINDO o BRASIL em DOIS"** `GIlODBvMMKE` — 2.242.059 views em 4 dias (24/11/2026), 10:45, pt. Forma: hook com 2 lugares do Brasil + 1 número, promessa de "efeito mais estranho no fim" (loop adiado aos ~0:45), capítulos curtos com número oficial (NOAA) logo no 1º minuto, região por região, fecho com o que vem. Hook real (só para modelar): abre no Rio Negro de 2023 × Blumenau 1983, "seca no Norte, enchente no Sul, mesma origem" (transcrição em `ref/manada-GIlODBvMMKE.txt`).
- Apoio de forma: **Cosmos Brutal** `A_DD4hC8UoQ` (100.372, 107,9× a mediana, 11/11/2026, 19:34) — "visto do espaço", dados oficiais, região por região, SMS 40199 no fecho. `watch.py` não rodou (pendência menor: transcrições completas via `tools/manada.py` já cobrem hook e estrutura).
- Cortes/min e ritmo: não medidos nesta etapa (o ritmo segue `biblia/visual.md` e o esqueleto da temporada).

## Ângulo (resumo; completo em `ANGULO.md`)
Medir em vez de repetir manchete: as **três réguas** do Pacífico de 2026 medidas por nós no dado bruto NOAA OISST (o **valor** no termômetro, o **tamanho** da mancha, o **lugar** onde ela encostou), a **régua relativa** da NOAA (RONI) que muda a conta, e o que o satélite de chuva da NASA (IMERG) **já mediu no Brasil** em out–nov.

## Fontes principais e fatos fortes (próprios; detalhes e URLs em `pesquisa/FATOS.md`)
1. **Niño 3.4 diário (OISST v2.1, base 1991–2020, cálculo nosso):** 27/11/2026 = **+3,54 °C**; máx. do evento até agora **+3,70 °C (23/11)**. Mesmo período (1/10–30/11) em 1982: máx. 2,47; 1997: 2,58; 2015: 3,29. Semanal oficial NOAA/CPC (`wksst9120.for`): **+3,3 °C (semana de 18/11)**, máx. +3,4 (28/10); picos semanais 1997 = 2,3; 2015 = 3,0.
2. **Área da mancha (OISST 27/11, Pacífico tropical 20°S–20°N, 150°E–75°W, cálculo nosso):** ≥ 3 °C = **14,3 milhões de km²** (Brasil = 8,5: ~1,7 Brasil); ≥ 2 °C = **22,7 mi km²** × 11,3 em 27/11/2015 (**2,0×**) e 10,9 em 27/11/1997 (2,1×).
3. **Costa (Niño 1+2):** diário 27/11/2026 **+6,5 °C**; semanal CPC 18/11 **+5,7 °C** × picos semanais 1997 = 4,0 e 2015 = 2,7. ENFEN (Peru, comunicado 20-2026, 13/11): "El Niño costero… magnitud extraordinaria hasta febrero de 2027".
4. **Régua relativa (RONI, oficial no CPC desde 1/2/2026):** ago–out/2026 = **1,97** × picos 1982-83 2,40; 1997-98 2,28; 2015-16 2,25. CPC (12/11): ~60% de chance de evento histórico (RONI ≥ 2,5) em out–dez/nov–jan; > 79% de forte a muito forte até jan–mar/2027. BoM (24/11): "ainda não passou o maior valor mensal (1982-83)".
5. **Chuva no Brasil (NASA GPM IMERG V07, 1/10–25/11/2026 × média 2001–2020, `tools/nasa_chuva.py`):** Amazonas **62%** do normal (211 × 337 mm); Paraná **176%** (590 × 323 mm; máx. 868 mm em −24,75/−52,55); **Rio Grande do Sul 78%** (268 × 318 mm).
6. **Prognóstico oficial:** INMET Painel El Niño nº 5 (29/10): nov–jan com chuva acima no Sul e partes do SE/CO, abaixo no Norte e áreas do NE, temperatura acima em quase todo o país (RS abaixo); CPC: enfraquece a partir do início de 2027, neutro favorecido de abr–jun.

## Fio condutor e loops candidatos
- Fio: **o termômetro do Pacífico** (Niño 3.4 do dia) → as três réguas (valor, tamanho, lugar) → a régua relativa → o que chegou ao Brasil → até quando.
- Loop adiado (hook, pago no último minuto e meio): "no fim eu ponho o contorno de 2015 em cima do mapa de 2026".
- Loop menor: "e o Rio Grande do Sul, que todo mundo esperava debaixo d'água?" (aberto no cap. de chuva, pago na região Sul).

## Teto e custo
- Etapa 1: **US$ 0** (yt-dlp via WARP, Data API só leitura, dados NOAA/NASA grátis, crivos na cota do Max).
- Etapa 2: **teto US$ 3** (voz ElevenLabs no plano + render Runpod ~US$ 0,05–0,20; imagens = dados e fotos reais, US$ 0; thumbs em código, US$ 0). Toda geração paga com `--video 67`.

## Critérios de pronto e restrições
- Embalagem aprovada no crivo (≤ 3 rodadas); `SIMILARIDADE.md` < 30 (refs = manada + o nosso 002 em `ref/nosso-002-*.txt`); `CRIVO-ANGULO.md` aprovado; ≥ 40% dos dados/cenas fora da manada.
- Sem cadáver, sem "morte" no título/descrição/tags, sem imagem de TV, sem anunciar o próximo vídeo; crédito NOAA/NASA/ENFEN/fotos só na descrição.
