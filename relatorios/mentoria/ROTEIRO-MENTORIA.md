# Roteiro da mentoria YT dark (28/11/2026)

Base: `dados.md` (coleta de 28/11). Objetivo: sair com **2–3 coisas que mudem o jogo**, não com o básico. Regra da call: **toda resposta vale número, caso real ou print. Opinião sem caso = pedir o caso.**

---

## 1. Quem somos (colar no começo)

> Tenho uma fábrica automatizada numa VPS: agentes de IA fazem pesquisa de nicho (varredura semanal de canais com ≤ 4 meses e ≤ 20 vídeos), roteiro com fontes próprias, embalagem (3 pares título+thumb com crivo), voz (Fish/ElevenLabs), imagens (Codex/fal), render em GPU alugada e QA; eu só subo.
> Custo direto: R$ 2–45 por vídeo; consigo 4 vídeos/semana por canal.
> 5 canais com menos de 1 mês (es, pt, en): só o **Dossier en Minutos** (es, organizações secretas/máfias) pegou: 78 mil views, 285 inscritos, 8,5 mil h em 24 dias.
> Retenção e roteiro estão resolvidos (60–66% assistido em 12–15 min). Meus gargalos são **CTR no teste das 48 h, conversão em inscrito, escolha de nicho e risco de política/contas**.
> Não precisa explicar o básico de thumb, título, SEO ou ferramentas de IA.

---

## 2. Os 3 números de cada canal

| canal | views | CTR médio | o que dói |
|---|---|---|---|
| Dossier (es) | 78 mil (77% num vídeo) | 3,7% | 3,4 insc./mil; falta 715 p/ YPP |
| História (pt) | 2 mil | v1 4,5% → v2 2,4% | US$ 6/inscrito; parando países |
| Em Relevo (pt) | 401 | 2,2% | 59% retenção, ninguém clica |
| Clearance (en) | 252 | 1,6% | 0 inscritos; encerrando |
| Gardien (fr, 2024) | 28 mil | 5,3% | parado; prova que fr funciona |

---

## 3. Perguntas cirúrgicas (ordem de prioridade)

### A. Teste das 48 h e CTR (o gargalo nº 1)

**1. "O que você faz nas primeiras 48 h quando o CTR do sugerido está abaixo de 2%? Troca thumb, troca título, deixa, apaga e resobe?"**
- *Por quê:* 4 canais, mesma regra: lote de 400–3.000 impressões, CTR < 2% → morreu (Medellín 0,54%, URSS 0,2%, Clearance inteiro). Nunca testamos trocar a embalagem dentro da janela.
- *Boa:* "troco a thumb em X h se CTR < Y; recupera em Z% dos casos; vídeo antigo ressuscita assim", com print do Studio.
- *Genérica:* "faz uma thumb melhor", "testa A/B" sem dizer quando e quanto volta.

**2. "Um vídeo morto no teste ressuscita? Reupload do mesmo vídeo com outra embalagem funciona ou é punido?"**
- *Por quê:* temos vídeos bons (retenção 60%) mortos só por embalagem; reupload é o atalho óbvio, mas pode virar "repetitivo".
- *Boa:* caso dele com números do antes/depois e se houve aviso/limitação.
- *Genérica:* "nunca reupa" ou "pode reupar" sem caso.

**3. "Como você pega a onda de um vídeo que explodiu? Quantos vídeos vizinhos, em quanto tempo?"**
- *Por quê:* Cosa Nostra explodiu no 10º dia (48 mil); KGB/SS/Gestapo pegaram a onda; depois de 16/11 nenhum pegou e a onda caiu 45%.
- *Boa:* "N vídeos em X dias, mesmo padrão de thumb, título com o nome da vizinha; caso X".
- *Genérica:* "faça mais do que funcionou".

### B. Inscritos e YPP

