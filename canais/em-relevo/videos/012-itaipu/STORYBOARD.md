# Storyboard: Em Relevo 012 (E se Itaipu se rompesse? hipótese — seguir a água até o fim do cânion)

Etapa 1 (19/12/2026). Fonte: `shared/storyboard.py` → `shared/storyboard.json`, `shared/cenas.json` (cópias na raiz). Duração estimada **~10:03**; 46 blocos; ~195 eventos visuais (~19/min, alvo 2–4 s por evento); tempo por estilo: A 169 s · B 54 s · G 96 s · doc 285 s. **Zero imagem de IA no corpo**; 26 mídias/dados distintos, 25 reais (fotos, satélite, documentos); custo de imagem US$ 0.
Foto/satélite real nos tempos ~0:06, 0:26, 0:37, 0:45, 1:13, 1:34, 2:01, 2:10, 2:23, 2:42, 2:58, 4:15, 4:36, 5:17, 5:30, 5:41, 6:21, 6:32, 7:17, 7:34, 7:49, 8:41, 9:15, 9:43 (maior intervalo ~77 s; meta: imagem real a cada ≤ 60–90 s).

## Trailer (b01–b08): flash → bloco do corpo
Montar **depois** do corpo, com os planos reais do bloco de origem (encurtados, fora de ordem, tensão crescente: lago → estudo → pico → cidades → cânion → fim → vazio). Sem apresentação nem CTA. Volta: b08 termina em 'Vamos do começo.' + corte de câmera duro, whoosh reverso e 0,4 s de preto; o b09 abre em outro plano (1983), sem repetir a abertura. **QA:** conferir na `legendas.srt` o início/fim de cada flash e o corte de volta (≤ 0:50).

| flash | t est. | bloco de origem | plano |
|---|---|---|---|
| b01 | 0:00 | — | Câmera alta e lenta sobre o lago e a barragem em satélite claro (o plano de abertura do b13, ainda sem rótulos); na palavra 'hipótese' a imagem dessatura 30% e entra a faixa coral. |
| b02 | 0:06 | b14 | FLASH de b14: o lago inteiro visto do alto, o contorno pisca em ciano; contador sobe até 29 BI m³ e vira '≈ 30 DIAS DE RIO'. |
| b03 | 0:12 | b10 | FLASH de b10/b20: a 1ª página do estudo em papel claro, push-in no título; corte para o hidrograma de 1983 (linha) por 1 s. |
| b04 | 0:16 | b22 | FLASH de b22: a RÉGUA DA ÁGUA estica para cima e a câmera recua até 221.149; marca de 1983 lá embaixo. |
| b05 | 0:26 | b23 | FLASH de b23–b24: as duas colunas de Foz (23 → 361 ha) crescem; corte para as de Ciudad del Este (109 → 578). |
| b06 | 0:33 | b27 | FLASH de b27: o bloco 3D cortado logo abaixo da barragem; a régua branca desce da borda ao rio. |
| b07 | 0:37 | b34 | FLASH de b34: a câmera desce o rio e pousa em Posadas–Encarnación; as bordas do vale se abaixam e o rio se alarga. |
| b08 | 0:42 | b35 | FLASH de b35: o rio depois de Posadas em relevo editorial navy, sem nenhum dado (vazio proposital); depois a transição de volta ao início. |

## Linguagem visual (visual v2 do canal)
- **A = satélite/relevo real 3D**; **B = relevo editorial navy**; **G = perfis/cortes sobre o relevo**; **doc = papel claro** (régua, colunas, documentos). Câmera sempre em movimento; trocas A↔B só no corte; legenda só LUGAR · DATA; créditos só na descrição.
- **Hipótese x operação normal:** foto real do vertedouro = operação normal, com o **ano da foto** na legenda (nunca '2026' se a foto não for de 2026). Tudo do cenário do estudo leva o selo fixo **HIPÓTESE · ESTUDO UFPR 2024** e entra só como número/coluna; o único esquema de água (b30) é rotulado **ESQUEMA · SEM COTA**. Nenhuma mancha, onda ou tempo de chegada.
- **Segurança:** o trecho de terra do cenário só aparece como nome no mapa geral (b21), sem zoom e sem seta; nada de detalhe operacional.

