# Visual (imagens, edição, ritmo, texto na tela): lotr-fr

Regra de canal: **prevalece** sobre `conhecimento/anti-padroes.md`.

## v2 (04/12/2026, aprovada pelo Rodrigo junto com a produção do 002-radagast)
- **Imagens pelo Codex** (`tools/img_codex.py`, `visual.gerador: codex` no `canal.yaml`), sempre com o **portão de lore** (abaixo) antes e depois da geração.
- **Tipos de plano** (o storyboard marca um por plano): `pintura` (Ken Burns lento, ~70%), `citacao` (cartão de citação em francês com obra/capítulo, efeito máquina de escrever, 6–8 s, música baixa, ~15%), `mapa` (**≤ 8 por vídeo**, sempre com **motion**: rota se desenhando, câmera viajando, marcador acendendo), `numero` (contador ou placar animado, ex.: HUD "LA MISSION"; um HUD por vez), `capitulo` (título de capítulo sobreposto).
- **Atmosfera animada por cena, em camadas de código** (determinística, no Remotion, sobre a pintura): folhas caindo, névoa (rasteira, de vale, esverdeada), nuvens correndo, vapor/fumaça, pássaros cruzando, brilho/raio de luz, poeira na luz, halo da lua, chuva fina, brasas. O storyboard indica a camada de cada plano (ou "nenhuma"); referência de execução: `../pesquisa/relancamento-2026-12-04/teste-parallax/NOTAS.md` §4 e `remotion/src/Trecho.jsx` (**só a atmosfera; sem parallax**).
- **Sem parallax 2.5D e sem vídeo de IA** (decisão de 04/12/2026).
- **Ritmo:** hook com **10+ trocas/min** (9–10 planos em 20 s); corpo com **5–7 trocas/min**; ~85 planos num vídeo de 12 min.
- **Rostos:** figuras pequenas, de costas ou de perfil encapuzado; nada de close de rosto (lição das amostras Radagast: o close tende a parecer ator).

## Imagens (v1)
- **Pinturas a óleo românticas** (estilo Thomas Cole, Bierstadt, Claude Lorrain), com Ken Burns e luz dramática. O Rodrigo gosta desse padrão. [estilo.md antigo; AJUSTES_V2.md 001]
- **Fidelidade acima de tudo:** a cena que nomeia uma cidade mostra **aquela** cidade como Tolkien descreve (Minas Tirith: cidade branca de sete níveis encostada no Mindolluin, com o esporão de pedra; Gondolin: cidade branca num vale cercado de montanhas; Khazad-dûm: salões subterrâneos com colunas; Osgiliath: cidade sobre o Anduin, com pontes; Nargothrond: fortaleza escavada na rocha junto a um rio; Menegroth: cavernas-palácio na floresta). [AJUSTES_V2.md 001]
- Fontes, em ordem: (1) ilustrações da Terra-média em estilo pictórico, com o artista creditado no canto e na descrição (autorizado pelo Rodrigo); (2) imagem gerada em pintura a óleo romântica do século XIX, creditada como "illustration générée". Pinturas genéricas de domínio público só em cenas de clima ou transição (mar, tempestade, ruínas sem identidade).
- Erros já cometidos (2026-11-01): Minas Tirith ilustrada com o **Mont-Saint-Michel** (Haseltine), "inaceitável, ainda mais para o público francês"; na v2, cidades "geradas localmente" por código ficaram esquemáticas e amadoras. [AJUSTES_V2.md; out/QA.md 001]

