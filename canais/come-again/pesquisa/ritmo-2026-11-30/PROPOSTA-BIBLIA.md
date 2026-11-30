# PROPOSTA de mudança na bíblia · `biblia/roteiro.md` e `biblia/visual.md` · 30/11/2026

**Status: proposta. A bíblia NÃO foi editada; o Rodrigo aprova antes.** Base: `ANALISE.md` (mesma pasta). Cada regra traz o dado entre colchetes: **[M]** medido · **[P]** provável · **[H]** hipótese (a confirmar com a curva do 001 em 02–03/12 e a do 002).
Princípio do crivo da fábrica: **forma modelada, conteúdo e ângulo nossos.** Copiamos a *mecânica* (laço aberto, virada, minutagem); o conteúdo (casos, fontes, documentos) e o eixo "o que mudou depois" seguem nossos.

---

## A. `biblia/roteiro.md`

### A1. Seção "Tamanho e ritmo": substituir
```diff
- **15–18 min, ~2.400–2.800 palavras, 8–9 itens** (~1,7 min/item, ~270–300 palavras). Verity fala **~158 ppm** (medido na amostra; recalibrar no 1º vídeo).
- Frases curtas, fala americana casual. ...
+ **15–18 min, ~2.700–3.000 palavras, 10–11 itens de 80–100 s (alvo 90 s, ~250 palavras)** [M: Steve 89–98 s nos 4 maiores, ToyAutopsy 80–90 s; 001 = 114 s].
+ **WPM-alvo 165–175 medido na `legendas.srt` final** [M: Steve ~170, ToyAutopsy ~180, 001 = 153]. O 001 perdeu ~82 s em pausas fixas do TTS (256 frases × 0,32 s) [M] → ver `voz.md` (pausa curta dentro do bloco).
+ **Frases encadeadas**, média 12–16 palavras, com conectores causais: "because / so / and that's why / which meant" ≥ 1 por item [M: Steve 14–29 "because/cuz" por vídeo; 001 = 0; 9,5 pal/frase].
+ **Teto de dado falado por item: 3 anos + 3 outros números** [M: 001 = 24 anos/1.000 palavras; modelos 5–13]. Medidas, exceções, números de CFR/lei e datas secundárias vão **para a tela** (`DocGrifo`, `LinhaTempo`), não para a fala.
  Um fato com **nome, lugar e ano** por item, no mínimo. Todo número tem fonte em `SOURCES.md`.
```

### A2. Seção "Esqueleto": substituir pelo esqueleto com minutagem (vídeo de ~16 min)
| tempo | bloco | regra | dado |
|---|---|---|---|
| 0:00–0:12 | **Hook** | "From [dano concreto A], to [dano concreto B] (, to [C])… these are the most dangerous [X] ever sold." Os extremos são **objeto + o que aconteceu** (queimou, cortou, sufocou, mandou X ao hospital), nunca uma curiosidade legal. Frase do ângulo opcional, ≤ 6 palavras ("Each one changed a rule.") | [M] os 8 modelos; o 001 usou extremos regulatórios |
| 0:10–0:13 | **"But first, we're starting with [objeto da thumb]"** | O item 1 **não é** um dos extremos do hook. | [M] 8/8 modelos; o 001 pagou o extremo A no item 1 |
| 0:13–1:45 | **Item 1** (o melhor caso com personagem) | pessoa adulta nomeada + cidade + ano **até 0:40**; 1º dano concreto até 0:45; paga o objeto dominante da thumb | [M] 8/8 modelos com pessoa ≤ 30 s; 001: estatística em 0:34, sem pessoa |
| 1:45–3:15 | **Item 2** | forte, com dano real. **Proibido aqui** item "ninguém se machucou" | [P] 001 item 2 = "no reports of anyone being poisoned" (2:57) |
| ~3:00–12:00 | **Itens 3–9 com os extremos do hook** | extremo A entre os itens 3–5 (min 3–7); extremo B entre os itens 6–8 (min 8–12); extremo C (se houver) pode ser o penúltimo ou o último | [M] picos do heatmap nos extremos prometidos: S1 6:32, S3 5:16 e 8:40, S4 3:09 e 8:50 |
| último item | **Item final** (≤ 100 s) | o "consertado" (fecho de resolução) **ou** o extremo C; nunca o mais longo do vídeo | [M] último 10% = 0,06–0,11 nos 5 heatmaps; 001 último item = 144 s |
| últimos 15–20 s | **Fecho** | 1 lição transversal (1–2 frases) + **CTA falado nos últimos ~5 s**: "[isca de 1 fato do vídeo anterior]. Start with that one." (frase nossa, não o "click this video right here" do Steve) | [M] 8/8 modelos com CTA a −2…−6 s; 001 sem CTA |

