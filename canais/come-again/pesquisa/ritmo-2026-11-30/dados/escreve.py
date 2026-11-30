import json,sys,statistics as st
sys.path.insert(0,'.')
import analise as A
O=A.OUT;D=O.rsplit('/dados/',1)[0]+'/'
ids=A.IDS+['001-nosso']
R={i:json.load(open(O+i+'.analise.json')) for i in ids}
nome={'3Ika6QR1TPE':'S1 Candy','30jxZ2CMUHc':'S2 Snacks','GgmUXIcYshE':'S3 Fast Food','GI_cNBkEc-E':'S4 Cereals','2P87ieWQpRU':'S5 Happy Meal','Wjq6nIOg0w4':'S6 Thanksgiving','PZxGZWeoNXE':'T1 Squishy&Fidget','ot51FtzLbK8':'T2 90s Toys','001-nosso':'**001 nosso**'}
url=lambda i: f"https://youtu.be/{i}" if i!='001-nosso' else 'https://youtu.be/5VbgQq8fhyI'
fmt=lambda s:f"{int(s//60)}:{int(s%60):02d}"
cta={'3Ika6QR1TPE':'14:09 (“click this video right here”, ~99%)','30jxZ2CMUHc':'19:16 (99%)','GgmUXIcYshE':'16:57 (99%)','GI_cNBkEc-E':'15:44 (99%)','2P87ieWQpRU':'17:01 (99%)','Wjq6nIOg0w4':'15:27 (99%)','PZxGZWeoNXE':'16:45 ("…that\'s the most dangerous toys ever hidden in food, and it\'s right here.")','ot51FtzLbK8':'16:58 (“tell me in the comments…”, ~99%)','001-nosso':'nenhum falado; "Next up… we open another aisle." (~15:50); "Watch next"/pergunta de comentário: não achei na descrição'}
out=[]
P=out.append
P("""# COLETA · ritmo, estrutura de roteiro e retenção vs. canais modelados (30/11/2026)

Só dados medidos, sem recomendação (a análise é do job `come-again-ritmo-analise`). Coleta feita em 30/11/2026 por yt-dlp via WARP, ffmpeg local e API do próprio canal. Custo pago: US$ 0.
Certeza: **[M]** = medido por script/arquivo meu; **[O]** = observado (olhei frames/texto); **[E]** = estimativa/inferência.

## 0. Amostra e limites (leia antes das tabelas)
- 8 vídeos dos modelos + o nosso 001. **Steve Talks Food (S1–S6)**: os 4 de mais views de "produtos perigosos" (Candy 6,1 mi, Snacks 2,9 mi, Fast Food 1,4 mi, Cereals 637 mil) + os 2 mais recentes (Happy Meal, 27/11; Thanksgiving, 20/11; este último é comida caseira, não produto, e foi o de menor desempenho). **ToyAutopsy (T1–T2)**: o hit (Squishy, 1,4 mi em 4 dias) e o de brinquedos 90s (338 mil). Crunchy History não entrou: o RELATORIO.md o cita como originador, mas a fórmula/ritmo medido aqui é só dos dois que o Rodrigo citou.
- **Contagem de trocas de plano** = ffmpeg `scene > 0.3` em 360p, **só cortes duros**. Não conta animação dentro do plano (zoom, carimbo entrando, barra crescendo, overlay), que o Steve usa muito (O). Por isso o número do Steve (~10–13/min) **subestima o movimento percebido**; compare só como "cortes duros". No 001 o storyboard planeja **23,1 planos/min** (367 planos) e o ffmpeg mediu 18,5 cortes/min (**[M]**).
- **WPM** = palavras da legenda automática en (modelos) ÷ duração; no 001, palavras do `legendas.srt` ÷ 954,8 s. A legenda automática pode errar nomes, mas o total de palavras é confiável (**[M]**, ±3%).
- **Heatmap "most replayed"**: o YouTube só devolveu para 5 de 8 (S1, S2, S3, S4, S6). T1, T2 e S5 voltaram `heatmap: null` mesmo após 2 tentativas (vídeo novo demais ou poucas views por segmento). O heatmap é **relativo ao próprio vídeo** (1,0 = trecho mais re-assistido), não é retenção absoluta.
- **Retenção real do 001: sem dados.** `report.py come-again --retencao 5VbgQq8fhyI` → "Sem dados de retenção ainda"; consulta direta à Analytics API (por vídeo, por dia, por fonte de tráfego) devolve vazio para o 001 (publicado 29/11; atraso de 1–3 dias). Tem 229 views na Data API (tempo real), 0 likes, 2 comentários. CTR: não há na API.
- Os 5 vídeos anteriores do mesmo canal (formato antigo "Clearance Required", outros temas, tinham 16–122 views) dão uma referência fraca da **duração média do canal**: ver §6.

## 1. Tabela comparativa (medido)
| vídeo | views (30/11) | pub. | dur | palavras | WPM | cortes duros/min | cortes 0–30 s / 30–60 s | 1º item (s) | nº itens | s/item (mediana · mín–máx)¹ | CTA final |
|---|---|---|---|---|---|---|---|---|---|---|---|""")
for i in ids:
    r=R[i];c=r['capitulos'];it=[x for x in c if (x['ini_s']>0 or i=='PZxGZWeoNXE') and 'Intro' not in x['titulo']]
    first=14 if i=='PZxGZWeoNXE' else it[0]['ini_s']
    d=[x['dur_s'] for x in it];d2=d[:-1] or d
    v=229 if i=='001-nosso' else r['views'];dt='29/11' if i=='001-nosso' else (r['data'][6:]+'/'+r['data'][4:6])
    P(f"| [{nome[i]}]({url(i)}) | {v:,} | {dt} | {fmt(r['dur'])} | {r['palavras']:,} | {r['wpm']:.0f} | {r['trocas_min']} | {r['trocas_hook_0_30']} / {r['trocas_hook_30_60']} | {first:.0f} | {len(it)} | {st.median(d2):.0f} · {min(d2)}–{max(d2)} | {cta[i].split(' (')[0]} |".replace(',','.'))
