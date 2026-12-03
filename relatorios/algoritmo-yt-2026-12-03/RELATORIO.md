# Algoritmo do YouTube × nossos canais · análise · 03/12/2026

Base: `COLETA.md`, `papers/resumos.md`, `dados/videos.csv` + **Reporting API diária** (`youtube.alcance_diario`: impressões e CTR por origem, até 01/12, que a coleta não tinha cruzado) e `analytics_trafego_detalhe` (de qual vídeo vem o sugerido). Script: `dados/analise.py` → `dados/analise_saida.txt`, `dados/por_video.csv`. Ações: `ACOES.md`. Crivo: `CRIVO.md`.

## Resumo (5 linhas)
1. No Dossier, o que mais acompanha views é **segurar os primeiros 30–60 s** (ρ = 0,83, n = 16), não o CTR (ρ = 0,37, IC cruza zero).
2. Os 6 vídeos com > 1 mil views têm **todos** retenção aos 30 s ≥ 0,86 **e** CTR ≥ 3,0%; quem falha em um dos dois não rodou. Parece condição necessária, não suficiente: Masones e MI6 passaram nas duas e não rodaram (018 Mafia siciliana, 1 mil views, ainda sem retenção).
3. O motor é o **sugerido**: 41–94% do sugerido dos nossos vídeos com > 1 mil views vem de **outros vídeos nossos** (e do Archivo en Minutos). Os vizinhos de tema da Cosa Nostra subiram junto com ela.
4. CTR ruim corta a distribuição rápido: a Yakuza ficou ~1,3% por 4 dias e as impressões caíram de 3.125/dia para 9/dia. Já a Cosa Nostra teve **153 impressões na 1ª semana** e explodiu do 8º ao 15º dia: não se julga vídeo por views de 48 h.
5. Correção de leitura: na API, `SUBSCRIBER` = **home + feed de inscrições** (browse), não "inscritos". A Cosa Nostra veio sobretudo da **home** (107 mil de 177 mil impressões).

## Modelo mental (o que a literatura sustenta)
Legenda: **[F]** fato publicado (paper/Google) · **[I]** inferência nossa · **[Folclore]** dito de criador sem fonte primária.

- **O que o sistema otimiza.** [F] Desde 2016, ranking por *tempo assistido esperado por impressão*, não por clique: CTR puro "promove clickbait" (Covington 2016, p.5/p.7). [F] Depois virou multiobjetivo: engajamento (clique, tempo) **e** satisfação (like, dispensa, nota de pesquisa), com pesos manuais (Zhao 2019). [F] Recompensa de longo prazo: sessões de horas e retorno à plataforma (Chen 2019; Wang 2022). [F] Google: "valued watch time" = pesquisas 4–5 estrelas (Goodrow 2021).
- **Vídeo novo e canal pequeno.** [F] Existe pilha dedicada a conteúdo novo, com "slot" próprio e Thompson Sampling: empresta impressões e mede resposta ("bom clique" = clique + ≥ 10 s) (Wang/Goodrow 2023; plataforma não nomeada). [F] Conteúdo do vídeo vira ID semântico, o que ajuda vídeo sem histórico (Singh 2024). [I] Na prática: as primeiras centenas/milhares de impressões são um teste; resposta ruim (CTR baixo ou saída nos 1os segundos) encerra o teste. Nossa Yakuza mostra isso.
- **CTR × tempo × satisfação.** [F] CTR alto com duração baixa = menos recomendado (Central de Ajuda, CTR FAQ). [F] O "Testar e comparar" do Studio escolhe a vencedora por **participação no tempo assistido**, não por CTR. [I] CTR é portão de entrada; retenção é o que mantém a distribuição.
- **Posição, exploração, negativo, sessão.** [F] Viés de posição é modelado e subtraído (Zhao 2019): CTR de home é menor por natureza (CTR FAQ). [F] Exploração custa e é pequena (+0,07% ViewTime em 5% dos usuários; Chen 2019). [F] Dislike/dispensa reduzem recomendações do mesmo **criador** (−9,6%; Wang 2023, plataforma não nomeada). [F] Sugerido ("a seguir") depende do vídeo atual; home, do histórico (Central de Ajuda; Hosseinmardi 2024). [F] Itens do mesmo slate competem pela escolha (SlateQ 2019).
- **Folclore (sem fonte primária encontrada):** "as primeiras 48 h decidem tudo", "postar no horário X", "pedir like/comentário aumenta alcance", "Shorts puxam longos", "cadência diária é recompensada". Nenhum paper ou texto oficial lido sustenta esses números.

## Correlações (Spearman, IC 95% por bootstrap 2000×)
Força: **forte** = IC não cruza 0, |ρ| ≥ 0,6, n ≥ 10 · **sugestivo** = IC não cruza 0 · **anedótico** = resto ou casos isolados. Views em log. Nada aqui é causal.

