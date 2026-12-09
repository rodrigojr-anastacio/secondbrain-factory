# Psicologia (visão ampla) · ANÁLISE · 08/12/2026

**Resumo**
1. A visão ampla **confirma "desapego e paz interior"** (psicologia-canais) e **não confirma "Every X Explained"** (novo-canal), mas pede para **alargar** o nicho: o que pega é o **mundo interior em 2ª pessoa** (desapego, solidão, pessoas sensíveis, mente que repete, explicar-se demais, silêncio), não só desapego.
2. Aparece um **3º caminho**, o formato **"Psychology of X"** (PsychToons e clones): 18 vídeos acima de 3× a mediana entre ago. e out. de 2026, mas **esfriou em novembro** (mediana mensal 98k → 17k) e já é copiado ao pé da letra. Serve como **fórmula de título dentro do nicho 1**, não como canal.
3. **Recomendação:** canal **en** de **"por que a sua mente faz isso"**: ensaio de **11–14 min** em 2ª pessoa, cada vídeo ancorado num **estudo real nomeado** (pago no 1º minuto), **stock real (Pexels) + IA ilustrativa**, ~**US$ 1–1,5/vídeo**. 8 ideias em `PROPOSTA.md`.
4. Maior risco: YMYL (saúde mental) e "conteúdo inautêntico" (o nicho é cheio de clones com o mesmo título). Mitigação: nada clínico/diagnóstico, estudo citado na tela, título nunca copiado de clone.

Fontes: só esta pasta (coleta de 08/12/2026: 33 termos en-US, 1413 vídeos vistos, 8602 vídeos de 12 meses de 40 canais, home R1–R4, 703 sugestões de autocomplete, 48 thumbs em 4 mosaicos). Scripts desta análise: `analise.py` (saída em `analise-saida.txt`) e `padroes.py`. **[O]** = observado nos dados; **[I]** = inferência minha; **Hipótese** = sem dado.

**Limitações [O]:** mediana do canal e "× mediana" só existem para os 40 canais de `canais.csv`; vídeos de canais fora dessa lista aparecem com "mediana n/d" (views reais, mas sem prova de outlier). A classificação por família é regex no título (`familias.py`). Views de novembro são de vídeos mais novos (≤ 38 dias), o que puxa a mediana mensal para baixo.

## 1. Mapa das famílias de subnicho

Colunas: aparições na busca / relacionados / home R2–R4 (`familias.md`); longos ≤ 400 dias na coleta (n, mediana de views, nº com VPH > 500); nos 40 canais em 12 meses: % de longos ≥ 3× a mediana do canal; autocomplete = nº de sugestões da família.

| Família | busca | rel. | home | n ≤400d | mediana | VPH>500 | % ≥3× (12m, canais) | autocomplete | Saturação [I] |
|---|---|---|---|---|---|---|---|---|---|
| Jung/sombra/filosofia | 63 | 68 | 22 | 63 | 304k | 0 | 27% (7 canais, 728 vídeos) | 22 | **alta**: 4 canais publicando 1–2/dia, títulos copiados entre si |
| Desapego/paz/solidão | 79 | 26 | 15 | 37 | 107k | 2 | 10% (20 canais) | 44 | média: muitos canais pequenos, tema puxado pela home |
| Sensível/empata/introvertido | 52 | 14 | 4 | 11 | 180k | 3 | **31%** (8 canais) | 21 | **baixa**: pouca oferta, maior lift de palavra |
| Narcisista/psicopata/trauma | 57 | 85 | 35 | 47 | 309k | 12 | 12% (27 canais) | 30 | alta e com rosto (Ramani, Dr. Ana, LADbible) |
| Dark psychology/manipulação | 27 | 26 | 12 | 27 | 383k | 4 | 16% (28 canais) | **88** | alta (Chase Hughes, DOAC, clones "100 Dark…") |
| Linguagem corporal/atração | 41 | 40 | 14 | 34 | 251k | 3 | 14% (32 canais) | 60 | alta (WIRED, Charisma on Command) |
| Vieses/experimentos/fatos | 64 | 16 | 3 | 18 | 458k | 6 | 26% (15 canais) | 34 | média; a home quase não empurra (3) |
| Apego/infância/família | 16 | 27 | 6 | 17 | 168k | 2 | 19% | 14 | média, terapeutas com rosto |
| Ansiedade/overthinking/mente | 56 | 56 | 28 | 41 | 325k | 11 | 21% (27 canais) | 33 | média; parte é clínica (TOC, TDAH) |
| Hábitos/dopamina/cérebro | 72 | 42 | 7 | 35 | **785k** | 9 | 19% | 22 | alta, dominada por podcasts/neurocientistas com rosto |
| Criminologia/mentira | 28 | 2 | 1 | 8 | 426k | 1 | 10% | 25 | alta (JCS, Insider, LADbible); home não empurra |
| Tipos/"Every X Explained" | 15 | 16 | 8 | 11 | 286k | 2 | 29% (17 canais), mas o padrão "every/all X explained" é 37 vídeos de **3 canais** | 79* | concentrada num dono (EverythingProfessor) |