## Portão de lore (obrigatório desde 04/12/2026, Rodrigo: "os fãs de LOTR são muito criteriosos")
O canal segue o **livro** (Hobbit, SdA, Silmarillion, Contos Inacabados, Cartas), **não os filmes**: elemento só de filme (trenó de coelhos do Radagast, Orthanc/Barad-dûr do Jackson, Círdan sem barba, Saruman do filme) é erro; o que o livro não descreve é "livre, sem contradizer". Quatro passos, nesta ordem:
1. **Fichas** em [`canon/`](canon/INDICE.md): 1 por lugar/personagem/objeto/criatura, com citação + capítulo, Obrigatório, Proibido, Livre, certeza e fonte (formato `canon/_MODELO.md`; nunca citação inventada).
2. **Eval dos prompts** (storyboard, antes de gerar): `tools/.venv/bin/python tools/lore_check.py prompts <cenas.json> --canal lotr-fr --video <id> --gravar-corrigido <cenas.lore.json>` → `LORE-PROMPTS.md`. Juiz = Claude Opus pela API (chave qa, grupo de teto qa), separado de quem escreveu. Entidade central sem ficha = **BLOQUEIO**: crie a ficha (WebSearch/WebFetch, fonte séria) e rode de novo. Use o cenas corrigido; repita até tudo "passa" (ou nota ≥ 8 com ajuste fino aplicado).
3. **Geração** com o cenas aprovado (skill `imagens`).
4. **Eval das imagens** (e2, antes da montagem): `tools/lore_check.py imagens <cenas.json> <pasta_imagens> --canal lotr-fr --video <id>` → `LORE-IMAGENS.md` (histórico no `.json`). **Refaz até 2×** com o `ajuste_prompt` (use `--so <ids>` só nas refeitas); na 3ª reprovação, **reenquadra** (plano aberto/silhueta que esconde o detalhe) ou `BLOQUEIO.md`.
- Quem chama: o **e1** (storyboard) roda o passo 2 e cria as fichas que faltarem; o **e2** roda o passo 4 depois das imagens. O QA do vídeo confere que os dois relatórios existem e estão verdes.
- Prompt bom = descreve o traço visível (o gerador não conhece o livro: "Orthanc" sozinho vira torre qualquer); diga também o que **não** é ("no flat square roof", "no white towers").
- Custo de referência (amostras Radagast, 04/12/2026): ~US$ 0,08 por cena no eval de prompt e ~US$ 0,06 por imagem; num vídeo de ~85 imagens, rode o eval de prompt por lotes de cenas que nomeiam entidades (cenas genéricas de clima podem pular) e o de imagem em todas as que têm ficha.
- Validação: `../pesquisa/relancamento-2026-12-04/amostras-radagast/v2/` (LEIA.md + comparativo.jpg).
- **Próximo passo (não implementado):** checar o **texto do roteiro** (SCRIPT.md / blocos.json) contra as mesmas fichas (fato, nome FR, cronologia) antes da voz.

## Motion (preferência do Rodrigo, 04/12/2026)
- **Motion em mapas** (rota se desenhando, câmera viajando no mapa) **e em números** (contadores, placar animado), **quando fizer sentido** ("gosto de motion nos mapas e números, quando fizer sentido").
- **Parallax 2.5D em teste, aprovação pendente:** amostra em `../pesquisa/relancamento-2026-12-04/teste-parallax/` (NOTAS.md: método, custo US$ 0, onde usar e onde não). Até ele aprovar, segue Ken Burns.
- **Vídeo de IA fora** por enquanto.

## Edição e texto na tela
- Mapa esquemático em pergaminho, com rotas e marcadores (componente do 001).
- Tipografia serifada (Cinzel/Cormorant); **legenda embaixo** e, na tela, no máximo palavras-chave (nome da cidade, Era, número estimado). Nunca a mesma frase em título grande e legenda ao mesmo tempo.
- **Um placar/HUD por vez** ("La Couronne") quando o roteiro tem fio condutor; nas cenas de mapa do 001 apareceram dois quadros empilhados ("LA COURONNE · Gondolin" + "Gondolin / Estimation") e foi corrigido. [AJUSTES_V2.md 001]
- Sem ícones vetoriais chapados (barquinhos, silhuetas, livro desenhado); troca de visual a cada ~4–8 s; crédito pequeno no canto ("Art by X") e lista completa na descrição. [BRIEF.md 001]
- Proibido frames de filme ou série (Content ID).

