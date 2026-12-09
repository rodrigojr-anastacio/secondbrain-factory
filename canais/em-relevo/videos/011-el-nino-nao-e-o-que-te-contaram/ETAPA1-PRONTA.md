# ETAPA 1 PRONTA · em-relevo/011 · Super El Niño: duas réguas e um mapa de chuva · 09/12/2026
`youtube.videos` id 82 · status `roteiro` · título = T1.

## Ângulo (1 linha)
O mesmo Pacífico é o maior desde 1950 na régua tradicional da NOAA (ONI 2,73) e ainda não é na régua oficial (RONI 2,15 × 2,40 de 1983). A diferença é o piso dos trópicos (+1,53 °C, medido por nós), e o RS, que ouviu falar na maior chuva, ficou com 81% do normal em out–nov (IMERG, nosso), contra 194% no El Niño mais fraco de 2023.

## Pares aprovados (crivo de embalagem: r1 0/3 · r2 1/3 · **r3 2/3**; exceção da r3, vídeo segue com 2 pares)
| par | título | padrão do título | thumb (padrão · texto) | aprovado em |
|---|---|---|---|---|
| **A** | "Super El Niño: pelo termômetro antigo é o maior; pela NOAA, ainda não" (69) | Super El Niño + afirmação | `conflito-xvy`: o mesmo Pacífico de 07/12 em duas faixas (como é × menos o piso) · "QUAL RÉGUA?" | r2 (mantido na r3) |
| **C** | "O maior El Niño do termômetro antigo, e o RS com menos chuva que o normal na primavera" (86) | contraste medido com lugar | `mapa-lugar`: o RS em silhueta com a chuva IMERG out–nov 2026 (marrom = abaixo) · "E A CHEIA?" + "RS" + selo CHUVA · OUT–NOV 2026 | r3 |
| ~~B~~ | "Super El Niño: a régua nova da NOAA que muda o tamanho dele" | — | reprovada na r2 (régua isolada = `objeto-simbolo`) e na r3 ("2,15" gigante = mesma composição da vizinha 010-C) | **fora do vídeo** |
Relatórios: `embalagem/crivo-r1.md`, `crivo-r2.md`, `crivo-r3.md` (= `CRIVO.md`). Prévias: `embalagem/previa-{a,c}-r3-1280.jpg`, `previas-r3-320-com-titulo.jpg`. Variantes A e C em `youtube.embalagem_variantes` (gravadas direto por SQL, com nota: `embalagem_variantes.py registrar` exige A, B e C).

## Promessa e onde o roteiro paga (tempos estimados; conferir na `legendas.srt`)
"Pela régua tradicional da própria NOAA o Super El Niño já é o maior desde 1950 (2,73); pela régua oficial desde fevereiro, ainda não (2,15 × 2,40); e o RS ficou abaixo do normal em out–nov. O vídeo mostra as duas réguas, por que discordam e o que isso muda para a chuva da sua cidade."
| promessa | bloco | tempo est. |
|---|---|---|
| Chão do Sul: Porto Alegre 20/11/2023 (Sentinel-2) | b01 | 0:00 |
| Frase-âncora literal (maior na régua tradicional · RS abaixo do normal · 2023 quase o dobro do normal) | b02 | 0:09–0:28 |
| "A própria NOAA diz que este ainda não é o maior" + 1º "você" | b03 | 0:28–0:31 |
| Pergunta + loop adiado ("em que mapa olhar… não é o do Pacífico") | b04 | 0:39 |
| ONI 2,73, "maior desde 1950", "régua tradicional da própria NOAA" (T1 1ª metade, T3) | b06–b07 | ~1:23 |
| O Sul em três primaveras por estado: RS 81/194/156%, SC, **PR 172% = exceção**, AM 65% (T3, Thumb C) | b09–b15 | 2:15–4:25 |
| A régua: RONI oficial desde 01/02/2026, 2,73 → 2,15, 1983 2,40 / 1997 2,28 / 2015 2,25, 4º lugar (T1 2ª metade) | b16–b18 | 4:28–5:30 |
| CTA ponte | b19 | ~5:30 |
| O piso dos trópicos, as duas leituras do mesmo dia (Thumb A) | b20–b22 | 5:44–6:40 |
| O boletim lido ("super" ausente; forte a muito forte; histórico = RONI ≥ 2,5, ~60%) | b25–b27 | 7:25–8:25 |
| 2023 mais fraco e mais chuvoso; "não garantidos"; três centros de chuva (T3) | b28–b31 | 8:25–9:45 |
| **A RESPOSTA** (título fechado: tradicional sim · oficial ainda não · ~60%) | b33 | ~10:08 de ~11:32 (88%) |
| Pagamento do loop: a chuva se lê no mapa da chuva (satélite, INMET, Painel) | b35 | ~10:46 |

