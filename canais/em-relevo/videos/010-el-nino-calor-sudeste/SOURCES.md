# SOURCES · Em Relevo 010 · Por que o calor do Super El Niño parou antes de São Paulo (05/12/2026)

Fatos com fonte própria: `pesquisa/FATOS.md` (P = cálculo nosso sobre dado bruto oficial; F = fonte oficial/artigo, com URL). Nenhum fato vem de transcrição de concorrente; as transcrições da manada (`ref/manada-*.txt`) serviram só para o consenso do `ANGULO.md`.

## Fontes de verdade
- **P1** NOAA CPC Global Unified Temperature (Tmax diária, grade 0,5°), PSL THREDDS; anomalia set–nov/2026 e nov/2026 × 1991–2020 — `dados/scripts/cpc_tmax.py`, `dados/cpc/tmax-son2026.json`, `tmax-nov2026.json`.
- **P2** idem, set–nov/2023 e set–nov/2015 — `dados/cpc/tmax-son2023.json`, `tmax-son2015.json`.
- **P3** NASA GPM IMERG V07 (GES DISC), acumulado e anomalia set–nov/2026 × 2001–2020 — `tools/nasa_chuva.py`, `dados/nasa/imerg-SE-CO-set-nov*.json`.
- **P4** ERA5 (Copernicus/ECMWF) via Open-Meteo Archive API (CC BY 4.0): chuva e Tmax por cidade; 44 verões (dez/1981–fev/2025), dias ≥ p90 local de dez–fev 1991–2020 — `dados/scripts/era5_cidades.py`, `dados/era5/*.json`.
- **P5** NOAA OISST v2.1, anomalia diária na caixa Niño 3.4, PSL THREDDS: +3,68 °C em 03/12/2026.
- **F1–F10 (+ F9b)**: URLs e números em `pesquisa/FATOS.md` (INMET, Climatempo/INMET, CGE/Prefeitura de SP, Painel El Niño nº 6, Grimm 2003, Grimm, Barros & Doyle 2000, Kousky et al. 1984, Brasil 61/INMET).

