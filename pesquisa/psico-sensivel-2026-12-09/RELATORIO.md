# "Sensitive person": anatomia dos vencedores · análise 09/12/2026

Entrada: coleta desta pasta (`COLETA.md`). Base:
- `vencedores.csv`: 415 vídeos do tema (≥ 8 min, ≤ 18 meses). **Vencedor** = ≥ 3× a mediana do canal ou VPH > 500 (263). **Floppado** = ≤ 0,5× a mediana (152).
- `fichas/`: 15 vencedores (w01–w15) e 3 floppados (f1–f3, só f1/f2 transcritos) com transcrição Whisper, contagem de cortes e folhas de quadros.
- Mosaicos novos de thumbs do tema: `thumbs/mosaico-nicho-venc.jpg` e `thumbs/mosaico-nicho-flop.jpg` (16 cada, numerados; lista em `thumbs/nicho/venc.csv` e `flop.csv`).

Legenda: **[O]** observado (id + tempo) · **[I]** inferência · **Hipótese** = sem dado suficiente.

**Limites (ler antes):**
- n de fichas pequeno: 15 vencedores × 2 floppados transcritos. As comparações vencedor × floppado de gancho e edição são **fracas**; as de título, duração e thumb usam n maior (152–263).
- "Floppado" é relativo ao canal: canal grande (PsychToons, Mindset Mentor, DoctorRamani) flopa com 15 mil views. Parte da diferença é o canal, não o vídeo.
- 3 canais de Jung sem rosto (Timeless Truths, Inspire and Thrive, Human Nature Code) somam 75 dos 263 vencedores. O "tema" é em boa parte a vertente **empath + Jung**.
- Cortes por detecção de cena (limiar 0,3): **subconta** ilustração sobre fundo fixo e Ken Burns lento. Ex.: f2 troca de pose a cada 2–4 s, mas mede 0,4 corte/min.

---

## 1. Gancho

