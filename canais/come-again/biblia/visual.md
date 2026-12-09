# Visual: Come Again? · Pulled From Shelves

## Ajustes de 08/12/2026 (PREVALECEM sobre o resto deste arquivo e sobre a B2)
Pedido do Rodrigo assistindo ao 001 e ao 002: *"numa tentativa de colocar animação nas imagens, fica com um borrão, não fica legal"*; *"as imagens e os vídeos que passam ficam num tamanho muito pequeno"*; *"estamos usando pouco ainda imagens e vídeos, e por vezes repetindo as mesmas imagens e os mesmos vídeos; fica maçante"*. Diagnóstico com medidas e quadros: `../pesquisa/ajustes-2026-12-08/DIAGNOSTICO.md`.

**1. Sem borrão (movimento limpo).** Saem: a cópia desfocada e ampliada do `StillParallax` (era o borrão: 4–5% do tempo do 001/002), o `girar` de 180°/s do `ObjetoAnimado` (rastro; 9% do 002), o blur de 90 px do `whip`, `Fundo` com `desfoque`. Entram:
- **Ken Burns limpo** (`KenBurns` / `StillParallax` em tela cheia): zoom da câmera **≤ 1,3×** (travado no componente; o usual é 1,0 → 1,12), deriva lenta; still nunca ampliado **> 1,65× o nativo** (1536 px do Codex em 1920 = 1,25× + zoom ≤ 1,3×).
- **Parallax só se não deformar:** camada `frente` própria (PNG com alfa, recortada), sem desfoque, andando no máx. 1,15× o fundo. Sem camada própria = Ken Burns simples.
- `ObjetoAnimado`: `flutuar`/`pulsar`/`balancar`/`cair-cravar` (o `girar` virou `flutuar`). Whip = só deslize, e só em virada de bloco.
- Vídeo real com **≥ 640 px de largura** (preferir ≥ 1280); o 002 tinha recortes de 400×300 ampliados 2,4×.

**2. Mídia grande: ≥ 85% da tela na maioria dos planos.**
- **≥ 80% dos planos com mídia em tela cheia** (área ≥ 85%): `KenBurns`, `StillParallax` (cheio é o padrão), **`VideoCheio`** (componente novo: vídeo real em tela cheia, 4:3 recortado para 16:9 com `foco`), cenário em tela cheia no `ObjetoAnimado` (`fundo` = imagem, objeto com `escala` ≥ 1,2).
- **Vídeo real liberado** (domínio público, CC, CPSC) = `VideoCheio` sem moldura. **Terceiro (fair use)** = `VideoCheio` com `"moldura": true` (moldura fina de papel, 1780×1001 = 86% da tela; mantém a regra de moldura do `fair-use.md`).
- **Moldura/cartão como exceção pontual:** `TVRetro`, `Polaroid`, `StillParallax` com `"cheio": false`, `CartaoItem` com foto pequena: **no máx. 1 por item** (ex.: a TV para um comercial de TV de época). Antes eram a regra (TV = 27% da tela, recorte = 27%, polaroid = 33%; média 47–54% da tela quando havia mídia).
- **Grafismo sobre foto:** `Numero`, `Datilo`, `CheckX`, `LinhaTempo`, `Grade` vão com `fundo` = foto/still do item (escurecido 0,5) e não sobre Memphis vazio. **Mídia na tela em ≥ 75% do tempo** (001: 65%; 002: 74%).

**3. Nada repetido e muito mais mídia.**
- **Nenhuma imagem ou clipe repetido no vídeo** (inclui fundo de imagem, foto do `CartaoItem`, objeto recortado). Exceção: **1 callback intencional**, marcado no storyboard e no plano com `"callback": true`. Vídeo real: o mesmo arquivo só pode voltar em **trecho não sobreposto** (`inicio` diferente; outro momento do filme = outro plano). O 001/002 repetiam asset em 36–40% do tempo (S60 do 002 em 11 planos; 30 recortes de vídeo para 62 planos).
- **Assets distintos por minuto: piso 12, meta 18–23.** Medido em 08/12/2026: ToyAutopsy 23,3/min (3,4% do tempo com reaparição), Steve Talks Food 10,2/min (o que repete é o rosto dele na câmera), nosso 001 6,2 e 002 6,8. Para 15 min isso é ~250–350 assets: recortes distintos de vídeo liberado (um filme rende vários trechos), páginas de documento, fotos de arquivo e ~80–120 stills do Codex. O storyboard lista os assets **antes** de pedir as imagens (sem "reusar S40 no item 3").
- O ritmo de 22–25 trocas/min continua; o que muda é que cada troca traz **asset novo**.

