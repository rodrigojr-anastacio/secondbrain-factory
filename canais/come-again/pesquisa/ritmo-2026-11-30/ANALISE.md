# ANÁLISE · Come Again? 001 × modelos (Steve Talks Food S1–S6, ToyAutopsy T1–T2) · 30/11/2026

Base: `COLETA.md` + `dados/` (job `come-again-ritmo-coleta`), bíblia `canais/come-again/biblia/`, `videos/001-80s-toys/` (SCRIPT, EMBALAGEM, `out/legendas.srt`). Medições extras deste job no fim (§6).
Certeza: **[M] medido** (script/arquivo) · **[P] provável** (inferência apoiada em dado) · **[H] hipótese** (sem dado direto).
**Limite principal:** a retenção real do 001 **ainda não existe** (Analytics vazio em 30/11, reconsultado neste job: "Sem dados de retenção ainda"; 229 views, canal com 1 inscrito). Tudo sobre "onde perdemos gente" no 001 é **inferência** comparando com os heatmaps dos modelos. Reconsultar em 02–03/12 (`report.py come-again --retencao 5VbgQq8fhyI`).

---

## 0. Os 3 diagnósticos que importam
1. **A gente paga a promessa do hook cedo demais e fica sem laço aberto por ~9 min.** O Steve põe os 2–3 extremos do hook em itens do **meio** (3:16–12:08; nunca no item 1) e os picos do heatmap caem justamente neles. O 001 paga o 1º extremo ("lei de brinquedo dentro de uma lei de energia") no **item 1** (1:18) e o 2º só aos 11:36. Entre 2:06 e 11:36 não há nada prometido esperando. **[M]** posições; **[P]** efeito.
2. **O nosso eixo ("o que mudou depois") mora no trecho que o público dos modelos pula.** Nos 5 heatmaps, ~75% dos vales caem **18–36 s antes do próximo item** (o rabo do item: processo, lei, acordo) e ~60% dos picos caem **no segmento imediatamente antes do próximo item** (0–7 s; ponte + abertura; o heatmap tem segmentos de ~8,5–11 s). O 001 gasta esse rabo com lista regulatória (6 mm, réplicas pré-1898, estudo de 1990…). **[M]** padrão; **[P]** que valha para nós.
3. **Ritmo de fala, não de imagem:** 153 WPM contra ~170 (Steve) e ~180 (ToyAutopsy). Quase todo o buraco é a **voz** (Fish por frase + 0,32 s de pausa em 256 frases ≈ 82 s de silêncio = 8,6% do vídeo; sem ele, 167 WPM) e o **roteiro picotado** (9,5 palavras/frase, 0 "because/cuz", 0 "right?/well,"), não a edição (18,5 cortes duros/min, acima do Steve). **[M]** números; **[P]** atribuição.

---

## 1. Ritmo
| métrica | Steve (6) | ToyAutopsy (2) | **001** | certeza |
|---|---|---|---|---|
| WPM global | 168–179 (mediana ~170) | 180–181 | **153** | [M] |
| WPM sem as pausas inseridas pelo TTS | — | — | **~167** (2.431 pal ÷ (955 − 256×0,32 s)) | [M] cálculo / [P] (o Fish ainda põe silêncio próprio) |
| cortes duros/min | 10,0–13,6 | 22,4–24,4 | **18,5** (planejado 23,1) | [M] |
| cortes no minuto 0 | 15–32 | 24–29 | 23 | [M] |
| s/item (mediana) | 89–114 | 80–90 | **114** (101–144) | [M] |
| itens | 8–12 | 11 | 8 | [M] |
| anos citados por 1.000 palavras | 6–13 | 5–7 | **24** (59 anos em 2.431 pal.) | [M] (§6) |
| "because/cuz" por vídeo | 14–29 | 11–15 | **0** | [M] (§6; legenda automática) |
| "right?" + "Well," | 4–10 | 2 | **0** | [M] (subestimado nos modelos) |
| "you/your" | 17–36 | 46–62 | 18 | [M] |
| "but" | 24–40 | 12–15 | 10 | [M] |