## Assinaturas
1. **A régua da água** (b04, b17–b19, b21–b22): régua vertical em m³/s; marcas reais embaixo, faixa coral HIPÓTESE acima de 72.020; estica até 221.149.
2. **Os cortes do cânion** (b06, b16, b27–b31, b34, b42): fatias 3D de `dados/perfis_vale.json` ao longo do rio, régua da borda ao rio, exagero vertical declarado (mesma linguagem da Thumb C, `embalagem/kit/previa_c.py`).
3. **O caminho da água** (b02, b07, b13, b31, b33, b44): câmera contínua do lago a Posadas, marcos km 1927 → 1585.
4. **As colunas por cidade** (b05, b23–b24, b43): só a cheia × cheia + ruptura, em ha.

## Vídeo real com licença
Busca de 19/12: nenhum vídeo livre de Itaipu (Commons = NBR/TV Brasil, fora). **Etapa 2:** refazer a busca (Commons, Pexels, Pixabay, NASA/USGS) e registrar o resultado no `FONTES-E-LICENCAS.md`; se achar com licença conferida por arquivo, entra em b17 (vertedouro) e b29 (cânion), marcados 'VÍDEO SE HOUVER'. Sem vídeo, fica a foto com Ken Burns.

## Mídias reais e dados
| arquivo | blocos | licença/crédito (descrição) | status |
|---|---|---|---|
| `dados/perfis_vale.json` | b06, b16, b27, b31, b34, b42 | cálculo nosso, AWS Terrain Tiles (Mapzen/SRTM) | pronto |
| `dl/docs/chequeado-2026-10-14.png` | b41 | Chequeado, citação do título/selo | A GERAR |
| `dl/docs/itaipu-nota-2026-09-29.png` | b41 | Itaipu Binacional, nota pública (citação) | A GERAR |
| `dl/docs/levis-palu-2024.pdf` | b03, b10, b20 | Levis & Palú 2024, II FluHidros/ABRHidro, documento público (citação) | A BAIXAR |
| `dl/fotos/A02.jpg` | b02, b13 | IHA Central Office, CC BY 2.0 (Commons) | A BAIXAR |
| `dl/fotos/C02.jpg` | b24 | O.Mustafin, CC0 | A BAIXAR |
| `dl/fotos/C03.jpg` | b32 | O.Mustafin, CC0 | A BAIXAR |
| `dl/fotos/C04.jpg` | b11 | Falk2, CC BY-SA 4.0 | A BAIXAR |
| `dl/fotos/J02.jpg` | b39 | Adrian Michael, CC BY-SA 3.0 | A BAIXAR |
| `dl/fotos/J03.jpg` | b15 | Cmasi, CC BY-SA 4.0 | A BAIXAR |
| `dl/fotos/J05.jpg` | b29, b38 | Lumamaia, CC BY-SA 3.0 | A BAIXAR |
| `dl/fotos/J06.jpg` | b42 | Trilhas e Lugares, CC BY-SA 2.0 (o download de 19/12 voltou HTML: baixar pela URL original do Commons) | A BAIXAR |
| `dl/fotos/J07.jpg` | b27 | Albasmalko, CC BY-SA 3.0 | A BAIXAR |
| `dl/fotos/J08.jpg` | b16 | Gabriel Resende Veiga, CC BY-SA 4.0 | A BAIXAR |
| `dl/fotos/J10.jpg` | b05, b23 | Falk2, CC BY-SA 4.0 | A BAIXAR |
| `dl/fotos/J11.jpg` | b28 | Falk2, CC BY-SA 4.0 | A BAIXAR |
| `dl/fotos/J12.jpg` | b46 | Pedro Nardi, CC BY 4.0 | A BAIXAR |
| `dl/fotos/J14.jpg` | b28 | Falk2, CC BY-SA 4.0 | A BAIXAR |
| `dl/fotos/V07.jpg` | b18 | Krzysztof Rudnik, CC BY-SA 3.0 | A BAIXAR |
| `dl/fotos/V10.jpg` | b17 | Adrian Michael, CC BY-SA 3.0 (ano da foto na legenda) | A BAIXAR |
| `dl/fotos/V14.jpg` | b19 | Cesar I. Martins, CC BY 2.0 (jan/2016) | A BAIXAR |
| `dl/fotos/posadas-encarnacion.jpg` | b07, b33 | Commons, licença por arquivo | A BUSCAR |
| `dl/fotos/puerto-iguazu.jpg` | b24 | Commons, licença por arquivo | A BUSCAR |
| `dl/sat/landsat-1983-corrientes.jpg` | b37, b38, b44 | USGS Landsat, domínio público | A BUSCAR |
| `dl/sat/landsat-1983-itaipu.jpg` | b09 | USGS Landsat, domínio público (plano B: NASA EO S02) | A BUSCAR |
| `dl/thumbs-base/J04.jpg` | b15 | MTur Destinos/Zig Koch, domínio público (crédito pedido) | baixada |

