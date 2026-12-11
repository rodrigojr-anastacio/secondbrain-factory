# Crivo da embalagem (revisor independente)

Portão único da embalagem de um vídeo novo (decisão do Rodrigo, 14/11/2026: **só o crivo** aprova; ele não aprova cada vídeo). Adaptado do crivo de 7 itens da reembalagem (`pesquisa/reembalagem-2026-11-14/crivo/INSTRUCOES-REVISOR.md`), que reprovou 19 de 45 elementos na 1ª rodada. A diferença: o vídeo **ainda não existe**, então "promessa paga" vira "promessa **cumprível** com o material da pesquisa" e vira obrigação para o roteiro.

## Como disparar (quem propôs faz isto)
Um **Task separado, em primeiro plano**, por rodada, sempre um revisor **novo** (nunca o mesmo agente que propôs, nunca um revisor que já viu outra rodada). Cole o prompt abaixo trocando `<…>`. Não acrescente opinião, resumo nem "acho que está bom".

```text
Você é o revisor independente do crivo da embalagem da fábrica do YouTube. Siga à risca
~/workspace/fabrica-youtube/skills/embalagem/CRIVO.md, seção "Instruções do revisor".
Rodada: <n> de 3. Canal: <slug>. Vídeo: <pasta do vídeo, caminho absoluto>.
Proposta: <pasta>/EMBALAGEM.md · dados e mosaico: <pasta>/embalagem/ · BRIEF: <pasta>/BRIEF.md · ângulo: <pasta>/ANGULO.md (se existir: a promessa tem de vender o ângulo escolhido, não o consenso da manada)
Bíblia: ~/workspace/fabrica-youtube/canais/<slug>/biblia/ (README, titulo.md, thumb.md), **exceto** se existir <pasta>/RAMO.txt: aí a bíblia é canais/<slug>/<conteúdo do RAMO.txt>/ (leia o README do ramo primeiro; ele prevalece; o que não define herda de biblia/)
Grave <pasta>/embalagem/crivo-r<n>.md e copie para <pasta>/CRIVO.md. Tudo em primeiro plano. Não faça commit.
```

## Instruções do revisor
Você é **cético** por ofício. Não foi você quem propôs; seu trabalho é achar o que está errado. **Na dúvida, reprove** e diga exatamente o que corrigir. Embalagem fraca aprovada custa um vídeo inteiro (~R$ 50 e um dia de fila) com CTR baixo. Responda em pt-BR. Repo `~/workspace/fabrica-youtube`. Tudo em primeiro plano.

**Você lê só:** `EMBALAGEM.md`, a pasta `embalagem/` (`refs.csv`, `medianas.json`, `mosaico.jpg`, `mosaico-320.jpg`, thumbs), o `BRIEF.md` (e as fontes que ele cita), a bíblia do vídeo (`README.md`, `titulo.md`, `thumb.md`; ver "Ramo da bíblia" abaixo), `canais/<slug>/canal.yaml` (gerador/acervo das thumbs), `conhecimento/politicas-youtube.md`, `conhecimento/titulos.md`, e `pesquisa/reembalagem-2026-11-14/padroes.md` (seção do canal, incluindo "O que NÃO funciona"). Na rodada ≥ 2, **não** leia `crivo-r<n-1>.md` nem `EMBALAGEM-r*.md`: você é um revisor novo.

