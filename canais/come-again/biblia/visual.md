# Visual: Come Again? · Pulled From Shelves

**Gabarito = amostra B2** (29/11/2026, o Rodrigo: "é esse o padrão que quero"): `pesquisa/novo-canal-2026-11-28-produtos-vs-golpes/amostra-2min/` → `STORYBOARD.md` (48 planos em 2:06), `remotion/src/timeline-B2.json` (copiado em `../remotion/src/timeline-B2.json`, composição `GabaritoB2`), `QA.md` §B2, `entrega/contact-sheet-B2.jpg`. Análise dos modelos: `pesquisa/novo-canal-2026-11-28-produtos-vs-golpes/visual/ANALISE-VISUAL.md`.

## Matéria-prima (3 fontes, nesta proporção na B2)
1. **Componentes Remotion do canal** (`../remotion/`, ~60–75% do tempo): cartão do item, polaroid, TV retrô, rótulos que pulam, blueprint, contador, mapa 2D, linha do tempo, check/X, datilografia, documento com grifo, grade de ícones, embalagem, título, NEXT UP. Tabela completa de `tipo` → props em `../remotion/README.md`.
2. **Stills do Codex** (US$ 0, `tools/img_codex.py come-again …`), dois estilos:
   - **cartoon chapado** (`canal.yaml` `visual.estilo_prompt`): cenários (quintal anos 80, parquinho, loja) e **objetos genéricos** para animar (`O01` dardo, `O02` clackers: PNG/recorte para `ObjetoAnimado`/`Cenario`);
   - **foto vintage** (`visual-foto.yaml`, `--visual`): stills que viram `StillParallax` com rótulo `ILLUSTRATION` (é o que substitui o clipe de IA).
   - Sem marca, sem letras, sem rosto de criança (B2: C03 e C04 refeitos para tirar rostos). Imagem gerada nunca finge ser foto de arquivo: crédito/rótulo "Illustration".
3. **Vídeo real a cada ~10–15 s** (B2: 11 trechos em 126 s, média 11,5 s), sempre em moldura (`TVRetro` ou `Polaroid`) e com crédito em tela. Regras de licença, % e crédito em [`fair-use.md`](fair-use.md). Documentos reais (Federal Register, Congressional Record) entram como `DocGrifo` com carimbo da data.

**Sem clipe de IA** (image-to-video): proibido no canal (decisão de 29/11/2026). O tipo `ClipeIA` não existe no Remotion do canal.

## Ritmo
- **22–25 trocas/min** do começo ao fim; hook a 30–40/min (cada extremo do hook ganha 1 plano próprio; cartela-título por volta do 5º–8º s). B2: 48 planos em 2:06 = 22,8/min, "algo novo" a cada 1,9 s.
- **Nenhum plano > 4 s** (B2: maior 3,97 s); nada congelado ≥ 3 s. Rótulos que pulam contam como "algo novo".
- Corte seco é o padrão; `whip` só em virada de bloco.

## Estrutura visual de cada item (B2)
- **Cartão do item** (`CartaoItem`: "No. N", nome, anos, selo-piada) abre o item; a partir dele o **selo do item** (`overlays.selo`: etiqueta "No. N" + nome, canto superior esquerdo) fica até a ponte.
- Objeto/mecanismo: `ObjetoAnimado`/`Blueprint` (arco, estilhaço, teste) + 1 vídeo real em TV.
- Caso: `Mapa2D` (pino com cidade · ano), `Datilo` ("APRIL 1987." em máquina de escrever), `Numero` (contador com fonte), `Grade` (8 em 10).
- **O que mudou:** `DocGrifo` (documento real com grifo e carimbo "BANNED · DEC 19, 1988") + `LinhaTempo` (sold → incident → law) + `CheckX`.
- Ponte: `KenBurns`/`StillParallax` com rótulo irônico ("SHATTERPROOF!").
- Fecho: `NextUp` (ou cartão do vídeo anterior).
- **Letreiro** (faixa do topo): "[CATEGORIA] · PULLED FROM SHELVES · " a partir do fim do hook. Deixe livre a faixa do topo e o canto superior esquerdo (~380×150 px).

## Crédito em tela (padrão B2, obrigatório)
`Cred` (`../remotion/src/pfs/base.jsx`): tarja escura, **IBM Plex Mono 700, 25 px**, filete amarelo, canto inferior direito, **do 1º ao último quadro** de todo plano com mídia real. Texto **"Source: dono, ano"** (ex.: "Source: U.S. CPSC, 1974 (CC BY)", "Source: WFAA-TV, 1970 · SMU Jones Film"). Ilustração: "Illustration" ou rótulo `ILLUSTRATION`.

## Identidade
- Paleta "brinquedo saturado" sobre carvão: carvão `#15121C`/`#2A2138`, magenta `#FF3D8B`, ciano `#22D3EE`, amarelo `#FFD23F`, roxo `#7C4DFF`, vermelho selo `#E63946`, blueprint `#1E4FA3`, papel `#F4EBDD`, verde `#2BC46B` (✓). Texto escuro sobre amarelo/ciano/papel; branco com contorno carvão no resto.
- Fontes: Anton (números, cartão), Barlow Condensed (rótulos), IBM Plex Mono (datilografia, créditos), Permanent Marker (legenda da polaroid). Licenças: `../remotion/FONTES.md`.
- Assinatura: contorno carvão 5–8 px + sombra dura deslocada (adesivo), tudo levemente inclinado e balançando; fundo Memphis anos 80 desenhado em código quando não há cenário.

## Som
SFX nos ganchos do timeline (`node tools/sfx_hooks.mjs`: pop, whoosh, ding, stamp), sintetizados em numpy (sem licença externa), mix com **stamp 0.45** (os carimbos estavam altos na 1ª amostra, Rodrigo 29/11/2026), pop 0.55, whoosh 0.45, ding 0.5; trilha leve sintetizada com ducking; **−15 LUFS**. Modelo: `../remotion/gabarito-b2/tools/mix.py`. Nada de música de terceiros.

## QA visual (além da skill `qa`)
- Nenhum `TIPO DESCONHECIDO` nem `PLACEHOLDER:` no render (busca nos stills/contact sheet).
- Crédito presente no 1º e no último quadro de cada trecho real; % de terceiros medido (`fair-use.md`).
- Nenhum rosto de criança vítima, ferimento, astro ou logo como assinatura.
