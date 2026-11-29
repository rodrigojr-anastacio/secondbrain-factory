# Instagram + newsletter tech/IA: COLETA bruta (29/11/2026)

Fase 1 (Sonnet, só API, sem login). Níveis: **oficial** (página/feed do próprio dono), **imprensa**, **relato** (blog/marketplace), **estimado**. Dados brutos em `dados/`.
**Resultado quantitativo:** 25 perfis gringos com seguidores (meta ≥15 ok), **só 8 BR** (meta ≥15 **não cumprida**), 12 newsletters, 33 fontes testadas, 4 casos de latência, faixas de preço.

## 1. Perfis gringos (seguidores = og:description da página pública via WARP em 29/11/2026, nível oficial, arredondado)
| @ | Seg. | Tipo (da bio/lista Apify, abr/2026) |
|---|---|---|
| openai | 7M | lab, oficial |
| mkbhd | 5M | rosto, review tech |
| cleoabram | 3M | rosto, vídeo-jornalismo tech otimista |
| mavgpt | 2M | rosto, prompts/ChatGPT diários |
| yourchatgptguide | 2M | prompts/dicas IA (bio: "follow to be updated with AI trends") |
| techcrunch | 2M | imprensa |
| sabrina_ramonov | 1M | rosto, ensina IA grátis |
| handlytech | 994K | rosto, "AI in 30 seconds", tutoriais/reviews |
| networkchuck | 805K | YouTuber, cyber+IA |
| tiffintech | 817K | rosto, IA/robótica/código |
| nick_saraev | 758K | rosto, automação/negócio IA |
| harpercarrollai | 709K | rosto, educação IA |
| therundownai | 678K | conta da newsletter (funil → Rundown) |
| rowancheung | 532K | fundador da Rundown, "2M+ subscribers" na bio |
| kallaway | 478K | rosto, tech/IA p/ donos de negócio |
| aitrendz.xyz | 407K | dicas IA |
| godofprompt | 390K | prompts, funil de produto |
| tech.unicorn | 385K | rosto, ex-Google, memes+IA |
| alberta.tech | 332K | humor tech |
| drcintas / itechfever | 167K cada | professor / YouTuber |
| gregisenberg | 159K | podcast ideias de startup |
| mattfarmerai | 92K | ferramentas novas IA |
| mr.eflow (Matt Wolfe) | 56K | YouTuber IA (pequeno no IG vs YouTube) |
| bensbites | 3,6K | perfil pessoal do Ben; a newsletter quase não usa IG |

Não achei página própria/ativa no IG de: TLDR (@tldrnewsletter 43 seg., 1 post), Superhuman, The Neuron, AI Breakfast (79), The AI Advantage (22). **Newsletters grandes de IA praticamente não têm IG**: crescem por X/e-mail/referral. Insight: no IG quem tem escala é **criador com rosto + prompts/tutorial**; "news" faceless é minoria (Apify: contas de notícia "são menos e com menor engajamento").
- **Apify (16/04/2026, relato):** 125 criadores de IA no IG, 35M seguidores, média 278K; tópicos dominantes = agentes/automação/no-code, depois produtividade/criativo; EUA e Índia dominam; "Reels drive views, posts drive likes"; contas <50K com engajamento 13–18%. Lista completa nomeada em `dados/apify.html.txt`.
- Outra conta citada: Theartificialintelligence (>1M, notícias IA, CreatorDB set/2026, relato; **não verificada**).
- **Sem dado (lacuna):** frequência de postagem, mix carrossel/reel por perfil, 3 posts destaque com métrica, funil (link da bio) — exigem login/posts renderizados; a página pública só dá seguidores/posts.
- Benchmarks de formato (relato, genéricos, não de IA): carrossel ~+12% engajamento vs reels (Buffer, 52M posts) e lidera saves; reels lideram alcance/shares (Socialinsider, 21M posts) — Fontes: buffer.com/resources/instagram-reach-engagement-analysis, socialinsider.io.

