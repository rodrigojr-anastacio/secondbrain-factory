# REGRAS-002 · Come Again 002 (Vintage Candy) · aplicar já · 30/11/2026

Para o job `come-again-002-e1` (e o e2). Origem: `ANALISE.md` e `PROPOSTA-BIBLIA.md` (mesma pasta). Valem **por cima** de `biblia/roteiro.md` e `biblia/visual.md` **só nos pontos listados**; o resto da bíblia (políticas, fair-use, créditos, paleta, sem clipe de IA, sem nome de criança vítima, sem "deadliest" no título, crivos de ângulo/similaridade) segue igual. São regras de teste: o 002 é o vídeo que compara com o 001.
Certeza entre colchetes: [M] medido · [P] provável · [H] hipótese.

## 1. Tamanho e ritmo
1. **15–18 min, 10–11 itens de 80–100 s** (alvo 90 s, ~250 palavras/item), **2.700–3.000 palavras** no total. [M] Steve 89–98 s; 001 = 114 s.
2. **WPM 165–175 na `legendas.srt` final.** Na voz: `tts_fish.py --pausa-frase 0.14` (padrão 0,32) e, se preciso, `--velocidade 1.03`–`1.05`. Antes da narração inteira, gere **60 s de teste** (item 1, `--video <id>`), meça o WPM; ajuste até 165–175 e registre no `QA.md`. [M] o 001 perdeu ~82 s em pausas (153 WPM); **só a pausa leva a ~160** [cálculo], por isso a regra 3 (frases mais longas = menos pausas) também conta. Se a Verity acelerada soar estridente, teste o Ethan (reserva da bíblia) no mesmo trecho e escolha pelo WPM e pelo som; não é motivo para parar.
3. **Frases encadeadas (média 12–16 palavras)** e **≥ 1 "because/so/that's why" por item.** [M] Steve 14–29 por vídeo; 001 = 0.
4. **Teto falado por item: 3 anos + 3 outros números.** Ppm, miligramas, nº de regra, exceções e datas secundárias vão **para a tela** (`DocGrifo`, `LinhaTempo`, `Numero`). [M] 001 = 24 anos/1.000 palavras; modelos 5–13.

## 2. Hook e promessa (0:00–0:13)
5. **Hook ≤ 12 s:** "From [doce A + o que fez], to [doce B + o que fez]… these are the most dangerous vintage candies ever sold." Extremos = **dano concreto** (queimou, envenenou, entalou, mandou alguém ao hospital), não curiosidade legal. Pode fechar com ≤ 6 palavras do ângulo ("Each one changed a rule."). [M] 8/8 modelos.
6. **"But first, we're starting with [objeto da thumb]…" e o item 1 NÃO é um extremo do hook.** Os extremos do hook ficam nos **itens 3–5 e 6–8** (min ~3–12). [M] picos do heatmap caem nos extremos prometidos (S1 6:32, S3 5:16/8:40, S4 3:09/8:50); o 001 gastou o extremo A no item 1.
7. **O objeto dominante da thumb (par A e, se possível, B e C) é o item 1** e aparece nos 3 primeiros segundos do hook. Os outros objetos da thumb são os extremos do meio. **Promessa paga ≤ 1:45.** [M] tempos: par C do 001 pagou em 1:27, par A só em 7:43; [P] efeito (sem CTR/retenção por par ainda). A skill `embalagem` deve escolher a thumb já sabendo disso; se a embalagem vier antes, o roteiro adapta a ordem.
8. **Até 0:40: pessoa adulta com nome + cidade + ano; até 0:45: o 1º dano concreto.** Criança vítima: só idade + cidade. [M] 8/8 modelos têm pessoa nomeada no item 1; o 001 abriu com estatística.

## 3. Cada item (molde de 80–100 s)
9. **Abre (0–12 s):** objeto + suposição inocente + virada: frase nossa no formato "suposição → pergunta curta → Well/Except…" (variar; **não** usar bordões literais do Steve como "Sounds fake, right?" ou "It's basically X, right?"). **Nada de "Number N." falado** e nada de "if you were a kid in the…" como 1ª frase. [M] Steve 4–10 viradas por vídeo, 001 = 0. Sem número: [M] nenhum modelo usa contagem crescente (Steve não numera, ToyAutopsy usa regressiva); [H] que tirar o número ajude.
10. **Caso (12–50 s):** personagem adulto nomeado, cidade, ano, mecanismo em 1 frase com "because". [M] 8/8 modelos (regra 8).
11. **Escalada (50–70 s):** o fato que piora + **1 comentário seco aqui** (pode haver outro no fim). [P] o fim do item é vale nos heatmaps; no 001 o comentário seco ficava só no fim.
12. **O que mudou (≤ 15 s, ≤ 2 frases):** 1 data + 1 órgão, dito como surpresa ("The fix? A warning label. Forty years later."). O detalhe fica no `DocGrifo`. **É o nosso eixo: curto, mas em todo item.** [M] 75% dos vales dos modelos ficam 18–36 s antes do próximo item.
13. **Ponte (≤ 6 s) vende o DANO do próximo**, não a categoria. "But while…" em **no máximo metade** dos itens; variar com "But at least…", "And if that sounds bad…". [M] picos 0–7 s antes do item; 001 usou "But while" em 7/7.

