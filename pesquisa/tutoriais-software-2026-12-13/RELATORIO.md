# Tutoriais de software · ANÁLISE (13/12/2026)

Base: `COLETA.md`, `TRENDS.md`, `vencedores.csv`, `canais.csv`, `palavras.csv`, `duracao.csv`, mosaicos `thumbs/`, fichas `fichas/`, pastas `es/` e `pt/`; afiliados e políticas buscados na web em 13/12 (fontes no fim). Legenda: **[O]** observado (id, número), **[I]** inferência, **Hipótese** = sem dado. Certeza: alta / média / baixa.

> **Lacunas da coleta:** a coleta não trouxe a Parte C (afiliados, RPM, políticas), a Parte D (gravação) nem a amostra de vida útil (B5). Afiliados e políticas eu completei com busca na web (abaixo, com link); gravação está como [I]; vida útil ficou sem medida direta.

---

## 1. Resumo (5 linhas)
1. **Decisão: TESTAR**, em **inglês**, 5 vídeos, depois de uma amostra de gravação (fase 1, ~US$ 0,50).
2. A demanda é enorme e está subindo, mas puxada por **IA (Claude +935% no YouTube em 12 meses, ChatGPT +191%)**, e essas ferramentas **não pagam afiliado** a criador. [O]
3. As ferramentas que pagam afiliado recorrente (HubSpot 30%, Make 35%, n8n 30%, ElevenLabs 22%, Hostinger, Shopify) têm busca bem menor, mas há **canais pequenos com outliers nelas** (HubSpot 113× num canal de 6 mil inscritos). [O]
4. O freio: **83% das thumbs vencedoras têm rosto** e os líderes são pessoas (Kevin Stratvert, Metics Media, Jeff Su). O clone faceless traduzido do líder (Metics Media Español) tem **mediana de 1.157 views**. [O] Sem rosto, a fábrica entra em desvantagem.
5. Vale testar porque o custo por vídeo é baixo (sem imagens; ~US$ 1–2) e o afiliado paga **antes do YPP**; não vale INVESTIR sem provar que a gravação automática fica boa e que um faceless com voz sintética pega tráfego.

---

## 2. Demanda

### 2.1 Ferramentas (en) · tendência × vencedores
`rel` = busca no YouTube vs. "Photoshop tutorial" (=1); `var` = 12 meses (YT mundo). Vencedores = ≥ 3× a mediana do canal ou VPH > 500 (`vencedores.csv`, en). % venc = vencedores ÷ (venc + floppados).

| Ferramenta | rel | var 12m | venc / flop | % venc | mediana views venc | Afiliado |
|---|---|---|---|---|---|---|
| **Claude** | 1,04 | **+935%** | 156 / 61 | **72%** | **240 mil** | não há p/ criador |
| ChatGPT | 0,26 | +191% | 50 / 28 | 64% | 108 mil | não há |
| Gemini | 0,19 | +51% | 43 / 31 | 58% | 87 mil | não há (ver §5) |
| CapCut | 2,74 | −9% | (poucos en) | — | — | programa próprio, não verificado |
| Canva | 1,07 | −10% | 3 / 3 | 50% | 343 mil | **encerrado** (só Canvassador, fechado) |
| WordPress | 0,41 | −4% | 13 / 12 | 52% | 125 mil | via hospedagem (Hostinger) |
| Shopify | 0,23 | +13% | 11 / 7 | 61% | 126 mil | até US$ 150/indicação |
| ElevenLabs | 0,05* | +43% | 11 / 20 | 35% | 41 mil | **22% × 12 meses** |
| Excel | 0,78 | +30% | 7 / 0 | — | 28 mil | não |
| Notion | 0,21 | −33% | 8 / 17 | 32% | 20 mil | até US$ 50 + 20% (fechado a novos) |
| n8n | 0,23 | **−41%** | 4 / 21 | **16%** | 716 mil | **30% × 12 meses** |
| Make | (ambíguo) | −3% | 5 / 0 | — | 38 mil | **35% × 12 meses** |
| HubSpot | — | — | 6 / 3 | 67% | 3,3 mil | **30% × 12 meses** |
| Airtable | — | — | 10 / 4 | 71% | 3,6 mil | não verificado |
| Hostinger | 0,12 | −11% | 5 / 6 | 45% | 58 mil | 40–60%/venda (3ºs), cookie 30 d |

