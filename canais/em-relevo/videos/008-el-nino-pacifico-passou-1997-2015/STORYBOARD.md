# Storyboard: Em Relevo 008 (Super El Niño: o Pacífico passou 1997 e 2015)

Etapa 1 (28/11/2026). Fonte: `shared/storyboard.py` → `shared/storyboard.json`, `shared/cenas.json` (regenere com `python3 shared/storyboard.py`). Duração estimada **~10:16**; 40 blocos; ~146 eventos visuais (~14/min, alvo 2–4 s por evento); tempo por estilo: A 202 s · B 118 s · G 178 s · doc 118 s. **Zero imagem de IA**; 17 mídias/dados distintos, 12 fotos reais; custo de imagem US$ 0.
Fotos reais nos tempos ~0:00, 0:09, 1:03, 2:07, 2:52, 3:19, 4:30, 5:27, 6:03, 6:27, 6:52, 7:02, 7:53, 8:37, 9:45 (maior intervalo ~71 s; regra da temporada: imagem real a cada ≤ 60–90 s, completar com satélite real NASA nos trechos de dado).

## Linguagem visual (a do 002/005–007, visual v2)
- **A = satélite** (Blue Marble + relevo ETOPO/SRTM) para lugar e impacto; **B = relevo editorial** (navy) para dado e rótulo; **G = dado de satélite sobre o relevo** (OISST em brasa, IMERG laranja × azul); **doc = papel claro** para as curvas do termômetro e as barras.
- Câmera sempre em movimento até 2:00 (regra da temporada: nada de crossfade parado antes de 2:00); trocas A↔B só no corte; cada evento amarrado à palavra (gatilho) na etapa 2. Legenda só LUGAR · DATA; créditos só na descrição.

## Assinaturas e fio condutor
1. **O termômetro do Pacífico** (b02–b03, b06–b10, b36): a faixa Niño 3.4 desenhada no globo + as 4 curvas diárias OISST (1982/1997/2015 em cinza, 2026 em brasa). Mesma peça para toda a temporada.
2. **A mancha na mesma escala** (b05, b11–b12, b38): o Brasil de satélite recortado sobre a mancha ≥ 3 °C (projeção de áreas iguais) e o contorno tracejado de 2015 (≥ 2 °C) que paga o loop.
3. **Encostou** (b14–b16, b36): o bloco oblíquo da costa do Peru e dos Andes, com a água em brasa no pé da cordilheira (a cena da Thumb A).
4. **As três réguas** (b10, b36–b37): VALOR · TAMANHO · LUGAR (+ a régua relativa em cinza).

## Peças novas (prioridade; simplifique de baixo para cima se faltar tempo)
1. **Curvas do Niño 3.4** (dados/oisst-008.json; atualizar até o dia da voz com `dados/scripts/oisst_calc.py` + as séries 1982/1997/2015 já salvas).
2. **Mancha ≥ 3 °C / ≥ 2 °C em projeção de áreas iguais + Brasil recortado** (código das prévias em `embalagem/kit/previas.py` e `temporada-el-nino/thumbs/kit/`; grades OISST de 27/11 de 2026/2015/1997 em `~/cache/tmp/el008/a*.ascii`; contorno 2015 a partir de a2015).
3. **Bloco oblíquo da costa** (kit `r3.py` da temporada, mesmo still da Thumb A).
4. **Camadas IMERG** — já geradas para AM/PR/RS (`dados/nasa/`); Brasil em `~/cache/tmp/elnino/imerg/br-out-nov-anomalia-camada.png` (copiar para `dados/nasa/`).
5. Barras (CPC semanal, Niño 1+2, RONI), medidor de probabilidade, linha do tempo e cards: componentes existentes do 002/007.

