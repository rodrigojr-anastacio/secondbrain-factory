# Repost · dossie-es/010 Cártel de Medellín · 12/12/2026

> **Rodada 2 (crivo r1 aplicado): as letras mudaram.** Final: **A = cena (ex-B)**, **B = rosto (ex-A, controle)**, **C = documento**, com títulos novos em B e C. As seções 1–3 e 5 ficam como na r1 (letras antigas); o que vale está na seção 6.

Vídeo: `youtube.videos.id = 45`, no ar como `XYhZGpBGjQ0` desde 18/11/2026, 845 s (14:05). O Rodrigo deixa esse não listado e sobe **o mesmo arquivo** com título e thumb novos (3 pares A/B/C para o "Testar e comparar"). Nada no vídeo muda: toda promessa abaixo está paga com timestamp da `out/legendas.srt`.
Arquivos desta pasta: `thumb-A/B/C.jpg` (1280×720, 128/295/186 KB, sem metadado de IA: grep = 0), `PRANCHA.jpg`, `mosaico-168.jpg` + `mosaico-168-legenda.md`, `youtube-repost.txt`, `cenas-thumbs.json` + `bases/` (Codex, US$ 0), texto composto em `../src/ThumbRepost.jsx` (entrada própria do Remotion: o `index.jsx` do vídeo não foi tocado), `evidencia/` (buscas yt-dlp, thumbs das refs, `refs-mosaico.jpg`, `grade-canal.jpg` com as 74 thumbs do canal).

## 1. Histórico: o que o vídeo já teve (e não repetir)
| quando | título | thumb | resultado |
|---|---|---|---|
| 18/11 (lançamento, A/B/C) | A "TODA la Historia del Cártel de Medellín en 14 Minutos \| Su Guerra contra la Extradición" · B "CÁRTEL DE MEDELLÍN: La guerra por una sola palabra" · C "Cómo el Cártel de Medellín tomó de rehén a todo un país" | A algemas abertas + "MEDELLÍN" + sello "INTOCABLES" · B página com palavra tarjada + "ART. 35" · C helicópteros sobre a fazenda + "¿RESCATE?" | CTR no Studio 0,59% (20/11) → 0,98% → 1,25% → 1,29% (28/11); vencedor do teste **não registrado** (`embalagem_variantes` sem share) |
| até 28/11 | título trocado para "Cártel de Medellín: la Guerra por la Extradición en 14 Minutos" (Reporting API) e depois "Cártel de Medellín: la Guerra por la Extradición" (`cta/publicados-cta.md`) | algemas (sha1 7ee0f166… em 28/11) | segue sem Escobar; CTR 1,25% em 3.609 impr. |
| 19/11 reembalagem (não aplicada no ar, até onde o banco mostra) | "Cómo Escobar tomó de rehén a todo un país" · "Escobar le declaró la guerra a una PALABRA" (A "El papel de 1979 que Pablo Escobar quería destruir" reprovado) | helicóptero sobre a fazenda + "¿RESCATE?" · "EXTRADICIÓN" riscada a caneta · (A: rosto de Escobar em duotone, reprovado 3× no crivo) | entregue no Drive; sem medição |
| 28/11 rotina (`youtube.reembalagem` id 16, status `sugerido`) | "Cártel de Medellín: la guerra de Pablo Escobar contra Colombia por una sola palabra" | busto de Escobar + "ESCOBAR" + sello "1980–1993" | nunca aplicada |
**Números atuais** (`nossos-videos.csv`, mineração 11/12): 333 views, **CTR 1,33%** (3.756 impr.; 1,11% em 7 d), retenção aos 60 s **82%**, 64,9% assistido, 71,8% sugeridos. O vídeo segura quem entra; quase ninguém entra.
**O que não funcionou e fica fora:** título sem o nome Escobar ("Cártel de Medellín" sozinho, a fórmula "TODA la historia… | subtítulo"), "extradición" como assunto do título, thumb sem ícone (algemas, documento tarjado, fazenda vista de longe). Nenhuma das 3 propostas abaixo repete título ou thumb já usados.

