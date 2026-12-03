# Resumos dos papers (fontes primárias lidas)

Convenção: "p.N" = página do PDF lido (numeração do próprio arquivo, 1 = primeira). Textos extraídos com pypdf em 03/12/2026. Itens marcados **[resumo]** foram lidos só em resumo/página web (não no PDF completo). Nada aqui é conclusão sobre os nossos canais.

## 1. Covington, Adams, Sargin. *Deep Neural Networks for YouTube Recommendations*. RecSys 2016. DOI 10.1145/2959100.2959190
PDF lido: `~/workspace/relatorios/checagem-HWZVL97Imjg/paper/covington2016.pdf` (checagem anterior).
- **Sinais:** histórico de vídeos assistidos, buscas, demografia, device, "example age" (idade do vídeo no treino, p.3). Feedback explícito (👍/👎, pesquisas) existe, mas o modelo usa o implícito (watch completo = positivo), p.2.
- **Objetivo:** ranking por tempo de exibição esperado por impressão, via *weighted logistic regression* (cliques positivos pesados pelo tempo assistido; p.7).
- **Cold start:** feature "example age" para o modelo não favorecer só o velho; texto diz que recomendar conteúdo recente ("fresh") é "extremamente importante" e que usuários preferem-no, p.3.
- **Viés de posição:** não é tratado aqui (é no Zhao 2019).
- **Pune:** ranking por CTR "promove vídeos enganosos que o usuário não completa (clickbait)", enquanto watch time captura melhor o engajamento, p.5.
- **Para o criador:** o objetivo é tempo assistido por impressão, não clique; só vale lembrar que é um paper de 2016 (candidate generation + ranking), e o sistema mudou.

## 2. Zhao et al. *Recommending What Video to Watch Next: A Multitask Ranking System*. RecSys 2019. DOI 10.1145/3298689.3346997 (pp. 43–51)
PDF lido: cópia espelhada por terceiro (daiwk.github.io/assets/youtube-multitask.pdf; título/autores conferem; DOI e metadados via Crossref). Não incluído em `papers/`.
- **Sinais:** features do vídeo candidato, do vídeo-consulta e do contexto; comportamentos previstos: *engajamento* (cliques, tempo assistido) e *satisfação* (likes, dismissals/dispensas, rating de pesquisa), p.4–5.
- **Objetivo:** multitarefa (MMoE). Cada previsão vira uma nota; combinação por **multiplicação ponderada com pesos ajustados à mão** para equilibrar engajamento e satisfação (p.5).
- **Cold start:** não é o foco (aparece só como limitação de viés de seleção).
- **Viés de posição:** *shallow tower* aprende o viés (posição, device) e o subtrai; no ao vivo +0,24% no engajamento (Tabela 2, p.7); viés aprendido menor em posições mais baixas (§5.3.4).
- **Pune:** "um usuário pode clicar e não gostar" (§2.2, p.3), por isso objetivos de satisfação (dislike/dispensa/rating) entram no score.
- **Ao vivo:** MMoE de 8 especialistas: engajamento +0,45%, satisfação +3,07% vs. shared-bottom 3,7M (Tabela 1; métrica de satisfação = respostas de pesquisa com nota, p.6).
- **Para o criador:** satisfação medida por pesquisa/like/dispensa pesa junto com tempo assistido; sem pesos publicados.

## 3. Chen et al. *Top-K Off-Policy Correction for a REINFORCE Recommender System*. WSDM 2019. DOI 10.1145/3289600.3290999 · arXiv 1812.02353
PDF em `papers/chen2019-topk-reinforce.pdf` (1 MB, aberto no arXiv).
- **Sinais:** sequência de interações do usuário (RNN de estado); recompensa imediata reflete "diferentes atividades"; vídeo recomendado e não clicado = recompensa zero (§6.2, p.7). Retorno de longo prazo agregado num horizonte de 4–10 h.
- **Objetivo:** satisfação de longo prazo (REINFORCE) com correção off-policy (política de comportamento β) e correção para slates de K itens.
- **Cold start/exploração:** o treino só vê o que a política anterior mostrou; usam exploração Boltzmann para obter dados de ações raras. Teste ao vivo: 5% dos usuários com política estocástica deu **+0,07% de ViewTime** (§6.2.1, p.7), "não grande". Modelo com correção top-K virou produção (p.8).
- **Viés de posição:** não é tema; o viés tratado é o de seleção dos logs (política anterior).
- **Pune:** nada específico a clickbait.
- **Para o criador:** conteúdo pouco mostrado tem pouca evidência de recompensa; o sistema cita explicitamente que explorar custa experiência de usuário (evitam ε-greedy bruto, p.6).