## 2. Perfis BR (mesmo método, 29/11/2026)
| @ | Seg. | Tipo |
|---|---|---|
| nathaliaarcuri | 4M | finanças (não IA; referência de escala) |
| tecmundo | 1M | portal tech |
| olhardigital | 593K | portal tech |
| canaltech | 577K | portal tech |
| filipedeschamps | 328K | rosto, tech/programação, newsletter própria |
| tecnoblog | 147K | portal tech |
| lucasmontano | 89K | rosto, carreira dev |
| diolinux | 31K | Linux/tech |
**Lacuna grave:** não consegui nomear **criadores BR de IA** (nem de notícia de IA). Busca web só devolveu rankings Heepsy (bloqueados por Cloudflare; snippets: Matheus Souza 37,9K, Junior Docio 38,9K [abr/2025], Elder Ferreira 19,1K, Clarissa Antunes 21,7K, Eduardo Barros, Ton Araujo; @ não confirmados) e matérias sobre avatares de IA. ~100 palpites de @ falharam; **o Instagram passou a bloquear (sem dado) após ~120 requisições** pelo WARP. Sinal por si só útil: o nicho "IA em PT" no IG parece **pulverizado (dezenas de milhares de seguidores, sem líder visível)** — hipótese, a confirmar na fase 2 com login. Perfil acadêmico citado: @explorandoai_ (TCC Uespi 2025).

## 3. Newsletters (autodeclarado = relato/oficial; sem auditoria)
| Newsletter | Assinantes | Freq. | Plataforma | Receita/preço | Crescimento |
|---|---|---|---|---|---|
| The Rundown AI | 2,1M (dupple) / "3,5M leitores ativos" (própria página) / 1,7M (out/2026 outra fonte) | diária | beehiiv | >US$3M em 2024, proj. US$7M 2025 (relato); Rundown University US$99/mês, >5K membros | X (virality) + newsletter 300K em 4 meses; paid acquisition; Supertools |
| TLDR AI | 1–1,15M (TLDR total >7M em 16 verticais, 22 funcionários) | diária | custom | até US$18K por placement (relato) | orgânico/referral |
| Superhuman AI | 1M+ | diária | beehiiv | sem preço público | — |
| Ben's Bites | 150–160K, open 34–37% | diária | Substack | sem preço público | — |
| The Neuron, AlphaSignal | n/d | — | beehiiv | n/d | — |
| **BR: AI Drop** (grupo DROPS, Luiz Zaka) | grupo >160K (TechDrop >100K); "AI Drop >1M" **não confirmado** | ter/qui | Substack | publicidade + curadoria | post viral 2M impressões gerou o produto de IA |
| BR: Rolou na IA | início (1ªs edições out/2026) | diária, feita por bots | — | checkout de patrocínio Pix/cartão | — |
| BR: IAí? (O Globo) | n/d | semanal | — | — | veículo |
| BR: AI Factory News (Distrito) | >7K (jul/2025) | quinzenal | — | marketing próprio | — |
| BR: Estratégia em Ação | 30K sem mídia paga | — | — | sem publicidade | orgânico |
| BR: Canastra | >4K | — | Substack | — | — |
- Beehiiv roda a maioria dos top de IA; ~US$30M receita própria (2025).