\* o autocomplete de "tipos" é inflado por "signs" (123 sugestões com "signs", muitas de zodíaco/atração), não por "explained" (43).

**Leitura [O]:** a home, depois de 5–15 vídeos assistidos, empurra sobretudo **ansiedade/mente (41), Jung (27), desapego (25), narcisista (42, concentrado na R4)**. Vieses/experimentos, criminologia e "every X" quase não aparecem na home (3, 3 e 9): têm busca, mas o grafo de recomendação não os conecta a este público.

### Canais pequenos/novos que pegam [O] (`canais.csv` + 12 m)
| Canal | Inscritos · criado | Mediana últ. 30 | % ≥3× | Acertos (views, × mediana) | Família |
|---|---|---|---|---|---|
| Jung Thoughts | 162k · 12/2024 | 7,4k | 26% | "The Day You Stop Romanticizing People" 3,14 mi (423×); "Stop Trying to Be Understood" 2,11 mi (285×) | Jung + desapego |
| Jung at Night | 71k · **12/2025** | 10,6k | **39%** | "When Someone Lives Too Much in Your Mind" 1,47 mi (139×) | Jung + mente/sono |
| The Shadow Work | 286k · 01/2024 | 9,7k | 29% | "Focus Only On Yourself…" 2,21 mi (228×) | Jung |
| PsychToons | 247k · 2015 (virou em 08/2026) | 24k | 22% | "Psychology of Discipline" 5,78 mi (239×); "…Go Quiet When They're Hurt" 2,38 mi (99×); "Why Some People Are Meant to Walk Alone" 1,34 mi (55×) | "Psychology of X" |
| EverythingProfessor | 725k · 01/2025 | 58k | **47%** | "Every Mental Disorder…Explained" 6,71 mi (115×) | Every X |
| How Talks | 67k · 2022 | 1,4k | 25% | "99 Psychology Facts About Human Behavior" 151k (105×) | fatos |
| Fora da lista (sem mediana): Apex Psychology ("…People Who Are Too Aware" 2,96 mi), Psychology Simplified ("…People Who Love Staying At Home" 3,19 mi, 3 min), QuiteSolace ("The Law of Detachment" 732k, 6 vídeos no canal), Deep Primate ("Psychology of Intelligence…" 2,79 mi) | | | | | |

## 2. O que a visão ampla diz das 2 propostas anteriores

| | "Every X Explained" (novo-canal) | "Desapego e paz interior" (psicologia-canais) |
|---|---|---|
| Home R2–R4 (vídeos únicos) | 9 (tipos/every) [O] | 25 desapego + 41 mente + 27 Jung [O] |
| Busca ≤ 400 d com o padrão | 6 vídeos, 5 canais, mediana 337k [O] | 37 vídeos, 33 canais, mediana 107k; + "sensível" 11 (180k) e "overthinking" 41 (325k) [O] |
| % ≥ 3× nos canais (12 m) | 49%, mas **3 canais**; EverythingProfessor caindo (mediana mensal 189k em jun → 39k em nov) [O] | 10% desapego puro; **31% sensível**; 21% mente [O] |
| Palavras com lift (títulos de nicho) | "explained" sem lift; "types" 2,1 [O] | "sensitive person" 14,1; "highly sensitive" 7,7; "self esteem" 7,6; "your mind" 6,8; "let" 2,4 [O] |
| Veredito | **Não confirmada** como canal: o sinal é de um dono só e o público não chega a ela pela home. Pode virar 1 vídeo-formato eventual. [I] | **Confirmada, alargada**: desapego sozinho tem taxa de outlier baixa (10%); somado a sensíveis/mente/explicar-se, o público é o mesmo (os mesmos canais Jung acertam nos 4 temas). [I] |

