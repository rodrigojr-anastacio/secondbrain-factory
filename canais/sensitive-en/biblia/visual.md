# Visual: design system das imagens (sensitive-en) · v1 · 09/12/2026

Pedido do Rodrigo (09/12/2026): *"gostei da proposta visual, bem bonito. Vamos criar como se fosse um design system das imagens… com esse padrão de construção para sempre seguir"*. Base: estilo **D2** (`pesquisa/psico-sensivel-2026-12-09/amostras-visuais/`) **escurecido e mais maduro**. Toda imagem, plano real, cartela e thumb do canal segue este arquivo. Exemplos gerados em `refs/` (Codex, US$ 0).

## 1. Personagem fixo: Mira
| | |
|---|---|
| Quem | mulher de ~28 anos, proporções **adultas realistas** (~7,5 cabeças), magra, postura um pouco recolhida |
| Rosto | oval suave, sobrancelhas retas e pensativas, olhos castanho-escuros grandes mas não de anime, nariz pequeno, **pinta sob o olho esquerdo**, sardas leves |
| Cabelo | **bob castanho-escuro bagunçado na altura do queixo**, franja irregular e macia |
| Roupa (fixa) | **cardigã de tricô grosso mostarda-ocre `#C9962E` oversized** sobre camiseta creme gola careca, calça reta cinza-carvão, botinas marrons gastas, **pulseira fina de couro no pulso esquerdo**; às vezes bolsa de lona marrom |
| Variações permitidas | casaco por cima do cardigã na chuva; pijama/lençol na cama (cardigã por cima, quando der); nunca outra cor de cardigã |
| Outras pessoas | traço igual, roupas em cinza/musgo/azul-ardósia (o mostarda é **só da Mira**); rostos adultos comuns; parceiro recorrente: homem de cabelo escuro curto e suéter cinza (`refs/cena-amor.jpg`) |

**Folhas de referência:** `refs/personagem-ref.jpg` (frente, 3/4, perfil + close: **a âncora**), `refs/folha-expressoes.jpg` (6 expressões: calma · ansiosa/alerta · sobrecarregada com lágrima · triste olhando para baixo · aliviada com sorriso pequeno · defensiva/recolhida), `refs/folha-poses.jpg` (4 poses: em pé se abraçando · sentada no chão abraçando os joelhos · indo embora de costas · sentada na janela com caneca).

**Regra de consistência (como passar a ref ao Codex):** o `canal.yaml` já manda `visual.refs: [biblia/refs/personagem-ref.jpg]` + `ref_instrucao` ("use only to keep the same character design… do not copy the reference layout… New scene:") em toda chamada do `tools/img_codex.py`. O prompt da cena **nomeia "Mira"** e descreve só ação, lugar, luz e expressão (nunca a roupa de novo: a ref cuida disso; repetir a roupa no prompt faz o Codex "posar" a personagem).
- Cena **sem a Mira** (fundo de parallax, lugar vazio, objeto): rode com `--sem-refs`, senão o Codex põe a Mira na cena (aconteceu no `P01-fundo`, 09/12/2026).
- Folhas de personagem novas: `--visual` com `ref_instrucao` própria (a padrão proíbe layout de folha).
- Lição de 09/12/2026: sem ref, o Codex gerou pintura quase foto-realista e **perdeu o traço**; com as amostras D2 como ref de estilo, saiu o traço fino adulto de hoje. Se a Mira derivar num lote (cabelo longo, cardigã de outra cor), refaça só a cena com a ref.

## 2. Paleta, luz e textura
| token | hex | uso |
|---|---|---|
| tinta | `#1B2230` | sombras profundas, fundo de cartela |
| ardósia | `#3E4C5E` | paredes, céu noturno, base fria |
| névoa | `#9AA6B2` | luz fria, chuva, janela |
| musgo | `#5C6B57` | tecidos, plantas, lençol |
| umbra | `#5A4636` | madeira, sombras quentes |
| **ocre** | `#C9962E` | o cardigã e **um** acento por quadro (abajur, palavra da cartela) |
| papel | `#EDE6D8` | texto, altos |
Proibido: cores saturadas (magenta, ciano, vermelho vivo), fundo branco puro, tom pastel de livro infantil.

