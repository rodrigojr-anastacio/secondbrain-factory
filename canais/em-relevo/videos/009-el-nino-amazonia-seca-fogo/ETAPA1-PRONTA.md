# ETAPA 1 PRONTA: Em Relevo 009, Super El Niño — o fogo da Amazônia subiu para o norte (02/12/2026)

`youtube.videos` **id 74** (em-relevo, nº 9, status `roteiro`, título = T1). Pasta: `canais/em-relevo/videos/009-el-nino-amazonia-seca-fogo/`. E2 da temporada "Super El Niño no mapa" (Amazônia inteira, Roraima como exemplo). Custo da etapa 1 em dinheiro: **US$ 0**. Resumo completo em `ETAPA1.md`.

## Ângulo (1 linha)
**O endereço do fogo:** todo ano o fogo da Amazônia sobe para o norte com a seca; em 2026 o Super El Niño adiantou e engrossou essa onda (novembro = recorde de focos ao norte de 3°S desde 2003, 1,9× a média; recordes no Pará, Amapá e Roraima; MT/RO abaixo da média; total do ano abaixo da média) — e acima do Equador, em Roraima, o pico do fogo ainda vem (jan–mar). `ANGULO.md`.

## Embalagem aprovada (crivo **r3**, 3 de 3)
| par | título | padrão do título | thumb (padrão) | texto |
|---|---|---|---|---|
| **A** | **Super El Niño: por que o fogo da Amazônia subiu para o norte** (60) | Super El Niño: por que [lugar] [anomalia] (controle) | `mapa-lugar`: focos reais do INPE de nov/2026 em brasa sobre a Amazônia de satélite claro, UFs contornadas, linha do Equador | "EM NOVEMBRO?" |
| **B** | **O rio de Roraima que secou antes do pico do fogo** (48) | O/A [coisa concreta] que [faz algo] | `antes-depois`: rio Branco em Boa Vista no satélite (NASA HLS) com a água medida (NASA/JPL OPERA DSWx-HLS) em ciano, junho × novembro | rótulos "JUNHO" / "NOVEMBRO" |
| **C** | **Super El Niño: o fogo no norte da Amazônia pode ir até março** (60) | Super El Niño + lugar + marco de tempo | `documento-evidencia`: frente de fogo em brasa vista de perto pelo Sentinel-2 em Roraima, 22/02/2024 (Copernicus/Pierre Markuse, CC BY 2.0) | "RORAIMA" + selo "FEV 2024" |
Histórico: **r1 1/3** (B: "…que explica o fogo…" exagerava causa/escopo e a thumb não se lia; C: o fogo ocupava ~3% do quadro) → **r2 2/3** (B: "…antes da temporada do fogo" era falso — a temporada de RR começa em outubro; água marrom × areia bege ilegível) → **r3 3/3**. `embalagem/crivo-r1..r3.md`, `EMBALAGEM-r1/r2.md`. Registrado em `youtube.embalagem_variantes` (A/B/C = mapa-lugar, antes-depois, documento-evidencia). Prévias reais (código, US$ 0): `embalagem/previa-{a,b,c}-1280.jpg`, `previas-320-com-titulo.jpg`; código `embalagem/kit/previas.py`.

**Promessa:** o mapa mostra que o Super El Niño não pôs fogo na Amazônia inteira — empurrou a seca e o fogo para o norte (em outubro e novembro de 2026, Pará, Amapá e Roraima bateram recordes de focos, enquanto Mato Grosso e Rondônia ficaram abaixo da média), e lá, perto e acima do Equador, a estação seca só termina em março.