### Os primeiros 30–60 s (literal, resumido nas falas-chave)
| id | Vídeo | Abertura literal | Tipo |
|---|---|---|---|
| w01 `7jBy6_KSCXg` | Apex, Too Aware (2,96 mi, 177×) | [0:00] "There is a certain kind of person who is very strange. They walk into a room and almost instantly feel that something is off." [0:22] "Many people think this kind of observation is a superpower… [0:26] But the truth is, this sharp awareness is actually a psychological trap." | A retrato 3ª pessoa + cena |
| w02 `tfbM6vYsW9g` | HealthyGamer, Overthinkers (2,2 mi) | [0:01] "When I was a third year psychiatry resident, I had a group of patients…" [1:24] "…the supervisor … is essentially firing me." | D história (clínica, do próprio host) |
| w03 `JJqHqWvA-8k` | Big Think, empathic drained (1,4 mi) | [0:00] "Feelings aren't optional. You don't get to decide if you have them or not." | E tese |
| w04 `mR-svVBD18M` | Jung Thoughts, Healed Empath (1,1 mi, 150×) | [0:00] "You've been told that psychological healing transforms you into something gentle… [0:09] This is a comfortable lie. [0:11] Carl Jung spent decades documenting…" | B mito derrubado |
| w05 `SoXWxrvXB1A` | Kee, Deep Thinkers (897 mil, 87×) | [0:05] "There's a quiet kind of person who doesn't always fit easily into the noise of the world. They listen more than they speak." | A |
| w06 `Q0QniOd7BAk` | Mythic Psyche, Deep Thinkers (593 mil, 253×) | [0:14] "Have you ever felt like your mind won't stop moving?… [0:41] You think, and then you think about the fact that you're thinking." | C pergunta "você" + sintoma |
| w07 `lEuMw1EtZdg` | Kati Morton, Hypervigilance (547 mil) | [0:00] "Do you ever hear the tiniest change in someone's voice and immediately think shit, they're mad at me?" [0:51] "…today you just get, okay, period." | C |
| w08 `ITTZCEkl3z8` | Psychtify, Fed-Up Empath (541 mil, 376×) | [0:00] "There is a moment that almost no one talks about… [0:16] But psychologically, it is an earthquake. [0:20] Carl Jung discovered…" | A (momento) + autoridade |
| w09 `vBAgry5eA2M` | Conquering, HSP vs autism (408 mil) | [0:00] "Back in 1996, a book was published… [0:07] The Highly Sensitive Person by Dr. Elaine Aron… [0:39] But what if that was only chapter one?" | D história com data |
| w10 `WliaCmyN7qg` | PsycheCore, Empaths heal (396 mil, 354×) | [0:05] "Have you ever wondered why you absorb everyone's emotions until you can't breathe?… [0:16] According to Carl Jung, you're trapped…" | C + autoridade |
| w11 `XnBy03POYio` | Intueas, Sophia Empath (298 mil) | [0:00] "Most people who call themselves empaths are describing sensitivity… [0:10] But Carl Jung identified something far beyond…" | B |
| w12 `bdEGtsZ_5Rc` | Surreal Mind, Healed Empath (278 mil) | [0:00] "They tell you that healing will make you softer… [0:07] but Carl Jung discovered something that will shatter this illusion." | B (mesmo molde de w04) |
| w13 `jHWf4FnM9e4` | Aperture, Depressing Deep Thinkers (580 mil) | [0:00] "There was once a young woman named Cassandra…" [0:23] "Like many deep thinkers today…" | D mito |
| w14 `2GkOFwJHWQc` | Pursuit of Wonder, Go Quiet (149 mil; vencedor só por VPH) | [0:00] "In every moment that you communicate with someone, you are performing a kind of miracle." | E |
| w15 `nESlhOL7Jug` | Human Nature Code, Never Break an Empath (162 mil, 237×) | [0:00] "There is a highly specific, dangerous mutation of human behavior… [0:07] Think about the person in your life who feels everything… [0:31] That is a catastrophic tactical error." | A + "você" |
| **f1** `7JkHSqduKDY` | Mindset Mentor, Too Aware (15 mil, 0,45×) | [0:00] "If I'm being honest, you were never supposed to know this much…" [0:39] "in today's episode…" (vira excesso de notícias) | tese "você" + **desvio do título** |
| **f2** `Zk9A4Wq-kfo` | PsychToons, Cry Easily (1,9 mil, 0,09×) | [0:00] "There's a certain kind of person who cries easily, and they hate it more than anyone watching them ever could." | A (igual a w01) |

### Frequência (vencedores n = 15; floppados transcritos n = 2)
| Tipo | Vencedores | Floppados |
|---|---|---|
| A · retrato em 3ª pessoa / "há um momento" + cena reconhecível | 4 (w01, w05, w08, w15) | 1 (f2) |
| B · mito derrubado ("te disseram X; é mentira") | 3 (w04, w11, w12) | 0 |
| C · pergunta "você já…" + sintoma concreto | 3 (w06, w07, w10) | 0 |
| D · história (clínica, livro com data, mito) | 3 (w02, w09, w13) | 0 |
| E · tese abstrata | 2 (w03, w14, ambos canais-marca grandes) | 1 (f1) |

