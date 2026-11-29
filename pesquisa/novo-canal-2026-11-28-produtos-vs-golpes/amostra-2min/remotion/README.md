# PFS (Pulled From Shelves): biblioteca de componentes Remotion

Projeto Remotion próprio do canal-candidato **Pulled From Shelves** (en): brinquedos/produtos perigosos que foram vendidos e a lei que veio depois. Função visual modelada no ToyAutopsy (`../../visual/ANALISE-VISUAL.md` §1.1, §3, §5), com pele nossa: cores saturadas de brinquedo, adesivos com contorno e sombra dura, molduras sobre molduras, rótulos que pulam, tudo sempre se mexendo. Sem logos ou marcas reais. Criado em 28/11/2026, custo US$ 0.

## Como rodar
```bash
cd <este diretório>
npx remotion studio src/index.jsx            # Studio (composições Video, VideoA, VideoB, Demo)
tools/stills.sh                              # stills da Demo (stills/quadros.txt) → stills/<Componente>.jpg; bundle em $TMPDIR
tools/stills.sh VideoA lista.txt             # stills de outra composição; lista = linhas "nome quadro"
python3 tools/grade.py .                     # stills/GRADE.jpg (contact sheet)
node tools/sfx_hooks.mjs [src/timeline.json] [sfx.json]   # ganchos de SFX
python3 tools/gerar_demo.py .                # regenera src/demo.json + stills/quadros.txt
tools/.venv/bin/python tools/gerar_placeholders.py .      # mídia de teste (public/img, public/clips); python da fábrica
```
- `node_modules` é um **symlink** para `canais/dossie-es/videos/017-gulag/node_modules` (remotion 4.0.539, react 19.3.1; versões iguais no `package.json`). Para o Pod: `cp -a` ou `npm ci` com as mesmas versões.
- `tools/stills.sh` usa `tools/remotion_stills.cjs` da fábrica (um navegador só, `swangle`): ~0,4 s por still 1080p na VPS.
- Nunca grave em `/tmp` (tmpfs): bundle e PNGs brutos vão para `$TMPDIR` (`~/cache/tmp`).

## Composições
| id | fonte | uso |
|---|---|---|
| `Video` | `src/timeline.json` | o contrato do storyboard (hoje é uma cópia do timeline-A; o roteiro.py pode sobrescrever) |
| `VideoA` / `VideoB` | `src/timeline-A.json` / `timeline-B.json` (gerados pelo `../roteiro.py`; não editar à mão) | amostra A (clipe IA) × B (still com parallax) |
| `VideoB2` | `src/timeline-B2.json` (gerado por `../tools/b2.py` a partir do timeline-B) | B + 11 trechos de vídeo real em TV/polaroid com crédito "Source: dono, ano" (29/11/2026) |
| `Demo` | `src/demo.json` (gerado por `tools/gerar_demo.py`) | 1 plano de cada componente, para os stills de teste |

