# ETAPA 1 PRONTA · lotr-fr/002-radagast · `youtube.videos` id 75 · 04/12/2026

Bíblia **v2** (`canais/lotr-fr/biblia/`, `biblia_versao='v2'`). Status no banco: `producao`.

## Embalagem (crivo aprovado na r3; pares registrados em `youtube.embalagem_variantes`)
| Par | Título | Thumb (padrão visual) |
|---|---|---|
| A | **La vraie mission de Radagast le Brun** | `objeto-simbolo`: cajado castanho com broto verde e passarinho, manga castanha; « CHOISI PAR ELLE » |
| B | **Pourquoi Tolkien dit que Radagast a échoué** | `conflito-xvy`: Manwë (azul, águia) × Yavanna (verde, trigo), feixe dourado, Radagast de costas pequeno; « DEUX MAÎTRES » |
| C | **Radagast et les Aigles : le sauvetage de Gandalf expliqué** | `cena-acao`: Grande Águia levando figura cinza do alto de Orthanc (4 pilares, chifres), noite de lua; « PAS UN HASARD » |

**Promessa:** Tolkien julgou Radagast um fracasso; o vídeo mostra a missão verdadeira dele (dois senhores, Manwë e Yavanna), por que o verdito diz que ele falhou e por que não foi acaso a Águia que salvou Gandalf ter vindo ao chamado dele (o pacto de Manwë e Yavanna).
**Onde é paga (tempos a 155 ppm):** "il a échoué" 0:00 · "deux maîtres" 0:09 · "l'Aigle est venu sauver Gandalf… un pacte avant le Soleil" 0:13–0:24 · T2 (verdito pela régua de Manwë, HUD) 0:54 · T1 "choisi par Yavanna" 1:32 e "la vraie mission" 2:07 · o pacto 3:03–4:15 · T3 o resgate 7:45 e "des nouvelles, pas des fardeaux" 7:53 · payoff (chamado do servo de Yavanna → Águia dos dois → servo de Manwë salvo) 8:05–8:56 · veredito nas duas colunas 9:06–10:47.
- Desvio declarado: o resgate (T3) caiu em ~7:45, não ~6:00 como previa o EMBALAGEM. Motivo: o crivo de ângulo r1 mandou pôr o pacto e os precedentes **antes** de 3018 (romper o arco do Tolkien Untangled); o hook já entrega a Águia em 0:13 e o mecanismo do chamado está montado desde 4:15.

## Ângulo e roteiro
- **Ângulo: "o pacto das Águias"**: as Águias nascem do encontro dos pensamentos de Manwë e Yavanna e "ouvirão a voz de quem nos chama"; Tolkien conta dois chamados antes (Fingon → Thorondor; os bichos espalham a notícia de Beren → Thorondor), e em 3018 quem chama é o servo de Yavanna. Leitura nossa, dita como tal (N54).
- Roteiro em francês nativo: **68 blocos, 1.830 palavras, ~11:48** a 155 ppm (`SCRIPT.md`, `blocos.json`, fonte `roteiro.py`). 3 loops numerados (L1 N02→N62, L2 N17→N53, L3 N28→N50); 10 cartões de citação "(trad. libre)" com obra/capítulo; fecho aponta para Bombadil (« Après l'Anneau », ep. 2) + pergunta.
- Palavras proibidas (mort/tué/massacre…) não aparecem em título, descrição ou tags (só títulos existem nesta etapa).
- `SOURCES.md`: todo fato com citação em inglês do livro; marcação [P]/[M] refeita com grep nas 8 transcrições.
- **Detector de cópia: 8/100 (ok)** · **Crivo de ângulo: REPROVADO r1 → APROVADO r2** (`CRIVO-ANGULO.md`, `roteiro-crivo/`); anedotas próprias 13–15 de 26 (50–58%, meta 50%).

## Storyboard (`STORYBOARD.md`, `storyboard.json`, `cenas.json`)
- **91 planos**, **53 imagens novas** (Codex, US$ 0), 11 reusos (17%, nenhum antes de 3:00 nem < 60 s).
- Tipos: pintura 58 · numero 15 (HUD « LA MISSION » com colunas MANWË | YAVANNA e contador « LES APPELS n/3 », um por vez) · citacao 10 · capitulo 4 · **mapa 4** (todos com motion).
- Ritmo: hook 15,5 trocas/min, corpo 7,4/min. Atmosfera de código por plano (névoa, folhas, nuvens, halo da lua, brasas…). Sem parallax, sem vídeo de IA, nenhum close de rosto.

## Portão de lore (`LORE-PROMPTS.md`, rodadas em `lore/`)
- **19 fichas novas** em `biblia/canon/`: aule, nains, ents, thorondor, fingon, maedhros, thangorodrim, angband, beren, luthien, huan, bree, nazgul, orodruin, hobbits, zirakzigil, morgoth, carcharoth, silmarils.
- 41 de 53 cenas julgadas (as 12 sem entidade de Tolkien ficam para a eval de imagem): **40 passam e 1 fica em "corrigir"** (I032, fuga de Beren e Lúthien em plano aberto, nota 7, com a última correção do juiz aplicada).
- Juiz: **US$ 3,18** (teto US$ 3; rodadas finais com Haiku para economizar). Os prompts aprovados estão em `lore/prompts_lore.json` e já entram no `cenas.json`.

## Amostras de voz Fish (`voz-amostras/VOZES.md`), drama-3, hook final, US$ 0,068
| | Voz | Perfil |
|---|---|---|
| `voz-amostras/voz-1.mp3` | « Le narrateur » | masculina grave, cinematográfica |
| `voz-amostras/voz-2.mp3` | « Arnold » | masculina média, contador de histórias |
| `voz-amostras/voz-3.mp3` | « Clémence » | feminina, calma (mais lenta) |
O Rodrigo escolhe. O `canal.yaml` continua em Kokoro até lá.

## Notas para o e2 (Sonnet)
1. **Voz:** esperar a escolha do Rodrigo (ou, se o e2 tiver de rodar antes, usar Kokoro `ff_siwis` conforme o `canal.yaml` e avisar). Com a voz escolhida, medir o ppm e acertar o `PPM` do `roteiro.py`. Conferir no painel do Fish que as amostras foram cobradas no drama-3.
2. **Imagens pelo Codex** (`tools/img_codex.py`, um vídeo de cada vez, `codex_janela.py`) a partir do `cenas.json` (já com os prompts do portão). Depois: `tools/lore_check.py imagens cenas.json <pasta> --canal lotr-fr --video 75` em todas as imagens com ficha; refazer até 2×, depois reenquadrar. I032 é a candidata a refazer.
3. **Atmosfera por plano** (campo `atmosfera` do `storyboard.json`), em camadas de código no Remotion (ref. `pesquisa/relancamento-2026-12-04/teste-parallax/NOTAS.md` §4). Nada de parallax.
4. **Motion:** 4 mapas em pergaminho desenhados no código (1–2 Beleriand do Primeiro Âge com Thangorodrim e as águias de vigia; 3 rota Rhosgobel → Bree; 4 o recado se espalhando a partir da Grand'Peur). HUD « LA MISSION » e contador « LES APPELS » animados, nunca os dois na tela ao mesmo tempo. Cartões com efeito máquina de escrever, 6–8 s.
5. **Render no Runpod** (`tools/render_runpod.sh`), em partes se passar de 10 min por comando. Nada em `/tmp`.
6. Pacote: os 3 pares acima. Conferir no Lauzon as formas francesas dos cartões ("le Simple, le Fou"; "des nouvelles, pas des fardeaux") ou manter "(trad. libre)".
