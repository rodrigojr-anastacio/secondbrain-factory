# tutoriais de software · GOOGLE TRENDS (coleta, 13/12/2026)

Só coleta e números, sem recomendação. Coleta em 13/12/2026 (16:20–17:40 UTC), Camoufox headless **sem login**, perfil novo `trends-tutoriais`, WARP só como proxy, custo US$ 0. Método: abrir `trends.google.com/trends/explore` e guardar as respostas JSON da própria página (`widgetdata/multiline`, `relatedsearches`) em `trends/raw.tar.gz` (150 consultas, 150 OK; 429 ocasional repetido com espera; `pytrends` não estava instalado e não foi usado).

## Arquivos (`trends/`)
| Arquivo | Conteúdo |
|---|---|
| `raw.tar.gz` (pasta `raw/` com 150 JSON) | resposta bruta de cada consulta (URL, data/hora, status) |
| `series.csv` | séries semanais (índice 0–100 relativo ao maior valor **do grupo** de 5 termos) |
| `tendencias-ferramentas.csv` | por grupo/termo: média, razão à âncora, início×fim, % de variação |
| `relacionadas-bruto.csv` | consultas relacionadas "principais" e "em ascensão" (só as consultas `s_*` são do termo individual; nas de grupo o Trends só traz o 1º termo, não usar) |
| `jobs.json`, `coleta_trends.py`, `parse_trends.py`, `analise_trends.py` | como foi feito, reproduzível |

## Desenho
- 20 ferramentas em 5 grupos de 4 + **âncora fixa "Photoshop"** na mesma forma (ex.: "Photoshop tutorial"): `rel_ancora` = média do termo ÷ média da âncora no mesmo grupo (escala comum entre grupos).
- Formas: "X tutorial" (en, mundo e EUA; 12 meses e 5 anos; Web e YouTube), "how to use X" (mundo; 12m e 5y; Web e YouTube), "tutorial X" (es: Espanha e México, 12m), "como usar X" e "X tutorial" (pt, Brasil, 12m).
- Top 10 (ChatGPT, Claude, Gemini, CapCut, Canva, Excel, n8n, Notion, DaVinci Resolve, Shopify; ordem da lista-padrão do brief, sem ranking próprio na COLETA) em **consulta individual** (12m): mundo Web, mundo YouTube, EUA Web ("how to use"), Brasil Web ("como usar"), Espanha Web ("como usar") → consultas relacionadas.
- "var" = média das 8 últimas semanas ÷ média das 8 primeiras da janela de 12 meses (7/12/2025 → 13/12/2026) − 1. Certeza: números do Trends são amostrados e arredondados (inteiros); termos com índice < 3 (ex.: Zapier, Hostinger, ElevenLabs, Midjourney, ES/MX) são ruído, variação sem valor.

## Alertas de leitura (importante)
1. **Web Search: todos os "X tutorial" caem 50–100% em 12 meses**, até a âncora Photoshop (índice 34 → 4) e em todas as regiões. Queda comum a tudo = provável efeito de mudança de comportamento/medição do Google (respostas em IA), **não** perda de interesse numa ferramenta. Use o Web só em termos relativos; a leitura de tendência por ferramenta é melhor no **YouTube Search**.
2. A semana de 7/12/2025 e as semanas de fim/início de ano distorcem o "início" (pico de dezembro no Web); por isso comparei também 5 anos (abaixo).
3. "Make tutorial" e "Claude tutorial" são ambíguos (palavra comum/nome próprio); "Make" tem 4–9× a âncora por causa disso. Na busca de Claude o YouTube traz majoritariamente Claude Code/Cowork.
4. Na lista "em ascensão" da Web aparecem lixos de amostragem ("walmart near me", "lidl near me", "python programming tutorial", "machine learning algorithms"): ignorar.

## 1. Tendência por ferramenta: YouTube Search, "X tutorial", mundo, 12 meses
`rel` = vezes a âncora Photoshop (média); `var` = 8 últimas × 8 primeiras semanas. Fonte: `tendencias-ferramentas.csv` (jobs `g*_en-tutorial_WW_yt_12m`).