## 2. Evidência (mineração 11/12 + pesquisa de 12/12)
- **O nome-ímã é Pablo Escobar:** narcos é a família mais saturada do nicho (mediana 22,6 mil, 313 longos), mas o nome puxa: Dieck Docs `aUMcUbijZug` 15,5 mi (4,45×), Nat Geo `FEIWbZZL7CI` 1,8 mi (4,3×), Historias Vivas `mLtTM4-EOBs` 620 mil (5,06×). Em 12/12, 5 buscas yt-dlp (`evidencia/busca/`): o "Medellín" sozinho só aparece colado a Escobar.
- **Fórmula que pegou no nicho es:** nome famoso + aposto + "| Documental" (1,98× vs 1,16× sem "|", n = 254); nossos A/B decididos ganharam com o tema amplo nas primeiras palavras (Inquisición A 50,8%, Gestapo C 57,8%).
- **Thumb:** 8 de 8 do tema = foto do rosto de Escobar + "PABLO ESCOBAR" (`mosaico-168.jpg`). Regra do canal (23/11): o ícone do tema prevalece sobre "fugir do mosaico"; a diferença vem do traço em tinta e da paleta fria.
- Medianas: mineração 11/12 (`videos-canais-12m.csv`) ou lista do canal via yt-dlp em 12/12 (Nat Geo 422 mil n = 59; La Huella 16 mil n = 60; Canal de la Mafia 540,5 mil n = 18; DonovilDoc 34,5 mil n = 6). `search.list` = 0; `videos.list` ~35 ids.

## 3. Os 3 pares
| par | título (car.) | padrão do título | thumb (5 palavras) | padrão visual | texto da thumb |
|---|---|---|---|---|---|
| **A** | Pablo Escobar: la guerra del Cártel de Medellín contra Colombia \| Documental (76) | NOMBRE famoso: aposto descritivo \| Documental | busto de Escobar, noite, nome | `rosto-emocao` | "ESCOBAR" em letras cor papel |
| **B** | Cómo Pablo Escobar puso en jaque a Colombia para no ser extraditado (67) | Cómo + nome famoso + verbo + alvo | Escobar sai do helicóptero, Catedral | `cena-acao` | "ESCOBAR" preto no céu + tira datilografada "SU CÁRCEL" |
| **C** | La palabra que Pablo Escobar quiso borrar de Colombia (53) | La [coisa] que [nome famoso] [verbo] | Constituição com bandeira, palavra carimbada | `documento-evidencia` | "EXTRADICIÓN" datilografada + sello vermelho "PROHIBIDA" |
Diferentes entre si: A = rosto em close (70% da altura) sobre fundo escuro liso; B = figura de meio corpo numa paisagem diurna com helicóptero e prisão; C = objeto (livro aberto) sem pessoa, com a bandeira. 3 tratamentos de texto: letras cor papel sobre ardósia / preto sobre céu claro + tira datilografada / palavra datilografada no papel + carimbo vermelho chapado.
Políticas: nenhum título com muerte/matar/asesinato/ejecución; nenhuma arma, sangue, droga ou dinheiro nas 3 (prompts com "no weapons, no guards"; conferido nas bases).