## Bloco → fonte
| bloco | aba | fonte |
|---|---|---|
| b01 | RONDONÓPOLIS (MT) · 31 AGO 2026 | F9 (42,3 °C Rondonópolis 31/08, INMET via Climatempo); F9b (Brasília, INMET: 33,0 °C em 30/08 e 33,6 °C em 31/08, as tardes mais quentes do ano até então); foto Agência Brasil 30/08 — Thumb A |
| b02 | SÃO PAULO · SET 2026 | F1 (INMET: 253,8 mm em 14 dias > 243,1 mm de set/1983; Climatempo/INMET: mais chuvoso desde 1943); foto Agência Brasil 09/09 |
| b03 | O MAPA | frase-âncora (EMBALAGEM, sem 'frio'); P1 (CPC) — 'você' < 0:30 |
| b04 | O MAPA | pergunta do T1 + loop adiado (pago nos b37–b38) |
| b05 | O MAPA | P4 (ERA5, 7 capitais: 1982/83 = 3,6 dias; 2023/24 = 31,6; normal ≈ 9,5) — paga T3 cedo (< 1:00) |
| b06 | 1 · A LINHA | P1 (NOAA CPC Global Unified Temperature, anomalia Tmax set–nov/2026 × 1991–2020) |
| b07 | 1 · A LINHA | P1 (Goiânia +1,3; Palmas +2,5; BH +0,9; SP capital −0,7; Campo Grande −1,6) — paga T1/Thumb A |
| b08 | 1 · A LINHA | P1 (mapa dados/cpc/tmax-son2026-check.png; nov/2026 SP +0,3); F3 (calor a partir da 2ª semana de nov) |
| b09 | 1 · A LINHA | P5 (Niño 3.4 OISST 03/12/2026 = +3,68) — assinatura da temporada |
| b10 | 2 · A FAIXA DE CHUVA | P3 (GPM IMERG V07, anomalia set–nov/2026 × 2001–2020) — paga T2/Thumb B |
| b11 | 2 · A FAIXA DE CHUVA | P3 (máx. 1.150 mm em −26,05/−52,65; +200 a +600 mm; seco só N/W de MT) |
| b12 | 2 · A FAIXA DE CHUVA | F7 (Grimm, Barros & Doyle 2000; Kousky et al. 1984: jato subtropical reforçado → frentes semiestacionárias) + P3 (a faixa medida como rastro) — palavras nossas; crivo-ângulo r1: amarrado ao dado |
| b13 | 2 · A FAIXA DE CHUVA | consequência (P1 × P3) + callback ao 008 (1BDzrSF9Xic) |
| b14 | 2 · A FAIXA DE CHUVA | F5 (INMET), F7 (mais forte no inverno–primavera) — obrigação do EMBALAGEM |
| b15 | 3 · 2023 × 2026 | P2 (CPC set–nov/2023: SP +3,3; Cuiabá +4,0; Campo Grande +2,3) |
| b16 | 3 · 2023 × 2026 | F8 (INMET 37,7 °C em 13/11/2023); P1 × P2 (+3,3 − (−0,7) = 4,0) |
| b17 | 3 · 2023 × 2026 | P4 (ERA5 chuva set–nov: 2023 PoA 199%, SP 106%; 2026 SP 202%, PoA 110%) |
| b18 | 3 · 2023 × 2026 | P4 (Porto Alegre–São Paulo ≈ 850 km; ERA5 2023 Goiânia 51% / +3,1) |
| b19 | 3 · 2023 × 2026 | P2 (CPC set–nov/2015: Campo Grande −0,9; Goiânia +3,1; BH +3,3) |
| b20 | 3 · 2023 × 2026 | CTA ponte (~4:00) |
| b21 | 4 · DE QUE LADO VOCÊ ESTÁ | F1 (set), F2 (CGE out 220,3 mm, 2º desde 1995), F3 (INMET nov, 3º desde 1961); P4 (ERA5 202%) |
| b22 | 4 · DE QUE LADO VOCÊ ESTÁ | P4 (ERA5 Rio 168%), P1 (CPC Rio −0,2 na estação; nov +1,2) |
| b23 | 4 · DE QUE LADO VOCÊ ESTÁ | P1 (CPC Campo Grande −1,6), P4 (ERA5 CG 158%, Curitiba 169%), F10 (frente de 03–04/12, CG ≤ 27 °C) |
| b24 | 4 · DE QUE LADO VOCÊ ESTÁ | P1 (Goiânia +1,3; Brasília +0,7), F9 (alerta vermelho 26–30/09; 41 °C previstos em Cuiabá) |
| b25 | 4 · DE QUE LADO VOCÊ ESTÁ | P4 (ERA5 BH 187%), P1 (CPC BH +0,9; nov +2,2) — exceção dita em voz alta (lição 007) |
| b26 | 4 · DE QUE LADO VOCÊ ESTÁ | P1 (CPC Palmas +2,5; Cuiabá +0,3; nov +2,0) |
| b27 | 4 · DE QUE LADO VOCÊ ESTÁ | transição (abre o cap. 5 na mesma frase) |
| b28 | 5 · 44 VERÕES | P4 (ERA5 via Open-Meteo; Tmax dez–fev ≥ p90 local 1991–2020; normal 9,1–10,0) |
| b29 | 5 · 44 VERÕES | P4 (média das 7: 18,0 × 8,6; Cuiabá 28,5; Goiânia 19,8; SP 15,2) — paga T3/Thumb C ('2×') |
| b30 | 5 · 44 VERÕES | P4 (2023/24 = 31,6, máximo da série; Cuiabá 57; CG 49; SP 29; chuva SP 77%, CG 46%) |
| b31 | 5 · 44 VERÕES | P4 (1982/83 = 3,6 dias; CG 0; anomalia média −0,99 °C = 2º mais fresco dos 44) |
| b32 | 5 · 44 VERÕES | P4 (chuva DJF 1982/83: BH 158%, Goiânia 150%, SP 129%) — paga o loop menor |
| b33 | 5 · 44 VERÕES | P4 (SP DJF 2014 = 36 dias), F5 (não se atribui um evento só ao El Niño) |
| b34 | 6 · O VERÃO QUE COMEÇA | F4 (Painel El Niño nº 6, nov/2026: 79% muito forte, 19% forte) |
| b35 | 6 · O VERÃO QUE COMEÇA | F4 (CPTEC/INMET/Funceme dez–fev: chuva normal a acima no Sul/Sudeste; temperatura acima em grande parte do país) |
| b36 | 6 · O VERÃO QUE COMEÇA | F6 (Grimm 2003, J. Climate 16: inversão primavera → janeiro, retroalimentação solo–atmosfera) |
| b37 | A RESPOSTA | P1, P3, P2, P4 — síntese pelos números do próprio vídeo |
| b38 | A RESPOSTA | P4 (Cuiabá 28,5 × 8,4 = 3,4×), P1/P2 (Goiânia +1,3 em 2026, +2,3 em 2023, +3,1 em 2015) — pagamento do loop do b04 |
| b39 | A RESPOSTA | F4, F6, P4 — pagamento do loop (São Paulo), com probabilidade |
| b40 | A RESPOSTA | fecho útil (INMET; Defesa Civil 40199) |