**Onde o roteiro paga** (tempos estimados no `SCRIPT.md`; hook a ~198 pal/min, corpo ~173):
- **b01 (0:00–0:12):** Boa Vista, 26/11, régua do rio Branco em 12 cm, menor da história; "o pico do fogo em Roraima, de janeiro a março, ainda nem chegou" (paga T2/Thumb B).
- **b02 (0:12–0:21): frase-âncora** "No mesmo mês, o satélite contou o maior número de focos de fogo no norte da Amazônia desde 2003. Pará, Amapá e Roraima bateram recorde." (obrigação ≤ 0:25 ✓).
- **b03 (0:21–0:43):** contraste próprio (MT/RO abaixo da média) + "você" (Santarém, Macapá, Boa Vista) + horizonte com probabilidade (INMET 01/12: chuva abaixo da média no Norte até fevereiro, 98% de chance de El Niño forte/muito forte) — paga o "até março" do T3 cedo.
- **b04 (0:43):** pergunta do T1 + loop adiado (onde a onda chega em 2027).
- **b05–b08 (0:57–1:58):** mapa de novembro (21.638; 2º maior novembro), "EM NOVEMBRO?" pago (nov normalmente 0,2–0,6 × set; 2026 = 1,7×), 12.587 acima da linha de Manaus (recorde, ~1,9×) e recordes por estado × MT (paga T1/Thumb A; recordes já ditos no hook às 0:15).
- **b09 (~1:59):** termômetro do Pacífico (+3,6 °C em 28/11).
- **Cap. 4, b23–b30 (~5:22–7:04):** Roraima acima do Equador, calendário invertido, **o rio** (jun × nov no satélite), 12 cm, "o rio secou antes do pico do fogo" (b27, ~6:16) — paga T2.
- **Cap. 5, b31–b35 (~7:04–8:25):** fevereiro de 2024 (2.057 focos, 5× a média) com a imagem da Thumb C (b32), jan–mar de 2016/2024 os maiores da série, probabilidade (não certeza) para 2027 — sustenta T3/Thumb C.
- **A RESPOSTA b38–b41 (~9:06–10:17):** título fechado pelos números do vídeo (set 3×, nov recorde, seca até março acima do Equador) + **pagamento do loop** (NASA: pico do risco no sul da Amazônia e no Paraguai em ago–set/2027) + fecho útil (queimada proibida em RR até meados de janeiro; 193; "manda para quem mora lá").

## Roteiro e portões
- `shared/roteiro.py` → `shared/blocos.json` (**41 blocos, 1.744 palavras, 8.993 caracteres** no TTS, **~10:17**); leitura em `SCRIPT.md`/`ROTEIRO.md`; fatos em `pesquisa/FATOS.md`; bloco → fonte e cota em `SOURCES.md` (**26 de 29 = ~90%** fora da manada; meta 40%).
- **Detector de cópia: 7/100** (`SIMILARIDADE.md`): maiores = os nossos 008 (7,4) e 002 (~7), postos como referência de propósito; **manada ≤ 0,3**.
- **Crivo de ângulo: r2 APROVADO** (r1 reprovou a tese "o El Niño não acende fogo / quem acende é gente" — é o "não risca o fósforo" do Jubilut — e o contraste Norte × Sul; corrigidos). `roteiro-crivo/crivo-angulo-r1..r2.md`, `CRIVO-ANGULO.md`.
- Storyboard: `STORYBOARD.md`, `shared/storyboard.py` → `shared/storyboard.json`, `shared/cenas.json` (**zero IA**; 21 mídias/dados, ~174 eventos, ~17/min; imagem real a cada ≤ 80 s).

