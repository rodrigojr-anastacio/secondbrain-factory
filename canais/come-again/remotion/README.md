# Come Again? (`come-again`): projeto Remotion base do canal

Projeto-base dos vídeos do canal **Come Again?** (@ComeAgainFiles, en), série **Pulled From Shelves**. Veio da amostra **B2** aprovada pelo Rodrigo em 29/11/2026 ("é esse o padrão que quero"): `pesquisa/novo-canal-2026-11-28-produtos-vs-golpes/amostra-2min/remotion/`. Regras visuais: `../biblia/visual.md` (prevalece sobre este README).

## Atualização de 08/12/2026 (gabarito do 003 em diante)
Pedido do Rodrigo (borrão, mídia pequena, repetição): `../biblia/visual.md` §Ajustes de 08/12/2026 e `../pesquisa/ajustes-2026-12-08/DIAGNOSTICO.md`.
- Base = componentes do **002** (CartaoItem sem "No. N", NextUp com imagem, CartaoVideo, Datilo em fundo claro, TVRetro) **+**: `StillParallax` sem a cópia desfocada, tela cheia por padrão, zoom ≤ 1,3×; `KenBurns` com zoom ≤ 1,3× e `foco`; `ObjetoAnimado` `girar` → `flutuar`; `Whip` sem blur; `Fundo` ignora `desfoque`; **`VideoCheio`** novo (vídeo real em tela cheia; `moldura: true` para terceiro).
- **O 003 copia daqui** (receita abaixo), não do 002.
- Pré-QA de mídia: `tools/checar_midia.py <pasta do vídeo>` (python da fábrica) reprova repetição, mídia pequena, pouca mídia e borrão; rode depois do `timeline.json` e antes do render.
- Composição `DemoAjustes` (`src/demo-ajustes.json`): 1 plano de cada mudança com a mídia do 002 (para testar: `ln -s ../../videos/002-vintage-candy/public/img public/img` e o mesmo para `clips`; apague os links depois). Quadros: `../pesquisa/ajustes-2026-12-08/quadros/depois-grade.jpg`, `flutuar-3quadros.jpg`, `videocheio-moldura.jpg`.

## Como um vídeo usa isto
Cada vídeo tem o próprio projeto em `canais/come-again/videos/NNN-slug/` (padrão da fábrica). Na etapa de montagem:
```bash
V=canais/come-again/videos/NNN-slug
cp -a canais/come-again/remotion/{package.json,package-lock.json,src,tools,FONTES.md,.gitignore} $V/
mkdir -p $V/public && cp -a canais/come-again/remotion/public/fonts $V/public/
ln -s /home/hermes/workspace/fabrica-youtube/canais/dossie-es/videos/017-gulag/node_modules $V/node_modules   # ou npm ci (mesmas versões)
```
- O `build.py`/`roteiro.py` do vídeo escreve `src/timeline.json` (contrato abaixo) e a mídia em `public/img`, `public/clips`, `public/audio`.
- **Componente novo ou correção** que sirva aos próximos vídeos: faça aqui (base) e copie para o vídeo; registre no `../SETUP.md`/bíblia. Nunca edite `src/timeline-B2.json` (gabarito).
- `gabarito-b2/` guarda as ferramentas da amostra (corte de trechos e medição de terceiros `b2.py`, mix com SFX sintetizados `mix.py` + `mix_b2.py` com **stamp 0.45**, voz por frase `voz_pfs.py`, âncora Whisper `ancorar.py`, QA de voz `qa_voz.py`, `roteiro.py` da amostra e `sfx-B2.json`). Os caminhos são os da pasta da amostra: copie e adapte para o vídeo, não rode daqui.
- Render: sempre `tools/render_runpod.sh` (skill `montagem-render`). Na VPS só stills (`tools/stills.sh`).