## 4. Ie et al. *SlateQ: A Tractable Decomposition for RL with Recommendation Sets*. IJCAI 2019. DOI 10.24963/ijcai.2019/360 · versão longa arXiv 1905.12767
PDF em `papers/ie2019-slateq.pdf` (0,6 MB; é a versão longa de 38 págs., "Reinforcement Learning for Slate-based Recommender Systems: A Tractable Decomposition and Practical Methodology").
- **Sinais:** estado latente do usuário, modelo de escolha do usuário dentro do slate (qual item ele escolhe), valor Q por item.
- **Objetivo:** valor de longo prazo (LTV) = engajamento de longo prazo; decompõe o valor do slate em valores por item para o TD-learning ser tratável.
- **Cold start / posição:** a decomposição "permite exploração e generalização no nível do item" (p.1); modelo de escolha trata competição entre itens do slate.
- **Pune:** não trata clickbait.
- **Ao vivo:** experimento no YouTube com ganhos de engajamento vs. recomendação míope (resumo p.1; números não extraídos).
- **Para o criador:** itens competem entre si no slate (a thumb disputa a escolha com as vizinhas).

## 5. Wang et al. *Surrogate for Long-Term User Experience in Recommender Systems*. KDD 2022. DOI 10.1145/3534678.3539073 (pp. 4100–4109) **[resumo]**
Autores confirmados (Crossref/Google Research): Yuyan Wang, Mohit Sharma, Can Xu, Sriraj Badam, Qian Sun, Lee Richardson, Lisa Chung, Ed H. Chi, Minmin Chen. Sem arXiv; PDF do autor (yuyan-wang-princeton.github.io) veio truncado, então só a página/resumo foi lida.
- **Sinais/objetivo:** retorno à plataforma (frequência de visitas) como experiência de longo prazo; acham comportamentos imediatos que predizem aumento de visitas ~5 meses depois e os usam como *surrogates* de recompensa em um recomendador RL; experimento ao vivo melhorou a experiência de longo prazo.
- Cold start, viés de posição e punição a clickbait: **não verificado** (não li o corpo).
- **Para o criador:** sinais de satisfação de curto prazo que predizem retorno, e não só tempo assistido, entram na recompensa.

## 6. Singh et al. *Better Generalization with Semantic IDs: A Case Study in Ranking for Recommendations*. arXiv 2306.08121 (2023); RecSys 2024, DOI 10.1145/3640457.3688190
PDF lido (8 MB, não incluído).
- **Sinais:** o ID do vídeo é substituído por *Semantic ID* derivado do conteúdo (embedding → quantização RQ-VAE), p.2/p.5.
- **Objetivo:** CTR em ranking (referência: 0,1% de AUC de CTR é "significativo", p.5).
- **Cold start:** o paper mostra que Semantic IDs melhoram a generalização em **vídeos novos e de cauda longa** sem perder qualidade geral (resumo/p.1); vídeos novos recebem o Semantic ID pelo RQ-VAE congelado ao entrarem no corpus (§A.1).
- **Posição/punição:** não tratados.
- **Para o criador:** o conteúdo do vídeo (não só o histórico de cliques) alimenta o ranking de vídeos sem histórico. Detalhe do que compõe o embedding de conteúdo: **não verificado**.

## 7. Wang, Lu, Zhang… Goodrow, Chen. *Fresh Content Needs More Attention: Multi-funnel Fresh Content Recommendation*. KDD 2023. DOI 10.1145/3580305.3599826 · arXiv 2306.01720
PDF lido (10 págs.). Coautor Cristos Goodrow (YouTube); o texto cita YouTube só como exemplo de volume (>500 h/min), e chama a plataforma de "large commercial platform" (**não nomeada**).
- **Cold start (foco):** pilha dedicada a conteúdo novo/cauda: nomeação multi-funil (two-tower para cobertura + modelo sequencial quase em tempo real para relevância); candidatos novos pontuados com incerteza (Thompson Sampling sobre prior global estimado de itens novos com ≥ 100 impressões) e "slot dedicado" (p.3).
- **Resultado:** mais conteúdos recebem X interações positivas em 7 dias (X de 100 a 10K; Tabela 1, p.7), com cap de interações positivas ótimo em ~200 (Tabela 2, p.8).
- **Sinais/objetivo:** CTR "bom" (clique + ≥ 10 s) como métrica de curto prazo (p.8); relevância vs. cobertura.
- **Posição / clickbait:** não tratados.
- **Para o criador:** existe um caminho separado que "empresta" impressões a vídeos novos; quanto sobra de resultado depende da resposta nas primeiras impressões (a medida citada é CTR com ≥ 10 s).

