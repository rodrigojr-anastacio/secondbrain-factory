# COLETA: autonomia dos agentes no YouTube (upload, Studio, IP, navegador)

Coleta de 10/12/2026 (Sonnet, `--motor api`), sem conclusões. Certeza: **alta** = doc oficial lida hoje; **média** = fonte secundária consistente ou doc oficial indireta; **baixa** = vendor/relato/uma fonte só. Nenhum login, nenhuma chamada de API do YouTube, nenhuma compra; tokens não foram lidos (só existência).

## 0. O que já existe na casa (conferido no repo)
- Tokens OAuth em `~/.segredos/youtube/tokens/`: `come-again, dossie-es, em-relevo, historia-ptbr, lotr-fr, lugares-guerra-en, rodrigo-pessoal` (.json). **Não há token de `sensitive-en`** (canal novo). Alta.
- `tools/auth.py` pede só **`youtube.readonly` + `yt-analytics.readonly`** (`tools/auth.py:14-17`). Upload exigiria **novo consentimento** com escopo `youtube.upload` (ou `youtube`/`youtube.force-ssl`) por canal: o Rodrigo refaz o login. Alta.
- `tools/reporting.py` já grava **impressões e CTR por vídeo/dia** via Reporting API (`channel_reach_basic_a1`, `channel_reach_combined_a1`, `channel_traffic_source_a3`). `tools/report.py`/`analytics_completo.py` cobrem Analytics API. Alta (código).
- Acesso ao YouTube como usuário: WARP `socks5://127.0.0.1:40000`; Rodrigo acessa a VPS do Mac por Tailscale (brief + AGENTS.md).
- Pesquisa anterior da casa: `pesquisa/entrega-youtube-2026-11/notas-comunidade.md` marca "IP/VPN/proxy no upload muda o alcance" como **mito** (fonte [Vidpros 07/02/2026](https://vidpros.com/upload-location-matters/); sem teste controlado; certeza média).

## 1. Upload pela YouTube Data API v3

### 1.1 Cota de `videos.insert` (a doc se contradiz; a versão atual é a barata)
| Fato | Fonte | Certeza |
|---|---|---|
| `videos.insert` usa **bucket dedicado "Video Uploads": 1 unidade por chamada, padrão 100 uploads/dia e 100/min por projeto**. Doc atualizada em 03/12/2026 | [videos.insert](https://developers.google.com/youtube/v3/docs/videos/insert) (lida 10/12/2026) | alta |
| Cota padrão por projeto: **100 `search.list` + 100 `videos.insert` + 10.000 unidades/dia para todo o resto**; reseta à meia-noite PT | [Quota Calculator](https://developers.google.com/youtube/v3/determine_quota_cost) e [Quota and Compliance Audits](https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits) (atualizada 23/11/2026) | alta |
| Histórico: **01/06/2026** a API passou a cota "granular" (buckets separados para `videos.insert` e `search.list`); **03/06/2026** nasceu `videos.batchGetStats` (1 un., bucket próprio, 10.000/dia) | [Revision history](https://developers.google.com/youtube/v3/revision_history) | alta |
| Segundo um blog de vendor, em **04/12/2025** o custo caiu de ~1.600 para ~100 unidades antes de virar bucket próprio | [Octo Browser, 27/08/2026](https://blog.octobrowser.net/bulk-youtube-video-uploads-data-api-quotas-and-studio-automation) | baixa (vendor) |
| A tabela da página "Quota Calculator" ainda tem, em versões em cache/outros idiomas, o número antigo 1.600; confira no Console GCP > Cotas do projeto yt-vps-keys (**não conferido: exigiria login**) | resultados de busca (várias línguas de developers.google.com); Octo diz o mesmo | média |
| Erro distinto de cota: **limite diário de uploads do CANAL** (`uploadLimitExceeded`, 400), não documentado em número; observação de comunidade ~10–20 vídeos/dia p/ canal novo, até ~100 p/ antigo; vale para web, app e API | [Octo, 27/08/2026](https://blog.octobrowser.net/bulk-youtube-video-uploads-data-api-quotas-and-studio-automation) | baixa |

### 1.2 Auditoria / "upload trava como privado"
| Fato | Fonte | Certeza |
|---|---|---|
| **Revertido em 02/11/2026:** vídeos de `videos.insert` de projetos **não verificados não ficam mais restritos a privado**; revoga a política de 28/07/2020. Sem `privacyStatus`, o padrão é **público** (alguns uploads podem cair em privado por configuração da conta do criador) | [Revision history](https://developers.google.com/youtube/v3/revision_history) (entrada de 02/11/2026) | alta |
| A guia de auditoria confirma: "não é preciso auditoria para subir públicos ou não listados dentro da cota padrão" | [Quota and Compliance Audits](https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits) (23/11/2026) | alta |
| Fontes de agosto/2026 ainda descrevem o bloqueio ("travado em privado, sem apelação, só reenviando por cliente auditado"): **estão desatualizadas** frente à entrada de 02/11 | [Octo, 27/08/2026](https://blog.octobrowser.net/bulk-youtube-video-uploads-data-api-quotas-and-studio-automation); [codewords.ai](https://www.codewords.ai/blog/automatic-youtube-uploader.md) (s/d) | média (conflito explicado pela data) |
| **Auditoria** continua necessária só para **aumentar cota** além do padrão: formulário "YouTube API Services - Audit and Quota Extension Form"; há formulários de apelação, auditoria periódica e mudança de controle. **Prazo não documentado** ("entrarão em contato assim que possível"); relato isolado de resubmissão em 02/12/2026 sem resposta | [guia](https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits); [fórum, relato](https://discuss.google.dev/t/youtube-data-api-quota-extension-stuck-no-response-after-compliance-fixes-resubmission-and-follow-ups/421297) | alta (regra) / baixa (prazo) |
| Cota é **por projeto**, não por usuário/canal: os 6–15 canais dividem o mesmo bucket | [Google Cloud Dev group, 2021](https://groups.google.com/g/google-cloud-dev/c/R_2wdYQj7Sw) + docs acima | média |
| Os Termos da API/Developer Policies se aplicam mesmo sem auditoria (uso próprio, contas próprias) | [YouTube API Services ToS](https://developers.google.com/youtube/terms/api-services-terms-of-service) (**não lido em detalhe**) | baixa (a verificar) |

### 1.3 Métodos acessórios (cota do pool de 10.000/dia)
| Método | Custo | Escopo / observação | Fonte | Certeza |
|---|---|---|---|---|
| `thumbnails.set` | **50** | `youtube`, `youtube.force-ssl`, `youtube.upload` ou `youtubepartner`; JPEG/PNG até 50 MiB (2 MiB em categoria Movies); desde 03/11/2026 aceita Shorts (após o processamento) | [thumbnails.set](https://developers.google.com/youtube/v3/docs/thumbnails/set), [Revision history](https://developers.google.com/youtube/v3/revision_history) | alta |
| `thumbnails.set` e **conta verificada** | A API não cita; a Central de Ajuda diz que **verificação por telefone libera miniaturas personalizadas e uploads > 15 min** (recursos intermediários/avançados) | [Recursos intermediários e avançados](https://support.google.com/youtube/answer/9891124); [vidIQ](https://vidiq.com/blog/post/how-to-verify-youtube-channel-2019/) | média (nossos canais: `longUploadsStatus=allowed` em `pesquisa/entrega-youtube-2026-11/diagnostico-canais.md`) |
| `videos.update` | 50 | muda título/descrição/status; `publishAt` | [Quota Calculator](https://developers.google.com/youtube/v3/determine_quota_cost) | alta |
| `captions.insert` | **400** (update 450) | escopo `youtube.force-ssl` | [Quota Calculator](https://developers.google.com/youtube/v3/determine_quota_cost) | alta |
| `playlistItems.insert` / `playlists.insert` | 50 / 50 | | idem | alta |
| `videos.list` / leituras | 1 | | idem | alta |

### 1.4 Campos de `status`/`snippet` no `videos.insert`
- Nenhuma propriedade do corpo é obrigatória; título padrão = header Slug ou "unknown"; `privacyStatus` padrão **público**; arquivo até 256 GiB; upload resumível; partes graváveis: `snippet`, `status`, `localizations`, `recordingDetails`, `brandPartner`, `paidProductPlacementDetails`. Alta. [videos.insert](https://developers.google.com/youtube/v3/docs/videos/insert)
- `status.privacyStatus` (public/unlisted/private). `status.publishAt` (ISO 8601): **só se o vídeo está `private` e nunca foi publicado**; em `videos.update` é preciso mandar também `privacyStatus=private`; data no passado publica na hora. Alta. [recurso videos](https://developers.google.com/youtube/v3/docs/videos)
- `status.selfDeclaredMadeForKids` (boolean) existe; a doc diz que `madeForKids`/`selfDeclaredMadeForKids` só são atualizados se enviados. Alta. [Revision history, 15/10/2026](https://developers.google.com/youtube/v3/revision_history)
- **`status.containsSyntheticMedia`** (boolean): declaração de conteúdo alterado/sintético, aceita em `videos.insert` e `videos.update` (desde 2024); o valor não volta em `videos.list`, só na resposta de escrita. Alta. [recurso videos](https://developers.google.com/youtube/v3/docs/videos) e [Revision history](https://developers.google.com/youtube/v3/revision_history)
- `snippet.defaultLanguage`, `snippet.defaultAudioLanguage`, `snippet.categoryId`, `snippet.tags`, `localizations` (títulos/descrições traduzidos) são graváveis. Alta. [recurso videos](https://developers.google.com/youtube/v3/docs/videos)
- `notifySubscribers` (padrão true) é parâmetro de query. Alta.

### 1.5 Conta de cota para 6–15 canais × 4 vídeos/semana
Aritmética minha sobre os números acima (não é fato de fonte): 24–60 vídeos/semana = no máx. ~9/dia ⇒ bucket de upload 100/dia sobra. Por vídeo: insert (bucket próprio) + thumbnails.set 50 + videos.update 50 + playlistItems 50 + captions.insert 400 (opcional) ≈ 150–550 un. do pool de 10.000 ⇒ ≤ ~5.000/dia no pior caso; leituras de métricas competem pelo mesmo pool (já usamos até ~645 un. numa pesquisa, per `casos-hit.md`). Certeza: média (depende de confirmar a cota real no Console).

## 2. O que só o Studio faz (sem API)
- **"Testar e comparar"/A/B de título e miniatura**: até 3 variações; só **desktop pelo Studio**; exige recursos avançados; não vale p/ Shorts, estreias/lives agendadas, "feito para crianças", conteúdo adulto ou vídeo **privado**; teste começa ao publicar; vencedor = **maior tempo de exibição (watch time share)**; resultados em Analytics > aba Alcance > "Gerenciar teste"; dura dias a ~2 semanas; trocar título/miniatura no meio **cancela** o teste; pode haver grupo de controle. [Central de Ajuda 16391400](https://support.google.com/youtube/answer/16391400) e [13861714](https://support.google.com/youtube/answer/13861714) (lidas 10/12/2026). Alta.
- **Nenhuma menção a API** para criar/ler o teste nas páginas de ajuda nem na doc do `videos`/Analytics que li; busca por "API test and compare" não achou nada. Ausência de evidência: **média** (não varri o changelog inteiro do Analytics API).
- CTR/impressões **por variante** do teste: só no Studio (aba Alcance). Já o CTR agregado do vídeo vem pela Reporting API com 1–2 dias de atraso (nosso `reporting.py`). Média.
- Outros itens só do Studio (não verificados um a um nesta coleta): configurar monetização/anúncios, cartões/telas finais (não há método no `videos`/`channels` para isso nas tabelas de cota), pesquisa de público. Baixa: confirmar na análise se algum importa.

## 3. Automação de navegador no Studio: regras e relatos
| Fato | Fonte | Certeza |
|---|---|---|
| Termos do YouTube (vigência 05/01/2022): proíbem **"acessar o Serviço por meios automatizados (robôs, botnets, scrapers)" exceto buscadores (robots.txt) ou com permissão prévia por escrito do YouTube** | [YouTube ToS](https://www.youtube.com/t/terms) (lido 10/12/2026) | alta |
| Google Account: pode **bloquear login de navegadores "controlados por automação de software em vez de humano"**, sem JS, com extensões inseguras ou embutidos em outro app | [Ajuda Conta Google 7675428](https://support.google.com/accounts/answer/7675428) (lida 10/12/2026) | alta |
| 2020: Google bloqueia login em navegadores sem suporte a "automatizar teclas/cliques", especialmente login automático | [Google Developers Blog](https://developers.googleblog.com/guidance-to-developers-affected-by-our-effort-to-block-less-secure-browsers-and-applications/) | média (não lido na íntegra) |
| Relato técnico: browsers lançados por Playwright/Selenium/Puppeteer expõem flags de automação; contorno de comunidade = abrir Chrome normal com `--user-data-dir` dedicado, logar **à mão uma vez** e só então anexar por `connectOverCDP` | [troubleshooting logged-in-google-chrome-skill](https://sunwood-ai-labs.github.io/logged-in-google-chrome-skill/guide/troubleshooting); [Medium](https://adequatica.medium.com/google-authentication-with-playwright-8233b207b71a) | baixa (comunidade) |
| Nov/2026: Google suspendeu a conta de um desenvolvedor por "múltiplas contas/bots" e reconheceu **falso positivo automático**; vai ampliar recuperação por SMS | [Digital Trends](https://www.digitaltrends.com/computing/google-thought-this-developer-was-a-bot-then-it-locked-him-out-of-everything/) | média (jornalismo, 1 caso) |
| Conta Google desativada derruba **todos** os serviços (Studio, login social) | [Ajuda YouTube](https://support.google.com/youtube/answer/9891124) / resultados da busca | média |
| Vendors (IPFoxy, GoLogin, Cyberyozh etc.) dizem que mudança brusca de IP/região, datacenter, extensões de proxy e fingerprint inconsistente (fuso/idioma × IP) disparam verificação; "Google liga contas por fingerprint, cookies, Client Hints e IP" | [IPFoxy](https://dev.to/ipfoxy/how-to-fix-youtube-login-errors-2026-troubleshooting-guide-1n5e); [GoLogin](https://gologin.com/blog/youtube-account-suspended-or-banned/) | **baixa (todos vendem proxy/antidetect)** |
| **Não achei** doc oficial do Google/YouTube sobre IP de datacenter ou proxy em contas de criador | buscas 10/12/2026 | média (ausência) |

## 4. Opções de IP e "identidade" do navegador
**Contexto:** o upload e o gerenciamento por **API/OAuth não passam por "login de navegador"** e não dependem do IP residencial para autenticar (token refresh) — fato estrutural da API [OAuth](https://developers.google.com/youtube/v3/guides/authentication) (**não lido hoje**; média). O problema de IP só aparece se usarmos o Studio no navegador (login, A/B).

### 4.1 Proxy residencial / ISP estático (preços de comparativos 2026; **confirmar nas páginas dos fornecedores**, que não renderizam sem JS)
| Opção | Preço relatado | Fonte | Certeza |
|---|---|---|---|
| IPRoyal ISP estático | ~US$ 2,70/IP em plano de 30 dias; 24 h a partir de US$ 1,80; 90 dias ~US$ 2,40/IP; residencial rotativo ~US$ 7,35/GB | [AIMultiple](https://aimultiple.com/isp-proxies), [PCTechMag](https://pctechmag.com/2026/12/10-best-proxy-providers-in-2027-prices-pros-and-cons-compared/) | baixa/média |
| Decodo (ex-Smartproxy) | ~US$ 0,27/IP "pay per IP" ou US$ 1,30/GB; pacote mínimo dedicado US$ 9,99 por 3 IPs | [Decodo blog](https://decodo.com/blog/best-isp-proxy-providers), AIMultiple | baixa |
| Bright Data ISP | ~US$ 1,80/IP compartilhado, US$ 3,50/IP dedicado (mín. ~10 IPs); residencial US$ 4–8/GB; "fair use" 100 GB/mês por IP | AIMultiple, PCTechMag | baixa |
| Rotativo × estático | rotativo troca de IP a cada sessão (ruim para sessão Google logada, segundo vendors); estático/ISP mantém 1 IP por conta | [IPFoxy](https://dev.to/ipfoxy/how-to-fix-youtube-login-errors-2026-troubleshooting-guide-1n5e) | baixa |

### 4.2 VPN comercial
- Faixas de IP de VPN/datacenter são compartilhadas e figuram em listas de bloqueio; o próprio YouTube mostra "VPN/proxy detectado" em alguns casos. Fonte: vendors ([Cyberyozh](https://app.cyberyozh.com/blog/youtube-vpn-proxy-detected/), [RapidSeedbox](https://www.rapidseedbox.com/youtube-proxy)); relato de que proxy/VPN compartilhado com spammers pode disparar verificação (anedota na pesquisa de 11/2026). **Baixa**. Nenhuma fonte oficial.

### 4.3 Navegadores antidetect (uso: multi-contas com fingerprint isolado)
| Produto | Preço relatado (2026) | API | Fonte | Certeza |
|---|---|---|---|---|
| AdsPower | ~US$ 9/mês p/ 10 perfis (Base); outro comparativo cita ~€ 79/mês p/ 100 perfis; plano grátis com poucos perfis | **Local API** (abre perfil e expõe CDP); disponibilidade no grátis é ambígua (ajuda de 20/03/2026 vs tabela de preços) | [Barchart/AdsPower](https://www.barchart.com/story/news/92277/adspower-vs-multilogin-what-is-the-difference-2026-comparison-for-pros), [Proxyway](https://proxyway.com/best/antidetect-browsers), dataimpulse | baixa/média |
| Multilogin | ~US$ 11/mês p/ 10 perfis; ~US$ 40/mês p/ 100 (um comparativo); sem plano grátis | API em todos os planos pagos, via código | multilogin-labs.github.io (vendor), Barchart | baixa |
| GoLogin | ~US$ 49/mês p/ 100 perfis (review antigo da Oxylabs); grátis sem API/equipe | REST API (300–1.200 req/min) em planos pagos | [Oxylabs](https://oxylabs.io/blog/gologin-vs-adspower) | baixa |
| Octo Browser | assinatura; cupom 30%; Local API p/ perfis persistentes via CDP + rebrowser-puppeteer | CDP | [Octo, 27/08/2026](https://blog.octobrowser.net/bulk-youtube-video-uploads-data-api-quotas-and-studio-automation) | baixa (vendor) |
| Dolphin{anty} | não coletado | | | — |
- **Para que servem:** isolar fingerprint/cookies/proxy por perfil para operar **muitas contas sem ligação**. O foco de marketing é multi-accounting (inclusive o artigo de upload citado acima fala em evitar que o YouTube "ligue" 20 contas). Contas próprias e legítimas **não** precisam desse isolamento; não achei fonte oficial que diga que antidetect seja proibido nem que proteja de punição. Média (ausência).
- **Risco declarado pelas próprias fontes:** automação de login segue vedada pelos Termos/Google (seção 3); perfil antidetect não muda isso.

### 4.4 Navegador numa máquina em casa (IP residencial do Rodrigo), controlado pela VPS via Tailscale
| Fato | Fonte | Certeza |
|---|---|---|
| **Tailscale exit node**: um Mac/mini-PC em casa anuncia-se como exit node; a VPS escolhe-o (`tailscale set --exit-node=...`) e todo o tráfego público dela sai pelo IP da casa. **Mas isso muda o tráfego inteiro da VPS** (incl. SSH não, que é tailnet; atenção a rotas/ACL `autogroup:internet`) — ver regra da casa "nunca WARP em modo túnel"; **checar se o mesmo risco vale** antes de qualquer teste | [Tailscale exit nodes](https://tailscale.com/kb/1103/exit-nodes), [SSD Nodes](https://www.ssdnodes.com/learn/tailscale-exit-node-vps), [fórum Tailscale](https://forum.tailscale.com/t/cannot-access-locally-hosted-webserver-through-exit-node-public-ip-on-vps/2382) | média |
| Alternativa mais cirúrgica (**não pesquisada em fonte**): proxy SOCKS/`ssh -D` na máquina de casa só para o navegador; mesmo efeito de IP sem mexer nas rotas da VPS | — | — (a analisar) |
| Exige a máquina **ligada, acordada e online** (Mac dormindo quebra o caminho); consome upload da casa; vale regra do provedor (ISP) | fórum Tailscale / guias acima | média |
| Chrome ≥ 136 **ignora `--remote-debugging-port` no perfil padrão**; exige `--user-data-dir` diferente (cria perfil à parte, com outra chave de criptografia); recomenda **Chrome for Testing** para automação | [Chrome Developers, 17/03/2025](https://developer.chrome.com/blog/remote-debugging-port) | alta |
| Perfil logado dedicado: logar à mão uma vez nesse `user-data-dir`, depois anexar por CDP (`connectOverCDP`); relatos de que Chrome 146 trouxe `autoConnect` com aviso de permissão (post de blog) | [dev.to](https://dev.to/minatoplanb/chrome-146-finally-lets-ai-control-your-real-browser-google-oauth-included-28b7); sunwood troubleshooting | baixa |
| Porta CDP exposta na rede é controle total da conta; manter só em localhost/tailnet | [Chrome blog](https://developer.chrome.com/blog/remote-debugging-port) (motivação do bloqueio) | média |

### 4.5 Um IP para vários canais/contas
- Um login Google gerencia **vários canais de marca sem sair** (suportado). [Gerenciar canais](https://support.google.com/youtube/answer/4642409). Alta.
- **Não achei política oficial sobre IP compartilhado entre canais.** Política de canais relacionados: canais ligados a um infrator reincidente podem ser penalizados (diretrizes de contas). Alta para a regra de punição por vínculo; **sem fonte de que o IP, sozinho, vincule**. Relato de fórum (BHW): "não é problema por si só" sem isolamento de sessão/UA; vendors dizem o contrário. **Baixa**.
- A verificação por telefone tem limite por número/ano segundo post de comunidade (não oficial): **ignorar** salvo confirmação. Baixa.
- Nota de método: a mesma busca trouxe guias para burlar verificação de telefone/contas em massa; **não foram usados**.

## 5. Ferramentas e agentes de navegador
| Ferramenta | Viável headless na VPS? | Observações | Fonte | Certeza |
|---|---|---|---|---|
| Playwright com `launchPersistentContext` (perfil persistente) | Sim tecnicamente, mas login Google automatizado é bloqueado/sinalizado; melhor logar com humano uma vez | flags de automação vazam; pacotes "stealth" muitas vezes sem manutenção | [Medium](https://adequatica.medium.com/google-authentication-with-playwright-8233b207b71a), Google 7675428 | média |
| Chrome DevTools Protocol remoto | Sim (Chrome for Testing/perfil separado); a máquina com o perfil pode ser **headful** | seção 4.4 | Chrome blog | alta (regra de flag) |
| Browser Use | Não pesquisado a fundo (docs só tinham JS); biblioteca Python de agente sobre Playwright/CDP, com opção cloud | — | [docs](https://docs.browser-use.com/) | **não coletado** |
| Claude in Chrome (extensão) | **Não headless**: roda no **Chrome do usuário** onde já está logado; não suporta outros Chromium nem mobile; pede permissão antes de "ações de risco como publicar"; Enterprise desabilitado por padrão; plano exigido: fontes divergem (Max na fila de espera × "todos os modelos") | [claude.com/claude-for-chrome](https://claude.com/claude-for-chrome), [Anthropic](https://www.anthropic.com/news/claude-for-chrome), [suporte](https://support.claude.com/en/articles/12012173) | média |
| Computer use (API) | Precisa de uma tela (VM/VNC); não coletado em detalhe | — | **não coletado** |
| Selectors do Studio: IDs estáveis (`#next-button`, `tp-yt-paper-radio-button[name="PUBLIC"]`…); classes geradas mudam | [Octo, 27/08/2026](https://blog.octobrowser.net/bulk-youtube-video-uploads-data-api-quotas-and-studio-automation) | baixa |

## 6. Métricas: coberto × só Studio
- **Coberto (nosso código, alta):** snapshots diários de canal/vídeo (`report.py`), Analytics completo por vídeo/dia (retenção, tráfego, público: `analytics_completo.py`), impressões e CTR por vídeo/dia + origem de tráfego pela **Reporting API** com 1–2 dias de atraso (`reporting.py`).
- **Doc:** os reach reports (impressões de miniatura e CTR) são "bulk" (Reporting API), com `video_thumbnail_impressions` e `video_thumbnail_impressions_ctr`. [Analytics API overview](https://developers.google.com/youtube/analytics/api), [Reporting channel reports](https://developers.google.com/youtube/reporting/v1/reports/channel_reports). Média (resumo de busca; confirmado pelo código que já roda).
- **Não vem da API (média):** CTR **em tempo real**; resultado do **A/B por variante** (watch time share e CTR por miniatura/título; aba Alcance); avisos de qualificação/strike (`diagnostico-canais.md` já registra que a API não mostra avisos).
- **Escopo:** `yt-analytics.readonly` + `youtube.readonly` bastam para métricas (já autorizados). O token novo de upload não substitui os atuais (consentimento incremental a verificar). Média.

## 7. Lacunas e o que a análise deve decidir/verificar
1. **Confirmar no Console GCP (yt-vps-keys) a cota real de `videos.insert`** e se o projeto está "não verificado"; a doc atual (02/11 e 03/12/2026) diz público liberado, fontes de agosto dizem privado. **Teste mais barato:** subir 1 vídeo curto `private` num canal de teste e ver o e-mail do YouTube (decisão do Rodrigo; gasta 1 unidade do bucket).
2. Escopos: refazer o OAuth por canal com `youtube.upload` (+ `youtube.force-ssl` se legendas); `sensitive-en` ainda sem token.
3. Se "Testar e comparar" for indispensável, o navegador é inevitável só para criar o teste; ler o resultado também depende do Studio.
4. Não coletado: Browser Use, computer use, Dolphin{anty}, preços lidos direto nas páginas dos fornecedores, ToS da API em detalhe, doc OAuth sobre revogação (tokens de apps em "testing" expiram em 7 dias; **verificar** se o projeto está em "produção").
5. Risco regulatório: ToS do YouTube proíbe acesso por "meios automatizados" sem permissão; a API oficial é a via autorizada. Navegador automatizado = zona cinzenta; não achei caso documentado de banimento por IP residencial vs datacenter, só relatos de vendors.