### Par A · `rosto-emocao` · controle (o padrão que pegou no nicho)
- **Título:** "Pablo Escobar: la guerra del Cártel de Medellín contra Colombia | Documental". Nome-ímã na 1ª palavra, a organização logo depois (o assunto amplo, não o recorte), aposto descritivo e "| Documental".
- **Thumb:** busto de Escobar em tinta (rosto ~70% da altura, olhar fixo no espectador, metade do rosto na sombra), noite ardósia sobre os morros de Medellín com luzes pequenas; "ESCOBAR" gigante cor papel à direita; aba "EXPEDIENTE Nº 010". Sem sello: a versão com "1979–1997" ao lado do nome foi descartada porque lia como as datas dele (ele morreu em 1993).
- **Onde o vídeo paga:** 0:25 "Esta es TODA la historia del Cártel de Medellín." · 0:28–0:32 "la guerra que le hizo a un país entero por una sola palabra: extradición" · 2:24 Escobar entra no grupo · 3:04–3:17 suplente na Câmara, perde a imunidade · 3:40–3:57 oferta em Panamá "a cambio de que no haya extradición" · 6:58 "los Extraditables declaran la guerra total al Estado" · 7:03–7:17 atentados atribuídos ao cartel · 10:17–12:31 Escobar (entrega, fuga, queda) · 13:41–13:51 o custo da guerra.
- **Evidência do título** (videos.list 12/12):
  | link | canal | views | data | mediana | ×med |
  |---|---|---|---|---|---|
  | [mLtTM4-EOBs](https://youtu.be/mLtTM4-EOBs) "Pablo Escobar: la caza del capo más poderoso de Colombia \| Documental HD" | Historias Vivas | 619.673 | 08/09/2026 | 122.477 | 5,06× |
  | [cxkHF_0SD5c](https://youtu.be/cxkHF_0SD5c) "Pablo Escobar: La Caza del Hombre Más Buscado del Mundo \| La Huella \| Documental" | La Huella | 143.902 | 01/10/2026 | 16.000 | 9,0× |
  | [tMWvCvkf4lk](https://youtu.be/tMWvCvkf4lk) "IVÁN ARCHIVALDO: EL HEREDERO INTOCABLE DEL CHAPO \| DOCUMENTAL" (narcos) | CÓDIGO OSCURO | 162.917 | 18/11/2026 | 8.040 | 20,3× |
  | nicho: [AzSw50JE94s](https://youtu.be/AzSw50JE94s) Rosenberg 186.152 (10,8×) · [mCLpf_FwLdk](https://youtu.be/mCLpf_FwLdk) El Padrino 250.856 (7,0×) · [RrfD_fTnWpk](https://youtu.be/RrfD_fTnWpk) CIA 131.532 (3,2×, canal de 01/12) | | | | | |
  Contra: "PABLO ESCOBAR: ¿DÓNDE ESTÁN SUS MILLONES?" (CÓDIGO OSCURO `oWMj7yDPrFk`, 474 views, 0,06×; 14 min, sem aposto descritivo nem "| Documental").
- **Evidência da thumb** (rosto famoso dominante + nome): [FEIWbZZL7CI](https://youtu.be/FEIWbZZL7CI) Nat Geo, rosto de Escobar + nome, 1.821.039 · 09/10/2026 · 4,3×; [cxkHF_0SD5c](https://youtu.be/cxkHF_0SD5c) La Huella, rosto + "PABLO ESCOBAR" · 9,0×; [tMWvCvkf4lk](https://youtu.be/tMWvCvkf4lk) rosto do narco + nome grande · 20,3×. Ilustrado (não foto) com Escobar dominante: [zfpkt1vYtOA](https://youtu.be/zfpkt1vYtOA) Our History (en) 1.294.339 · 16/05/2026 · ~29× (medido em 19/11).
- **Colisão:** nenhum título com "la guerra del Cártel de Medellín contra Colombia" nas 5 buscas; o mais perto é "ESCOBAR CONTRA EL GOBIERNO" (History Latinoamérica, clipe de 4 min). Thumb: a layout rosto à esquerda + nome à direita é a do `3iuxJyNEl6Y` (nº 1 do mosaico); a nossa difere pelo traço em tinta, noite fria monocromática e uma palavra só.
- **Par:** o título dá o nome, a guerra e o país; a thumb dá o rosto. Pergunta: "uma guerra de um homem contra um país inteiro, por quê?" (o porquê é pago aos 0:32).

### Par B · `cena-acao`
- **Título:** "Cómo Pablo Escobar puso en jaque a Colombia para no ser extraditado". No tema, o "Cómo" é sempre sobre capturar Escobar (Dieck, Historias Vivas); aqui ele é o sujeito que encurrala o país. Diz o motivo (não ser extraditado) e guarda o "como" (atentados, reféns, Constituição).
- **Thumb:** de dia, 1991, montanha sobre Medellín: Escobar (barba curta e bigode, como na entrega) em meio corpo, grande à esquerda, andando calmo para o espectador, o helicóptero branco pousado atrás, a cerca e o prédio baixo da prisão, o vale de Medellín ao fundo; "ESCOBAR" preto no céu claro + tira datilografada "SU CÁRCEL". Nenhum guarda, nenhuma arma.
- **Onde o vídeo paga:** 0:28–0:32 (a guerra pela extradição) · 2:31–2:32 "que el tratado nunca los alcance" · 3:51 "a cambio de que no haya extradición" · 6:58–7:40 guerra total, atentados, sequestro · 8:46 "los rehenes eran su forma de presionar al gobierno" · 9:04 "Quiere que nadie, nunca, pueda ser extraditado" · 9:58 "la guerra por una palabra ya alcanza a cualquiera" · **cena da thumb: 11:18–11:36** ("un helicóptero aterriza en una cárcel nueva en las montañas de Envigado… De él baja Pablo Escobar… el lugar lo había escogido él. La llamaban La Catedral") + 10:17–10:50 (a negociação da entrega) e 11:49–12:09 (a fuga da mesma cárcel). "SU CÁRCEL" = 11:31.
- **Evidência do título:**
  | link | canal | views | data | mediana | ×med |
  |---|---|---|---|---|---|
  | [yUX7EYuwIvQ](https://youtu.be/yUX7EYuwIvQ) "CÓMO LOS ZETAS SUMIERON A MÉXICO EN EL CAOS \| DOCUMENTAL" (cartel × país) | CÓDIGO OSCURO | 298.402 | 14/09/2026 | 8.040 | 37,1× |
  | [aUMcUbijZug](https://youtu.be/aUMcUbijZug) "¿Cómo lograron ATRAPAR a PABLO ESCOBAR? \| Documental" | Dieck Docs | 15.494.466 | 11/10/2026 | 3.480.431 | 4,45× |
  | [s8ANHCwOj1s](https://youtu.be/s8ANHCwOj1s) "Cómo El MENCHO Capturó a Los Hijos Del CHAPO" | Relato Mafioso | 79.285 | 07/07/2026 | 24.623 | 3,2× |
  Mineração: "Cómo" no início = 2,23× vs 1,29× (n = 68). Contra: "DE POBRE A MILLONARIO: CÓMO PABLO ESCOBAR SE CONVIRTIÓ…" (CÓDIGO OSCURO `VOfwK2BoXZY`, 8.147, 1,0×: biografia genérica, sem alvo concreto).
- **Evidência da thumb** (cena real e datada da história colombiana/narco, pessoa ou ação dominante, sem rosto em close): [x3Ug-3HSKAY](https://youtu.be/x3Ug-3HSKAY) Historia Militar, Operación Jaque vista de cima · 395.176 · 02/08/2026 · 12,2×; [-vDHpMC85C0](https://youtu.be/-vDHpMC85C0) DonovilDoc, blindado no Palacio de Justicia · 367.666 · 11/11/2026 · 10,7× (mediana de só 6 longos); [s8ANHCwOj1s](https://youtu.be/s8ANHCwOj1s) Relato Mafioso, cena com os personagens + "LA NOCHE DEL SECUESTRO" · 3,2×. Aviso: thumbs só de La Catedral (o lugar) não puxam sozinhas (Kevin Bolaños `I97KNjL84g0` 1,36×; Crème du Crime `2R2HlejPSxM` 1,02×; Armapedia `iXsB7lTf2sg` 0,70×, 2025): por isso a prisão é cenário e Escobar o foco, e "La Catedral" fica fora do título.
- **Par:** o título diz que ele encurralou o país para não ser extraditado; a thumb mostra ele chegando calmo a uma prisão, "SU CÁRCEL". Pergunta: "preso por vontade própria, numa cadeia dele? como isso é vencer?". Não repete palavra do título.

### Par C · `documento-evidencia`
- **Título:** "La palabra que Pablo Escobar quiso borrar de Colombia". O fio do próprio vídeo (capítulo de fecho "La Palabra"). Lacuna curta (qual palavra) paga aos 0:32 e o vídeo inteiro responde se ele conseguiu.
- **Thumb:** livreto aberto da Constituição de 1991 sobre a mesa: à esquerda, a capa com a bandeira da Colômbia (amarelo em cima, metade) e o escudo; à direita, a página com "EXTRADICIÓN" datilografada e o sello vermelho chapado "PROHIBIDA". Sem pessoa.
- **Onde o vídeo paga:** 0:28–0:32 "por una sola palabra: extradición" · 2:31 · 3:51 · 9:04 · 10:47–10:50 "Espera una sola cosa. Una frase escrita en otra parte de Bogotá." · **11:06–11:16 a Constituinte vota «Se prohíbe la extradición de colombianos por nacimiento», 51–13–5** (a thumb) · 11:38 "La extradición, la palabra por la que el cártel hizo la guerra, quedaba prohibida en la nueva Constitución" · 12:47 "la extradición sigue prohibida" · 13:01 e 13:52 "la palabra volvió".
- **Evidência do título:**
  | link | canal | views | data | mediana | ×med |
  |---|---|---|---|---|---|
  | [dPb-LPhtjDA](https://youtu.be/dPb-LPhtjDA) "La Muerte que Pablo Escobar Nunca Perdonó" | Relato Mafioso | 288.921 | 25/07/2026 | 24.623 | 11,7× |
  | [dlpsaebVPzs](https://youtu.be/dlpsaebVPzs) "La traición que mató a Ramón Arellano Félix" | Relato Mafioso | 362.326 | 18/02/2026 | 24.623 | 14,7× |
  | [nXbogw8Z7Oc](https://youtu.be/nXbogw8Z7Oc) "La PRUEBA que debía CONDENARLO terminó SALVÁNDOLO \| O.J. Simpson \| Documental" | Dieck Docs | 16.218.005 | 04/09/2026 | 3.480.431 | 4,66× |
  O vocabulário deles (muerte, mató) fica de fora (política). Contra: "La noche que POPEYE casi MATA a ESCOBAR" (`kJ2QJeh4qKI`, 5.175, 0,21×) e o nosso "El papel de 1979 que Pablo Escobar quería destruir" (19/11, reprovado no crivo r3 com 74/100, sobretudo pela thumb de rosto e lacuna "adivinhável").
- **Evidência da thumb** (documento dominante em close, nicho es): [rMvLbydNNrQ](https://youtu.be/rMvLbydNNrQ) History Latinoamérica, folha "TOP SECRET" · 99.458 · 29/10/2026 · med. 7.939 · 12,5×; [xM6rAUtprH8](https://youtu.be/xM6rAUtprH8) History Latinoamérica, Declaração de Independência em close · 82.741 · 28/07/2026 · 10,4×; [RVoa0_8-6ng](https://youtu.be/RVoa0_8-6ng) Balfour, documento + "67 PALABRAS" · 23.991 · 14/08/2026 · ~78× (canal com 5 longos). No tema não há nenhuma thumb de documento (8 de 8 rosto).
- **Par:** o título pergunta qual palavra; a thumb mostra a palavra e que ela foi proibida. Pergunta: "ele conseguiu mesmo apagar a extradição da Constituição? e depois?". A thumb não diz o fim (1997).

## 4. Qual eu poria como A (principal)
~~Par A (rosto, r1).~~ Substituído na rodada 2 pelo crivo r1: o principal é o par de cena (agora **A**). Ver seção 6.

## 5. Riscos
- **"| Documental" num vídeo de 14 min:** os do nicho têm 35–110 min. Quem chega esperando 50 min pode sair antes; a retenção aos 60 s atual (82%) é a métrica a vigiar no Studio.
- **Thumb A no padrão da manada** (rosto + nome; a composição lembra a nº 1 do mosaico): ganha por reconhecimento, não por diferença. Se perder no teste, a leitura é que o traço em tinta não compete com foto nesse tema.
- **Thumb B paga tarde:** a cena (La Catedral) aparece aos 11:18; antes disso ela é só a consequência anunciada (a guerra "por una palabra" desde 0:28). Escobar desenhado com barba (fiel a 1991) é menos icônico que o bigode clássico: por isso o nome escrito.
- **Thumb C sem Escobar:** o ícone é da Colômbia (bandeira), o nome vem no título (5ª–6ª palavra). Se o crivo exigir Escobar na imagem, o conserto é pôr a ficha dele presa à página (cuidado: ficha policial = vizinha 024 C).
- **Atribuição:** o vídeo atribui atentados e sequestros "al cártel"/"los Extraditables", com Escobar como chefe (2:24, 3:51, 10:17–11:31); os títulos dizem o que ele quis/fez (encurralar o país, apagar a palavra), não que ele pessoalmente sequestrou.
- O vencedor do teste de 18/11 nunca foi registrado: se o Rodrigo tiver o print do Studio, vale anotar antes de subir (para saber se ART. 35 ou ¿RESCATE? chegaram a rodar).
- Custo: Codex US$ 0 (3 bases na 1ª tentativa, sem fallback). Nada subiu ao Drive nem ao YouTube.

## 6. Rodada 2: correções do crivo (12/12/2026)
Crivo r1 (`CRIVO.md`, não editado): A AJUSTAR, B APROVADO (75/100), C AJUSTAR; "qual é o A: Par B". Tudo aplicado:

| | r1 | r2 (final) |
|---|---|---|
| **A** (principal) | rosto · "Pablo Escobar: la guerra del Cártel de Medellín contra Colombia \| Documental" | **cena-acao** (ex-B) · **"Cómo Pablo Escobar puso en jaque a Colombia para no ser extraditado"** (67 car., título igual) · thumb com "SU CÁRCEL" maior |
| **B** (controle) | cena · "Cómo Pablo Escobar puso en jaque…" | **rosto-emocao** (ex-A, mesma thumb) · **"Pablo Escobar y la guerra contra Colombia por una sola palabra"** (62 car.; sem "\| Documental") |
| **C** | documento · "La palabra que Pablo Escobar quiso borrar de Colombia" | **documento-evidencia** (mesma thumb) · **"La votación que Pablo Escobar esperaba para entregarse"** (54 car.) |

O que mudou, item por item:
- **Reordenação A↔B:** `bases/A.jpg` ↔ `bases/B.jpg` trocadas de nome, ids de `cenas-thumbs.json` trocados (o `bases/codex_log.jsonl` ficou com os ids da r1: lá "A" = rosto, "B" = cena), componentes `A`/`B` trocados em `../src/ThumbRepost.jsx`. `thumb-A/B/C.jpg` re-renderizadas (1280×720; 296/131/221 KB; `-map_metadata -1`; grep de metadado de IA = 0 nas 3).
- **"SU CÁRCEL" maior (thumb A):** fonte 48 → 92 px (~1,9×; letra ~60 px = 8,3% da altura, pedido ≥ 8%). Para não cobrir o helicóptero, a tira desceu do céu para o vale (top 404, à direita), com a cidade escurecida atrás dela (gradiente radial, o "opcional" do crivo). Conferido a 1280 e a 168: lê inteira na faixa de 168 da `PRANCHA.jpg` e no mosaico (nº 5).
- **"| Documental" cortado** (todas as refs têm 42–57 min; o vídeo tem 14).
- **Lacuna "palabra" só no B** (saiu do C, onde a thumb respondia o título).
- `PRANCHA.jpg`, `mosaico-168.jpg` (posições embaralhadas de novo: nossas agora nº 2 = C, 5 = A, 10 = B) + `mosaico-168-legenda.md`, e `youtube-repost.txt` (tabela A/B/C e 1º parágrafo da descrição; capítulos, fontes e tags iguais) atualizados.

Onde o vídeo paga os títulos novos (`out/legendas.srt`, conferido em 12/12):
- **B** "…la guerra contra Colombia por una sola palabra": 0:28,685–0:33,550 "Y de la guerra que le hizo a un país entero por una sola palabra: extradición." Sustentado em 9:58 ("la guerra por una palabra ya alcanza a cualquiera") e 11:38–11:44 ("La extradición, la palabra por la que el cártel hizo la guerra, quedaba prohibida…"). A thumb B (rosto + nome) não diz a palavra, então a pergunta fica aberta.
- **C** "La votación que Pablo Escobar esperaba para entregarse": 10:47,041–10:53,751 "Pero Escobar todavía no se entrega. Espera una sola cosa. Una frase escrita en otra parte de Bogotá." · 11:06,301–11:18,231 a Constituinte vota «Se prohíbe la extradición de colombianos por nacimiento», 51–13–5 · 11:18,601–11:31,551 "Horas después, un helicóptero aterriza… De él baja Pablo Escobar. Se entrega…". A thumb diz **qual** votação; o título conta a consequência (o homem mais procurado se entrega por causa dela).
- **A** (título igual ao da r1): pago em 0:28–0:33, 9:04 ("Quiere que nadie, nunca, pueda ser extraditado") e na cena da thumb 11:18–11:37; "SU CÁRCEL" = 11:31,921–11:37,851 "Según investigaciones posteriores, el lugar lo había escogido él. La llamaban La Catedral."

Políticas conferidas de novo: nenhum título com muerte/matar/asesinato/ejecución; os 3 com Escobar nas 5 primeiras palavras; nenhuma palavra do título repetida na thumb do mesmo par (A: "SU CÁRCEL" × título sem "cárcel"; B: "ESCOBAR" = o nome, regra provisória do Testar; C: "EXTRADICIÓN/PROHIBIDA" × "votación/entregarse"). Custo da r2: US$ 0 (sem nova base). Para a r3 do crivo: conferir itens 0, 3, 6 e 8 de B e C, e o tamanho da tira no A.