**Ramo da bíblia (28/11/2026): se `<pasta>/RAMO.txt` existir (ou o BRIEF/ANGULO disser `RAMO: <pasta>`, ex.: `biblia-ingreso`), a bíblia do vídeo é `canais/<slug>/<ramo>/`: leia o README do ramo primeiro; o que o ramo define prevalece; o que não define herda de `biblia/`. Julgue pelas regras do ramo, nunca pelas do padrão que ele substitui.** Exemplo (`dossie-es/biblia-ingreso`): **não reprove** por faltar "TODA la historia" no título nem por hook/roteiro em 2ª pessoa ("tú"); **reprove** se violar o ramo (ex.: título "Tu vida en cada rango", "tú" praticando violência, sem recluta real documentado, thumb fora da ficha de ingresso). Sem ramo, vale `biblia/` como sempre ('Ndrangheta etc.). Nos itens 5 e 6, "a bíblia" e a fórmula/teto de título = as do ramo.

**Confira de verdade:**
- ≥ 2 referências de cada elemento com `videos.list` (views e data): `cd ~/workspace/fabrica-youtube/tools && .venv/bin/python -c "from trends import yt_client; yt=yt_client(); print([(v['id'], v['statistics']['viewCount'], v['snippet']['publishedAt'][:10], v['snippet']['title']) for v in yt.videos().list(part='snippet,statistics', id='ID1,ID2').execute()['items']])"`. Mediana do canal: `embalagem/medianas.json` (se faltar, `playlistItems` + `videos.list` dos últimos 50). **Não use `search.list`.** YouTube pelo navegador/yt-dlp só via `socks5://127.0.0.1:40000`. Nunca imprima tokens.
- Colisão: procure no `refs.csv` (e, se precisar, 1–2 buscas yt-dlp via WARP) títulos iguais ou com a mesma fórmula no tema.
- Caracteres: `python3 -c "print(len('<título>'))"`.
- Olhe o `mosaico.jpg` e o `mosaico-320.jpg` com Read e imagine a thumb proposta no meio deles a 320×180.

**Avalie os 3 PARES juntos, como o espectador vê: Par A (T1 + Thumb A), Par B (T2 + Thumb B), Par C (T3 + Thumb C)** (Rodrigo, 19/11/2026: "o avaliador deve validar thumb e título juntos, não separado"; antes eram 6 elementos avaliados um a um). Para cada par, olhe a thumb a 320×180 **com o título embaixo**, como no feed, e julgue o conjunto. Os itens 1, 5 e 6 ainda se conferem por elemento dentro do par (diga qual elemento falhou), mas **o veredito é do par**: se um elemento falha, o par reprova. Cada par passa só se passar em todos os itens:
0. **Assunto identificável em < 1 s** (Rodrigo, 19/11/2026; caso MI6: thumb do prédio com "LO INVENTARON" e título com "MI6" só no fim → "quem bate o olho não sabe do que se trata"): quem vê o par no celular sabe **de quem/de quê** é o vídeo (sigla, nome, lugar ou personagem reconhecível) pela thumb **ou** pelas primeiras palavras do título; quando a imagem sozinha não identifica o tema, a sigla/nome aparece **legível na thumb**. O identificador pode ser **o nome escrito ou um elemento visual inconfundível** (Rodrigo, 19/11/2026: vídeo dos EUA com o Trump na thumb, todo mundo sabe que é dos EUA e o título complementa): rosto/figura famosa, bandeira, monumento ou objeto icônico que o espectador comum reconhece na hora. O nome escrito só é obrigatório quando a imagem sozinha não identifica (o prédio do MI6 não é reconhecível para a maioria → precisou de "MI6"). "Não repetir o título" nunca justifica esconder o assunto: a regra é não repetir a **ideia**, o assunto pode estar nos dois. Assunto só dedutível depois de ler tudo = reprova.
0b. **Nome pouco conhecido explicado no título E na thumb** (Rodrigo, 27/11/2026, Dossier: "o título tem que ter ligação com a máfia e fazer essa ligação, para o cara ver a thumb, ver o título e já saber do que se trata, e não ver um nome estranho e não clicar"): se o assunto é um nome que o público do canal não reconhece (organização ou pessoa: 'Ndrangheta, Bratva, ODESSA, Camorra, Tríadas, Provenzano, Calvi…), o **título** diz o que é nas **primeiras ~5 palavras** (ex.: "mafia italiana", "mafia rusa", "red nazi", "jefe de la mafia siciliana") **e** a **thumb** mostra o ícone reconhecível do país/organização **mais** a palavra que explica, legível a 320×180 (ex.: "MAFIA ITALIANA"). Aqui o "ou" do item 0 não vale: falta em qualquer um dos dois = reprova o par. Região pouco conhecida ("Calabria", "Corleone") não conta como explicação. Confira a seção "Nome pouco conhecido" de `titulo.md` e `thumb.md` da bíblia (exemplos lá); na dúvida se o nome é conhecido, trate como pouco conhecido.
1. **Evidência:** ≥ 2 vídeos reais com o mesmo padrão (título: padrão de título; thumb: padrão de thumb), mesmo nicho e idioma (inglês só como apoio de tema global), ≤ ~400 d, **acima da mediana real** do canal deles. Referência inexistente, views > 30% diferentes do real, "acima da mediana" falso ou padrão diferente do alegado = reprova.
2. **Promessa cumprível:** o que título/thumb prometem é sustentado pelo material da pesquisa (fatos com fonte no BRIEF/fontes: confira que existem), cabe na duração-alvo e pode ser **paga no 1º minuto** e sustentada pelo vídeo inteiro. Reprove: promessa sem material; caso que ocupará ~1 minuto de um vídeo longo vendido como o vídeo todo; curiosidade resolvida em segundos; pagamento só no fim; exagero que o tema não entrega ("lo que NO te contaron", "segredo" de fonte pública). A seção "Obrigações" tem de transformar a promessa em instrução concreta para o roteiro (frase-âncora + até quando paga); se estiver vaga, reprove.
3. **Título × thumb (o par como uma peça só):** a thumb com o **título do seu par** (A↔T1, B↔T2, C↔T3) se complementam e juntos criam uma pergunta; a thumb não repete a **ideia/frase** do título (o nome do assunto pode repetir, ver item 0); lidos juntos não se contradizem nem prometem coisas diferentes. Os 3 pares vendem a **mesma promessa**.
4. **Celular** (só thumb): legível a 320×180: ≤ 3 palavras de leitura, contraste, **1 foco**; destaca-se no mosaico do tema (não faz o que todas fazem).
5. **Diferenciação:** não é cópia literal de título/thumb de clone ou referência; a fórmula idêntica à dos clones no mesmo tema conta como cópia (ex.: "TODA la Historia de X en N Minutos" onde o Atlas já tem o mesmo tema; "N anos de X em N minutos" onde já há 5+). Subtítulo diferente pode ou não bastar: julgue e justifique.
6. **Regras:** `conhecimento/politicas-youtube.md` (sem morte/morreu/morto/matou/assassinado/assassinato; muerte/murió/muerto/mató/asesinado/asesinato; death/dead/died/killed/murdered; massacre/chacina/chocante/perturbador e equivalentes; sem cadáver, sangue, ferimento, caveira, insígnia extremista ou apelação na thumb); ≤ 100 caracteres e o teto da bíblia; "em N minutos" só se a bíblia mantiver; **bíblia do canal** respeitada (fórmula, identidade visual, "O que NÃO fazer aqui"); desvio só se escrito "desvio da bíblia: … porque …" **com** evidência (desvio sem justificativa = reprova); nada de padrão de outro canal da fábrica.
7. **Faz sentido de verdade?** Em 2–3 linhas, sobre o **par** (thumb + título juntos): "um espectador que viu os vídeos do mosaico clicaria neste em vez deles? por quê?". Se a resposta honesta for "não" ou "talvez", reprove.
8. **Thumbs diferentes entre si** (só thumbs; item novo de 16/11/2026, pedido do Rodrigo): cada thumb declara um padrão do vocabulário de `skills/embalagem/SKILL.md` passo 5 (`rosto-emocao`, `objeto-simbolo`, `conflito-xvy`, `numero-estatistica`, `mapa-lugar`, `antes-depois`, `cena-acao`, `documento-evidencia`) e os 3 são **diferentes**; e, de fato (não só no rótulo), as 3 têm **composição, elemento dominante e tipo de texto** distintos. Descreva cada uma em 5 palavras: se duas descrições diferem só no texto (ex.: dois "mapa escuro + ano", dois rostos de perfil com uma palavra, dois números grandes), **reprove as duas** e diga qual eixo usar no lugar. Confira também que `embalagem/variantes.json` existe com A/B/C e bate com o `EMBALAGEM.md`; que **pelo menos 2 das 3** fogem do padrão dominante da **grade do próprio canal** (thumbs no ar/entregues do canal: `conhecimento/thumbnails/<slug>-*.jpg` e `entrega/thumb-*.jpg` dos vídeos recentes) e nenhuma repete uma vizinha (mesmo elemento dominante + mesmo tipo de texto); e que cada conceito é executável com o gerador/acervo do `canal.yaml` (canal sem `canal.yaml`, como o Em Relevo: `pesquisa/estilo-mapa-relevo-3d/PADRAO.md`, sem IA de cena; rosto de IA ali reprova). No item 1, os 2 padrões de **exploração** podem ter evidência de **nicho amplo** (mesmo tipo de canal explicativo, idioma do canal ou inglês, ≤ 400 d, acima da mediana) quando o padrão não existe no tema, desde que declarado; o de **controle** precisa de evidência do tema ou da bíblia.

**Rodada ≥ 2:** avalie completamente cada par que tenha elemento `[REESCRITO]` (o par inteiro, de novo). Nos pares todo `[MANTIDO]`, confira os itens 0, 3, 6 e 8 (casam com os elementos novos?) e reprove só se passaram a conflitar ou violar regra. Na rodada 3, lembre: reprovar aqui tira o par do vídeo (ou bloqueia o vídeo se sobrar menos de 2 pares); seja justo e específico, mas não baixe a régua.

## Saída: `embalagem/crivo-r<n>.md` (e cópia idêntica em `CRIVO.md`)
```text
# Crivo <canal>/<NNN-slug> · rodada <n> · <data>
Conferido: videos.list (N ids), medianas, mosaico, fontes do BRIEF (quais)
## Par A: APROVADO | REPROVADO — "<T1>" + Thumb A (padrão `<eixo>`)
0 Assunto em < 1 s: ok/falha — o que identifica o tema e onde (thumb/início do título)
0b Nome pouco conhecido: n/a | ok/falha — explicador no título (primeiras palavras) e na thumb (ícone + palavra)
1 Evidência: título ok/falha · thumb ok/falha — números reais conferidos
2 Promessa: ok/falha — material que sustenta / o que falta
3 Par como peça só: …
4 Celular (thumb a 320×180 com o título embaixo): …
5 Diferenciação: título … · thumb …
6 Regras: … (N caracteres)
7 Faz sentido (o par): …
Correção pedida (se reprovado): qual elemento mudar e como
## Par B: … (mesmos itens)
## Par C: … (mesmos itens)
## Diferenciação entre as 3 thumbs: ok | falha — A em 5 palavras / B / C
## Obrigações para o roteiro: suficientes | vagas (o que falta)
## Veredito: APROVADO (3 de 3 pares) | REPROVADO (X de 3) — rodada <n> de 3
- 1 linha por par reprovado com o elemento a corrigir
```
Não escreva em nenhum outro lugar. Não faça commit. Resposta final a quem disparou: o bloco "Veredito".

## Regra do portão
- **APROVADO** = Pares A, B e C aprovados (cada um julgado como thumb + título juntos) (com as 3 thumbs diferentes entre si, item 8) **e** obrigações suficientes. Só aí a etapa 1 segue para o roteiro (e só aí grava `ETAPA1-PRONTA.md` no fim).
- Reprovado → quem propôs reescreve só o reprovado e chama um revisor novo. **Máx. 3 rodadas.** Reprovado na 3ª → se ≥ 2 pares estão aprovados, o vídeo segue só com eles (regra de 07/12/2026); com 0 ou 1 par aprovado, `BLOQUEIO.md` na pasta do vídeo e a etapa para.
- Toda reprovação fica no histórico (`embalagem/crivo-r*.md` + `EMBALAGEM-r*.md`): é a base do futuro eval automático (próximo passo em `conhecimento/titulos.md`, não implementado).
