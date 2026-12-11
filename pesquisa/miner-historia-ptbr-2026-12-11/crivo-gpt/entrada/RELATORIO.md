# História em Minutos (`historia-ptbr`) · Mineração · RELATÓRIO (11/12/2026)

Base: `COLETA.md` e arquivos desta pasta (busca/home sem login pt-BR, 1.036 vídeos, 40 canais, 13 fichas, banco `vida` só leitura). Legenda: **[O]** observado (id, número) · **[I]** inferência · **Hipótese** = sem dado suficiente.

---

## 1. Diagnóstico do nosso canal

**Gargalo principal: distribuição (impressões) causada por embalagem/tema fora da demanda; retenção não é o problema. Certeza: média** (n pequeno, Studio só até 19/11).

### Números (Parte A)
| | v1 (001–005, títulos "história INTEIRA de X em N min") | v2 (006–017) |
|---|---|---|
| vídeos com views | 5 | 11 |
| mediana de views | **306** | **56** |
| mediana 7 d | 163 | 23 |
| CTR Studio (mediana) | 4,09% | 2,63% (n=4) |
| impressões (Studio) | 749–3.421 | 15–227 |
| audiência a 30 s / 60 s | 0,74 / 0,65 | 0,71 / 0,57 |
| views de relacionados (mediana) | 130 | 19 |

- [O] **A retenção é parecida nas duas fases** e normal para o formato (60 s: 0,52–0,69; só Espanha caiu para 0,42). O que despenca é **impressão**: Egito 3.421, Índia 2.707, China 2.397 × Roma **75**, França 114, Alemanha 149, Rússia 227.
- [O] **A home é o motor**: a origem `SUBSCRIBER` do Analytics (rotulada "inscritos" no CSV) é, na API do YouTube, **"Recursos de navegação" (home + feed)**, não inscritos (o canal tem 29). Somando o canal: navegação 1.469 · relacionados 937 · **busca 117 (4%)** · resto ~140. Busca praticamente não traz ninguém.
- [O] Dentro da v2, os 3 que andaram (Inglaterra 281, Espanha 262, Portugal 212) vieram ~75% da home; os de pergunta abstrata em tema menos pedido morreram (URSS 11, EUA 15, Japão 28, Cuba 29).
- [O] Ritmo: 11 vídeos v2 em 18 dias (12/11–29/11), depois parada. [I] Com 29 inscritos, publicar a cada 2 dias divide as poucas impressões de teste; cada vídeo ganha uma amostra menor.
- [O] **Duração**: os nossos têm 15–19 min. No nicho, o % de vídeos ≥ 3× a mediana do canal é 13,1% em 12–20 min × **21,3% em 20–30** × **36,8% em 30–45** (`duracao.csv`). Exceção relevante: History Easy Guide, **mesmo molde de bonequinho**, ganha com 12–17 min (IdvlTEQ72r8, 17,5 min, 36,6×).
- [O] **Thumbs** (`mosaico-nossas.jpg`): 16 thumbs, ~10 padrões diferentes; as v2 usam palavra abstrata ("CADÊ?", "IGUAIS?", "SÓ SORTE?", "MINHA!") que não diz o assunto. Vencedores pequenos usam **um template fixo por canal** com o nome do assunto ("DO INÍCIO AO FIM" no Atlas das Eras; "RÚSSIA 862–2026" no homônimo; "ROMA A HISTÓRIA INTEIRA" no HEG).
- [O] **Tema**: nossos temas fora do top de demanda (Irã 45, Cuba, Japão, EUA). No nicho as famílias mais fortes são Guerras mundiais (mediana 378 mil, 74% outlier), Guerra Fria (392 mil, 86%), Brasil (239 mil, 72%), Egito/Antiguidade (131 mil, 77%). **Nunca fizemos guerra mundial, Guerra Fria, Mesopotâmia nem Idade Média.**
- [O] **Homônimo**: existe outro "História em minutos" (`UCuquAW2…`, 6,1 mil inscritos, criado 23/08/2026) fazendo exatamente "Toda a história da Rússia em 37 minutos" (277 mil, 86×) e França (208 mil, 65×). [I] Ele ocupa o nosso nome e a nossa fórmula no mesmo espaço da home; isso pesa contra repetir país por país.