## Como rodar (testes)
```bash
npx remotion studio src/index.jsx            # Studio (Video, GabaritoB2, Demo)
tools/stills.sh                              # stills da Demo (stills/quadros.txt) → stills/<Componente>.jpg; bundle em $TMPDIR
tools/stills.sh GabaritoB2 lista.txt         # stills de outra composição; lista = linhas "nome quadro"
../../../tools/.venv/bin/python tools/grade.py .     # stills/GRADE.jpg (contact sheet; precisa de PIL)
node tools/sfx_hooks.mjs [src/timeline.json] [sfx.json]   # ganchos de SFX
python3 tools/gerar_demo.py .                # regenera src/demo.json + stills/quadros.txt
../../../tools/.venv/bin/python tools/gerar_placeholders.py .   # mídia de teste (public/img, public/clips)
```
- `node_modules` é **symlink** para `canais/dossie-es/videos/017-gulag/node_modules` (remotion 4.0.539, react 19.3.1). Se a limpeza apagar, `npm ci`.
- `public/fonts/*.ttf` fica fora do git (regra da raiz); origem e licenças em `FONTES.md`.
- Nunca grave em `/tmp` (tmpfs): bundle e PNGs brutos vão para `$TMPDIR` (`~/cache/tmp`).
- Teste de 29/11/2026 (setup do canal): 40 stills da Demo + 3 do GabaritoB2 renderizados na VPS em ~14 s, sem erro (mídia ausente = placeholder).

## Composições
| id | fonte | uso |
|---|---|---|
| `Video` | `src/timeline.json` | o contrato do vídeo (hoje é cópia do B2; o vídeo sobrescreve) |
| `GabaritoB2` | `src/timeline-B2.json` | a amostra aprovada (2 min, 11 trechos de vídeo real); **não editar** |
| `Demo` | `src/demo.json` | 1 plano de cada componente, para stills de teste |

**Sem clipe de IA no canal:** o tipo `ClipeIA` saiu do mapa de `src/Video.jsx` (vira cartela "TIPO DESCONHECIDO", o QA pega). `StillParallax` (still do Codex com Ken Burns limpo; sem a cópia desfocada desde 08/12/2026) continua.

## Crédito em tela e selo do item (padrão B2)
- **Crédito** (`Cred`, `src/pfs/base.jsx`): tarja escura `rgba(14,12,20,.88)`, **IBM Plex Mono 700, 25 px**, filete amarelo de 6 px à esquerda, canto inferior direito (28 px de baixo, 32 px da direita), do início ao fim do plano. Texto "Source: dono, ano"; o prefixo "Source: " entra sozinho se faltar. Aceita lista (Polaroid com 2 fotos). Todo plano com mídia de terceiros ou liberada **tem** `cred`.
- **Selo do item** (`SeloItem`, overlay `timeline.overlays.selo = [{de, ate, num, nome}]`): etiqueta amarela "No. N" + tarja carvão com o nome, canto superior esquerdo, logo abaixo do letreiro; do cartão do item até a ponte para o próximo.
- **Letreiro** (`overlays.letreiro`): faixa do topo com "CATEGORIA · PULLED FROM SHELVES · " (série, não o nome do canal).

## Contrato do `timeline.json`
```json
{ "fps": 30, "durationInFrames": 3827,
  "planos": [ { "id": "p01", "tipo": "CartaoItem", "from_": 0, "dur": 60, "trans": "whip", "rotulos": [ … ], "…props do componente…": "" } ],
  "overlays": { "letreiro": { "texto": "80s TOYS · PULLED FROM SHELVES · ", "de": 0, "ate": 3827 },
                "selo": [ { "de": 560, "ate": 2802, "num": 1, "nome": "LAWN DARTS" } ] } }
```
- Mídia: stills em `public/img/<arq>`, vídeo em `public/clips/<arq>.mp4` (o caminho é escolhido pela extensão). **Arquivo que não existe vira placeholder desenhado** (listras + "PLACEHOLDER: <arq>"; checagem por `getStaticFiles()`), então o vídeo sempre renderiza.
- Corte seco é o padrão; `"trans": "whip"` = entra deslizando em 6 quadros (sem borrão desde 08/12/2026).
- `"callback": true` num plano = reuso intencional de um asset (máx. 1 por vídeo; o `checar_midia.py` aceita só esse).
- `rotulos` (todo plano): `[{ t (quadro relativo ao plano), txt, x, y (0–1, centro), cor ('amarelo'|'magenta'|'ciano'|'vermelho'|'roxo'|'verde'|'papel' ou hex), rot (graus), tam?, ate? }]`.
- `src/pfs/contrato.mjs` normaliza as formas curtas do storyboard (listas, strings) para as props ricas; os dois formatos funcionam.
- Overlays: `Letreiro` (faixa no topo, 62 px; texto separado por `·`, alterna amarelo/branco) e `SeloItem` (etiqueta "No. N + NOME" no canto superior esquerdo, logo abaixo do letreiro). **Deixe livre o canto superior esquerdo (~380×150 px) e a faixa do topo** quando os overlays estiverem ativos.

