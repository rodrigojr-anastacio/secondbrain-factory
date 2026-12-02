# Storyboard: Em Relevo 009 (Super El Niño: o fogo da Amazônia subiu para o norte)

Etapa 1 (02/12/2026). Fonte: `shared/storyboard.py` → `shared/storyboard.json`, `shared/cenas.json` (regenere com `python3 shared/storyboard.py`). Duração estimada **~10:16**; 41 blocos; ~174 eventos visuais (~17/min, alvo 2–4 s por evento); tempo por estilo: A 198 s · B 112 s · G 239 s · doc 68 s. **Zero imagem de IA**; 21 mídias/dados distintos, 16 imagens reais (satélite + fotos); custo de imagem US$ 0.
Imagem real (foto ou satélite real) nos tempos ~0:00, 0:21, 1:41, 2:29, 3:00, 4:04, 4:18, 5:00, 5:41, 6:00, 6:16, 6:26, 6:42, 7:04, 7:20, 7:53, 8:28, 9:21, 10:02 (maior intervalo ~80 s; regra da temporada: imagem real a cada ≤ 60–90 s).

## Linguagem visual (a do 002/005–008, visual v2)
- **A = satélite** (Blue Marble + relevo ETOPO/SRTM) para lugar e impacto; **B = relevo editorial** (navy) para dado e rótulo; **G = dado de satélite sobre o relevo** (focos INPE em brasa, IMERG laranja × azul, água OPERA em ciano); **doc = papel claro** para barras.
- Câmera sempre em movimento até 2:00 (regra da temporada); trocas A↔B só no corte; cada evento amarrado à palavra (gatilho) na etapa 2. Legenda só LUGAR · DATA; créditos só na descrição.

## Assinaturas e fio condutor
1. **A onda do fogo** (b02–b08, b10, b12, b38–b39): os focos reais do INPE (satélite de referência) caindo no bloco 3D da Amazônia, com a LINHA DE MANAUS (3°S) e a LINHA DO EQUADOR; o calendário mês a mês (média 2003–2025 em cinza × 2026 em brasa). Mesma peça da Thumb A.
2. **O rio que encolheu** (b01, b25, b27, b39): rio Branco em Boa Vista no satélite NASA HLS, junho × novembro, com a água medida pelo OPERA DSWx em ciano. Mesma peça da Thumb B.
3. **O termômetro do Pacífico** (b09, b39): a faixa Niño 3.4 no globo + o valor do dia (peça da temporada, do 008).
4. **O pico do fogo de 2024** (b31–b32): Landsat (NASA EO) e Sentinel-2 de Roraima em fevereiro de 2024; o zoom do b32 termina no quadro da Thumb C.

## Peças novas (prioridade; simplifique de baixo para cima se faltar tempo)
1. **Mapa de pontos do INPE** no bloco 3D (CSV bruto: `~/cache/tmp/el009/br_2026MM.csv` filtrado em AQUA_M-T + bioma Amazônia; a média mensal 2003–2025 a partir dos `ref_AAAA.zip`; agregados em `dados/focos-inpe.json` e `dados/focos-lat.json`; scripts em `dados/scripts/`). Exportar um JSON leve de pontos por mês (lat/lon arredondados a 0,1°) para o Remotion.
2. **Rio Branco jun × nov** com a máscara OPERA (código em `embalagem/kit/previas.py b`; arquivos em `dl/fotos-candidatas/`). Trocar 18/06 por 03/06 ou 23/06 se houver data sem nuvem (pedido do crivo r3).
3. **Barras/calendários** (nov÷set por ano; jan–mar por ano; meses RR × AM; totais jan–nov) a partir de `dados/focos-inpe.json`.
4. **Camadas IMERG**: NORTE e AM já geradas (`dados/nasa/`); gerar RR/AP/PA na etapa 2 (`tools/nasa_chuva.py --bbox=… --anomalia --mascara`; o GES DISC recusou conexão em 02/12 à noite).
5. Termômetro do Pacífico: reaproveitar a peça do 008 com `dados/scripts/oisst_calc.py` (gera `dados/oisst-009.json` no dia da voz).