P("""
¹ Sem o último item (que inclui a lição final + CTA, 86–167 s). Itens do Steve vêm dos capítulos do próprio criador (descrição); T1 vem dos capítulos auto-gerados do YouTube (11 capítulos, o 1º é o item "mercury maze" que começa a 0:00 e só "paga" o 1º item em ~0:14: o capítulo mistura hook + item 1); T2 não tem capítulos: reconstruí pelas frases "Number N is…" (**[M]** com 1 item inferido). 001: `capitulos.json`.

Medianas por canal (**[M]**): **Steve** WPM 168–179 (mediana ~170), cortes duros 10–13,6/min, itens 8–12 de ~90–120 s. **ToyAutopsy** WPM ~180, cortes duros 22–24/min, itens de ~60–90 s numerados em contagem regressiva. **Nosso 001** WPM 153, cortes duros 18,5/min, 8 itens de ~100–144 s.

### 1.1 Onde a promessa é paga (título "The Deadliest/Most Dangerous X Ever Sold")
Todos os 8 modelos e o 001 usam o mesmo esquema: o hook nomeia 2–3 extremos ("From A… to B… these are the … ever sold") e **o 1º item começa no "But first, we're starting with…" entre 9,5 s e 14 s** (S1 9,5 · S2 10,8 · S3 12,5 · S4 10,4 · S5 11,6 · S6 10,4 · T1 14,0 · T2 13,2 · 001 12,9 **[M]**). A primeira consequência dura (queimadura, ferimento, morte, processo) vem dentro do item 1, no **mesmo** minuto inicial em todos. Nos modelos, o item 1 é uma **anedota narrada com personagem e cidade/ano** (S1: "In 2003, a 9-year-old girl named Takwanda Diggs in Starke, Florida…"; S6: "Ryan Cushing… Victoria Ruvolo"); no 001, o item 1 abre por categoria ("Number one. The realistic toy gun. If you were a kid in the eighties, you probably had one.") e traz o 1º número em 0:34,7 (1.902 prisões em NYC 1982–86), as 20 mortes em ~0:50, a lei de 5/11/1988 em 1:10, o plugue laranja em 1:32 e o fecho "So that little orange tip you've seen your whole life?" em 2:02 (**[M]**, `legendas.srt`). O item 1 do 001 dura 123 s; no Steve o item 1 dura 73–95 s (Candy 87, Happy Meal 73, Thanksgiving 95).

Thumb × título (**[O]**, `dados/thumbs/mosaico-ordem.jpg`): modelos = **1 palavra + ponto** ("poison.", "banned.", "radioactive.", "not for kids.", "deep fried.", "burned.", "killed.") com 3 produtos reais (logos visíveis) sobre fundo escuro; a palavra promete o dano e o vídeo o entrega no 1º item. 001: "too late." + balão, dardo, clacker genéricos + 3 etiquetas com ano (WARNING 1994, BANNED 1988, SEIZED 1985): a promessa "regra que veio tarde" é paga com a lei de 1988 em 1:10 e a ponta laranja em 1:32–2:02; o documento real (Federal Register) aparece na folha de contato em ~1:30.

## 2. Hooks literais (primeiros ~60 s; legenda automática, pontuação do YouTube)""")
for i in ids:
    P(f"\n**{nome[i]}** ({fmt(R[i]['dur'])}):\n> "+R[i]['hook_literal_60s'].replace('\n',' '))
