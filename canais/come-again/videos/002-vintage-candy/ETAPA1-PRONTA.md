# ETAPA1-PRONTA · come-again/002-vintage-candy · 30/11/2026 · video_id 70 · backlog 74

**Crivos:** embalagem r3 **APROVADO 3/3** (`CRIVO.md`; r1 e r2 reprovaram só o Par C) · ângulo r1 **APROVADO** (`CRIVO-ANGULO.md`, correções aplicadas) · similaridade **1/100** (manada + S1/S2 do Steve). Pares registrados em `youtube.embalagem_variantes` (vídeo 70). Custo pago da etapa 1: **US$ 0**.

## 3 pares aprovados
| par | título | padrão do título | thumb (padrão) | texto |
|---|---|---|---|---|
| A | The Most Dangerous Vintage Candy Ever Sold | fórmula 1 + recorte "Vintage" (controle) | `still-life-palavra`: 1 pote de vidro antigo de balas amarelo-cromo brilhando no carvão, 1 etiqueta "1906" | "lead." |
| B | 10 Vintage Candies Regulators Caught Too Late | N + recorte + consequência | `grade-produtos`: 6 doces genéricos em papel claro, a bala amarela circulada | LEAD · COIN · DYE · TRINKETS · WHISKEY · SICK |
| C | Vintage Candy and the Rules That Finally Stopped It | origem das regras (desvio declarado) | `cena-acao`: balcão de penny candy dos anos 30 desfocado, 1 chocolate de porquinho mordido com a moeda de cobre aparecendo | "1¢" |

**Promessa:** dez doces que os americanos compraram de verdade, do balcão de 1 centavo dos anos 1870 ao saco de doces de 1976, que puseram gente em risco, e a regra exata que cada um forçou, com os documentos do governo na tela.
**Onde é paga:** hook 0:00–0:12 ("…this is the most dangerous vintage candy ever sold. Each one changed a rule."), com a bala amarela no 1º plano (0:00) e o porquinho com a moeda num plano do hook (sem ser nomeado); item 1 de 0:13 a ~1:56 (est.): Boston 1877, "a deadly poison in very small quantities" em ~0:42, a lei de 30/06/1906 que diz "chrome yellow" em **~1:26** (≤ 1:45 ✓) e a FID 76 com as 7 cores em ~1:36. Item 2 (porquinho com a moeda, Thumb C) começa em **~1:56** (≤ 2:30 ✓, condição do crivo r3), moeda em ~2:34. Extremos do hook: item 4 em ~5:25 e item 8 em ~11:30. "Too late" dito em Y7, T8 e Q7 (T2). "Finally" (T3) pago em E5.

**Ângulo:** "a regra que cada doce forçou", do balcão de 1 centavo ao saco de 1976, com fio condutor das **7 cores 'seguras' de 1907** (plantado em Y8; Orange I paga em O3, amaranth/Red 2 em M1, erythrosine/Red 3 em E1–E5; o fecho diz que a última só sai em 2027). 13 de 13 blocos de dados fora da manada; crivo de ângulo contou 32 de 37 anedotas próprias (86%).

**Roteiro:** 2.700 palavras, 92 blocos, **~16:35** estimado (170 ppm + 0,14 s/frase); 10 itens de 201–280 palavras; frases com média de 12 palavras.
**Storyboard:** 384 planos, **23,1 trocas/min** (minuto 0 = 29), nenhum plano > 4 s, 95+ rótulos; 45 stills cartoon novos (`cenas.json`) + 10 foto vintage (`cenas-foto.json`) + 8 reaproveitados do 001; 23 documentos (`public/img/doc_*.png`, `midia/docs_pos.json`, `midia/DOCS.md`); 30 recortes de vídeo real (`public/clips/`, `midia/clips.json`, `licencas.md`).
**Terceiros previstos: 5,5%** (maior trecho 2,6 s; teto 15–20%); liberado ~7%; documento ~10%; vídeo real ou documento a cada **~10,9 s** (só vídeo: ~16 s).

