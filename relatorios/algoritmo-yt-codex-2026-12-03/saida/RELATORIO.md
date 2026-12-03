# Algoritmo do YouTube e desempenho de três canais
**Segunda opinião independente · 03/12/2026**

## Resumo em cinco linhas

1. **Dossier** · Impressões e views caminham juntas em D7 (ρ = 0,83, n = 12). O CTR de estreia quase nada diz sobre alcance dos quatro dias seguintes.
2. **Cosa Nostra** · Teve 56 views na primeira semana e 34.199 na terceira. Encaminhou milhares de views para KGB e SS, com tráfego também no sentido inverso.
3. **Em Relevo** · Porto Alegre abriu com mais views. El Niño 2026 ultrapassou o vídeo e reteve mais público. São cinco vídeos com D7 observável.
4. **Come Again** · O piloto tem 253 views públicas e 3.701 impressões registradas. Ainda falta uma janela comparável de Analytics.
5. **Prioridade** · Meça por idade e origem, teste a embalagem de Medellín, aproveite conexões reais e teste a primeira evidência no mapa.

## 1. Modelo mental com fontes primárias

**Fato publicado.** O objetivo público é recomendar algo que aquele espectador queira ver e considere satisfatório. Na Home o histórico de visualização é central. Em Próximo, o vídeo atual é o sinal principal. Entram também buscas, inscrições, likes, dislikes, “Não tenho interesse”, “Não recomendar canal” e pesquisas. O blog descreve tempo de valor associado a avaliações de 4–5 estrelas e estima respostas para quem não responde. Critérios de responsabilidade e elegibilidade podem prevalecer. Os pesos e a fórmula atuais são privados. [Central de Ajuda](https://support.google.com/youtube/answer/16089387) · [Blog do YouTube](https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/)

**Clique, consumo e satisfação.** Covington (2016, §§3–4) descreveu geração de candidatos e ranking por tempo esperado por impressão, com exemplos clicados ponderados pelo tempo visto no treino. Zhao (2019, §§3–5) descreveu ranking multitarefa no Próximo, com objetivos de engajamento e satisfação, e uma torre auxiliar para o viés de seleção, incluindo posição. Uma posição alta pode ganhar cliques por exposição. O CTR do Studio agrega posições e públicos. [Covington et al.](https://doi.org/10.1145/2959100.2959190) · [Zhao et al.](https://research.google/pubs/recommending-what-video-to-watch-next-a-multitask-ranking-system/)

**Vídeo novo e canal pequeno.** A FAQ confirma que vídeos novos aparecem na Home. Covington usou idade do exemplo no treino para modelar atualidade. Chen testou coleta exploratória e correção do viés de aprender com listas escolhidas pela política anterior. Singh usou IDs discretos derivados do conteúdo e obteve melhora maior na métrica de ranking para itens com até 24 h que no agregado. O resultado esclarece a partida a frio de itens. A escala da distribuição inicial de um canal pequeno permanece desconhecida. [FAQ de desempenho](https://support.google.com/youtube/answer/141805) · [Chen et al.](https://arxiv.org/abs/1812.02353) · [Singh et al.](https://arxiv.org/abs/2306.08121)

**Sessão e longo prazo.** Chen (WSDM 2019, §6.2) avaliou retorno em 4–10 horas e corrigiu a probabilidade de um item aparecer nas listas de K recomendações. Ie (SlateQ, 2019, §§4 e 7) decompôs o valor de uma lista pelo item escolhido, sob hipóteses sobre escolha e transição, e testou uma melhoria de política na Home. Wang (KDD 2022) testou comportamentos intermediários como substitutos de experiência de longo prazo, com revisitação como desfecho. São experimentos históricos com horizontes e métricas distintos. [Chen et al.](https://arxiv.org/abs/1812.02353) · [Ie et al.](https://arxiv.org/abs/1905.12767) · [Wang et al.](https://research.google/pubs/surrogate-for-long-term-user-experience-in-recommender-systems/)

**Efeito do histórico.** No experimento de notícias dos bots contrafactuais de Hosseinmardi, o Próximo mudou mais rápido que a Home após a troca da dieta partidária por moderada. A comparação causal vale para as intervenções e perfis simulados pelos autores. O estudo não identifica o efeito em documentários ou a função de recompensa. [Hosseinmardi et al., PNAS 2024](https://www.pnas.org/doi/10.1073/pnas.2313377121)

**Inferência para a fábrica.** O vídeo compete por um lugar específico diante de uma pessoa. Uma ampliação de público pode coincidir com CTR menor e mais views. A embalagem precisa definir uma expectativa que o vídeo confirme. O teste nativo compara as versões do mesmo vídeo pelo tempo assistido. Uma sequência editorial pode ajudar a continuar, mas cliques da tela final e views de Sugeridos são resultados distintos. [Fatores externos](https://support.google.com/youtube/answer/16558238) · [CTR](https://support.google.com/youtube/answer/7628154) · [A/B nativo](https://support.google.com/youtube/answer/16391400)

**Folclore.** Não há base para cotas fixas de impressões, CTR mínimo de 6%, barreira de ranking aos 30 s, punição por faltar um dia, transferência automática de autoridade após um hit ou peso universal de um dislike. A FAQ informa que o horário pode ajudar audiência inicial e que o impacto duradouro é desconhecido. A faixa pública de 2–10% de CTR descreve uma distribuição. [FAQ de desempenho](https://support.google.com/youtube/answer/141805) · [FAQ de CTR](https://support.google.com/youtube/answer/7628154)

## 2. Dados

### Método

- Unidade de análise por ID. Entraram 17 vídeos longos Dossier, 6 Em Relevo e 1 Come Again. Têm D7 completo de views 12, 5 e 0, respectivamente. Retirei o upload incorreto Donlim7AJMg, o Short e cinco IDs da antiga série de guerra. Preenchi datas ausentes pelo Studio quando possível. Em El Niño 1983 usei 16/11 pela primeira atividade e excluí o ID das análises de calendário.
- Analytics diário até 28/11, Reporting até 01/12, snapshots públicos até 03/12. D7 significa D0–D6 e D14 significa D0–D13, contando a data publicada como D0. Alcance usa só o relatório básico. CTR é ponderado por impressões. Dias sem linha de alcance contribuem zero à soma observada dentro de uma janela madura, o que pode subestimar alcance se a exportação estiver incompleta.
- Usei duração média e percentual diário publicados no Analytics ponderados por views como aproximação. A curva mais recente foi interpolada em 30 s, 60 s e metade do vídeo. Essa curva e o mix acumulado de tráfego podem incluir dias posteriores a D7. Os cruzamentos de antecedência usam exclusivamente sinais de D0–D2 contra resultados posteriores.
- Spearman com postos médios e IC percentil de 95% sobre 5.000 reamostragens de vídeos, descartadas as reamostragens sem variância. Forte descritivo requer n ≥ 8, |ρ| ≥ 0,70 e IC de mesmo sinal. Sugestivo requer n ≥ 5 e |ρ| ≥ 0,35. O restante é anedótico/fraco ou sem estimativa. O IC não corrige múltiplas comparações ou dependência entre vizinhos. Com n muito pequeno, até um IC estreito pode refletir reamostragens pouco informativas.

### Correlações principais

| Cruzamento | Canal | n | ρ | IC 95% | Força |
|---|---|---:|---:|---|---|
| Impressões D14 × Views D14 | dossie-es | 8 | 0,86 | [0,32; 1,00] | Forte descritivo |
| Impressões D14 × Views D14 | em-relevo | 3 | -0,50 | [-1,00; 1,00] | Anedótico/fraco |
| Impressões D14 × Views D14 | come-again | 0 | — | — | Sem estimativa |
| Impressões D14 × Views D14 | Todos | 11 | 0,84 | [0,40; 1,00] | Forte descritivo |
| Impressões D7 × Views D7 | dossie-es | 12 | 0,83 | [0,47; 0,97] | Forte descritivo |
| Impressões D7 × Views D7 | em-relevo | 5 | 0,80 | [0,11; 1,00] | Sugestivo |
| Impressões D7 × Views D7 | come-again | 0 | — | — | Sem estimativa |
| Impressões D7 × Views D7 | Todos | 17 | 0,76 | [0,41; 0,94] | Forte descritivo |
| Impressões D7 × Views D7 | Dossier sem Cosa Nostra | 11 | 0,81 | [0,41; 0,97] | Forte descritivo |
| CTR D7 × Views D7 | dossie-es | 12 | 0,56 | [-0,02; 0,92] | Sugestivo |
| CTR D7 × Views D7 | em-relevo | 5 | -0,40 | [-1,00; 0,88] | Sugestivo |
| CTR D7 × Impressões D7 | dossie-es | 13 | 0,06 | [-0,62; 0,66] | Anedótico/fraco |
| CTR D7 × Impressões D7 | em-relevo | 5 | -0,60 | [-1,00; 1,00] | Sugestivo |
| % visto D0–2 × Impressões D3–6 | dossie-es | 12 | -0,05 | [-0,73; 0,76] | Anedótico/fraco |
| % visto D0–2 × Impressões D3–6 | em-relevo | 5 | 0,10 | [-1,00; 1,00] | Anedótico/fraco |
| CTR D0–2 × Impressões D3–6 | dossie-es | 12 | 0,02 | [-0,66; 0,68] | Anedótico/fraco |
| CTR D0–2 × Impressões D3–6 | em-relevo | 5 | -0,30 | [-1,00; 1,00] | Anedótico/fraco |
| % visto D7 × Views D7 | dossie-es | 12 | 0,50 | [-0,23; 0,92] | Sugestivo |
| % visto D7 × Views D7 | em-relevo | 5 | -0,60 | [-1,00; 1,00] | Sugestivo |
| % visto D7 × Views D7 | come-again | 0 | — | — | Sem estimativa |
| % visto D7 × Views D7 | Todos | 17 | 0,68 | [0,27; 0,90] | Sugestivo |
| % visto D7 × Views D7 | Dossier sem Cosa Nostra | 11 | 0,76 | [0,20; 0,96] | Forte descritivo |
| Duração média vista D7 × Views D7 | dossie-es | 12 | 0,57 | [-0,16; 0,98] | Sugestivo |
| Duração média vista D7 × Views D7 | em-relevo | 5 | -0,70 | [-1,00; 0,88] | Sugestivo |
| Duração do vídeo × Views D7 | dossie-es | 12 | 0,30 | [-0,36; 0,92] | Anedótico/fraco |
| Duração do vídeo × Views D7 | em-relevo | 5 | -0,20 | [-1,00; 1,00] | Anedótico/fraco |
| Retenção 30 s × Views D7 | dossie-es | 12 | 0,43 | [-0,14; 0,82] | Sugestivo |
| Retenção 30 s × Views D7 | em-relevo | 5 | -0,50 | [-1,00; 1,00] | Sugestivo |
| Retenção 60 s × Views D7 | dossie-es | 12 | 0,15 | [-0,47; 0,66] | Anedótico/fraco |
| Retenção 60 s × Views D7 | em-relevo | 5 | -0,50 | [-1,00; 1,00] | Sugestivo |
| Retenção na metade × Views D7 | dossie-es | 12 | 0,17 | [-0,42; 0,61] | Anedótico/fraco |
| Retenção na metade × Views D7 | em-relevo | 5 | -0,30 | [-1,00; 1,00] | Anedótico/fraco |
| % Navegação × Views D7 | dossie-es | 12 | -0,36 | [-0,81; 0,33] | Sugestivo |
| % Navegação × Views D7 | em-relevo | 5 | 0,41 | [-1,00; 1,00] | Sugestivo |
| % Sugeridos × Views D7 | dossie-es | 12 | 0,48 | [-0,16; 0,93] | Sugestivo |
| % Sugeridos × Views D7 | em-relevo | 5 | 0,10 | [-1,00; 1,00] | Anedótico/fraco |
| % Busca × Views D7 | dossie-es | 12 | -0,43 | [-0,83; 0,26] | Sugestivo |
| % Busca × Views D7 | em-relevo | 5 | -0,70 | [-1,00; 0,88] | Sugestivo |
| % Próprios identificados × Views D7 | dossie-es | 12 | 0,05 | [-0,66; 0,67] | Anedótico/fraco |
| % Próprios identificados × Views D7 | em-relevo | 5 | -0,22 | [-1,00; 1,00] | Anedótico/fraco |
| Título história completa × Views D7 | dossie-es | 12 | -0,36 | [-0,83; 0,31] | Sugestivo |
| Thumb objeto-símbolo × Views D7 | dossie-es | 1 | — | — | Sem estimativa |
| Tema reconhecível × Impressões D7 | dossie-es | 13 | 0,46 | [-0,08; 0,83] | Sugestivo |
| Tema reconhecível × Impressões D7 | em-relevo | 5 | -0,29 | [-1,00; 0,97] | Anedótico/fraco |
| Família máfia/cartel × Views D7 | dossie-es | 12 | -0,19 | [-0,63; 0,26] | Anedótico/fraco |
| Segundos até a promessa × Views D7 | dossie-es | 12 | 0,00 | [-0,64; 0,67] | Anedótico/fraco |
| Segundos até a promessa × Views D7 | em-relevo | 4 | 0,40 | [-1,00; 1,00] | Anedótico/fraco |
| Segundos até a promessa da thumb × Views D7 | dossie-es | 1 | — | — | Sem estimativa |
| Fim de semana × Views D7 | dossie-es | 12 | 0,26 | [-0,39; 0,73] | Anedótico/fraco |
| Fim de semana × Views D7 | em-relevo | 4 | 0,26 | [-1,00; 1,00] | Anedótico/fraco |
| Dias desde anterior × Impressões D7 | dossie-es | 12 | 0,56 | [-0,05; 0,91] | Sugestivo |
| Dias desde anterior × Impressões D7 | em-relevo | 3 | 0,87 | [0,87; 1,00] | Anedótico/fraco |
| Inscritos ganhos / mil D7 × Views D7 | dossie-es | 12 | 0,60 | [0,02; 0,85] | Sugestivo |
| Inscritos ganhos / mil D7 × Views D7 | em-relevo | 5 | -0,67 | [-1,00; 0,30] | Sugestivo |

Em “Todos”, só Dossier e Em Relevo têm pares maduros. O ρ agregado de 0,68 entre percentual visto e views convive com +0,50 no Dossier e −0,60 no Em Relevo. Idioma, gênero, distribuição e escala limitam a leitura conjunta. A participação de terceiros é o complemento da própria entre IDs identificados, com ρ de sinal inverso. A [grade integral](saida_analise.txt) inclui os cruzamentos com impressões, os pares ausentes e a sensibilidade sem o hit.

### Dossier

- **Exposição acompanha volume, com associação parcialmente mecânica.** O resultado de D7 resiste à remoção de Cosa Nostra (ρ = 0,81, n = 11) e aparece em D14 (ρ = 0,86, n = 8). CTR D0–D2 pouco acompanha alcance D3–D6. O percentual assistido tem ρ = 0,50 na mesma semana e 0,76 sem o hit. Já o percentual de D0–D2 tem ρ = −0,05 com impressões D3–D6. Retenção pontual e duração do vídeo oferecem sinais mais fracos.
- **O hit veio tarde e a expansão foi compartilhada.** Cosa Nostra teve 56 views e 153 impressões em D7, mais 14.271 views na segunda semana e 34.199 na terceira. Chegou a 48.526 views no Analytics (60,8% dos longos elegíveis), 49.062 no Studio mais recente e 49.620 no snapshot público de 03/12. Em 17/11, KGB já marcava 504 views, ante 186 do hit. Em 19/11, Cosa Nostra, KGB, SS e Gestapo aceleraram juntos. FBI também cresceu. CIA e Mossad tiveram pulsos menores.
- **Encaminhamentos reais em mão dupla.** Cosa Nostra → KGB 3.462, SS 1.629, Inquisición 825, Gestapo 762 e FBI 333. KGB → Cosa Nostra 2.525 e SS → Cosa Nostra 1.305. Um vídeo externo de Gestapo do Archivo en Minutos enviou 2.277 para KGB e 1.437 para SS. Entre os IDs identificados no detalhe há 14.316 views próprias e 13.845 de terceiros. Em Cosa Nostra, só 9.654 das 24.120 views do agregado de Sugeridos têm origem identificada no extrato comparado. Janelas e cobertura podem divergir. Os encaminhamentos mostram por onde o público chegou, sem estimar quantas views deixariam de ocorrer na ausência do hit.
- **Embalagem e tema.** Medellín teve 3.499 impressões, 1,1% de CTR e 63,8% assistido em D7. MI6 teve 6,6% em apenas 471 impressões. “História completa” teve ρ = −0,40 com alcance D7, com IC cruzando zero. Reconhecível/nichado é codificação editorial, sem medida externa de demanda. Máfia/cartel tem só 2 casos com D7 de views, Cosa Nostra e Medellín. Yakuza correto tem 1,30% de CTR e 28,54% assistido no Studio. O upload errado teve 0,96% e 118 views no Analytics. São vídeos e públicos diferentes.
- **Conversão em inscritos.** Cosa Nostra ganhou 122 inscritos até o corte do Analytics, 2,51 por mil views. KGB ganhou 71, 5,26 por mil, e SS 53, 5,63 por mil. O volume do hit e sua eficiência de conversão contam histórias diferentes. A correlação em D7 sofre com zeros e denominadores pequenos. SUBSCRIBER é navegação, incluindo Home e feed de inscrições. Já o recorte por status tem 557 views de inscritos e 79.339 de não inscritos. [Dimensões Analytics](https://developers.google.com/youtube/analytics/dimensions) · [Dimensões Reporting](https://developers.google.com/youtube/reporting/v1/reports/dimensions)

### Em Relevo

- **O ranking muda com a idade.** Porto Alegre abriu com 123 views, contra 20 de El Niño 2026. Na semana seguinte vieram 9 e 115. Seca de 1877 teve o maior volume de impressões D7 (1.828), CTR de 0,98% e só 28 views. El Niño 2026 teve 92,0% aos 30 s, 82,5% aos 60 s e 62,3% no meio. Porto Alegre teve 69,1%, 54,6% e 37,3%. Os sinais negativos de retenção × alcance em D7 são sensíveis a esses casos. D14 tem n = 3.
- **Sugeridos de terceiros são o caminho mais visível.** Identificaram-se 15 encaminhamentos próprios e 233 de terceiros. El Niño 2026 teve 154 views de Sugeridos no agregado, com BBC News Brasil (31), O POVO (30) e Universo CuriosaMente (19) entre as origens. Porto Alegre teve 58,3% de navegação no agregado e CTR de 5,08% nessa origem em 177 impressões no Reporting, contra 1,96% em 1.023 impressões de Sugeridos.
- **Inscritos e calendário.** El Niño 2026 teve 50 ganhos por mil em D7 com 20 views, ou um único ganho. O resultado negativo com escala é frágil. Fim de semana e cadência têm amostras de quatro e três. O canal soma 416 views Analytics nos cinco vídeos observados até 28/11.

### Come Again?

- **Uma estreia.** 80s Toys teve 3.701 impressões e CTR de 3,57% no Reporting. Foram 3.491 impressões em 29/11, 132 em 30/11 e 78 em 01/12. Sugeridos concentra 3.324 impressões a 3,88%, navegação 172 a 1,16% e Busca 205 a 0,49%. O snapshot público passa de 242 views em 01/12 a 253 em 03/12.
- **Sem D7 de Analytics.** O corte diário é 28/11, véspera da estreia, e a retenção atribuída à entidade do canal é de IDs antigos. O SRT anuncia o título aos 8,84 s, anuncia a mudança de regra aos 12,17 s e paga explicitamente “too late.” do par A aos 66,89 s. É uma observação de QA.

### Promessas, variantes e padrões adicionais

- O script usa o fim do primeiro trecho que começa a responder à promessa do título, ou o primeiro enunciado quando o título promete a história inteira. Isso difere da resolução e depende do julgamento de quem codifica. Cosa Nostra 28,05 s, Templarios 21,26 s, Medellín 33,55 s. Para Yakuza a referência literal ao letreiro termina em 406,69 s, potencialmente antecedida por sinais da fala ou arte. Para Medellín, a coleta cita 25,6 s e o SRT termina “extradición” em 33,55 s. “INTOCABLES” da thumb A é previsto para um expediente bem posterior. Para thumbs a análise de tempo tem amostra insuficiente.
- Há 90 variantes gerais e zero resultados ou partilhas registrados. Título idêntico identifica um par candidato, com ambiguidades como Núremberg, que tem dois padrões associados ao título. Só um caso em D7 tem padrão de thumb candidato identificável sem ambiguidade pelo cruzamento do título e ID. A proposta registra a intenção, com confirmação do criativo servido indisponível.
- TV é o maior dispositivo listado no Dossier (49.682 views, 62% das quatro categorias exibidas) e no Em Relevo (219, 53%). Vale conferir no QA a leitura à distância. O extrato não liga dispositivo à variante.
- Tema conhecido/nichado usa classificação manual com casos ambíguos, como MI6 e Masones. A cadência é o intervalo até o longo datado anterior. Usei fim de semana como comparação binária. O catálogo fornece dia, e os horários de criação e atualização registram operações internas.

## 3. Ações

Em ordem de impacto esperado por esforço. Os números abaixo são critérios operacionais para os testes.

## 1. Pare de decidir por CTR agregado ou pelos primeiros três dias

**Canais** · Todos. **Onde** · Revisão de métricas e publicação.

**Mecanismo e dado** · O CTR depende de onde e para quem a impressão aparece. No Dossier, o CTR de D0–D2 praticamente não acompanhou impressões de D3–D6 (ρ = 0,02, n = 12). Cosa Nostra teve só 153 impressões na primeira semana e 130.623 na terceira. [Central de Ajuda sobre CTR](https://support.google.com/youtube/answer/7628154) · [Desempenho e descoberta](https://support.google.com/youtube/answer/141805)

**Regra e sucesso** · Em D3, D7 e D14, salve por ID as impressões, CTR e views de Home/navegação, Sugeridos e Busca. Anote a hora com fuso, as mudanças de embalagem e o período de cada exportação. Preserve a embalagem até D7 nas decisões baseadas só em CTR, salvo correção factual, arquivo errado ou teste previamente iniciado. Em quatro semanas, sucesso é ter D7 por fonte para 100% dos lançamentos elegíveis e D14 para 100% dos que completaram a janela. Em Come Again, use os IDs de Pulled From Shelves a partir do piloto.

## 2. Teste primeiro a embalagem de Medellín

**Canal** · Dossier. **Onde** · Título e thumb.

**Mecanismo e dado** · O teste nativo compara versões simultâneas por participação no tempo assistido. Medellín teve 1,1% de CTR em 3.499 impressões na primeira semana, com média diária ponderada de 63,8% assistido na mesma janela. MI6 teve 6,6% em 471 impressões. Isso prioriza Medellín para um teste de conversão. [Teste de títulos e miniaturas](https://support.google.com/youtube/answer/16391400)

**Regra e sucesso** · Faça um teste de até 14 dias com 2 versões, segurando o título atual. Compare a thumb no ar com um documento de extradição como elemento dominante, desde que seja visualmente diferente da atual. Registre período, variantes e resultado. Em 2–4 semanas, adote a versão nova só se o Studio a declarar vencedora por tempo assistido. Empate ou teste inconclusivo mantém o controle. Pare de declarar um padrão campeão pelo CTR de vídeos diferentes.

## 3. Sugira um episódio de continuação onde já existe fluxo

**Canal** · Dossier. **Onde** · Fecho, tela final e pauta.

**Mecanismo e dado** · O vídeo em reprodução orienta o Próximo. Nos detalhes disponíveis, Cosa Nostra encaminhou 3.462 views para KGB e 1.629 para SS. KGB também encaminhou 2.525 para Cosa Nostra. Há circulação entre famílias e um caminho editorial que vale testar. [Como funcionam as recomendações](https://support.google.com/youtube/answer/16089387)

**Regra e sucesso** · Em 2 vídeos do catálogo com tráfego, indique 1 episódio existente com ligação factual específica. Use um destino por tela final e preserve a identidade dos expedientes. Colete cliques e impressões do elemento por 7 dias antes e 14 dias depois. Compare a taxa com a do período anterior e, se houver, com 2 vídeos similares sem alteração. Sucesso operacional em 2–4 semanas é aumentar a taxa em pelo menos 1 ponto percentual com pelo menos 100 impressões do elemento em cada período. Com menos volume, registre o teste como inconclusivo. Pare de priorizar exclusivamente máfia por causa de um único hit.

## 4. Mostre no mapa a primeira evidência da resposta até 30 s

**Canal** · Em Relevo. **Onde** · Roteiro e QA da temporada El Niño.

**Mecanismo e dado** · O YouTube usa escolha e tempo assistido para avaliar engajamento. No recorte de retenção disponível, Porto Alegre ficou em 69,1% aos 30 s e 54,6% aos 60 s. A fala aponta a água que desceu da serra aos 41,1 s e anuncia o mapa aos 45,7 s. El Niño 2026 ficou em 92,0% e 82,5%, respectivamente, apesar de levar mais tempo até a comparação histórica. A diferença motiva um teste de primeira evidência, com o assunto e a origem como possíveis explicações alternativas. [Descoberta e engajamento](https://support.google.com/youtube/answer/11914225)

**Regra e sucesso** · Em 2 episódios da temporada, mostre até 30 s um mapa 3D com lugar, medida e seta ou mancha que sustente a pergunta do título. O QA registra o timecode do mapa e da fala. Em 2–4 semanas, compare R30 e R60 em D7 com 2 episódios comparáveis, com pelo menos 100 views por vídeo e mistura de tráfego semelhante. Sucesso exploratório é ganhar ≥ 5 pontos em R60 na mediana e preservar R30. Aguarde volume antes de alterar a bíblia.

## 5. Dê a Come Again uma linha de base da série atual

**Canal** · Come Again. **Onde** · Pauta e revisão de métricas.

**Mecanismo e dado** · Vídeos novos podem ser recomendados e o sistema dispõe de sinais de conteúdo e histórico. 80s Toys já teve 3.701 impressões, 3,57% de CTR e 253 views no snapshot de 03/12. Sugeridos respondem por 3.324 impressões no recorte de origem. O piloto ainda não tem curva no pacote. [Descoberta](https://support.google.com/youtube/answer/141805) · [Singh et al.](https://arxiv.org/abs/2306.08121)

**Regra e sucesso** · Após as próximas 2 publicações da série, colete para os 3 vídeos D7 e D14 por origem, R30, R60, percentual assistido e ganhos brutos de inscritos por mil views. Registre separadamente as 5 principais referências de Sugeridos quando disponíveis. Em até 4 semanas após o primeiro novo upload, sucesso é obter essa linha de base para os vídeos maduros e identificar, nos dois novos, se o maior gargalo observável está na exposição, no clique ou na abertura. Mantenha o eixo de mudança de regra ou recall durante a coleta. Pare de usar os números dos vídeos de guerra para decidir sobre a série de produtos.

## 4. Auditoria, limitações e autocrítica

- **Três contadores, três cortes.** A coleta auxiliar bate com os totais de views Analytics dos IDs cruzados. Seu percentual calculado usa minutos divididos por views e duração. Para Cosa Nostra, isso dá 40,2%, diante de 58,8% na média diária ponderada e 59,58% no Studio mais recente. Em 23/11 a linha tem 11.951 views, 7.358 engaged views, 75.555 minutos e média de 530 s. Nem views nem engaged views reconciliam automaticamente os campos. Usei o percentual publicado como métrica indicativa e preservei os cortes.
- **Studio manual.** Coincidências exatas confirmam exportação e fim da janela do Dossier em 09/11 e 08/11 (31cea5d5 e b9ab098e), 14/11 e 13/11 (1fc48f12), 20/11 e 19/11 (1a4909bd), 27/11 e 26/11 (411e636e) e 28/11 e 27/11 (4a6d7491). O 81bca5c7 é o retrato de maior volume do Dossier, com data provável 30/11 da coleta auxiliar. O 79a7e772 é Em Relevo, 14/11 com fim em 13/11. O 7b27961e é Midway da série de guerra, provavelmente 14/11 pela coleta. Os quatro CSVs de tabela da História em Minutos estão fora do escopo. O 13390f02 tem fim provável em 08/11 pelo contexto do gráfico. 1ffd8db6 e 4dcfab4d duplicam o recorte de 852 views, e d5b372a6 registra 1.345. Faltam datas exatas para estes últimos. Os gráficos diários trazem datas sem CTR.
- **Lacunas.** Público, distribuição e desempenho se influenciam mutuamente. Faltam impressões por posição, logs de mudanças de embalagem, resultados A/B, feedback negativo e pesquisa em nível de impressão, horários públicos e histórico por espectador. Não se estimam pesos de ranking, efeito causal do hit ou sessões adicionais. Timecode da fala e conceito da variante são auditáveis nos arquivos. O momento do pagamento visual no corte final exigiria a mídia.
- **Revisão ação por ação.** A 1 tem mecanismo de mistura de audiência e casos de alcance tardio, com sucesso medido na cobertura da coleta. A 2 tem um caso de conversão baixa com alcance e teste simultâneo. A 3 testa uma conexão já observada e mede cliques próprios da intervenção. A 4 é piloto de abertura com o contraexemplo de El Niño explícito e resultado em retenção. A 5 parte de alcance que chegou antes da cobertura do Analytics e mede formação de uma linha de base.
- **O que cortei.** Meta universal de CTR, dia ou horário fixo por suposto benefício de ranking, aumentar a frequência, encurtar todos os vídeos, impor regra de 30 s aos três canais, substituir toda a pauta por máfia e eleger thumb por padrão proposto. Também cortei redesenhar por causa da TV. O dado de dispositivo não diz que uma mudança de arte funcionaria.

## Referências primárias

- Covington et al. (RecSys 2016). [Deep Neural Networks for YouTube Recommendations](https://doi.org/10.1145/2959100.2959190)
- Zhao et al. (RecSys 2019). [Recommending What Video to Watch Next](https://doi.org/10.1145/3298689.3346997)
- Chen et al. (WSDM 2019). [Top-K Off-Policy Correction for a REINFORCE Recommender System](https://arxiv.org/abs/1812.02353)
- Ie et al. (IJCAI 2019 e versão longa). [SlateQ](https://arxiv.org/abs/1905.12767)
- Wang et al. (KDD 2022). [Surrogate for Long-Term User Experience in Recommender Systems](https://research.google/pubs/surrogate-for-long-term-user-experience-in-recommender-systems/)
- Singh et al. [Better Generalization with Semantic IDs](https://arxiv.org/abs/2306.08121)
- Hosseinmardi et al. (PNAS 2024). [Experimento com bots contrafactuais](https://www.pnas.org/doi/10.1073/pnas.2313377121)
- YouTube. [Blog](https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/) · [Como funcionam recomendações](https://support.google.com/youtube/answer/16089387) · [FAQ de desempenho](https://support.google.com/youtube/answer/141805) · [CTR](https://support.google.com/youtube/answer/7628154) · [A/B nativo](https://support.google.com/youtube/answer/16391400)

**Reprodução** · A partir da pasta do PROMPT.md, redirecione a saída de python3 saida/analise.py para saida/saida_analise.txt. O script usa a biblioteca padrão.
