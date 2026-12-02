# ETAPA 1 · Em Relevo 009 · Super El Niño: o fogo da Amazônia subiu para o norte (02/12/2026)

`youtube.videos` id 74 (status `roteiro`, título = T1). Custo pago da etapa 1: **US$ 0** (yt-dlp via WARP; Data API ~60 unidades, `search.list` 0; INPE/NASA/NOAA grátis; detector sem tradução paga; crivos na cota do Max).

## Pesquisa e ângulo
- Manada: 7 vídeos transcritos (`ref/`, `pesquisa/manada-consenso.md`): Jubilut, Olá Ciência, Curioso Universo, g1 ×2, Fronteiras e Destinos, Record Manaus. Consenso: Manaus/rio Negro, botos, navegação, "Norte seca × Sul afoga", "não risca o fósforo".
- Ângulo (`ANGULO.md`): **o endereço do fogo** — a onda sazonal que sobe para o norte, adiantada e engrossada em 2026 (recorde de focos ao norte de 3°S em novembro; recordes no PA, AP, RR; MT/RO abaixo da média; total do ano abaixo da média), com Roraima (acima do Equador, pico jan–mar) como exemplo-chave.
- Dados próprios (`pesquisa/FATOS.md`, `dados/`): focos INPE do satélite de referência 2003–2026 por mês/UF/latitude; IMERG out–nov (Norte 58%, AM 65%); Niño 3.4 OISST 28/11 = +3,60 °C; rio Branco no satélite (HLS + OPERA DSWx).

## Embalagem (crivo r3 aprovado, 3 de 3)
r1 1/3 (B "explica o fogo" exagerado + thumb ilegível; C fogo 3% do quadro) → r2 2/3 (B "antes da temporada" fato errado; thumb marrom × bege) → r3 3/3. Detalhes em `ETAPA1-PRONTA.md` e `EMBALAGEM.md`.

## Roteiro
- `shared/roteiro.py` → `shared/blocos.json`, `SCRIPT.md`/`ROTEIRO.md`: **41 blocos, 1.744 palavras, 8.993 caracteres no TTS, ~10:17 estimados** (hook a ~198 pal/min, corpo ~173). Faixa da bíblia/BRIEF: 1.750–2.000 (6 palavras abaixo do piso; ok para 10–12 min).
- Fio condutor: a onda do fogo andando no mapa (sul → norte, mês a mês) com o termômetro do Pacífico como relógio; Roraima e o rio Branco como o "até quando".
- Loops: (1) "no fim eu mostro onde a NASA espera que essa onda chegue em 2027" (b04 → pago no b40, ~9:46); (2) "até quando?" (b04, b22 → pago no cap. 4–5 e na RESPOSTA).
- **Detector de cópia: 7/100** (`SIMILARIDADE.md`; maior = nosso 008, 7,4; nosso 002, ~7; manada ≤ 0,3).
- **Crivo de ângulo: r2 APROVADO** (r1 reprovou a tese "o El Niño não acende fogo / quem acende é gente" = Jubilut, e o contraste Norte × Sul = pXv/BAf/IGg; corrigido). Recomendações da r2 aplicadas: o "por quê" deixou de fechar aos ~30% (b12 "essa subida veio diferente"); fumaça de Manaus reduzida a 1 frase (cena do 002); "árvore chamuscada" atribuída à NASA; Caracaraí fora da "fronteira com a Guiana".
- Cota: **26 de 29 dados/cenas próprios (~90%; meta 40%)** — `SOURCES.md`.

### Checklist da bíblia (`biblia/roteiro.md`, temporada)
- [x] Hook com lugar + data + número + cena física (Boa Vista, 26/11, régua 12 cm) — b01 (0:00).
- [x] "Você"/consequência até 0:30 (b03, 0:21: "Se você mora em Santarém, em Macapá ou em Boa Vista…"); uma por capítulo (b19 Manaus, b22, b41).
- [x] Pergunta do título + loop adiado até ~0:50 (b04, 0:43).
- [x] 1ª peça da resposta com número até 1:30 (b05, 0:57: 21.638 focos; b06 1,7× set; b07 1:28: 12.587).
- [x] Mecanismo ≤ 75 s amarrado a lugar (b13, ~25 s, IMERG do Norte) + card para o 002.
- [x] Termômetro do Pacífico no 1º capítulo (b09, ~1:59: +3,6 °C em 28/11).
- [x] CTA ponte ~4:00 (b16, ~3:55).
- [x] Região por região com consequência (PA, Manaus/AM, AP, RR, RO).
- [x] Título fechado só na RESPOSTA (b38, ~9:06 ≈ 88%); sem cardápio de capítulos, sem "mas antes", sem anunciar o fim.
- [x] Sem alarmismo: previsão com probabilidade e fonte (INMET 98%; "pode", "a previsão aponta"; b35 "isso não quer dizer que 2027 vai repetir").
- [x] Sem "morte"; sem cadáver/animal morto; sem TV; sem anunciar próximo vídeo; callback só ao 002 (publicado).
- [x] `ANGULO.md`; `SIMILARIDADE.md` < 30; `CRIVO-ANGULO.md` APROVADO; ≥ 40% fora da manada.

## Storyboard
`shared/storyboard.py` → `shared/storyboard.json`, `shared/cenas.json` (cópias em `storyboard.json`/`cenas.json` na raiz), `STORYBOARD.md`: 41 blocos, **~174 eventos (~17/min)**, 21 mídias/dados, **zero IA**, custo de imagem US$ 0. Imagem real (foto ou satélite real) a cada ≤ 80 s (maior intervalo ~80 s, b03→b08). Assinaturas: a onda do fogo (pontos INPE + linha de Manaus + Equador), o rio que encolheu (HLS + OPERA), o termômetro do Pacífico, o pico de 2024 (Landsat/Sentinel-2).

## Pendências (não bloqueiam)
- Fotos de chão a baixar com licença conferida (lista em `STORYBOARD.md`): rio Branco seco em Boa Vista com gente (hook; plano B satélite), orla de Boa Vista, queimada no Pará, Marco Zero de Macapá, lavrado de RR, rio Negro em Manaus, brigada. Commons não tem foto livre de chamas em RR/AP (busca de 02/12).
- IMERG por estado (RR, AP, PA): o GES DISC recusou conexão em 02/12 à noite; rodar `tools/nasa_chuva.py --bbox=…` na etapa 2 (os números da fala usam só Norte e AM, já gerados).
- Conferir nos originais: boletim SGB nº 48 (15,83 m; rio Branco 14 cm), nota da SECOM/RR (12 cm em 26/11; 1.135 focos; TIs 35,8%), Barbosa & Fearnside 1999 (a fala usa a versão segura "dezenas de milhares de km²"), autoria/afiliação de Fonseca et al. 2017 (a fala diz "pesquisadores brasileiros").
- `watch.py` da referência de forma não rodou (transcrições completas cobriram hook e estrutura).