## Como cada regra da REGRAS-002 foi aplicada
| regra | aplicação |
|---|---|
| §1.1 15–18 min, 10–11 itens, 2.700–3.000 palavras | 10 itens, 2.700 palavras, ~16:35. Itens 5 e 6 (ninguém ferido) ficaram em ~72–77 s (a §14 pede ≤ 80 s para eles); os demais 80–100 s |
| §1.2 WPM 165–175 | `PPM=170`, `PAUSA_FRASE=0.14` no `roteiro.py`. **Etapa 2:** teste de 60 s (Y1–Y4) com `tts_fish.py --pausa-frase 0.14` (se preciso `--velocidade 1.03–1.05`), medir WPM, registrar no `QA.md`; Ethan como reserva se a Verity acelerada estridular |
| §1.3 frases encadeadas, ≥ 1 because/so por item | todo item tem "because"/"so"; média de 12 palavras/frase (piso da faixa) |
| §1.4 ≤ 3 anos + 3 números falados | anos ≤ 3 por item; números estouram em 1, 5, 6 e 8 (todos também vão para a tela em `Numero`/`DocGrifo`) |
| §2.5 hook ≤ 12 s, extremos de dano | "gumball machines loaded with metal toys kids could swallow" + "popcorn that made 196 people sick" + "Each one changed a rule." (~12 s a 170 ppm) |
| §2.6 "But first…", item 1 não é extremo | "But first, we're starting with the yellow candy."; extremos nos itens 4 e 8 |
| §2.7 objeto da thumb = item 1, ≤ 3 s, promessa ≤ 1:45 | bala amarela no 1º plano do hook; lei de 1906 em ~1:26 |
| §2.8 adulto nome+cidade+ano ≤ 0:40, dano ≤ 0:45 | Edward S. Wood, Boston, 1877 (~0:30); "a deadly poison in very small quantities" (~0:42). Sem vítima inventada |
| §3.9 virada, sem "Number N", sem "if you were a kid" | toda abertura: objeto + suposição + "right?/Well,/Except"; zero "Number N"; zero bordão do Steve (grep) |
| §3.10 adulto nomeado por item | Wood · Stone (Keppel) · Wheeler/Folsom · Bryan · Casterline · Stucke · Hobby · Larrick/Folsom · Schmidt/Johnson/Hethmon · Wiley/CSPI |
| §3.11 comentário seco no meio | 1 por item (ex.: "which at least explains the crunch", "a classy kind of loophole", "you can skip the second opinion") |
| §3.12 "o que mudou" ≤ 2 frases, 1 data + 1 órgão | todo item abre o fecho com "The fix?" / "The fix came…" (item 9: a proibição de 1976 está em M2) |
| §3.13 ponte vende o dano; "But while" ≤ metade | P1–P9 com dano/risco do próximo; "But while" 3/9; "And if… sounds bad" 2/9 |
| §4.14 ordem | item 1 = thumb; item 2 forte com dano (chumbo/moeda); "ninguém se machucou" a partir do 5; **desvio:** o mais grave (pipoca, 196) é o item 8 e não o penúltimo, porque a §6 manda os extremos nos itens 6–8 (medido); último item ~82 s |
| §5.15 fecho ≤ 20 s, CTA falado ao 001 | F1+F2 ~17 s: "…eighties toys were worse. One of them hid a gun law inside an energy bill. That one's right here." |
| §5.16 descrição/comentário fixado | **etapa 2 (pacote-youtube):** linha 2 "📺 Watch next: <link do 001>" + "Which one of these was in your candy jar? Tell me in the comments."; mesmo texto no comentário fixado |
| §6.17 minuto 0 ≥ 28, depois 18–24 | 29 no minuto 0; 21–25 nos demais |
| §6.18 ≥ 4 planos nos 10 s iniciais do item | 4 em todos os 10 itens |
| §6.19 CartaoItem/selo sem "No. N" | `num=None` em todos os cartões; **etapa 2:** o componente `CartaoItem` e o selo do overlay têm de esconder o "No." quando `num` é nulo |
| §6.20 NextUp ≤ 2 s com objeto + 1 palavra | `nextup(img, palavra)` em toda ponte (LEAD., SICK., SWALLOWED., WHISKEY., SMOKE., LIVER., 196 SICK., VANISHED., STILL IN.); **etapa 2:** `NextUp` precisa aceitar `img` e `palavra` |
| §6.21 fecho com cartão do 001 | `CartaoVideo` (novo tipo: thumb A do 001 + "WATCH NEXT") no F2; **etapa 2:** criar o componente (ou usar `Polaroid` com a thumb) |
| §7.22 casos proibidos do Steve | nenhum usado; Y5 (pastilha com gesso, Boston 1877) é caso nosso, marcado no `CRIVO-ANGULO.md` |
| §7.23 "o que mudou" com documento real | `DocGrifo` em todos os itens |
| §7.24 detector contra S1/S2 | 1/100 (3Ika6QR1TPE 0, 30jxZ2CMUHc ~1) |