## Plano por bloco
| bloco | t est. | estilo | plano | camadas |
|---|---|---|---|---|
| b01 | 0:00 | A | Câmera alta e lenta sobre o lago e a barragem em satélite claro (o plano de abertura do b13, ainda sem rótulos); na palavra 'hipótese' a imagem dessatura 30% e entra a faixa coral. | faixa coral grande HIPÓTESE (fica 3 s) · texto E SE ITAIPU SE ROMPESSE? |
| b02 | 0:06 | A | FLASH de b14: o lago inteiro visto do alto, o contorno pisca em ciano; contador sobe até 29 BI m³ e vira '≈ 30 DIAS DE RIO'. | contador 29 BILHÕES DE m³ · chip ≈ 1 MÊS DE RIO |
| b03 | 0:12 | doc | FLASH de b10/b20: a 1ª página do estudo em papel claro, push-in no título; corte para o hidrograma de 1983 (linha) por 1 s. | chip 1983 |
| b04 | 0:16 | doc | FLASH de b22: a RÉGUA DA ÁGUA estica para cima e a câmera recua até 221.149; marca de 1983 lá embaixo. | selo fixo HIPÓTESE · ESTUDO UFPR 2024 · contador 221.149 m³/s · chip 5,6× 1983 |
| b05 | 0:26 | doc | FLASH de b23–b24: as duas colunas de Foz (23 → 361 ha) crescem; corte para as de Ciudad del Este (109 → 578). | selo fixo HIPÓTESE · ESTUDO UFPR 2024 · FOZ +338 ha · CIUDAD DEL ESTE +469 ha |
| b06 | 0:33 | G | FLASH de b27: o bloco 3D cortado logo abaixo da barragem; a régua branca desce da borda ao rio. | régua +100 m |
| b07 | 0:37 | A | FLASH de b34: a câmera desce o rio e pousa em Posadas–Encarnación; as bordas do vale se abaixam e o rio se alarga. | marco km 1585 · cartão POSADAS · ENCARNACIÓN |
| b08 | 0:42 | B | FLASH de b35: o rio depois de Posadas em relevo editorial navy, sem nenhum dado (vazio proposital); depois a transição de volta ao início. | texto SEM CONTA PUBLICADA |
| b09 | 0:45 | A | Satélite de 1983 (Landsat, o lago com 8 meses) em Ken Burns; a câmera desce até o rio abaixo da barragem; contador de vazão sobe até 39.790. | cartão RIO PARANÁ · 15 JUN 1983 · contador 39.790 m³/s · chip MAIOR VAZÃO DIÁRIA DA SÉRIE (1983–2019) |
| b10 | 1:03 | doc | A 1ª página do estudo em papel claro (título, autores, evento) e o hidrograma de 1983 desenhado por baixo. | rótulo LEVIS & PALÚ · UFPR · 2024 |
| b11 | 1:13 | A | As três cidades em satélite claro com pinos (Foz, Ciudad del Este, Puerto Iguazú); na palavra 'você', os pinos pulsam. | pergunta PARA ONDE IRIA TODA ESSA ÁGUA? · pinos FOZ · CIUDAD DEL ESTE · PUERTO IGUAZÚ |
| b12 | 1:23 | B | Relevo editorial navy; o rio inteiro até Posadas aparece como fio e a parte depois de Posadas fica apagada (o loop). | faixa coral HIPÓTESE · SÓ NÚMEROS PUBLICADOS · na palavra 'ninguém': trecho apagado pisca |
| b13 | 1:34 | A | ASSINATURA 3 abre: o lago em satélite claro (Sentinel-2), câmera alta acompanhando os 170 km. | aba 1 · O LAGO · fichas 170 km · 1.350 km² · 29 BI m³ |
| b14 | 1:45 | doc | Relógio de dias em papel claro: a vazão média enche um tanque com o volume do lago; o calendário corre até 30. | 11.263 m³/s · MÉDIA 1983–2019 · ≈ 30 DIAS · UM MÊS DE RIO |
| b15 | 2:01 | A | A barragem inteira vista de cima em satélite; os dez trechos acendem em sequência como uma linha (sem zoom em nenhum). | chip ~8 km · 10 TRECHOS · legenda CONCRETO · PEDRA · TERRA |
| b16 | 2:10 | G | Corte lateral 3D na barragem: a crista a 225 m e o rio a ~100 m; a diferença é marcada com uma régua (prévia da ASSINATURA 2). | 225 m (CRISTA) · ~100 m (RIO) · na palavra 'guarde': a régua pisca |
| b17 | 2:23 | doc | ASSINATURA 1 abre: a RÉGUA DA ÁGUA vazia; marca da média (11 mil) e de 13/10/2026 (10.700, 17,2%). Foto real do vertedouro aberto em Ken Burns ao lado (legenda com o ANO DA FOTO, nunca 2026 se não for). | aba 2 · A RÉGUA DA ÁGUA · marca MÉDIA 11.263 · marca 13 OUT 2026 · 10.700 (17,2%) |
| b18 | 2:42 | doc | Na régua: 1983 (39.790); o topo do vertedouro (62.200) como linha grossa; a cheia de projeto (72.020) tracejada acima. | marca 1983 · 39.790 · linha VERTEDOURO 62.200 · tracejado PROJETO 72.020 |
| b19 | 2:58 | doc | A marca de 1983 brilha bem abaixo da linha do vertedouro (a folga em destaque); acima de 72.020, a régua continua em branco com a faixa HIPÓTESE. | chip FOLGA · faixa coral ACIMA DISTO: HIPÓTESE |
| b20 | 3:10 | doc | O estudo em papel claro (título, autores, evento) e o hidrograma de 1983 sendo escalado para cima (a mesma forma, mais alta). | aba 3 · A CONTA DO ESTUDO · selo fixo HIPÓTESE · ESTUDO UFPR 2024 · chip CHEIA DE 10 MIL ANOS = 1 VEZ A CADA 10 MIL ANOS, EM MÉDIA |
| b21 | 3:31 | doc | Na régua: 51.451 abaixo da linha do vertedouro (o vertedouro dá conta). Depois, dois chips de condição do cenário (CHEIA DE 10 MIL ANOS + 6 DE 14 COMPORTAS SEM ABRIR). O mapa geral da barragem pequeno no canto com o nome do trecho de terra, sem zoom, sem seta. | selo fixo HIPÓTESE · ESTUDO UFPR 2024 · marca 51.451 (1,3× 1983) · chips CONDIÇÕES DO CENÁRIO · nota OUTROS MODOS NÃO AVALIADOS |
| b22 | 4:01 | doc | A régua estica e a câmera recua até 221.149; as marcas reais viram tracinhos lá embaixo. | selo fixo HIPÓTESE · ESTUDO UFPR 2024 · contador 221.149 m³/s · chips 5,6× 1983 · 3,6× VERTEDOURO |
| b23 | 4:15 | doc | ASSINATURA 4: duas colunas para Foz (SÓ A CHEIA 23 ha × CHEIA + RUPTURA 361 ha); a diferença +338 se destaca; foto real do rio visto da ponte em direção a Foz ao fundo, esmaecida. | selo fixo HIPÓTESE · ESTUDO UFPR 2024 · FOZ DO IGUAÇU · 23 → 361 ha · +338 ha ≈ 3,4 km² · nota FAIXA AO LONGO DO RIO · SEM MAPA PUBLICADO |
| b24 | 4:36 | doc | As colunas de Ciudad del Este (109 → 578) e Puerto Iguazú (9 → 153) entram ao lado; soma +950 ha. | selo fixo HIPÓTESE · ESTUDO UFPR 2024 · CIUDAD DEL ESTE +469 · PUERTO IGUAZÚ +144 · TOTAL +950 ha |
| b25 | 4:52 | A | As três cidades inteiras em satélite claro, sem nenhuma mancha; contorno urbano leve (a escala da cidade × os hectares, sem fração). | chip NÃO É A CIDADE INTEIRA · chip SEM TEMPO DE CHEGADA |
| b26 | 5:03 | B | Relevo editorial navy; o número 221.149 encolhe ao lado de um ponto de interrogação; a câmera começa a descer para o rio. | botão INSCREVA-SE (2 s) · pergunta POR QUE TÃO POUCO? |
| b27 | 5:17 | G | ASSINATURA 2: o bloco 3D cortado logo abaixo da barragem (relevo real, exagero vertical declarado); a régua desce da borda ao rio. | aba 4 · O CÂNION · régua 135 m · nota RELEVO REAL · VERTICAL 2× |
| b28 | 5:30 | G | Novas fatias: Ponte da Amizade (133 m) e Marco das Três Fronteiras (109 m), com fotos reais nos dois lugares. | PONTE DA AMIZADE · 133 m · MARCO DAS TRÊS FRONTEIRAS · 109 m |
| b29 | 5:41 | G | Volta ao corte da barragem: crista 225 e rio ~100 lado a lado; o fundo do cânion acende; as cidades aparecem lá em cima, nas bordas. | 225 → ~100 · MAIS DE 100 m DE FUNDO |
| b30 | 5:57 | G | No corte, uma faixa ciano TRANSLÚCIDA e rotulada sobe só como ESQUEMA (sem cota, sem cidade) para mostrar 'partes baixas junto ao rio'. | rótulo ESQUEMA · SEM COTA · selo fixo HIPÓTESE · ESTUDO UFPR 2024 · citação 'NÃO É RODEADO DE PLANÍCIES' (estudo) |
| b31 | 6:09 | A | ASSINATURA 3: a câmera segue o rio com Paraguai e Argentina dos lados; fatias aparecem em Eldorado (156), Corpus (75) e Candelaria (60). | ELDORADO 156 m · CORPUS 75 m · CANDELARIA 60 m |
| b32 | 6:21 | A | As cinco cidades da tríplice fronteira com pinos e população somada. | ≈ 825 MIL PESSOAS · pinos 5 CIDADES |
| b33 | 6:32 | A | ASSINATURA 3: marcos da hidrovia 1927 → 1585 passando; pouso em Posadas–Encarnación. | aba 5 · ONDE O CÂNION ACABA · km 1927 → km 1585 (≈ 340 km) · cartão POSADAS · ENCARNACIÓN |
| b34 | 6:40 | G | A fatia de Posadas–Encarnación: bordas a ~15 m; uma linha +20 m mostra o vale passando de 9 km de largura; comparação com a fatia da barragem (135 m). | BORDAS ~15 m · +20 m → > 9 km · É ALI QUE O CÂNION ACABA |
| b35 | 6:53 | B | Relevo editorial: a área do modelo do estudo (412 km) acesa; Yacyretá logo abaixo e tudo depois dela apagado. | MODELO: 412 km · YACYRETÁ: FORA DO MODELO · SEM CONTA PÚBLICA DAQUI PARA BAIXO |
| b36 | 7:09 | B | O trecho apagado pisca uma vez (paga o loop do b12). | O TRECHO QUE NINGUÉM CALCULOU |
| b37 | 7:17 | A | Satélite de 1983 da cheia real no Paraná (Corrientes/Resistencia), legenda com o ano; a câmera mostra a planície. | cartão ARGENTINA · CHEIA DE 1982–83 · ≈ 4 MILHÕES DE ha · ≈ 300 MIL PESSOAS FORA DE CASA |
| b38 | 7:34 | doc | Duas barras de escala em papel claro: CÂNION (centenas de ha, estudo) × PLANÍCIE (milhões de ha, cheia real de 1983); a de cima quase some. | CENTENAS × MILHÕES · chip A MAIOR INCERTEZA |
| b39 | 7:49 | A | A barragem em satélite claro; ícones simples (instrumento, dreno, sismógrafo) contam; foto real da parede de jusante. | aba 6 · QUEM VIGIA · ≈ 3 MIL INSTRUMENTOS · ≈ 5 MIL DRENOS · 7 ESTAÇÕES SISMOLÓGICAS · DESDE 1978 |
| b40 | 8:03 | doc | Linha do tempo em papel claro de 1975 a 2026 com 24 marcas; a última acende. | 24ª AVALIAÇÃO · 27 NOV 2026 · SEM ANOMALIAS |
| b41 | 8:17 | doc | Os dois boatos como documentos: a nota de desmentido da Itaipu (29/09/2026) e o selo FALSO do Chequeado (14/10/2026). | 29 SET 2026 · DESMENTIDO · 14 OUT 2026 · FALSO |
| b42 | 8:41 | G | A RESPOSTA: o caminho inteiro em um só movimento: lago → crista → corte do cânion (+100 m). | aba A RESPOSTA · MAIS DE 100 m |
| b43 | 8:54 | doc | As três colunas por cidade juntas (ASSINATURA 4), com o selo de hipótese. | selo fixo HIPÓTESE · ESTUDO UFPR 2024 · FOZ +338 · CDE +469 · PI +144 |
| b44 | 9:15 | A | Pouso em Posadas–Encarnación; o trecho depois fica apagado; inserto do satélite de 1983 (milhões de ha). | O TRECHO QUE NINGUÉM CALCULOU |
| b45 | 9:29 | doc | Duas colunas em papel claro: O QUE SE SABE × O QUE NÃO SE SABE (3 itens cada). | SE SABE: RELEVO · ESTUDO · CHEIA REAL · NÃO SE SABE: TEMPO · OUTROS MODOS · DEPOIS DO CÂNION |
| b46 | 9:43 | A | Fecho: a fronteira em satélite; cartão do SMS; 'confira no site da Itaipu'; foto real da Ponte da Amizade. | cartão CEP POR SMS → 40199 · chip CONFIRA NO SITE DA ITAIPU · pinos FOZ · CDE · PUERTO IGUAZÚ |

## Sensibilidade
Sem vítimas, sem pessoas em sofrimento, sem TV, sem IA no corpo; a cheia de 1983 só por satélite (ou foto histórica com licença, de longe); legendas neutras LUGAR · DATA; nada da manada como cena (piscinas, prédio de N andares, St. Francis, Kakhovka, tempos na ponte, fórmula de 1892).
