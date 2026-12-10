# Autonomia dos agentes no YouTube: plano (análise)

Análise de 10/12/2026 (Opus, `--motor api`) sobre a `COLETA.md` desta pasta. Nenhum login, compra ou chamada de API; tokens não foram lidos (só a data dos arquivos). Fato-chave reconferido hoje na fonte: entrada de **02/11/2026** do [Revision history](https://developers.google.com/youtube/v3/revision_history) ("vídeos de projetos não verificados não ficam mais restritos a privado") e cota granular de **01/06/2026**.

## 1. Resumo (celular)
1. **Não precisa de VPN, proxy nem AdsPower para postar.** A API oficial do YouTube faz upload, título, descrição, thumb, legenda, playlist, agendamento e declaração de IA, sem navegador e sem problema de IP.
2. Desde 02/11/2026 o upload pela API de projeto não auditado **não trava mais em privado**; a cota padrão (100 uploads/dia + 10 mil unidades) dá para 15 canais × 4 vídeos/semana com folga. Sem auditoria.
3. Métricas já saem pela API (CTR com 1–2 dias de atraso). CTR em tempo real e o resultado do "Testar e comparar" são só Studio.
4. **Fase 1 (já, risco ~zero):** você refaz o login OAuth de cada canal com escopo de upload; o agente sobe tudo **privado e agendado**, e você tem até a hora marcada para vetar.
5. **Fase 2 (opcional):** "Testar e comparar" pelo navegador só numa máquina na sua casa, com uma **conta Google separada, de papel Editor**, logada por você. Nunca navegador logado na VPS nem antidetect.

## 2. Matriz de opções
Risco = chance de o Google/YouTube sinalizar a conta (e o estrago se sinalizar).

| Opção | Custo/mês | Risco p/ contas | Esforço | Cobre | Não cobre | Certeza |
|---|---|---|---|---|---|---|
| **A. API oficial (OAuth por canal)** | US$ 0 | **Muito baixo**: via autorizada pelos Termos; token não é "login de navegador", IP da VPS irrelevante | Baixo: 1 login por canal (você) + 1 job de código | Upload, título/descrição/tags/idioma/categoria, thumb (`thumbnails.set`), legendas (`captions.insert`), playlist, `publishAt`, `containsSyntheticMedia`, `selfDeclaredMadeForKids`, métricas (Data/Analytics/Reporting) | "Testar e comparar", CTR em tempo real, telas finais/cartões, configurações de monetização/anúncios, avisos de política | Alta (docs oficiais lidas em 10/12) |
| **B. Navegador na VPS + proxy residencial/ISP estático** | ~US$ 3–10 (1 IP ISP estático por conta) | **Médio**: navegador automatizado é vedado pelo ToS sem permissão; IP de proxy comprado é de origem duvidosa e pode estar em lista; login novo de "lugar estranho" dispara verificação | Médio/alto: Chrome com tela virtual na VPS, manter sessão, lidar com desafios de login | Tudo do Studio | Não elimina a cláusula de automação do ToS; você não consegue resolver desafio de login de longe com facilidade | Baixa/média (só vendors e relatos) |
| **C. Antidetect (AdsPower, Multilogin, GoLogin, Octo)** + proxy | ~US$ 9–50 + proxy | **Médio/alto**: ferramenta feita para fazenda de contas; não protege de punição (nenhuma fonte diz isso); perfis/cookies podem ficar na nuvem do fornecedor (mais um lugar com a chave das contas) | Alto | Tudo do Studio | Não resolve nada que contas legítimas precisem | Média (ausência de benefício) / baixa (preços) |
| **D. Navegador numa máquina na sua casa, via Tailscale** | US$ 0 se usar um Mac/PC que já fica ligado; mini-PC ~US$ 80–300 uma vez (ver §5) | **Baixo/médio**: IP e máquina são os seus de sempre (mesma "cara" de quando você usa o Studio); resta a cláusula de automação do ToS | Médio: máquina sempre ligada, Chrome com perfil dedicado, CDP só na tailnet | "Testar e comparar", olhar o Studio, CTR tempo real | Depende da sua internet e da máquina acordada | Média |
| **E. Híbrido A + D (recomendado)** | US$ 0 (+ máquina opcional) | Baixo: 95% pela API; navegador só para 1 clique por vídeo, numa conta de papel limitado | Fase 1 baixo; fase 2 médio | Tudo | CTR tempo real fica como "olhar quando quiser", não rotina | Média/alta |
| **E'. Híbrido A + 1 minuto seu** | US$ 0 | Zero | Zero | Tudo; o A/B você mesmo cria (o agente deixa as 3 variantes prontas e um link) | — | Alta |

## 3. Recomendação em fases

### Fase 1: upload e métricas pela API (risco ~zero)
**O que o agente passa a fazer** (ferramenta nova `tools/upload.py`, feita por um job):
1. `videos.insert` resumível com `privacyStatus=private` **sempre explícito** (o padrão agora é público!), `publishAt` na janela sugerida pela fábrica, `containsSyntheticMedia=true` quando o vídeo tiver imagem/voz gerada (todos os nossos), `selfDeclaredMadeForKids=false`, `defaultLanguage`/`defaultAudioLanguage`, `categoryId`, tags, `notifySubscribers=true`.
2. `thumbnails.set` (50 un.) com a thumb A; `captions.insert` (400 un.) com a `legendas.srt`; `playlistItems.insert` (50 un.).
3. Grava `youtube_id`, `publicado_em` previsto e título em `youtube.videos`; registra a execução; manda aviso (Telegram, quando você liberar) com link do Studio e "publica em X; vete até lá".
4. Antes do 1º uso real: **piloto num canal**, 1 vídeo curto `private` sem `publishAt`, conferir que não veio aviso e que os campos pegaram. Depois 1 canal por 2 semanas, depois todos.

Cota (aritmética sobre a doc): ≤ 9 uploads/dia no pico (15 canais × 4/semana) contra 100/dia; ~550 un./vídeo × 9 ≈ 5.000 de 10.000/dia. Sem pedido de aumento → **sem auditoria**. Se um dia faltar, aí sim o formulário "Audit and Quota Extension".

**Só você pode fazer:**
1. **Decidir a regra nova**: hoje o manual diz "upload é manual (ele faz)". A Fase 1 troca para "o agente agenda, você veta". Registre a decisão.
2. **Google Cloud Console (projeto yt-vps-keys)**, 5 min: (a) Cotas: confirmar "Video Uploads 100/dia"; (b) Tela de consentimento OAuth: ver se o app está **"Em produção"** (em "Teste", o refresh token expira em 7 dias e o agente perderia acesso; os tokens estão sendo renovados todo dia, mas o de `come-again` parou em 29/11: vale olhar); (c) adicionar os escopos `youtube.upload` e `youtube.force-ssl` na tela de consentimento.
3. **Refazer o OAuth de cada canal** (como já faz com `auth.py`, túnel do Mac), escolhendo o canal de marca certo. Vai aparecer "app não verificado": é o seu próprio app, pode seguir. Inclui `sensitive-en`, que ainda não tem token.
4. Conferir que cada canal tem **verificação por telefone** (thumb personalizada e vídeo > 15 min); o diagnóstico de 11/2026 já mostrava `longUploadsStatus=allowed`.

**Separar poder (barato e recomendado):** dois tokens por canal em `~/.segredos/youtube/`: o atual (só leitura, usado pelas rotinas de métricas) e um **de escrita** (`youtube.upload` + `youtube.force-ssl`), lido só pelo `upload.py`. Assim um bug ou vazamento nas rotinas de métricas não dá poder de apagar vídeo. `force-ssl` é necessário para legenda e playlist (escopos lidos na doc de cada método; `youtube.upload` sozinho cobre insert + thumb).

### Fase 2: o que exige navegador
Itens: "Testar e comparar" (criar o teste e ler o vencedor), CTR em tempo real, telas finais/cartões.

**Primeiro, o atalho honesto (E'):** o A/B só aceita vídeo público ou agendado e se cancela se mexerem no título/thumb. O agente deixa as 3 thumbs e os 3 títulos prontos numa pasta no Drive + link do vídeo no Studio; você cria o teste em ~1 min por vídeo. O vencedor você informa como já faz (vai para `embalagem_variantes`). CTR tempo real não precisa de rotina: a Reporting API com 1–2 dias basta para gestão.

**Se quiser tirar até esse minuto (D):**
1. Máquina em casa sempre ligada (Mac sem dormir, ou mini-PC). Chrome **normal, com tela** (não headless), num `--user-data-dir` dedicado (Chrome ≥ 136 exige isso para `--remote-debugging-port`; [Chrome blog 17/03/2025](https://developer.chrome.com/blog/remote-debugging-port)).
2. **Uma conta Google nova, "operador"**, adicionada em cada canal pelo Studio > Configurações > Permissões com papel **Editor** (não Gerente, não Proprietário). Você faz o login nela à mão, uma vez, com 2FA. Ela não tem Gmail/Drive seus, não muda permissões nem apaga o canal.
3. Porta CDP **só em localhost** na máquina de casa, exposta à VPS só pela tailnet (ACL limitando a VPS → essa porta). Nada de exit node (muda a rota inteira da VPS; mesmo tipo de risco do WARP em túnel).
4. O agente só **anexa** ao Chrome já logado (`connectOverCDP`), nunca digita senha nem faz login; ritmo humano, poucas ações por dia (1 teste por vídeo). Se aparecer desafio de login/captcha: para e avisa você.
5. Piloto num canal por 4 semanas antes de estender.

### O que NÃO fazer (e por quê)
| Não fazer | Por quê |
|---|---|
| Logar no Studio de navegador na VPS (IP do data center ou WARP) | Google bloqueia/desafia login de navegador automatizado ([ajuda 7675428](https://support.google.com/accounts/answer/7675428)); o IP da VPS já é bloqueado pelo YouTube para assistir; WARP é IP compartilhado da Cloudflare |
| VPN comercial | IP compartilhado e listado; nada a ganhar, a API não precisa de IP |
| Proxy residencial **rotativo** | IP muda a cada sessão = "login de lugar novo" toda hora |
| Antidetect (AdsPower etc.) | É ferramenta de multi-contas; fingir fingerprint numa conta legítima a deixa *mais* parecida com fazenda; guarda cookies das contas com mais um fornecedor |
| Login automatizado (robô digitando senha), plugins "stealth" | Exatamente o que o Google diz bloquear; plugins sem manutenção |
| Navegador com a **sua conta principal** | Se a conta for desativada por engano (houve caso em 11/2026, [Digital Trends](https://www.digitaltrends.com/computing/google-thought-this-developer-was-a-bot-then-it-locked-him-out-of-everything/)), cai Gmail, Drive e todos os canais juntos |
| Upload sem `privacyStatus` | O padrão agora é **público**: um bug publicaria na hora |
| Pedir aumento de cota "por garantia" | Abre auditoria sem necessidade; prazo sem documentação |

## 4. Segurança
- **Onde ficam:** tokens OAuth em `~/.segredos/youtube/tokens/` (600), escrita separada da leitura; perfil do Chrome da Fase 2 **na máquina de casa**, não na VPS. Nada em git (`git grep` antes de commit, como hoje). O client secret do projeto também só em `~/.segredos/`.
- **Logins:** todos feitos por você (OAuth pelo túnel do Mac; conta operador no Chrome de casa). Agente nunca vê senha nem código de 2FA.
- **Se a VPS for comprometida:** o invasor teria os tokens → poderia subir/editar vídeos (e, com `force-ssl`, apagar) nos canais; **não** teria sua senha, Gmail, Drive nem poderia mudar dono do canal. Na Fase 2, teria acesso à porta CDP via tailnet → agir como Editor no Studio.
- **Como limitar e reagir:**
  1. Canais em **contas de marca** (já são), com você como Proprietário principal; a conta operador só como Editor.
  2. Revogar tudo em 1 clique: [myaccount.google.com/permissions](https://myaccount.google.com/permissions) (tokens) e Studio > Permissões (operador). Deixar isso anotado num runbook.
  3. Token de leitura nas rotinas, de escrita só no `upload.py`.
  4. Alerta: o `upload.py` registra cada chamada de escrita; a rotina diária compara vídeos do canal com `youtube.videos` e avisa se aparecer/sumir vídeo que não fomos nós.
  5. 2FA com chave/app na sua conta e na operador.

## 5. Custos mensais
| Item | Fase | Custo | Link |
|---|---|---|---|
| YouTube Data/Analytics/Reporting API | 1 | US$ 0 | [cota](https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits) |
| Job para escrever `upload.py` + piloto | 1 | cota do Max (uma vez) | — |
| Máquina em casa (Fase 2 D) | 2 | R$ 0 se um Mac/PC já fica ligado; senão mini-PC ou Raspberry Pi 5 (~US$ 80–300 uma vez, preço não conferido) + luz | [Raspberry Pi 5](https://www.raspberrypi.com/products/raspberry-pi-5/) |
| Tailscale | 2 | US$ 0 (plano pessoal, já usa) | [tailscale.com/pricing](https://tailscale.com/pricing) |
| Proxy ISP estático (só se insistir na opção B) | — | ~US$ 3–10/mês por IP (vendor, não conferido) | [IPRoyal](https://iproyal.com/static-residential-proxies/), [Decodo](https://decodo.com/) |
| AdsPower | — | **não comprar** | — |

**Total recomendado: US$ 0/mês** (Fase 1 e Fase 2 E'); Fase 2 D só com custo de máquina se não houver uma.

## 6. Riscos e lacunas
1. **Não conferido no Console:** cota real de "Video Uploads" e status "Em produção" do app OAuth (§3, passo 2). O de `come-again` com arquivo parado em 29/11 pode indicar token que não renova.
2. Entrada de 02/11/2026 diz que "alguns uploads podem cair em privado por configuração da conta do criador": o piloto mostra se é o nosso caso.
3. `containsSyntheticMedia` não volta no `videos.list`: conferir no Studio no piloto. Regra de quando marcar = política do YouTube de conteúdo alterado/sintético; a análise assume "marcar sempre" (conservador); ler a [política](https://support.google.com/youtube/answer/14328491) antes do job.
4. Não há API para "Testar e comparar" (ausência de evidência, média). Se o Google lançar, a Fase 2 some.
5. Termos da API (Developer Policies) não lidos em detalhe: o job do `upload.py` deve lê-los (uso próprio é o caso típico, mas confirmar exigências de exibição/armazenamento de dados).
6. Telas finais/cartões e monetização: sem API; ficam manuais ou Fase 2.
7. Limite diário de upload **por canal** existe e não tem número oficial; com ≤ 1 vídeo/dia/canal, irrelevante.
8. Papel "Editor" do Studio: o que exatamente ele pode (apagar vídeo?) não foi lido na ajuda: conferir em [Permissões do canal](https://support.google.com/youtube/answer/9481328) antes da Fase 2.
9. Não coletados: Browser Use, computer use, Dolphin{anty}. Não mudam a recomendação (o problema não é a ferramenta, é onde e com que conta o navegador loga).

## Crivo (o que cortei e por quê)
| Afirmação | Destino |
|---|---|
| "IP/VPN/proxy no upload muda o alcance" | **Cortado**: folclore (já marcado mito em `pesquisa/entrega-youtube-2026-11`) |
| "Antidetect protege a conta" | **Cortado**: só marketing de vendor; feito para fazenda de contas |
| "Um IP para vários canais vincula/pune" | **Cortado**: sem fonte oficial; um login gerenciar vários canais de marca é suportado |
| "Upload por API trava em privado sem auditoria" | **Cortado**: desatualizado (revogado em 02/11/2026, reconferido hoje) |
| Limite de verificações por telefone/ano; seletores estáveis do Studio (Octo) | **Cortado**: relato único/vendor |
| Preços de proxy/antidetect | Mantidos só como ordem de grandeza (vendor, não conferidos na página) |
| "Navegador na máquina de casa é mais seguro" | Mantido como **Hipótese** de bom senso (mesmo IP e máquina de sempre); sem fonte oficial sobre IP |
| Conta operador com papel Editor | Mantido: recurso oficial do Studio; limites exatos a conferir (lacuna 8) |