## Mídias reais e dados
| arquivo | blocos | licença/crédito (descrição) | status |
|---|---|---|---|
| `dados/focos-inpe.json` | b05, b06, b08, b15, b17, b19, b21, b24, b33, b37 | INPE, Programa Queimadas (dados abertos) | gerado |
| `dados/focos-lat.json` | b02, b07, b10, b12, b38 | INPE, Programa Queimadas (dados abertos) | gerado |
| `dados/nasa/imerg-AM-anomalia-camada.png` | b36 | NASA GPM IMERG (GES DISC), domínio público | gerado (NORTE, AM) |
| `dados/nasa/imerg-NORTE-out-nov-anomalia-camada.png` | b03, b13, b39 | NASA GPM IMERG (GES DISC), domínio público | gerado (NORTE, AM) |
| `dados/oisst-009.json` | b09 | NOAA OISST v2.1 (NCEI/PSL), domínio público | A GERAR no dia da voz |
| `dl/fotos-candidatas/copernicus-s3-roraima-20240221.jpg` | b34 | European Union, Copernicus Sentinel-3 imagery (atribuição) | baixada; recortar rótulos/logos |
| `dl/fotos-candidatas/dswx-hi-2026-06-18.png` | b25 | NASA/JPL OPERA DSWx-HLS via GIBS (domínio público) | baixada |
| `dl/fotos-candidatas/dswx-hi-2026-11-25.png` | b01, b25 | NASA/JPL OPERA DSWx-HLS via GIBS (domínio público) | baixada |
| `dl/fotos-candidatas/hls-rio-branco-20260618.jpg` | b25 | NASA HLS via GIBS (domínio público) | baixada |
| `dl/fotos-candidatas/hls-rio-branco-20261125.jpg` | b01, b25, b27, b39 | NASA HLS via GIBS (domínio público) | baixada |
| `dl/fotos-candidatas/nasa-eo-amazonfires-20261012.jpg` | b03, b18 | NASA Earth Observatory / MODIS Aqua (domínio público) | baixada |
| `dl/fotos-candidatas/nasa-eo-landsat-roraima-20240223.jpg` | b31 | NASA Earth Observatory / Landsat 9 (domínio público) | baixada |
| `dl/fotos-candidatas/nasa-modis-aqua-para-20261124.jpg` | b13 | NASA MODIS Aqua via GIBS/Worldview (domínio público) | baixada |
| `dl/fotos-candidatas/sentinel2-roraima-20240222-markuse.jpg` | b32 | Contains modified Copernicus Sentinel data [2024], processed by Pierre Markuse — CC BY 2.0 (Wikimedia Commons) | baixada (9930 px) |
| `dl/fotos/boa-vista-orla.jpg` | b01, b26 | Commons — licença a conferir | A BAIXAR |
| `dl/fotos/brigada-roraima.jpg` | b29, b41 | Ibama/Prevfogo ou CBMRR — licença a conferir | A BAIXAR |
| `dl/fotos/lavrado-roraima.jpg` | b11, b28 | Commons — licença a conferir | A BAIXAR |
| `dl/fotos/macapa-equador.jpg` | b21 | Commons — licença a conferir | A BAIXAR |
| `dl/fotos/para-queimada.jpg` | b08, b17 | Agência Brasil/Agência Gov (CC BY) ou Commons — licença a conferir | A BAIXAR (plano B: NASA EO 12/10) |
| `dl/fotos/rio-branco-boa-vista-seco.jpg` | b01 | Agência Brasil (CC BY) / Commons / Governo de RR — licença a conferir | A BAIXAR (plano B: satélite HLS de 25/11) |
| `dl/fotos/rio-negro-manaus.jpg` | b36 | Commons/Agência Brasil — data e licença a conferir | A BAIXAR |