**Leitura:**
- **Edição não é o problema** [P]: o vídeo de 6,1 mi (S1) tem 11 cortes duros/min, metade do nosso. O ToyAutopsy prova que 24/min funciona, o Steve prova que 11/min também. O que os dois têm igual é **fala a 170–180 WPM com cadeia causal** ("because… and that's why… so…").
- **Voz explica a maior parte da diferença de WPM** [P]: o texto do 001 lido sem nenhuma pausa fixa iria a ~167 WPM; só baixando a pausa para 0,14 s chega a ~160 (2.431 ÷ (955 − 256×0,18) s). Para 165–175 é preciso também menos frases (frases mais longas = menos pausas) e/ou `--velocidade` 1,03–1,05. O resto é roteiro: frases curtas e soltas (9,5 pal/frase), cada uma virando 1 chamada TTS com respiro; o Steve encadeia ("And it's those very layers that make the candy so dangerous. Because in 2003…").
- **Densidade de dado alta e de virada baixa** [M/P]: o 001 cita 2–4× mais datas por palavra que os modelos e tem zero "right? / Well," (a virada "parece inofensivo, né? Bem…"). Os modelos têm 1 virada por item; nós temos estatística empilhada (item 1: 1.902 prisões → 41 incidentes → 20 mortes → viés da amostra, 0:34–1:03, sem uma pessoa).
- **Humor:** o 001 tem o comentário seco no fim do item ("Technically, it's energy policy.", "Gravity is patient. Paperwork is slower."), que é bom, mas cai **no rabo** do item (onde os modelos têm vale) [P]. O Steve espalha a ironia no meio do caso ("It's basically a bowling ball with wings, right?", "Respect, Victoria").
- **Respiros:** a variação de WPM por 30 s é igual (desvio 12 no 001 e no Steve) [M]; ou seja, não falta variação, falta velocidade média.

