# Storyboard: Em Relevo 011 (Super El Niño: duas réguas e um mapa de chuva)

Etapa 1 (09/12/2026). Fonte: `shared/storyboard.py` → `shared/storyboard.json`, `shared/cenas.json` (cópias na raiz; regenere com `python3 shared/storyboard.py`). Duração estimada **~11:29**; 36 blocos; ~167 eventos visuais (~15/min, alvo 2–4 s por evento); tempo por estilo: A 113 s · B 23 s · G 190 s · doc 363 s. **Zero imagem de IA**; 24 mídias/dados distintos, 11 imagens reais (satélite + fotos + documentos); custo de imagem US$ 0.
Imagem real (foto, satélite ou documento real) nos tempos ~0:00, 0:50, 1:54, 2:30, 3:09, 3:36, 3:58, 4:28, 5:44, 6:55, 7:38, 7:54, 8:39, 9:04, 9:33, 9:46, 11:02 (maior intervalo ~76 s; regra da temporada: imagem real a cada ≤ 60–90 s).

## Linguagem visual (a do 002/005–010, visual v2)
- **A = satélite** (Blue Marble + relevo; Sentinel-2) para lugar e impacto; **B = relevo editorial** (navy); **G = dado sobre o relevo** (OISST em brasa; IMERG marrom × verde-água, gradiente real e simétrico da `tools/nasa_chuva.py --anomalia`); **doc = papel claro** para as réguas, barras, escada do piso e documentos.
- Câmera sempre em movimento até 2:00 (regra da temporada); trocas só no corte; cada evento amarrado à palavra (gatilho) na etapa 2. Legenda só LUGAR · DATA; créditos só na descrição.

## Assinaturas e fio condutor (é ou não é o maior?)
1. **As duas réguas** (b03, b06–b07, b15–b18, b24, b26, b33): ONI × RONI lado a lado em papel claro, com as marcas de cada El Niño. 2026 no topo da esquerda e em 4º na direita. Peça nova, código puro.
2. **O mapa marrom do RS** (b02, b09–b10, b28, b36): IMERG out+nov 2026, diferença da média, o RS em silhueta (malha IBGE `~/cache/nasa/ibge-ufs.geojson`). É a imagem da Thumb C — **na arte final e no vídeo, gradiente real e simétrico, não a prévia saturada** (condição do crivo r3).
3. **As duas leituras do mesmo dia** (b20–b22, b34): o Pacífico de 07/12/2026 (ou do dia da voz) em duas faixas, como é × menos o piso. É a imagem da Thumb A (`embalagem/kit/previas_r2.py thumb_a`), aqui animada.
4. **O termômetro do Pacífico** (b05): peça da temporada (008–010) com o valor do dia.

## Peças novas (prioridade; simplifique de baixo para cima se faltar tempo)
1. **As duas réguas** (Remotion, papel claro): duas escalas 0–3 com marcas animadas (valores de `dados/noaa/oni.ascii.txt` e `RONI.ascii.txt`), faixas MODERADO/FORTE/MUITO FORTE e a linha HISTÓRICO 2,5.
2. **RS/Sul/AM IMERG** já gerados em `dados/nasa/` (camadas georreferenciadas `.png` + `.pgw`); compor sobre o relevo claro com contorno IBGE.
3. **Duas faixas do Pacífico** do dia da voz (`dados/scripts/baixa_011.sh <dia>` + glob do dia; código da `previas_r2.py`).
4. **Escada do piso** e **barras % do normal** (papel claro) a partir de `dados/reguas-011.json` e `dados/nasa/imerg-*.json`.
5. **Documentos**: baixar PNS 26-05, Painel nº 6; renderizar `dados/noaa/ensodisc.html` em papel claro com realce por cor (sem marca-texto amarelo, que é padrão de outro canal).