## Roteiro
36 blocos · ~1.970 palavras faladas (números por extenso) · 9.986 caracteres no TTS · **~11:30 estimados**. `shared/roteiro.py` → `shared/blocos.json`, `SCRIPT.md` = `ROTEIRO.md`. Fontes e cota em `SOURCES.md` (18 dados/cenas principais, 14 fora da manada = 78%).
- **SIMILARIDADE: 26/100** (`SIMILARIDADE.md`). O pico é contra o nosso 002 (25,8: anos e valores do RONI obrigatórios) e o 010 (23); a manada fica ≤ 1.
- **Crivo de ângulo: APROVADO na r2** (`CRIVO-ANGULO.md`; r1 em `roteiro-crivo/crivo-angulo-r1.md` com o roteiro r1 em `roteiro-crivo/roteiro-r1.py`).
- Storyboard: `STORYBOARD.md`, `storyboard.json`, `cenas.json` (de `shared/storyboard.py`). 36 planos, ~167 eventos, **zero IA**, imagem real a cada ≤ 76 s.

## Notas para a etapa 2
1. **Thumbs: só 2 (A e C).** Para a C, a arte final usa o **gradiente real e simétrico** da `tools/nasa_chuva.py --anomalia` (condição do crivo r3), e não a prévia saturada em duas cores (`embalagem/kit/previas_r3.py thumb_c` multiplica por 1,7). Para a A, as duas faixas com recorte, escala e limiar idênticos, divisória visível a 320 (crivo r2). `entrega/thumbnail.jpg` = A. O "Testar e comparar" recebe 2 thumbs e 2 títulos (T1, T3).
2. **Antes da voz, atualizar com o dado do dia:** OISST (`dados/scripts/baixa_011.sh <dia do ano>` + `reguas_011.py`): o b05 diz "No dia 1º de dezembro, ele chegou a 3,80" (pico). Se houver dia maior, troque o dia e o valor. Conferir também RONI/ONI (revisões), semanal CPC, BoM (b18), página F4 de categorias (b24 "moderado"), resumos F7 e F10 (Grimm, Barros & Doyle 2000) e o boletim da NOAA de 10/12. Se ele sair antes da voz e mudar 79%/60%, atualize b25, b26 e b33; senão, mantenha "boletim de 12 de novembro" / "boletim de novembro".
3. **Mídias a baixar** (lista com plano B em `STORYBOARD.md` e no topo de `shared/storyboard.py`):
   - foto de chão da cheia de nov/2023 em Porto Alegre/ilhas (Agência Brasil CC BY; gente de longe);
   - foto da estiagem 2026 no Amazonas (nunca Rio Negro 2023);
   - opcional: Guaíba normal em 2026;
   - documentos PNS 26-05 e Painel nº 6;
   - fichas dos artigos F7.
   Já baixados: Sentinel-2 (`dl/commons/`), boias NOAA (`dl/boias/c1, c2, c6`), Pitanga AEN (pasta do 008).
4. **Conferir na `legendas.srt`:** 1º "você" (alvo ≤ 0:30, estimado 0:31: se passar, encurte o b01), ONI 2,73 ≤ 1:30, frase-âncora ≤ 0:35, Sul por estado ≤ ~3:30, régua/2,15 ≤ ~5:00, piso ≤ ~6:15, título fechado depois de ~75%.
5. Voz e cadência como no 010 (`shared/gera_voz_eleven.py`, `normaliza_pt.py`: "RONI" → "Rôni", "ONI" → "Ôni" já no `extenso`). Teto da etapa 2: US$ 3 (BRIEF).
6. Créditos na descrição: NOAA (CPC ONI/RONI/boletim; NCEI OISST; Photo Library), NASA (GPM IMERG/GES DISC; GIBS Blue Marble), IBGE (malha), Copernicus/UE (Sentinel-2), AEN-PR, Agência Brasil, Bureau of Meteorology, Painel El Niño, artigos (van Oldenborgh 2021; L'Heureux 2024; Grimm, Barros & Doyle 2000). Cards: 008 `1BDzrSF9Xic` e 010 `jvu9nGBS6P0`.

## Pendências
- `tools/rotinas/embalagem_variantes.py registrar` não aceita 2 pares (exceção da r3). A e C foram gravados por SQL direto. O `pacote-youtube` deve regravar só A e C, ou a ferramenta precisa aceitar 2 letras. Não mexi nela (fora dos caminhos deste job).
- T3 tem 86 caracteres: no feed do celular, o "na primavera" pode ser cortado (aceito no crivo r3).
