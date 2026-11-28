# FATOS oficiais — El Niño 2026 (coletado em 28/11/2026)

Fontes primárias/oficiais, consultadas por HTTP direto (sem credencial, sem YouTube). Trechos literais curtos. Quando só achei imprensa, está dito.

## 1. NOAA/CPC, dados semanais (OISST) e slides semanais
- Arquivo: https://www.cpc.ncep.noaa.gov/data/indices/wksst9120.for (consultado 28/11/2026). Colunas: Niño1+2, Niño3, Niño3.4, Niño4, cada uma com SST e anomalia (°C). Semana mais recente: **18NOV2026**.
  - Niño 1+2: SST 27.5, **anom +5.7**; Niño 3: 29.8, **+4.7**; **Niño 3.4: 30.1, +3.3**; Niño 4: 30.0, +1.4 (base 1991-2020, índice tradicional, não relativo).
- Últimas 6 linhas literais (Nino1+2 | Nino3 | Nino34 | Nino4; SST, anom):
```
 14OCT2026     26.2 5.2     29.2 4.2     29.9 3.2     29.8 1.1
 21OCT2026     26.3 5.3     29.4 4.4     30.1 3.3     29.8 1.1
 28OCT2026     26.7 5.5     29.4 4.4     30.1 3.4     30.1 1.4
 04NOV2026     27.0 5.6     29.5 4.4     30.1 3.3     30.1 1.5
 11NOV2026     27.1 5.4     29.4 4.3     29.9 3.2     29.9 1.3
 18NOV2026     27.5 5.7     29.8 4.7     30.1 3.3     30.0 1.4
```
- Slides "ENSO: Recent Evolution, Current Status and Predictions", CPC/NCEP, 23 November 2026: https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/lanina/enso_evolution-status-fcsts-web.pdf. Slide 5, texto extraído: "The latest weekly SST departures are: Niño 4 0.2ºC Niño 3.4 2.4ºC Niño 3 3.9ºC Niño 1+2 4.9ºC". ATENÇÃO: esses valores divergem do wksst9120.for (18NOV: 1.4 / 3.3 / 4.7 / 5.7); o texto do slide pode vir de semana diferente ou de figura mal extraída. Para o vídeo, usar o arquivo wksst9120.for (data explícita) ou conferir o slide visualmente.
- Slide 21: "The most recent RONI value (August-October 2026) is 2.0ºC."

## 2. ENSO Diagnostic Discussion (CPC/NCEP/NWS), emitida 12 November 2026
URL: https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso_advisory/ensodisc.shtml
- Status: "ENSO Alert System Status: El Niño Advisory".
- Sinopse: "El Niño continues to strengthen, with a strong-to-very strong El Niño likely through January-March 2027 (remaining greater than a 79% chance)."
- Valores mensais citados: "reaching +2.5°C in Niño-3.4, +3.6°C in Niño-3, and +4.4°C in Niño-1+2"; "sea surface temperature anomalies exceeded 4.0°C".
- Evento histórico: "Chances for a historic event exceeding previous El Niños dating back to 1950 (+2.5°C or more for a 3-month RONI value) are now ~60% for the October-December and November-January periods".
- Previsão: "El Niño will continue to strengthen before beginning to weaken in early 2027". Slide 23 (12/11): "El Niño is expected to persist through March-May 2027. Chances favor ENSO-neutral from April-June through June-August 2027."
- Probabilidades por trimestre (DJF/JFM): só em figura (não extraível em texto). Pelo INMET (13/11/2026, citando o CPC): DJF 2026/27 RONI central 2,28; JFM 1,79; FMA 1,23; MAM 0,74; AMJ 0,34; neutro 61% em AMJ e El Niño 38%; MJJ neutro 75%. Isso é do INMET, não lido direto na figura do CPC.
- Próxima discussão: "The next ENSO Diagnostics Discussion is scheduled for 10 December 2026."