## Plano por bloco
| bloco | t est. | estilo | plano | camadas |
|---|---|---|---|---|
| b01 | 0:00 | A | Abre na FOTO de chão do leito seco do rio Branco em Boa Vista (gente caminhando na areia, ponte ao fundo), push-in 3 s; na palavra 'régua', a câmera sobe e vira o satélite: o mesmo rio visto de cima (HLS 25/11) com a água medida em ciano, fina. | cartão BOA VISTA (RR) · 26 NOV 2026 · na palavra 'doze': régua animada 12 CM · MENOR DA HISTÓRIA NA ESTAÇÃO · na palavra 'janeiro': chip PICO DO FOGO EM RR: JAN–MAR |
| b02 | 0:12 | G | ASSINATURA 1 (estreia): a câmera sobe de Boa Vista até o bloco 3D da Amazônia brasileira (Blue Marble claro + relevo leve); os focos reais de novembro caem como pontos em brasa; a LINHA DE MANAUS (3°S) tracejada acende; PA, AP e RR piscam em contorno branco. | cartão AMAZÔNIA · NOV 2026 · contador ACIMA DA LINHA DE MANAUS: 12.587 FOCOS · MAIOR DESDE 2003 · carimbos RECORDE sobre PA, AP, RR |
| b03 | 0:21 | G | A câmera desliza para o sul do bloco: MT e RO quase sem pontos (contorno branco + chip ABAIXO DA MÉDIA); volta ao norte cheio de pontos; nas palavras 'Santarém, Macapá, Boa Vista', três pinos acendem. No fim, a camada IMERG (anomalia laranja) cobre o Norte por 2 s. | chips MT · RO ABAIXO DA MÉDIA · pinos SANTARÉM · MACAPÁ · BOA VISTA · na palavra 'noventa e oito': medidor 98% EL NIÑO FORTE OU MUITO FORTE (DEZ–FEV) · INMET |
| b04 | 0:43 | A | Câmera gira devagar por cima da Amazônia de satélite, de sul para norte (o sentido da onda); a linha do Equador se desenha no topo. | pergunta: POR QUE O FOGO DA AMAZÔNIA SUBIU PARA O NORTE? · subtítulo: E ATÉ QUANDO? · na palavra '2027': seta tracejada para o sul aparece 1 s e some (o loop) |
| b05 | 0:57 | G | ASSINATURA 1: o mapa de novembro inteiro, pontos em brasa caindo em ondas; legenda de 1 ponto = 1 foco. | aba 1 · O MAPA DE NOVEMBRO · contador 21.638 FOCOS · NOV 2026 · chip 2º MAIOR NOVEMBRO DESDE 2003 · INPE (SATÉLITE DE REFERÊNCIA) |
| b06 | 1:11 | doc | Barras grossas por ano (2003–2026): razão novembro ÷ setembro; quase todas baixas (0,2–0,6) e a de 2026 em brasa, 1,7. | eixo só com 2003 · 2015 · 2026 · rótulo NOV ÷ SET · ficha 2026: 1,7× |
| b07 | 1:28 | G | A linha de Manaus (3°S) em destaque; os pontos acima dela ficam em brasa forte, os de baixo em cinza; contador sobe até 12.587; ao lado, a média (6.712) como barra fantasma. | rótulo LINHA DE MANAUS (3°S) · contador 12.587 · MAIOR DESDE 2003 · QUASE 2× A MÉDIA |
| b08 | 1:41 | G | Zoom em sequência: Pará (contorno + ficha), Amapá, Roraima; depois corte para Mato Grosso com pouquíssimos pontos e duas barras (497 × média 2.838). | ficha PARÁ · OUT 12.457 · RECORDE · ficha AMAPÁ · NOV 1.951 · RECORDE · ficha RORAIMA · OUT E NOV · RECORDE · barras MT OUT 497 × MÉDIA 2.838 |
| b09 | 1:59 | A | ASSINATURA 3: o globo gira até o Pacífico; a faixa Niño 3.4 se desenha em linha branca e pulsa em brasa (OISST do dia); volta ao Brasil no fim. | termômetro grande +3,6 °C · 28 NOV 2026 · régua LIMITE DO EL NIÑO: +0,5 °C |
| b10 | 2:15 | G | ASSINATURA 1 em animação de calendário: a média 2003–2025 de cada mês (set → out → nov → dez → jan → fev → mar) cai no mapa como nuvem de pontos que anda de sul para norte; o contador de % acima da linha de Manaus muda (7% → 50%); em março, metade acima do Equador. | aba 2 · O FOGO QUE MUDA DE ENDEREÇO · relógio de meses no canto (SET … MAR) · contadores 7 EM 100 → METADE |
| b11 | 2:29 | B | Mapa editorial do Norte com faixas de estação seca por latitude (sul: JUN–SET; centro: até NOV; acima do Equador: OUT–MAR), uma seta grande de sul para norte acompanhando a fala. | faixas SECA JUN–SET · SECA ATÉ NOV · SECA OUT–MAR · seta A SECA ANDA PARA O NORTE |
| b12 | 2:46 | G | Lado a lado: setembro médio × setembro de 2026 (pontos acima da linha de Manaus: 7% × 20%); depois novembro médio × novembro de 2026. | chips SET MÉDIO 7% · SET 2026 20% (3×) · chip NOV 2026 · QUASE 2× A MÉDIA |
| b13 | 3:00 | A | Setas brancas de ar subindo sobre o Pacífico quente e descendo sobre o norte/leste da Amazônia (camada desenhada em código, simples); a camada IMERG de anomalia (laranja = abaixo) cobre o Norte; na palavra 'card', miniatura do 002. | rótulo AR DESCE · MENOS NUVEM · contador NORTE: 58% DA CHUVA NORMAL (OUT–NOV) · NASA · card do vídeo 002 |
| b14 | 3:25 | B | Ficha simples sobre o mapa: ícone de raio com 1% ao lado, o resto do círculo vazio (sem ilustração de pessoas). | ficha RAIOS: MENOS DE 1% DOS FOCOS · NASA |
| b15 | 3:37 | doc | Duas barras grossas: jan–nov 2026 (70 mil) × média 2003–2025 (105 mil); depois o mapa volta com os pontos se deslocando para o norte. | barras 2026 70 MIL × MÉDIA 105 MIL (JAN–NOV) · selo O FOGO MUDOU DE ENDEREÇO |
| b16 | 3:55 | B | Ponte: botão INSCREVA-SE 2 s sobre o mapa; a câmera começa a subir pelo mapa. | botão INSCREVA-SE (2 s) |
| b17 | 4:04 | A | Bloco 3D do baixo Amazonas (Santarém → foz) em satélite claro com os focos de out–nov em brasa ao longo do rio; FOTO real de queimada no oeste do Pará por 3 s; volta ao bloco. | aba 3 · PARÁ E AMAPÁ · rótulos SANTARÉM · FOZ DO AMAZONAS · ficha PARÁ · NOV 14.582 × MÉDIA 8 MIL |
| b18 | 4:18 | A | IMAGEM real da NASA (MODIS, 12/10/2026): a fumaça cinza sobre o rio entre Santarém e Manaus; seta de vento rio acima até o pino de Manaus. | legenda MANAUS–SANTARÉM · 12 OUT 2026 · fichas AGO −95% · SET −60% DE CHUVA (MANAUS) |
| b19 | 4:29 | G | Zoom no Amazonas com os pontos de outubro; duas barras: 2.271 × média 1.620; pino em Manaus. | ficha AMAZONAS · OUT 2.271 × MÉDIA 1.620 |
| b20 | 4:42 | A | Sobre o bloco do baixo Amazonas, manchas tracejadas das áreas que queimaram em 2015 e 2023 (camada desenhada a partir do mapa da NASA/INPE se houver; senão só rótulo) e os focos de 2026 por cima. | rótulo AS MESMAS FLORESTAS DE 2015 E 2023 · NASA |
| b21 | 5:00 | A | Bloco 3D do Amapá cortado pela linha do Equador (branca); FOTO real do Marco Zero em Macapá 2 s; pontos de novembro em brasa; barras 1.951 × 772. | ficha AMAPÁ · NOV 1.951 · RECORDE (2,5× A MÉDIA) |
| b22 | 5:15 | A | Câmera parada um instante nos três pinos (Santarém, Macapá, Boa Vista), depois começa a subir para Roraima. | pergunta ATÉ QUANDO? |
| b23 | 5:22 | A | Bloco 3D de Roraima (relevo: Monte Roraima e serras ao norte, lavrado claro, floresta ao sul) com a linha do Equador no sul do estado; o estado fica quase todo acima dela. | aba 4 · ACIMA DO EQUADOR · rótulo LINHA DO EQUADOR |
| b24 | 5:30 | doc | Dois calendários de barras lado a lado (focos médios por mês, 2003–2025): Amazonas × Roraima; o de Roraima com o pico em jan–mar (março 637 × outubro 132). | rótulos MANAUS: CHUVA DEZ–MAI · RORAIMA: SECA OUT–MAR · ficha MARÇO ≈ 5× OUTUBRO (RR) |
| b25 | 5:41 | G | ASSINATURA 2: o rio Branco em Boa Vista no satélite, tela dividida JUNHO × NOVEMBRO, a água medida em ciano: larga, cobrindo a várzea × canal estreito entre bancos de areia; a divisória desliza da esquerda para a direita (cortina). | chips JUNHO · NOVEMBRO · rótulo RIO BRANCO · BOA VISTA |
| b26 | 6:00 | B | Régua do rio animada até 12 cm; ficha de chuva de outubro (18,6 × 67 mm, barras); mapa de RR com 7 municípios hachurados (61 dias sem chuva). | régua 12 CM · 26 NOV 2026 · barras OUT 18,6 MM × MÉDIA 67 · rótulo 61 DIAS SEM CHUVA (7 MUNICÍPIOS) |
| b27 | 6:16 | G | O rio fino de novembro volta à tela por 2 s e o calendário de barras de RR aparece por cima, com outubro e novembro de 2026 em brasa acima de todos os anos. | chip O RIO SECOU ANTES DO PICO DO FOGO · fichas RR OUT 453 · NOV 525 · RECORDES |
| b28 | 6:26 | G | Mapa de RR com os pontos de set–nov/2026; Bonfim, Normandia e Caracaraí com pino; as terras indígenas Raposa Serra do Sol e São Marcos em contorno tracejado (área, sem pessoas); FOTO do lavrado seco 2 s. | ficha 1.135 FOCOS (1 SET–25 NOV) · rótulos BONFIM · NORMANDIA · CARACARAÍ · ficha TERRAS INDÍGENAS: 35,8% |
| b29 | 6:42 | B | Linha do tempo horizontal: 15 OUT (proibição) → 30 NOV → +45 DIAS (meados de JAN), em blocos. | rótulo QUEIMADA PROIBIDA EM RR · 15 OUT → MEADOS DE JAN |
| b30 | 6:51 | A | Bloco de RR em tom de arquivo (dessaturado) com o rótulo 1997–1998; mancha translúcida grande sobre o estado (representação, sem pretender o contorno exato). | cartão RORAIMA · 1997–1998 · ficha DEZENAS DE MILHARES DE KM² · INPA |
| b31 | 7:04 | A | IMAGEM real da NASA (Landsat 9, 23/02/2024): cicatrizes vermelhas e fumaça em Roraima; push-in; barras de fevereiro por ano com 2024 em brasa (2.057). | aba 5 · O PICO DO FOGO · legenda RORAIMA · 23 FEV 2024 · ficha FEV 2024: 2.057 FOCOS · 5× A MÉDIA |
| b32 | 7:20 | A | IMAGEM real do Sentinel-2 (22/02/2024), começando no quadro largo (65 km) e fechando até a frente de fogo da Thumb C, com a fumaça branca saindo dela. | legenda RORAIMA · 22 FEV 2024 |
| b33 | 7:32 | doc | Barras jan–mar por ano (2003–2026) na Amazônia: 2016 e 2024 em brasa, as mais altas; marcadores EL NIÑO 2015–16 e 2023–24 acima delas; ficha RR ~3×. | rótulos 2016 · 2024 · ficha RORAIMA JAN–MAR ≈ 3× O NORMAL |
| b34 | 7:53 | B | Mapa de RR com as estradas principais (BR-174, BR-210, BR-401, BR-432; OSM) em linhas finas e os focos de fev/2024 colados nelas. | rótulo PESQUISA (2017): ESTRADAS + EFEITO DO EL NIÑO |
| b35 | 8:12 | B | Medidor de probabilidade (INMET) sobre o mapa do Norte; o rio Branco fino no canto. | medidor CHUVA ABAIXO DA MÉDIA NO NORTE ATÉ FEV · INMET · chip RIO BRANCO: NO FUNDO |
| b36 | 8:28 | G | Camada IMERG de anomalia (laranja × azul) sobre o Norte inteiro; contador AMAZONAS 65%; FOTO do rio Negro em Manaus em vazante 3 s com a régua 15,83 M. | aba 6 · A CHUVA QUE FALTA · contador AMAZONAS: 65% DA CHUVA NORMAL · régua RIO NEGRO 15,83 M · 1 DEZ 2026 |
| b37 | 8:48 | G | Mesma camada IMERG, câmera sobre Rondônia: laranja (seco) e quase nenhum ponto de fogo por cima; barras 303 × 2.214. | ficha RONDÔNIA · OUT 303 × MÉDIA 2.214 · rótulo SECO, MAS COM POUCO FOGO |
| b38 | 9:06 | G | ASSINATURA 1: o calendário da onda em fast-forward (set → nov) com os pontos de 2026 andando para o norte mais cedo que a média (fantasma cinza). | aba A RESPOSTA · chips SET 20% (3×) · NOV RECORDE |
| b39 | 9:21 | G | O mesmo mapa com a camada IMERG por baixo dos pontos; o termômetro do Pacífico pequeno no canto (+3,6 °C); o rio Branco fino aparece em inserto no topo (acima do Equador). | fichas PACÍFICO +3,6 °C · NORTE 58% DA CHUVA · rótulo ACIMA DO EQUADOR: SECA ATÉ MARÇO |
| b40 | 9:46 | A | Pagamento do loop: seta grande tracejada do norte de volta para o sul da Amazônia e o Paraguai; o sul acende em laranja translúcido com o rótulo AGO–SET 2027 (previsão NASA). | rótulo PICO DO RISCO NO SUL DA AMAZÔNIA · AGO–SET 2027 · NASA |
| b41 | 10:02 | B | Fecho útil sobre o mapa do Norte: ficha da proibição em RR até meados de janeiro; ícone de telefone 193 (SVG); 'manda este vídeo' com pinos de Boa Vista, Macapá e Santarém. | ficha QUEIMADA PROIBIDA EM RR ATÉ MEADOS DE JAN · ficha FOGO FORA DE CONTROLE: 193 · tela final com o vídeo 002 |

## Sensibilidade
Sem vítimas, sem pessoas em sofrimento, sem animal morto (nada de botos/peixes), sem TV; fotos de fogo sem pessoas; terras indígenas só como área tracejada no mapa (nada de foto de comunidade); legendas neutras LUGAR · DATA.
