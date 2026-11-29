# ETAPA 1 PRONTA: Em Relevo 008, Super El Niño — o Pacífico passou 1997 e 2015 (28/11/2026)

`youtube.videos` **id 67** (em-relevo, nº 8, status `roteiro`, título = T1). Pasta: `canais/em-relevo/videos/008-el-nino-pacifico-passou-1997-2015/`. E1 da temporada "Super El Niño no mapa". Custo da etapa 1 em dinheiro: **US$ 0** (Data API ~60 unidades, `search.list` 0; dados NOAA/NASA grátis; detector sem tradução paga relevante; crivos na cota do Max).

## Ângulo (1 linha)
**As três réguas do Pacífico, medidas por nós no dado bruto NOAA OISST** — valor (Niño 3.4 diário 3,54 °C em 27/11 × picos de 1982/1997/2015), tamanho (mancha ≥ 3 °C = 14,3 mi km² > Brasil; ≥ 2 °C = 2× a de 2015/1997 no mesmo dia), lugar (encostou na costa: Niño 1+2 +6,5 °C) — a régua relativa da NOAA (RONI 1,97, ainda atrás) e o que o satélite de chuva da NASA já mediu no Brasil (PR 176%, AM 62%, RS 78%). `ANGULO.md`.

## Embalagem aprovada (crivo **r3**, 3 de 3)
| par | título | padrão do título | thumb (padrão) | texto |
|---|---|---|---|---|
| **A** | **O Pacífico passou 1997 e 2015: o que o Super El Niño já faz com o Brasil** (72) | Lugar como sujeito + ultrapassagem com marco de tempo + Brasil (controle) | `mapa-lugar`: costa do Peru e Andes de perto em satélite claro, a água real OISST em brasa colada na cordilheira, Brasil contornado atrás | "ENCOSTOU" |
| **B** | **A mancha de mar quente do Super El Niño que já é maior que o Brasil** (67) | O/A [coisa concreta] que [faz algo] | `conflito-xvy` (comparação de escala): mancha real ≥ 3 °C × Brasil de satélite na mesma escala, fundo claro, costa da América do Sul | "E NO BRASIL?" |
| **C** | **Super El Niño: do Pacífico ao Paraná, o que já mudou na chuva** (60) | Super El Niño + trajeto Pacífico → estado + consequência | `cena-acao`: foto aérea real (IAT/AEN, CC0) da cheia em Pitanga (PR), 05/11/2026, sem pessoas | "PARANÁ" (rótulo) |
Histórico: **r1 1/3** (A ok; B "E SOBRA?" repetia o tamanho do T2 e ecoava o "E AINDA SOBRA?!" do @omapaexplica; C "o termômetro marca o maior valor desde 1981" = fórmula de recorde dos clones + curva de linhas sem evidência) → **r2 2/3** (B "E NO BRASIL?" ok; C "o Paraná com quase o dobro da chuva. E o Rio Grande do Sul?" vendia um vídeo de PR × RS) → **r3 3/3**. `embalagem/crivo-r1..r3.md`, `EMBALAGEM-r1/r2.md`. Registrado em `youtube.embalagem_variantes` (A/B/C = mapa-lugar, conflito-xvy, cena-acao). Prévias reais (código US$ 0): `embalagem/previa-{a,b,c}-1280.jpg`, `previas-320-com-titulo.jpg`.

**Promessa:** medido no dado bruto do satélite, o Pacífico de 2026 passou 1997 e 2015 no termômetro, a mancha de mar quente já é maior que o Brasil e encostou na América do Sul — e o mapa mostra o que isso já fez com a chuva do Brasil e o que pode fazer até fevereiro.

**Onde o roteiro paga** (tempos estimados no `SCRIPT.md`; hook a ~198 pal/min):
- **b01 (0:00–0:10):** Pitanga, 05/11, foto do viveiro alagado + "o satélite da NASA mediu 176% da chuva normal" no PR (paga T3/Thumb C; "você" no b04).
- **b02–b03 (0:10–0:30): frase-âncora** "A 10 mil km dali, o Pacífico estava 3,5 °C acima do normal. Os três maiores El Niños desde 1981… nunca chegaram a isso. Nem 1982. Nem 1997. Nem 2015." — a 1ª frase termina em **~0:21** (obrigação era ≤ 0:20: conferir na `legendas.srt`; se passar, acelerar o b01).
- **b04 (~0:31–0:50):** pergunta do T1 + "a chuva da sua cidade" + loop adiado (contorno de 2015).
- **b05 (~0:50–1:01):** tamanho — 14,3 mi km² × Brasil 8,5 (paga T2/Thumb B; o crivo de ângulo pediu o tamanho **depois** da pergunta, por isso passou de 0:45 para ~0:55).
- **b06–b09 (~1:01–2:00):** termômetro do Pacífico + curvas 1982/1997/2015/2026 + semanal CPC (paga T1 e a assinatura da temporada).
- **b14 (~3:00):** "encostou" (Thumb A). **b19–b22 (~4:20–5:40):** virada RONI (1,97 × 2,25/2,28/2,40; ~60% de chance). **b23–b31:** IMERG região por região (paga "E NO BRASIL?" e "o que já mudou na chuva"; RS 78% no b29). **b36–b38 (~9:10–9:55):** A RESPOSTA + pagamento do loop (contorno de 2015 cabe duas vezes).