**Luz por emoção** (sempre low-key; 1 fonte de luz quente quando houver conforto):
| emoção | luz | exemplo |
|---|---|---|
| ansiedade / alerta | ardósia fria, contraste médio, 1 abajur pequeno, sombras longas | `refs/cena-ansiedade.jpg` |
| sobrecarga | fluorescente esverdeada chapada, muitos elementos, sem sombra de conforto | `refs/cena-sobrecarga.jpg` |
| solidão | tinta-azul profunda + **uma** poça de luz ocre (lâmpada/poste), chuva | `refs/cena-solidao.jpg`, `refs/thumb-P2.jpg` |
| insônia / ruminação | luar azul frio de janela, tela de celular | `refs/cena-insonia.jpg` |
| paz / alívio | amanhecer âmbar suave, névoa, ainda dessaturado (nunca "pôr do sol de cartão") | `refs/cena-paz.jpg` |
| intimidade / amor | abajur quente baixo, rosto meio na sombra | `refs/cena-amor.jpg` |

**Traço/textura:** caneta fina visível em todo contorno, aquarela em camadas sobre papel prensado a frio (grão aparece), bordas da aquarela vivas; nada de 3D, gradiente digital liso, brilho de anime, foto-realismo.

## 3. Enquadramentos
Permitidos: plano geral com muito espaço negativo (solidão), plano médio na altura dos olhos (padrão), close de rosto/mãos (emoção, ≤ 1 a cada 4 planos), plongée total (cama, mesa: ruminação), costas/3/4 de costas (introspecção), janela/reflexo. **A Mira em ≥ 60% das ilustrações** (é a âncora); as outras são lugar/objeto-símbolo.
Proibidos: rosto de pessoa real ou parecido com celebridade/terapeuta; **texto, letras, números ou logos gerados pela IA** (todo texto é do código); moldura/borda (o Codex não costuma pôr; conferir); estilo de clone (pintura escura de silhueta à la Jung Thoughts, mascote da Apex, boneco careca do PsychToons, bonequinho do historia-ptbr); cadáver, sangue, ferida, automutilação, pílulas, hospital; criança em sofrimento em close; sexualização.

## 4. Prompt-base + modificadores
O `canal.yaml` monta: `ref_instrucao` + **prompt da cena** + `estilo_prompt` (traço fino, aquarela escura, adulto, sem texto). O prompt da cena segue:
`Mira <ação concreta da frase> in/at <lugar>, <outras pessoas se houver>, <luz da emoção (§2)>, <enquadramento (§3)>[, <detalhe-símbolo>]`
Modificadores prontos (colar no fim do prompt da cena):
- **ansiedade:** "cool slate-blue light, one small warm lamp, long shadows, a subtle tension in her posture"
- **sobrecarga:** "flat fluorescent light with a faint green cast, crowded busy space, no cozy shadows"
- **solidão:** "deep ink-navy shadows, a single warm pool of lamplight, rain on the window, lots of empty space"
- **insônia:** "cold blue moonlight from a window, faint phone glow on her face, dark bedroom"
- **paz:** "soft muted dawn light, light mist, calm, still desaturated and mature"
- **fundo p/ parallax (sem a Mira):** "<lugar>, empty, no people at all, wide composition" + `--sem-refs`
- **Mira recortável (parallax):** "Mira <pose>, from the waist up / full body, on a solid flat pure chroma-key green background (#00B140), uniform, no floor, no shadow, no scenery, clean edges" → `remotion/tools/chroma.py` → PNG alfa (`refs/parallax-mira.png`)
- **base de thumb:** ver §8 (zona de texto vazia descrita no prompt).