## Cota de dados/cenas próprios (bíblia: ≥ 40% fora da manada)
Dados/cenas principais do roteiro e se aparecem em alguma transcrição da manada (`ANGULO.md`, 7 vídeos):

| dado/cena | fonte | na manada? |
|---|---|---|
| Rondonópolis 42,3 °C (31/08) + Brasília dia mais quente (30/08) | F9, foto Agência Brasil | não (CNN cita a onda de set sem números de MT) |
| SP: setembro recorde (passou 1983; mais chuvoso desde 1943) | F1 | não |
| A linha no mapa de Tmax set–nov/2026 (SP −0,7 × Goiânia +1,3, Palmas +2,5, CG −1,6) | P1 | não |
| Termômetro do Pacífico +3,68 °C (03/12) | P5 | não |
| Faixa de chuva IMERG (+200 a +600 mm; 1.150 mm no PR) | P3 | parcial (JSk 1:06–1:23/3:52–4:17 diz, sem número, que as frentes se concentram no centro-sul e o calor fica no centro-norte; aqui medido no satélite) |
| Mecanismo: jato reforçado + frentes lentas no Centro-Sul | F7 | parcial (BAf fala em 'barreira', com outra imagem; não usada) |
| Efeito mais forte no inverno–primavera; verão variável | F5, F7 | não |
| 2023: SP +3,3, Cuiabá +4,0 | P2 | não |
| SP 37,7 °C em 13/11/2023 | F8 | não |
| Faixa em PoA (199%) em 2023 × SP (202%) em 2026; ~850 km | P4 | não |
| 2015: mesma linha (CG −0,9; Goiânia +3,1; BH +3,3) | P2 | parcial (IGg 5:01 cita 2015 com MS chuvoso × Goiás quente, sem número; aqui medido) |
| SP: 2º outubro do CGE, 3º novembro desde 1961 | F2, F3 | não |
| Rio 168% / nov +1,2 | P4, P1 | não |
| Campo Grande −1,6 / 158%; frente de 03–04/12 (≤ 27 °C) | P1, P4, F10 | não |
| Alerta vermelho fim de set, 41 °C previstos em Cuiabá | F9 | parcial (CNN: onda de calor, sem Cuiabá) |
| BH na borda (187% de chuva e +0,9) | P4, P1 | não |
| Palmas +2,5; Cuiabá +0,3 / nov +2,0 | P1 | não |
| 44 verões: El Niño forte = 18 × 8,6 dias (2×) | P4 | não |
| 2023/24 = 31,6 dias (máx. da série); Cuiabá 57; CG 49 | P4 | não |
| 1982/83 = 3,6 dias; CG 0; 2º verão mais fresco | P4 | não |
| 1982/83 chuvoso (BH 158%, SP 129%) | P4 | não |
| 2014 sem El Niño: 36 dias em SP | P4 | não |
| Painel El Niño nº 6 (79%; chuva normal/acima; temperatura acima) | F4 | não (manada cita NOAA genérico) |
| Inversão primavera → janeiro (Grimm, UFPR) | F6 | não |
| Cuiabá 3× os dias de calor; Goiânia acima nas 3 primaveras | P4, P1/P2 | não |

**Resultado: 25 dados/cenas; 21 fora da manada e 4 parciais (84%; meta 40%; conferido pelo crivo de ângulo r1).**

## Pendências de checagem (etapa 2, antes da voz)
- Niño 3.4 do dia da voz (P5).
- Totais finais de setembro e novembro em SP (a fala usa só as posições: 'mais chuvoso desde 1943', '2º outubro da série da prefeitura', '3º novembro desde 1961').
- 42,3 °C em Rondonópolis: confirmar no INMET se segue a maior do ano até 31/08 (fala não diz 'do país'; só o número e o lugar).
