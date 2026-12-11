# Em Relevo · análise da mineração (miner3) · 11/12/2026

Entrada: `COLETA.md` e arquivos desta pasta. Legenda: **[O]** observado (id, número, timestamp) · **[I]** inferência · **Hipótese** (sem dado suficiente). Comparação sempre: vencedores × floppados × **nossos**.

---

## 1. Diagnóstico do nosso canal

### Números (Parte A, `nossos-videos.csv`)
| Nº | Título (curto) | Views | % visto | Aud. 60 s | Fonte principal |
|---|---|---|---|---|---|
| 001 | clima no Sul | 73 | 40,8% | — | busca 40 · relacionados 26 |
| 002 | El Niño 2026 o mais forte? | 175 | 58,4% | 0,83 | relacionados 160 |
| 003 | seca 1877 (500 mil) | 34 | 7,7%* | 0,39 | relacionados 25 |
| 004 | El Niño seca NE/enchente | 32 | 53,6% | 0,75 | relacionados 25 |
| 005 | chuva da serra / Porto Alegre | 168 | 51,5% | 0,63 | relacionados 84 · "SUBSCRIBER"/home 77 |
| 008 | Pacífico 1997 e 2015 | 119 | 49,0% | 0,76 | relacionados 90 |
| 009 | fogo da Amazônia subiu | 15 | 38,6% | 0,83 | relacionados 12 |
| 010 | calor parou antes de SP | 2 | — | — | — |

\* valor do banco, provavelmente distorcido (a curva do 003 cai para 0,39 em 60 s; esse sim é ruim).

- [O] Canal: 529 views totais e **4 inscritos** (snapshot 06/12). Views/semana: 59 → 190 → 199 → 119 → 51 (parcial, sem. 07/12).
- [O] CTR só existe para 001 (**2,72%**, 184 impressões) e 002 (**1,68%**, 179 impressões). O 003 teve 0,8% nas primeiras horas (Rodrigo, 16/11, `biblia/thumb.md`).
- [O] Retenção: média vista 49–62% em vídeos de ~10 min (002, 004, 005, 008) e audiência ainda em 0,75–0,83 no segundo 60. Só o 003 desaba (0,55 aos 30 s, 0,39 aos 60 s).
- [O] Tráfego: quase tudo **relacionados** (002: 160/175; 008: 90/119), puxado por vídeos de El Niño de terceiros (BBC `1iAw3SROEnA` 33 views para nós; "O Oceano Pacífico está DIVIDINDO o Brasil em DOIS" `_pw1rIe-VyQ` 33; "E Se Fosse Aqui?" `yiuO0D57Zng` 18). Busca relevante só no 001 (40). Home quase nula, exceto o 005 (77).
- [O] Tendência dos últimos: 008 = 119 → 009 = 15 → 010 = 2 (este ainda "pronto"/recém-saído). O canal **não ganhou tração**: cada vídeo novo não herda público do anterior.
- [O] Embalagem nossa (`thumbs-analisadas.csv`, `mosaico-nossas.jpg`): 7 de 8 thumbs são **mapa abstrato** (anomalia, focos, corrente) com 1–3 palavras ("CULPA DOS ANDES?", "SÓ 2 °C?", "ENCOSTOU", "EM NOVEMBRO?"). O texto é curto como manda a mentoria, mas o **herói não se identifica em < 1 s** ("ENCOSTOU" sobre um mapa do Pacífico não diz o assunto).
- [O] Títulos nossos: perguntas longas de ângulo estreito ("O Pacífico passou 1997 e 2015: o que o Super El Niño já faz com o Brasil", "Por que o calor do Super El Niño parou antes de São Paulo"). Os vencedores do mesmo tema são **largos**: "Super EL NIÑO NO BRASIL: o que esperar?" (`BAf4EYZ1AGk`, 5,94 mi), "O QUE É esse TAL de EL NIÑO?" (`tWhcTTC-pyw`, 3,72 mi), "Como o El Niño está dividindo o Brasil." (`pXvTcDrh8oQ`, 862 mil, VPH 2.788).
- [O] Duração: nossos 10–12 min. No nicho (`duracao.csv`): < 12 min mediana **29.847** views (17,5% ≥ 3×) contra 20–30 min **109.273** (24,5%) e 30–45 min **157.716** (29,2%).

### Gargalo principal
**Distribuição por embalagem + escolha de ângulo** (não retenção). [I] O vídeo segura quem entra (≈ 50% assistido, nível bom para 10 min), mas recebe ~180 impressões e converte 1,7–2,7%: o algoritmo testa pouco e não escala. O tema El Niño está quente (milhões de views no nicho), então o problema não é o assunto em si, e sim **ângulo estreito + thumb de mapa abstrato + título longo** num canal de 4 inscritos, que só vive de relacionados.
**Grau de certeza: médio.** CTR medido só em 2 vídeos; impressões dos demais e A/B (008–010 sem vencedora gravada) faltam. Pedir ao Rodrigo o CTR/impressões do Studio de 005, 008, 009 e 010 confirmaria.