## Componentes (`tipo` → props principais)
Props completas e exemplo no topo de cada `src/pfs/<Nome>.jsx`. `fundo` aceita imagem (`"C01.png"`, zoom lento) ou preset: `memphis` (padrão), `memphis-roxo`, `memphis-magenta`, `listras`, `blueprint`, `papel`, `carvao`, ou CSS (`"#15121C"`, `linear-gradient(...)`).

| tipo | props | exemplo curto |
|---|---|---|
| `CartaoItem` | num, nome, anos, selo, fundo, img? (produto na bolha), cor? | `{"num":1,"nome":"LAWN DARTS","anos":"1950s–1988","selo":"DON'T THROW UP","fundo":"C01.png"}` |
| `Polaroid` | img, legenda, rot, cred — ou fotos:[{img,legenda,rot,cred}] (1–2); fundo | `{"img":"C03.png","legenda":"BACKYARD FUN","rot":4}` |
| `TVRetro` | clip (ou img), cred, clip_dur? (loop), pb?, cor?, fundo, legenda? | `{"clip":"filme_cpsc_1.mp4","cred":"Source: CPSC, 1988"}` |
| `KenBurns` | img, de [cx,cy,zoom], para [cx,cy,zoom] (zoom ≤ 1,3, travado), foco? [x,y], cred | `{"img":"C06.png","de":[0.5,0.5,1.04],"para":[0.56,0.48,1.16]}` |
| `DocGrifo` | img, grifo (string = caixa genérica no terço médio; ou [[x0,y0,x1,y1],…] normalizados; ou docs_pos), carimbo, aspecto?, cred | `{"img":"doc_fr_1970.png","grifo":"adult","carimbo":"ADULTS ONLY · 1970"}` |
| `Numero` | de, ate, rotulo, sub, prefixo?, sufixo?, cor?, fundo? | `{"de":0,"ate":6100,"rotulo":"ER VISITS","sub":"1978–1986 · CPSC ESTIMATE"}` |
| `Mapa2D` | estado ('CA'), pino (texto; cidade conhecida → posição: RIVERSIDE, LOS ANGELES, SAN FRANCISCO, SACRAMENTO, SAN DIEGO; senão centro do estado) ou {lon,lat,rotulo}, titulo? | `{"estado":"CA","pino":"RIVERSIDE · 1987"}` |
| `LinhaTempo` (alias `EntaoAgora`) | marcos [[ano, txt]] ou [{ano,txt,cor}] (2–5), titulo? | `{"marcos":[["1950s","SOLD"],["1970","ADULTS ONLY"],["1988","BANNED"]]}` |
| `CheckX` | itens [[conteúdo, bool]] (conteúdo = texto ou imagem .png/.jpg; true = ✓ verde, false = ✗ vermelho), titulo? | `{"itens":[["NOT IN TOY STORES",true],["KIDS READ IT",false]]}` |
| `Blueprint` | modo 'arco' \| 'estilhaco' (fase 'batida' \| 'estilhaco') \| 'teste'; cotas [..]; notas? fig? | `{"modo":"arco","cotas":["LOBBED HIGH","FALLS TIP-FIRST"]}` · `{"modo":"estilhaco","fase":"batida","cotas":["TOP","BOTTOM"]}` · `{"modo":"teste","cotas":["5 LB · 10 DROPS"]}` |
| `NextUp` | texto, fita? | `{"texto":"NEXT UP"}` |
| `Datilo` | linhas [..] (ou texto), fundo (hex ou img; img escurece 55%), destaque?, cabecalho?, cps? | `{"fundo":"C05.png","linhas":["APRIL 1987.","HER OWN YARD."]}` |
| `ObjetoAnimado` | fundo, objeto (PNG; se faltar desenha em SVG: O01/dardo, O02/clackers), anim 'cair-cravar' \| 'balancar' \| 'flutuar' (= 'girar' desde 08/12) \| 'pulsar', x?, y?, escala? (≥ 1,2 com `fundo` em imagem = tela cheia) | `{"fundo":"C01.png","objeto":"O01.png","anim":"cair-cravar"}` |
| `Cenario` | camadas [{img, prof 0–1}] (parallax), objeto {img\|svg, anim, x, y, escala, t, queda}, pan? | ver `Cenario.jsx` |
| `ClipeIA` | **fora do canal** (sem clipe de IA) | — |
| `StillParallax` | img, de?, para? (zoom ≤ 1,3), frente? (PNG alfa, sem blur), rotulo_ia (ex. "ILLUSTRATION"), cheio (padrão true; false = moldura, exceção) | `{"img":"V01.png","rotulo_ia":"ILLUSTRATION"}` |
| `VideoCheio` | clip, inicio?, clip_dur?, foco? [x,y], de?/para? (zoom ≤ 1,15), cred, rotulo?, pb?, moldura? (true = terceiro/fair use, 86% da tela) | `{"clip":"rv_lab.mp4","inicio":60,"foco":[0.5,0.35],"cred":"Source: USDA, 1964 (public domain)"}` |
| `TituloVideo` | texto, fita (bool), sobre?, fundo? | `{"texto":"THE MOST DANGEROUS 80s TOYS EVER SOLD","fita":true}` |
| `Grade` | total, marcados, icone ('crianca' \| 'pessoa'), legenda? | `{"total":4,"marcados":3,"icone":"crianca"}` |
| `Embalagem` | img (a caixa do produto, genérica), etiqueta? ("$9.99"), fundo? | `{"img":"C04.png"}` |