| Ferramenta | rel | var 12m | EUA var | Obs. |
|---|---|---|---|---|
| Claude | 1,04 | **+935%** | +592% | sobe forte (Code, Cowork, Skills, Design) |
| ChatGPT | 0,26 | **+191%** | +347% | pico em ~Nov/26 (índice 20) |
| Gemini | 0,19 | +51% | +110% | |
| ElevenLabs | 0,05 | +43% | +440% | índice < 3: baixa certeza |
| Excel | 0,78 | +30% | +103% | |
| Blender | 1,79 | +13% | +27% | |
| Shopify | 0,23 | +13% | +75% | |
| WordPress | 0,41 | −4% | +99% | |
| CapCut | 2,74 | −9% | +63% | maior volume do grupo |
| Canva | 1,07 | −10% | +43% | |
| Make | 4,21 | −3% | −31% | ambíguo |
| Hostinger | 0,12 | −11% | +140% | |
| DaVinci Resolve | 0,90 | −14% | −4% | |
| Power BI | 0,33 | −21% | +10% | |
| OBS | 0,26 | −16% | −38% | |
| Notion | 0,21 | −33% | −41% | |
| Figma | 0,36 | −35% | +15% | |
| n8n | 0,23 | −41% | −35% | queda no YT, mas em alta nas relacionadas (agentes) |
| Midjourney | 0,05 | −25% | −53% | |
| Zapier | 0,03 | −100% | — | ~0, sem dado |

Forma "how to use X", YouTube mundo 12m (var): Claude +1085%, ChatGPT +45%, Blender −4%, Gemini −22%, demais negativas (CapCut −34%, Canva −33%, Excel −20%, Notion −46%, n8n −66%).

**5 anos (Web, "X tutorial", mundo; média das últimas 52 semanas ÷ 52 anteriores):** Claude **+218%**, Make +8%, Hostinger +3%; demais negativas: Gemini −11%, WordPress −15%, CapCut −13%, Excel −21%, Blender −23%, Notion −25%, Canva −35%, ChatGPT −44%, n8n −47%, Midjourney −46%. (Séries 5y também em `series.csv`, jobs `*_5y`.) Sazonalidade: a janela de 12 meses do Web está dominada pela queda geral (alerta 1), então não separei sazonalidade de tendência; o pico de 7/12/2025 e o fim de 2026 mais baixo podem ser em parte sazonais (**Hipótese**, sem confirmação; a análise deve olhar as séries de 5 anos por mês). ChatGPT no Web teve pico secundário em maio/jun de 2026 (índice 66 na semana de 31/5). YouTube: ChatGPT sobe de set a nov/26 (pico 20 em 22/11). Detalhe por semana em `series.csv`; análise formal de sazonalidade (5 anos × mês) fica para a análise.

## 2. Outras regiões/idiomas, 12 meses (var YouTube; rel à âncora)
| Forma/região | Sobem (var) | Maiores (rel) |
|---|---|---|
| EUA "X tutorial" YT | ChatGPT +347%, Claude +592%, ElevenLabs +440%, Gemini +110%, Excel +103%, WordPress +99%, Shopify +75%, CapCut +63% | Make 9,4; Blender 3,5; CapCut 3,0; Claude 2,0 |
| Brasil "como usar X" YT | **Claude +6867%**, ChatGPT +28%, Make +60% | Claude 10,6; CapCut 6,8; Canva 5,5; Excel 4,4; Gemini 4,2; ChatGPT 4,1; OBS 4,0 |
| Brasil "X tutorial" YT | Claude +2476%, Excel +274%, Gemini +35% | CapCut 5,6; Blender 3,5; Make 3,2; Claude 2,3 |
| Brasil "como usar X" Web | **Claude +1537%**, Blender +307%, Gemini +23%, WordPress +56% | Claude 9,6; ChatGPT 7,9; Excel 7,9; Gemini 7,5; Canva 5,4 |
| Espanha "tutorial X" YT | Excel +468% (baixa certeza), Shopify +54% | Blender 5,2; Claude 4,2; CapCut 3,8; Make 3,2; DaVinci 2,4 |
| México "tutorial X" YT | Blender +71%, OBS +130% | Blender 4,4; CapCut 2,9; Make 2,5; Canva 1,6; DaVinci 1,3 |
(Tabela completa: `tendencias-ferramentas.csv`; ES/MX com muitos termos abaixo de 1 → variação de índice baixo sem valor, vazios na coluna.)