## 2. Estrutura de roteiro
### 2.1 Esqueletos lado a lado (minutagem medida)
| bloco | Steve (S1 Candy, 6,1 mi) | ToyAutopsy (T2 90s Toys) | **001 (80s Toys)** |
|---|---|---|---|
| hook | 0:00–0:10: "From [dano concreto A] to [dano concreto B], this is the deadliest…" | 0:00–0:13: 3 extremos | 0:00–0:12: 2 extremos **regulatórios** ("toy gun law inside an energy bill", "machine labeled not a toy") + "Each one left a rule behind" |
| item 1 | 0:10 "But first, we're starting with…" **fora dos extremos**; anedota com nome+cidade+ano em ~0:25 | 0:13 Furby (fora da contagem, "But first") | 0:12 "Number one." = **o próprio extremo A**; 1º caso como estatística (0:34) |
| extremos do hook | item 4 (Stoney Patch 4:48) e item 3 (Warheads 3:20) | #3 (11:13), #5 (7:56), #1 (14:38) | item 1 (0:12) e item 7 (11:36) |
| itens | 9 sem número falado, 85–112 s | 11 em **contagem regressiva** (#10→#1), 63–150 s | 8 em **contagem crescente** ("Number one"…"Number eight"), 101–144 s |
| abre item | objeto + suposição inocente → "right? Well," → caso com pessoa | "Number N is…" + objeto | "Number N. [categoria]." + nostalgia genérica |
| fecha item | ponte "But while X, this next one…" antecipando o **dano** seguinte | "Number N-1…" | lei com data e detalhe + comentário seco + ponte "But while…" (7/7) |
| fecho | lição prática curta + isca do próximo vídeo + "click this video right here" (−2 a −6 s) | pedido de comentário (T2) / aponta outro vídeo (T1) | lição ("Almost every fix came after the damage") + "Next up… we open another aisle." sem CTA |

### 2.2 O que eles fazem e nós não
1. **"But first" de verdade** [M]: o item 1 deles **não** é um dos extremos prometidos; o "But first" adia a promessa. Nós dizemos "But first…" e entregamos o extremo A no ato: o laço fecha aos 1:18.
2. **Extremos no meio** [M]: Steve põe os extremos em itens 2–8 (S1 itens 3 e 4; S3 itens 4 e 6; S4 itens 3 e 7; S2 itens 2 e 8; S5 itens 2 e 6); ToyAutopsy em #5, #3 e #1 (final). Mediana ≈ min 5–9.
3. **Personagem com nome no 1º caso** [M]: todos os 8 abrem o item 1 com pessoa+cidade+ano em ≤ 30 s. O 001 não tem nenhuma pessoa no item 1 (só "a police inspector"). Restrição nossa: **nada de nome de criança vítima** (bíblia) → o personagem tem de ser adulto (mãe/pai que processou, inspetor, juiz, dono da fábrica, inventor, médico).
4. **Virada "inofensivo, né? Bem…"** [M]: 4–10 por vídeo no Steve; 0 no 001.
5. **CTA falado no fim** [M]: 8/8 têm; o 001 não. Descrição do ToyAutopsy tem "Watch next" + pergunta de comentário; a nossa não.
6. **Itens mais curtos** [M]: 85–100 s contra 114 s.

### 2.3 O que nós fazemos e eles não
1. **"O que mudou" com data e órgão + documento real na tela** (eixo do canal; ninguém do nicho faz) [O na COLETA]. É o diferencial a manter, mas **mais curto e no formato de virada**, não lista.
2. **Ponte "But while…" em 7/7 itens** [M]: mais regular que o próprio Steve (0–2 literais por vídeo; ele varia "But at least…", "cuz this next one…"). Funciona, mas fixa demais vira tique [H].
3. **Contagem crescente** "Number one… eight" [M]: nenhum modelo faz. Ela anuncia quanto falta sem criar suspense (regressiva cria "qual é o #1?") [P].

### 2.4 A estrutura deles é melhor? Sim, em 3 pontos, pelo heatmap
- **Picos = começo de item prometido** [M]: picos com valor alto ficam 0–7 s antes do início de um item em S1 (1/1), S2 (3/6), S3 (1/6), S4 (4/4), S6 (5/6) = 14/23. Os maiores picos dos vídeos grandes caem em itens que o **hook prometeu**: S1 6:32 → Stoney Patch ("fake Sour Patch Kids that got toddlers high"); S3 5:16 → Heart Attack Grill ("burger so dangerous people drop dead") e 8:40 → Chi-Chi's ("outbreak… bankrupt"); S4 3:09 → Cap'n Crunch ("toy that destroyed a kid's eyeball") e 8:50 → Quaker Oats ("radioactive oatmeal"). Ou seja: o público **procura** o extremo prometido. Laço aberto no hook → pagamento no meio → pico. [P: "most replayed" mistura re-assistir e pular para lá.]
- **Vales = rabo de item** [M]: 25 de 33 vales (76%) ficam 18–36 s antes do próximo item (S6: 6/6, a 26–31 s; S1: 8/10). É onde fica o "settled out of court / a lei mudou". [P] O público larga ou pula exatamente a parte "consequência".
- **Fim morto** [M]: último 10% em 0,06–0,11 nos 5. Fecho longo não segura ninguém; o 001 gastou 144 s no último item + lição.

## 3. Duração média ruim no 001
**Não temos a curva.** Os números abaixo são inferência (comparação com os heatmaps + leitura da `legendas.srt`).
| candidato | veredito | por quê |
|---|---|---|
| clickbait (promessa não paga) | **parcial, no par A** [P] | O título A promete "Most Dangerous"; o hook promete curiosidade legal ("lei de energia"); o 1º dano concreto é uma estatística em 0:48–0:59. A thumb A tem como elemento dominante o **lawn dart**, que só aparece em **7:43** (balão 9:22, clackers 13:30) [M, srt]. Quem clicou pelo dardo espera 7 min. |
| hook fraco | **sim** [P] | Extremos abstratos (lei, rótulo) contra danos concretos nos 8 modelos ("burned a hole through a boy's tongue"). E o extremo A é pago no item 1 → nada a esperar. |
| ritmo | **sim, na fala** [M/P] | 153 vs 170–180 WPM; dados empilhados; 0 viradas. |
| voz | **contribui** [P] | Pausa fixa de 0,32 s × 256 frases; Verity "um pouco estridente" (Rodrigo, 29/11). Sem dado de retenção para separar. |
| amostra pequena | **sim, pesa muito** [M] | 229 views em ~1 dia, canal com 1 inscrito e histórico de outro tema; a média do formato antigo era 25–39% em vídeos de 16–122 views. Qualquer número de 001 hoje tem margem enorme. |
| edição/visual | **não é o principal** [P] | 18,5 cortes/min, acima do vídeo de 6 mi. |

**Onde provavelmente perdemos gente (ordem de gravidade, [P]):**
1. **0:12–0:35**: o item 1 abre por categoria e nostalgia genérica ("If you were a kid in the eighties, you probably had one") em vez de caso; quem veio pelo dardo da thumb não vê dardo.
2. **1:27–2:06**: 40 s de detalhe regulatório (6 mm, 4 alternativas de marcação, réplicas pré-1898, BB guns, estudo de jun/1990, CPSC) = o "rabo de item" que é vale em todos os modelos, aqui ainda mais longo.
3. **2:15–4:03**: o item 2 (robot lions) é o mais fraco do vídeo e diz em voz alta "the agency had no reports of anyone being poisoned" (2:57). Item sem vítima logo depois de um hook de "most dangerous" [P].
4. Daí em diante, sem laço aberto até 11:36 (o "not a toy").

## 4. Promessa × entrega dos 3 pares do 001 (minutagem da `legendas.srt` [M])
| par | promessa | 1º pagamento | pagamento do elemento dominante da thumb | veredito |
|---|---|---|---|---|
| **A** "The Most Dangerous 80s Toys Ever Sold" + dardo/balão/clackers "too late." | perigo + regra tardia | "too late" em 0:59; 1º dano (20 mortes) 0:48–0:59 | **dardo 7:43**, balão 9:22, clackers 13:30 | **mais tarde** |
| **B** "8 Popular 80s Toys Regulators Caught Too Late" + grade de anos ('83→'09 em destaque) | atraso regulatório item a item | 0:59 ("The rule came too late for all of them"); 1:08 a lei | baú circulado em **6:02** | médio |
| **C** "The 80s Toys Behind Today's Safety Rules" + pistola antes/depois "WHY ORANGE?" | origem da ponta laranja | 1:27 (plugue laranja) | **1:27–2:06** ("Technically, it's energy policy") | **mais cedo** |

**C paga mais cedo** (resposta completa em ≤ 2:06, dentro do item 1). O par **A**, o que está no ar como principal, é o que paga mais tarde. [M] tempos; [P] efeito.
Lição para o 002 [P]: **o objeto dominante da thumb tem de ser o item 1** (ou aparecer no hook e ser o item 1–2); os outros objetos da thumb viram os extremos do meio.

## 5. O que NÃO concluir
- Não há prova de que o Steve retém mais que nós: os heatmaps são relativos e não temos a % de visualização de nenhum modelo.
- "Most replayed" mede re-assistir + pular para; vale ≠ abandono necessariamente.
- 8 modelos, 2 canais, 1 nicho. As metas abaixo são **ponto de partida** a recalibrar com a curva do 001 (02–03/12) e do 002.

## 6. Medições extras deste job (reprodutíveis)
- Anos/números/conectores: regex sobre `dados/*.transcricao.txt` (`\b(1[89]\d\d|20[0-2]\d)\b`; "because|cuz"; "right?"; "well,"; "you|your"). Anos: 001 59 · S1 29 · S2 35 · S3 24 · S4 34 · S5 25 · S6 16 · T1 15 · T2 23. because/cuz: 001 0 · S 14–29 · T 11–15.
- Frases do 001: 257 (split por `.?!…` na `legendas.srt`), 9,5 palavras/frase.
- Picos/vales × início do próximo item: máximos locais ≥ 0,6 e mínimos ≤ 0,2 do `heatmap.json` contra `capitulos[].ini`. Saída: S1 vales a 20, 80, 20, 57, 23, 33, 19, 36, 30, 32 s do próximo item, pico 6:32 a 7 s · S6 vales a 30, 28, 29, 31, 29, 26 s, picos a 2, 0, 1, 3, 1 s · S4 picos a 6, 3, 4, 2 s · S2 picos a 7, 5, 2 s · S3 pico 8:40 a 1 s.
- Primeira menção no 001 (srt): orange 1:27 · toy chest 6:02 · dart 7:43 · balloon 9:22 · clacker 13:30.