## 5. Cartelas e texto na tela (todas **silenciosas**: nenhum SFX)
| tipo | texto | tipografia | cor | posição | duração |
|---|---|---|---|---|---|
| **Cartela de bloco** ("SIGN 3", "STAGE 2", "THING 5") | rótulo + frase de 3–7 palavras | rótulo Cormorant Garamond 600 caixa alta, espaçado (tracking 0,35 em), algarismos `lnum`; frase Cormorant itálico 64–72 px | rótulo ocre `#C9962E`, frase papel `#EDE6D8` | centro, sobre tinta `#1B2230` com textura de papel | 2,5–3,5 s; entra com fade + blur-in 0,6 s, sai com dissolve |
| **Frase de efeito** (citação do roteiro) | ≤ 12 palavras | Cormorant itálico 56–64 px | papel; 1 palavra em ocre | terço inferior ou sobre área vazia da ilustração (nunca sobre o rosto) | 3–4 s |
| **Nome da fonte** (estudo) | "Aron & Aron, 1997 · Journal of Personality and Social Psychology" | Cormorant 500 28 px | papel 80% | canto inferior esquerdo, acima da legenda | 4 s, só depois do 1º minuto |
| **Legenda** | 2–5 palavras por vez | Cormorant 600 38–42 px, sombra suave, sem caixa | papel | rodapé (92 px da base) | toda a fala; pausa durante cartela |
Componentes: `Cartela`, `Legenda` (`../remotion/README.md`). Nada de emoji, seta, sublinhado animado, caixa de texto colorida.

## 6. Planos reais (Pexels)
Proporção do vídeo: ~75% ilustração IA, **~8% fotos reais, ~7% vídeos reais**, ~10% cartelas/texto. **1º minuto: ≥ 1 foto real + ≥ 1 vídeo real** (decisão do Rodrigo, 09/12/2026, feedback da mentoria; ele quer medir).
- **O que buscar:** textura e gesto humano **sem rosto identificável**: mãos (xícara, celular, caneta, se segurando), chuva no vidro, janela com luz da cidade, cortina se mexendo, vapor de chá, rua molhada à noite, multidão desfocada, folhas ao vento, lago com névoa, céu ao amanhecer. Relação **direta** com a frase do plano. Evite: rosto em close olhando para a câmera, sorriso de banco de imagem, escritório corporativo limpo, cores vivas, texto/logo visível, telas com interface legível.
- **Vídeo real:** 4–8 s (corte no meio do clipe, nunca o 1º quadro preto), ≥ 1280 px (preferir 1920), mudo (o som é só voz + piano). **Foto real:** ≥ 1920 px, reduzida antes do render (a de 5.479 px pesou na amostra).
- **Gradação para casar com a aquarela** (`GradeAquarela`, só CSS): saturação 0,6 · contraste 0,82 · brilho 0,85 (0,6–0,7 em foto clara de estúdio) · sombras puxadas para ardósia `#1E2A3A` (blend lighten) · altos para ocre-papel `#E9D6AE` (multiply) · grão de papel sutil · vinheta leve. Clipe quase todo preto com 3–4 luzes fica "foto de celular" mesmo gradado: troque por um com textura no quadro inteiro (lição da amostra, 09/12/2026).
- **Como entram e saem:** dissolve de 12–24 quadros (0,4–0,8 s), nunca corte seco; movimento = o natural do clipe + push ≤ 1,06. Foto real: push lento ou deriva (`FotoReal`).
- **Ferramenta:** `tools/stock_pexels.py cenas $V/cenas.json --saida $V` (planos com `"fonte": "stock_foto"|"stock_video"` e `"busca"`), não repete id do canal (`canais/sensitive-en/stock-usados.json`). **Crédito só na descrição** (`stock_pexels.py creditos $V`).
- **Regra do Rodrigo (09/12/2026, obrigatória) — casar e conferir olhando:**
  - Cada foto/vídeo real **casa com a frase narrada naquele momento** (mesma ação, lugar ou emoção). Nada aleatório nem "genérico bonito". Se não achar um que case, use plano IA no lugar (a cota de real pode ficar menor; **casar vale mais que a cota**).
  - **Proibido qualquer coisa esotérica/espiritual/mística:** tarô, cristais, velas de ritual, mesa de médium, umbanda/candomblé/macumba, oferenda, incenso de ritual, mãos sobre bola de cristal, astrologia/zodíaco, chakras, "energia", aura, meditação mística com símbolos, sessão espírita, pêndulo, olho que tudo vê, terceiro olho. **Nada religioso em geral.**
  - **Confira olhando:** para cada plano real escolhido, 3 quadros (início/meio/fim; foto = a imagem) → `stock/quadros/folha-N.jpg` (modelo: `videos/001-notice-everything/stock/folhas.py`); registre em `<vídeo>/planos-reais.md` (tempo, frase narrada, busca, id Pexels, o que se vê, por que casa). Reprove e troque o que não casar ou tiver item proibido.
  - Busque com **termos concretos da cena** ("woman reading text message night couch"), nunca abstratos ("empath", "spiritual", "energy", "intuition", "sensitive soul").
  - Lição do piloto (09/12/2026): na 1ª rodada, **10 de 27** escolhidos automaticamente pelo `stock_pexels.py cenas` não casavam (gaveta no lugar de xícaras, teclado de palco, placa com texto, relógio marcando 10h10 com a fala "madrugada"…). O `cenas` só baixa o melhor por resolução/duração: **a conferência visual é obrigatória**. Quando a foto quase casa, às vezes vale ajustar a fala (relógio em 1:00 → "one in the morning").