### Leitura
- [I] A v1 não era "melhor roteiro": ganhou porque título com a fórmula pedida ("história INTEIRA de X") + temas grandes (Egito, China, Índia) + canal novo com teste de home. A v2 trocou o título por pergunta abstrata e os temas por recortes menores; o YouTube testou pouco (impressões 15–227) e parou.
- [I] **Ordem dos gargalos:** (1) tema/embalagem que não puxa a home (CTR 2,6% com poucas impressões), (2) ausência de template reconhecível, (3) duração curta para o nicho pt (só hipótese de ganho; o HEG prova que 17 min funciona). Retenção: não é o gargalo.

---

## 2. O que funciona no nicho

### Famílias de tema (`familias.csv`, vídeos longos de nicho)
| Família | busca | relac. | home R2–R4 | mediana views | % outlier |
|---|---|---|---|---|---|
| Guerra Fria/URSS | 5 | 7 | 3 | 392 mil | 86 |
| Guerras mundiais | 40 | 36 | 5 | 378 mil | 74 |
| Brasil | 38 | 43 | 28 | 239 mil | 72 |
| Revoluções | 37 | 3 | 5 | 171 mil | 68 |
| Idade Média | 32 | 18 | 4 | 135 mil | 55 |
| Egito/Antiguidade | 92 | 25 | 24 | 131 mil | 77 |
| "Toda a história / em X min" | 113 | 58 | 43 | 114 mil | 73 |
| Roma/Grécia | 44 | 42 | 38 | 90 mil | 66 |
| Impérios | 96 | 40 | 30 | 74 mil | 63 |
Por tema (título, > 8 min): 2ª Guerra **92% ≥ 3×** (n=13, mediana 20,7×); 1ª Guerra 69% (9,8×); Mesopotâmia 78% (14,5×); Egito 62%; Persa 70%. Portugal/Inglaterra/Alemanha/Espanha: quase sem outlier (n ≤ 4). Saturação: Egito, Roma e Brasil têm muitos canais; Mesopotâmia e Guerra Fria têm poucos vídeos recentes (oferta baixa, demanda alta).

### Palavras e fórmulas de título
- [O] O topo do lift de `palavras.csv` é ruído de séries (Toda Matéria, "quer que desenhe", "temporada 1"). Útil: **"toda a história", "história inteira/completa", "em N minutos", "do início ao fim", "queda/fim de"** (presentes em 13 dos 24 vencedores pequenos de `thumbs-vencedores.csv`).
- [O] Autocomplete: "guerra fria 5 minutos", "guerra fria 7 minutos", "guerra fria completa", "historia do mundo em 15 minutos", "historia em 15 minutos"; palavras mais frequentes: história, guerra, resumo, completa, império, minutos.
- Fórmulas dos vencedores pequenos: `N Anos em N Minutos: Toda a História de X` (alBh1Urra80, 451×), `Toda a história de X em N minutos` (aMld6kMmcm4, 86×), `A Primeira Guerra Mundial em 17 minutos (1914–1918)` (IdvlTEQ72r8, 37×), `X: do primeiro tiro ao último dia` (mTVdsVL8Y0U, 20,7×), `A Queda de X` (L3vpR_eblV4, 25×).

### Thumbs (mosaicos)
- [O] Vencedores pequenos: **nome do assunto escrito** ou datas grandes (ROMA, EGITO, 1914–1918, SEGUNDA GUERRA MUNDIAL), 1 personagem/objeto central, 1–5 palavras. Template repetido por canal.
- [O] Bonequinho de cabeça redonda ganha no HEG: "1 TIRO E O MUNDO EXPLODIU" (5 palavras, bonequinho assustado + dominó de países, 280 mil) e "ROMA A HISTÓRIA INTEIRA" (165 mil, 21,6×).
- [O] Floppados pequenos: 1 palavra estranha (SIGIRIYA, "VOCÊ" com seta), ou vetorial minimalista sem personagem (Ampulheta EGITO ANTIGO 0,01×).

### Gancho (literal)
- **v05 IdvlTEQ72r8** (HEG, bonequinho): [0:00] "28 de junho de 1914. Em Sarajevo, um motorista erra o caminho. E o carro para bem na frente de um rapaz de 19 anos com uma pistola no bolso. Dois tiros." … [0:37] "Essa é a história inteira da Primeira Guerra Mundial." → cena concreta + escala + título falado aos 37 s.
- **v01 alBh1Urra80** (Atlas das Eras): [0:00] "Imagine uma civilização que durou mais de 3 mil anos… para a própria Cleópatra as pirâmides já eram ruínas" … [0:24] "Esta é toda a história do Egito Antigo." [0:28] "Para entender o Egito, você precisa olhar para um mapa." → paradoxo de escala + geografia como fio.
- **v03 aMld6kMmcm4** (homônimo): [0:00] "Ponha o dedo num mapa, na fronteira entre a Polônia e a Bielorrússia, e comece a deslizar para o leste…" → geografia que explica tudo (a planície).
- **v09 mTVdsVL8Y0U** (Ampulheta): montagem de cenas datadas em sequência rápida (Polônia, Paris, Pearl Harbor, Brasil) antes do título.
- [I] Padrão comum: **cena ou paradoxo concreto em 5–15 s → escala → "esta é a história inteira de X" em 20–40 s → geografia/causa como fio.** É exatamente o History in Minutes; o nosso molde está certo, o problema não é o gancho.