- [O] **Virada contraintuitiva até 0:31** ("parece X, mas é Y") em 12 de 15 vencedores (w01 0:26, w04 0:09, w07 0:05, w08 0:24, w09 0:39, w10 0:16, w11 0:10, w12 0:07, w15 0:31, w02, w13, w05). **Também está no f2 (0:47)**. É obrigatória, mas **não separa** vencedor de floppado.
- [O] **Autoridade nomeada até 0:20:** Jung em 6/15 (w04, w08, w10, w11, w12; w15 não cita). É o "selo" da vertente empath+Jung, não um estudo.
- [O] **"Estudo nomeado com número até 1:00" (hipótese da proposta anterior): 0 de 15 vencedores.** O mais perto é w09 (livro de 1996 + autora, 0:00–0:07), 1/15. Os vídeos com mais estudos (w02 9 menções, w14 9, w03 8, w09 8) trazem os estudos **no meio**, não no gancho. **Veredito: a hipótese não se sustenta; tirar como regra.** (Não há dado de que prejudique; só não é padrão de vencedor.)
- [O] Os mesmos tipos aparecem nos floppados (f2 = tipo A, como w01). [I] O gancho é condição necessária; o que separou w01 de f2 foi canal/embalagem (mesma fórmula de título, ver §6), não o texto da abertura.
- [O] **f1 não paga o título:** "Too Aware" vira "consumo de notícias" (0:39–0:48). Mesmo título de w01 (2,96 mi × 15 mil). [I] Promessa traída é o único defeito de gancho visível nos floppados.

### Quando o título é pago
[O] w07 0:00, w15 0:07, w12 0:12, w10 0:16, w13 0:23, w04 0:24, w08 0:24, w05 0:25, w09 0:29, w01 1:10 (explícito; a cena já é o título em 0:02), w11 1:22. **Mediana ≈ 0:24.** f1: nunca.

### 5 melhores exemplos literais
1. **w07 [0:00]** "Do you ever hear the tiniest change in someone's voice and immediately think … they're mad at me?" → cena + título pago no 1º segundo.
2. **w01 [0:02–0:26]** "They walk into a room and almost instantly feel that something is off… An avoided glance. A forced smile… this sharp awareness is actually a psychological trap."
3. **w04 [0:00–0:11]** "You've been told that psychological healing transforms you into something gentle… This is a comfortable lie."
4. **w06 [0:14–0:42]** "Have you ever felt like your mind won't stop moving?… You think, and then you think about the fact that you're thinking."
5. **w09 [0:00–0:39]** "Back in 1996, a book was published… The Highly Sensitive Person… But what if that was only chapter one?"

---

## 2. Roteiro

### Medidas (fichas)
| | wpm | "you/your" por 100 palavras | Jung/autores | estudos citados |
|---|---|---|---|---|
| Vencedores (15) | **mediana 157** (120–197); narrados sem rosto 151 | 0,0–8,7 (mediana 3,3) | 0–29 | 0–9 |
| f1 / f2 | 187 / 161 | 5,3 / 2,5 | 0 | 0 / 3 |

- [O] Narração sem rosto lenta: w10 120, w08 134, w12 136, w15 138, w06 142 wpm. Hosts falam mais rápido (w02 197, w03 192, w07 181). Para 25 min a 145–155 wpm: **~3.600–3.900 palavras**.
- [O] 2ª pessoa forte nos Jung/ensaio (w04 8,7, w15 7,5, w06 7,4); 3ª pessoa em w01 (0,8). As duas vencem; [I] o que importa é a cena reconhecível, não o pronome.

### Estrutura macro dos vencedores longos (≥ 18 min)
| Modelo | Vídeos | Como sustenta 20–30 min |
|---|---|---|
| **Estágios / transformação** (ferido → despertar → soberano) | w04 (Stage one 6:29), w08 (Part two 5:07; Stage 1/2/3 5:46–8:44; Part three 10:21; Part four 14:55), w12 (Stage 2 9:38), w15 (final phase 8:16, "door slam") | arco com progresso: cada bloco é um degrau; "Before we dive into what X becomes, we need to understand what they were" (w12 0:45) |
| **Lista de sinais + perigos** | w11 (sinais 3:41/5:59/8:19… "The second danger" 23:32, "third danger" 25:05), w01 (sinais até ~10 min, depois 3 regras 13:09–13:56) | lista numerada + bloco de "lado sombrio" + virada prática |
| **Ensaio contínuo** | w05, w06, w13, w14 | fio emocional (sintoma → origem → neurociência leve DMN/cortisol → beleza/custo → aceitação); w13 abre com mito e volta a ele |
| **Host explicativo** | w02, w03, w07, w09 | caso clínico/pessoal + estudos + 3–5 passos práticos no fim (w09 25:23–27:31; w07 23:54/25:00; w02 13:55/22:41/24:36) |