P("""

Padrão do hook (**[M]** nos 8 modelos): frase única de ~25–35 palavras no formato "From X to Y [to Z], this is the … ever sold." (T1 e T2 usam 3 extremos; S1–S6 usam 2) → "But first, we're starting with [objeto]" (9,5–14 s) → anedota com personagem. No 001: 2 extremos (da lei dentro de uma conta de energia ao aparelho legalmente "not a toy") + "Each one left a rule behind. But first…" → item 1 aos 12,9 s.

## 3. Esqueleto de cada vídeo (minutagem; `dados/*.analise.json` tem abre/fecha de cada item)""")
for i in ids:
    r=R[i];P(f"\n### {nome[i]} · {r['titulo']} · {fmt(r['dur'])}\n| ini | item | dur | WPM | cortes/min |\n|---|---|---|---|---|")
    for c in r['capitulos']:P(f"| {c['ini']} | {c['titulo']} | {c['dur_s']} s | {c['wpm']} | {c['trocas_min']} |")


import statistics
H={}
for i in A.IDS:
    H[i]=json.load(open(O+i+'.heatmap.json')).get('heatmap')
P("""
## 4. Heatmap "most replayed" (só S1, S2, S3, S4, S6; T1, T2, S5 = `null`; arquivos em `dados/<id>.heatmap.json`, 100 segmentos)
Picos = segmentos ≥ 0,8 e máximo local; vales = ≤ 0,2 e mínimo local. Escala relativa (1,0 = trecho mais re-assistido do próprio vídeo).
| vídeo | média | 1º 10% do vídeo | meio (1/3–2/3) | último 10% | picos (mm:ss · valor) | vales (mm:ss · valor) |
|---|---|---|---|---|---|---|""")
for i in A.IDS:
    h=H[i]
    if not h: continue
    v=[x['value'] for x in h];n=len(v);r=R[i]
    P(f"| {nome[i]} | {statistics.mean(v):.2f} | {statistics.mean(v[:n//10]):.2f} | {statistics.mean(v[n//3:2*n//3]):.2f} | {statistics.mean(v[-n//10:]):.2f} | "+', '.join(f"{a} · {b}" for a,b in r['heat_picos'])+" | "+', '.join(f"{a} · {b}" for a,b in r['heat_vales'])+" |")