| Cruzamento | Escopo | n | ρ [IC95] | Força |
|---|---|---|---|---|
| retenção 30 s × views | Dossier | 16 | +0,83 [+0,47; +0,96] | **forte** |
| retenção 60 s × views | Dossier | 16 | +0,74 [+0,33; +0,93] | **forte** |
| % assistido × views | Dossier | 16 | +0,67 [+0,15; +0,94] | **forte** |
| % sugerido × views | Dossier | 16 | +0,77 [+0,39; +0,94] | **forte** |
| views/dia de vizinhos × views/dia da Cosa Nostra ("onda") | Dossier, 6 vídeos de 10 | 11–19 dias cada | +0,62 a +0,94 | **sugestivo** (tendência comum do canal confunde) |
| CTR 7 dias × views | Dossier | 17 | +0,52 [+0,06; +0,87] | sugestivo |
| CTR total × views | Dossier | 18 | +0,37 [−0,15; +0,71] | anedótico |
| CTR total × views | 4 canais | 29 | +0,55 [+0,27; +0,74] | sugestivo (mistura canais) |
| CTR × retenção 30 s | Dossier | 16 | +0,42 [−0,18; +0,81] | anedótico |
| impressões × views | Dossier | 18 | +0,57 [+0,04; +0,90] | sugestivo (quase tautológico) |
| % browse (home) × views | Dossier | 16 | −0,43 [−0,84; +0,17] | anedótico |
| % busca × views | 4 canais | 25 | −0,69 [−0,90; −0,32] | forte, mas é efeito de canal pequeno (só busca) |
| inscritos/mil × views | Dossier | 16 | +0,15 [−0,48; +0,73] | sem sinal |
| WPM × retenção 60 s | 4 canais | 19 | −0,61 [−0,86; −0,21] | **confundido**: o canal en é mais rápido e mais fraco; no Dossier n = 10, sem sinal |
| tema conhecido × CTR | Dossier | 17 | 15 "sim", 2 "parcial" | **não testável** (quase sem variação) |
| padrão de thumb/título × CTR | todos | 7 casados | — | **não testável** (0 vencedoras marcadas) |
| segundo da promessa × queda 30 s | todos | 5 com texto | — | **não testável**; retenção 30 s fica como proxy |
| cadência / horário | Dossier | ~1/dia | — | **não testável** (sem variação) |

**Casos extremos que contam a história**
| Vídeo | CTR | ret. 30 s | Impressões | Views | Leitura |
|---|---|---|---|---|---|
| Cosa Nostra | 3,9% | 0,89 | 153 na 1ª semana → 177 mil | 48,5 mil | explodiu do 8º ao 15º dia, 60% das impressões na home |
| KGB / Orden Negra / Gestapo | 3,1–4,0% | 0,87–0,89 | 10–35 mil | 3–13,5 mil | 30–42% do sugerido vem só da Cosa Nostra; 46–70% de vídeos nossos |
| Medellín | **1,3%** | 0,88 | 3,7 mil | 302 | retenção boa não salvou CTR ruim |
| Masones / MI6 | **6,2–6,4%** | 0,86–0,87 | 0,5–2,9 mil | 192–509 | passaram nos dois portões e não rodaram (sorte/tema/slot) |
| Yakuza | **1,3%** | 0,72 | 3.125/dia → **9/dia** em 4 dias | 182 | teste de vídeo novo encerrado |
| "Vídeo errado" (25/11) | 1,0% | **0,55** | 4 mil | 118 | ficou público 5 dias; no dia 25 as views do canal sem o hit caíram 3.790 → 1.324 (coincide com o fim da onda: **anedótico**) |

**Fora do Dossier:** Em Relevo (5), Clearance/Come Again (6) têm n e views pequenos demais para correlação por canal. Come Again 001: CTR 3,6% em 3,7 mil impressões (melhor CTR fora do Dossier), retenção ainda sem dado.

## Ações (detalhe e critério em `ACOES.md`)
| # | Ação | Canais |
|---|---|---|
| 1 | Portão de 72 h por **CTR + retenção 30 s** (não por views) → troca de embalagem | todos |
| 2 | Abrir o "Testar e comparar" com as 3 variantes em todo vídeo novo e gravar a vencedora | todos |
| 3 | Hook: promessa do título paga/mostrada ≤ 15 s; QA mede os primeiros 30 s | todos |
| 4 | Pauta em **agrupamentos de tema** dos hits + tela final/playlist para o vizinho | Dossier (depois os outros) |
| 5 | Checagem do arquivo antes de publicar; erro = privado na hora | todos |
| 6 | **Parar** de julgar/apagar/re-subir vídeo por views de 48 h | todos |
| 7 | Rótulo certo das origens (SUBSCRIBER = home) e CTR diário automático do `alcance_diario` | fábrica |
| 8 | **Parar** de mexer em WPM, duração, horário e Shorts "pelo algoritmo" sem teste | todos |

## Referências
1. Covington et al., RecSys 2016 · https://doi.org/10.1145/2959100.2959190
2. Zhao et al., RecSys 2019 · https://doi.org/10.1145/3298689.3346997
3. Chen et al., WSDM 2019 · https://arxiv.org/abs/1812.02353
4. Ie et al., SlateQ, IJCAI 2019 · https://arxiv.org/abs/1905.12767
5. Wang et al., KDD 2022 (resumo) · https://doi.org/10.1145/3534678.3539073
6. Singh et al., Semantic IDs, RecSys 2024 · https://arxiv.org/abs/2306.08121
7. Wang, Goodrow et al., Fresh Content, KDD 2023 · https://arxiv.org/abs/2306.01720
8. Wang et al., Negative Feedback, RecSys 2023 · https://arxiv.org/abs/2308.12256
9. Haroon et al., PNAS 2023 · https://doi.org/10.1073/pnas.2213020120
10. Hosseinmardi et al., PNAS 2024 · https://doi.org/10.1073/pnas.2313377121
11. Goodrow, blog YouTube 2021 · https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/
12. Como funcionam as recomendações · https://support.google.com/youtube/answer/16089387
13. Impressões e CTR (FAQ) · https://support.google.com/youtube/answer/7628154
14. Testar e comparar · https://support.google.com/youtube/answer/16391400
15. YouTube Analytics API, dimensões de origem de tráfego (SUBSCRIBER = "feeds on the YouTube homepage or … subscription features") · https://developers.google.com/youtube/analytics/dimensions
