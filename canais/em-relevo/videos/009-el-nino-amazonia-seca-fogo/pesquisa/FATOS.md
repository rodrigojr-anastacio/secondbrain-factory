# Fatos · Em Relevo 009 · Super El Niño: o fogo da Amazônia subiu para o norte (02/12/2026)

Fontes próprias (dado bruto calculado por nós = **P**; fonte oficial/artigo = **F**). Nenhum fato vem de transcrição da manada. Scripts em `dados/scripts/`; brutos em `~/cache/tmp/el009/` (fora do git).

## P — dados calculados por nós
- **P1 · Focos de calor INPE, satélite de referência (AQUA_M-T), bioma Amazônia** (`dados/scripts/focos_inpe.py` → `dados/focos-inpe.json`; anual `Brasil_sat_ref` 2003–2025 + mensal 2026 filtrado em AQUA_M-T; dataserver-coids.inpe.br/queimadas/queimadas/focos/csv, baixado em 02/12/2026):
  - Nov/2026 = **21.638** focos: 2º maior novembro desde 2003 (só 2004 teve mais: 26.424); média nov 2003–2025 = 13.416 (**1,6×**).
  - Set/2026 = 12.562; out = 18.907; nov = 21.638. Em média, novembro tem 20–60% dos focos de setembro (razão nov/set 0,2–0,6 na maioria dos anos 2003–2024); em 2026, **1,7×** (2025 também passou de 1: 1,33; nenhum outro ano desde 2003).
  - **Total jan–nov/2026 = 70.285**, abaixo da média de jan–nov 2003–2025 (105.528) e da média 2016–2025 (88.695). Em número total, 2026 não é ano de muito fogo: o que mudou é **onde** e **quando**.
  - Por estado (bioma Amazônia; média 2003–2025):
    | UF | out/2026 | média out | recorde anterior out | nov/2026 | média nov | recorde anterior nov |
    |---|---|---|---|---|---|---|
    | Pará | **12.457 (recorde)** | 6.983 | 11.568 (2008) | 14.582 (2º) | 8.116 | 15.958 (2004) |
    | Amapá | 937 | 585 | 1.063 (2023) | **1.951 (recorde)** | 772 | 1.424 (2015) |
    | Roraima | **453 (recorde)** | 132 | 409 (2023) | **525 (recorde)** | 191 | 468 (2023) |
    | Amazonas | 2.271 | 1.620 | 3.858 (2023) | 722 | 625 | 988 (2004) |
    | Mato Grosso | 497 | 2.838 | 8.071 (2007) | 213 | 755 | 1.949 (2006) |
    | Rondônia | 303 | 2.214 | 7.591 (2003) | 142 | 482 | 1.765 (2022) |
- **P2 · Latitude dos focos** (`dados/scripts/focos_lat.py` → `dados/focos-lat.json`; bioma Amazônia, AQUA_M-T):
  - Todo ano o fogo "sobe" com o calendário: em média, **6,6%** dos focos de setembro ficam ao norte de 3°S; em novembro, **50%**; em fevereiro–março, ~**metade ao norte do Equador** (Roraima). 
  - 2026: setembro já com **20,2%** ao norte de 3°S (3× o normal); outubro 34,7% (média 23,8%).
  - Focos ao norte de 3°S: nov/2026 = **12.587, o maior novembro desde 2003** (recorde anterior 12.294; média 6.712 → **1,9×**); out/2026 = 6.562 (2º; média 3.752); set/2026 = 2.541 (3º; média 1.742).
- **P3 · O verão do fogo depois dos El Niños** (P1, mesmos dados):
  - Bioma Amazônia, jan–mar: **2016 = 8.240** e **2024 = 7.860**, os dois maiores jan–mar da série 2003–2026 (anos seguintes aos El Niños de 2015 e 2023).
  - Roraima (todos os biomas), jan–mar: **2016 = 3.338**; **2024 = 4.090**; média dos outros anos 2003–2025 = **1.297** (~3×). Fev/2024 = 2.057 (recorde mensal do estado; confere com F3).
- **P4 · Chuva medida pela NASA (GPM IMERG V07, 1/10–30/11/2026 × climatologia 2001–2020; `tools/nasa_chuva.py --anomalia --mascara`; `dados/nasa/`):**
  - Região Norte (RO+AC+AM+RR+PA+AP+TO): **183 mm** contra 314 esperados = **58%** do normal (área com 60%).
  - Amazonas: **241 mm** × 370 = **65%**.
  - (RR, AP e PA por estado: GES DISC recusou a conexão em 02/12 à noite; rodar na etapa 2. Mapa da anomalia: quase toda a região abaixo, núcleos mais secos no sul do AM, AC/RO e oeste do PA.)
- **P5 · Termômetro do Pacífico (NOAA OISST v2.1, diário, base 1991–2020, cálculo nosso):** Niño 3.4 em **28/11/2026 = +3,60 °C** (máx. do evento +3,70 em 23/11); Niño 1+2 (costa do Peru) 27/11 = +6,49 °C, 28/11 = +6,34 °C.