P("""
Observado (**[M]**): nos 5 vídeos com heatmap o último 10% fica em 0,06–0,11 (o CTA final cai nesse trecho) e o 1º 10% em 0,31–0,64 (Thanksgiving, 0,64, o mais alto: o hook é a anedota do peru no para-brisa). Os picos dos vídeos de maior view (S1 6:32, S2 8:54, S3 8:40) caem em **itens do meio**, não no início.  S6 tem o pico máximo em 0:00 (hook/anedota do peru). Não classifiquei o conteúdo dos demais picos.

## 5. Ritmo detalhado (cortes duros por minuto; WPM por trecho de 30 s)
| vídeo | cortes por minuto (min 0,1,2…) | WPM por 30 s (mín–máx) |
|---|---|---|""")
for i in ids:
    r=R[i];w=r['wpm_30s'][:-1]
    P(f"| {nome[i]} | {', '.join(map(str,r['trocas_por_minuto'][:-1]))} | {min(w)}–{max(w)} (desvio {statistics.pstdev(w):.0f}) |")
P("""
Observado (**[M]**): o minuto 0 tem mais cortes que o resto em todos os modelos (S: 15–32; T: 24–29) e cai para 5–20 (maioria 6–13) nos minutos 5–15 do Steve; ToyAutopsy fica em 12–30/min (maioria ≥ 21) do começo ao fim. O 001 fica entre 12 e 23/min sem queda de ritmo no fim.

**O que aparece na tela [O]** (folhas de contato dos 12 primeiros ×10 s: `dados/thumbs/sheet_*.jpg`):
- **Steve (S1)**: ilustração/infográfico 2D plano em fundo escuro ou creme, com **etiqueta amarela de 2–4 palavras** em quase todo plano ("A REAL-LIFE CANDY", "HOW JAWBREAKERS ARE MADE", "2003 · STARKE, FLORIDA"), carimbos ("SETTLED", "BURNED A HOLE"), **foto real em moldura polaroid** sobre fundo desfocado, **trechos de TV** (MythBusters, com nome na tela) e **cartão de processo** (pasta "THE LAWSUIT"). Tela de transição "NEXT UP" com faixa de perigo. **Aparece o rosto do apresentador** (em estúdio, com microfone e luz LED) em momentos (frame 110 s) → o Steve usa o próprio rosto, falando à câmera.
- **ToyAutopsy (T1)**: mistura de **cenário 2D colorido com fotos reais em polaroid**, manchetes de jornal reais em tela cheia (Target "Fidget Spinners Reportedly Contain Too Much Lead"), **entrevista real recortada em janela** (mulher do grupo que testou), laudo com números ("33.000 ppm of lead"), barra de ranking numerada (#11…) e "BUT FIRST…" em letreiro. Citações de CBS/NBC etc. na descrição (clipes de TV, ~25 por vídeo, segundo o RELATORIO.md).
- **Nosso 001**: ilustração Codex de cenário (quarto/loja/estacionamento em estilo anos 80, brinquedos genéricos), **cartão numerado "No. 1"**, **linha do tempo** (1982/1985/1988 + etiqueta "TOO LATE"), **contador** ("40 INCIDENTS"), TV com clipe de domínio público, **documento real** (Federal Register com destaque) e fundo de confete roxo. Fonte da tela (storyboard): Codex+Remotion 407 s, liberado 153 s, Remotion 334 s, documento 44 s, terceiro 15,5 s (`storyboard.json`; 367 planos). **Não aparece rosto de apresentador.** Plano de confete/vazio visto em ~110 s no frame amostrado (intervalo entre planos).

## 6. Nosso 001: retenção, canal e entrega
- **Retenção/duração média/% visualizado/CTR do 001: sem dados** (ver §0). Reconsulte em 2–3 dias com `report.py come-again --retencao 5VbgQq8fhyI`.
- Referência do **mesmo canal, formato antigo** (Analytics API, 30/11/2026, **[M]**): duração média / % visualizado: Gettysburg 4:29 / 29,7% (122 views) · Bikini 6:12 / 38,6% (52) · Pearl Harbor 3:49 / 25,4% (47) · Midway 5:09 / 30,4% (19) · Chernobyl 6:24 / 38,6% (16). Amostras pequeníssimas; mesmo canal, outro formato, outro título. **Nenhum modelo (S/T) expõe média/% de visualização**: só o heatmap.
- Views do 001 em 30/11 (Data API): **229** em ~1 dia; Steve Talks Food tinha 22,7 mil inscritos e o ToyAutopsy 2,8 mil; o canal Come Again tem **1 inscrito** (**[M]**, `report.py`).
- Título/thumb A/B/C: o canal sobe o par A; `EMBALAGEM.md` registra B e C como alternativas (`entrega/youtube.txt`).
- Descrição do 001 (`entrega/youtube.txt`): resumo + capítulos + fontes; **não tem "Watch next"/CTA de comentário** nas primeiras linhas (T1 e T2 têm "📺 Watch next: <link>" e "Which one of these did you have? Tell me in the comments." no início da descrição [O], `descricao_ini` nos json).

## 7. Estrutura do roteiro: transições, abertura/fecho de item, perguntas, humor, CTA
Contagens por `grep` na legenda (**[M]**; "but" = palavra "but"; "but while" = a ponte "But while X, this next…"; perguntas = contagem aproximada de frases interrogativas com palavras de pergunta; a legenda automática pontua pouco, então **perguntas está subestimado** nos modelos):
| vídeo | "but" | "but while" | perguntas retóricas (aprox.) | observação |
|---|---|---|---|---|""")
obs={'3Ika6QR1TPE':'ponte fixa ao fim de cada item: "But while the Gobstopper did its damage in a split second, this next candy took its time."','Wjq6nIOg0w4':'ponte: "But at least that turkey was a stupid prank cuz this next one…"; humor: "Respect, Victoria"; moral final geral (termômetro de carne)','2P87ieWQpRU':'ponte: "But at least nobody got hurt… cuz this next toy…"; fecha com piada + isca do próximo vídeo ("…ate something from this next video")','PZxGZWeoNXE':'itens numerados em contagem regressiva ("Number 10 is…"); fala de pessoa real em janela; sem "But while", usa "Number N"','ot51FtzLbK8':'contagem regressiva; pede o comentário "which one of these you had? I know you had at least three" aos 1018 s','001-nosso':'ponte "But while X, this next one…" em 7 dos 7 fins de item (fixa, igual à do Steve); sem pergunta retórica detectada pela regex; tom de narrador neutro (`SCRIPT.md`)'}
for i in ids:
    r=R[i];P(f"| {nome[i]} | {r['but']} | {r['but_while']} | {r['pergunta_retorica_aprox']} | {obs.get(i,'')} |")