### A3. "Cada item": substituir os 6 passos por este modelo de 80–100 s
1. **Abertura (0–12 s): objeto + suposição inocente → virada.** "[Objeto] was [o que todo mundo achava]. Harmless, right? Well…" (frases nossas, variando; **não** usar bordões literais do Steve como "Sounds fake, right?"). Sem "Number N." falado; sem nostalgia genérica ("if you were a kid in the eighties…") como 1ª frase. [M: Steve 4–10 viradas "right?/Well," por vídeo; 001 = 0. Contagem crescente falada: nenhum modelo usa; [P] anuncia quanto falta sem suspense.]
2. **Caso (12–50 s):** **pessoa adulta com nome** (mãe/pai que processou, médico, inspetor, juiz, dono da fábrica, inventor) + cidade + ano; mecanismo em 1 frase com "because". **Criança vítima nunca tem nome** (regra da bíblia mantida): idade + cidade. [M: 8/8 modelos têm pessoa nomeada no item 1.]
3. **Escalada (50–70 s):** o segundo fato que piora ("And it wasn't the only one…"), ou a reação da empresa. 1 comentário seco **aqui, no meio** do item (não só no fim). [P: o fim do item é vale.]
4. **O que mudou (≤ 15 s, 1–2 frases):** 1 data + 1 órgão, contado **como surpresa** ("The fix? A sticker. In 1994.", "It took Congress twenty-six years."). O detalhe técnico fica no `DocGrifo` na tela. [M: 75% dos vales dos modelos ficam 18–36 s antes do próximo item, onde mora a consequência.] **É o nosso eixo: encurta, não sai.**
5. **Ponte (≤ 6 s), antecipando o DANO do próximo**, não a categoria: "But while X took years, this next one hurt you in a second." Variar a ponte: "But while…", "But at least…", "And if that sounds bad…" (no máximo metade dos itens com "But while") [M: picos do heatmap 0–7 s antes do item seguinte; 001 usou "But while" em 7/7].

### A4. "Ordem dos itens": substituir
```diff
- Abre com um **chocante e curioso** (não o mais grave), sobe até o **mais grave no penúltimo** e **fecha com um item "consertado"**.
+ Item 1 = **o melhor caso com personagem** e o **objeto dominante da thumb** (não um extremo do hook) [M: pares do 001 — o par C, cujo objeto é o item 1, paga em 1:27; o par A paga o dardo em 7:43].
+ Item 2 = forte, com dano. Itens "sem vítima" (recall preventivo) só do item 5 em diante, curtos (≤ 80 s), ou cortados.
+ Extremos do hook espalhados no meio (itens 3–5 e 6–8). O mais grave no penúltimo continua valendo.
+ Último item ≤ 100 s: o "consertado" ou o extremo C.
```

### A5. "Fecho": substituir
```diff
- 1 lição transversal ... + CTA para o vídeo anterior do canal (ou "Next up…", ...). Sem "like and subscribe" longo.
+ **≤ 20 s.** 1 lição transversal (1–2 frases) + CTA falado nos últimos ~5 s apontando **o vídeo anterior** do canal com 1 isca concreta ("…and one of them hid a gun law inside an energy bill. That one's right here.") + tela final. Pergunta de comentário ("Which one of these was in your house?") vai na **descrição (linha 2)** e no **comentário fixado**, não na fala. [M: 8/8 modelos têm CTA falado; T1/T2 têm "Watch next" + pergunta na descrição; 001 não tem nenhum.]
```

### A6. Novos crivos de roteiro (antes da voz)
- `legendas` de ensaio: WPM estimado = palavras ÷ (duração prevista com a pausa nova) entre 165 e 175.
- Tabela "promessa × minuto": cada extremo do hook e cada objeto da thumb com o minuto em que é pago. Regra: objeto dominante da thumb ≤ 1:45; nenhum extremo do hook no item 1; nenhum extremo depois de 13:00 exceto o C.
- Por item: tem pessoa adulta nomeada? tem "right?/Well," ou outra virada? "o que mudou" ≤ 2 frases? ≤ 3 anos falados?