Secundário: **duração curta** (Hipótese forte pelo `duracao.csv`, mas mistura canais grandes) e **sequência monotemática** (5 de 8 vídeos sobre El Niño: [I] o público dos relacionados de El Niño já viu os grandes e o nosso entra como o 6º ao lado).

---

## 2. O que funciona no nicho

### Famílias de tema (`familias.csv`)
| Família | mediana | % outlier | de onde vem |
|---|---|---|---|
| Desertos/natureza/biomas | 380.723 | 64,7% | busca 38, relac. 21, home 0 |
| Desastres/tornados/furacões | 290.431 | 71,4% | busca 45 (quase só busca) |
| "O maior/mais/por que" | 282.279 | 66,7% | busca 90, relac. 49, home 12 |
| Vulcões/terremotos/geologia | 281.863 | 62,5% | busca 54, home 0 |
| Terra/planeta | 196.686 | 68,6% | busca 34, relac. 36 |
| Brasil (geografia/relevo) | 158.146 | 69,4% | **busca 192, relac. 114, home 24** |
| El Niño/clima | 87.764 | 57,1% | busca 67, relac. 34 |
| Cidades/população | 104.028 | 85,0% (n=20) | busca 41 |

[I] El Niño tem a **menor mediana** das famílias: poucos vídeos gigantes (Jubilut, Manual do Mundo, BBC) e muitos pequenos. Geologia/desastres/biomas têm mediana 3× maior e são **evergreen e de busca**, ou seja, encaixam no escopo da bíblia. A família "Brasil" é a única com presença real na home (24 itens em R2–R4).

### Sinal mais forte da coleta: "o Brasil está se partindo" [O]
| id | canal | views | VPH | publicado | título |
|---|---|---|---|---|---|
| `O2h7Xd5M7Ws` | Além do Horizonte | 4.796.844 | **9.573** | 20/11 | A fenda de 950 km entre Brasil e África que ninguém tinha visto por dentro |
| `GIlODBvMMKE` | CanalSingularidade | 2.844.479 | **6.996** | 24/11 | O Pacífico está PARTINDO o BRASIL em DOIS |
| `pXvTcDrh8oQ` | Curioso Universo | 862.030 | 2.788 | 28/11 | Como o El Niño está dividindo o Brasil. |
| `XVwzTtk88jY` | Além da Matéria | 229.204 | 1.393 | 04/12 | O El Niño Está PARTINDO o Brasil em Dois |
| `_pw1rIe-VyQ` | O Mundo e Tudo ao Redor | — | — | — | O Oceano Pacífico está DIVIDINDO o Brasil em DOIS (manda 33 views para o nosso 002) |

[I] Uma onda de 3 semanas, de canais que não estão entre os 40 grandes, com VPH 3–20× o de qualquer vencedor clássico. A metáfora "Brasil partido/dividido" funciona tanto em geologia (fenda, placa) quanto em clima (El Niño seca no Norte × chuva no Sul). **Nosso visual (relevo 3D/satélite) é exatamente o que essa promessa pede.** Risco: a onda pode saturar (o 4º, de 04/12, já faz 1/7 do VPH do 1º). Hipótese: o tema geológico (fenda/placa) é evergreen; o "El Niño divide" vence em fevereiro.

### Palavras com lift (`palavras.csv`, corpus títulos de nicho, ≥ 12 outliers)
Alto: "a terra" 2,95 · "rio" 3,14 · "brasileira" 4,27 · "geografia" 2,70 · "e se" 2,54 · "super el" 1,83 · "terra" 1,68 · "do brasil" 1,61 · "el niño" 1,52 · "pode" 1,52 · "mais" 1,44. Baixo: "brasil" sozinho 0,80 · "história" 0,70 · "documentário" 0,49 · "mistérios" 0,78.
[I] "Brasil" funciona como **posse/escala** ("do Brasil", "brasileira"), não como tema solto. "Documentário"/"mistérios" no título derrubam.