## Mídias reais e dados
| arquivo | blocos | licença/crédito (descrição) | status |
|---|---|---|---|
| `dados/nasa/` | b22, b23, b31 | NASA GPM IMERG (GES DISC), domínio público | gerado |
| `dados/nasa/imerg-AM-anomalia-camada.png` | b27 | NASA GPM IMERG (GES DISC), domínio público | gerado |
| `dados/nasa/imerg-PR-anomalia-camada.png` | b01, b24 | NASA GPM IMERG (GES DISC), domínio público | gerado |
| `dados/nasa/imerg-RS-anomalia-camada.png` | b29 | NASA GPM IMERG (GES DISC), domínio público | gerado |
| `dados/oisst-008.json` | b02, b05, b07, b08, b12, b38 | NOAA OISST v2.1 (NCEI/PSL), domínio público | gerado |
| `dl/fotos-candidatas/01-pitanga-aereo-cheia-2.jpg` | b01 | Foto: IAT/AEN (galeria CC0) | baixada |
| `dl/fotos-candidatas/02-pitanga-agua-marrom-rodovia.jpg` | b24 | Foto: IAT/AEN (galeria CC0) | baixada |
| `dl/fotos-candidatas/03-rio-marrom-sobre-rodovia-der.jpg` | b26 | Foto: DER/AEN (galeria CC0) | baixada |
| `dl/fotos-candidatas/04-pitanga-aereo-cheia-1.jpg` | b32 |  |  |
| `dl/fotos/aen-defesa-civil.jpg` | b39 | AEN (galeria CC0) | A BAIXAR na etapa 2 |
| `dl/fotos/commons-costa-norte-peru.jpg` | b15 | Wikimedia Commons, licença a conferir por arquivo | A BAIXAR na etapa 2 |
| `dl/fotos/commons-rio-negro.jpg` | b28 | Commons/Agência Brasil (CC BY 3.0 BR), data a conferir | A BAIXAR na etapa 2 |
| `dl/fotos/commons-rs-nov-2026.jpg` | b29 | Commons/AEN-RS/Agência Brasil, licença a conferir | A BAIXAR na etapa 2 |
| `dl/fotos/nasa-eo-amazonia-2015.jpg` | b35 | NASA Earth Observatory (domínio público) | A BAIXAR na etapa 2 |
| `dl/fotos/noaa-navio-boia.jpg` | b19 | NOAA (domínio público) | A BAIXAR na etapa 2 |
| `dl/fotos/noaa-tao-boia.jpg` | b02, b06 | NOAA (domínio público) | A BAIXAR na etapa 2: NOAA Photo Library/PMEL, boia TAO com técnicos |
| `dl/goes/goes18-geocolor-pacifico.jpg` | b10, b13, b22 | NOAA/NESDIS GOES-18 (domínio público) | A BAIXAR na etapa 2 (dia da voz) |