**3º caminho: "Psychology of X"** [O]: 54 vídeos ≤ 400 d na coleta em 36 canais, mediana 166k, 9 com VPH > 500; o PsychToons trocou o formato em ago/2026 e saiu de mediana mensal 1–2k (jun/jul) para 98k (ago), 79k (set), 75k (out), e depois **17k (nov) e 12k (dez)**. Clones já repetem o título literal ("Psychology of Verbal Intelligence…" no PsychToons 2,29 mi e no PsychDoodle 1,15 mi; "…Imagine Fake Scenarios" em 2 canais). [I] Onda de ~3 meses que já está sendo clonada e esfria; entrar agora com o mesmo formato é chegar tarde. O que sobrevive: os temas de mundo interior dele ("go quiet when hurt", "walk alone", "self-worth") acertam mais que os de "habilidade" (liderança 64k, sorte 27k).

## 3. Palavras com lift (corpus `titulos_de_nicho`, ≥ 8 outliers) [O]
- **Fortes para o nicho 1:** sensitive person (14,1), sensitive (9,4), highly sensitive (7,7), self esteem (7,6), your mind (6,8), signs you (3,1), signs you're (2,4), let (2,4), mind (2,7), finally (1,9).
- **Formato longo de dormir:** fall asleep / asleep to (3,0), sleep (2,0): é o modelo do Jung at Night (2 h). [I] Fora do nosso molde (ensaio de 12 min), mas dá um "versão de dormir" barata no futuro (**Hipótese**).
- **Clínico (evitar no início, YMYL):** disorder (6,7), personality disorder (6,1), childhood trauma (4,4), stress (4,6), anxiety (2,2), covert (3,7, de "covert narcissist").
- "crash course" (3,4) e "course psychology" são do CrashCourse (ruído).
- Autocomplete [O]: psychology 158, signs 123, never 105, people 89, dark 89, explained 43, alone 18, narcissist 16.

## 4. Famílias de thumb (mosaicos 1–4, `thumbs.csv`) [O]
| Família | Exemplos | Texto | Para nós [I] |
|---|---|---|---|
| Animação flat com título grande (TED-Ed, CrashCourse) | "HOW ISOLATION CHANGES YOUR BRAIN", "The PHILOSOPHY of STOICISM" | 4–6 palavras | padrão de canal grande, ilegível no celular para nós |
| Bonequinho fofo (Psych2Go, Sprouts, PsychToons) | "DARK EMPATH", "4 TYPES of INTROVERT", "DO IT ANYWAY" (igual em PsychToons e Psyphoria) | 2–4 palavras | saturado e copiado entre canais |
| Rosto de especialista + caixa de texto (MedCircle/Ramani, Jay Shetty) | "SIGNS YOU'RE DATING A NARCISSIST" | 4–5 | exige rosto real: não temos |
| Palco TED sem texto | 7 thumbs sem texto | 0 | não se aplica |
| Pintura escura + serifa branca (canais Jung, mosaicos da coleta anterior) | "Focus Only On Yourself" | frase | a mais copiada do nicho; evitar |
- 19 de 48 thumbs com ≤ 3 palavras. **Lacuna [I]:** quase não há **foto real (stock) de uma pessoa comum num momento íntimo** (cama de madrugada, celular na mão, silêncio à mesa) com 1–2 palavras. Ninguém no mosaico usa foto cinematográfica: é o espaço para o nosso "stock real + IA".