## 4. Ordem
14. Item 1 = melhor caso com personagem (objeto da thumb). Item 2 = forte, com dano. Item "ninguém se machucou" (recall preventivo) só do item 5 em diante e ≤ 80 s, ou fora. O mais grave no penúltimo. **Último item ≤ 100 s** ("consertado" ou o extremo C). [M] 001 item 2 dizia "no reports of anyone being poisoned"; último item de 144 s; último 10% dos heatmaps = 0,06–0,11.

## 5. Fecho e CTA
15. **Fecho ≤ 20 s:** lição transversal em 1–2 frases + **CTA falado nos últimos ~5 s** para o 001: "…and one of them hid a gun law inside an energy bill. That one's right here." (frase nossa; não o "click this video right here, I'll catch you in the next one" do Steve) + tela final do YouTube. [M] 8/8 modelos têm CTA falado; o 001 não teve.
16. **Descrição, linha 2:** "📺 Watch next: <link do 001>" + "Which one of these was in your candy jar? Tell me in the comments." O mesmo texto no **comentário fixado** (o Rodrigo fixa no upload). [O/M] T1/T2.

## 6. Visual (storyboard/render)
17. **Minuto 0 ≥ 28 trocas**; do minuto 1 em diante **18–24/min** (planejar ~22). Não subir corte para compensar roteiro. [M]
18. **Início de cada item: ≥ 4 planos em 10 s** (cartão + objeto + personagem/polaroid + mapa/documento). [M] picos na abertura.
19. `CartaoItem` e selo **sem "No. N"** (nome + ano + selo-piada). [H]
20. Ponte: `NextUp` ≤ 2 s com o objeto do próximo + **1 palavra de dano** ("BURNED.", "CHOKED."). [P]
21. Fecho: cartão do 001; sem plano de confete vazio. [O] 001 ~110 s.

## 7. Conteúdo próprio (anti-cópia do Steve Talks Food)
22. O vídeo-modelo mais perto é **S1 "The Deadliest Candy Ever Sold" (6,1 mi)**. **Não usar como item** os casos dele: Everlasting Gobstopper, black licorice, Warheads, "Stoney Patch", **Bradford humbugs (1858)**, Cocco rolling candy, White Rabbit, Lucas/chili candy, konjac jelly cups; nem os do S2 que tocam doce: **Pixy Stix "Candy Man" (1974)**, Kinder Surprise. Se um deles for indispensável, só com fato e fonte nossos diferentes e marcado no `CRIVO-ANGULO.md`. [M] lista em `COLETA.md` §3.
23. Cada item fecha com **"o que mudou"** com documento real na tela (FDA, FTC, CPSC, Congresso, estado); é o que nenhum dos modelos tem. Recorte **vintage (1900–1970)** = década/era que o S1 não cobre (S1 é quase todo pós-2000).
24. Hook, ponte e virada copiam a **mecânica**, nunca a frase (nem bordões literais do Steve como "Sounds fake, right?", nem anedotas dele reescritas). Detector `tools/similaridade_roteiro.py` contra as transcrições `pesquisa/ritmo-2026-11-30/dados/3Ika6QR1TPE.transcricao.txt` e `30jxZ2CMUHc.transcricao.txt` **além** da manada: nota < 30.

## 8. Checklist antes da voz (grave no `QA.md` ou `CRIVO-ANGULO.md`)
- [ ] tabela promessa × minuto: objeto da thumb ≤ 1:45; extremos do hook nos itens 3–8; nenhum no item 1
- [ ] 10–11 itens, cada um 80–100 s estimado (palavras ÷ 2,8)
- [ ] todo item: pessoa adulta nomeada · virada "right?/Well," ou equivalente · "because/so" · ≤ 3 anos falados · "o que mudou" ≤ 2 frases · ponte com dano
- [ ] "But while" em ≤ metade das pontes; nenhum "Number N" falado
- [ ] fecho ≤ 20 s com CTA falado para o 001
- [ ] teste de 60 s de voz com WPM 165–175 registrado
- [ ] similaridade < 30 contra S1/S2 e a manada
- [ ] nenhum bordão literal do Steve (grep "Sounds fake\|basically a\|click this video right here\|catch you in the next one" no roteiro = 0)