## 3. RONI
- Definição (NWS Public Information Statement 26-05, 13/01/2026): https://www.weather.gov/media/notification/pdf_2026/pns26-05_Relative_ONI.pdf — "The Relative Oceanic Niño Index (RONI) is defined as the three month running average of the relative Niño 3.4 index." e "This anomaly is computed by subtracting the average SST anomaly of the global tropics (20 degrees N to 20 degrees S) from the Niño 3.4 regional anomaly. After the subtraction, the relative index is rescaled to match the amplitude of the traditional index."
- Oficial desde: "effective February 1, 2026" (mesmo PIS). "legacy Niño 3.4 and Oceanic Niño Index files will continue to be updated."
- Página CPC: https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/roni/ — RONI usa ERSST.v6; "RONI values may change up to two months after the initial 'real time' value is posted. Therefore, the most recent RONI values should be considered an estimate." Slides: "8/10/26: NCEI is discontinuing ERSSTv5, so RONI values have switched to ERSSTv6."
- RONI 2026 (https://www.cpc.ncep.noaa.gov/data/indices/RONI.ascii.txt): DJF -0.91; JFM -0.76; FMA -0.44; MAM -0.04; AMJ 0.49; MJJ 0.97; JJA 1.36; JAS 1.69; **ASO 1.97** (último; o slide arredonda 2.0).
- ONI (tradicional, ERSSTv5, https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt) 2026: DJF -0.39; JFM -0.21; FMA 0.11; MAM 0.46; AMJ 0.95; MJJ 1.39; JJA 1.80; JAS 2.16; **ASO 2.46** (último). Nota: a página ONI v5 do CPC diz que a tabela ONI ERSSTv6 mudou de endereço (.../enso/oni/v6/), então o arquivo oni.ascii.txt é o legado v5.
- Picos (máximo de trimestre, nos arquivos acima):
  | Evento | RONI pico | ONI pico (v5) |
  |---|---|---|
  | 1982-83 | 2.40 (DJF 1983) | 2.14 (DJF 1983) |
  | 1997-98 | 2.28 (NDJ 1997) | 2.37 (NDJ 1997) |
  | 2015-16 | 2.25 (NDJ 2015) [slide CPC: 2.3] | 2.59 (NDJ 2015) |
  Máximo de trimestre entre os dois anos de cada evento, lido nos arquivos (ex.: linha oni "NDJ 1997 28.96 2.37"; RONI "DJF 1983 2.40"). Os anos de pico por evento: 1982-83 = DJF 1983 em ambos (ONI 1982 NDJ 2.12, 1983 DJF 2.14).
- Em 2026, RONI (ASO 1.97) fica abaixo do ONI (2.46): o RONI desconta o aquecimento tropical médio.

## 4. ENFEN (Peru), Comunicado Oficial N° 20-2026, 13 noviembre 2026
- Página: https://www.gob.pe/institucion/senamhi/informes-publicaciones/8827660-comunicado-oficial-enfen-n-20-2026 ; PDF: https://cdn.www.gob.pe/uploads/document/file/10965414/8827660-comunicado-oficial-enfen-n-20-2026.pdf?v=1794613689
- Status: "Alerta de El Niño Costero". Título: "EL NIÑO COSTERO CONTINUARÍA HASTA INICIOS DE INVIERNO DE 2027".
- Magnitude: "El Niño costero (región Niño 1+2), iniciado en marzo de 2026, se mantendría con una magnitud extraordinaria hasta febrero de 2027 (...) debilitándose progresivamente hasta julio de 2027." "El Niño en el Pacífico central (región Niño 3.4) continuaría con una magnitud muy fuerte hasta febrero de 2027, iniciando posteriormente un declive que llevaría a una condición neutra en junio de 2027".
- Valor numérico da anomalia (ICEN) NÃO citado no texto do comunicado (só em figuras; texto extraído não traz número). "Figura 1. Anomalía de la temperatura superficial del mar (°C) en el Pacífico Tropical del 1 al 12 de noviembre de 2026."
- Impactos: chuva acima do normal nov/2026-jan/2027 na costa norte/central; "La temperatura del aire mantendría registros muy superiores a lo habitual en toda la costa peruana, con el registro de nuevos récords hacia el verano."
- Próximo comunicado: "lunes 30 de noviembre de 2026". (A listagem do SENAMHI mostra datas desalinhadas nos itens; vale a data dentro do PDF.)

## 5. INMET / CPTEC / Funceme
- INMET, Painel El Niño, Boletim nº 5 (29/10/2026; INMET+INPE+ANA+CEMADEN+SGB+SEDEC+CENSIPAM): https://portal.inmet.gov.br/noticias/painel-el-nino-boletim-de-outubro-e-divulgado
  - "A previsão climática para novembro de 2026 a janeiro de 2027 indica maior probabilidade de chuvas acima da faixa normal climatológica na Região Sul e em partes do Sudeste e do Centro-Oeste. Em grande parte do Norte e em áreas do Nordeste e do Centro-Oeste, predominam condições favoráveis a chuvas abaixo da normal."
  - "As temperaturas deverão ficar acima da faixa normal em quase todo o país, principalmente no Norte, enquanto o Rio Grande do Sul apresenta tendência de temperaturas abaixo da normal."
  - Sem percentuais no texto da notícia.
- INMET, 13/11/2026: https://portal.inmet.gov.br/noticias/el-niño-deve-atingir-sua-intensidade-máxima-no-trimestre-novembro-dezembro-janeiro-e-deve-persistir-até-o-outono-de-2027 — pico em NDJ 2026/27; RONI central 2,28 em DJF, 1,79 JFM (valores do CPC repassados pelo INMET).
- NÃO ACHEI o prognóstico sazonal oficial DJF 2026/27 (CPTEC/INPE-INMET-Funceme) com probabilidades. Tentei: clima.cptec.inpe.br (abre, sem a página), cptec.inpe.br/noticias (404), portal.inmet.gov.br/prognostico (404), busca web restrita a domínios oficiais. Funceme (Nordeste): NÃO ACHEI. O que existe é o boletim nº 5 acima (NDJ), mais recente achado. Boletim nº 6 provavelmente sai no fim de novembro (não achei).
- Pista não oficial federal: Epagri/Ciram (SC), 26/11/2026, DJF: chuva próxima da média e temperatura acima do normal (só SC; órgão estadual).

## 6. OMM/WMO
- Último El Niño/La Niña Update trimestral: "August 2026", 3 September 2026. Lista: https://wmo.int/publication-series/el-ninola-nina-updates ; comunicado: https://wmo.int/news/media-centre/el-nino-set-become-very-strong-raising-risks-of-extreme-weather-2027 (próximo Update trimestral não publicado até 28/11).
- Probabilidade: "exceptionally high likelihood of nearly 100%" de El Niño persistir até fevereiro de 2027.
- Intensidade: "El Niño is firmly established and will intensify into a very strong event in the coming months"; Niño 3.4 "strengthened markedly from an average +1.5 °C above normal during May-July 2026 and +2.0 °C above normal in July. Weekly values (...) ranging from approximately +2.2 °C to +2.6 °C above average" (fim de julho a meados de agosto).
- WMO Global Seasonal Climate Update, 8/10/2026: https://wmo.int/media/news/sea-surface-temperatures-reflect-strengthening-el-nino — "El Niño is firmly established and strengthening rapidly. WMO forecasts indicate a near-100 per cent likelihood that it will persist through February 2027, potentially being one of the strongest since at least 1950" (Celeste Saulo).

## 7. BoM (Austrália)
- Climate Driver Update foi descontinuado em dez/2024 ("The Bureau will no longer: issue fortnightly Climate Driver Update details"); substituído por Southern Hemisphere Monitoring: https://www.bom.gov.au/climate/enso/ (Issued 24 November 2026).
- "El Niño and positive IOD continue. A strong to very strong El Niño is underway. The weekly relative Niño3.4 index was +2.67°C for the week ending 22 November 2026, having cooled from its peak value of the event so far (+2.88°C)."
- "While this event is tracking as one of the strongest El Niño events on record, it has yet to exceed the highest monthly value in the historical record (since 1900) that occurred during the 1982–83 El Niño."
- "Most models, including the bureau's, forecast the warming in the tropical Pacific to peak in December or January, and remain above El Niño thresholds into autumn 2027. Relative Niño3.4 values are forecast to exceed the highest levels observed since reliable records began in 1950."
- IOD: "weekly IOD index has dropped to +0.53°C for the week ending 22 November 2026."