## 5. YMYL / risco de política por família [I]
| Família | Risco | Por quê |
|---|---|---|
| Desapego, solidão, explicar-se, silêncio, romantizar | baixo | autoconhecimento, sem diagnóstico |
| Sensíveis/empatas | baixo-médio | evitar "HSP vs autismo" (diagnóstico) |
| Overthinking/mente | médio | não confundir com TOC/ansiedade clínica; frase de "procure ajuda" quando tocar no clínico |
| Narcisista/psicopata/trauma | alto | diagnóstico à distância, casos reais (assédio/difamação), sensibilidade |
| Dark psychology | médio-alto | "táticas para manipular" pode cair em conteúdo nocivo/enganoso; precisa ângulo defensivo |
| Ansiedade/depressão/TDAH clínicos | alto | YMYL pleno; o YouTube privilegia fontes de saúde |
| Todos | médio | "conteúdo inautêntico/repetitivo": o nicho tem dezenas de clones com título igual; cada vídeo precisa de estudo próprio e roteiro original (`conhecimento/politicas-youtube.md`) |

## 6. Top 3 nichos (nota 0–10 = média geométrica de Demanda × Encaixe stock+IA × Espaço/Urgência) [I]
| # | Nicho | D | E | U | Nota | Evidência-chave |
|---|---|---|---|---|---|---|
| 1 | **Mundo interior em 2ª pessoa ("why your mind does this", com estudo)**: desapego + solidão + sensíveis + mente que repete + explicar-se | 8 | 8 | 7 | **7,6** | home empurra 66 vídeos dessas famílias; sensível 31% ≥3×; Jung Thoughts/Jung at Night acertam 139–423× com esses temas; lift "sensitive person" 14× |
| 2 | "Psychology of X" (traço/habilidade com promessa de ganho) | 8 | 7 | 4 | **6,1** | 18 acertos do PsychToons em 3 meses, mas mediana caiu para 17k em nov e há clones literais |
| 3 | Dark psychology / manipulação (ângulo defensivo) | 8 | 7 | 4 | **6,1** | autocomplete "dark" 89; mediana 383k; mas 16% ≥3× nos canais, dominado por rostos e clones "100 Dark…", risco médio-alto |
| — | Every X Explained | 6 | 8 | 3 | 5,2 | 1 dono, em queda; home quase não mostra |

## 7. Recomendação
- **Nicho:** #1 "por que a sua mente faz isso" (mundo interior), en.
- **Idioma:** **en** (matriz do `novo-canal`: en 7,05 > es 6,70; esta coleta é só en-US e confirma demanda alta lá). [O na matriz anterior; I aqui]
- **Formato:** ensaio narrado em 2ª pessoa, **um estudo real por vídeo** pago no 1º minuto (experimento com nome, ano e número), depois 4–6 "porquês" e um fecho prático não clínico. Títulos curtos de pergunta/afirmação ("Why…", "What happens when…"), sem "– Carl Jung" (é a assinatura dos clones) e sem copiar "Psychology of People Who…" literal.
- **Duração:** **11–14 min** (os acertos ensaísticos do PsychToons têm 10–18 min; os Jung de 40+ min dependem de volume diário que não faremos). [O/I]
- **Visual:** stock real cinematográfico (Pexels, ~50%: pessoas comuns em momentos íntimos) + IA ilustrativa para conceitos/experimentos (~35%) + texto/gráfico do estudo (~15%). Thumb: foto real de 1 pessoa num momento reconhecível + 1–2 palavras (lacuna no mosaico). **Hipótese** até testar.
- **Voz:** narrador calmo masculino ou feminino en (Fish), ritmo lento.
- **Custo/vídeo:** voz Fish ~US$ 1 + imagens IA (Codex US$ 0 ou fal ~US$ 0,3–0,5) + stock US$ 0 + render Runpod ~US$ 0,1 ≈ **US$ 1–1,5** (R$ 6–9). [I, custos de referência da fábrica]
- **Ritmo:** 2 vídeos/semana (não competir em volume com clones; qualidade + estudo).
- **Próximo passo:** crivo independente (GPT) sobre as 8 ideias; depois fase 1 (amostras: 1 roteiro + 2 thumbs, teto ~US$ 3) se o Rodrigo aprovar.