## F — fontes oficiais e artigos
- **F1 · NASA Earth Observatory, "Fires Arrive in the Amazon Rainforest"** (Image of the Day, 15/10/2026, atualizada 16/11; Adam Voiland; MODIS/Aqua 12/10/2026) https://science.nasa.gov/earth/earth-observatory/fires-arrive-in-the-amazon-rainforest/ — trechos literais:
  - "Starting in September 2026, satellites detected sharp increases in fire activity and smoke emissions in the central and eastern Amazon"; de "Manaus and Santarém to the mouth of the Amazon River".
  - Douglas Morton (NASA Goddard): cascata do El Niño, "The pattern begins along the equator with drought and peat fires in Indonesia, followed by elevated fire activity in this part of the Amazon"; "Now, in the Amazon, we're seeing the second domino in the cascade fall".
  - "Morton and his colleagues expect the next wave of fire to hit farther north in November and December" "in the Brazilian states of Roraima, northern Pará, and Amapá, as well as parts of Venezuela, Guyana, and Suriname."
  - "Finally, around August and September 2027, he said, drought and fire risk will peak in the southern Amazon regions of Brazil and Paraguay."
  - "Morton expects the fires around Santarém and Manaus to continue burning until the rainy season arrives in December 2026 or January 2027."
  - "many of the same forests that burned during the El Niño events in 2023 and 2015 are burning again."
  - "lightning ignites less than 1 percent of fires" (o fogo é aceso por gente).
  - "Manaus rainfall levels were 95 percent less than normal in August and 60 percent less than normal in September" (INMET).
  - PM2.5 acima de 135 µg/m³ em Manaus; escolas fechadas (AP, 09/10/2026).
- **F2 · NASA Earth Observatory, "Amazon Forest Fires Rage in Roraima"** (02/03/2024) https://science.nasa.gov/earth/earth-observatory/amazon-forest-fires-rage-in-roraima-152511 — "more than 2,057 active fires in Roraima in February 2024", "five times the average for February", recorde anterior 1.347 (fev/2007); estação seca de Roraima "especially during the drier months of October through March"; Morton: regiões como Roraima "are poised to have longer and stronger dry seasons"; fogo no sul da Amazônia "often months after the end of El Niño conditions". Imagens Landsat 8/9 de 23/02/2024 (domínio público).
- **F3 · Mongabay, 18/03/2024** — Roraima "recorded more than half of the Amazon's fires in the first two months of 2024"; "The dry season here peaks in the first three months of the year" (Haron Xaud, Embrapa/UFRR); 11 de 15 municípios em emergência (Defesa Civil RR). (Só apoio; número primário = INPE, P3.)
- **F4 · SGB, 48º Boletim de Alerta Hidrológico da Bacia do Amazonas (01/12/2026)**, via A Crítica 02/12/2026: rio Negro em Manaus **15,83 m**, estável, "abaixo do nível esperado para esta época do ano"; rio Branco em **Boa Vista 14 cm** e Caracaraí 61 cm, "próxima às mínimas históricas"; bacia do rio Branco "tendência a extremamente seco (média de 12 mm acumulados)" em 30 dias; Marcus Suassuna (SGB): "normalmente, o processo de vazante se prolonga até março do ano que vem, na bacia do rio Branco"; previsão de chuva abaixo da média no leste até 13/12. (Conferir no PDF do SGB na etapa 2.)
- **F5 · Governo de Roraima / Femarh / Defesa Civil (SECOM, 27/11/2026)** via Diário RR: calendário de queimadas suspenso desde 15/10, prorrogado por 45 dias a partir de 1/12 (3ª prorrogação); 466 focos de 2 a 23/11 × 107 no mesmo período de 2025; média histórica de dezembro 184 focos, recorde de dezembro 410; "61 dias sem chuva" em partes de 7 municípios; outubro com **18,6 mm × média 67,1 mm** (Embrapa); **rio Branco 12 cm em Boa Vista em 26/11, "a menor medição da história na estação da capital"** (Defesa Civil, dado ANA); Censipam: nov–jan com chuva abaixo e temperatura acima da média em RR.
- **F6 · INMET, Painel El Niño, boletim de novembro (publicado 01/12/2026)** https://portal.inmet.gov.br/noticias/painel-el-ni%C3%B1o-boletim-de-novembro-%C3%A9-divulgado — DJF 2026/27: "probabilidade de ocorrência de um evento nas categorias muito forte ou forte é de 98%, sendo 79% na categoria muito forte"; chuva "abaixo da média em grande parte do Norte e áreas do Nordeste"; Sul/Sudeste entre normal e acima; temperatura acima em quase todo o país; neutralidade esperada em AMJ 2027.
- **F7 · Barbosa, R. I. & Fearnside, P. M. (1999), Acta Amazonica 29(4): 513–534** — incêndios de Roraima no El Niño 1997–98: área queimada total estimada em ~38–41 mil km², dos quais ~11–14 mil km² de floresta. **[PENDENTE: conferir no PDF do INPA na etapa 2]**; alternativa segura: "dezenas de milhares de quilômetros quadrados, segundo pesquisadores do INPA".
- **F8 · Fonseca, M. G. et al. (2017), Ecological Applications** (PubMed 28922585) — "The strong ENSO event that occurred in 2015–2016 caused extreme drought in the northern Brazilian Amazon, especially in the state of Roraima, increasing fire occurrence"; distância de estradas e efeito direto do ENSO = as duas variáveis que mais explicam o fogo.
- **F9 · Calendário de chuva:** Manaus/Amazônia central: chuva dez–mai, seca jun–nov; Roraima (hemisfério norte): seca out/dez–mar, chuva abr/mai–set (F2, F3, F4). Boa Vista fica a ~2°49'N (IBGE).