## 3. Consultas relacionadas, top 10 (mundo, 12m; "principais" / "em ascensão"; `relacionadas-bruto.csv`)
Em ascensão = % de aumento ou Breakout (>5000%). Só consultas coerentes; ruído omitido.

| Ferramenta (busca) | Em ascensão | Principais |
|---|---|---|
| Claude (YT) | claude cowork (Breakout), openclaw tutorial (Breakout), obsidian tutorial (Breakout), claude design tutorial (+850%), claude skills (+450%), claude code for beginners (+100%) | claude code tutorial 100, claude ai tutorial 55, claude cowork 11, claude skills 9 |
| Claude (Web) | claude cowork / claude cowork tutorial (Breakout) | claude code 100, claude ai tutorial 66, anthropic 46, claude api 22, claude pro 21 |
| ChatGPT (YT) | claude tutorial (+2100%), chatgpt work (+1950%), chatgpt codex / codex tutorial (+1600%), gemini ai (+850%) | ai tutorial 100, claude tutorial 35, how to use chatgpt 29, chatgpt codex 28 |
| ChatGPT (Web) | how to use chatgpt effectively (+650%), codex (+550%) | openai chatgpt 100, chatgpt ai 58, chatgpt free 32 |
| Gemini (YT/Web) | claude ai tutorial (+2850%, YT), claude tutorial (+200%, Web) | gemini ai 100, tutorial google gemini 63–96, gemini pro 19 |
| n8n (YT) | openclaw / openclaw tutorial (Breakout), claude code n8n (+3550%), n8n workflow (+250%), n8n automation (+140%) | n8n automation 100, ai agent tutorial 84, n8n workflow 58 |
| n8n (Web) | openclaw (Breakout), langgraph tutorial (+180%), n8n vs zapier (+70%) | n8n ai 100, n8n workflow 57, what is n8n 42 |
| DaVinci Resolve (YT/Web) | davinci resolve 21 (Breakout YT; +200% Web), davinci resolve training (+50%) | tutorial for beginners 100, color grading 58, fusion 39, resolve 20: 32, resolve 21: 27 |
| Excel (YT) | copilot tutorial (+60%), excel solver (+60%), excel dashboard (+50%), power automate tutorial (+50%), vlookup (+50%) | excel for beginners 100, microsoft excel 83, vlookup 39, advanced 36 |
| Excel (Web) | how to remove duplicates in excel (+2250%), excel shortcuts cheat sheet (+1400%), how to create a spreadsheet (+650%) | tutorial for excel 100, youtube excel tutorial 66, pdf 58, free 52 |
| Canva (YT/Web) | canva ai (+80%), affinity canva tutorial/affinity (+140%) YT; how to remove background in canva (+300%) Web | tutorial for beginners 100, canva video 54–98, canva ai 18–70 |
| Notion (YT/Web) | notion ai (+80%), obsidian tutorial (+50–90%), clickup (+170%), trello (+70%) | beginners 100, notion ai 65–95, template 36, calendar 27–33 |
| Shopify (YT/Web) | shopify dropshipping (+50%), shopify tutorial for beginners (+70%) Web | beginners 100, dropshipping 25, store/pricing (Web) |
| CapCut (YT) | capcut tutorial for beginners (+50%) | tutorial edit capcut 100, editing tutorial 46, capcut pro 8 |

Consultas relacionadas de Brasil e EUA/Espanha (Web, individuais) estão em `relacionadas-bruto.csv` (jobs `s_<ferramenta>_BR_web_pt`, `_US_web_en-howto`, `_ES_web_es`).

## 4. O que não saiu / limitações
- Sem "Assuntos relacionados" (widget de tópicos não veio em nenhuma resposta; só consultas).
- Relacionadas só para as 10 ferramentas e só como termo individual; Brasil/EUA/Espanha em Web apenas (YouTube só mundo). Não coletei relacionadas para 5 anos.
- Espanha+México coletados separados (não existe geo conjunto). Termos de baixo volume (índice < 3) sem variação confiável.
- Trends devolveu 429 em 2 de 150 consultas; repetidas e saíram na 2ª tentativa. Sem captcha.
- Índices são relativos (0–100 do maior ponto do grupo) e amostrados: comparar só dentro do grupo/âncora.