- **Storyboard marca cada plano real** (`"fonte": "stock_video"`, `"real": true`, tempo de entrada) para cruzar com a retenção do Studio depois (Métricas).

## 7. Movimento (resposta à pergunta do Rodrigo, 09/12/2026: "só zoom in/out ou outro tipo?")
**Resposta: não só zoom.** Testamos 9 técnicas na amostra `../amostras/movimento.mp4` (25 s; quadros em `../amostras/movimento-quadros.jpg`; projeto `../remotion/`, composição `AmostraMovimento`). Todas sem blur, sem SFX, câmera nunca > 1,15×.

| técnica | o que é | resultado na amostra | quando usar |
|---|---|---|---|
| **Parallax 2.5D** | fundo sem a Mira + Mira recortada em camada separada, movendo em velocidades diferentes (máx. 1,15× o fundo) | funciona e fica sutil; a Mira recortada precisa ser escurecida (~0,55) e o cabelo que toca a borda sai do quadro | abertura (0:00–2:30): 3–5 planos; depois só em **planos-chave** (virada, fecho), 1 por bloco |
| **Ken Burns lento** | zoom 1,00→1,08 + deriva lateral | melhor custo-benefício: calmo e vivo | padrão de toda ilustração depois de ~2:30 |
| **Pan lento** | deriva horizontal sem zoom em imagem larga | (dentro do Ken Burns) | cena de lugar/multidão, revelar a Mira no canto |
| **Partículas/poeira** | pontos de luz flutuando no cone da lâmpada/janela | dá vida a planos longos sem mexer a câmera | cenas internas com luz quieta (complemento do Ken Burns) |
| **Luz que respira** | brilho do abajur pulsando a cada 5–6 s | quase imperceptível (de propósito) | detalhe em qualquer cena com lâmpada; nunca como movimento principal |
| **Chuva no código** | riscos finos só nos vidros | boa; soma à chuva pintada | cenas com janela/rua chuvosa (solidão, insônia) |
| **Névoa** | 2 camadas de névoa deslizando | boa só com máscara (sobre o corpo vira leite) | cenas externas calmas (lago, campo, amanhecer) |
| **Aquarela que pinta** | a próxima cena se espalha como tinta molhada | o efeito mais bonito | transição de virada (novo sinal/estágio, fecho): **1 por bloco**, nunca em sequência |
| **Vídeo real** | o movimento natural do clipe gradado | casa bem com clipe de textura | ~7% do tempo; ≥ 1 no 1º minuto |
Fora (por enquanto): clipe de IA image-to-video (sem amostra aprovada), zoom > 1,15, whip/shake/glitch, objeto girando, texto pulando.

**Curva de movimento do vídeo (regra do Rodrigo, 09/12/2026):**
| trecho | duração do plano | movimento |
|---|---|---|
| **0:00–1:00** | 3–5 s (12–15 planos) | parallax na abertura, ≥ 1 vídeo real + ≥ 1 foto real, chuva/poeira, 1 cartela; algo novo a cada 3–5 s, **sem carnaval** (nada de flash, zoom rápido, SFX) |
| **1:00–2:30** | 5–8 s | parallax ainda em 2–3 planos, Ken Burns, reais intercalados, 1ª cartela de bloco |
| **2:30 → fim** | **8–15 s** | Ken Burns lento + partícula/luz; parallax só em planos-chave; aquarela que pinta na virada de bloco; reais espaçados (~1 a cada 1–1,5 min); cartela a cada bloco como respiro |
Estimativa de 25 min: ~120–150 ilustrações + ~10 fotos + ~8 vídeos reais + ~12 cartelas. Render no Runpod (`tools/render_runpod.sh`); a amostra de 25 s levou ~2,5 min na VPS.