\* índice < 3: baixa certeza. Fonte: `TRENDS.md` §1, `vencedores.csv`.

**Leitura:**
- [O] **Claude é a onda**: Breakouts "claude cowork", "openclaw tutorial"; "claude design tutorial" +850%, "claude skills" +450% (`TRENDS.md` §3). Brasil "como usar Claude" +6.867%. Certeza **alta** de que a demanda sobe; **média** de quanto dura.
- [O] **n8n saturou**: 21 floppados para 4 vencedores e busca −41%; o que sobe é "claude code n8n" (+3.550%) e "openclaw". [I] entrar em n8n puro agora é ser o 50º; só com ângulo Claude + n8n.
- [O] Web Search cai 50–100% em tudo (até Photoshop); [I] é o efeito das respostas por IA no Google, não perda de interesse. **O YouTube virou o lugar onde se aprende a usar ferramenta** (Hipótese plausível, certeza média).

### 2.2 O que o público pergunta (autocomplete + lift)
- [O] Autocomplete (631 sugestões): **tutorial 401, beginners 226, use 99, step 49, 2026 38**, "never" 20 (`COLETA.md`).
- [O] Lift nos títulos de outliers (`palavras.csv`, corpus de nicho): "course tutorial" 15,5×, "complete beginners" 22×, "2026 become" 12,9×, "ultimate claude" 11×, "make com" 11×, "comparison" 27×, "passo a passo" 27×, "do básico ao avançado" 22×.
- Tipos de pergunta, por peso [I, certeza média]:
  1. **"X for beginners / full course 2026"** (o formato dominante, 20–60 min);
  2. **"build Y with X"** (resultado concreto: site, agente, app) → "Build $10K websites using Claude Code" (VMvZuhcDdnw, 1,39 mi, 113×);
  3. **micro-problema** ("how to get your ChatGPT API key", e7guIf65l3A, 12,8 mil, 13,7× em canal de 39 mil) → bom para canal pequeno;
  4. **"X vs Y" / comparison** (lift alto, n pequeno: n = 5).
- [O] O ano no título ("2026") aparece em boa parte dos vencedores → o público quer versão **atual**.

---

## 3. Oferta

### 3.1 Quem domina (en) [O, `canais.csv`]
| Canal | Inscritos | Mediana | Formato |
|---|---|---|---|
| Kevin Stratvert | 4,5 mi | 74 mil | rosto + tela, Office/IA |
| Metics Media | 802 mil | 12 mil (outliers de 1–4 mi) | rosto na thumb, guias "Ultimate Beginner's Guide" de 25–60 min |
| Jeff Su / Dan Martell / Mark Tilbury | 2–9,5 mi | 290 mil–3 mi | personalidade, produtividade |
| freeCodeCamp / Intellipaat | 12–13 mi | — | cursos longos, thumb sem rosto |
| AI Master / Futurepedia | 358–778 mil | 10–120 mil | IA |

Metics Media é o modelo mais claro: 42% dos longos dos últimos 12 m passam de 3× a mediana; outliers 9oJySubZRSA ("Ultimate Beginner's Guide to Claude AI", 3,96 mi, 322×, 61 min), rCkYVxOX-dI ("Build Your First AI Agent in 20 Minutes", 1,13 mi, 92×). [O]

