# Instagram + newsletter de tech/IA (BR): ANÁLISE, 29/11/2026

Base: `COLETA.md` e `dados/` (fase 1, sem login, 29/11/2026). Feito pela API, sem subagentes e sem busca nova: o índice do WebSearch não conhece os lançamentos de nov/2026 (ver COLETA §obs.), e as lacunas que importam só fecham com login no Instagram (fase 2).
Níveis de certeza: **[oficial]** página ou feed do próprio dono · **[imprensa]** · **[relato]** blog ou marketplace · **[estimado]** conta minha · **[hipótese]** sem dado.

---

## 1. Resposta curta

**TESTAR por 90 dias, barato e sem rosto.** Ângulo: **"a IA que saiu ontem lá fora, explicada em português e com opinião, para quem usa IA no trabalho"**. A newsletter é o produto (é ela que vira ativo e receita) e o Instagram em carrossel é o funil.
- **A favor:** o BR chega atrasado. A primeira matéria BR sobre o Gemini 4 Neon saiu ~19 h depois do anúncio, e o Inkling 2 Mini (1.488 pts no HN) passou mais de 8 dias sem cobertura BR localizada [estimado, 2–4 casos]. Não achei líder de "notícia de IA em PT" no Instagram [hipótese forte: ~100 @ testados, nenhum criador BR de IA verificado]. A fábrica já tem quase tudo: coleta automática grátis das fontes, Claude para triagem e texto, Codex para imagem a US$ 0, Remotion para carrossel.
- **Contra:** no IG gringo quem escala é **criador com rosto que ensina prompt/tutorial**. "News" sem rosto é minoria e engaja menos [relato, Apify abr/2026]. A monetização BR de newsletter não tem preço publicado (lacuna), e as metas de dinheiro em 12 meses são modestas (§9).
- **Por que não INVESTIR:** falta o dado que decide (engajamento por formato em perfis BR de IA, que exige login) e o canal é novo para a fábrica (formato, plataforma e rotina diária). **Por que não DESCARTAR:** custo marginal ~US$ 20–40/mês e a janela de velocidade é real.

## 2. Mapa gringo × BR

### Gringo (seguidores IG, 29/11/2026 [oficial, arredondado])
| Arquétipo | Exemplos | Escala | Funil |
|---|---|---|---|
| Rosto + prompts/tutorial diário | mavgpt 2M, yourchatgptguide 2M, sabrina_ramonov 1M, handlytech 994K, harpercarrollai 709K | **a maior** | link na bio → produto, curso, comunidade [hipótese: link não coletado] |
| Rosto + IA para negócio/automação | nick_saraev 758K, kallaway 478K, gregisenberg 159K | grande | comunidade paga, consultoria, podcast |
| Rosto + tech geral/jornalismo | mkbhd 5M, cleoabram 3M, tiffintech 817K, networkchuck 805K | grande | YouTube é o centro |
| **Newsletter com conta IG** | **therundownai 678K** (+ rowancheung 532K, com 25 posts) | grande, **exceção** | IG → newsletter (2M+ na bio do Rowan [oficial]) |
| Faceless de dicas/prompts | godofprompt 390K, aitrendz.xyz 407K | médio | **produto** (pacotes de prompt) |
| Imprensa/labs | openai 7M, techcrunch 2M | — | — |