## 8. Thumb (layout)
Regras e padrões: `thumb.md`. Ferramenta: `../remotion/tools/thumb_texto.py <base> <saida> --texto "LINHA1|LINHA2" --zona esq|dir|topo --estilo caps|fala --ocre N` (gera também a prévia 320×180). Prévias do piloto: `refs/thumb-layouts.jpg`.
| padrão | zona do rosto/figura | zona do texto | fonte e cor |
|---|---|---|---|
| **P1 `rosto-emocao`** | rosto da Mira na **metade direita**, chorando/sobrecarregada | metade **esquerda**, centralizada na vertical | **Anton** caixa alta 180–200 px (`--estilo anton --largura 560`), branco + última linha amarela; contorno tinta 6 px + sombra |
| **P2 `cena-acao`** | Mira encolhida/de costas ≥ 35–50% da altura no terço direito, quarto/rua quase preto, 1 luz fria | ~55% **esquerdos** escuros | idem P1, 3 palavras |
| **P3 `objeto-simbolo`** | cena escura (Mira ou outra pessoa com emoção legível) na metade de baixo | **topo**, 1–2 linhas | Anton branco + amarelo, frase que contradiz/responde o título (nunca repete) |
Tipografia desde 09/12/2026 (Rodrigo: thumbs no padrão das vencedoras): **Anton** (`../remotion/public/fonts/Anton-Regular.ttf`, OFL), branco `#F6F3EC` + amarelo `#F4B840`. Creme/ocre em Liberation Narrow e itálico Cormorant ficaram pequenos e apagados no feed (trio reprovado). Na **tela do vídeo** (cartelas/legendas) segue Cormorant + creme/ocre (§5).
- **Tamanho mínimo legível:** a 160 px de largura (1/8), a altura de letra precisa de ≥ 11 px → caixa alta ≥ 90 px na arte 1280×720 (alvo 180–200 px em Anton). Máx. 3 linhas, 3–5 palavras.
- **O texto nunca toca o rosto** (Rodrigo, 09/12/2026): o prompt da base já descreve a zona vazia ("the LEFT half is a calm dark slate-blue wash, empty"); confira a prévia de 320 px antes de entregar.
- Base sempre sem texto (Codex, 1536×864 → 1280×720), sem moldura, sem rosto real.
- **P2 espelhado em silhueta contraluz (10/12/2026, thumb D do piloto, crivo aprovou):** Mira à esquerda (~60% da altura) como silhueta quase preta com fio de luz ocre no cabelo/cardigã, rosto escondido, gesto legível (cabeça na mão), 1 luz atrás (janela); ~55% direitos preto chapado com o texto Anton alinhado à esquerda em x≈680 (`thumb_texto.py --zona esq --x 680 --largura 560`). Gramática das vencedoras #4/#5 (pintura escura com silhueta, 5/16 venc × 0/16 flop). Opcional: clarear 10–15% só a figura para o mostarda ler a 320 px.

## 9. QA visual do canal (além da skill `qa`)
- Mira reconhecível em todas as cenas dela (cabelo, cardigã mostarda, pinta); nenhum texto gerado na imagem; nenhuma moldura.
- Contagem: ilustração/foto real/vídeo real/cartela dentro de ±3 p.p. de 75/8/7/10; ≥ 1 foto + 1 vídeo real no 1º minuto; planos do 1º minuto ≤ 5 s; depois de 2:30 nenhum plano < 6 s salvo real/cartela.
- Nenhum SFX no mix (só voz + piano).
- Thumb a 320×180: texto fora do rosto, ≤ 4 palavras legíveis.
- **Anatomia (10/12/2026, obrigatório):** em toda imagem com a Mira (ou outra pessoa) **segurando objetos**, conte braços e mãos olhando a imagem (recorte o tronco se precisar): exatamente 2 braços, 2 mãos, cada mão com um papel claro. O pré-QA visual e o QA conferem isso. No prompt de cena com 2 objetos nas mãos, escreva a anatomia: "exactly two arms; one hand holds <A>, the other hand holds <B>; no third arm, no arm hanging at her side or in a pocket". Lição do piloto 001: I034 (3:23, telefone + chaleira) saiu com 3 braços (o 3º no bolso), passou no pré-QA e no QA e só o Rodrigo viu; com a anatomia explícita, 2 de 2 tentativas saíram certas.