### 3.2 Canais pequenos que pegaram (< 50 mil inscritos) [O]
| Canal | Inscritos | Vídeo | Views | × mediana |
|---|---|---|---|---|
| Thalita Milan (en) | 6,2 mil | HubSpot CRM Tutorial for Beginners 2026 (JmQkw862ob4, 30 min) | 56 mil | **113×** |
| Thalita Milan | 6,2 mil | Zapier for Beginners (iGPumRlPx5Q) | 9,7 mil | 19,6× |
| Thalita Milan | 6,2 mil | Make AI Agent Tutorial (Er0kt2jKyaU) | 6,6 mil | 13,4× |
| Automation Helpers (en) | 39 mil | Learn Airtable FAST (SRirPYXg8JY, 13 min) | 41 mil | 43,9× |
| Automation Helpers | 39 mil | How To Get Your ChatGPT API Key (e7guIf65l3A) | 12,8 mil | 13,7× |
| Eric Grassi (pt) | 16 mil | Como Criar API Key Google / Gemini (YM1P3Mt31p4) | 10,3 mil | 40,5× |
| Jhon Vargas (es, canal de out/2025) | 24 mil | Efeitos de CapCut (GTH_aOYb2dI) | 169 mil | 35,7× |
| Filma aí (pt) | 49 mil | CapCut celular para iniciantes (gupoR3nvVPg) | 165 mil | 46,7× |
| Metics Media Español | 40 mil | Tutorial de n8n (AJfd-eVf5eU) | 278 mil | 1.695× |

[I, certeza média] O padrão dos pequenos é **B2B/no-code** (HubSpot, Airtable, Make, Zapier, API keys): pouca concorrência, público que paga software → casa com afiliado. Os números absolutos são modestos (6–56 mil).

**Prova de faceless: fraca.** [O] Automation Helpers aparece de rosto em ~50% do vídeo (ficha `ah-airtable15-trecho-15s.jpg`). Nos 48 outliers dos mosaicos, **40 thumbs (83%) têm rosto**; as 8 sem rosto são cursos longos de canais institucionais (freeCodeCamp) ou logo + texto ("CLAUDE CODE FULL TUTORIAL FOR BEGINNERS", mosaico 4 nº 43). Não achei faceless com voz sintética entre os vencedores (a coleta não marcou essa coluna). [O] **Metics Media Español** (cópia traduzida e sem a personalidade do original): 150 longos em 12 meses, **mediana 1.157 views**, top 21 mil; o outlier de 278 mil é de jul/2025. → **[I, certeza média]: traduzir/clonar o formato sem rosto rende pouco, mesmo com a marca do líder por trás.**

### 3.3 Formato vencedor [O + I]
- **Duração** (`duracao.csv`, mediana de views dos vencedores en): 20–30 min **212 mil** > 30–60 min 135 mil > 12–20 min 102 mil > 8–12 min 82 mil. O pico é **20–30 min**; vídeo curto (5–8) perde. Igual em es e pt (20–30 e 30–60 lideram).
- **Gancho** (fichas): promessa de resultado + tempo nos 10 primeiros segundos: "Today I'll take you from a beginner to a Notion expert in under 20 minutes" (productive-notion, 0:00); "in the next 15 minutes… we'll build something along the way" (ah-airtable15, 0:18); dor concreta: "please enter your OpenAI API key. And that's usually where people get stuck" (ah-chatgptkey, 0:05). O floppado da mesma casa abre com dor genérica de negócio ("still manually managing reviews", FLOP-ah-reviews) → [I] o que vence é **a ferramenta no centro**, não o problema do negócio.
- **Edição** (ficha Automation Helpers): tela cheia com cursor, webcam no canto, cartões "USE CASE" e link "in the description" no fim.
- **Thumb**: logo da ferramenta + 2–4 palavras + promessa de tempo/nível ("POWER BI IN 12 MIN", "Shopify IN 10 MIN", "BEGINNER → PRO", "MASTER Claude IN 1 HOUR", "CapCut IN 15 MINUTES"). Quase todas ≤ 4 palavras. [O]
- **Título**: "X Tutorial for Beginners 2026 (Step-by-Step)", "The Ultimate Beginner's Guide to X", "Build Y with X in N Minutes", "Learn X FAST". [O]