### A7. O que cortar (lista explícita)
- "Number one… Number eight" falado e contagem crescente.
- Abertura de item por categoria + nostalgia genérica.
- Estatística empilhada sem pessoa (item 1 do 001: 1.902 → 41 → 20 → viés da amostra).
- Lista regulatória falada (milímetros, exceções, estudos, nº de CFR).
- Item "ninguém se machucou" em posição 2.
- Fecho sem CTA ("Next up… we open another aisle.").
- O mesmo molde de ponte em todo item.

---

## B. `biblia/visual.md`

### B1. "Ritmo": substituir
```diff
- **22–25 trocas/min** do começo ao fim; hook a 30–40/min ...
+ **Minuto 0 ≥ 28 trocas** (hook a 30–40/min, cada extremo do hook com 1 plano próprio) [M: modelos 15–32 no minuto 0; ToyAutopsy 24–29; 001 = 23].
+ **Do minuto 1 em diante: 18–24 trocas/min**, planejadas a ~22 no storyboard [M: o vídeo de 6,1 mi tem 11 cortes duros/min; ToyAutopsy 22–24; 001 18,5 medido / 23,1 planejado]. **Não subir corte para compensar roteiro:** a diferença do 001 está na fala, não na edição [P].
+ **Início de cada item (0–10 s): rajada de ≥ 4 planos** com o objeto e o personagem (cartão do item + objeto + polaroid/documento do caso) [M: picos do heatmap 0–7 s antes do item].
  Nenhum plano > 4 s; nada congelado ≥ 3 s; corte seco padrão; `whip` só em virada de bloco. (mantido)
```

### B2. "Estrutura visual de cada item": ajustes
```diff
- **Cartão do item** (`CartaoItem`: "No. N", nome, anos, selo-piada) abre o item; ... selo do item (`overlays.selo`: etiqueta "No. N" + nome ...)
+ **Cartão do item** (`CartaoItem`: nome, ano, selo-piada) abre o item, **sem "No. N"**; o selo do item mostra só o nome [H: sem contagem crescente, como o Steve; testar no 002 e comparar com o 001].
+ **Caso:** o **personagem adulto** ganha `Polaroid` (foto real quando houver licença; senão ilustração sem rosto + nome datilografado `Datilo`) e `Mapa2D` com cidade · ano.
- **O que mudou:** `DocGrifo` ... + `LinhaTempo` (sold → incident → law) + `CheckX`.
+ **O que mudou (≤ 15 s de fala):** o `DocGrifo` com carimbo e a `LinhaTempo` carregam o detalhe que saiu da fala (medidas, exceções, nº da regra), em 2–3 planos rápidos.
- Ponte: `KenBurns`/`StillParallax` com rótulo irônico ("SHATTERPROOF!").
+ **Ponte:** `NextUp` curto (≤ 2 s) com a **silhueta/objeto do próximo item + a palavra do dano** ("BURNED.", "SWALLOWED.") [P: o pico está na ponte; a ponte vende o dano do próximo].
```

### B3. Novo: thumb × vídeo
- O **objeto dominante da thumb aparece no hook (primeiros 3 s) e é o item 1**; os outros objetos da thumb aparecem como planos dos extremos no hook e são pagos no meio [M: par A do 001 pagou o dardo em 7:43; par C pagou em 1:27].

### B4. Fecho
```diff
- Fecho: `NextUp` (ou cartão do vídeo anterior).
+ Fecho: cartão do vídeo anterior com a isca falada nos últimos ~5 s + tela final (20 s de end screen do YouTube sobre o último plano). Sem plano de confete vazio.
```

---

## C. Fora do escopo do diff (anotar para aprovação junto)
- **`voz.md`:** `tts_fish.py --pausa-frase 0.14` (padrão 0,32) dentro do bloco; frases mais longas (menos pausas); e `--velocidade` 1,03–1,05 se o teste de 60 s ficar < 165 WPM (custo < US$ 0,05). [M: 82 s de pausa no 001; [P] só a pausa leva 153 → ~160 WPM; frases mais longas + velocidade fecham o resto.] Se a Verity acelerada ficar estridente, testar a reserva Ethan.
- **`titulo.md`/`thumb.md`:** sem mudança; só a regra B3 (objeto dominante = item 1).
- **Pacote:** descrição com "Watch next: <001>" + pergunta de comentário na linha 2; comentário fixado com a mesma pergunta.