- [O] **Bloco prático no último quarto** em 6/15 (w01, w02, w07, w09, w11 "dangers", w12). [O] **Fecho aforístico** que fecha o título: w04 [19:02] "this is what a healed empath actually becomes"; w06 [27:39] "You were never meant to think your way to peace…"; w15 [29:41].
- [O] **CTA mínimo e só no fim:** w01 [16:01] subscribe; w10 [18:22] "Comment below…"; w12 [27:17] "comment below, I am awake" + venda de e-book; w11 [31:02] produto. Patrocínio no meio só em hosts (w02 2:30). [O] Nenhum vencedor pede inscrição no gancho.
- [I] O que segura 25 min não é densidade de dados; é **progressão** (estágios ou sinais numerados) com **cena concreta em cada bloco** e uma **virada para o lado sombrio** perto de 2/3.

### Modelo proposto para 20–30 min (25 min ≈ 3.750 palavras)
| Tempo | Bloco | Evidência |
|---|---|---|
| 0:00–0:30 | Cena reconhecível (tipo A ou C) + virada contraintuitiva; título pago até 0:25 | 12/15 com virada ≤ 0:31; mediana de pagamento 0:24 (§1) |
| 0:30–1:15 | Promessa do percurso ("vamos ver de onde vem, os N sinais/estágios e o preço") | w01 1:10, w07 0:24, w11 1:22 |
| 1:15–4:00 | Origem (temperamento, infância) com 1 fonte nomeada **aqui** (ex.: Aron 1996), não no gancho | w01 1:19 "First… the origin"; w12 0:45; w09 |
| 4:00–17:00 | 5–7 sinais **ou** 3–4 estágios, 2–3 min cada: cena → mecanismo → custo → mini-gancho para o próximo | w11, w08, w04, w12, w01 |
| 17:00–21:00 | Lado sombrio / armadilha ("os 3 perigos") | w11 23:32–25:05; w01 "psychological trap" |
| 21:00–24:00 | Virada prática: 3 regras curtas, sem prescrição clínica | w01 13:09–13:56; w07 23:54; w09 25:23 |
| 24:00–25:00 | Fecho aforístico que devolve o título + CTA de 1 frase (comentário) | w04 19:02; w06 27:39; w10 18:22 |

---

## 3. Edição

### Medidas (detector de cena, ver limite)
| | cortes/min (vídeo) | plano médio 1º min | tipo de imagem [O folhas de quadros] |
|---|---|---|---|
| w01 | 14,3 | 3,5 s | mascote ilustrado + personagem, cena muda a cada 2–4 s |
| w08 | 34,5 | 5,0 s | pinturas/gravuras antigas (domínio público) + legenda palavra a palavra com emoji |
| w14 | 12,1 | 5,0 s | (canal-marca animado) |
| w13 | 9,6 | 4,6 s | — |
| w03 / w05 | 5,4 / 4,9 | 6,7 / 4,6 s | entrevista Big Think / — |
| w04 | 0,1 | 30 s | 1 pintura IA escura (silhueta) por ~25 s com Ken Burns + legenda CAIXA ALTA no rodapé |
| w06 | 0,9 | 60 s | boneco de traço simples em cenas escuras, poucas imagens, legenda pequena |
| w15 | 0,0 | 60 s | **apresentador IA fixo, mesmo plano por 29 min** (237×) |
| w07 / w11 / w09 / w02 | ~0 | 60 s | host falando / imagem fixa |
| **Vencedores (15)** | **mediana 0,9; 0–34,5** | | |
| f1 / f2 / f3 | 2,1 / 0,4 / 4,0 | 20 / 60 / 3,5 s | f1 podcast com B-roll de stock no 1º minuto, depois host fixo; f2 boneco careca em fundo creme, troca de pose a cada 2–4 s |