## Plano por bloco
| bloco | t est. | estilo | plano | camadas |
|---|---|---|---|---|
| b01 | 0:00 | A | Abre na FOTO real de Pitanga em tela cheia (drone, água cor de ferrugem, galpões verdes ilhados), com leve push-in; na palavra 'satélite', a foto encolhe para um canto e a câmera sobe para o Paraná de satélite com a camada IMERG em azul. | cartão PITANGA (PR) · 5 NOV 2026 · na palavra 'cento e setenta e seis': ficha 176% DA CHUVA NORMAL (1 OUT–25 NOV) |
| b02 | 0:09 | A | A câmera sobe do Paraná, atravessa o continente e os Andes e desce sobre o Pacífico equatorial (globo Blue Marble); a anomalia OISST de 27/11 acende em brasa. No meio do voo, por 2 s, a FOTO NOAA de técnicos numa boia TAO (gente no oceano: quem mede). | régua 10 MIL KM entre Pitanga e o meio do Pacífico · na palavra 'três vírgula cinco': termômetro grande +3,5 °C · 27 NOV 2026 · selo pequeno OISST (NOAA) |
| b03 | 0:21 | doc | Três cartões de ano entram e são riscados em sequência, no ritmo da fala: 1982 · 1997 · 2015 (cada um com o seu valor máximo de out–nov ao lado: 2,47 · 2,58 · 3,29), e o 2026 em brasa por cima. | ficha 3,5 · 2026 (MÉDIA DO DIA · TERMÔMETRO TRADICIONAL NOAA) · ficha semanal oficial 3,3 · 18 NOV (CPC) |
| b04 | 0:30 | A | Volta ao globo; a câmera gira devagar para pôr o Brasil e o Pacífico no mesmo quadro (a mancha à esquerda, o Brasil à direita). | pergunta: O PACÍFICO PASSOU 1997 E 2015. O QUE ISSO JÁ FAZ COM O BRASIL? · subtítulo: E ATÉ FEVEREIRO? · na palavra 'mancha de 2015': contorno tracejado aparece 1 s e some (o loop) |
| b05 | 0:51 | G | ASSINATURA 2: a mancha ≥ 3 °C de 27/11 recortada e posta na projeção de áreas iguais; o Brasil de satélite desliza por cima, na mesma escala (a cena da Thumb B, em movimento). | contador 14,3 MI KM² (≥ 3 °C · 27 NOV 2026) · contador BRASIL 8,5 MI KM² |
| b06 | 1:03 | A | ASSINATURA 1: sobre o globo, o retângulo da faixa Niño 3.4 (5°S–5°N, 170°W–120°W) se desenha em linha branca; a câmera desce até ele; a água dentro dele pulsa. | aba 1 · O TERMÔMETRO DO PACÍFICO · rótulo FAIXA NIÑO 3.4 · NOAA · régua LIMITE DO EL NIÑO: +0,5 °C |
| b07 | 1:19 | doc | As curvas diárias do Niño 3.4 (OISST, média móvel 7 dias, 1/10–27/11) se desenham da esquerda para a direita: 1982 (cinza claro), 1997 (cinza), 2015 (azul-ardósia, chega a 3,3). | eixo só com 1 OUT · 1 NOV · 27 NOV · rótulos de ano na ponta de cada linha · linha de referência 3,29 (PICO 2015) |
| b08 | 1:34 | doc | A linha de 2026 entra em brasa, grossa, já acima da linha de 3,29; um contador de dias soma 56/58; no dia 23/11, um ponto acende no 3,7. | contador 56 DE 58 DIAS ACIMA DO PICO DE 2015 · ponto 3,7 · 23 NOV |
| b09 | 1:51 | B | Ficha do boletim semanal do CPC: quatro barras horizontais grossas (semana mais alta de cada evento): 1997 2,3 · 2015 3,0 · 2026 3,3 (18/11). | selo BOLETIM SEMANAL NOAA/CPC · 18 NOV 2026 |
| b10 | 2:07 | doc | O gráfico recua e fica pequeno; ao lado aparecem dois ícones-régua vazios: TAMANHO e LUGAR (o fio das três réguas). | três réguas: VALOR ✓ · TAMANHO · LUGAR (ícones em SVG) |
| b11 | 2:20 | G | Mancha ≥ 3 °C vista de cima no Pacífico (posição real, até a costa da América do Sul) e o Brasil de satélite deslizando para dentro dela (mesma escala). | aba 2 · DO TAMANHO DE QUANTOS BRASIS · rótulo ≥ 3 °C · 27 NOV 2026 |
| b12 | 2:33 | G | A régua baixa: a mancha cresce até ≥ 2 °C (22,7 mi km²); por cima, o contorno tracejado branco da mancha ≥ 2 °C de 27/11/2015 (11,3) e depois o de 27/11/1997 (10,9). | contadores 2026 ≈ 23 · 2015 11 · 1997 11 (MI KM², MESMO DIA) · carimbo de texto O DOBRO (sem som) |
| b13 | 2:52 | A | Voo rasante para leste sobre a mancha; nuvens reais (Blue Marble) sobem levemente sobre a água mais quente; a costa da América do Sul aparece no horizonte. | seta fina AR QUENTE E ÚMIDO SOBE |
| b14 | 3:07 | A | ASSINATURA 3: bloco oblíquo da costa do Peru e do Equador com os Andes em relevo (ETOPO + Blue Marble), a água em brasa colada no pé da cordilheira (OISST 27/11) — a cena da Thumb A. | aba 3 · ENCOSTOU · ficha COSTA (NIÑO 1+2) +6,5 °C · 27 NOV 2026 |
| b15 | 3:19 | A | FOTO real da costa norte do Peru (praia/porto) por 3 s; volta ao bloco com três barras: 1997 4,0 · 2015 2,7 · 2026 5,7 (semana de 18/11). | legenda COSTA NORTE DO PERU · selo ALERTA DE EL NIÑO COSTEIRO · ENFEN (PERU) · MAGNITUDE EXTRAORDINÁRIA ATÉ FEV/2027 |
| b16 | 3:41 | A | Setas brancas de ar subindo sobre a água quente, colada ao continente; a faixa de nuvens (camada simplificada, desenhada em código) se aproxima da costa. | rótulo ONDE O MAR ESQUENTA, O AR SOBE |
| b17 | 3:57 | B | Mapa editorial da América do Sul: seta de ar descendo sobre a Amazônia (área em laranja leve); sobre o Sul, setas em azul. Na palavra 'card', miniatura do vídeo 002 entra no canto superior direito. | rótulo AR DESCE · MENOS NUVEM (AMAZÔNIA) · card do vídeo 002 (El Niño 2026) |
| b18 | 4:15 | B | Ponte: botão INSCREVA-SE animado 2 s sobre o mapa; depois, o termômetro da faixa Niño 3.4 reaparece com uma segunda escala ao lado (vazia). | botão INSCREVA-SE (2 s) · rótulo DUAS RÉGUAS |
| b19 | 4:30 | B | O Pacífico tropical inteiro (20°N–20°S) acende numa cor quente fraca; a faixa Niño 3.4 continua em brasa; a cor de fundo é 'subtraída' (some) e a brasa da faixa diminui — a régua relativa em imagem. | aba 4 · A OUTRA RÉGUA · rótulo ÍNDICE RELATIVO (RONI) · OFICIAL NA NOAA DESDE FEV/2026 · equação simples FAIXA − TRÓPICOS |
| b20 | 4:43 | doc | Barras verticais grossas do RONI: 1982-83 2,40 · 1997-98 2,28 · 2015-16 2,25 · 2026 (ago–out) 1,97; a de 2026 fica mais baixa, em brasa. | selo NOAA/CPC · RONI · TRIMESTRE AGO–OUT 2026 |
| b21 | 5:09 | doc | Linha horizontal em 2,5 (MAIOR DESDE 1950) sobre as barras; um medidor de probabilidade (meia-lua) enche até 60%. | ficha ~60% DE CHANCE · OUT–DEZ/NOV–JAN (CPC, 12 NOV 2026) · rótulo CHANCE, NÃO CERTEZA |
| b22 | 5:27 | A | Globo gira de oeste para leste até o Brasil de satélite; na palavra 'chuva', a camada IMERG do Brasil (anomalia laranja × azul) começa a aparecer. | selo BOM (AUSTRÁLIA) · 24 NOV: RELATIVO AINDA ABAIXO DE 1982-83 |
| b23 | 5:48 | G | Brasil de satélite com a camada IMERG de anomalia (1/10–25/11 × 2001–2020) se pintando estado por estado; relógio de meia em meia hora no canto. | aba 5 · O QUE JÁ CHEGOU AO BRASIL · rótulo NASA · CHUVA MEDIDA POR SATÉLITE · 1 OUT–25 NOV 2026 |
| b24 | 6:03 | G | Zoom no Paraná em relevo; a camada azul pulsa; FOTO de Pitanga (outro quadro: a rodovia molhada) por 2 s. | contador 590 MM × 323 NORMAL · ficha 176% · legenda PITANGA (PR) · 5 NOV 2026 |
| b25 | 6:16 | G | A câmera desce até o ponto de 868 mm (−24,75/−52,55) no centro-sul; um pino coral; régua 80 KM até Pitanga. | pino 868 MM EM 8 SEMANAS · régua ~80 KM ATÉ PITANGA |
| b26 | 6:27 | A | FOTO real (DER/AEN, 15/10) de água marrom sobre uma rodovia do Paraná, tela cheia, leve pan. | legenda PARANÁ · 15 OUT 2026 · rótulo SOLO ENCHARCADO = MAIS ENXURRADA |
| b27 | 6:39 | G | Voo do Paraná ao Amazonas; a camada IMERG em laranja aparece no Amazonas; contorno do estado em branco. | contador 211 MM × 337 NORMAL · ficha 62% · ícone 4 DE 10 LITROS FALTARAM |
| b28 | 6:52 | A | FOTO real do rio Negro/Manaus (Commons/Agência Brasil, data na legenda) por 3 s; volta ao satélite com céu limpo sobre a floresta. | legenda AMAZONAS · <data da foto> |
| b29 | 7:02 | G | Rio Grande do Sul em relevo; a camada IMERG mostra laranja (abaixo da média) na maior parte do estado; ao lado, mini-linha do tempo 2023 · 2024 com ícone de cheia (sem foto de tragédia). | contador 268 MM × 318 NORMAL · ficha 78% · ABAIXO DA MÉDIA |
| b30 | 7:22 | G | Recuo para o Sul inteiro: o azul concentrado no Paraná, o laranja no RS; rótulo do INMET para os próximos meses. | rótulo EL NIÑO MUDA AS CHANCES · NÃO DÁ ORDENS · selo INMET · NOV–JAN: SUL COM MAIS CHANCE DE CHUVA ACIMA |
| b31 | 7:41 | G | O Brasil inteiro com a anomalia IMERG: azul do PR a MG, laranja no Norte; os três números (176% · 62% · 78%) fixados sobre os estados. | legenda de cor ABAIXO / ACIMA DA MÉDIA |
| b32 | 7:53 | doc | Linha do tempo horizontal dez · jan · fev · mar · abr 2027 com uma faixa em brasa que cresce até dez/jan e afina depois; medidor > 79%. | aba 6 · ATÉ FEVEREIRO · ficha > 79%: FORTE OU MUITO FORTE ATÉ JAN–MAR (CPC, 12 NOV) · rótulo ENFRAQUECE NO INÍCIO DE 2027 |
| b33 | 8:12 | B | Mapa editorial do Brasil pintado com o prognóstico do INMET (nov–jan): Sul e partes do SE/CO para o azul; Norte e áreas do NE para o laranja (só as áreas citadas, sem inventar contorno fino). | selo INMET · PAINEL EL NIÑO · 29 OUT 2026 · selo BOM: PICO EM DEZ OU JAN |
| b34 | 8:29 | B | O mesmo mapa ganha uma camada de temperatura (acima do normal quase todo o país); rótulo de probabilidade. | rótulo PROBABILIDADE: AUMENTA A CHANCE, NÃO MARCA DIA NEM CIDADE |
| b35 | 8:37 | A | Satélite da Amazônia (Blue Marble) com etiqueta 2015–2016; mini-gráfico simples (sem números inventados) de uma faixa de seca que passa do pico do Pacífico para o ano seguinte. | etiqueta SECA RECORDE NA AMAZÔNIA · 2015–2016 (SCIENTIFIC REPORTS) · rótulo O PACÍFICO ESFRIA PRIMEIRO |
| b36 | 8:54 | A | Globo com o Pacífico e o Brasil; as três réguas acendem uma a uma: VALOR (curva 2026 em miniatura), TAMANHO (mancha × Brasil), LUGAR (costa em brasa). | aba A RESPOSTA · fichas VALOR ✓ · TAMANHO ✓ · LUGAR ✓ |
| b37 | 9:14 | G | A quarta régua (relativa) aparece em cinza 'ainda não'; o globo gira para o Brasil e os três números da chuva acendem (176% · 62% · 78%). | ficha RÉGUA RELATIVA: AINDA NÃO (PODE ATÉ JAN) |
| b38 | 9:30 | G | PAGAMENTO DO LOOP: vista de cima, a mancha ≥ 2 °C de 27/11/2026 em brasa; por cima, o contorno tracejado da mesma mancha em 27/11/2015, que cabe duas vezes dentro (o contorno é duplicado lado a lado para mostrar). | rótulos 2026 · 2015 (MESMO DIA) · carimbo CABE DUAS VEZES |
| b39 | 9:45 | B | Card de serviço: celular simples com alerta; mapa do PR/SC em azul e do AM em laranja ao fundo. | card ALERTAS DA DEFESA CIVIL: SMS COM O SEU CEP PARA 40199 · rótulo AMAZONAS: ACOMPANHE O NÍVEL DOS RIOS |
| b40 | 10:03 | B | Encerramento: miniatura do vídeo 002 (El Niño 2026), logo do canal, mapa do Brasil com PR, SC e AM destacados ('manda para quem mora lá'). | card do vídeo 002 · logo EM RELEVO |

## Sensibilidade
Sem foto de pessoa ferida, resgate ou TV; fotos de chuva sem pessoas em sofrimento (Pitanga e DER: sem pessoas); 2023/2024 no RS só como ícone na linha do tempo, sem foto de tragédia; vítimas não são citadas; legendas neutras LUGAR · DATA.