## O que a etapa 2 precisa saber
1. **Fonte única:** `roteiro.py` (texto) + `storyboard_plan.py` (planos). `python3 roteiro.py` regenera `SCRIPT.md`, `blocos.json`, `storyboard.json`, `cenas.json`, `cenas-foto.json`, `STORYBOARD.md`, `src/timeline-est.json`, `midia/medicao-prevista.json`. Depois da voz, ancorar no Whisper como no 001 (`audio/qa_whisper.json` → o `roteiro.py` já usa a duração real se o arquivo existir).
2. **Voz:** Fish Verity por frase, `--pausa-frase 0.14`; teste de 60 s antes (REGRAS §1.2). Conferir no Whisper: "chromate", "Keppel", "deleterious", "Casterline", "Stucke", "coumarin", "Oveta Culp Hobby", "Larrick", "amaranth", "erythrosine", "Hethmon", "Thirty-Two".
3. **Imagens (Codex, US$ 0):** 45 cartoon (`cenas.json`; O4x/O5x/O6x = objetos isolados para recorte com `tools/prep_img.py` e proporção em `midia/aspectos.json`) + 10 foto (`cenas-foto.json`, `--visual canais/come-again/biblia/visual-foto.yaml`). **Copiar do 001** (`../001-80s-toys/public/img/`): S06, S07, S08, S10, S17, S20, S26, S28. Sem rosto de criança, sem marca, sem texto.
4. **Vídeo real e documentos já prontos** em `public/clips/` (30) e `public/img/doc_*.png` (23), fora do git (`public/` no .gitignore); brutos em `midia/brutos/`, `midia/terceiros/`, `midia/docs_src/` (fora do git). Licenças: `licencas.md` (vídeo) e `midia/DOCS.md` (documentos). 14 recortes são terceiros (Prelinger sem licença explícita, filmes patrocinados por marca: Hershey, Beatrice, Lucky Strike): todos ≤ 5 s, sem áudio, em moldura. Quase todos 640×480 (Hershey 400×300): `TVRetro`/`Polaroid` disfarçam. Sem material: máquina de chiclete, uísque, candy corn (cobertos por stills).
5. **Documentos compostos** (texto retipografado, não imagem do original): `doc_nj25271_whiskey.png`, `doc_court_1956_popcorn.png`, `doc_fda_red3_list.png` (crédito com "text reset"). O `doc_nj17606_slackfill.png` é de **chocolate cigarettes** (NJ 17606): o roteiro diz "candy cigarettes", ok.
6. **Remotion:** copiar a base `canais/come-again/remotion/` (como no 001) e ajustar: `CartaoItem`/selo sem número (`num` nulo), `NextUp` com `img`+`palavra`, novo `CartaoVideo` (F2). Letreiro "VINTAGE CANDY · PULLED FROM SHELVES · " já no `timeline-est.json`.
7. **Thumbs:** 3 artes (`thumbs/cenas-thumb.json`), cada uma em 2 versões (original v1 do 001 e vibrante `../001-80s-toys/thumbs/v2-vibrante/REGRAS.md`). Thumb C: moeda com brilho/contraste (ou círculo vermelho sem texto), nenhuma fenda de cofrinho (crivo r3).
8. **Atenções de fato:** a ordem de 10/11/1955 é **anterior** à pipoca (Q3b diz isso); a lei de 1966 é de objeto **embutido** (não tirou brinde de máquina; T4/T7 dizem isso); Red No. 3 não tem prova de dano em humanos (E4 diz isso); M&M/Hethmon e Stucke "retired doctor" vêm de fontes secundárias (UT, Prairie Public), marcadas no `SOURCES.md`.
9. **Pacote:** REGRAS §5.16 (linha 2 da descrição + comentário fixado). QA: promessa na `legendas.srt` (lei de 1906 ≤ 1:45; item 2 ≤ 2:30), legendas da Thumb B ditas no vídeo, WPM 165–175, % de terceiros ≤ 20%. Teto do vídeo US$ 4.