**4. Checagem automática no pré-QA (reprova antes do render):** `../remotion/tools/checar_midia.py <pasta do vídeo>` (python da fábrica). Reprova repetição (arquivo, md5 ou imagem quase igual), < 80% dos planos de mídia em tela cheia, mídia < 75% do tempo, < 12 assets distintos/min, zoom > 1,3, still > 1,65× o nativo, vídeo < 640 px em tela cheia, desfoque. Grava `preqa/checar_midia.json`; o resultado entra no `QA.md`. O 001 e o 002 reprovam (49%/38% em tela cheia, 6,3/6,8 assets/min, 170/199 repetições).

**5. Gabarito do 003 em diante:** o projeto-base `../remotion/` (atualizado em 08/12/2026: componentes do 002 + estas mudanças + `VideoCheio`; composição `DemoAjustes` com um plano de cada mudança, quadros em `../pesquisa/ajustes-2026-12-08/quadros/depois-grade.jpg`). **O 003 copia de `../remotion/`, não do 002.**

---

**Gabarito de 29/11 = amostra B2** (ritmo, identidade, crédito; tamanho, movimento e repetição seguem os ajustes de 08/12 acima) (29/11/2026, o Rodrigo: "é esse o padrão que quero"): `pesquisa/novo-canal-2026-11-28-produtos-vs-golpes/amostra-2min/` → `STORYBOARD.md` (48 planos em 2:06), `remotion/src/timeline-B2.json` (copiado em `../remotion/src/timeline-B2.json`, composição `GabaritoB2`), `QA.md` §B2, `entrega/contact-sheet-B2.jpg`. Análise dos modelos: `pesquisa/novo-canal-2026-11-28-produtos-vs-golpes/visual/ANALISE-VISUAL.md`.

## Matéria-prima (3 fontes, nesta proporção na B2)
1. **Componentes Remotion do canal** (`../remotion/`; desde 08/12 os de grafismo vão **sobre foto**, e a mídia fica na tela ≥ 75% do tempo): cartão do item, polaroid, TV retrô, rótulos que pulam, blueprint, contador, mapa 2D, linha do tempo, check/X, datilografia, documento com grifo, grade de ícones, embalagem, título, NEXT UP. Tabela completa de `tipo` → props em `../remotion/README.md`.
2. **Stills do Codex** (US$ 0, `tools/img_codex.py come-again …`), dois estilos:
   - **cartoon chapado** (`canal.yaml` `visual.estilo_prompt`): cenários (quintal anos 80, parquinho, loja) e **objetos genéricos** para animar (`O01` dardo, `O02` clackers: PNG/recorte para `ObjetoAnimado`/`Cenario`);
   - **foto vintage** (`visual-foto.yaml`, `--visual`): stills que viram `StillParallax` com rótulo `ILLUSTRATION` (é o que substitui o clipe de IA).
   - Sem marca, sem letras, sem rosto de criança (B2: C03 e C04 refeitos para tirar rostos). Imagem gerada nunca finge ser foto de arquivo: crédito/rótulo "Illustration".
3. **Vídeo real a cada ~10–15 s ou mais** (B2: 11 trechos em 126 s, média 11,5 s), **em tela cheia** (`VideoCheio`; terceiro com `moldura: true`, desde 08/12/2026; `TVRetro`/`Polaroid` só como exceção) e com crédito em tela. Regras de licença, % e crédito em [`fair-use.md`](fair-use.md). Documentos reais (Federal Register, Congressional Record) entram como `DocGrifo` com carimbo da data.

**Sem clipe de IA** (image-to-video): proibido no canal (decisão de 29/11/2026). O tipo `ClipeIA` não existe no Remotion do canal.

## Ritmo
- **22–25 trocas/min** do começo ao fim; hook a 30–40/min (cada extremo do hook ganha 1 plano próprio; cartela-título por volta do 5º–8º s). B2: 48 planos em 2:06 = 22,8/min, "algo novo" a cada 1,9 s.
- **Nenhum plano > 4 s** (B2: maior 3,97 s); nada congelado ≥ 3 s. Rótulos que pulam contam como "algo novo".
- Corte seco é o padrão; `whip` só em virada de bloco.