### 3.4 Vida útil
Sem medida direta (B5 não coletado). [O] indícios: ano no título dos vencedores ("2026" no autocomplete 38×), Metics refaz "Shopify Tutorial for Beginners 2026" (uorQJ_ucDhg, 603 mil). [I, certeza média] **vida útil ~12 meses**, menos em IA (Claude muda a interface a cada poucos meses); conteúdo vira refação anual. Bom para cadência (pauta se renova sozinha), ruim para acervo.

---

## 4. Idioma (matriz do `novo-canal.md`)
Dados [O]: busca top-20 (mediana de views): en 194 mil, es 121 mil, pt 154 mil; vídeos de 12 m > 100 mil na busca: en 100, es 28, pt 35; mediana das medianas dos 40 canais: en 20,6 mil, es 5,6 mil, pt 9,2 mil. RPM (§5).

| Critério (peso) | en | es | pt |
|---|---|---|---|
| Demanda (30%) | 10 | 6 | 7 (Claude BR explodindo) |
| Concorrência (25%) | 3 (gigantes de rosto) | 6 (Metics ES fraco: espaço, mas pouco público) | 5 |
| RPM (20%) | 9 | 4 | 2 |
| Viabilidade (15%) | 7 (voz Fish en ok; Rodrigo lê) | 7 | 9 (Rodrigo revisa 100%) |
| Risco (10%) | 6 | 6 | 6 |
| **Soma** | **7,20** | 5,75 | 5,70 |

Sem trava (concorrência en = 3 > 2; nenhum RPM ≤ 1). Sensibilidade: pesos iguais en 7,0 / es 5,8 / pt 5,8; RPM 30% + demanda 20%: en 7,1. **en vence em todos.** 2º: **es** (desempate pela ordem; pt só se o foco for Claude para iniciante BR, com RPM baixo). [I, certeza média]

---

## 5. Dinheiro

### 5.1 Afiliados (fonte primária quando houver; lidas 13/12/2026)
| Programa | Comissão | Recorrência | Notas | Certeza |
|---|---|---|---|---|
| **HubSpot** | 30% | mensal, até 12 meses | Impact; cookie 180 d; sem mínimo de vendas | alta (FAQ oficial) |
| **Make** | 35% | 12 meses | pagamento Wise; antes exigia 3 clientes para 1º pagamento | alta (página oficial) |
| **n8n** | 30% | 12 meses | só n8n Cloud (self-host não paga); PartnerStack | alta (página oficial) |
| **ElevenLabs** | 22% (Business 11%) | 12 meses | PartnerStack; paga no 3º mês | alta (página oficial) |
| **Shopify** | até US$ 150 por indicação | única | valor por país do lojista | média |
| **Hostinger** | 40–60% por venda (3ºs) | única | cookie 30 d (oficial); % não está na FAQ oficial | média |
| Notion | até US$ 50 + 20% do 1º ano | 1 ano | **não aceita novos afiliados** | alta |
| Canva | — | — | programa encerrado em 31/01/2024; só "Canvassador", fechado | alta |
| Anthropic/Claude | — | — | **sem afiliado para criador**; só parceiro enterprise | alta |
| ChatGPT, Gemini | — | — | sem programa público de afiliado ao consumidor (Hipótese, não buscado a fundo) | baixa |

[I] **O dinheiro de afiliado está em B2B/no-code e infraestrutura** (HubSpot, Make, n8n Cloud, ElevenLabs, hospedagem), não na onda de IA. A ponte: **vídeos de Claude que terminam numa ferramenta que paga** ("build a website with Claude Code and publish it" → hospedagem; "Claude + Make/n8n" → automação).