## 4. Fontes de notícia: acesso pela VPS (teste 29/11/2026, bruto em `dados/fontes_teste.txt`)
| Fonte | O que traz / velocidade | Acesso VPS |
|---|---|---|
| Hacker News (API Firebase + Algolia) | tempo real; Gemini 4 Neon no HN 18/11 21:34 UTC (mesmo minuto do anúncio), Inkling 2 Mini 1.488 pts | **OK, JSON grátis** |
| Techmeme RSS | agregador, minutos | OK |
| OpenAI, DeepMind, Google AI RSS | oficial, no instante | OK (RSS) |
| Anthropic | /news HTML ok; **/rss.xml 404** | scrape HTML |
| Meta AI blog, Mistral | HTML | OK (scrape; Mistral 301→/news/) |
| HuggingFace daily_papers + models trending (API) | papers + modelos em alta | **OK JSON** |
| arXiv API/RSS | papers brutos | OK |
| Papers with Code, GitHub trending | HTML | OK; GitHub API search OK |
| Product Hunt feed | Atom | OK |
| The Verge IA, Ars Technica, The Information | RSS | OK (The Information só títulos) |
| Simon Willison, Latent Space, Interconnects, Import AI, Stratechery | Substack/blog, RSS | OK |
| TLDR AI, therundown.ai | HTML/arquivo | OK |
| **Reddit** (r/LocalLLaMA, r/singularity, r/MachineLearning) | — | **403 direto e via WARP** (.json e .rss); pullpush 429 → precisa OAuth/app (não criei conta) |
| **X/Twitter** | onde pesquisadores/labs postam primeiro | página 200 mas só shell JS; syndication 429; nitter 410 → **sem acesso confiável**; exige API paga/login |
| Bluesky API pública | — | 403 |
| Instagram | só og:description (seguidores) via WARP; **rate-limit após ~120 req** | limitado |
Comentário: fontes automatizáveis grátis cobrem bem lançamentos de labs, HN, HF, arXiv, GitHub; os dois buracos são **X e Reddit**.

## 5. Latência notícia → BR (datas em UTC/local conforme a fonte)
| Caso | Gringo | BR | Atraso |
|---|---|---|---|
| Gemini 4 Neon (Google) | blog Google 18/11 ~21:34 UTC; HN mesmo horário; 9to5Google 18/11 21:34 UTC | Showmetech 19/11 13:50 (-03 = 16:50 UTC); Tecnoblog 19/11 18:14 UTC; blog Google pt-BR 19/11 | **~19 h** (1ª matéria BR); ~21 h Tecnoblog |
| Genie 4 | prévia: Fast Company BR já em 28/10 (via Fast Company); "now available" blog Google 18/11 18:49 UTC (HN 294 pts) | — | BR cobriu a prévia na hora; disponibilidade sem BR datado (lacuna) |
| Inkling 2 Mini (Thinking Machines) | HN 20/11 20:12 UTC (1.488 pts), HF 20/11 | sem matéria BR achada (só sobre Inkling 2 Small, horadecodar/distrito) | n/d (>8 dias sem cobertura BR localizada) |
| GPT-6 protein design (OpenAI) | OpenAI RSS 24/11 13:00 GMT, HN 24/11 21:02 | nada BR achado na busca | n/d |
Leitura: matéria BR de modelo grande leva ~0,5–1 dia; modelos abertos/ciência de nicho quase **sem cobertura BR** → janela. Amostra pequena (2 casos com datas BR); estimado.

## 6. Monetização
- **Newsletter (relato, marketplaces; divergem ~2x):** CPM IA/tech direto US$70–150 (dupple), US$35–90 (outro, típico 55), US$30–80 top-tier (creativeainews 22/03/2026). Faixa por placement: <5K US$50–250; 5–20K US$500–3K; 20–100K US$3–10K; 100K+ US$10–20K+. Lista de TLDR: até US$18K/placement.
- **Instagram BR (relato, blogs, não específico de tech):** R$10–40 por 1.000 seg. no feed, R$20–80 por 1.000 em reels (influee/blog BR) → 20K seg. com 5% eng.: R$400–1.600/reel. Nano (<10K) ~US$25–150/post (EUA). Tech/B2B tende a pagar mais.
- **BR newsletter:** **nenhum preço publicado encontrado** (lacuna); só modelo (patrocínio por abertura/CPM; Rolou na IA vende cota por checkout Pix).
- Casos: Rundown >US$3M (2024), TLDR 22 pessoas/7M assinantes.

## Principais lacunas
1. Perfis BR de IA (só 8 contas tech gerais; nenhum criador de IA verificado); 2. métricas por post/formato/frequência/funil (exige login); 3. preços BR de publi tech/IA e de newsletter; 4. X e Reddit sem acesso automatizável; 5. confirmar AI Drop ">1M"; 6. latência: só 2 casos com data BR.
Observação: `Inkling-2-Mini`/`GPT-6`/`Gemini 4` aparecem em feeds oficiais e HN; o WebSearch não os reconhecia (índice defasado), então use datas dos feeds.