## Estrutura visual de cada item (B2)
- **Cartão do item** (`CartaoItem`: "No. N", nome, anos, selo-piada) abre o item; a partir dele o **selo do item** (`overlays.selo`: etiqueta "No. N" + nome, canto superior esquerdo) fica até a ponte.
- Objeto/mecanismo: `ObjetoAnimado` (cenário em tela cheia, objeto grande)/`Blueprint` (arco, estilhaço, teste) + vídeo real em `VideoCheio`.
- Caso: `Mapa2D` (pino com cidade · ano), `Datilo` ("APRIL 1987." em máquina de escrever), `Numero` (contador com fonte), `Grade` (8 em 10).
- **O que mudou:** `DocGrifo` (documento real com grifo e carimbo "BANNED · DEC 19, 1988") + `LinhaTempo` (sold → incident → law) + `CheckX`.
- Ponte: `KenBurns`/`StillParallax` (tela cheia, sem blur) com rótulo irônico ("SHATTERPROOF!").
- Fecho: `NextUp` (ou cartão do vídeo anterior).
- **Letreiro** (faixa do topo): "[CATEGORIA] · PULLED FROM SHELVES · " a partir do fim do hook. Deixe livre a faixa do topo e o canto superior esquerdo (~380×150 px).

## Crédito em tela (padrão B2, obrigatório)
`Cred` (`../remotion/src/pfs/base.jsx`): tarja escura, **IBM Plex Mono 700, 25 px**, filete amarelo, canto inferior direito, **do 1º ao último quadro** de todo plano com mídia real. Texto **"Source: dono, ano"** (ex.: "Source: U.S. CPSC, 1974 (CC BY)", "Source: WFAA-TV, 1970 · SMU Jones Film"). Ilustração: "Illustration" ou rótulo `ILLUSTRATION`.

## Identidade
- Paleta "brinquedo saturado" sobre carvão: carvão `#15121C`/`#2A2138`, magenta `#FF3D8B`, ciano `#22D3EE`, amarelo `#FFD23F`, roxo `#7C4DFF`, vermelho selo `#E63946`, blueprint `#1E4FA3`, papel `#F4EBDD`, verde `#2BC46B` (✓). Texto escuro sobre amarelo/ciano/papel; branco com contorno carvão no resto.
- Fontes: Anton (números, cartão), Barlow Condensed (rótulos), IBM Plex Mono (datilografia, créditos), Permanent Marker (legenda da polaroid). Licenças: `../remotion/FONTES.md`.
- Assinatura: contorno carvão 5–8 px + sombra dura deslocada (adesivo), tudo levemente inclinado e balançando; fundo Memphis anos 80 desenhado em código quando não há cenário.

## Som
**Texto na tela entra SEM SFX** (Rodrigo 09/12/2026: o "apito" pop/ding a cada rótulo/número/marco era chato). `node tools/sfx_hooks.mjs` gera só **whoosh** (troca de capítulo, 1 por capítulo, 0.45) e **stamp** (carimbo real: selo do cartão, carimbo de documento, X do CheckX, **0.45** desde 29/11/2026). Proibido pop, ding, bip, tique de datilografia. Sintetizados em numpy (sem licença externa); trilha leve com ducking; **−15 LUFS**. Modelo: `../remotion/gabarito-b2/tools/mix.py` (GAIN pop/ding = 0). Nada de música de terceiros. Auditoria do 003: `AUDIO-sfx-2026-12-09.md`.

## QA visual (além da skill `qa`)
- Nenhum `TIPO DESCONHECIDO` nem `PLACEHOLDER:` no render (busca nos stills/contact sheet).
- Crédito presente no 1º e no último quadro de cada trecho real; % de terceiros medido (`fair-use.md`).
- Nenhum rosto de criança vítima, ferimento, astro ou logo como assinatura.

## Lição técnica do 003 (09/12/2026, medida no render do 003-christmas-toys)
- **Bug do `clip_dur` (corrigido em `remotion/src/pfs/base.jsx` e no 003):** o `Midia` passava `clip_dur` do storyboard (em **segundos**, ex.: 2,95) ao `<Loop durationInFrames>` (quadros): o `Loop` repetia os 2–3 primeiros quadros e **todo vídeo real ficava congelado no 1º quadro** (prova: stills dos quadros 6395/6420/6450 idênticos; um clipe cujo 1º quadro é preto saiu preto). Explica o "sempre do quadro 0" do diagnóstico de 08/12 e vale para o 001 e o 002 (renderizados antes). Agora `clipDur < 20` = segundos. **Antes de aprovar qualquer render, compare 3 quadros seguidos de um `VideoCheio`: têm de mudar.**
- Quadro 1 de um clipe pode ser preto/escuro: ver o 1º segundo de cada recorte (já era lição do 002).
- Render em partes com `LIMIAR_MP4=0.92`: com vídeo real em movimento o quadro da VPS e o da GPU diferem por ±1 quadro do clipe (SSIM 0,946 num quadro idêntico a olho), então o 0,95 padrão reprova à toa. Referências de stills (`REFS`) são por vídeo (`c3-refs`) e precisam ser apagadas quando o plano muda.
- Documentos de Federal Register antigos: a data do roteiro pode estar errada (44 FR 34892 é de **15/06/1979**, não 13/06); confira a página no PDF do govinfo.