### Fórmulas de título dos vencedores [O]
1. **Fenômeno físico em verbo ativo sobre o Brasil:** "O Pacífico está PARTINDO o BRASIL em DOIS" (`GIlODBvMMKE`).
2. **Objeto + número + "ninguém":** "A fenda de 950 km entre Brasil e África que ninguém tinha visto…" (`O2h7Xd5M7Ws`).
3. **Por que [fato cotidiano]?** "Por que os AVIÕES cruzam o OCEANO ATLÂNTICO à noite?" (`avrrP_c5cW8`, 2,1 mi, 42×); "Por que o Poço Artesiano é PROIBIDO no Brasil?" (`UmQIpPj5i4Y`, 1,03 mi).
4. **Largo + "o que esperar":** "Super EL NIÑO NO BRASIL: o que esperar?" (`BAf4EYZ1AGk`, 5,94 mi, 30,7×).
5. **Lista/catálogo "explicados":** Professor Vulcano, "Os Formatos de Tornados Mais INSANOS Explicados" (`7GE2xL75W7Q`, 929 mil, 44× a mediana do canal).
6. **Lugar + superlativo:** "Por que o Mar Cáspio é o mar mais misterioso do mundo?" (`UJLGy0ifttg`, 734 mil); "Como os Países Baixos vivem abaixo do nível do mar e não afundam" (`qBwlhRRLRWg`, 2,77 mi, 19,5×).

### Thumbs (`thumbs-analisadas.csv`, mosaicos)
- [O] Vencedores: **herói único e identificável** (avião sobre oceano, poço jorrando, Mar Cáspio contornado em fogo sobre satélite, asteroide sobre cidade) + 0–3 palavras ("SEGREDO REVELADO", "PROIBIDO POR LEI!", "NOSSO FUTURO?"). O PIPA (`UJLGy0ifttg`) é o mais próximo do nosso visual: **satélite + o lugar contornado em luz forte + nome do lugar**.
- [O] Professor Vulcano: as 5 thumbs vencedoras de tornado são **grade de ícones sem texto** (catálogo visual); os floppados com a mesma grade (`0tN4NO9KB8Y` lugares proibidos, 3.036 views) mostram que o que vendeu foi o **tema tornado em série**, não a grade.
- [O] Nossas: mapa abstrato, herói difuso (ver §1). [I] A diferença não é o número de palavras (os dois lados usam ≤ 3), é **o que o olho reconhece**: um objeto/lugar conhecido contra um campo de cor.

### Duração [O] (`duracao.csv`)
< 12 min: mediana 29.847 · 12–20: 66.751 · 20–30: 109.273 · 30–45: 157.716 · 45+: 104.101. Canal Top10 tem 52–56% outliers em **todas** as faixas ≥ 12 min. [I] Parte disso é viés de canal grande; mas até o Professor Vulcano (pequeno) varia 8–24 min sem perder. Hipótese: 14–18 min já melhora sem mudar o formato.

### Gancho (literal, transcrição Whisper)
- `BAf4EYZ1AGk` (Jubilut, El Niño) [0:05] "Em setembro de 2023, esse lago aí no meio da Amazônia secou tanto que virou quase uma poça." [0:16] "a temperatura ali dentro pulou dos 32 graus… pra 40 graus." [0:42] "Agora, guarda essa imagem, porque no mesmo mês, a 3 mil quilômetros dali…" → **cena concreta num lugar real + número + "guarda essa imagem"** antes de explicar o fenômeno.
- `UJLGy0ifttg` (PIPA, Cáspio) [0:00] "Será que é possível o mar deixar de ser oficialmente considerado um mar?" [0:07] "Em 2018 aconteceu algo… que deixou… até cientistas completamente confusos." [0:26–0:33] 3 promessas em sequência (crosta híbrida, água estranha, mistérios). → **paradoxo + data + lista de promessas** em 35 s.
- `UmQIpPj5i4Y` (Top10, poço) [0:00] "Milhões de brasileiros têm água subterrânea passando debaixo dos seus pés, mas sem autorização do Estado não podem usar…" [0:21] "quase 9 em cada 10 poços no Brasil operam fora da regularização." → **o espectador no centro + dado chocante**.
- `avrrP_c5cW8` (Top10, aviões) [0:00–0:17] três perguntas seguidas ("por que cruzam o Polo Norte mas fogem da Antártida?") e "Hoje a gente responde 10 perguntas que parecem simples".
- `HKiTTBXcqvw` (Vulcano, tornados) [0:00] "Um tornado pode ter a largura de uma garagem ou de uma cidade inteira…" [0:17] "Cada formato desses esconde um truque" [0:23] "Vamos do mais fino ao mais largo." → **comparação de escala + roteiro anunciado**.
- Floppado `9Kklxg9KAJk` (Vulcano, oceano, 2.512 views): abre com um copo de isopor desenhado; a promessa do título fica implícita. [I] Gancho que **não paga a thumb nos primeiros 10 s** flopa até no canal que acerta.