## Contrato do `timeline.json`
```json
{ "fps": 30, "durationInFrames": 3827,
  "planos": [ { "id": "p01", "tipo": "CartaoItem", "from_": 0, "dur": 60, "trans": "whip", "rotulos": [ … ], "…props do componente…": "" } ],
  "overlays": { "letreiro": { "texto": "80s TOYS · PULLED FROM SHELVES · ", "de": 0, "ate": 3827 },
                "selo": [ { "de": 560, "ate": 2802, "num": 1, "nome": "LAWN DARTS" } ] } }
```
- Mídia: stills em `public/img/<arq>`, vídeo em `public/clips/<arq>.mp4` (o caminho é escolhido pela extensão). **Arquivo que não existe vira placeholder desenhado** (listras + "PLACEHOLDER: <arq>"; checagem por `getStaticFiles()`), então o vídeo sempre renderiza.
- Corte seco é o padrão; `"trans": "whip"` = entra deslizando com borrão horizontal em 6 quadros.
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
| `KenBurns` | img, de [cx,cy,zoom], para [cx,cy,zoom], cred | `{"img":"C06.png","de":[0.5,0.5,1.04],"para":[0.56,0.48,1.16]}` |
| `DocGrifo` | img, grifo (string = caixa genérica no terço médio; ou [[x0,y0,x1,y1],…] normalizados; ou docs_pos), carimbo, aspecto?, cred | `{"img":"doc_fr_1970.png","grifo":"adult","carimbo":"ADULTS ONLY · 1970"}` |
| `Numero` | de, ate, rotulo, sub, prefixo?, sufixo?, cor?, fundo? | `{"de":0,"ate":6100,"rotulo":"ER VISITS","sub":"1978–1986 · CPSC ESTIMATE"}` |
| `Mapa2D` | estado ('CA'), pino (texto; cidade conhecida → posição: RIVERSIDE, LOS ANGELES, SAN FRANCISCO, SACRAMENTO, SAN DIEGO; senão centro do estado) ou {lon,lat,rotulo}, titulo? | `{"estado":"CA","pino":"RIVERSIDE · 1987"}` |
| `LinhaTempo` (alias `EntaoAgora`) | marcos [[ano, txt]] ou [{ano,txt,cor}] (2–5), titulo? | `{"marcos":[["1950s","SOLD"],["1970","ADULTS ONLY"],["1988","BANNED"]]}` |
| `CheckX` | itens [[conteúdo, bool]] (conteúdo = texto ou imagem .png/.jpg; true = ✓ verde, false = ✗ vermelho), titulo? | `{"itens":[["NOT IN TOY STORES",true],["KIDS READ IT",false]]}` |
| `Blueprint` | modo 'arco' \| 'estilhaco' (fase 'batida' \| 'estilhaco') \| 'teste'; cotas [..]; notas? fig? | `{"modo":"arco","cotas":["LOBBED HIGH","FALLS TIP-FIRST"]}` · `{"modo":"estilhaco","fase":"batida","cotas":["TOP","BOTTOM"]}` · `{"modo":"teste","cotas":["5 LB · 10 DROPS"]}` |
| `NextUp` | texto, fita? | `{"texto":"NEXT UP"}` |
| `Datilo` | linhas [..] (ou texto), fundo (hex ou img; img escurece 55%), destaque?, cabecalho?, cps? | `{"fundo":"C05.png","linhas":["APRIL 1987.","HER OWN YARD."]}` |
| `ObjetoAnimado` | fundo, objeto (PNG; se faltar desenha em SVG: O01/dardo, O02/clackers), anim 'cair-cravar' \| 'balancar' \| 'girar' \| 'pulsar', x?, y?, escala? | `{"fundo":"C01.png","objeto":"O01.png","anim":"cair-cravar"}` |
| `Cenario` | camadas [{img, prof 0–1}] (parallax), objeto {img\|svg, anim, x, y, escala, t, queda}, pan? | ver `Cenario.jsx` |
| `ClipeIA` | clip, rotulo_ia (padrão "AI RECREATION", fixo no canto sup. direito), cred, cheio? | `{"clip":"V01.mp4","rotulo_ia":"AI RECREATION"}` |
| `StillParallax` | img, de?, para?, frente? (PNG alfa), rotulo_ia (ex. "ILLUSTRATION"; omitido = sem rótulo) | `{"img":"V01.png","rotulo_ia":"ILLUSTRATION"}` |
| `TituloVideo` | texto, fita (bool), sobre?, fundo? | `{"texto":"THE MOST DANGEROUS 80s TOYS EVER SOLD","fita":true}` |
| `Grade` | total, marcados, icone ('crianca' \| 'pessoa'), legenda? | `{"total":4,"marcados":3,"icone":"crianca"}` |
| `Embalagem` | img (a caixa do produto, genérica), etiqueta? ("$9.99"), fundo? | `{"img":"C04.png"}` |

Tipo desconhecido renderiza uma cartela "TIPO DESCONHECIDO: X" (não quebra o render).

## Ganchos de SFX (`tools/sfx_hooks.mjs`)
Lê o timeline e grava `sfx.json`: `[{frame (absoluto), t (s), tipo: 'pop'|'whoosh'|'ding'|'stamp', plano, origem}]`, ordenado. Os quadros vêm de `src/pfs/tempos.mjs`, o mesmo módulo que os componentes usam (o som cai no quadro da animação). Regras: rótulo → pop; whip → whoosh; CartaoItem → whoosh (entra) + stamp (selo, q16); Polaroid → whoosh por foto; CheckX → ding (✓) / stamp (✗); DocGrifo → stamp (carimbo); Numero → ding (fim do contador); Mapa2D → pop (pino); LinhaTempo → pop por marco; Blueprint → arco: whoosh/stamp/pop, batida: stamp a cada batida, estilhaco: stamp/pop/stamp, teste: stamp por queda; NextUp → whoosh + pop; TituloVideo → stamp (+ whoosh da fita); Grade → pop por ícone; Embalagem → whoosh (+ pop); ObjetoAnimado cair-cravar → whoosh + stamp; SeloItem → whoosh em `de`. No timeline-A: 63 ganchos. O áudio (biblioteca CC0, mixagem) é da etapa 2.