## 10. Identidade do canal (10/12/2026)
Nome **Feels Too Deeply** (@FeelsTooDeeply), escolhido pelo Rodrigo por ser genérico: a marca **não depende da Mira nem da voz** (dá para trocar as duas sem mexer no canal). Arquivos em `../identidade/` (crivo em `../identidade/CRIVO.md`; bases, prompts e `compor.py` em `../identidade/fonte/`).
- **Avatar (800×800):** símbolo do design system, **nunca rosto nem a Mira**. Opções aprovadas no crivo: `avatar-1` (janela acesa à noite, ocre no tinta; lê a 40 px; **recomendado**) e `avatar-2` (caneca com vapor). Reprovados: `avatar-3` (ondulação na água some a 40 px) e `avatar-4` (silhueta de cabeça baixa: lê "depressão", figura masculina destoa dos vídeos). Regra: o símbolo ocupa o centro ~55% (recorte em círculo), fundo escuro liso nas bordas, conferir a 98 e a 40 px em fundo claro e escuro.
- **Capa (2560×1440):** cena sem gente (ou figura distante), tinta + **uma** luz ocre dentro da área segura 1546×423 (y 508–932), texto à esquerda da luz, nunca em cima dela. `capa-1` lago + cabana acesa; `capa-2` janela de chuva + abajur + caneca (**recomendada**: mesma luz do avatar-1 vista por dentro).
- **Tipografia da marca:** **Cormorant Garamond** (nome 600, ~152 px na capa; linha em itálico 500, ~58 px), papel `#EDE6D8`, traço ocre de 116×4 px entre nome e linha. Anton fica só na thumb (feed); a marca fala com a voz das cartelas do vídeo (§5).
- **Linha curta:** "Psychology for people who feel everything."
- Gerar bases com `tools/img_codex.py sensitive-en … --sem-refs` (sem a ref da Mira) e compor o texto no código; capa a partir de 1536×864 ampliado (a textura de aquarela aguenta o upscale de 1,67×).

## Aprovado pelo Rodrigo no piloto 001 (10/12/2026, depois de assistir o vídeo inteiro): padrão para os próximos
- **Constância da Mira:** "parece a mesma em todas as tomadas". Manter o método: `refs/personagem-ref.jpg` em toda chamada + prompt que nomeia "Mira" e não descreve a roupa (§1).
- **Música de fundo:** piano calmo contínuo, tom e volume ok (ducking −9 dB sob a voz; `voz.md` §Áudio). Não mexer.
- **Virada de capítulo:** cartela ("banner") com **silêncio de voz** (só o piano) por ~3 s. Manter em todo bloco (§5).
- Único erro: anatomia (3 braços em 3:23) → regra de anatomia no §9.

## Aprendizados do piloto 001 (10/12/2026, render e montagem)
- **Prompt com "ao lado de um segundo painel"/"depois"/"then glancing" faz o Codex gerar dois quadros ou duas Miras na mesma imagem** (I072, I118 no 001): escreva sempre "one single scene, exactly one Mira, no panels, no split frame". Roupa: se a cena exige vestido, a Mira some do design; evite.
- Parallax: o recorte `M*` sai do chroma já enquadrado igual ao fundo `F*` (mesmo 16:9): coloque a camada em x=-71, y=-40, altura 1160 (escala 1,07), brilho 0,74. M02/M08 (corpo sem cabeça) funcionam como plano médio de passagem.
- Legenda cream sobre ilustração clara fica ilegível (pré-QA pegou 3): degradê escuro de 300 px no rodapé.
- Foto real com texto legível (caixa "1997") denuncia: ampliar no objeto ou trocar.
- Piano: sintetizar em pedaços de 100 s com crossfade de 4 s (1 peça de 23 min = OOM de 5 GB no numpy do `piano.py`).
- Voz a 1,0: ~21,7 min de fala para 3.022 palavras (≈ 139 ppm).
