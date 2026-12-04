# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/002-radagast/cenas.json` · canal `lotr-fr` · 34 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-sonnet-5-5` (API) · custo US$ 0.643 · 04/12/2026 17:44 · `tools/lore_check.py prompts`
- Resultado: passa 3 · corrigir 25 · bloqueio 3
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Ilmarin, Landroval, Meneldor, lobos (Wargs) e exércitos de orcs reunidos nos vales
- Fichas recomendadas (entidade só de fundo, não bloqueia): Anduin (Grande Rio), Ard-galen, Ard-galen (planície devastada diante do portão), Carcharoth, Gorgoroth, Gorgoroth (planície de cinzas), Landroval, Maedhros pendurado no rochedo (cena de resgate), Meneldor, Montanhas Nebulosas, Montanhas Nebulosas (eyrie das Águias), Rhûn / Leste (deserto oriental), Vau de Bruinen (Ford of Bruinen)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I018 | 7 | corrigir | yavanna | verde como cor dominante da veste descrito de forma explícita (só "robed in green", sem detalhar tecido/tom e dominância); ligação visível com plantas, terra e árvores descrita em formas concretas (musgo, raízes, grama, flores silvestres); a negativa "no crown of flowers like a fairy" cita uma coroa de flores, o que pode induzir o gerador a desenhá-la; a ficha permite coroa de folhas, então não há motivo para negar |
| I020 | 6 | corrigir | ents | altura ~14 pés (≈4,3 m), bem maior que os elfos/homens, sem escala visível no prompt; cabeça alta e quase sem pescoço, corpo grosso; barba cinza musgosa/ramosa; pele/casca verde-cinza e marrom lisa nos braços; pés grandes de sete dedos (visível só de perto); "tree-like shepherds" e "huge trees" sem distinguir os Ents das árvores comuns podem gerar árvores com rosto ou árvores enraizadas; "giant figures with bark-like skin and long limbs" sugere Ent de galhos-braços estilo filme em vez da figura humanoide/troll da ficha |
| I023 | 6 | corrigir | gwaihir, manwe, thorondor | Escala gigantesca: o prompt diz só 'gigantic' e não mostra a envergadura nem a proporção com o entorno (Thorondor: 30 braças, cerca de 55 m; as águias são muito maiores que uma águia real); Elo com Manwë: as águias são mensageiros dele, voando entre os salões de Manwë (cume do Taniquetil, neve eterna, vento, nuvens altas); 'emerging from a golden light' arrisca virar penas luminosas ou águia de fênix (branco e ouro). A luz deve vir do cenário, não da ave; 'real eagle' pode gerar águia do tamanho de uma águia comum; a ficha proíbe isso; Falta ancorar a cena. O texto de Tolkien diz que as águias eram 'spirits in the shape of hawks and eagles' ligados a Manwë, e a ficha não dá nada sobre um 'primeiro voo' que justifique a cena sob as estrelas, então ela fica livre mas sem fundamento. Gwaihir é da Terceira Era e Thorondor da Primeira, então 'several' misturado sem marcação conflita com a ficha |
| I024 | 5 | bloqueio | manwe, taniquetil, valinor | Taniquetil: o prompt não descreve a montanha mais alta como pico branco de neve eterna, parte de uma enorme cordilheira (Pelóri) à beira do mar; Taniquetil: vento, céu e a muralha das Pelóri ao redor; Manwë (implícito): salões acima da neve eterna, sem nenhuma indicação de que são os salões de Manwë e Varda (Ilmarin); Aves como mensageiros: mencionadas só como 'hawks and eagles', sem a ideia de que vão e vêm a serviço de Manwë; 'white hall' genérico com 'open arches' pode virar templo grego, colunata de mármore ou Olimpo, proibido na ficha de Taniquetil; Montanha 'highest' isolada, sem cordilheira nem mar, pode virar montanha solitária sem contexto |
| I025 | 7 | corrigir | gwaihir | Águia gigantesca em escala visível: o prompt diz "gigantic" mas não mostra nada que dê escala (capaz de carregar um homem adulto, bem maior que o passageiro) |
| I026 | 7 | corrigir | gwaihir | Escala gigantesca visível: a águia deve parecer grande o bastante para carregar um homem adulto (nada no prompt dá referência de tamanho; "gigantic" sozinho não basta, a águia está sozinha num penhasco) |
| I027 | 6 | corrigir | beren, maedhros, thangorodrim | Planície devastada (Ard-galen/Anfauglith) à frente; Céu escurecido, 'dark and foul upon the northern sky'; Picos descritos como cinza e escória, não como vulcões naturais; Maedhros nomeado/descrito: figura pendurada pelo pulso (uma mão), presa na face do penhasco; Fumaça densa e escura saindo dos topos; 'volcanic peaks' pode gerar vulcões cônicos de lava ao estilo do Orodruin; Thangorodrim é feito de cinza e escória, e a lava só aparece nas erupções do texto; Cenário sem planície nem céu sombrio, o que o deixa parecido com uma montanha qualquer |
| I028 | 6 | corrigir | fingon, thangorodrim | Thangorodrim: três picos negros de cinza/escória com fumaça densa saindo dos topos (o prompt só diz 'black smoking cliffs'); Thangorodrim: rochedo/precipício na face e planície devastada (Ard-galen) à frente; Thangorodrim: céu escurecido ao norte; Fingon: arco com flecha (obrigatório na ficha); chega só e à vista de Thangorodrim, sem ninguém com ele; 'Black smoking cliffs' é genérico e pode virar penhasco natural ou vulcão cônico, não os três picos artificiais de Thangorodrim; Cabelo 'trançado com ouro' é inferência de certeza baixa (HoME XII, fora das cópias locais), não deve ser cravado |
| I029 | 5 | corrigir | fingon, manwe, thangorodrim, thorondor | Thangorodrim: três picos negros de cinza/escória com fumaça densa, céu escurecido, planície devastada à frente (o prompt só diz 'dark cliffs'); Fingon: harpa e arco, elfo adulto, sozinho e à vista de Thangorodrim; Thorondor: a águia gigante em escala, sobrevoando ou descendo (a cena é a invocação a Manwë e a vinda da águia); Manwë: se a cena é a prece a Manwë, a resposta vem pelas águias; ele não aparece, mas o céu e a ave devem sugerir isso; Cabelo 'trançado com ouro' é inferência de HoMe XII (certeza baixa); não pode ser tratado como obrigatório, e o padrão Noldor é cabelo escuro; 'Dark cliffs around' sem os picos de Thangorodrim pode virar cenário de montanha genérica, sem a identidade do lugar |
| I030 | 6 | corrigir | gwaihir, thorondor | Aparência natural de águia-real (marrom/dourado), sem cores fantasiosas, descrita no prompt; Escala: elfo minúsculo diante da ave, com a envergadura de 30 braças (~55 m) visível e as garras poderosas descritas; Cenário de resgate: sobrevoo do Thangorodrim, picos escuros com fumaça, em vez de falésias vulcânicas genéricas; 'wingspan as wide as a hill' não dá a escala da ficha (30 braças, ~55 m); 'gwaihir' foi detectado, mas a cena é de Thorondor na Primeira Era; não misturar com Gwaihir; 'black volcanic cliffs' é genérico e não remete ao Thangorodrim; sem a descrição, o gerador pode inventar um vulcão qualquer |
| I031 | 5 | corrigir | angband, thangorodrim, thorondor | Thorondor: envergadura de 30 braças e escala (a águia precisa parecer maior que o portão, não uma águia comum); plumagem de águia-real marrom/dourada; Angband: portão num túnel sob as montanhas, ferro, escuridão e fogo; planície devastada (Ard-galen) diante do portão; Thangorodrim: três picos negros de cinza e escória com fumaça densa e escura saindo dos topos, céu escurecido ao norte; 'smoking mountainside' genérico pode virar vulcão cônico ou montanha natural, proibido em Thangorodrim; 'sparks' sugere lava ou fogo de forja de cenário padrão, risco de lava vermelha; 'colossal eagle' sem marcas de natureza pode virar águia comum, grifo ou ave de penas fantasiosas; Nada identifica a águia como Thorondor nem situa a cena na Primeira Era, o que arrisca confusão com Gwaihir |
| I032 | 4 | corrigir | angband, beren, luthien, thangorodrim | Lúthien: manto/vestes com o disfarce de pele de morcego ou 'dark robe' feito do cabelo; aqui só 'dark cloak' genérico; Beren: homem mortal adulto, cabelo escuro/castanho, olhos cinzentos, marcado pelo sofrimento; braço direito sob a capa/manga rasgada, mão fora de quadro (ferimento só sugerido), sem Silmaril brilhando; Angband: portão enorme de ferro num túnel sob montanhas, fumaça e fogo, planície devastada (Ard-galen) diante dele; Thangorodrim: três picos negros de cinza e escória com fumaça densa sobre o portão, céu escuro; Carcharoth ao fundo, na soleira, como ameaça (cena da fuga de Angband); Beren não aparece identificado: o prompt fala só em 'one fallen' sem descrever o homem; 'Black mountains' genéricas podem virar montanhas naturais ou um castelo gótico; falta descrever o portão como túnel de ferro sob picos de escória (ficha angband/thangorodrim); Beren caído sem descrição pode sair como elfo ou guerreiro de armadura; a ficha proíbe aparência élfica e armadura completa; Lúthien sem os traços da ficha pode sair como 'elfa genérica' ou com cabelo claro; o texto só dá 'dark hair' |
| I033 | 6 | corrigir | huan | Huan precisa ser descrito como cão enorme, de porte de lobo/mastim, grande o bastante para ser montado, forte e veloz; Cena situada em Beleriand, com o contexto canônico de Huan (cão de Valinor, dado por Oromë a Celegorm); "huge grey wolfhound" sem contexto pode virar lobo selvagem ou cão comum; a ficha proíbe lobo selvagem sob Morgoth e cão de estimação pequeno; Cinza não consta no Silmarillion; é padrão seguro, mas não deve ser cravado como canônico; Animais passando mensagem em cadeia: cena de origem incerta, pode sugerir olhos brilhantes ou sobrenaturais se o gerador exagerar |
| I034 | 5 | bloqueio | gwaihir, hobbits, orodruin | Águias gigantescas, de aparência natural (tons de águia-real marrom/dourado), muito maiores que os passageiros; Frodo e Sam descritos como hobbits: pequenos (altura de criança), pés descalços e peludos, sem barba, roupas rasgadas, sujos de cinzas, magros; Frodo com a mão ferida (dedo perdido), Sam junto dele, em contato; Orodruin descrito: cone vulcânico alto e largo sobre planície de cinza, topo envolto em fumaça e nuvem, rios de lava saindo de fendas nos flancos, estrada em espiral até a porta escura do Sammath Naur; Resgate feito por Gwaihir, Landroval e Meneldor (três águias, cada uma com um papel); "two tiny human figures" induz humanos; a ficha proíbe hobbits como crianças humanas ou de altura de adulto; "black volcanic peaks" com "lightning" sugere picos pontiagudos e tempestade; a ficha proíbe cume pontiagudo de pico alpino e exige um cone largo sobre planície de cinza, com fumaça; As águias "lifting from the ground" não situam o Orodruin; a ficha exige o cone, a estrada e a porta, e os hobbits ficaram em uma colina de cinza, de mãos dadas, quando Gwaihir os viu; Um prompt genérico de "águias que levam duas figuras" pode virar a cena de filme; no livro as águias os encontram inconscientes/exaustos numa colina e os levam, sem relâmpagos no fundo |
| I035 | 6 | corrigir | gwaihir | Águia de aparência natural: o prompt não fixa plumagem de águia-real (marrom/dourado); Escala gigantesca visível: carregaria um homem adulto, mas nada no quadro dá a medida (sem figura ou referência de tamanho); Risco de cores fantasiosas: sem plumagem definida, o gerador pode criar uma águia branca, azul ou dourada luminosa, estilo fênix; Risco de águia do tamanho real: 'gigantic' sozinho não garante escala; a ficha proíbe águia pouco maior que o passageiro |
| I036 | 6 | corrigir | rhosgobel | Borda (eaves) da floresta, não o interior escuro, com terras abertas do vale do Anduin por perto; Casa vazia, sem Radagast, se a cena for pós-Conselho (TA 3018); o prompt não define o período; Vínculo com Radagast e aves: as aves estão presentes, mas sem ligação clara a Radagast; "at the edge of a dark forest" com "many birds" e musgo podem induzir à casa de bichos e musgo do filme; o prompt evita a árvore no telhado, mas a atmosfera sombria e a floresta densa sugerem o coração da floresta, não a borda; Fumaça saindo da chaminé indica que alguém mora lá, contradizendo a casa vazia de TA 3018, quando Radagast não estava |
| I037 | 4 | corrigir | saroumane | Cabelo e barba brancos com mechas negras perto dos lábios e das orelhas (o prompt diz 'long dark hair and beard', o oposto da ficha); Vestes que cintilam e mudam de cor, não branco liso (3018–3019); Anel no dedo (3018); Homem velho, alto porte, rosto longo, testa alta (rosto oculto, então só o porte e o cabelo são visíveis); 'white robes' lisas com barba longa: o figurino do filme (túnica branco-prateada lisa) que a ficha proíbe como padrão em 3018–3019; Cabelo e barba escuros em um velho: só valeria na chegada (TA ~1000), mas o prompt diz 'old wizard', então é incoerente; Salão de pedra à luz de tochas com multidão de homens, falando: o livro não mostra Saruman discursando assim, e a cena não tem ancoragem temporal; é livre, mas precisa de coerência com a época |
| I038 | 9 | passa | radagast | — |
| I039 | 6 | corrigir | bree, gandalf, radagast | radagast: não é nomeado nem descrito como mago (homem velho, vestes castanho-terra, ligação com aves e bichos, borda de mata); gandalf: botas pretas enormes e sobrancelhas espessas não aparecem; bree: a aldeia próxima não é descrita (aldeia de homens ao pé de uma colina, Bree-hill); Cena de verão: o encontro em FotR II.2 ocorre em TA 3018, no fim do verão (Gandalf diz ter se encontrado com Radagast em 10 de setembro), mas o prompt não deixa claro que se trata dele nem da hora do dia; é só uma imprecisão; 'traveller in earth-brown robes' sem ser mago de forma velha e sem aves: Radagast ficaria como um viajante qualquer ou cairia no estereótipo do filme (barba suja, chapéu com ninho); Gandalf 'approaches on foot' contradiz a ficha/livro: em TA 3018 Gandalf cavalga (Gripoil/Scadufax), então o cenário é duvidoso; na verdade o livro tem Radagast sentado e Gandalf o encontra, portanto a cena é fiel à direção, mas Gandalf deve estar a cavalo ou conduzindo o cavalo |
| I040 | 7 | corrigir | nazgul | Descrever os cavalos como cavalos negros grandes e reais, não como montarias espectrais; Descrever o manto/capuz pretos longos cobrindo o corpo, com apenas as botas nos estribos altos visíveis e o rosto em sombra; Cena sem local ou momento identificável: não indica a que travessia se refere (o livro tem Nazgûl no Vau do Bruinen, no Anduin etc.); Risco de o gerador pintar olhos vermelhos brilhantes ou rostos descarnados sob os capuzes, pois o prompt só diz 'hoods hiding everything' sem fixar sombra vazia; Risco de coroas, armadura de placas com espinhos ou bestas aladas pela falta de descrição positiva; Risco de mais de nove cavaleiros ou de menos, pois 'nine' sozinho nem sempre é respeitado pelo gerador |
| I041 | 8 | passa | radagast | — |
| I042 | 7 | corrigir | gandalf, isengard, orthanc | Gandalf: botas pretas enormes e sobrancelhas espessas saindo além da aba (pouco visível de costas, mas o cachecol e a barba estão ok); Orthanc: faces facetadas com arestas vivas e brilho de pedra molhada; Orthanc: plataforma estreita de pedra polida com sinais estranhos entre os chifres, onde Gandalf deve estar de pé; Isengard: muralha circular de rocha negra com um único arco ao sul, saindo do flanco da montanha; Isengard: colunas ligadas por correntes, vapor vermelho/azul/verde saindo de poços com cúpulas de pedra; Cena de Gandalf preso no topo de Orthanc em 3018 não é descrita como tal; é preciso ser coerente: Gandalf cinzento só até Moria, então a cena tem de ser em 3018 (prisão); Fornalhas e fogos descritos como 'pits and forges glowing' podem induzir poços abertos à la filme; no livro os poços são subterrâneos, com cúpulas de pedra e vapor colorido; Falta dizer que a planície é nua, sem vegetação (3018), para não vir planície verde |
| I043 | 5 | bloqueio | gwaihir | Águia de aparência natural e gigantesca, descrita visualmente (tons de águia-real marrom/dourado, muito maior que um homem); Escala: águia bem maior que o passageiro, não uma águia comum; Contexto canônico identificável: a cena não diz qual episódio é (Reunião dos Wargs e orcs na Hobbit cap. 6, Batalha dos Cinco Exércitos, etc.); "Great Eagles" sem descrição pode virar águia de tamanho comum ou de cores fantasiosas; Fogueiras vermelhas de exércitos de orcs com lobos de tarde/noite sem ancoragem pode sugerir cena de filme (Wargs como hienas gigantes, orcs com armaduras de filme); Prompt não proíbe sela/arreios nem cores fantasiosas |
| I044 | 6 | corrigir | gandalf, gwaihir, isengard, orthanc | Gandalf (ficha gandalf): faltam barba branca longa, capa cinza longa, cachecol prateado, sobrancelhas espessas, cajado e botas; só aparece como "small grey-cloaked wizard" com chapéu azul; Orthanc: faltam a plataforma estreita de pedra polida com sinais estranhos entre os chifres, a aparência de pedra brilhante "como molhada" com faces facetadas de arestas vivas e as janelas altas e fundas; Isengard (ficha gwaihir/isengard): falta a fumaça e o vapor de Isengard por baixo, e o anel de muralha circular de rocha negra ao redor da torre; Gwaihir: falta o tamanho gigantesco explícito em relação ao passageiro (águia capaz de carregar um homem) e a descrição de Gandalf de pé no pináculo, não ao lado da águia no mesmo ponto; "lands on the summit" com o mago "beside" a águia sugere uma águia pousada na plataforma estreita entre os chifres; a ficha de Orthanc a descreve como espaço estreito, então a escala é incoerente. Convém mostrar a águia chegando em voo ou pairando sobre o topo com Gandalf de pé na plataforma; "rising from a rocky ring" é vago e pode virar um pedestal ou uma torre isolada, sem a muralha circular de Isengard e a planície em forma de tigela; "small grey-cloaked wizard" sem barba, cajado e demais traços deixa o gerador livre para criar um figurino de filme |
| I045 | 6 | corrigir | gwaihir | Águia gigantesca em escala: o prompt diz só 'gigantic', sem deixar claro que o passageiro é um homem adulto carregado pelas garras ou costas e que a águia é muito maior que ele; Se a cena é o resgate de Orthanc: Orthanc (torre de pedra negra com pináculo) e fumaça de Isengard por baixo, não descritos; Passageiro identificado como Gandalf, o Cinzento, em manto cinza (é só 'small grey-cloaked figure'); 'small grey-cloaked figure on its back' sugere o passageiro pequeno e montado como cavaleiro, quando o texto fala em 'claw' (garras) e a águia precisa ser bem maior que um homem; Sem indicar ausência de sela, rédeas e arreios, o gerador pode inventar arreios; Risco de ambiguidade: 'moonlit clouds' sem Orthanc não ancora a cena no resgate de 3018 |
| I046 | 6 | corrigir | gwaihir, isengard, orthanc | pedra negra brilhante como molhada, com faces facetadas e arestas vivas; plataforma estreita de pedra polida com sinais estranhos entre os chifres; porta alta no lado leste com 27 degraus e janela com balcão de grades de ferro; janelas altas e fundas como pequenos olhos; a torre no centro do anel de Isengard, com a fumaça de Isengard por baixo; pontas dos chifres afiadas como pontas de lança; "empty summit" com só uma pena contradiz o resgate de Orthanc da ficha gwaihir: Gandalf deveria estar de pé no topo, em cinza, e a águia chegando; "gleaming black stone" sem a descrição da superfície facetada, como se molhada, pode virar uma torre lisa; "rising from a rocky ring" é impreciso: o anel é de Isengard, e a torre deve ficar no seu centro |
| I047 | 8 | passa | istari | — |
| I048 | 4 | corrigir | gandalf, gwaihir, zirakzigil | Gandalf nu/sem manto e sem chapéu ao ser levado (ficha zirakzigil); Pico de Celebdil com neve acima de um mar de nuvens, sol forte em cima e tudo embaixo envolto em nuvem; Resquícios da Torre de Durin em pó, janela sumida, escada obstruída; Águia gigantesca, muito maior que o passageiro, com o passageiro nas garras; Gandalf descrito como velho de cabelo e barba brancos, magro e leve; Figura em vestes brancas no resgate de Zirakzigil: o texto diz 'Naked I was sent back'; o branco só vem depois; Céu claro sem nuvens abaixo contradiz o cenário 'all below was wrapped in cloud'; Águia sem indicação de escala pode virar águia pouco maior que o passageiro; Lacuna: nada indica o pico como Zirakzigil, e o gerador pode criar qualquer pico nevado |
| I049 | 5 | corrigir | gwaihir, hobbits, orodruin | Orodruin descrito: cone vulcânico alto e largo sobre planície de cinza, cume envolto em fumaça e nuvem, estrada em espiral e porta escura na encosta; Águias gigantescas, de plumagem de águia-real (marrom/dourado), com escala imensa em relação aos hobbits; Hobbits: pés descalços e peludos, roupas rasgadas, magros e sujos de cinzas; Frodo com a mão ferida (dedo perdido); Sam ao lado, de mãos dadas ou carregando-o; Cena identificável: Gwaihir, Landroval e Meneldor juntos (três águias); O prompt diz só "erupting volcano with rivers of fire" sem cone, cinzas e fumaça; o gerador pode criar um vulcão genérico, pico pontiagudo ou lava dourada; Os hobbits "deitados entre as cinzas" sem a mão ferida de Frodo nem Sam junto dele; o livro diz "two small dark figures, forlorn, hand in hand upon a little hill"; Sem descrição das águias, risco de penas fantasiosas ou águia pequena |
| I050 | 6 | corrigir | rhosgobel | Borda (eaves) da floresta densa, lado oeste, com terras abertas do vale do Anduin por perto; o prompt diz "edge of a dark forest", mas não mostra campo aberto ao oeste; Casa vazia pós-Conselho (TA 3018) está só sugerida (sem fumaça, sem pegadas); falta marcar o abandono de forma visível; "dark forest" com a casa encostada nela pode sugerir Rhosgobel no coração escuro da floresta, e o texto diz "borders"; "a few birds on the fence" não é proibido, mas sem contexto a cena pode virar o clima de bichos de estimação do filme; manter as aves discretas |
| I051 | 7 | corrigir | radagast | Em cena de viagem (TA 3018) a ficha exige que Radagast vá a cavalo; o prompt o mostra a pé; Cenário de borda de floresta (Mirkwood/Grand'Peur): o prompt diz só "vast wild autumn forest", sem borda de floresta nem ervas ou mata; Radagast caminhando sozinho a pé contradiz a ficha ("a cavalo, não a pé"); Texto redundante e repetido ("birds near him" e "birds around him", "seen from behind" duas vezes), sem risco de filme mas confuso para o gerador |

## Cena I018 · corrigir (7/10)

A ficha pede mulher alta de verde, ligada a plantas e árvores, e o prompt acerta ao usar figura distante e de costas, sem close. Falta descrever concretamente a veste verde dominante e a ligação com a terra. A negativa sobre a coroa de flores é arriscada e desnecessária. A cena é livre quanto ao momento (céu estrelado, sem Duas Árvores), e o prompt corrigido evita Sol e Lua e qualquer árvore luminosa.

**Falta do obrigatório:**
- verde como cor dominante da veste descrito de forma explícita (só "robed in green", sem detalhar tecido/tom e dominância)
- ligação visível com plantas, terra e árvores descrita em formas concretas (musgo, raízes, grama, flores silvestres)

**Induz ao proibido / contradiz o livro:**
- a negativa "no crown of flowers like a fairy" cita uma coroa de flores, o que pode induzir o gerador a desenhá-la; a ficha permite coroa de folhas, então não há motivo para negar

Prompt original:
```
Yavanna, Queen of the Earth, a tall figure robed in green, seen far away from behind among plants (no crown of flowers like a fairy), standing alone among immense ancient trees under starlight, her head lowered with worry; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Yavanna, Queen of the Earth, a tall woman seen small and far away from behind, wearing a long flowing gown and mantle in deep forest green, the dominant color of the whole figure, standing alone on soft mossy ground among immense ancient trees with trunks like towers, roots and ferns and wild grasses around her feet, a night sky full of stars glimpsed between the high branches, her head bowed in worry, no glowing or golden trees, no sun, no moon, no hammer or forge, no white or gold robe, no cornucopia; no close-up of any face, face not visible; romantic 19th-century oil painting in the style of Thomas Cole and Bierstadt, dramatic soft starlight, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I020 · corrigir (6/10)

O prompt acerta ao pedir figuras que caminham, vistas de longe e sem rosto em close, mas descreve pouco o obrigatório da ficha dos Ents: corpo grosso, cabeça alta sem pescoço, barba musgosa, pele verde-cinza lisa. "Bark-like skin and long limbs" empurra para o Ent de galhos do filme. Falta também a escala (~4,3 m) e deixar claro que são humanoides, não árvores comuns.

**Falta do obrigatório:**
- altura ~14 pés (≈4,3 m), bem maior que os elfos/homens, sem escala visível no prompt
- cabeça alta e quase sem pescoço, corpo grosso
- barba cinza musgosa/ramosa
- pele/casca verde-cinza e marrom lisa nos braços
- pés grandes de sete dedos (visível só de perto)

**Induz ao proibido / contradiz o livro:**
- "tree-like shepherds" e "huge trees" sem distinguir os Ents das árvores comuns podem gerar árvores com rosto ou árvores enraizadas
- "giant figures with bark-like skin and long limbs" sugere Ent de galhos-braços estilo filme em vez da figura humanoide/troll da ficha

Prompt original:
```
Tall tree-like shepherds of the forest, giant figures with bark-like skin and long limbs, walking slowly among huge trees in a misty forest, seen from afar (not cartoon trees with faces); no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Distant view of two or three Ents, the Shepherds of the Trees, walking slowly through an ancient misty forest: towering man-like figures about fourteen feet tall, very sturdy, with tall heads and hardly any neck, thick trunk-like bodies and smooth green-grey and brown limbs that look like a mix of hide and bark, long sweeping grey beards, bushy and twiggy at the roots and mossy at the ends; they stride on large feet, clearly bipedal and far taller than a man, their bodies like troll-like giants, not trees with branch-arms and not cartoon trees with faces; ordinary huge trees stand rooted around them, so the walking figures read as living beings; small pale mist and green-gold light filtering through the canopy; figures seen from behind or far away, no close-up of any face; romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I023 · corrigir (6/10)

O prompt acerta na águia de aparência natural, com plumagem marrom e dourada, duas asas e duas garras, sem grifo, e no estilo do canal. Mas o 'golden light' arrisca penas luminosas, a escala gigante não é mostrada, e falta o cenário de Manwë (Taniquetil: neve eterna, ar, vento) que a ficha de Manwë pede quando há cenário e aves. Uso a memória do livro só para dizer que um 'primeiro voo' das águias não é cena descrita em texto, então tratei como cena livre de clima, sem personagem nomeado.

**Falta do obrigatório:**
- Escala gigantesca: o prompt diz só 'gigantic' e não mostra a envergadura nem a proporção com o entorno (Thorondor: 30 braças, cerca de 55 m; as águias são muito maiores que uma águia real)
- Elo com Manwë: as águias são mensageiros dele, voando entre os salões de Manwë (cume do Taniquetil, neve eterna, vento, nuvens altas)

**Induz ao proibido / contradiz o livro:**
- 'emerging from a golden light' arrisca virar penas luminosas ou águia de fênix (branco e ouro). A luz deve vir do cenário, não da ave
- 'real eagle' pode gerar águia do tamanho de uma águia comum; a ficha proíbe isso
- Falta ancorar a cena. O texto de Tolkien diz que as águias eram 'spirits in the shape of hawks and eagles' ligados a Manwë, e a ficha não dá nada sobre um 'primeiro voo' que justifique a cena sob as estrelas, então ela fica livre mas sem fundamento. Gwaihir é da Terceira Era e Thorondor da Primeira, então 'several' misturado sem marcação conflita com a ficha

Prompt original:
```
The first flight of the Great Eagles: several of a gigantic real eagle with brown and golden plumage, two wings and two taloned legs only (not a griffin) emerging from a golden light high above the clouds under the stars; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A flock of several colossal eagles of natural appearance, each with a wingspan many times the length of a man, brown and golden plumage like a golden eagle, exactly two broad wings and two taloned legs (not a griffin, no lion body, no extra limbs), no glowing or luminous feathers, no saddle or harness, soaring in the high cold air above a sea of clouds under a starry night sky, with the distant snow-covered summit of a vast holy mountain rising above the clouds and a soft natural warm glow of dawn on the horizon behind them, wind-torn cloud streams around their wings, the great birds seen small against the immense sky but clearly huge in scale against the peak, seen from behind and from a distance, no close-up of any face; romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I024 · bloqueio (5/10)

A cena é a de Silmarillion ('Spirits in the shape of hawks and eagles flew ever to and from his halls'), com salões acima da neve eterna e das nuvens, o que está certo. Mas o prompt é vago: não descreve o Taniquetil (pico branco da cordilheira das Pelóri, à beira do mar) e os arcos abertos brancos podem virar templo grego. Ilmarin não tem ficha; é a entidade central, mas está descrita dentro das fichas de Manwë e Taniquetil (salões acima da neve), então não bloqueia. Detalhes da arquitetura são livres, pois o livro não os descreve.

**Falta do obrigatório:**
- Taniquetil: o prompt não descreve a montanha mais alta como pico branco de neve eterna, parte de uma enorme cordilheira (Pelóri) à beira do mar
- Taniquetil: vento, céu e a muralha das Pelóri ao redor
- Manwë (implícito): salões acima da neve eterna, sem nenhuma indicação de que são os salões de Manwë e Varda (Ilmarin)
- Aves como mensageiros: mencionadas só como 'hawks and eagles', sem a ideia de que vão e vêm a serviço de Manwë

**Induz ao proibido / contradiz o livro:**
- 'white hall' genérico com 'open arches' pode virar templo grego, colunata de mármore ou Olimpo, proibido na ficha de Taniquetil
- Montanha 'highest' isolada, sem cordilheira nem mar, pode virar montanha solitária sem contexto

**Sem ficha:** Ilmarin

Prompt original:
```
The white hall on the snowy summit of the highest mountain, with many hawks and eagles flying to and from its open arches above the clouds; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, in the manner of Bierstadt and Thomas Cole: the summit of Taniquetil, the highest mountain in the world, a vast peak of everlasting white snow and ice rising above a sea of clouds as the tallest crown of a huge range of sheer snowy mountains (the Pelóri) that stands at the edge of a distant sea. Near the top, above the snow, stand the airy pale halls of Ilmarin, graceful towers and open arches of white and silver stone, not a Greek temple and without rows of classical columns. Many hawks and eagles fly to and from the open arches, coming and going on messages above the clouds, with wind-blown snow plumes on the ridges and a vast luminous sky. Serene, majestic and peaceful mood, no figures in close-up, no close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I025 · corrigir (7/10)

A ficha de gwaihir pede águia de aparência natural (tons de águia-real, marrom/dourado), duas asas, sem traços de grifo, e o prompt cumpre tudo isso. Falta só a escala: sem referência, o gerador tende a fazer uma águia comum pousada num ninho. Não há ficha do covil/ninho das Águias nas Montanhas Nebulosas; o prompt o descreve de forma genérica, o que é livre. A identificação com Gwaihir é inferência (o Senhor das Águias do Hobbit não tem nome no texto), então o prompt não deve cravar o nome.

**Falta do obrigatório:**
- Águia gigantesca em escala visível: o prompt diz "gigantic" mas não mostra nada que dê escala (capaz de carregar um homem adulto, bem maior que o passageiro)

Prompt original:
```
An eagle eyrie of sticks on a towering mountain crag high above an endless forest, a Great Eagle of the North, a gigantic real eagle with brown and golden plumage, two wings and two taloned legs only (not a griffin) perched on it; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A vast eagle eyrie of piled branches and sticks on a ledge of a towering mountain crag, high above an endless dark forest stretching to the horizon in blue haze. Perched on the eyrie is a Great Eagle of the North, a gigantic real eagle with natural golden-brown plumage and a pale golden nape, two wings and two taloned legs only (not a griffin), no saddle, no harness, no bridle. The bird is huge, many times the size of a man, its talons large enough to carry a grown man, with the eyrie wide enough to hold several people, and a few tiny jagged crags beside it giving scale. Seen from a distance in profile, no close-up of any face. Dramatic golden light breaking through clouds; romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I026 · corrigir (7/10)

A ficha de gwaihir pede águia de aparência natural, em tons de águia-real, duas asas e duas garras, e o prompt acerta nisso, inclusive ao descartar o grifo. Falta mostrar a escala: sem referência, o gerador pode produzir uma águia de tamanho real, o que a ficha proíbe. Além disso, "a Great Eagle of the North" é genérica e não crava Gwaihir; a cena é livre (pose e fundo), então basta ancorar o tamanho.

**Falta do obrigatório:**
- Escala gigantesca visível: a águia deve parecer grande o bastante para carregar um homem adulto (nada no prompt dá referência de tamanho; "gigantic" sozinho não basta, a águia está sozinha num penhasco)

Prompt original:
```
a Great Eagle of the North, a gigantic real eagle with brown and golden plumage, two wings and two taloned legs only (not a griffin), perched on a windy crag, head turned as if listening to a distant call, mist below; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
a Great Eagle of the North, a gigantic real eagle of natural golden-eagle appearance with brown and golden plumage, so vast that its wingspan dwarfs the crag and its talons could easily carry a grown man, two wings and two taloned legs only (not a griffin, no dragon or gryphon traits), no saddle, no reins, no harness, perched on a windy crag of grey stone high above the clouds, a few small pine trees on the ledge for scale, head turned as if listening to a distant call, mist rolling below; no close-up of any face; romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I027 · corrigir (6/10)

A cena é claramente Maedhros pendurado em Thangorodrim, mas o prompt não identifica nenhuma das duas entidades. A ficha de Thangorodrim exige três picos negros de cinza e escória, fumaça nos topos, planície devastada à frente e céu escurecido. 'Volcanic' arrisca um vulcão estilo Orodruin. A figura deve estar pendurada pelo pulso de uma das mãos (conhecimento do livro: Maedhros preso pelo pulso direito num penhasco). Não há ficha de Maedhros no material fornecido, então uso a memória do livro. A ficha de Thangorodrim cita a ligação apenas de passagem.

**Falta do obrigatório:**
- Planície devastada (Ard-galen/Anfauglith) à frente
- Céu escurecido, 'dark and foul upon the northern sky'
- Picos descritos como cinza e escória, não como vulcões naturais
- Maedhros nomeado/descrito: figura pendurada pelo pulso (uma mão), presa na face do penhasco
- Fumaça densa e escura saindo dos topos

**Induz ao proibido / contradiz o livro:**
- 'volcanic peaks' pode gerar vulcões cônicos de lava ao estilo do Orodruin; Thangorodrim é feito de cinza e escória, e a lava só aparece nas erupções do texto
- Cenário sem planície nem céu sombrio, o que o deixa parecido com uma montanha qualquer

Prompt original:
```
Three immense jagged black volcanic peaks wreathed in smoke, and on the sheer face of the cliff a tiny distant figure hanging by one arm, seen from very far away so that no detail is visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Three immense jagged black towers of ash and slag, the peaks of Thangorodrim, rising side by side above a barren devastated plain of grey dust and dead earth, thick dark foul smoke pouring from their summits and staining the northern sky a heavy sooty brown-black; no snow, no green, no castle or tower on top, no single conical volcano, no rivers of red lava; on the sheer black face of a cliff on the nearest peak, a tiny distant figure with dark hair hanging by one wrist from a band, the other arm limp, seen from very far away so that no detail is visible; no close-up of any face; romantic 19th-century oil painting, dramatic gloomy light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I028 · corrigir (6/10)

Fingon está bem tratado (elfo Noldor adulto, harpa, figura pequena de costas, sozinho, fora de Angband), mas a ficha de Thangorodrim exige três picos negros de cinza e escória com fumaça densa, precipício e planície devastada, e o prompt só diz 'black smoking cliffs'. O cabelo trançado com ouro vem de fonte não conferida e foi mantido apenas como detalhe livre, simplificado para cabelo escuro; arco e aljava acrescentados conforme a ficha.

**Falta do obrigatório:**
- Thangorodrim: três picos negros de cinza/escória com fumaça densa saindo dos topos (o prompt só diz 'black smoking cliffs')
- Thangorodrim: rochedo/precipício na face e planície devastada (Ard-galen) à frente
- Thangorodrim: céu escurecido ao norte
- Fingon: arco com flecha (obrigatório na ficha); chega só e à vista de Thangorodrim, sem ninguém com ele

**Induz ao proibido / contradiz o livro:**
- 'Black smoking cliffs' é genérico e pode virar penhasco natural ou vulcão cônico, não os três picos artificiais de Thangorodrim
- Cabelo 'trançado com ouro' é inferência de certeza baixa (HoME XII, fora das cópias locais), não deve ser cravado

Prompt original:
```
Fingon, an elf prince in a dark-blue cloak with long dark hair braided with gold, a harp on his back, small figure seen from behind standing at the foot of black smoking cliffs; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Fingon, a tall adult Noldor elf prince in a dark-blue cloak, long dark hair, a harp slung on his back and a bow with a quiver, a small solitary figure seen from behind, standing alone on a barren ash-grey plain at the foot of Thangorodrim: three immense black towering peaks of ash and slag, jagged and artificial-looking, with thick dark foul smoke pouring from their summits into a darkened northern sky, a sheer black precipice on the mountain face, a desolate scorched wasteland stretching in front, no snow, no green, no castle or tower on the peaks, no single conical lava volcano, no rivers of red lava; no companions, no army; no close-up of any face; romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I029 · corrigir (5/10)

A ficha de Fingon permite arco, capa e figura de costas, e o prompt evita rosto e sangue. Mas o cenário é genérico ('dark cliffs'), sem os três picos de Thangorodrim com fumaça (ficha thangorodrim), e falta a águia Thorondor, que responde à prece ao arco de Fingon (Silmarillion cap. 13). O cabelo trançado com ouro é inferência e foi trocado por cabelo escuro. Manwë não aparece em pessoa, só pela ave que ele envia, então não há problema com a ficha dele.

**Falta do obrigatório:**
- Thangorodrim: três picos negros de cinza/escória com fumaça densa, céu escurecido, planície devastada à frente (o prompt só diz 'dark cliffs')
- Fingon: harpa e arco, elfo adulto, sozinho e à vista de Thangorodrim
- Thorondor: a águia gigante em escala, sobrevoando ou descendo (a cena é a invocação a Manwë e a vinda da águia)
- Manwë: se a cena é a prece a Manwë, a resposta vem pelas águias; ele não aparece, mas o céu e a ave devem sugerir isso

**Induz ao proibido / contradiz o livro:**
- Cabelo 'trançado com ouro' é inferência de HoMe XII (certeza baixa); não pode ser tratado como obrigatório, e o padrão Noldor é cabelo escuro
- 'Dark cliffs around' sem os picos de Thangorodrim pode virar cenário de montanha genérica, sem a identidade do lugar

**Sem ficha:** Maedhros pendurado no rochedo (cena de resgate) (fundo)

Prompt original:
```
Fingon seen from behind, the elf prince in a dark-blue cloak with gold-braided hair, lowering his bow and lifting his face and one hand to the sky, dark cliffs around; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting: Fingon seen from behind, a tall adult Noldor elf prince alone, with long dark hair and a dark-blue cloak, lowering his bow after loosing an arrow and lifting his face and one hand to the sky in prayer; a small harp slung at his back. Before him a devastated grey plain of ash and cinder, and beyond it the three immense black peaks of Thangorodrim, made of ash and slag, with thick dark smoke pouring from their tops across a dim, foul northern sky; a sheer dark precipice on the nearest face. High in the stormy sky, a gigantic natural golden-brown eagle with enormous outstretched wings, far larger than the elf, descends out of a break in the clouds with a shaft of pale light; no saddle, no helmet. No close-up of any face; no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I030 · corrigir (6/10)

Thorondor está nomeado e a escala é colossal, mas a ficha pede águia de aparência natural (plumagem de águia-real), garras poderosas e, nas cenas de resgate, o sobrevoo do Thangorodrim com o elfo (Fingon) minúsculo. O prompt não descreve plumagem nem garras, e 'black volcanic cliffs' é vago. Gwaihir deve ficar fora da cena: é de outra era. Uso a memória do livro (Fingon de pé sobre a rocha de Maedhros, braços erguidos) só para o gesto do elfo, que a ficha cobre em parte. O Thangorodrim é entidade com ficha e dá para descrevê-lo, sem bloqueio.

**Falta do obrigatório:**
- Aparência natural de águia-real (marrom/dourado), sem cores fantasiosas, descrita no prompt
- Escala: elfo minúsculo diante da ave, com a envergadura de 30 braças (~55 m) visível e as garras poderosas descritas
- Cenário de resgate: sobrevoo do Thangorodrim, picos escuros com fumaça, em vez de falésias vulcânicas genéricas

**Induz ao proibido / contradiz o livro:**
- 'wingspan as wide as a hill' não dá a escala da ficha (30 braças, ~55 m)
- 'gwaihir' foi detectado, mas a cena é de Thorondor na Primeira Era; não misturar com Gwaihir
- 'black volcanic cliffs' é genérico e não remete ao Thangorodrim; sem a descrição, o gerador pode inventar um vulcão qualquer

Prompt original:
```
Thorondor, King of Eagles, a colossal eagle with a wingspan as wide as a hill, descending from high clouds over black volcanic cliffs, a tiny elf figure below lifting his arms; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Thorondor, King of Eagles, a colossal eagle of natural appearance with golden-brown and dark brown feathers like a golden eagle, enormous outstretched wings spanning some thirty fathoms, far wider than a hill is long, great hooked beak and mighty talons, descending from the high cold clouds over the black smoking peaks of Thangorodrim, jagged towers of dark slag and ash with thin grey smoke rising from them; far below on a ledge of sheer rock a single tiny elf figure seen from behind, in a plain dark cloak, lifting his arms toward the eagle, dwarfed by the bird's shadow; the eagle is a real bird, no saddle, no harness, no helm, no glowing or fantastical colors, no griffin or dragon features; no close-up of any face; romantic 19th-century oil painting, dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I031 · corrigir (5/10)

A cena é plausível (Thorondor sobre o reino de Morgoth, Silmarillion cap. 19), mas o prompt é vago demais: sem os três picos de escória de Thangorodrim, sem a planície devastada e sem a escala de 30 braças, o gerador produz uma montanha fumegante qualquer. Devo observar que o mergulho de garras para a frente contra o portão não vem do livro (as águias sobrevoam e resgatam), mas é livre; mantive a pose, sem cravar detalhes de filme.

**Falta do obrigatório:**
- Thorondor: envergadura de 30 braças e escala (a águia precisa parecer maior que o portão, não uma águia comum); plumagem de águia-real marrom/dourada
- Angband: portão num túnel sob as montanhas, ferro, escuridão e fogo; planície devastada (Ard-galen) diante do portão
- Thangorodrim: três picos negros de cinza e escória com fumaça densa e escura saindo dos topos, céu escurecido ao norte

**Induz ao proibido / contradiz o livro:**
- 'smoking mountainside' genérico pode virar vulcão cônico ou montanha natural, proibido em Thangorodrim
- 'sparks' sugere lava ou fogo de forja de cenário padrão, risco de lava vermelha
- 'colossal eagle' sem marcas de natureza pode virar águia comum, grifo ou ave de penas fantasiosas
- Nada identifica a águia como Thorondor nem situa a cena na Primeira Era, o que arrisca confusão com Gwaihir

**Sem ficha:** Ard-galen (planície devastada diante do portão) (fundo)

Prompt original:
```
A colossal eagle diving with talons forward toward enormous black iron gates set in a smoking mountainside, sparks and smoke, no figure shown at the gates; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A colossal golden-brown eagle of natural appearance, like a true golden eagle but vast, its outstretched wings spanning an enormous breadth far greater than the gates beneath it, diving with powerful talons forward from the high smoky air toward a great tunnel-mouth of enormous black iron gates set at the foot of mountains. Above the gates rise three towering black peaks made of ash and slag, desolate and exceedingly lofty, with thick dark foul smoke pouring from their tops across a darkened northern sky. Before the gates stretches a barren, ash-grey devastated plain with no vegetation. Only faint embers and a dull glow of fire in the dark tunnel, no rivers of red lava, no snow on the peaks, no gothic towers, no single cone volcano, no saddle or helm on the eagle, no figure shown at the gates; no close-up of any face; romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, dramatic light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I032 · corrigir (4/10)

A cena tem a ideia certa (fuga do portão, Lúthien ajoelhada junto a Beren caído, sem ferida visível), mas o prompt é genérico demais: o gerador não saberá que é Angband sob Thangorodrim, nem quem é Beren. Segundo a ficha de Angband o portão é um túnel de ferro sob montanhas, com a planície devastada à frente, e Thangorodrim tem três picos negros de escória com fumaça. Beren é mortal, marcado, com a mão direita perdida só sugerida. Pelo livro, após Carcharoth morder a mão, Beren está ferido e Lúthien o socorre, e a fuga continua com Thorondor; a cena fica fiel se Carcharoth surgir ao fundo e a ferida for apenas sugerida.

**Falta do obrigatório:**
- Lúthien: manto/vestes com o disfarce de pele de morcego ou 'dark robe' feito do cabelo; aqui só 'dark cloak' genérico
- Beren: homem mortal adulto, cabelo escuro/castanho, olhos cinzentos, marcado pelo sofrimento; braço direito sob a capa/manga rasgada, mão fora de quadro (ferimento só sugerido), sem Silmaril brilhando
- Angband: portão enorme de ferro num túnel sob montanhas, fumaça e fogo, planície devastada (Ard-galen) diante dele
- Thangorodrim: três picos negros de cinza e escória com fumaça densa sobre o portão, céu escuro
- Carcharoth ao fundo, na soleira, como ameaça (cena da fuga de Angband)
- Beren não aparece identificado: o prompt fala só em 'one fallen' sem descrever o homem

**Induz ao proibido / contradiz o livro:**
- 'Black mountains' genéricas podem virar montanhas naturais ou um castelo gótico; falta descrever o portão como túnel de ferro sob picos de escória (ficha angband/thangorodrim)
- Beren caído sem descrição pode sair como elfo ou guerreiro de armadura; a ficha proíbe aparência élfica e armadura completa
- Lúthien sem os traços da ficha pode sair como 'elfa genérica' ou com cabelo claro; o texto só dá 'dark hair'

**Sem ficha:** Carcharoth (fundo), Ard-galen (fundo)

Prompt original:
```
Two small figures fleeing from a vast dark gate in black mountains at night, one fallen on the ground and the other, a slender woman with long dark hair in a dark cloak, kneeling beside him; seen from far away, no wound visible; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, night scene seen from far away: two small figures at the edge of a blasted, ash-grey plain before a colossal iron gate set in a black tunnel mouth beneath mountains of slag and ash; above the gate rise three towering black peaks with thick dark smoke pouring from their tops against a foul, darkened northern sky, faint red firelight glowing from the gate. In the foreground a weary adult mortal man with dark brown hair, plain ragged hunter's clothes and a torn sleeve, lies fallen on the scorched ground, his right arm hidden under his cloak, hand out of frame, no wound visible, rounded human ears; beside him kneels a slender woman with long dark hair like shadows of twilight, wearing a dark, bat-like shadowy robe wrapped around her, seen from behind or in distant profile. Far behind them on the threshold of the gate, the huge shadow of a monstrous wolf lurks in the smoke. No close-up of any face, faces generic, no armor, no weapons, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I033 · corrigir (6/10)

A ficha de Huan pede um cão enorme, de aparência de lobo/mastim, sem armadura, sela, coleira nem olhos brilhantes. O prompt acerta no tamanho e na ausência de rostos, mas só diz "wolfhound", o que fica vago. As aves, a raposa, o cervo e os corvos que repassam notícias lembram o episódio em que os animais de Beleriand obedecem ao chamado dos Valar/Huan; o livro não descreve essa cena, então é livre, mas convém ancorar o tamanho e o aspecto de Huan e evitar o brilho sobrenatural.

**Falta do obrigatório:**
- Huan precisa ser descrito como cão enorme, de porte de lobo/mastim, grande o bastante para ser montado, forte e veloz
- Cena situada em Beleriand, com o contexto canônico de Huan (cão de Valinor, dado por Oromë a Celegorm)

**Induz ao proibido / contradiz o livro:**
- "huge grey wolfhound" sem contexto pode virar lobo selvagem ou cão comum; a ficha proíbe lobo selvagem sob Morgoth e cão de estimação pequeno
- Cinza não consta no Silmarillion; é padrão seguro, mas não deve ser cravado como canônico
- Animais passando mensagem em cadeia: cena de origem incerta, pode sugerir olhos brilhantes ou sobrenaturais se o gerador exagerar

Prompt original:
```
At twilight in a wild land, birds flying from tree to tree and a fox, a deer and crows watching, while on a hill a huge grey wolfhound stands alert, as if passing a message along; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
At twilight in a wild, wooded land of Beleriand, birds flying from tree to tree while a fox, a deer and crows watch from the undergrowth, as if news is being passed along; on a rocky hill stands alert a colossal hound the size of a pony, with the lean powerful build of a wolfhound or mastiff, rough sandy-grey coat, long legs, tall pointed ears, head raised toward the wind, seen in profile from a distance; natural dark eyes with no glow, no wings, no armor, no saddle, no collar; he is a noble, loyal hunting hound, not a wild wolf and not a small pet; no close-up of any face; romantic 19th-century oil painting, warm dusk light, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I034 · bloqueio (5/10)

O prompt tem a ideia certa (águias carregando dois pequenos, sem rosto em close), mas chama os hobbits de "humans", troca o Orodruin por "picos negros" genéricos com relâmpago e não descreve o vulcão da ficha. Pelo livro (RotK VI.4) as águias (Gwaihir, Landroval e Meneldor) pegam Frodo e Sam numa pequena colina de cinzas, longe do cume; o livro não detalha como cada águia carrega cada um além do que as fichas dizem, então a distribuição é livre. As águias da Terceira Era são pequenas perto de Thorondor, mas enormes perto de um hobbit.

**Falta do obrigatório:**
- Águias gigantescas, de aparência natural (tons de águia-real marrom/dourado), muito maiores que os passageiros
- Frodo e Sam descritos como hobbits: pequenos (altura de criança), pés descalços e peludos, sem barba, roupas rasgadas, sujos de cinzas, magros
- Frodo com a mão ferida (dedo perdido), Sam junto dele, em contato
- Orodruin descrito: cone vulcânico alto e largo sobre planície de cinza, topo envolto em fumaça e nuvem, rios de lava saindo de fendas nos flancos, estrada em espiral até a porta escura do Sammath Naur
- Resgate feito por Gwaihir, Landroval e Meneldor (três águias, cada uma com um papel)

**Induz ao proibido / contradiz o livro:**
- "two tiny human figures" induz humanos; a ficha proíbe hobbits como crianças humanas ou de altura de adulto
- "black volcanic peaks" com "lightning" sugere picos pontiagudos e tempestade; a ficha proíbe cume pontiagudo de pico alpino e exige um cone largo sobre planície de cinza, com fumaça
- As águias "lifting from the ground" não situam o Orodruin; a ficha exige o cone, a estrada e a porta, e os hobbits ficaram em uma colina de cinza, de mãos dadas, quando Gwaihir os viu
- Um prompt genérico de "águias que levam duas figuras" pode virar a cena de filme; no livro as águias os encontram inconscientes/exaustos numa colina e os levam, sem relâmpagos no fundo

**Sem ficha:** Landroval, Meneldor, Gorgoroth (planície de cinzas) (fundo)

Prompt original:
```
Three Great Eagles lifting two tiny human figures from the ground and carrying them up into the clouds above black volcanic peaks, lightning below; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting: three huge Great Eagles of natural golden-brown eagle plumage, each far larger than a man, swooping down onto a small ash-grey hill in the plain of Gorgoroth and lifting two tiny hobbits in their talons, seen small and from behind or at a distance, no close-up of any face. The hobbits are child-sized, thin, ash-stained, in torn ragged clothes, barefoot with big hairy feet, beardless; one has a bandaged wounded hand, and they are still close together, hand in hand. Behind them rises Mount Doom, a tall broad ash-black volcanic cone on a plain of grey ash, its reeking summit swathed in smoke and cloud, rivers of molten red lava pouring from chasms in its flanks, a winding road spiralling up its slope to a dark door high on the cone. Dark smoky storm sky, a shaft of light on the eagles' wings, no snow, no vegetation; no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I035 · corrigir (6/10)

A ficha de Gwaihir confirma que fundo de montanhas, poses e envergadura são livres, e o amanhecer não contradiz o livro, pois a noite de lua só vale para o resgate de Orthanc. Faltam a plumagem de águia-real (padrão seguro da ficha) e uma referência de escala, e falta proibir cores fantasiosas, sela ou arreios e traços de grifo ou dragão. Nenhuma ficha cobre a eyrie, então ela fica genérica, como cenário livre; a sede das Águias nas Montanhas Nebulosas vem só da minha memória do livro e não é cravada no prompt.

**Falta do obrigatório:**
- Águia de aparência natural: o prompt não fixa plumagem de águia-real (marrom/dourado)
- Escala gigantesca visível: carregaria um homem adulto, mas nada no quadro dá a medida (sem figura ou referência de tamanho)

**Induz ao proibido / contradiz o livro:**
- Risco de cores fantasiosas: sem plumagem definida, o gerador pode criar uma águia branca, azul ou dourada luminosa, estilo fênix
- Risco de águia do tamanho real: 'gigantic' sozinho não garante escala; a ficha proíbe águia pouco maior que o passageiro

**Sem ficha:** Montanhas Nebulosas (eyrie das Águias) (fundo)

Prompt original:
```
Gwaihir the Windlord, a gigantic eagle, perched on a high eyrie in snowy grey mountains at dawn, wind in its feathers; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gwaihir the Windlord, a colossal Great Eagle with natural golden-eagle plumage in browns and tawny gold, broad dark-tipped wings half-spread, perched on a high rocky eyrie ledge of snowy grey mountains at dawn, cold wind ruffling its feathers; the eagle is vast, its talons and body clearly big enough to carry a grown man, shown against tiny jagged crags and a few small distant ledges for scale; a natural eagle with only two wings, no saddle, no reins, no harness, no griffin or dragon traits, no glowing or colored feathers; pale rose and gold dawn light over drifting clouds; the eagle seen in profile from a distance, no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I036 · corrigir (6/10)

A ficha de Rhosgobel diz que o livro não descreve a casa, então a cabana de madeira é livre, e o prompt acerta ao evitar a árvore atravessando o telhado. Mas falta posicionar a casa na borda oeste da floresta, com campos abertos do Anduin ao fundo, e a fumaça com muitos pássaros sugere habitação ativa; para a cena pós-Conselho a casa deve estar vazia e silenciosa.

**Falta do obrigatório:**
- Borda (eaves) da floresta, não o interior escuro, com terras abertas do vale do Anduin por perto
- Casa vazia, sem Radagast, se a cena for pós-Conselho (TA 3018); o prompt não define o período
- Vínculo com Radagast e aves: as aves estão presentes, mas sem ligação clara a Radagast

**Induz ao proibido / contradiz o livro:**
- "at the edge of a dark forest" com "many birds" e musgo podem induzir à casa de bichos e musgo do filme; o prompt evita a árvore no telhado, mas a atmosfera sombria e a floresta densa sugerem o coração da floresta, não a borda
- Fumaça saindo da chaminé indica que alguém mora lá, contradizendo a casa vazia de TA 3018, quando Radagast não estava

Prompt original:
```
Rhosgobel: a simple low wooden house with a mossy roof at the edge of a dark forest, many birds on the roof and on the fence, smoke from the chimney (no tree growing through the roof); no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Rhosgobel, the old home of Radagast the Brown: a simple low wooden cottage with a mossy roof and a plain rough fence, standing alone on open grassland at the western eaves of a great dark forest, the dense wall of trees behind it and the wide open lands of the Anduin vale stretching away on the other side under a soft overcast evening light; the house is empty and quiet, no smoke from the chimney, shutters closed, a few small birds perched on the fence and the roof; the roof is plain, no tree growing through it, no pets or animals crowding the house, no spiders; no figures, no close-up of any face; romantic 19th-century oil painting in the manner of Thomas Cole and Claude Lorrain, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I037 · corrigir (4/10)

A ficha dá a Saruman velho cabelo e barba brancos com mechas negras e vestes de muitas cores em 3018–3019, não branco liso. O prompt mistura 'white robes' com 'long dark hair', o que contradiz a ficha e lembra o figurino do filme. A cena do salão com multidão é livre, mas fica melhor ancorada em 3018–3019, com vestes cambiantes, e sem rosto visível.

**Falta do obrigatório:**
- Cabelo e barba brancos com mechas negras perto dos lábios e das orelhas (o prompt diz 'long dark hair and beard', o oposto da ficha)
- Vestes que cintilam e mudam de cor, não branco liso (3018–3019)
- Anel no dedo (3018)
- Homem velho, alto porte, rosto longo, testa alta (rosto oculto, então só o porte e o cabelo são visíveis)

**Induz ao proibido / contradiz o livro:**
- 'white robes' lisas com barba longa: o figurino do filme (túnica branco-prateada lisa) que a ficha proíbe como padrão em 3018–3019
- Cabelo e barba escuros em um velho: só valeria na chegada (TA ~1000), mas o prompt diz 'old wizard', então é incoerente
- Salão de pedra à luz de tochas com multidão de homens, falando: o livro não mostra Saruman discursando assim, e a cena não tem ancoragem temporal; é livre, mas precisa de coerência com a época

Prompt original:
```
Saruman, a tall old wizard in white robes with long dark hair and beard, seen from behind or far away, face not visible, standing among a crowd of men in a torch-lit stone hall, speaking to them; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Saruman, a tall old wizard with an upright, commanding bearing, seen from behind and slightly from the side, face hidden in shadow and not visible, long white hair with a few strands of black near the ears, wearing a long robe that looks white at first glance but shimmers and shifts in hue between silver, pale blue, violet and soft green as he moves, a plain ring faintly glinting on one raised hand, a simple wooden staff; he stands on a low step among a crowd of men in rough cloaks in a torch-lit stone hall, speaking to them, the men's faces turned toward him in small and indistinct form; warm torchlight against deep shadow; no close-up of any face; romantic 19th-century oil painting in the manner of Claude Lorrain and Thomas Cole, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I038 · passa (9/10)

Segue a ficha radagast: mago velho de vestes castanho-terra, aves por perto, a cavalo (obrigatório em viagem), barba curta, sem elementos de filme (trenó, ninho no chapéu, ouriço) e sem aparência de mendigo. Rosto oculto e figura pequena respeitam o estilo do canal. O livro não descreve a estrada nem as colinas, então são livres.

## Cena I039 · corrigir (6/10)

A composição segue o livro (viajante sentado num barranco com o cavalo pastando, perto de Bri; FotR II.2), e o Gandalf Cinzento tem chapéu azul, capa cinza e cachecol prateado, corretos. Falta descrever Radagast como mago velho de vestes castanho-terra com aves e bichos, sem barba longa suja nem ninho no chapéu, e dar a Bree sua aparência (aldeia de homens sob uma colina); Gandalf deve vir com seu cavalo, não só a pé.

**Falta do obrigatório:**
- radagast: não é nomeado nem descrito como mago (homem velho, vestes castanho-terra, ligação com aves e bichos, borda de mata)
- gandalf: botas pretas enormes e sobrancelhas espessas não aparecem
- bree: a aldeia próxima não é descrita (aldeia de homens ao pé de uma colina, Bree-hill)

**Induz ao proibido / contradiz o livro:**
- Cena de verão: o encontro em FotR II.2 ocorre em TA 3018, no fim do verão (Gandalf diz ter se encontrado com Radagast em 10 de setembro), mas o prompt não deixa claro que se trata dele nem da hora do dia; é só uma imprecisão
- 'traveller in earth-brown robes' sem ser mago de forma velha e sem aves: Radagast ficaria como um viajante qualquer ou cairia no estereótipo do filme (barba suja, chapéu com ninho)
- Gandalf 'approaches on foot' contradiz a ficha/livro: em TA 3018 Gandalf cavalga (Gripoil/Scadufax), então o cenário é duvidoso; na verdade o livro tem Radagast sentado e Gandalf o encontra, portanto a cena é fiel à direção, mas Gandalf deve estar a cavalo ou conduzindo o cavalo

Prompt original:
```
On a summer road near a village of men, a traveller in earth-brown robes sits on a grassy bank with his horse grazing beside him, while Gandalf the Grey, an old wizard in a grey cloak with a tall pointed blue hat and a silver scarf, long grey beard, staff, seen small and from behind, face not visible approaches on foot; both small in the frame; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
On a late-summer road near the village of Bree, a small hill-side village of men with brick and timber houses and lit windows climbing the slope of a round hill behind a hedge and ditch, an elderly wizard in simple earth-brown robes sits on a grassy bank beside the road, seen small and in profile under a soft brown hood or plain brown hat, short brown beard, a few ordinary songbirds and a thrush perched near him on the bank and on his staff, his horse grazing beside him; a little further along the road Gandalf the Grey, an old wizard in a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard hanging over it, bushy eyebrows jutting past the brim, huge black boots, leaning on a plain wooden staff, seen small and from behind, face not visible, walking up leading his own grey horse; both figures small in the frame, warm golden evening light over the road and fields; no close-up of any face, no animal-drawn sled, no hedgehog, no bird nest on the hat, no dirt on the face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I040 · corrigir (7/10)

A ficha dos Nazgûl pede cavaleiros encapuzados em manto e capuz pretos sobre cavalos negros reais, rosto em sombra, no máximo nove; o prompt acerta no número, no manto e na ausência de rosto, mas é vago e deixa o gerador livre para criar cavaleiros espectrais, olhos brilhantes ou armadura de jogo. A travessia de rio à noite é plausível (Vau do Bruinen, FotR I.12), mas o livro não a mostra assim: lá eles perseguem Frodo de dia e são levados pela cheia. Como a cena não crava lugar, ficou livre, e corrigi só o que a ficha obriga, usando minha memória do livro para a geografia do rio genérico.

**Falta do obrigatório:**
- Descrever os cavalos como cavalos negros grandes e reais, não como montarias espectrais
- Descrever o manto/capuz pretos longos cobrindo o corpo, com apenas as botas nos estribos altos visíveis e o rosto em sombra
- Cena sem local ou momento identificável: não indica a que travessia se refere (o livro tem Nazgûl no Vau do Bruinen, no Anduin etc.)

**Induz ao proibido / contradiz o livro:**
- Risco de o gerador pintar olhos vermelhos brilhantes ou rostos descarnados sob os capuzes, pois o prompt só diz 'hoods hiding everything' sem fixar sombra vazia
- Risco de coroas, armadura de placas com espinhos ou bestas aladas pela falta de descrição positiva
- Risco de mais de nove cavaleiros ou de menos, pois 'nine' sozinho nem sempre é respeitado pelo gerador

**Sem ficha:** Anduin (Grande Rio) (fundo), Vau de Bruinen (Ford of Bruinen) (fundo)

Prompt original:
```
Nine riders in black cloaks on black horses crossing a wide river at night, seen from far away, hoods hiding everything; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Claude Lorrain: a file of nine riders crossing a wide shallow river at night, seen from far away, tiny against a vast dark landscape under a pale moon with drifting clouds. Each rider is a tall figure crouching in the saddle, wrapped in a long black cloak and deep black hood that falls over the horse's flanks, only the boots in high stirrups showing below; the hoods are filled with empty shadow, no face, no eyes, no glow, no crown, no jewels, no plate armour. Each rides a large, real, full-sized black horse, with ordinary horse anatomy, wading through silver moonlit water that ripples around their legs. Exactly nine riders, all mounted, no winged beasts. Cold blue-grey and black palette, mist over the far bank, no close-up of any face; no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I041 · passa (8/10)

A ficha de Radagast é atendida: mago velho de vestes castanho-terra, aves ao redor, a cavalo (TA 3018) rumo a uma floresta (borda de Mirkwood), barba curta e rosto não visível. Nada de filme (trenó, ninho no chapéu, ouriço). A floresta ao fundo é genérica e não nomeada, então não exige ficha. O prompt pode ficar como está.

## Cena I042 · corrigir (7/10)

O prompt acerta o essencial de Orthanc (quatro pilares fundidos, quatro chifres, pedra negra brilhante) e de Gandalf Cinzento (chapéu azul, capa cinza, cachecol prateado, de costas), e rejeita o design do filme. Falta ancorar a cena em 3018 (Gandalf prisioneiro no topo, onde Saruman observava as estrelas), descrever a plataforma polida entre os chifres e o anel de Isengard como muralha circular de rocha com vapor colorido saindo de poços com cúpulas, em vez de fornalhas abertas.

**Falta do obrigatório:**
- Gandalf: botas pretas enormes e sobrancelhas espessas saindo além da aba (pouco visível de costas, mas o cachecol e a barba estão ok)
- Orthanc: faces facetadas com arestas vivas e brilho de pedra molhada
- Orthanc: plataforma estreita de pedra polida com sinais estranhos entre os chifres, onde Gandalf deve estar de pé
- Isengard: muralha circular de rocha negra com um único arco ao sul, saindo do flanco da montanha
- Isengard: colunas ligadas por correntes, vapor vermelho/azul/verde saindo de poços com cúpulas de pedra

**Induz ao proibido / contradiz o livro:**
- Cena de Gandalf preso no topo de Orthanc em 3018 não é descrita como tal; é preciso ser coerente: Gandalf cinzento só até Moria, então a cena tem de ser em 3018 (prisão)
- Fornalhas e fogos descritos como 'pits and forges glowing' podem induzir poços abertos à la filme; no livro os poços são subterrâneos, com cúpulas de pedra e vapor colorido
- Falta dizer que a planície é nua, sem vegetação (3018), para não vir planície verde

Prompt original:
```
Gandalf the Grey, an old wizard in a grey cloak with a tall pointed blue hat and a silver scarf, long grey beard, staff, seen small and from behind, face not visible, a tiny figure standing alone on the windy summit of Orthanc, a tall tower of gleaming black stone made of four mighty fused piers rising from a rocky ring, with four sharp horn-like pinnacles at the summit (not a smooth prism, not a spiky film tower), under stars, red fires of pits and forges glowing in the ring of Isengard far below; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gandalf the Grey, an old wizard seen small and from behind, face not visible, in a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard blowing in the wind, leaning on a plain staff, a tiny lone figure standing on a narrow floor of polished dark stone engraved with strange signs, set between four sharp horn-like pinnacles at the summit of Orthanc; the tower is made of black, hard stone gleaming as if wet, four mighty many-sided piers welded into one body with sharp freshly chiselled edges, opening near the top into four spear-pointed horns (not a smooth prism, not a spiky film tower), rising about five hundred feet above the plain; night sky full of stars; far below, the vast shallow bowl-shaped plain of Isengard, bare of any green or tree, encircled by a great ring-wall of black rock like towering cliffs springing from the mountain-side, with a single great arch in the southern wall; paved dark roads and long lines of pillars of marble, copper and iron joined by heavy chains converge on the tower; stone-domed vents and pits breathe plumes of vapour lit from beneath in red, blue and venomous green, with dim red glows; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I043 · bloqueio (5/10)

A ficha gwaihir exige águia natural em tons de águia-real, gigantesca, sem arreios nem cores fantasiosas; o prompt só diz "Great Eagles", o que o gerador não sabe descrever. Os lobos e orcs não têm ficha e são o centro da cena (a reunião dos Wargs e orcs de Hobbit cap. 6/cap. 17 vem da minha memória do livro), mas como são massa genérica no vale, corrijo para lobos comuns e fogueiras sem cravar detalhes de filme. Os lobos e orcs são centrais, mas não são entidades nomeadas com ficha obrigatória; a cena fica fiel se mantidos genéricos, sem nomear Wargs.

**Falta do obrigatório:**
- Águia de aparência natural e gigantesca, descrita visualmente (tons de águia-real marrom/dourado, muito maior que um homem)
- Escala: águia bem maior que o passageiro, não uma águia comum
- Contexto canônico identificável: a cena não diz qual episódio é (Reunião dos Wargs e orcs na Hobbit cap. 6, Batalha dos Cinco Exércitos, etc.)

**Induz ao proibido / contradiz o livro:**
- "Great Eagles" sem descrição pode virar águia de tamanho comum ou de cores fantasiosas
- Fogueiras vermelhas de exércitos de orcs com lobos de tarde/noite sem ancoragem pode sugerir cena de filme (Wargs como hienas gigantes, orcs com armaduras de filme)
- Prompt não proíbe sela/arreios nem cores fantasiosas

**Sem ficha:** lobos (Wargs) e exércitos de orcs reunidos nos vales, Montanhas Nebulosas (fundo)

Prompt original:
```
Great Eagles soaring over the grey mountains, and in the valleys far below packs of wolves gathering and the red campfires of orc armies; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the manner of Bierstadt and Thomas Cole: two huge Great Eagles of Middle-earth soaring high over bleak grey mountain peaks at dusk, each far larger than a man, with natural golden-brown wild-eagle plumage, broad dark-tipped wings, hooked beaks, no saddles, no harness, no bridles, no glowing or colored feathers, only two wings each, no dragon or griffin traits. Far below in the shadowed valleys, dark packs of large grey wolves gathering and small red campfires of orc bands scattered between the rocks, tiny distant figures only, crude dark clothing, no film-style armor. Dramatic clouds and warm last light on the eagles' wings, cold blue shadow in the valleys. No close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I044 · corrigir (6/10)

A cena de resgate (noite de lua, Gwaihir, Gandalf no topo de Orthanc, ainda o Cinzento) é fiel ao livro, e Orthanc já traz os quatro pilares fundidos, os quatro chifres e a pedra negra brilhante, como pede a ficha. O que falta é descrever Gandalf pelos traços do livro, a plataforma estreita entre os chifres, a fumaça e a muralha de Isengard por baixo, e ajustar a pose: a águia chega em voo, em vez de pousar ao lado do mago.

**Falta do obrigatório:**
- Gandalf (ficha gandalf): faltam barba branca longa, capa cinza longa, cachecol prateado, sobrancelhas espessas, cajado e botas; só aparece como "small grey-cloaked wizard" com chapéu azul
- Orthanc: faltam a plataforma estreita de pedra polida com sinais estranhos entre os chifres, a aparência de pedra brilhante "como molhada" com faces facetadas de arestas vivas e as janelas altas e fundas
- Isengard (ficha gwaihir/isengard): falta a fumaça e o vapor de Isengard por baixo, e o anel de muralha circular de rocha negra ao redor da torre
- Gwaihir: falta o tamanho gigantesco explícito em relação ao passageiro (águia capaz de carregar um homem) e a descrição de Gandalf de pé no pináculo, não ao lado da águia no mesmo ponto

**Induz ao proibido / contradiz o livro:**
- "lands on the summit" com o mago "beside" a águia sugere uma águia pousada na plataforma estreita entre os chifres; a ficha de Orthanc a descreve como espaço estreito, então a escala é incoerente. Convém mostrar a águia chegando em voo ou pairando sobre o topo com Gandalf de pé na plataforma
- "rising from a rocky ring" é vago e pode virar um pedestal ou uma torre isolada, sem a muralha circular de Isengard e a planície em forma de tigela
- "small grey-cloaked wizard" sem barba, cajado e demais traços deixa o gerador livre para criar um figurino de filme

Prompt original:
```
Under a full moon, a Great Eagle of the North, a gigantic real eagle with brown and golden plumage, two wings and two taloned legs only (not a griffin) lands on the summit of Orthanc, a tall tower of gleaming black stone made of four mighty fused piers rising from a rocky ring, with four sharp horn-like pinnacles at the summit (not a smooth prism, not a spiky film tower) beside a small grey-cloaked wizard with a pointed blue hat; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Under a full moon at night, a gigantic Great Eagle of the North with natural golden-brown golden-eagle plumage, exactly two wings and two taloned legs only (not a griffin, no saddle, no harness, no glowing feathers), huge enough to carry a grown man in its claws, sweeps in on vast outspread wings above the summit of Orthanc. Orthanc is a tall tower of black, hard, gleaming stone that looks wet in the moonlight, made of four mighty many-sided piers welded into one shaft with sharp chiselled edges and many deep narrow high windows like little eyes; near the top the four piers open into four gaping horn-like pinnacles sharp as spear points (not a smooth cylinder, not a single prism, not a spiky film tower), and between the horns lies a narrow floor of polished stone carved with strange signs. On that narrow platform stands a lone old wizard seen small and from behind or in profile, wearing a tall pointed blue hat with a brim, a long grey cloak, a silver scarf, a long white beard blowing in the wind, and leaning on a plain wooden staff. Far below, the great ring-wall of dark rock of Isengard encloses a bowl-shaped plain of dark paving, rows of pillars and stone-domed pits, with plumes of smoke and vapour rising and faintly lit red and green from beneath, and no green trees inside. No close-up of any face; romantic 19th-century oil painting in the style of Thomas Cole and Bierstadt, dramatic moonlight, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I045 · corrigir (6/10)

A ficha gwaihir pede águia de aparência natural (marrom/dourada, duas asas), noite de lua e Gandalf ainda Cinzento; o prompt acerta nisso e na proibição de grifo. Falta escala (águia muito maior que um homem), ausência de arreios e, se for o resgate de Orthanc, a torre e a fumaça de Isengard. A pose 'nas costas' é permitida como livre, mas o texto fala em garras, então é melhor carregar nas garras.

**Falta do obrigatório:**
- Águia gigantesca em escala: o prompt diz só 'gigantic', sem deixar claro que o passageiro é um homem adulto carregado pelas garras ou costas e que a águia é muito maior que ele
- Se a cena é o resgate de Orthanc: Orthanc (torre de pedra negra com pináculo) e fumaça de Isengard por baixo, não descritos
- Passageiro identificado como Gandalf, o Cinzento, em manto cinza (é só 'small grey-cloaked figure')

**Induz ao proibido / contradiz o livro:**
- 'small grey-cloaked figure on its back' sugere o passageiro pequeno e montado como cavaleiro, quando o texto fala em 'claw' (garras) e a águia precisa ser bem maior que um homem
- Sem indicar ausência de sela, rédeas e arreios, o gerador pode inventar arreios
- Risco de ambiguidade: 'moonlit clouds' sem Orthanc não ancora a cena no resgate de 3018

Prompt original:
```
a Great Eagle of the North, a gigantic real eagle with brown and golden plumage, two wings and two taloned legs only (not a griffin) flying through moonlit clouds with a small grey-cloaked figure on its back, seen from behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
a colossal Great Eagle of the North, a real eagle of natural appearance with brown and golden golden-eagle plumage, with exactly two wings and two taloned legs only (not a griffin, no dragon traits), far larger than a man, its wingspan several times the height of a man, flying at night under a bright full moon over silver-lit clouds; in its great talons it carries an old man in a plain grey cloak and grey pointed hat, small against the bird, seen from behind and far away so no face is visible; no saddle, no reins, no harness; below, a tall black pinnacle of smooth dark stone, a lone tower rising from a ring-shaped valley with thin smoke drifting from the vale; romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, dramatic moonlight, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I046 · corrigir (6/10)

As fichas confirmam o essencial: pedra negra, quatro pilares fundidos e quatro chifres, sob a lua. Mas a cena do topo vazio com uma pena não corresponde ao livro (FotR II.2: Gwaihir encontra Gandalf de pé no pináculo, numa noite de lua). Faltam também a plataforma, a porta com os 27 degraus e a fumaça de Isengard. Corrigi para o resgate fiel, com Gandalf pequeno e de costas, como a bíblia visual pede.

**Falta do obrigatório:**
- pedra negra brilhante como molhada, com faces facetadas e arestas vivas
- plataforma estreita de pedra polida com sinais estranhos entre os chifres
- porta alta no lado leste com 27 degraus e janela com balcão de grades de ferro
- janelas altas e fundas como pequenos olhos
- a torre no centro do anel de Isengard, com a fumaça de Isengard por baixo
- pontas dos chifres afiadas como pontas de lança

**Induz ao proibido / contradiz o livro:**
- "empty summit" com só uma pena contradiz o resgate de Orthanc da ficha gwaihir: Gandalf deveria estar de pé no topo, em cinza, e a águia chegando
- "gleaming black stone" sem a descrição da superfície facetada, como se molhada, pode virar uma torre lisa
- "rising from a rocky ring" é impreciso: o anel é de Isengard, e a torre deve ficar no seu centro

Prompt original:
```
The empty summit of Orthanc, a tall tower of gleaming black stone made of four mighty fused piers rising from a rocky ring, with four sharp horn-like pinnacles at the summit (not a smooth prism, not a spiky film tower) under the moon, a single great brown eagle feather drifting down through the air; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A moonlit night over Isengard: the tower of Orthanc rises alone from the centre of a great ring of rock, a tall tower of black, hard stone that gleams as if wet, made of four mighty many-sided piers welded into one body, with sharp chiselled edges on every facet. Near the summit the four piers open into four gaping horn-like pinnacles, sharp as spear points, with a narrow floor of polished stone between them. On this platform stands a tiny figure of Gandalf the Grey, seen small and from behind, in a grey cloak and pointed grey hat, with a long staff, looking up. Deep, narrow windows like little eyes pierce the walls, and on the east side a great high door at the angle of two piers sits atop a flight of broad black stairs. Smoke and vapour from the pits of Isengard drift far below in the pale moonlight. A huge Great Eagle of natural golden-brown plumage, like a real golden eagle but enormous and big enough to carry a man, glides in on wide wings out of the moonlit sky. No saddle, no harness. No close-up of any face; romantic 19th-century oil painting, dramatic moonlight, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I047 · passa (8/10)

Os dois magos de azul-mar ("two clad in sea-blue", UT) correspondem aos Ithryn Luin, que na ficha "passed into the East with Curunír" e nunca voltaram, então ir para o leste é coerente. Nada induz ao proibido: sem armaduras, cetros ou azul-elétrico, e os rostos não aparecem. Dois pontos são livres, não proibidos: o "deserto" é invenção do prompt (o livro não descreve onde os Azuis foram), e o deserto vasto é só fundo genérico, sem ficha. Acrescentei no prompt corrigido detalhes de velhice e cajados para reforçar "homens idosos" e evitar visual de jogo ou filme, mas a versão original já passa.

**Sem ficha:** Rhûn / Leste (deserto oriental) (fundo)

## Cena I048 · corrigir (4/10)

A águia de aparência natural e as duas asas estão corretas (ficha gwaihir), mas a figura de branco contradiz o resgate em Zirakzigil, onde Gandalf estava nu e sem chapéu. Faltam o mar de nuvens abaixo, o sol forte, as ruínas da torre no cume e a escala gigantesca da águia. O trecho 'Great Eagle of the North' é aceitável, mas a cena deve mostrar Gwaihir levando Gandalf nas garras.

**Falta do obrigatório:**
- Gandalf nu/sem manto e sem chapéu ao ser levado (ficha zirakzigil)
- Pico de Celebdil com neve acima de um mar de nuvens, sol forte em cima e tudo embaixo envolto em nuvem
- Resquícios da Torre de Durin em pó, janela sumida, escada obstruída
- Águia gigantesca, muito maior que o passageiro, com o passageiro nas garras
- Gandalf descrito como velho de cabelo e barba brancos, magro e leve

**Induz ao proibido / contradiz o livro:**
- Figura em vestes brancas no resgate de Zirakzigil: o texto diz 'Naked I was sent back'; o branco só vem depois
- Céu claro sem nuvens abaixo contradiz o cenário 'all below was wrapped in cloud'
- Águia sem indicação de escala pode virar águia pouco maior que o passageiro
- Lacuna: nada indica o pico como Zirakzigil, e o gerador pode criar qualquer pico nevado

Prompt original:
```
a Great Eagle of the North, a gigantic real eagle with brown and golden plumage, two wings and two taloned legs only (not a griffin) carrying a small figure in white robes away from a snowy jagged mountain peak, under a clear sky; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gwaihir the Windlord, a gigantic real eagle with brown and golden plumage, two wings and two taloned legs only (not a griffin), many times larger than a man, rising on vast outspread wings from the summit of Celebdil, a lone snow-covered and ice-glazed mountain pinnacle high above a sea of cloud that hides the whole world below; in the eagle's talons hangs a small, frail, old man, naked of hat and cloak, wrapped only in a pale wisp of mist, with thin white hair and a white beard blowing in the wind, seen small and from a distance, light as a feather; on the summit behind them lie the shattered remains of a tower carved in living rock, crumbled to dust and broken burned stone, the window gone, the stair choked with rubble, wisps of steam and smoke still rising; the sun shines fiercely and high in a clear sky above the clouds, with no sunset and no forest or river; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I049 · corrigir (5/10)

A cena é a de RotK VI.4, com Gwaihir, Landroval e Meneldor resgatando Frodo e Sam do Orodruin, e o número de três águias está certo. Mas a ficha do Orodruin exige cone largo sobre cinza, cume em fumaça, rios de lava saindo dos flancos e estrada em espiral com a porta escura, e a dos hobbits exige pés peludos, roupas rasgadas, Frodo com a mão ferida e Sam ao lado. O prompt não descreve nada disso. Corrijo também a posição: no livro eles estão numa pequena colina (Sam e Frodo em um morro de cinza) e a montanha está em erupção ao fundo.

**Falta do obrigatório:**
- Orodruin descrito: cone vulcânico alto e largo sobre planície de cinza, cume envolto em fumaça e nuvem, estrada em espiral e porta escura na encosta
- Águias gigantescas, de plumagem de águia-real (marrom/dourado), com escala imensa em relação aos hobbits
- Hobbits: pés descalços e peludos, roupas rasgadas, magros e sujos de cinzas; Frodo com a mão ferida (dedo perdido); Sam ao lado, de mãos dadas ou carregando-o
- Cena identificável: Gwaihir, Landroval e Meneldor juntos (três águias)

**Induz ao proibido / contradiz o livro:**
- O prompt diz só "erupting volcano with rivers of fire" sem cone, cinzas e fumaça; o gerador pode criar um vulcão genérico, pico pontiagudo ou lava dourada
- Os hobbits "deitados entre as cinzas" sem a mão ferida de Frodo nem Sam junto dele; o livro diz "two small dark figures, forlorn, hand in hand upon a little hill"
- Sem descrição das águias, risco de penas fantasiosas ou águia pequena

**Sem ficha:** Landroval (fundo), Meneldor (fundo), Gorgoroth (fundo)

Prompt original:
```
Three Great Eagles flying over an erupting volcano with rivers of fire; on a rocky slope two tiny small figures (hobbits) lie amid the ash, seen from very far away; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, dramatic and sombre: at the foreground a low ashen hillock in the grey plain of Gorgoroth, where two tiny small hobbit figures, thin, filthy with ash, in torn dark clothes, with bare large hairy feet, lie hand in hand, one of them with a bandaged wounded hand missing a finger, the other beside him keeping hold of him; seen from very far away, small and forlorn, no face visible, no beards. Behind them rises Mount Doom, a huge broad ashen volcanic cone on a plain of ash, its reeking summit swathed in heavy smoke and cloud, rivers of molten red-orange rock pouring from chasms in its sides, a spiral road winding up its slope toward a small dark doorway high on the cone; no narrow stone bridge over a lava sea, no snow, no alpine peak, no vegetation. Three vast Great Eagles with natural golden-brown eagle plumage, enormous wingspan, no saddle or harness, no fantastical colours, swoop down through the smoke-lit sky toward the two figures, dwarfing them. Smoky red light from the lava against dark ash-grey clouds, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I050 · corrigir (6/10)

A ficha de Rhosgobel diz que o livro não descreve a casa (arquitetura livre) e pede a casa vazia em TA 3018, borda de floresta com o vale do Anduin por perto. O prompt acerta no vazio, na casa simples e nas aves, mas não ancora a borda oeste com terras abertas e não descreve a floresta como orla. Faltam também a descrição visual do abandono e o cuidado para não evocar a casa do filme (árvore no telhado, musgo, bichos).

**Falta do obrigatório:**
- Borda (eaves) da floresta densa, lado oeste, com terras abertas do vale do Anduin por perto; o prompt diz "edge of a dark forest", mas não mostra campo aberto ao oeste
- Casa vazia pós-Conselho (TA 3018) está só sugerida (sem fumaça, sem pegadas); falta marcar o abandono de forma visível

**Induz ao proibido / contradiz o livro:**
- "dark forest" com a casa encostada nela pode sugerir Rhosgobel no coração escuro da floresta, e o texto diz "borders"
- "a few birds on the fence" não é proibido, mas sem contexto a cena pode virar o clima de bichos de estimação do filme; manter as aves discretas

Prompt original:
```
Rhosgobel in winter: the simple low wooden house at the edge of a dark forest, covered in snow, no smoke from the chimney, no footprints, only a few birds on the fence; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Rhosgobel in winter, the abandoned home of Radagast: a simple low timber house with a steep thatched roof, sitting alone at the western edge of a great dark forest, where the first bare trunks and dark pines of the forest's eaves rise behind it; to the west and in front of the house lie open snow-covered meadows sloping gently down toward the distant, pale valley of a wide river under a cold grey-lilac winter sky. The house is clearly empty and long untended: unlit windows with shutters closed, snow heaped undisturbed on the roof and doorstep, no smoke from the chimney, no footprints anywhere, a small kitchen garden of herbs buried under unbroken snow, a low wattle fence with only two or three small birds perched on it. No tree growing through the roof, no moss-covered interior, no pets, no spiders, no tower. Small, quiet, melancholy composition, soft diffuse winter light; no close-up of any face; romantic 19th-century oil painting in the manner of Caspar David Friedrich and Thomas Cole, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I051 · corrigir (7/10)

Acertos: vestes castanho-terra, aves, barba curta (livre), figura pequena e de costas, sem rosto, conforme a ficha radagast. Erro: a ficha manda a cavalo em cena de viagem, e o prompt o põe a pé; falta também a borda de floresta de Mirkwood (o livro o situa perto de Rhosgobel, nas bordas sul de Mirkwood; a estação outonal é livre, pois o livro não crava).

**Falta do obrigatório:**
- Em cena de viagem (TA 3018) a ficha exige que Radagast vá a cavalo; o prompt o mostra a pé
- Cenário de borda de floresta (Mirkwood/Grand'Peur): o prompt diz só "vast wild autumn forest", sem borda de floresta nem ervas ou mata

**Induz ao proibido / contradiz o livro:**
- Radagast caminhando sozinho a pé contradiz a ficha ("a cavalo, não a pé")
- Texto redundante e repetido ("birds near him" e "birds around him", "seen from behind" duas vezes), sem risco de filme mas confuso para o gerador

Prompt original:
```
Radagast the Brown, an old wizard in earth-brown robes and a brown hood, short brown beard, wooden staff, birds near him, seen small and from behind or in hooded profile, face not visible, a tiny figure far away walking alone into a vast wild autumn forest, birds around him, seen from behind; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A tiny distant figure of Radagast the Brown, an old man-shaped wizard in earthen-brown robes and a brown hood, short brown beard, carrying a plain wooden staff, riding a grazing-pace horse along a narrow track at the edge of a vast ancient wild forest in autumn, seen small and from behind, face not visible, a few ordinary birds (thrushes and sparrows) fluttering around him and perching on the saddle, tall dark trees with russet and golden leaves at the forest border, low golden light, grasses and wild herbs along the path; no close-up of any face; romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, no text, no letters, no frame, no blood, generic anonymous figure with no film or actor likeness
```