- [O] **Ritmo de corte não separa** vencedor de floppado: 5 de 15 vencedores são praticamente estáticos (w04, w07, w11, w15, w02) e f3 corta mais que 9 vencedores.
- [O] **Legenda queimada na tela** em w04, w06, w08, f1, f2: está nos dois lados, não separa.
- [O] **Abertura mais rápida que o resto** em w01 (3,5 s × 4,2 s) e w05 (4,6 × 12,1 s); f1 também acelera no 1º min (stock) e flopa.
- [O] Estética dominante nos vencedores sem rosto: **escuro/sépia/pinturesco** (w04, w08, w12 mosaicos; thumbs 5, 6, 12, 13) ou **ilustração simples com personagem triste** (w01, w06).
- Música e movimento de câmera: **não medidos** nesta coleta.
- [I] Neste tema, a edição é "suficiente" e barata; o que decide é embalagem + promessa paga. Não vale gastar em 14 cortes/min.

### Especificação proposta (nosso pipeline: Remotion + imagens Codex/stock + voz)
- Abertura 0:00–1:00: plano de **3–5 s** (12–15 imagens), cena literal do texto.
- Corpo: plano de **8–15 s** com Ken Burns lento (≈ 100–150 imagens em 25 min); cartela de título a cada bloco ("SIGN 3 / STAGE 2") como respiro visual.
- Estética **própria do canal** (não o boneco de cabeça redonda do `historia-ptbr`, nem o mascote da Apex): ex.: ilustração de traço fino/aquarela escura com 1 personagem recorrente, ou gravura domínio público tratada.
- Legenda queimada discreta (2–4 palavras, palavra-chave destacada); sem emoji.
- Trilha ambiente baixa (piano/drone), sem SFX de impacto [Hipótese: não medido].
- **Custo estimado/vídeo de 25 min:** voz Fish ~US$ 2 (≈ US$ 1 por 12 min) + imagens Codex US$ 0 (cota Plus; fallback fal ~US$ 0,04/img → até ~US$ 6) + render Runpod ~US$ 0,10–0,30 ≈ **US$ 2,5 (~R$ 14) com Codex; até ~US$ 9 com fal**. Kokoro local zera a voz, se a qualidade passar.

---

## 4. Duração: 20–30 min se sustenta?
**Sim, com dado; 30–45 min não.**

| Faixa | Vencedores | Floppados | % vencedor entre classificados |
|---|---|---|---|
| 8–12 min | 76 | 67 | 53% |
| 12–20 | 52 | 27 | 66% |
| **20–30** | **76** | **27** | **74%** |
| 30–45 | 27 | 9 | 75% (n pequeno) |
| 45+ | 32 | 22 | 59% |
(fonte `vencedores.csv`; mediana de duração: vencedores 21,1 min × floppados 12,7 min)

- [O] Títulos do tema nos 12 meses dos canais (`videos-canais-12m.csv`, filtro de título "sensitive/empath/deep thinker/overthink…"): % ≥ 3× por faixa: 8–12 **28%** (n 180) · 12–20 **28%** (n 47) · 20–30 **26%** (n 92) · 30–45 **12,5%** (n 32). Mediana de views: 6,2 mil · 20,1 mil · 7,5 mil · 7,3 mil.
- [O] Todos os vídeos dos canais (`duracao.csv`): % ≥ 3× quase plano: <12 16,5% · 12–20 15,9% · 20–30 17,8% · 30–45 18,8% (n 850–2.668).
- [O] **Dentro do mesmo canal**: em 12 de 16 canais com ≥ 5 vídeos em cada faixa, a mediana (× mediana do canal) de 20–30 min supera a de < 20 min (ex.: Kati Morton 1,16 × 0,68; UNDERSTANDABLE 1,08 × 0,34; Jett Franzen 2,03 × 1,13; Jung Thoughts empata 1,65).
- [I] 20–30 min **não é penalizado** em taxa de acerto e ganha em tempo de exibição e anúncios. Ressalva: os vencedores de 20–30 são muito Jung/empath sem rosto (Jung Thoughts tem 169 vídeos nessa faixa).