### Estrutura e edição (fichas)
- [O] Cortes/min: PIPA 15,5–16,4; Top10 11,3–12,9; E se 8,7; Jubilut 7,9; Vulcano 7,9; 100% Atômico 6,5 (podcast parado, 557 mil). Floppados do Vulcano: 0, 1,2 e **20,7**/min. [I] **Ritmo de corte não separa vencedor de floppado**; tema + embalagem separam.
- [O] Estrutura de vencedor: catálogo numerado ("10 perguntas", "do mais fino ao mais largo", capítulos "01 TORNADO CORDA") com dado grande em cartão na tela (`HKiTTBXcqvw`: "32 M LARGURA"); prova na tela (manchete de portal em `UmQIpPj5i4Y`; rótulo "LAGO TEFÉ, AMAZONAS" + termômetro em `BAf4EYZ1AGk`).
- Música/SFX: não analisados na coleta.

---

## 3. Lacuna (vencedores fazem, nós não)

| # | Lacuna | Evidência | Cabe hoje? |
|---|---|---|---|
| 1 | **Tema largo, promessa grande** (o Brasil inteiro, a Terra) em vez de ângulo de nicho (calor antes de SP) | `BAf4EYZ1AGk` 5,94 mi × nosso 010 = 2 views no mesmo tema | Sim |
| 2 | **Herói reconhecível em < 1 s** na thumb (lugar/objeto conhecido iluminado), não mapa de anomalia | `UJLGy0ifttg` satélite + Cáspio em fogo; nossas 7/8 mapa abstrato, CTR 1,7–2,7% | Sim (nosso visual de satélite serve) |
| 3 | **Verbo físico forte no título** (partindo, dividindo, afundando, rachando) | `GIlODBvMMKE` VPH 6.996; `O2h7Xd5M7Ws` VPH 9.573 | Sim |
| 4 | **Sair do El Niño em série** e alternar com geologia/biomas/desastres evergreen (mediana 3× maior) | `familias.csv` | Sim |
| 5 | **Gancho com cena concreta + número + lugar** nos 10 s (não definição) | Jubilut [0:05–0:22]; nosso 003 perde 61% em 60 s | Sim (roteiro) |
| 6 | **Catálogo numerado** ("do menor ao maior", "N lugares onde…") com cartão de dado | Vulcano 5 vencedores de tornado; Top10 "10 perguntas" | Sim, dentro do mapa |
| 7 | **Duração 14–18 min** | `duracao.csv` | Sim (mais roteiro, mais imagens: custo sobe ~40%) |
| 8 | Duração 20–30 min | idem | **mudança → amostra** |
| 9 | Apresentador/rosto na thumb (Top10, 100% Atômico, Jubilut) | `avrrP_c5cW8`, `vXAT5va1NXI` | **Não** (canal sem rosto; fora do formato) |
| 10 | Escopo mundo (Cáspio, Países Baixos, aviões) em vez de só Brasil | `UJLGy0ifttg` 734 mil, `qBwlhRRLRWg` 2,77 mi | **mudança → amostra** (a bíblia é Brasil; Hipótese: 1 em cada 4 vídeos com lugar do mundo amarrado ao Brasil) |

---

## 4. Canais pequenos/novos que pegaram
- **Professor Vulcano** (31,6 mil insc., mediana 21 mil): 11 vencedores e 4 floppados. Todo vencedor é **tornado** ou cosmo-catástrofe em catálogo "Explicados em N minutos", motion design 2D. Floppam quando sai do tema-âncora (lugares proibidos 3.036; fundo do oceano 2.512; EF5 2.419). [I] Um tema-âncora em série + catálogo.
- **Onda "Brasil partido"** (Além do Horizonte, CanalSingularidade, Curioso Universo, Além da Matéria): canais fora da lista dos 40, VPH 1.393–9.573 em novembro/dezembro (§2). [I] Provavelmente canais faceless com narração e imagens geradas; pegaram uma metáfora visual forte sobre o Brasil. Inscritos não coletados (Hipótese: pequenos/novos).
- **E Se Fosse Aqui?** (inscritos não coletados): aparece 2× nos nossos relacionados com fórmula quase igual à nossa ("O que o SUPER El Niño faz com a SUA região do Brasil? (medimos 44 anos de chuva)", "Tornados no Sul do Brasil: quantos caem de verdade?", "Quanto o Brasil CRESCEU na Era do Gelo?"). [I] Concorrente direto de formato; a diferença dele é **"SUA região" + número de escala no título**.
- **100% Atômico** (71,6 mil): corte de podcast sem edição fez 557 mil com "SUPER EL NIÑO ASSUSTADOR" (`vXAT5va1NXI`). [I] Tema quente + título de alarme vence mesmo sem produção.

## 5. Limitações
CTR/impressões só de 2 vídeos nossos; música/SFX não medidos; famílias por regex; mediana de canais de TV inflada; inscritos dos canais da onda "partindo" não coletados; os números da onda são de 11/12 (VPH = média de vida).