P("""
**Como cada item abre e fecha (Steve, S1/S5/S6, transcrição literal em `dados/*.analise.json` → capitulos[].abre/fecha) [O]:**
- **Abre** com o objeto familiar + pergunta/afirmação inocente ("black licorice is one of those candies that everyone has an opinion on… But either way, it's still edible, right? Well,…"; "It's basically a bowling ball with wings, right?") → caso com **nome, cidade, ano** → mecanismo em 1 frase → consequência (recall/lei/processo, "settled out of court").
- **Fecha** com a ponte "But while…/at least…, this next one…" que **antecipa o dano do próximo** (S1: "this next candy starts hurting the second it touches your tongue. This is Warheads").
- **Fecho do vídeo**: Steve S6 dá lição prática (termômetro de carne) e isca o próximo vídeo com um número chocante ("one of those restaurants literally named itself after a heart attack"); todos os 6 Steve terminam com "So click this video right here and I'll catch you in the next one." (a frase começa 2–6 s antes do fim). ToyAutopsy T2 pede comentário, e T1 só aponta "right here" para outro vídeo.
- **Nosso 001, como abre/fecha** (`dados/001-nosso.analise.json`): abre cada item com "Number N. <categoria>. <situação do dia a dia>" e fecha com a ponte "But while…, this next one…"; o último fecha com lição transversal ("Almost every fix came after the damage. Some took one bad year. Some took twenty-six.") e "Next up… we open another aisle." (sem link/CTA falado).

**Fecho/CTA (posição, falado):**
""")
for i in ids: P(f"- {nome[i]}: {cta[i]}")
P("""
## 8. Lista de fatos medidos (fonte · certeza)
1. Os 6 Steve têm 168–179 WPM (mediana ~170), T1/T2 180–181, o 001 **153** WPM (legendas: `dados/*.analise.json` → wpm; 001: `canais/come-again/videos/001-80s-toys/out/legendas.srt`) **[M]**.
2. Cortes duros/min: Steve 10,0–13,6; ToyAutopsy 22,4–24,4; 001 **18,5** (ffmpeg scene>0,3, 360p; `dados/*.cuts`: ver `analise.py`) **[M]**; planos planejados no 001: 23,1/min (`storyboard.json` stats) **[M]**.
3. O 1º item começa entre 9,5 e 14 s em todos os 9 vídeos (frase "But first") **[M]**.
4. Nos 5 vídeos com heatmap (S1, S2, S3, S4, S6) o último 10% do vídeo fica em 0,06–0,11 **[M]**; o 1º 10% fica em 0,31–0,64.
5. Os itens dos modelos duram 44–142 s (mediana por vídeo 81–114 s); no 001, 101–144 s (mediana 114 s) **[M]**.
6. O vídeo 001 tem 8 itens e 2.431 palavras; os modelos 8–12 itens e 2.542–3.250 palavras **[M]**.
7. Nos Steve S1, S5 e S6 (itens lidos um a um) a ponte "But while…/But at least…, this next one…" fecha os itens; "but while" literal: S1 1, S2 2, S3 2, S4 2, S5 0, S6 2; no 001, 7 (um em cada fecho dos 7 primeiros itens) **[M/O]**.
8. Palavras "but" por vídeo: Steve 24–40 (S1 32, S2 38, S3 26, S4 40, S5 26, S6 24), T2 15, T1 12, 001 **10** (contagem sobre legenda; legenda automática do YouTube não distorce "but") **[M]**.
9. Na folha de contato do S1 (0–120 s) aparece o **rosto do apresentador** (frame de 110 s); na do T1 (0–120 s) não, só polaroids/entrevista; o 001 (0–120 s) não tem rosto, tem ilustração Codex + documentos reais **[O]** (3 folhas; não varri o vídeo inteiro).
10. Descrição: Steve S1–S4 e S6 = frase-hook de extremos + capítulos; S5 = frase de contexto + hook; T1 e T2 = hook/pergunta + "📺 Watch next: <link>" + "Which one of these did you have? Tell me in the comments."; o 001 não tem "Watch next" nem pergunta de comentário **[O]** (`descricao_ini` nos json).
11. Retenção/média/CTR do 001: sem dados da API em 30/11 (publicado 29/11) **[M]**.
12. O canal já tinha 5 vídeos do formato antigo com 25–39% de visualização média (3:49–6:24 em 15–17 min) **[M]**, amostra de 16–122 views.
13. Thumbs dos modelos: 1 palavra com ponto + 3 produtos reais com logo; a nossa usa 3 produtos genéricos + 3 etiquetas com ano e a palavra "too late." **[O]** (`dados/thumbs/mosaico-ordem.jpg`; ordem: S1 S2 S3 / S4 S5 S6 / T1 T2 001).

## 9. Arquivos
`dados/<id>.info*.json` não foram copiados (grandes); ficam `dados/<id>.analise.json` (métricas, hook, capítulos com abre/fecha, CTA), `<id>.transcricao.txt` (legenda em blocos de 25 palavras com tempo), `<id>.heatmap.json`, `thumbs/` (thumbs reais, folhas de contato, mosaico). Vídeos 360p baixados ficam em `$TMPDIR` (fora do git) e foram apagados ao fim. Scripts: `dados/analise.py`, `dados/escreve.py`.
""")
open(D+'COLETA.md','w').write('\n'.join(out))