**4. "Com 3,4 inscritos por mil views, o que você mexe primeiro para chegar a 1.000 rápido? Qual taxa você vê nos seus canais dark de história/true crime?"**
- *Por quê:* 285 de 1.000. Playlists, telas finais e cards nunca usados (tela final = 0,2% das views). Vídeo viral converte menos (2,4/mil).
- *Boa:* taxa real dos canais dele + 1–2 táticas com o ganho medido (ex.: "série declarada dobrou para X/mil").
- *Genérica:* "peça inscrição", "CTA no começo".

**5. "Você já passou canal 100% IA pela revisão do YPP depois de jul/2025? Quantos aprovados × negados, e o que diferenciava?"**
- *Por quê:* CEOzoned (4,95 mi views, cartoon IA, quase diário, "The ENTIRE History of X") foi desmonetizado ~27/11, apelação negada. Nossa contramedida: 1–3 vídeos/semana, fontes, visual próprio. Não sabemos se basta.
- *Boa:* números (X aprovados de Y), o que foi alegado na negativa, o que mudou para aprovar na 2ª. Distinção concreta entre "IA ok" e "inautêntico".
- *Genérica:* "coloca valor agregado", "não usa só IA".

**6. "Que cadência você usa num canal novo sem cair no 'repetitivo'? Tem caso de canal derrubado por volume?"**
- *Por quê:* a fábrica faz 4/semana por canal; o Dossier fez 14 em 24 dias. Cadência alta canibalizando = hipótese não comprovada.
- *Boa:* "X por semana até o YPP, depois Y; caso de canal que levou por volume".
- *Genérica:* "consistência é tudo".

### C. Operação multi-canal e contas (risco)

**7. "Qual a sua estrutura: um Google por canal ou conta de marca sob um Google? Já viu canais ligados caírem juntos? Quantas vezes, e por quê?"**
- *Por quê:* hoje são contas de marca sob a mesma conta do Rodrigo (a API exige ser gerente). Um strike/encerramento pode arrastar os 5.
- *Boa:* caso concreto ("perdi N canais ligados pelo mesmo Google/telefone/AdSense") e o que ele separa hoje (Google, AdSense, telefone, pagamento).
- *Genérica:* "separa tudo por segurança" sem nunca ter visto acontecer.

**8. "Você testou se IP de VPS/datacenter ou proxy piora a distribuição ou aumenta verificação? Upload pela VPS × residencial: tem dado?"**
- *Por quê:* nossa VPS é bloqueada pelo YouTube (acessamos via WARP); o upload é manual, do Rodrigo, em casa. Queremos automatizar sem risco.
- *Boa:* teste com dois canais/uploads comparados e o resultado; ou "nunca medi" (resposta honesta vale).
- *Genérica:* "datacenter é shadowban" sem evidência.

**9. "AdsPower/antidetect + proxy: para que você usa de fato e o que isso já evitou? Isso fica dentro dos Termos do YouTube?"**
- *Por quê:* queremos saber se é necessidade real ou folclore de mercado, e o risco de parecer evasão (que piora a punição).
- *Boa:* problema concreto que resolveu (ex.: verificação em massa) e onde está o limite das regras.
- *Genérica:* "todo mundo usa", lista de ferramentas com link de afiliado.

### D. Nicho, portfólio e idioma

**10. "Mostre seu processo de escolha de nicho num exemplo real recente: sinais, ferramenta, número de corte e quando você largou."**
- *Por quê:* nossa regra de ouro = canal-referência ≤ 4 meses, ≤ 20 vídeos, muita tração; matriz demanda/concorrência/RPM/viabilidade/risco. Falhamos em 2 de 4 (Clearance viveu de 1 hit do modelo).
- *Boa:* tela da ferramenta, o canal-referência, os números que fizeram ele entrar e o critério de saída.
- *Genérica:* "procura nicho com demanda e pouca concorrência".

**11. "Quantos vídeos/semanas você dá a um nicho antes de largar? E como mede saturação antes de entrar?"**
- *Por quê:* nossos cortes: Clearance 5 vídeos + 1, Em Relevo 4 vídeos até 15/01, História v3 4 vídeos até 10/01. Saturação hoje = contar clones (Dossier en: 101 clones → eliminado).
- *Boa:* regra numérica dele ("10 vídeos ou CTR < X em Y impressões") e um caso em que insistir valeu a pena.
- *Genérica:* "depende", "seja paciente".