## Mídias reais e dados
| arquivo | blocos | licença/crédito (descrição) | status |
|---|---|---|---|
| `../008-el-nino-pacifico-passou-1997-2015/dl/fotos-candidatas/01-pitanga-aereo-cheia-2.jpg` | b12, b36 | AEN-PR (Agência Estadual de Notícias), CC0 (LICENCAS.md do 008) | baixada |
| `../008-el-nino-pacifico-passou-1997-2015/dl/fotos-candidatas/06-pitanga-rio-cheio-ceu-cinza.jpg` | b13, b31 | AEN-PR (Agência Estadual de Notícias), CC0 (LICENCAS.md do 008) | baixada |
| `dados/nasa/imerg-AM-2026-anomalia-camada.png` | b14 | NASA GPM IMERG (GES DISC), domínio público; cálculo nosso | gerado |
| `dados/nasa/imerg-RS-2023-anomalia-camada.png` | b02 | NASA GPM IMERG (GES DISC), domínio público; cálculo nosso | gerado |
| `dados/nasa/imerg-RS-2026-anomalia-camada.png` | b02, b09, b28 | NASA GPM IMERG (GES DISC), domínio público; cálculo nosso | gerado |
| `dados/nasa/imerg-RS-2026.json` | b10 | NASA GPM IMERG (GES DISC), domínio público; cálculo nosso | gerado |
| `dados/nasa/imerg-SC-2026.json` | b11 | NASA GPM IMERG (GES DISC), domínio público; cálculo nosso | gerado |
| `dados/nasa/imerg-SUL-2015-anomalia-camada.png` | b30 | NASA GPM IMERG (GES DISC), domínio público; cálculo nosso | gerado |
| `dados/nasa/imerg-SUL-2023-anomalia-camada.png` | b30 | NASA GPM IMERG (GES DISC), domínio público; cálculo nosso | gerado |
| `dados/nasa/imerg-SUL-2026-anomalia-camada.png` | b12, b15, b30, b35 | NASA GPM IMERG (GES DISC), domínio público; cálculo nosso | gerado |
| `dados/noaa/RONI.ascii.txt` | b17, b18, b24 | NOAA CPC (ONI, RONI, boletim), domínio público | baixado |
| `dados/noaa/ensodisc.html` | b25, b26, b29 | NOAA CPC (ONI, RONI, boletim), domínio público | baixado |
| `dados/noaa/oni.ascii.txt` | b06, b07 | NOAA CPC (ONI, RONI, boletim), domínio público | baixado |
| `dados/oisst-011-dia.json` | b05, b20, b34 | NOAA OISST v2.1 (NCEI/PSL), domínio público | A GERAR no dia da voz |
| `dados/reguas-011.json` | b21, b22, b27 | NOAA OISST v2.1 (NCEI/PSL), cálculo nosso | gerado |
| `dl/boias/c2.jpg` | b05 | NOAA Photo Library (Wea03361), domínio público | baixada |
| `dl/boias/c6.jpg` | b20 | NOAA Photo Library (Wea04312), Commons, CC BY 2.0 | baixada |
| `dl/commons/copernicus-2023-11-20.jpg` | b01, b10, b28, b36 | Copernicus Sentinel-2 (European Union), Commons, "Attribution" | baixada |
| `dl/docs/artigos-f7.png` | b23 | van Oldenborgh et al. 2021 (ERL, CC BY); L'Heureux et al. 2024 (J. Climate): só título/autores | A GERAR |
| `dl/docs/painel-el-nino-6.pdf` | b32 | Painel El Niño nº 6 (INMET/INPE/ANA/Cemaden/SGB/Sedec/Censipam), documento público | A BAIXAR |
| `dl/docs/pns26-05_Relative_ONI.pdf` | b16 | NOAA/NWS PNS 26-05, documento público | A BAIXAR |
| `dl/fotos/amazonas-seca-2026.jpg` | b14 | Agência Brasil (CC BY 3.0 BR) / Commons — licença a conferir por arquivo | A BAIXAR (plano B no comentário do arquivo) |
| `dl/fotos/porto-alegre-cheia-nov2023.jpg` | b01, b08 | Agência Brasil (CC BY 3.0 BR) / Commons — licença a conferir por arquivo | A BAIXAR (plano B no comentário do arquivo) |
| `dl/fotos/rs-primavera-2026.jpg` | b28 | Agência Brasil (CC BY 3.0 BR) / Commons — licença a conferir por arquivo | A BAIXAR (plano B no comentário do arquivo) |