- **As newsletters grandes de IA praticamente não estão no IG** (TLDR 43 seg., Superhuman 5, The Neuron 1, AI Breakfast 79; Ben's Bites só no perfil pessoal [oficial]). Crescem por X, referral e mídia paga. A Rundown é a única que usa IG em escala, e é o **modelo mais próximo** do que proponho.
- Formato [relato, genérico, fora do nicho IA]: **reels trazem alcance e shares, carrossel traz saves e ~+12% de engajamento** (Buffer, 52M posts; Socialinsider, 21M). Contas de IA < 50K engajam 13–18% [relato, Apify].
- Newsletter: Rundown com 2,1M a 3,5M de assinantes conforme a fonte, >US$ 3M de receita em 2024 [relato]; TLDR AI ~1M+, até US$ 18K por placement [relato]. A maioria está no beehiiv.

### BR
| Tipo | Exemplos | Leitura |
|---|---|---|
| Portais de tech | tecmundo 1M, olhardigital 593K, canaltech 577K, tecnoblog 147K [oficial] | volume alto (7–13K posts), cobrem tech em geral; IA é uma editoria entre várias |
| Rosto, dev/carreira | filipedeschamps 328K (com newsletter), lucasmontano 89K, diolinux 31K [oficial] | o mais perto de "curadoria com opinião" é o Filipe, mas é tech/dev em geral |
| Criadores de IA | Matheus Souza ~38K, Junior Docio ~39K, Elder Ferreira ~19K, Clarissa Antunes ~22K [relato Heepsy, @ não confirmados] | **pulverizado, ninguém acima de ~50K visível** [hipótese] |
| Newsletters de IA | AI Drop/grupo DROPS (>160K no grupo; ">1M" não confirmado), Rolou na IA (diária, feita por bots, out/2026), IAí? (O Globo, semanal), AI Factory News (Distrito, >7K) [relato] | existe demanda; a mais parecida (Rolou na IA) é automática e nova |

**Leitura:** no gringo, a escala está no rosto e a newsletter cresce fora do IG. No BR a cobertura de IA é feita por portais generalistas e criadores pequenos. O espaço **"newsletter de IA diária + IG como vitrine" (modelo Rundown) está vago em PT** [hipótese a confirmar na fase 2].

## 3. O que copiar (forma, não conteúdo)

1. **Rundown: título que é a notícia + "por que importa".** Cada item tem 3 blocos curtos: o que aconteceu, os detalhes e por que importa. No IG vira carrossel: capa com a manchete forte, 3–5 lâminas de detalhe e a última com "o que isso muda para você" + CTA da newsletter. A estrutura fixa reduz o custo de produzir e o leitor aprende a ler.
2. **TLDR: tempo de leitura explícito** ("leitura de 4 min") e seções fixas (Lançamentos, Ferramentas, Pesquisa, Rápidas). Isso dá previsibilidade.
3. **mavgpt / yourchatgptguide / godofprompt: utilidade "salvável".** Prompt pronto, passo a passo e "5 ferramentas para X". São os posts que geram save e share. Para nós: 1–2 por semana de "como usar isso que saiu ontem".
4. **handlytech: promessa de tempo** ("AI in 30 seconds"). Para nós: "a IA de ontem em 60 segundos" como série de reels.
5. **Ben's Bites: voz e opinião.** Tom de amigo que testou, sem tom de portal. É isso que diferencia de um bot (Rolou na IA) e de portal (Tecmundo).
6. **Kallaway / Nick Saraev: recorte de público** ("IA para dono de negócio"). O nicho estreito engaja mais que o "IA para todos".
7. **Funil Rundown → produto.** Newsletter grátis → comunidade/curso pago (Rundown University, US$ 99/mês, >5K membros [relato]) e ferramenta (Supertools). Só faz sentido depois de 12 meses.

## 4. Gaps no BR

| Gap | Evidência | Força |
|---|---|---|
| **Velocidade** | ~19–21 h para o 1º BR em modelo grande, mais de 8 dias (ou nunca) em modelo aberto/ciência [estimado, 2–4 casos] | média-alta (amostra pequena) |
| **Modelos abertos, papers e ferramentas de dev** | Inkling 2 Mini e o GPT-6 de proteínas sem matéria BR achada | média |
| **Curadoria com opinião** | portais fazem volume sem filtro, Rolou na IA é bot, criadores pequenos vendem curso | média [hipótese] |
| **Faceless de alta qualidade visual** | não achei perfil BR de IA com identidade visual forte em carrossel (fase 1 não viu posts) | **sem dado** |
| **IA aplicada a trabalho/negócio em PT, com fonte** | gringo tem kallaway/saraev; no BR o tema é dominado por "guru de prompt" [hipótese] | média |
| **Newsletter diária de IA feita por humano em PT** | AI Drop é ter/qui, IAí? semanal, Distrito quinzenal, Rolou na IA diária mas por bots | **alta** (dado de frequência [relato]) |

## 5. Ângulo, alternativas, nome, formatos

### Proposto (A): "Ontem lá fora, hoje em português"
- **Promessa:** em 5 minutos, o que saiu na IA nas últimas 24 h, explicado, com fonte e com opinião sobre **o que muda para quem usa IA no trabalho** (profissional de escritório, dev, pequeno negócio, criador).
- **Posicionamento:** mais rápido que portal, mais confiável que guru (fonte em toda afirmação, "testamos" quando der) e mais humano que bot. Sem hype: dizer quando algo **não** importa também é conteúdo.
- **Diferencial de fábrica:** crivo de fato (a fábrica já checa fatos no YouTube) e visual próprio (carrossel com identidade, não print de tweet).

### Alternativas
| | Ângulo | Prós | Contras |
|---|---|---|---|
| B | **Prompts/ferramentas práticas** (modelo mavgpt) | é o formato de maior escala no gringo, conteúdo atemporal e salvável | saturado de guru, funciona melhor com rosto, pouco ligado à velocidade (nossa vantagem) |
| C | **IA aberta e para dev em PT** (modelos open, papers, GitHub, HF) | gap mais claro (sem cobertura BR), fontes 100% automatizáveis | público menor; no IG, dev engaja menos que no X/LinkedIn [hipótese] |
| D | **IA para pequeno negócio BR** (modelo kallaway) | público grande, pagante, bom para afiliados e produto | precisa de casos BR reais e de prova; com rosto rende muito mais |

**Recomendação:** A como núcleo, com **1 post/semana de B** (o "como usar") e uma **seção fixa de C** na newsletter ("Para quem constrói"). D fica como evolução, se os dados mostrarem esse público.

### Nome provisório (checar disponibilidade de @, domínio e marca no INPI antes de escolher)
1. **Ontem na IA**: a promessa no nome (velocidade + recorte diário).
2. **IA Sem Hype**: posicionamento de opinião e confiança (risco: termo genérico, pode haver perfis parecidos).
3. **Fio da IA**: marca curta, "o fio do que importa" (mais marca, menos descritivo).

### Formatos e cadência (fase de teste, 90 dias)
| Formato | Cadência | Papel |
|---|---|---|
| **Newsletter diária** (seg–sex, 07:00) | 5/semana | produto principal, ativo próprio (e-mail é seu, seguidor não) |
| **Carrossel IG** (6–8 lâminas) | 1/dia útil (5/semana) | notícia do dia com "por que importa"; saves; CTA da newsletter |
| **Reel 30–60 s faceless** (voz + motion do carrossel) | 3/semana | alcance para conta nova (reels trazem alcance [relato]) |
| **Stories** | diário, 2–4 telas | enquete "isso importa?", link da edição, bastidor do teste |
| **Post "como usar"** | 1/semana | save/share (alternativa B) |
| **Resumo da semana** (carrossel + edição de sábado) | 1/semana | reaproveita a semana, bom para quem chega |

### Rosto ou sem rosto
- **Sem rosto (recomendado para começar):** protege o emprego e a privacidade do Rodrigo (§8), 100% produzível pela fábrica e escalável. O preço: menos confiança e alcance em reels; no gringo, os perfis de milhões são quase todos com rosto [oficial, tabela §2]. Para compensar: **voz consistente** (personagem editorial, não pessoa), identidade visual forte e assinatura de opinião.
- **Com rosto (opção futura):** multiplica reels e venda de produto, mas exige o Rodrigo gravando (tempo) e expõe nome e cargo. Só faz sentido se o teste provar o tema e ele quiser virar figura pública. Meio-termo: **avatar ou mascote** desenhado (como os bonequinhos do historia-ptbr), sem avatar realista de IA (risco de rótulo e rejeição, §8).

## 6. Pipeline de notícias

### Fontes (testadas da VPS em 29/11/2026 [oficial, `dados/fontes_teste.txt`])
| Prioridade | Fonte | Coleta automática | Login? |
|---|---|---|---|
| 1 | RSS oficiais: OpenAI, Google AI, DeepMind | RSS | não |
| 1 | Anthropic /news, Meta AI, Mistral | scrape HTML (Anthropic sem RSS: 404) | não |
| 1 | Hacker News (Firebase + Algolia) | JSON; pontos = sinal de relevância | não |
| 1 | Techmeme | RSS | não |
| 2 | Hugging Face (daily papers + modelos em alta) | JSON | não |
| 2 | GitHub trending/API, Product Hunt | HTML/API/Atom | não (token GitHub opcional para cota) |
| 2 | The Verge IA, Ars, The Information (só título) | RSS | não |
| 2 | Simon Willison, Latent Space, Interconnects, Import AI, Stratechery | RSS | não |
| 3 | arXiv cs.AI/cs.CL | API/RSS | não |
| 3 | TLDR AI, Rundown (para conferir o que os grandes escolheram) | HTML | não |
| — | **X/Twitter** (onde labs e pesquisadores postam primeiro) | **sem acesso confiável** | API paga ou login → decisão do Rodrigo |
| — | **Reddit** (r/LocalLLaMA etc.) | **403 da VPS e via WARP** | app OAuth grátis (conta Reddit) → pedir ao Rodrigo |
| — | Portais BR (Tecnoblog, Tecmundo, Canaltech) | RSS [hipótese, não testado] | não: servem para medir se o BR já deu a notícia |

Sem X e Reddit perdemos alguns minutos a horas nos furos, mas **os labs publicam no blog/RSS no mesmo minuto** (Gemini 4 Neon: blog, HN e 9to5 no mesmo minuto [oficial]). Para competir com o BR (19 h de atraso), as fontes grátis bastam.

### Rotina diária (proposta)
| Hora (BRT) | Etapa | Quem |
|---|---|---|
| a cada 30 min | **Coleta:** script puxa as fontes → tabela `noticias_ia` (url, fonte, hora, título, pontos HN, link BR se houver) | Python, timer systemd |
| 05:30 | **Triagem:** Claude (Sonnet, pela API) agrupa duplicatas, pontua relevância × novidade × "já saiu no BR?" e escolhe 1 manchete + 4–6 itens | rotina API |
| 05:45 | **Crivo de fato:** cada afirmação ligada à fonte primária (blog do lab, paper, repo). Sem fonte primária = fora ou marcado "rumor" | Claude + regra |
| 06:00 | **Produção:** texto da newsletter, roteiro do carrossel e do reel, imagens (Codex), render das lâminas (Remotion stills na VPS) e do reel | fábrica |
| 06:30 | **Aprovação:** prévia no Telegram para o Rodrigo (1 toque: aprova / corta item) | Rodrigo, ~5 min |
| 07:00 | **Publicação:** newsletter agendada (beehiiv/Substack); IG publicado por API (exige conta profissional e app Meta) ou manualmente por ele | automático ou Rodrigo |

**Chegada estimada vs. BR:** notícia anunciada até ~03:00 BRT sai às 07:00 do mesmo dia; anúncio da tarde/noite dos EUA (o mais comum) sai na manhã seguinte. Isso dá **~8–14 h de atraso contra ~19–21 h do 1º portal BR** [estimado com 2 casos]. Para furo de verdade, uma edição "urgente" (carrossel + story em ~1 h, aprovada pelo celular) nos grandes lançamentos.

## 7. Como a fábrica produz isso

| Peça | Já serve | Falta construir |
|---|---|---|
| Coleta de fontes | padrão de rotina, banco `vida`, WARP | `noticias_ia.py` + tabela + timer (~1 job) |
| Triagem e texto | `rotina_api.py` (Agent SDK), regras de crivo de fato | prompt e bíblia do "canal" (voz, estrutura Rundown-like, o que é notícia) |
| Imagens | `img_codex.py` (US$ 0), `img_fal.py` reserva | estilo visual próprio (amostras, fase 1) |
| Carrossel | Remotion + `remotion_stills.cjs` (stills na VPS) | **template de carrossel 1080×1350** (capa, detalhe, "por que importa", CTA), com fonte, logo e texto no código (não no gerador, que inventa letra) |
| Reel 30–60 s | Remotion, voz Fish/ElevenLabs/Kokoro, Runpod | template vertical 1080×1920 animando as lâminas; 60 s cabe em render na VPS ou num Runpod barato |
| Newsletter | — | conta beehiiv ou Substack (Rodrigo cria), template, envio por API (beehiiv tem API de posts em plano pago [hipótese: confirmar plano]) ou colar HTML |
| Publicação IG | — | conta profissional + app Meta (Graph API de publicação de conteúdo); ou o Rodrigo posta pelo celular |
| Aprovação | Telegram (bot existe; uso só com pedido explícito dele) | fluxo "prévia → aprovar" |

**Custo/mês estimado [estimado]:**
| Item | US$/mês |
|---|---|
| Claude pela API (triagem + texto, Sonnet, ~22 edições) | 10–25 (dentro do teto rotinas/dev) |
| Imagens (Codex) | 0 (fal de reserva: 0–5) |
| Voz dos reels (~13/mês × ~1 min; Kokoro grátis ou Fish ~US$ 0,05–0,10) | 0–2 |
| Render reels (VPS ou Runpod centavos) | 0–2 |
| beehiiv Launch (grátis até 2.500 assinantes [relato, preço 2025]) ou Substack (grátis) | 0 |
| Domínio | ~1 |
| **Total** | **~US$ 15–35** (+ X API, se ele decidir: o plano básico custa caro [hipótese de preço, conferir]) |

**Tempo do Rodrigo:** criar contas (IG, beehiiv/Substack, Meta app, Reddit opcional): ~2 h uma vez. Aprovação diária: **5–10 min** (pelo celular). Postar manualmente, se não houver API: +5 min/dia. Escolher nome e visual (fase de amostras): ~1 h. Total no regime: **~1 h/semana**.

**Construção:** 2–3 jobs (coleta+banco; bíblia+templates de carrossel e newsletter com amostras para aprovação; reel+publicação). Seguindo a regra 7, as amostras vêm antes de produzir.

## 8. Riscos

| Risco | Gravidade | Mitigação |
|---|---|---|
| **Saturação de "IA news"** | média | recorte (trabalho/negócio), opinião, velocidade; não competir em "prompt do dia" |
| **Algoritmo e conta nova** | alta no início | reels 3×/semana para alcance; colabs; 90 dias antes de julgar; não comprar seguidor |
| **Faceless engaja menos** | média-alta | identidade visual e voz fortes; reavaliar rosto ou mascote aos 90 dias |
| **Direitos (prints de matéria/tweet, imagens de terceiros)** | média | não repostar print de matéria; citar trecho curto com crédito (a Lei 9.610, art. 46, III, permite citação para crítica/estudo com fonte [oficial, lei]); visual próprio sempre; logo de empresa só como referência nominal |
| **Conteúdo gerado por IA e rótulo** | média | a Meta rotula conteúdo IA ("AI info") e pede declaração de imagem realista gerada [relato, política 2024–25]; usar estilo ilustrado não realista, declarar quando aplicável e **nunca** imagem realista de pessoa real |
| **Erro factual em notícia de IA** (rumor, benchmark inflado) | alta para a reputação | crivo com fonte primária obrigatória; "rumor" marcado; errata pública |
| **Conflito com o trabalho** | **média, depende do Rodrigo** | projeto pessoal; sem rosto e sem nome no começo; não falar da empresa em que trabalha nem de clientes/concorrentes dela; **ele deve conferir contrato/código de conduta** (cláusula de atividade paralela, uso de imagem, se a empresa atua em IA). Decisão dele |
| **Dependência de fonte** (RSS muda, Anthropic sem RSS) | baixa | monitor de coleta vazia; várias fontes por lab |
| **Bot "sem alma"** (o risco Rolou na IA) | média | opinião editorial definida na bíblia + aprovação humana diária |

## 9. Monetização (números realistas)

**Premissas:** CPM de newsletter IA/tech nos EUA US$ 30–150 [relato, faixas divergem ~2x]; **no BR não há preço publicado** (lacuna) → assumo **US$ 10–30 por mil aberturas** (1/3 a 1/5 do gringo) [estimado]. Abertura de newsletter de IA ~35–45% (Ben's Bites 34–37% [relato]). Publi no IG BR: R$ 10–40 por mil seguidores no feed, R$ 20–80 em reels [relato, não específico de tech].

| Marco | IG (seg.) | Newsletter (assin.) | Receita possível/mês | Fonte da receita |
|---|---|---|---|---|
| **3 meses** | 1–3K | 300–1.000 | ~R$ 0–200 | afiliados de ferramentas de IA (muitas pagam 20–30% recorrente [relato, varia por programa]) |
| **6 meses** | 3–10K | 1.500–4.000 | ~R$ 300–1.500 | afiliados + 1º patrocínio pontual (R$ 150–500/edição) + programa de indicação do beehiiv/Boosts [hipótese] |
| **12 meses** | 10–30K | 5.000–12.000 | ~R$ 2.000–6.000 | patrocínio fixo (ex.: 8.000 assin. × 40% = 3.200 aberturas × US$ 20 CPM ≈ US$ 64 ≈ R$ 350/edição × ~12 vendidas/mês ≈ R$ 4.000) + afiliados + publi IG |

- O cenário bom precisa de ~25–40 novos assinantes/dia no 2º semestre. O IG sozinho raramente dá isso; vão ser necessárias **indicação** (prêmio por indicar), **colabs** e talvez mídia paga barata (Boosts/beehiiv ads) [estimado].
- **Produto (12 m+):** guia ou curso "IA no trabalho" ou comunidade paga, no molde Rundown University. É onde está o dinheiro grande no gringo [relato], mas só funciona com público fiel e, em geral, com rosto.
- **Teto realista:** não é um YouTube faceless de RPM alto. O valor do 1º ano é o **ativo próprio (lista de e-mail)** + a sinergia com a fábrica (um pipeline de notícia de IA também alimenta um canal de YouTube de IA, se um dia fizer sentido).

## 10. O que a fase 2 (com login no IG) precisa medir

1. **Perfis BR de IA:** 20–30 contas de IA em PT com seguidores, crescimento e @ confirmados (a fase 1 só achou 8 contas de tech em geral).
2. **Por perfil (BR e gringo top 10):** frequência de posts/semana, mix carrossel × reel × foto, mediana de curtidas/comentários/views dos últimos 12 posts, **engajamento = (curtidas+coment.)/seguidores**.
3. **Top 3 posts de cada:** formato, tema, gancho da capa (o que viraliza em IA no BR: notícia, prompt, polêmica, humor?).
4. **Faceless × rosto no BR:** comparar a mediana de engajamento.
5. **Funil:** link da bio (newsletter? curso? Linktree?), CTA nas legendas, quantos têm newsletter.
6. **Velocidade dos concorrentes BR no IG:** quanto tempo depois do anúncio postaram sobre Gemini 4 Neon / Inkling 2 (completa a amostra de latência).
7. **Saves e shares** (só aparecem no próprio perfil): medir na nossa conta durante o teste, por formato.
8. **Preços BR:** media kit de 3–5 newsletters/perfis BR de tech (pedir por e-mail ou consultar marketplaces BR).
9. **Disponibilidade dos nomes** (@ no IG, domínio, Substack/beehiiv).
10. **Confirmar AI Drop ">1M"** e o tamanho real do Rolou na IA (concorrente direto).

**Critério de sucesso do teste (proposta, 90 dias):** IG ≥ 2K seguidores organicamente **e** newsletter ≥ 800 assinantes com abertura ≥ 40% → INVESTIR (rosto ou mascote, cadência maior, monetização). Abaixo da metade disso → DESCARTAR ou pivotar para C/D.

---

## Onde posso estar errado (crivo adversarial)

1. **"Não há líder BR de IA no IG" pode ser só falha de coleta.** O IG bloqueou depois de ~120 requisições, e os rankings Heepsy estavam atrás do Cloudflare. Pode existir uma conta de 200K+ que não achamos. *Efeito:* o gap de "curadoria" encolhe, mas o de velocidade e o de newsletter diária humana continuam. **Por isso é TESTAR, não INVESTIR.**
2. **A latência de 19 h vem de 2 casos.** Portais BR podem ser mais rápidos em notícias da OpenAI (mais audiência) do que do Google. E o IG BR pode ser mais rápido que os portais (criador posta print na hora). *Efeito:* a vantagem de velocidade pode ser menor; a opinião e o recorte precisam carregar o projeto.
3. **O modelo Rundown pode não se transferir.** Ela cresceu pelo X e por mídia paga, não pelo IG; os 678K no IG podem ser consequência da marca, não a causa. *Efeito:* esperar que o IG funile para a newsletter pode ser otimista; incluí indicação e colabs nas metas.
4. **Faceless pode ser um erro estrutural nesse nicho.** Todos os perfis de milhões são de rosto. Se a confiança vier da pessoa, uma marca sem rosto trava em ~10–20K. *Efeito:* o critério dos 90 dias inclui reavaliar rosto ou mascote.
5. **Os números de monetização BR são chute calibrado.** Não existe preço BR publicado; dividi o CPM gringo por 3–5. Pode ser pior (mercado pequeno de anunciantes de IA em PT) ou melhor (B2B tech paga bem). *Efeito:* não decidir pelo dinheiro em 12 meses.
6. **Benchmarks de formato são genéricos** (Buffer/Socialinsider, todos os nichos), não de IA no BR.
7. **Custo do Rodrigo subestimado?** Aprovação diária, 5 dias/semana, é um compromisso real e sem folga. Se ele falhar 2 dias, a promessa "diária" quebra. *Alternativa:* começar 3×/semana ou deixar a aprovação implícita (publica se não houver veto até 06:50), que é decisão dele.
8. **Conflito com o trabalho é desconhecido para mim.** Não sei o contrato dele nem se a empresa atua em IA/tech. Pode inviabilizar o projeto ou impedir que ele assine o conteúdo. Ele confere antes de qualquer conta.
9. **Rótulo de IA:** se o IG rebaixar o alcance de conteúdo com imagem gerada (não comprovado), o visual Codex pode atrapalhar. Mitigação: carrosséis majoritariamente tipográficos/diagramados, imagem gerada só como apoio.
10. **Índice de busca defasado:** nomes como Gemini 4 Neon, Inkling 2 Mini e GPT-6 vêm de feeds oficiais e do HN coletados em 29/11; não consegui cruzar com imprensa via WebSearch. As datas são confiáveis (feed), mas o contexto dos casos é raso.