## 8. Wang et al. (Google, incl. Beutel). *Learning from Negative User Feedback and Measuring Responsiveness for Sequential Recommenders*. RecSys 2023. DOI 10.1145/3604915.3610244 · arXiv 2308.12256
PDF lido (5 págs.). Plataforma "industrial recommender… billions of users", **não nomeada** (cita relatório da Mozilla sobre YouTube como motivação).
- **Sinais:** dislike explícito, dispensa (dismiss) e feedback implícito negativo entram no objetivo ("not-to-recommend" loss) do estágio de retrieval.
- **Ao vivo (p.3):** modelar dislikes reduz taxa de dislike em 2,44% na home; dislike no mesmo criador cai 9,6%; menos usuários dispensando (−2,05%) e quase nenhuma perda de viewers (−0,14%).
- **Para o criador:** negativo explícito reduz recomendações do mesmo criador.

## 9. Haroon et al. *Auditing YouTube's recommendation system for ideologically congenial, extreme, and problematic recommendations*. PNAS 120(50), 05/12/2023. DOI 10.1073/pnas.2213020120 **[resumo]**
Confirmado via Crossref + busca (sock puppets treinados com vídeos de uma ideologia; recomendações personalizadas).
- Achados (resumo da página): congenialidade partidária; recomendações "problemáticas" raras (máx. 2,5%) mas vistas por ~1/3 dos usuários. É auditoria **externa** de conteúdo político: não informa objetivo, sinais nem cold start. Relevância para nós: baixa (só mostra que o feed é personalizado pelo histórico).

## 10. Hosseinmardi et al. *Causally estimating the effect of YouTube's recommender system using counterfactual bots*. PNAS 121(8), 13/02/2024, e2313377121. DOI 10.1073/pnas.2313377121 · arXiv 2308.10398 **[resumo]**
- Bots contrafactuais (um replica o histórico real, outro só segue recomendações): seguir só o recomendador leva a consumo **menos** partidário; a lateral ("up next") "esquece" preferência em ~30 vídeos, a home muda mais devagar; conclusão dos autores: desde 2019 o consumo reflete preferência individual. Auditoria externa de conteúdo político; não informa objetivo/cold start. Relevância: baixa; só mostra que a barra lateral reage rápido ao vídeo atual (contexto, não histórico).

## 11. Outros trabalhos 2022–2026 achados, **não lidos a fundo** (sem afirmação sobre o YouTube)
- Tang et al., *Improving Training Stability for Multitask Ranking Models in Recommender Systems*, KDD 2023, arXiv 2302.09178 (PDF baixado, 12 págs.; Google; não extraído).
- Yu et al., *USM: Unbiased Survey Modeling for Limiting Negative User Experiences*, arXiv 2412.10674 (2024; **não parece ser YouTube**; afiliação não verificada).
- De Toni et al., *You Don't Bring Me Flowers…*, arXiv 2507.16829 (2025; **não é Google/YouTube**).
- **Não achei** paper do YouTube/Google que descreva como "valued watch time" ou "Not interested" entram na fórmula de ranking. O que existe é descrição oficial (seção abaixo) e o paper do Zhao (nota de satisfação por pesquisa).

# Fontes oficiais (páginas lidas em 03/12/2026, parafraseadas)
| Fonte | O que diz |
|---|---|
| [Goodrow, "On YouTube's recommendation system", blog.youtube, 15/09/2021](https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/) | Sinais: cliques, tempo assistido (desde 2012; a mudança derrubou views em 20% inicialmente), pesquisas de 1–5 estrelas ("valued watch time" = só 4–5), modelo que prevê resposta de pesquisa para quem não responde, likes/shares/dislikes com peso por usuário; sensacionalismo demovido desde 2015; conteúdo "borderline" demovido. **Não** descreve cold start nem "not interested". |
| [Central de Ajuda "How YouTube recommendations work"](https://support.google.com/youtube/answer/16089387?hl=en) | Sinais: histórico de visualização e busca, inscrições, likes, dislikes, "Não tenho interesse", "Não recomendar canal", pesquisas de satisfação ("não só tempo assistido"). Home = mais histórico; Up Next = vídeo atual. Não explica vídeos novos nem título/thumb. |
| [Central de Ajuda "Impressions and click-through rate FAQ"](https://support.google.com/youtube/answer/7628154?hl=en) | CTR = impressões registradas que viraram visualização; metade dos canais/vídeos fica entre 2% e 10%; vídeos < 1 semana ou < 100 views podem sair da faixa; home tem CTR menor; thumb/título "clickbait" pode dar CTR alto e duração baixa, "menos provável de ser recomendado". |
| [Central de Ajuda "A/B test titles & thumbnails"](https://support.google.com/youtube/answer/16391400?hl=en) | Até 3 variantes; vencedor decidido por **watch time share**, não CTR ("para definir expectativa precisa"); resultados Winner / Performed Same / Inconclusive; só desktop; duração típica ≤ 2 semanas; divisão das impressões não é descrita. |
| Creator Insider / Todd Beaupré | **Não achei** fonte primária (vídeo/transcrição) nas buscas; só resumos de terceiros. Fica como lacuna. |