### Edição
- [O] Cortes/min nos vencedores variam de **0 a 21,9** (Atlas das Eras 0/min com colagem animada; HEG 0,1/min; homônimo 21,9/min). [I] Ritmo de corte não decide; o que os une é imagem sempre em movimento + texto de data/lugar na tela (HEG: selo "SARAJEVO · 1914"; Ampulheta: relógio + data). Música/SFX: não avaliados na coleta.

---

## 3. Lacuna (vencedores × nós)

| # | O que os vencedores fazem e nós não | Evidência | Onde cabe |
|---|---|---|---|
| 1 | Temas de demanda máxima: guerras mundiais, Guerra Fria, Mesopotâmia, Idade Média | famílias acima; IdvlTEQ72r8 37×, mTVdsVL8Y0U 20,7× | **pipeline hoje** |
| 2 | Título com o nome do assunto + "história inteira/completa" + tempo | 13/24 vencedores pequenos; nossa v1 (306) × v2 pergunta (56) | **pipeline hoje** |
| 3 | Thumb com o assunto escrito/identificável + template fixo da série | mosaicos; nossas 16 thumbs em ~10 padrões | **pipeline hoje** (é só regra de thumb) |
| 4 | Selo de data/lugar na tela o tempo todo | v05, v09 | **pipeline hoje** (overlay no Remotion) |
| 5 | Cadência estável (1/semana) em vez de rajada | nossos 11 em 18 dias | **pipeline hoje** |
| 6 | Duração 25–40 min | `duracao.csv` 36,8% outlier em 30–45 × 13,1% em 12–20 | **mudança → amostra** (dobra custo de voz/imagem; testar 1) |
| 7 | 2ª pessoa / "viagem no tempo" fotorrealista | v10 145bmb7lY3s 59× | **mudança → amostra**; já é a proposta v3 da bíblia (aguarda o Rodrigo) |
| 8 | IA fotorrealista no lugar de cartoon | v07, v10, La Historia del Mundo | **não recomendo**: muda a identidade; o HEG prova que o bonequinho ganha |

---

## 4. Canais pequenos/novos que pegaram
| canal | inscritos | o que faz | melhor |
|---|---|---|---|
| Atlas das Eras | 3,1 mil (03/2026) | "N anos em N minutos: Toda a História de X", colagem sobre papel pardo, thumb fixa "DO INÍCIO AO FIM" | Egito 311 mil, 451× |
| História em minutos (homônimo) | 6,1 mil (08/2026) | país inteiro em 37–38 min, aquarela, mapa + dedo, thumb "PAÍS ano–ano" | Rússia 277 mil, 86× |
| History Easy Guide | 5,1 mil | **nosso molde** (bonequinho cabeça redonda), 12–17 min, guerra/Roma/Inglaterra | 1ª Guerra 280 mil, 37× |
| Atlas das Civilizações | 8 mil | IA fotorrealista, 2ª pessoa, 40 min, "Reconstituição por IA" | Egito 144 mil, 59× |
| Epopeia | 4,1 mil | vetorial, "X: a história completa", 60 min | 1ª Guerra 183 mil, 15× |
| Ampulheta | 41 mil | vetorial escuro, 49 min | 2ª Guerra 1,76 mi, 20,7× |
[I] O HEG é a prova mais forte para nós: mesmo visual, mesma duração, ganhou com **guerra mundial + "em 17 minutos" + thumb com bonequinho e frase de ação**.

---

## 5. Recomendação
1. Próximos 5 = temas de demanda máxima no molde atual (BACKLOG.md), título com nome do assunto + "INTEIRA" + tempo (variando a fórmula para não colar no HEG/Atlas), template de thumb fixo da série.
2. 1 vídeo por semana; medir CTR e impressões das primeiras 48 h no Studio.
3. Duração 18–20 min como padrão; **1 teste de 25–30 min** (mudança → amostra).
4. A v3 ("você não sobreviveria") continua decisão do Rodrigo; este backlog não depende dela e pode rodar antes, como controle.