Tipo desconhecido renderiza uma cartela "TIPO DESCONHECIDO: X" (não quebra o render).

## Ganchos de SFX (`tools/sfx_hooks.mjs`)
Lê o timeline e grava `sfx.json`: `[{frame (absoluto), t (s), tipo: 'pop'|'whoosh'|'ding'|'stamp', plano, origem}]`, ordenado. Os quadros vêm de `src/pfs/tempos.mjs`, o mesmo módulo que os componentes usam (o som cai no quadro da animação). Regras: rótulo → pop; whip → whoosh; CartaoItem → whoosh (entra) + stamp (selo, q16); Polaroid → whoosh por foto; CheckX → ding (✓) / stamp (✗); DocGrifo → stamp (carimbo); Numero → ding (fim do contador); Mapa2D → pop (pino); LinhaTempo → pop por marco; Blueprint → arco: whoosh/stamp/pop, batida: stamp a cada batida, estilhaco: stamp/pop/stamp, teste: stamp por queda; NextUp → whoosh + pop; TituloVideo → stamp (+ whoosh da fita); Grade → pop por ícone; Embalagem → whoosh (+ pop); ObjetoAnimado cair-cravar → whoosh + stamp; SeloItem → whoosh em `de`. No timeline-A: 63 ganchos. O áudio (biblioteca CC0, mixagem) é da etapa 2.

## Identidade (`src/estilo.jsx`)
Fontes: Anton (números/cartão), Barlow Condensed (rótulos), IBM Plex Mono (máquina de escrever/créditos), Permanent Marker (manuscrito; licenças em `FONTES.md`). Paleta: carvão `#15121C` (+ `#2A2138` para gradiente), magenta `#FF3D8B`, ciano `#22D3EE`, amarelo `#FFD23F`, roxo `#7C4DFF`, vermelho selo `#E63946`, blueprint `#1E4FA3` com linhas `#CFE8FF`, papel `#F4EBDD`, e **verde `#2BC46B`** (acrescentado para o ✓). Texto escuro sobre amarelo/ciano/papel; branco com contorno carvão no resto. Assinatura: contorno carvão 5–8 px + sombra dura deslocada (adesivo), tudo levemente inclinado e balançando.

## Limitações
- Mapa2D: só a Califórnia tem polígono; contorno dos EUA é esquemático (Grandes Lagos e costa simplificados), com aviso "SCHEMATIC MAP". Outro estado = acrescentar polígono em `ESTADOS`.
- DocGrifo com `grifo` em texto não acha a palavra na página: usa caixa genérica (0,47–0,50 e 0,515–0,545 da altura). Para grifo exato, mande `docs_pos` (caixas normalizadas) por documento.
- Rótulos do storyboard podem colidir com textos fixos de um componente (ex. etiquetas do Blueprint, títulos do CheckX/Mapa2D): o storyboard deve evitar o mesmo canto; não há anticolisão automática.
- O Letreiro estima a largura do texto (Anton ≈ 15 px/caractere) só para saber quantas repetições desenhar; rolagem é contínua.
- Clipes: `OffthreadVideo` sem áudio; `clip_dur` opcional para loop quando o clipe é mais curto que o plano.
- Whip só na entrada do plano (o plano anterior corta seco).
- Ícone "criança" e silhuetas são genéricos em SVG; objetos reais virão como PNG recortado do Codex (`objeto`).