## Identidade (`src/estilo.jsx`)
Fontes: Anton (números/cartão), Barlow Condensed (rótulos), IBM Plex Mono (máquina de escrever/créditos), Permanent Marker (manuscrito; licenças em `FONTES.md`). Paleta: carvão `#15121C` (+ `#2A2138` para gradiente), magenta `#FF3D8B`, ciano `#22D3EE`, amarelo `#FFD23F`, roxo `#7C4DFF`, vermelho selo `#E63946`, blueprint `#1E4FA3` com linhas `#CFE8FF`, papel `#F4EBDD`, e **verde `#2BC46B`** (acrescentado para o ✓). Texto escuro sobre amarelo/ciano/papel; branco com contorno carvão no resto. Assinatura: contorno carvão 5–8 px + sombra dura deslocada (adesivo), tudo levemente inclinado e balançando.

## O que veio de onde
- `KenBurns`, `DocGrifo`, `Numero`, `Mapa2D`, `LinhaTempo`, `Datilo`, `Cred`, carregamento de fontes por FontFace: adaptados de `canais/lugares-guerra-en/videos/006-chernobyl/src/` (`componentes.jsx`, `ch.jsx`, `estilo.jsx`), com a matemática simplificada (KenBurns por `object-fit: cover`, sem iw/ih; DocGrifo com caixa de grifo normalizada e zoom único; Mapa2D com contorno dos EUA à mão em lon/lat em vez do Natural Earth).
- Novos: CartaoItem, Polaroid, TVRetro, Letreiro, SeloItem, Rotulo, CheckX, Blueprint (3 modos), NextUp, Cenario/ObjetoAnimado, ClipeIA, StillParallax, TituloVideo, Grade, Embalagem, Whip, contrato.mjs, tempos.mjs.
- Mídia de teste: `tools/gerar_placeholders.py` (PIL + ffmpeg: quintal, sala retrô, cidade à noite, dardo genérico PNG, camadas de parallax, página de documento falsa, clipes `teste-tv.mp4`/`teste-clipe-ia.mp4`); filmes públicos de teste copiados de `../midia/filme/` (`filme_criancas-parquinho_1979.mp4`, `filme_teste-laboratorio-impacto_1974.mp4`). Nada disso é mídia final.

## Testes (28/11/2026)
`stills/` (fora do git): 1 still por componente no meio da animação + `-inicio` para os que entram/se traçam (41 quadros da Demo), 5 quadros do `VideoA` (60, 300, 1800, 2860, 3650) com placeholders, e `stills/GRADE.jpg`. Revisados um a um; correções da 2ª rodada: glifo ✦ ausente no Anton (losango em CSS), letreiro sem "pulo", "No." e anos do cartão, zoom do DocGrifo, títulos do CheckX, etiquetas do Blueprint fora do traço e do carimbo, moldura do ClipeIA abaixo do selo, etiquetas do estilhaço à esquerda (não colidem com rótulos do storyboard à direita).

## Limitações
- Mapa2D: só a Califórnia tem polígono; contorno dos EUA é esquemático (Grandes Lagos e costa simplificados), com aviso "SCHEMATIC MAP". Outro estado = acrescentar polígono em `ESTADOS`.
- DocGrifo com `grifo` em texto não acha a palavra na página: usa caixa genérica (0,47–0,50 e 0,515–0,545 da altura). Para grifo exato, mande `docs_pos` (caixas normalizadas) por documento.
- Rótulos do storyboard podem colidir com textos fixos de um componente (ex. etiquetas do Blueprint, títulos do CheckX/Mapa2D): o storyboard deve evitar o mesmo canto; não há anticolisão automática.
- O Letreiro estima a largura do texto (Anton ≈ 15 px/caractere) só para saber quantas repetições desenhar; rolagem é contínua.
- Clipes: `OffthreadVideo` sem áudio; `clip_dur` opcional para loop quando o clipe é mais curto que o plano.
- Whip só na entrada do plano (o plano anterior corta seco).
- Ícone "criança" e silhuetas são genéricos em SVG; objetos reais virão como PNG recortado do Codex (`objeto`).