### 5.2 RPM
- [O, fonte média] AIR Media-Tech (300 canais, mai/25–mai/26): RPM mediano geral US$ 2,30; **Educação & Ciência US$ 10,22** (P25–P75 2,31–19,50) (`pesquisa/monetiza-2026-12-11/COLETA-canais.md` §4).
- [relato de blog, fonte baixa] vidIQ/fluxnote: software/SaaS **US$ 8–20**, B2B US$ 15–45; tech geral 5–18.
- Por idioma (CPM de anunciante, ordem de grandeza): EUA 14,67; Espanha ~5,6; México ~1,8; pt-BR ~1,6.
- **Premissa usada: en US$ 5–10** de RPM (conservadora, entre a mediana geral e os blogs). es US$ 1,5–3; pt US$ 0,8–1,5.

### 5.3 Conta de um vencedor típico (en) · tudo **Hipótese** salvo onde marcado
Base [O]: o HubSpot da Thalita fez 56 mil views em ~8,5 meses (≈ **6,6 mil/mês**); o Airtable da Automation Helpers, 41 mil em ~8 meses (≈ 5 mil/mês).
- **AdSense** (só depois do YPP): 6 mil views × US$ 5–10 = **US$ 30–60/mês**.
- **Afiliado** (vale desde o 1º dia): 6 mil views × 1–2% clicam × 2–4% assinam = **1,2–4,8 assinaturas/mês**. HubSpot Starter (~US$ 20/mês, preço não conferido) × 30% × até 12 meses ≈ US$ 6/mês por assinante, acumulando. Hostinger: ~US$ 20–40 por venda (Hipótese sobre ticket).
  → ordem de grandeza **US$ 25–150/mês por vídeo vencedor** no 1º ano, somando as duas fontes.
- Vídeo comum do canal pequeno (mediana): centenas de views → ~US$ 0–5/mês.
- **Conclusão honesta:** é renda de cauda longa que só vira algo com **dezenas de vídeos** e alguns vencedores; nenhum número aqui sustenta "renda passiva rápida".

---

## 6. Riscos
| Risco | Política / fato | Mitigação |
|---|---|---|
| **Conteúdo inautêntico / produzido em massa** | YPP, atualização de 15/07/2025: "mass-produced and repetitious content" (narrações com diferenças superficiais) não monetiza | cada vídeo ensina algo diferente, gravação real da tela, roteiro próprio; nunca molde idêntico em série |
| **Voz sintética** | não exige declaração se não imita pessoa real (`conhecimento/politicas-youtube.md`); o Rodrigo marca "Uso de IA" no Studio | voz Fish própria do canal; nunca clonar criador |
| **Sem rosto num nicho de rosto** | 83% das thumbs vencedoras com rosto [O] | thumb de logo + 2–3 palavras + promessa de tempo; testar A/B; aceitar CTR menor |
| **Desatualização** | interface muda (IA em semanas) | ano no título, refação anual, data de gravação na descrição |
| **Erro de passo a passo** | tutorial errado = dislike e comentário "doesn't work" | QA humano curto (Rodrigo assiste em 2×) ou 2º agente seguindo os passos |
| **Contas nas ferramentas** | SaaS exige conta; automação pode violar termos e levar banimento | contas próprias do canal, uso humano-plausível, sem raspar; nada de conta pessoal do Rodrigo |
| **Uso de marca** | logo na thumb é uso nominativo comum; não sugerir parceria oficial (Hipótese jurídica, certeza média) | "Tutorial", nunca "Official"; seguir guia de marca da ferramenta |
| **Divulgação de afiliado** | FTC (EUA) exige aviso claro; YouTube pede marcar "promoção paga" só em patrocínio | linha "Affiliate links, I may earn a commission" no topo da descrição |
| **Navegador logado** | regra do Rodrigo: nada de navegador logado na VPS para YouTube | contas das ferramentas são outra coisa, mas é **decisão dele** |

---

## 7. Como a fábrica faria