---

## 5. Thumbs (mosaicos `thumbs/mosaico-nicho-venc.jpg` × `mosaico-nicho-flop.jpg`)
| | Vencedores (16) | Floppados (16) |
|---|---|---|
| Palavras na thumb | mediana **4,5** (2–8); ≤ 3 palavras: 5/16 | mediana 3,5 (1–7); ≤ 3: 8/16 |
| Texto = núcleo do título | 13/16 | 9/16 |
| Rosto real de host | 3/16 (#3, #11, #16) + 2 apresentador IA (#8, #10) | **8/16** (#2, #4, #6, #9, #10, #11, #12, #15) |
| Ilustração com personagem | 5/16, **4 tristes/chorando** (#1, #9, #14, #15) | 5/16, 1 triste (#16), resto neutro/fofo (#1, #7, #14) |
| Pintura/IA escura com silhueta | **5/16** (#4, #5, #6, #12, #13) | 0/16 |
| Fundo | escuro em 9/16; texto branco/amarelo/laranja | cores vivas (laranja, vermelho, roxo, rosa, turquesa) em 6/16 |
| Frase em 1ª/2ª pessoa (fala interior) | 4/16 (#8 "YOU BROKE THE WRONG SOUL", #10, #12 "You're Not An Empath Anymore", #13 "I Don't Care Anymore") | 1/16 (#2) |

- [O] A regra geral "≤ 3 palavras" **não separa** aqui (floppados têm menos palavras).
- [O] Rosto de host é mais comum nos floppados [I] em parte porque são canais grandes com mediana alta (viés da classe).
- [O] #11 usa a imagem do Dr. Gabor Maté em canal que não é dele (“Dr Gabor Maté Inner Healing”). Não fazer.

### 3 padrões recomendados (sem cópia literal)
1. **Personagem ilustrado triste/sobrecarregado + 2–4 palavras do "quem"** (ex.: estrutura "PEOPLE WHO ___"). Evidência: venc #1, #9, #14, #15; "cry easily" venceu em 3 canais (Elevate 1.991×, UnordinaryMind 131×, Mindful Rage 130×). Diferenciar: traço e personagem próprios, nunca o mascote da Apex nem o boneco do `historia-ptbr`.
2. **Pintura escura com silhueta solitária + frase de consequência curta.** Evidência: 5/16 venc × 0/16 flop (#4, #5, #6, #12, #13). Evitar "MOST DANGEROUS EMPATH" (clonado, ver §6).
3. **Fala interior entre aspas sobre imagem quase vazia** ("I stopped explaining myself" no estilo, não essas palavras). Evidência: 4/16 venc × 1/16 flop. **Hipótese** (n pequeno): vale como 3º par no teste A/B/C.

---

## 6. Títulos
| Elemento | Vencedores (263) | Floppados (152) | Lift |
|---|---|---|---|
| "deep think(er)" | 4,6% (12) | 1,3% | **3,47** |
| "signs" | 6,1% (16) | 3,9% | 1,54 |
| danger/dark/never/brutal | 16,7% (44) | 11,2% | 1,50 |
| "empath" | 73,8% (194) | 53,9% | 1,37 |
| "highly / HSP" | 4,2% (11) | 3,3% | 1,27 |
| "Jung" | 36,9% | 43,4% | 0,85 |
| you/your | 16,3% | 21,1% | 0,78 |
| "people who" | 10,3% | 17,1% | **0,60** |
| "psychology of" | 12,9% | 24,3% | **0,53** |
| "quiet" | 8,4% | 21,7% | 0,39 |
| "overthink" | 3,0% | 9,2% | 0,33 |
- [O] `palavras.csv` (corpus `titulos_de_nicho`): "sensitive person" lift 4,93 (n 14), "highly sensitive" 4,22 (28), "sensitive people" 3,73, "stage" 3,61, "8 signs" 3,52; "feel" 0,27, "everything" 0,59, "never" 0,59.
- **Fórmulas que ganham:** "What a Healed Empath Really Becomes" / "The Day the Empath Stops Caring" (transformação + estágio); "N Signs You're a ___ Empath"; "Why ___ Sensitive People ___" (HealthyGamer `_4x0fRO6w5M`, 1,6 mi); "The Psychology of Deep Thinkers".
- **Saturadas/clonadas:** [O] **70 dos 263 vencedores (27%) têm título idêntico a outro vídeo**; 36 títulos repetidos. Ex.: "Why a Fed-Up Empath Is More Dangerous Than the Narcissist" (4×), "The Day the Empath Stops Caring" (4×), "The Hidden Psychology of People Who Cry Easily" (2 venc + 2 flop), "Psychology of People Who Go Quiet When They're Hurt" (2 venc + 2 flop), "The Psychology of People Who Are Too Aware" (w01 2,96 mi × f1 15 mil). "Psychology of / People who" tem lift < 1: a fórmula cansou.
- [I] Clonar ainda ganha views no curto prazo, mas é exatamente o que o crivo reprova (`skills/embalagem/CRIVO.md` item 5) e o que o YPP lê como produção em massa.

---

## 7. Riscos
- **YMYL / saúde:** nada de diagnóstico ("você tem…"), nem HSP × autismo (w09 é de médico com consultório; nós não temos essa autoridade). HSP é traço de temperamento (Aron), não transtorno: dizer isso. Sem promessa de cura; sem "trauma" como explicação certa; prática = hábito comum, não terapia. Citar fonte real no corpo (Aron, Jung com obra/ano) e conferir citações de Jung: os canais Jung inventam termos ("operational precision", "psychological weapon") e atribuem a ele.
- **Conteúdo inautêntico/repetitivo:** os vencedores sem rosto vivem de molde clonado (w01 e w05 têm quase a mesma frase: w05 [0:31] "turn a single moment into an entire universe of thought… layers of things most people walk past" × w01 [0:43–0:57]). Copiar isso = risco de YPP e reprovação no detector de cópia. Variar estrutura entre vídeos (estágios / sinais / ensaio), roteiro autoral, imagens próprias.
- **Pessoa real:** não usar rosto/nome de terapeuta real como se fosse o canal (#11 Gabor Maté). Apresentador IA realista (w15) exige declarar IA no Studio.
- **Tom "empath vingativo × narcisista"**: vence (lift de dark/danger 1,5), mas é diagnóstico de terceiros disfarçado. Usar com cuidado ou evitar.

---

## 8. Em 5 linhas
1. **Faça** 20–30 min: no tema, 74% dos vídeos classificados nessa faixa são vencedores (8–12 min: 53%); evite passar de 30.
2. **Faça** gancho de cena reconhecível ("você já…" ou "há um tipo de pessoa…") com virada contraintuitiva e título pago até ~0:25; fonte nomeada só depois do 1º minuto.
3. **Faça** estrutura em estágios ou sinais numerados, lado sombrio perto de 2/3, 3 regras práticas e fecho aforístico; ~3.750 palavras a ~150 wpm.
4. **Não** gaste em edição frenética nem em "estudo com número no gancho" (0/15 vencedores): plano de 8–15 s com estética escura/ilustrada própria (~US$ 2,5/vídeo).
5. **Não** clone títulos/thumbs ("Psychology of People Who…", "Most Dangerous Empath"), não diagnostique, não use rosto de terapeuta real.