## Plano por bloco
| bloco | t est. | estilo | plano | camadas |
|---|---|---|---|---|
| b01 | 0:00 | A | Abre no SATÉLITE Sentinel-2 de 20/11/2023, recorte de perto do baixo Jacuí e da borda de Porto Alegre, push-in lento 4 s (água barrenta em ciano suave só no fim, por máscara); na palavra 'cidade', corte seco para a FOTO de chão da cheia de nov/2023 (gente de longe). | cartão PORTO ALEGRE · 20 NOV 2023 |
| b02 | 0:09 | G | ASSINATURA 2 (estreia): o RS em silhueta sobre o relevo claro; a camada IMERG out+nov/2026 se pinta (marrom no centro e no sul, verde-água na faixa norte); na palavra '2023', a camada de 2023 cruza 2 s (quase todo verde-água) e volta. | cartão RIO GRANDE DO SUL · OUT–NOV 2026 · na palavra 'Pacífico': termômetro pequeno +2,73 no canto (régua tradicional) · fichas 2026: 81% · 2023: 194% DO NORMAL |
| b03 | 0:28 | doc | ASSINATURA 1 em prévia: duas réguas verticais em papel claro, sem números; a marca de 2026 sobe até o topo da esquerda e para abaixo de outra marca na direita (1 s cada). | selo NOAA · na palavra 'você': dois chips O MAIOR DA HISTÓRIA? · A MAIOR CHUVA NO SUL? |
| b04 | 0:38 | A | Câmera gira devagar do Pacífico (Blue Marble claro) até o Sul do Brasil, sem corte. | pergunta: É OU NÃO É O MAIOR? · na palavra 'duas': as duas réguas piscam 1 s · na palavra 'mapa': silhueta do RS marrom aparece 1 s e some (o loop) |
| b05 | 0:50 | A | FOTO real da boia TAO da NOAA no convés (2 s), depois ASSINATURA 4: o globo no Pacífico; a caixa Niño 3.4 se desenha em branco e pulsa em brasa (OISST do dia). | aba 1 · O TERMÔMETRO ANTIGO · termômetro grande +3,80 °C · 01 DEZ 2026 (atualizar no dia) · chips 1982 2,76 · 1997 2,58 · 2015 3,29 (diário) |
| b06 | 1:12 | doc | ASSINATURA 1 (régua da esquerda): régua ONI em papel claro, 0 a 3; a média de três meses se forma de três termômetros pequenos que viram um ponto; a marca 2026 sobe até 2,73. | rótulo ONI · RÉGUA TRADICIONAL DA NOAA · marca 2026 · SET–NOV: 2,73 · selo DESDE 1950 |
| b07 | 1:33 | doc | Na mesma régua, as marcas antigas acendem uma a uma abaixo de 2026 (2015, 1997, 1982); 2023 aparece em cinza mais baixo. | marcas 2015 2,59 · 1997 2,37 · 1982 2,14 · selo O MAIOR DESDE 1950 (RÉGUA TRADICIONAL) |
| b08 | 1:54 | A | Câmera desce do Pacífico ao Sul do Brasil em Blue Marble claro; calendário pequeno com OUT–NOV em destaque. | chip PRIMAVERA: OUT–NOV · pergunta FOI? |
| b09 | 2:09 | G | ASSINATURA 2 inteira: o RS em silhueta com a camada IMERG out+nov/2026 no gradiente real e simétrico; legenda simples marrom = abaixo da média · verde-água = acima; a câmera passa do sul para a faixa norte. | aba 2 · TRÊS PRIMAVERAS NO SUL · selo CHUVA · OUT–NOV 2026 × MÉDIA 2001–2020 · NASA · legenda ABAIXO / ACIMA DA MÉDIA |
| b10 | 2:30 | doc | Três barras horizontais em papel claro, uma por primavera (2015 · 2023 · 2026), crescendo até a % do normal, com a linha tracejada NORMAL = 100%; na palavra '2023', inserto do Sentinel-2 de 20/11/2023 2 s. | barras RS: 2015 156% · 2023 194% · 2026 81% · linha NORMAL 100% |
| b11 | 2:50 | doc | As barras ganham uma segunda linha: Santa Catarina. | barras SC: 2015 148% · 2023 223% · 2026 126% |
| b12 | 3:09 | G | Os três estados (IMERG SUL out+nov/2026): o PR em verde-água forte; pino no centro-sul do PR (máximo de 2026) e pino fantasma no Alto Uruguai (máximo de 2023); terceira linha de barras PR; inserto da foto AEN de Pitanga. | barras PR: 2015 154% · 2023 158% · 2026 172% · pino CENTRO DA CHUVA 2026 · pino CENTRO DA CHUVA 2023 (ALTO URUGUAI) · cartão PITANGA (PR) · 05 NOV 2026 |
| b13 | 3:36 | B | Relevo editorial navy do Sul; miniaturas dos vídeos 008 e 010 entram no canto (cards). | card 008 (o Pacífico que passou 1997 e 2015) · card 010 (o calor que parou antes de São Paulo) |
| b14 | 3:58 | G | Câmera sobe até o Amazonas; camada IMERG AM out+nov/2026 em marrom; FOTO da estiagem 2026 no Amazonas. | ficha AMAZONAS 2026: 65% · 2015: 66% · cartão AMAZONAS · OUT 2026 (data conferida) |
| b15 | 4:12 | G | Os três estados de novo, 2026: o PR verde-água, o RS marrom; as duas réguas aparecem pequenas no canto, a da direita pisca. | chips PARANÁ: MAIS CHUVOSA DAS TRÊS · RS: ABAIXO DO NORMAL · na palavra 'oficialmente': régua RONI pisca |
| b16 | 4:28 | doc | DOCUMENTO: a página do NWS PNS 26-05 (13/01/2026) em papel claro, push-in no trecho 'effective February 1, 2026' (realce por cor, sem marca-texto amarelo); depois a régua da direita (RONI) entra ao lado da ONI. | aba 3 · A RÉGUA DA NOAA · cartão NOAA · 1º FEV 2026 · rótulo RONI · ÍNDICE RELATIVO · fórmula visual CAIXA DO PACÍFICO − FAIXA TROPICAL |
| b17 | 4:47 | doc | ASSINATURA 1 completa: as duas réguas lado a lado; a marca 2026 desliza da esquerda (2,73) para a direita (2,15), com um traço ligando as duas. | 2,73 → 2,15 · SET–NOV 2026 |
| b18 | 4:55 | doc | Na régua da direita, as marcas antigas acendem ACIMA de 2026 (1983 2,40 · 1997 2,28 · 2015 2,25); 2026 ganha o selo 4º; na meia oração da Austrália, selo pequeno BoM. | marcas 1983 2,40 · 1997 2,28 · 2015 2,25 · selo 2026: 4º DESDE 1950 · POR ENQUANTO · selo AUSTRÁLIA (BoM) · 24 NOV: ABAIXO DE 1982-83 |
| b19 | 5:30 | A | CTA ponte: o globo claro gira mostrando a faixa tropical inteira (20°S–20°N) levemente laranja; botão de inscrição 2 s. | botão INSCREVA-SE (2 s) · faixa 20°S–20°N desenhada |
| b20 | 5:44 | G | ASSINATURA 3: o Pacífico de 07/12/2026 em duas faixas (Blue Marble claro + OISST ≥ 2 °C em brasa); a de cima como é; na palavra 'descontando', a de baixo perde o piso e a mancha encolhe para o leste (animação de 2 s); inserto da boia TAO no Pacífico ao entardecer. | aba 4 · O PISO DOS TRÓPICOS · rótulos COMO É · MENOS O PISO DOS TRÓPICOS · cartão PACÍFICO · 07 DEZ 2026 |
| b21 | 6:03 | doc | Escada de cinco degraus em papel claro, um por El Niño (1982, 1997, 2015, 2023, 2026), subindo com o valor do piso; o de 2026 em laranja. | degraus 1982 +0,22 · 1997 +0,50 · 2015 +0,79 · 2023 +0,94 · 2026 +1,53 °C · selo PISO = MÉDIA 20°S–20°N · CÁLCULO NOSSO · NOAA |
| b22 | 6:37 | doc | Barra empilhada de 2026: embaixo o piso (cinza, 1,53), em cima o El Niño (laranja) até 3,8; ao lado, a barra de 1982 com piso fino. | barra 2026: PISO + EL NIÑO · barra 1982: PISO FINO |
| b23 | 6:55 | doc | DOCUMENTOS: título, autores e revista dos dois artigos (2021 ERL, 2024 J. Climate) entram como fichas; depois, ilustração simples do contraste: Pacífico laranja × resto da faixa tropical, com as nuvens de chuva tropical (ícones) seguindo o contraste. | fichas VAN OLDENBORGH ET AL. 2021 · ERL · L'HEUREUX ET AL. 2024 · J. CLIMATE · rótulo A CHUVA TROPICAL SEGUE O CONTRASTE |
| b24 | 7:22 | doc | As duas réguas com a marca de 2023: 1,99 na esquerda (quase na faixa MUITO FORTE), 1,42 na direita (faixa MODERADO); faixas de cor ao lado das réguas. | 2023: 1,99 → 1,42 · faixas MODERADO 1,0–1,5 · FORTE 1,5–2,0 · MUITO FORTE ≥ 2,0 |
| b25 | 7:38 | doc | DOCUMENTO: o boletim CPC de 12/11/2026 em papel claro; a câmera desce pelo texto; uma lupa procura 'super' e não acha (0 resultados); realce em 'strong-to-very strong' e '79%'. | aba 5 · SUPER? · cartão BOLETIM NOAA · 12 NOV 2026 · chip 'SUPER': 0 VEZES · chip FORTE A MUITO FORTE · > 79% ATÉ MARÇO |
| b26 | 7:54 | doc | Régua RONI com a linha HISTÓRICO em 2,5 acima de todas as marcas; 2026 em 2,15 abaixo; chip de probabilidade. | linha HISTÓRICO: 2,5 · chip ~60% (OUT–DEZ / NOV–JAN) · NOAA 12/11 |
| b27 | 8:06 | doc | Gráfico de linhas diárias (nossa conta relativa) 1982, 1997, 2015 e 2026, de outubro a fevereiro; 2026 cruza a de 1997; a seta da régua oficial 2,15 → 2,5. | picos 1982 2,57 · 2015 2,50 · 2026 2,33 · 1997 2,13 · selo CONTA NOSSA (SEM AJUSTE OFICIAL) · seta 2,15 → 2,5 |
| b28 | 8:39 | G | Tela dividida: à esquerda o Sentinel-2 de 20/11/2023 (cheia) com as fichas 2023 (1,99 · 1,42 · 194%); à direita o RS marrom de 2026 (2,73 · 2,15 · 81%); se a etapa 2 achar, foto do Guaíba em nível normal em 2026. | aba 6 · O QUE O NÚMERO NÃO DIZ · fichas 2023: 1,99 · 1,42 · CHUVA 194% · fichas 2026: 2,73 · 2,15 · CHUVA 81% |
| b29 | 9:04 | doc | Trecho do boletim CPC realçado: 'higher, though not guaranteed' com a tradução em legenda. | MAIS PROVÁVEIS, MAS NÃO GARANTIDOS · NOAA 12/11 |
| b30 | 9:14 | G | Os três estados do Sul em três mapas IMERG out+nov (2015 · 2023 · 2026), lado a lado, mesma escala; um pino no máximo de cada ano acende em sequência (sul do RS → Alto Uruguai → centro-sul do PR). | rótulos 2015 · 2023 · 2026 · pinos SUL DO RS · ALTO URUGUAI · CENTRO-SUL DO PR |
| b31 | 9:33 | A | FOTO AEN de Pitanga (rio cheio, céu cinza) e, na palavra 'outra', o RS marrom; chip para 'você'. | chip O TAMANHO NÃO DIZ ONDE |
| b32 | 9:46 | doc | DOCUMENTO: a página da previsão dez–fev do Painel El Niño nº 6 em papel claro, push-in no mapa de chuva; chip de probabilidade. | cartão PAINEL EL NIÑO · BOLETIM 6 · NOV 2026 · chip DEZ–FEV: NORMAL A ACIMA NO SUL E SUDESTE · ABAIXO NO NORTE · selo PROBABILIDADE PARA A ESTAÇÃO |
| b33 | 10:06 | doc | As duas réguas, completas, lado a lado: à esquerda 2026 no topo (2,73); à direita 2026 em 4º (2,15) com a linha de 1983 (2,40) e a linha HISTÓRICO (2,5) acima; chip 60%. | aba A RESPOSTA · TRADICIONAL: SIM · 2,73 · OFICIAL: AINDA NÃO · 2,15 × 2,40 · chip ~60% DE VIRAR (NOAA, NOV) |
| b34 | 10:31 | G | ASSINATURA 3 de novo: as duas faixas do Pacífico do mesmo dia; rótulos curtos. | rótulos PACÍFICO + PISO · SÓ O DESTAQUE DO PACÍFICO |
| b35 | 10:43 | G | Pagamento do loop: o globo gira do Pacífico para o Brasil e para no mapa de chuva (IMERG) do Sul; ícones das três fontes: satélite da NASA, estações do INMET, Painel El Niño. | chip O TAMANHO: PERGUNTA SOBRE O PACÍFICO · chip A CHUVA: NO MAPA DA CHUVA · ícones SATÉLITE · ESTAÇÕES INMET · PAINEL EL NIÑO |
| b36 | 11:02 | A | Fecho: tela dividida RS 2023 (Sentinel) × PR 2026 (foto AEN Pitanga); depois ícone de SMS 40199 sobre o mapa do Sul; tela final com os vídeos 008 e 010. | chips RS: 2023 > 2026 · PR: 2026 > 2023 · ficha CEP POR SMS PARA 40199 · tela final com 008 e 010 |

## Sensibilidade
Sem vítimas, sem pessoas em sofrimento, sem TV; a cheia de 2023 de longe (satélite; foto de chão com gente de longe ou de costas); legendas neutras LUGAR · DATA; nada de Rio Negro 2023 nem RS 2024 (anedotas da manada); foto do Amazonas só de 2026 e com data conferida.