**Gravação** [I, certeza média; nada testado]:
- **VPS**: Chromium sob Xvfb 1920×1080 + `ffmpeg x11grab` a 30 fps (cursor real visível) ou Playwright `recordVideo` (webm; precisa definir `size` 1920×1080; **não mostra cursor**, tem de injetar um cursor em DOM). Ações roteirizadas (script Playwright gerado pelo agente a partir do roteiro) → regravável. 2 vCPU: gravar 1080p30 de 5–10 min por vez é viável; render final no Runpod.
- **Mac do Rodrigo**: Chrome via CDP (o túnel já usado no upload) + `Page.startScreencast` ou gravação do macOS. Melhor qualidade e contas já abertas, mas depende do Mac ligado.
- **Pós (Remotion)**: zoom automático nos cliques (coordenadas do script), realce do cursor, legendas, cartões de capítulo, narração Fish sincronizada por passo.
- **Pipeline muda**: sai `imagens` (exceto thumb); entra `gravacao` (script de ações + takes + checagem de que cada passo funcionou) entre storyboard e voz; o storyboard vira lista de passos com tempo.

**Custo por vídeo (en, 20–25 min)** [I]: voz Fish ~US$ 1; thumb Codex US$ 0; render Runpod ~US$ 0,10–0,20; Claude Max (fixo). **≈ US$ 1,5 (~R$ 8)**, mais a assinatura de alguma ferramenta quando o plano grátis não bastar (ex.: ElevenLabs Starter, Claude Pro ~US$ 20/mês: Hipótese de preço).

**O que o Rodrigo precisa decidir:**
1. **TESTAR ou não** (5 vídeos en).
2. **Onde gravar**: VPS (autônomo, sem cursor nativo no Playwright) × Mac dele (melhor, depende dele).
3. **Contas**: criar e-mail/contas dedicadas ao canal (HubSpot free, Make free, n8n Cloud trial, ElevenLabs, Claude) e **se libera navegador logado nessas ferramentas na VPS**.
4. **Inscrição nos afiliados** (HubSpot/Impact, Make, n8n e ElevenLabs/PartnerStack, Hostinger) em nome dele.
5. **Rosto/voz**: faceless com voz Fish (padrão da fábrica) ou alguma presença humana (a prova de mercado favorece rosto).
6. Nome e criação do canal.

---

## 8. Plano TESTAR

### 8.1 Cinco primeiros vídeos (en)
| # | Título | Thumb (≤ 3 palavras + logo) | Ferramenta | Afiliado | Evidência |
|---|---|---|---|---|---|
| 1 | HubSpot CRM Tutorial for Beginners 2026 (Step-by-Step) | logo HubSpot + "FREE CRM" | HubSpot | 30% × 12 m | JmQkw862ob4, 56 mil, **113×**, canal de 6,2 mil |
| 2 | Build a Website with Claude Code and Put It Online (Beginner Guide) | logo Claude + "LIVE WEBSITE" | Claude Code + hospedagem | Hostinger 40–60% | VMvZuhcDdnw 1,39 mi 113×; snErQUyqwCU 1,02 mi 83×; Claude +935% |
| 3 | Make.com Tutorial for Beginners 2026: Your First AI Automation | logo Make + "FIRST AUTOMATION" | Make | 35% × 12 m | SF4_gbjsWTI 14,7 mil 89,5× (es); Er0kt2jKyaU 13,4×; en 5 venc / 0 flop |
| 4 | Airtable Tutorial for Beginners: Build a Client Tracker in 15 Minutes | logo Airtable + "15 MINUTES" | Airtable | a verificar (Hipótese) | SRirPYXg8JY 41 mil **43,9×**, canal de 39 mil; 10 venc / 4 flop |
| 5 | ElevenLabs Tutorial 2026: Realistic AI Voiceovers Step by Step | logo ElevenLabs + "AI VOICE" | ElevenLabs | 22% × 12 m | en 11 venc (mediana 41 mil); EUA +440% (baixa certeza) |