## Não faça
- Bonequinhos/cartoon (`historia-ptbr`) ou graphic novel em tinta (`dossie-es`) sem decisão do Rodrigo.

## Cartões de citação em letra medieval (escolha do job, 04/12/2026; Rodrigo delegou)
- Teste em still 1920×1080 e reduzido a 480 px (`videos/002-radagast/testes-fonte/`): IM Fell English, Uncial Antiqua, MedievalSharp, Almendra, IM Fell French Canon (todas OFL, Google Fonts).
- **Escolha: MedievalSharp** no texto da citação (70–104 px, legível a 480 px), **IM Fell English itálico** na linha da obra/capítulo, ornamentos « » e moldura dourada. Motivo: Uncial Antiqua é a mais "manuscrito" mas confunde `t` com `c` ("resca", "bêces"), o que é ilegível em francês; IM Fell e Almendra leem bem, mas MedievalSharp é a que parece letra medieval sem sacrificar leitura. Fundo = pergaminho escuro; máquina de escrever até ~68% do cartão (mín. 36 quadros), obra aparece depois. Legenda some durante o cartão.
- Código: `videos/002-radagast/src/Telas.jsx` (`Citacao`), fontes em `src/tema.jsx`.

## Aprendizados de execução do 002 (04/12/2026)
- Atmosfera em camadas de código (`Atmos.jsx`) e mapas com motion (rota se desenhando, marcadores que acendem, linhas de notícia, pontos que se espalham) deram certo e renderizam em ~9 min por 7 mil quadros no Runpod. Molde reaproveitável em `videos/002-radagast/src/`.
- Codex recusa prompts com "dormindo/motionless" e algumas descrições de torre/águia: repetir ou suavizar a palavra resolve; 3 falhas seguidas param o lote (rode de novo). Thumb A precisou de 3 gerações para o broto verde aparecer (pedir "bright emerald-green leaves on the staff tip" e enquadrar o topo inteiro).
- HUD "LA MISSION": só as linhas que a narração cobre (3 linhas: Saroumane, Mages Bleus, Radagast); linha vazia lê como dado faltando.

## Aprendizados do 003-gandalf (13/12/2026)
- O juiz de lore em Haiku é mais exigente que o de prompts: reprovou 23/114 imagens de primeira (arquitetura mediterrânea em Mithlond/Valinor com colunatas e ciprestes, navios de proa de dragão, Tulkas cortado, Orthanc sem os 4 chifres, Isengard sem muralha negra). Funcionou: reescrever o prompt com a negação explícita do erro ("NO colonnades, NO arches, NO cypress trees", "NO dragon heads") e refazer; 2 rodadas bastaram para 109/114, a 3ª chegou a 112. Númenor vista do mar nunca passa a ficha da "estrela de cinco pontas" (só se vê de cima): aceitar com ressalva ou usar o mapa.
- Moderação do Codex: nomes próprios de personagens (Frodo, Saruman, Grey Havens, White Council) em certos prompts disparam recusa repetida; trocar por descrição ("a small hobbit", "a tall wizard in white") resolve sem perder a cena. Lote com `--so` para pular os teimosos evita que as 3 falhas seguidas parem tudo.
- Thumb com fundo "Valinor" gera colunatas gregas e cidade tipo Minas Tirith: pedir "NO buildings, NO architecture" (lore reprovou a 1ª).
- HUD de placar « VICTOIRES PAR LA FORCE / LE PRIX » (`Telas.jsx` do 003, `Placar`) e contador de anos (`Anos`) funcionam em vídeo longo para fixar o fio condutor; subtítulo do HUD nunca pode ser rótulo interno ("deuxième ligne").