## O que a etapa 2 precisa saber
1. **3 thumbs, uma por conceito (A = T1, B = T2, C = T3)**, todas em código (US$ 0) a partir de `embalagem/kit/previas.py`: A final no bloco 3D do mapa com os mesmos focos INPE (+ Equador, "EM NOVEMBRO?"); **B: trocar o junho de 18/06 por data sem nuvem (03/06 ou 23/06) e escolher o recorte com a maior queda de ciano (≥ 4×); não chamar novembro de "fio"** (pedido do crivo r3); C = recorte da resolução cheia do Sentinel-2 (`dl/fotos-candidatas/sentinel2-roraima-20240222-markuse.jpg`). Prévia 320 ao lado de `embalagem/mosaico.jpg`.
2. **Atualizar no dia da voz:** Niño 3.4 (`dados/scripts/baixa_oisst.sh` + `oisst_calc.py` → `dados/oisst-009.json`; a frase diz "28 de novembro, 3,6"); rio Negro (boletim SGB do dia; a fala diz 15,83 m em 1/12 — se mudar muito, trocar a data); focos de dezembro não entram (o vídeo fala de out/nov).
3. **Conferir antes da voz:** boletim SGB nº 48 (PDF) e nota SECOM/RR de 27/11 (12 cm, 1.135 focos, TIs 35,8%, proibição até ~15/01); Barbosa & Fearnside 1999 (a fala usa "dezenas de milhares de km²"); Fonseca et al. 2017 (a fala diz "pesquisadores brasileiros").
4. **Mídias:** já em `dl/fotos-candidatas/` (HLS jun/nov, máscaras OPERA, Sentinel-2 Markuse 9.930 px, Landsat NASA EO 23/02/2024, Sentinel-3 Copernicus 21/02/2024, MODIS NASA EO 12/10/2026, MODIS 24/11/2026). **A baixar** (licença conferida por arquivo; lista e planos B em `STORYBOARD.md`): foto de chão do rio Branco seco em Boa Vista **com gente** (hook; plano B = satélite), orla de Boa Vista, queimada no Pará, Marco Zero de Macapá, lavrado de RR, rio Negro em Manaus, brigada. Não há foto livre de chamas em RR/AP no Commons.
5. **Dados para as peças:** pontos INPE por mês (CSV brutos em `~/cache/tmp/el009/`, regeráveis pelo dataserver do INPE; agregados em `dados/focos-inpe.json`, `dados/focos-lat.json`; scripts em `dados/scripts/`); IMERG NORTE e AM em `dados/nasa/`; gerar RR/AP/PA (`tools/nasa_chuva.py --bbox=…`, o GES DISC recusou em 02/12 à noite).
6. **Voz ElevenLabs** (Fernanda, `eleven_v3`) ou reserva Fish #NATASHA drama-3, `--video 74`. ~9.000 caracteres. Hook = b01–b05 (marcha 1). **Pronúncia:** Roraima, Boa Vista, Caracaraí, Normandia, Bonfim, Raposa Serra do Sol, Macapá, Santarém, INPE ("INPÊ"), INPA ("INPÁ"), NASA ("NÁSA"), NOAA ("NOA"), INMET ("INMÉT"), Niño ("ninho"), Sentinel-2 ("Sentinel dois"), Embrapa.
7. **Pacote:** A = T1, B = T2, C = T3 com o padrão de cada par no `youtube.txt`; regravar `variantes.json` + `embalagem_variantes.py registrar`. Créditos: INPE (Programa Queimadas), NASA (GIBS/Blue Marble, HLS, OPERA DSWx-HLS/JPL, GPM IMERG/GES DISC, Earth Observatory/Landsat/MODIS), Copernicus Sentinel-2 processado por Pierre Markuse (CC BY 2.0), Copernicus Sentinel-3 (EU), NOAA (OISST), SGB/ANA, Governo de Roraima/Femarh/Defesa Civil/Embrapa, INMET, Barbosa & Fearnside 1999 (INPA), Fonseca et al. 2017, IBGE/Natural Earth, fotos conforme licença. Sem "morte" em título/descrição/tags. Card/tela final para o 002 (`FeSLzHvlkbo`); sem próximo vídeo.
8. Render só no Runpod (`tools/render_runpod.sh`, em partes), pré-QA visual antes; nada em `/tmp`. **Teto US$ 3.**

## Pendências (não bloqueiam)
- Roteiro com 1.744 palavras (piso do BRIEF 1.750): ok para ~10:17.
- O "maior número de focos no norte desde 2003" e os recordes são na série do satélite de referência do INPE (2003–2026); dizer "desde 2003" sempre (o roteiro já diz).
- `watch.py` da referência de forma não rodou.