Reserva (crescimento, sem afiliado): "Claude Cowork Tutorial for Beginners" (Breakout no Trends) e "How to Get Your Claude API Key (and What It Costs)" (padrão e7guIf65l3A 13,7× / YM1P3Mt31p4 40,5×).
Fora por ora: n8n puro (16% de vencedores, busca −41%), Notion (afiliado fechado, −33%), Canva (sem afiliado).

### 8.2 Fase 1 · amostra antes de gastar (≤ US$ 0,50)
1. 1 trecho de **90 s** gravado na VPS (Xvfb + ffmpeg) de uma tela **sem login** (ex.: o passo de escolher plano e domínio na página pública de uma hospedagem, do vídeo 2), com zoom nos cliques e voz Fish en.
2. 1 thumb no padrão "logo + 2–3 palavras".
3. O Rodrigo assiste e decide: qualidade ok → fase 2 (vídeo 1 completo); senão, gravação no Mac.

### 8.3 Critério de mudança (após 5 vídeos e 30 dias do 5º)
- **INVESTIR** se: 1 vídeo ≥ 5 mil views **ou** mediana ≥ 1 mil, **e** ≥ 1 conversão de afiliado.
- **DESCARTAR** se: mediana < 300 views e zero cliques no link (painel do afiliado).
- Entre os dois: mais 5 vídeos com thumb ajustada.

---

## Auto-filtro (cortado)
- Promessas de "renda passiva com afiliado" e "US$ 10 mil/mês" de blogs: sem fonte, cortadas.
- RPM de US$ 15–45 "B2B" (blog SEO): citado só como teto improvável, não usado na conta.
- Comissão de Canva (15–80%) e Notion (50%) de diretórios: desatualizadas pelas páginas oficiais.
- "Cookie de 90 dias" de ElevenLabs e n8n: não está nos termos oficiais.
- Ideia de gravar com contas pessoais do Rodrigo ou automatizar cadastro em massa: fere termos das ferramentas, cortada.
- Clonar/traduzir os vídeos do Metics Media: fere a regra da fábrica (forma modelada, conteúdo nosso) e o próprio Metics ES mostra que não rende.

## Fontes (web, 13/12/2026)
- HubSpot afiliados: [FAQ](https://hubspot.com/partners/affiliates/resource-center/frequently-asked-questions), [relançamento](https://www.hubspot.com/company-news/hubspot-launches-its-revamped-affiliate-program)
- Make: [help.make.com/affiliate-program](https://help.make.com/affiliate-program), [make.com/affiliate](https://www.make.com/affiliate)
- n8n: [n8n.io/affiliates](https://n8n.io/affiliates)
- ElevenLabs: [elevenlabs.io/affiliates](https://elevenlabs.io:443/affiliates), [guia](https://elevenlabs.io/affiliate-partner-guide)
- Shopify: [help.shopify.com/affiliates/earnings](https://help.shopify.com/affiliates/earnings)
- Hostinger: [FAQ](https://hostinger.com/affiliates/faqs), [HostAdvice](https://hostadvice.com/blog/monetization/affiliate-marketing/hostinger-affiliate-program-review/) (3º)
- Notion: [notion.com/affiliates](https://www.notion.com/affiliates)
- Canva: [ajuda Canva](https://www.canva.com/en_in/help/canva-affiliate-marketing-program/)
- Anthropic: [anthropic.com/referral](https://www.anthropic.com/referral)
- RPM: [vidIQ](https://www.vidiq.com/blog/post/most-profitable-youtube-niches), [fluxnote](https://fluxnote.io/guides/youtube-rpm-tech-niche-2026) (relatos); AIR Media-Tech via `pesquisa/monetiza-2026-12-11/`
- Inautêntico (jul/2025): [Search Engine Journal](https://www.searchenginejournal.com/youtube-targets-mass-produced-content-in-monetization-update/550337/), [Social Media Today](https://www.socialmediatoday.com/news/youtube-clarifies-monetization-update-inauthentic-repeated-content/752892/)