**12. "Com a capacidade de ~4 vídeos/semana por canal, você concentraria tudo no Dossier + clones dele (es/en/fr) ou manteria 4–5 canais em teste?"**
- *Por quê:* só 1 de 5 tem tração; o custo grande é cota/noites, não dinheiro.
- *Boa:* resposta com a lógica de portfólio dele (quantos canais ativos, % do tempo no vencedor) e caso.
- *Genérica:* "foque em um" ou "diversifique" sem número.

**13. "RPM real que você vê em es × en × pt × fr para história/true crime? E vale clonar o Dossier em en (101 clones) ou fr?"**
- *Por quê:* nossas faixas de RPM são hipótese (nenhum canal monetizado): en US$ 4–8; es 0,25–0,4×; pt 0,25–0,35×; fr 0,5–0,7×. Dossier en foi eliminado pela concorrência.
- *Boa:* RPM do Studio dele por idioma (print) e um canal dele/aluno em fr/es com números.
- *Genérica:* "en paga mais".

**14. (se sobrar tempo) "Shorts: você usa para alimentar inscrição em canal de longo? Tem caso em que ajudou ou atrapalhou a distribuição dos longos?"**
- *Por quê:* recusamos Shorts por escolha; queremos saber se estamos deixando inscritos na mesa.
- *Boa:* "Shorts recortados do longo trouxeram X inscritos/mês, sem afetar o longo" com dado.
- *Genérica:* "Shorts dá alcance".

---

## 4. Para a análise dos canais

**Mostrar a ele (prints do Studio):**
- Dossier: Cosa Nostra × Medellín (curva das 48 h, impressões e CTR por origem); retenção da KGB (85% a 5%, 57% na metade); conversão em inscritos por vídeo.
- História: v1 × v2 (CTR 4,5% → 2,4%) e a Rússia (5,8%) como exceção.
- Em Relevo: El Niño (59% retenção, 163 views) × Cosmos Brutal (100 mil no mesmo tema).
- 3 thumbs vencedoras × 3 mortas, lado a lado.

**Pedir que ele olhe e diga:**
1. O que, nas thumbs mortas, ele mudaria **primeiro** (uma coisa só).
2. Se o Dossier está "preso na bolha" Cosa Nostra/KGB/SS e qual o próximo tema que ele subiria esta semana.
3. Se algo nos canais (cadência, visual IA, títulos repetidos) acende alerta de "inautêntico/repetitivo" para o YPP.
4. Qual canal ele encerraria hoje e por quê.
5. Se a estrutura de contas (marcas sob um Google) é risco real.

---

## 5. Sinais de alerta (reembolso em 7 dias, art. 49 do CDC)

Anote horário e frase. Se 3+ aparecerem, pedir reembolso **por escrito** dentro dos 7 dias da compra.
- Não mostra **nenhum** número próprio (Studio, RPM, caso de canal) quando pedido.
- Responde as perguntas 1, 5 e 7 com genérico mesmo depois de você pedir o caso.
- Gasta a call no básico já excluído no começo (ferramentas de IA, "o que é CTR", SEO de tag).
- Empurra upsell (curso, grupo, software, "acelerador") ou ferramenta com link de afiliado como resposta.
- Recomenda algo contra os Termos do YouTube (reupload de terceiros, compra de views/inscritos, contas em massa para driblar punição) ou minimiza strike/desmonetização.
- Promete resultado ("monetiza em 30 dias") sem ver os dados.
- A "análise dos canais" é só opinião em cima das thumbs, sem abrir os dados que você levou.

**Bom sinal (vale os R$ 7.500):** sai da call com ≥ 2 regras numéricas novas que dá para testar na próxima noite da fábrica (ex.: quando trocar a thumb; cadência até o YPP; estrutura de contas) e com o próximo tema do Dossier decidido.