## Roteiro e portões
- `shared/roteiro.py` → `shared/blocos.json` (**40 blocos, 1.746 palavras, 8.840 caracteres** no TTS, **~10:18** estimados); leitura em `SCRIPT.md`/`ROTEIRO.md`; fatos em `pesquisa/FATOS.md` (+ `FATOS-oficiais.md` com URLs e trechos literais); bloco → fonte e cota em `SOURCES.md` (**71–76%** fora da manada; meta 40%).
- **Detector de cópia: 20/100** (`SIMILARIDADE.md`): maior = o **nosso 002** (posto como referência de propósito, lição do 007), por anos e números obrigatórios; **manada ≤ 4/100**.
- **Crivo de ângulo: r2 APROVADO** (r1 reprovou só o hook: "Pacífico recorde + faixa maior que o Brasil" era a abertura do Cosmos Brutal `A_DD4hC8UoQ` → o hook passou a abrir em Pitanga). Recomendações da r2 aplicadas (RONI em 1 frase, "você" no hook, distância 80 km, "quase não sai de lá"). `roteiro-crivo/crivo-angulo-r1..r2.md`, `CRIVO-ANGULO.md`.
- Storyboard: `STORYBOARD.md`, `shared/storyboard.py` → `shared/storyboard.json`, `shared/cenas.json` (**zero IA**; 17 mídias/dados, ~146 eventos, ~14/min; imagem real a cada ≤ 71 s).

## O que a etapa 2 precisa saber
1. **Atualizar os números no dia da voz** (em segundos): `dados/scripts/oisst_calc.py` (`dados/scripts/baixa_oisst.sh <idx do dia>` → `~/cache/tmp/el008/`; atenção: o `oisst_calc.py` hoje fixa o 1º índice em 273/300 e os anos 2015/1997 no mesmo índice do dia) e o semanal do CPC (`wksst9120.for`, sai às segundas). Se o diário de 2026 cair abaixo de 3,29, a frase-âncora usa o pico (3,7 em 23/11) com a data; se a área ≥ 3 °C cair abaixo de 8,5 mi km², o T2 e a Thumb B mudam para a data do pico de área (avise antes do pacote).
2. **Conferir antes da voz:** F12 (frase do NCEI sobre o OISST = satélite + boias + navios), H1 (resumo do Sci Rep 2016), licença CC0 da AEN na página de galerias (o crivo r3 conferiu em 28/11), município do pico de 868 mm (o roteiro diz só "centro-sul", "a uns 80 km do viveiro").
3. **Mídias a baixar** (lista e licenças em `STORYBOARD.md`): foto NOAA de técnicos numa boia TAO (b02/b06), GOES-18 do Pacífico no dia da voz (b10, b13, b22), costa norte do Peru (Commons, b15), navio/boia NOAA (b19), rio Negro/Manaus com data (b28), RS em nov/2026 sem tragédia (b29), NASA EO Amazônia 2015 (b35), Defesa Civil AEN (b39). Já baixadas: Pitanga ×3 e DER (`dl/fotos-candidatas/`). Camadas IMERG AM/PR/RS/Brasil em `dados/nasa/`.
4. **Voz ElevenLabs** (Fernanda, `eleven_v3`) ou reserva Fish #NATASHA drama-3, `--video 67`. ~8.800 caracteres. Hook = b01–b05 (marcha 1). **Pronúncia:** Pitanga, NOAA ("NOA"), NASA ("NÁSA"), INMET ("INMÉT"), Niño ("ninho"), ENFEN, RONI (se aparecer na tela, não é falado), "Scientific Reports" (inglês), "40199" (por extenso no `fala_tts`).
5. **Thumbs A/B/C, uma por conceito** (código US$ 0): A = `temporada-el-nino/thumbs/kit/r3.py` (e1-A, com o OISST do dia); B = `embalagem/kit/previas.py b_escala` ("E NO BRASIL?"); C = `previas.py c_foto` (foto original da AEN, 1350 px; rótulo "PARANÁ": o crivo r3 sugeriu decidir branco × amarelo pela leitura a 320 e registrar). Prévia 320 ao lado de `embalagem/mosaico.jpg`.
6. **Pacote:** A = T1, B = T2, C = T3 com o padrão de cada par no `youtube.txt`; regravar `variantes.json` + `embalagem_variantes.py registrar`. Créditos: NOAA (OISST/NCEI/PSL, CPC, GOES, Photo Library), NASA (GPM IMERG/GES DISC, Blue Marble/GIBS, Earth Observatory), ENFEN (Peru), INMET, BoM, Jiménez-Muñoz et al. 2016 (Sci Rep), Foto: IAT/AEN e DER/AEN (CC0), Natural Earth/IBGE, trilha conforme o 007. Sem "morte" em título/descrição/tags. Card/tela final para o 002 (`FeSLzHvlkbo`); sem próximo vídeo.
7. Render só no Runpod (`tools/render_runpod.sh`, em partes), pré-QA visual antes; nada em `/tmp`. **Teto US$ 3.**

## Pendências (não bloqueiam)
- `watch.py` da referência de forma não rodou (as transcrições completas da manada cobriram hook e estrutura).
- Frase-âncora termina em ~0:21 na estimativa (obrigação ≤ 0:20) e o tamanho entra em ~0:55 (obrigação ≤ 0:45, movido a pedido do crivo de ângulo): conferir na `legendas.srt`; se preciso, encurtar o b01.
- Evidência da Thumb B é de nicho amplo (Geoverso 5,0×; Eixo Político 2,0× com mediana de 2 vídeos) — aceita no crivo como exploração.
