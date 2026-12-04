# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/002-radagast/cenas.json` · canal `lotr-fr` · 34 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-sonnet-5-5` (API) · custo US$ 0.492 · 04/12/2026 17:51 · `tools/lore_check.py prompts`
- Resultado: passa 11 · corrigir 10 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Anduin (o rio largo no vale distante), Anduin (rio/vale), Ard-galen, Ard-galen (Anfauglith), Ard-galen / Anfauglith, Beleriand, Carcharoth, Gorgoroth, Mirkwood (borda sul da floresta, aqui só sugerida como "vast ancient wild forest"), Orcs (bandos de orcs / Goblins das Montanhas Nebulosas), Sammath Naur, Vau do Bruinen (Ford of Bruinen), Wargs (lobos de Wargs das Montanhas Nebulosas)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I031 | 8 | passa | angband, thangorodrim, thorondor | — |
| I032 | 5 | corrigir | angband, beren, luthien, morgoth, thangorodrim | Luthien: sem o vestido azul e o manto de flores douradas, mas aqui ela está disfarçada, então o disfarce precisa ficar claro e a cena precisa justificar o traje; ela deve ser mostrada como elfa de beleza radiante, olhos cinzentos (de costas/perfil) e cabelo escuro como as sombras do crepúsculo; Beren: rosto marcado pelo sofrimento e cansaço (apenas sugerido, sem close); Angband: portão guardado, com fogo e ferro; ambiente de ferro/escuridão e o aspecto de entrada num túnel sob as Montanhas de Ferro; Thangorodrim: precipício/rochedo na face e planície devastada (Ard-galen) à frente; Carcharoth: descrito apenas como 'monstrous wolf' sem os atributos canônicos (imenso lobo de pelagem escura, presas, fogo/ira na soleira); sem ficha, mas é elemento de fundo; Thangorodrim descrito como 'mountains of slag and ash' abaixo do portão e três picos acima: correto em geral, mas sem 'ash and slag' nos próprios picos, o gerador tende a fazer vulcões cônicos ou neve; Luthien com 'bat-like shadowy robe' pode virar asas de morcego/demônio ou fada; no livro é uma 'dark robe' do cabelo e o disfarce de morcego (bat-fell de Thuringwethil) é tirado ao ser revelada no portão; Coerência de cena: no livro Beren e Lúthien saem de Angband com o Silmaril e Carcharoth já na soleira; Beren cai e perde a mão; Lúthien não 'ajoelha à distância' numa cena de noite vazia com o lobo apenas uma sombra; Carcharoth está em pessoa, em fúria, na soleira, e não como mera sombra; Detalhe de 'no wound visible' e 'right arm hidden' contradiz parcialmente a ficha, que pede ferimento sugerido (manga rasgada, braço sob a capa, mão fora de quadro): sem sangue, mas deve sugerir a perda da mão; Ausência do Silmaril: a cena é de fuga com o Silmaril; sem ele ou sem luz branca cintilante o episódio fica sem sentido, mas o Silmaril não deve estar nas mãos de Lúthien nem brilhar como troféu |
| I033 | 8 | passa | huan | — |
| I034 | 5 | corrigir | angband, beren, gwaihir, luthien, thangorodrim, thorondor | Beren: Silmaril e mão direita ausente/ferimento apenas sugerido (manga rasgada, braço sob a capa); aspecto cansado e marcado, cabelo escuro; sem orelha pontuda; Lúthien: vestido azul como o céu e manto bordado de flores douradas, ou o disfarce de morcego já descartado; olhos cinzentos; cabelo escuro; Angband: portão como grande entrada em túnel sob as montanhas, de ferro, guardada por orcs; planície devastada (Ard-galen); Thangorodrim: picos de cinza e escória, com fumaça densa e céu escurecido ao norte; rochedo na face; Thorondor: envergadura enorme (30 braças), escala colossal frente às figuras minúsculas; Lúthien com apenas "dark cloak" e sem azul/flores douradas (ficha: roupas brancas/genéricas proibidas; traje padrão azul + manto de flores douradas); "black gates" sem descrição pode virar portão gótico ou castelo ao ar livre; Beren "worn traveller's cloak" e "motionless" sem sugestão da mão perdida nem do Silmaril; "lightning and fire below" pode virar lava vermelha escorrendo como cenário padrão (proibido na ficha de Thangorodrim); "colossal real eagle" pode ser lido como águia do tamanho de uma águia comum; falta enfatizar a escala (30 braças); "two other Great Eagles": o livro diz que Thorondor veio com seus vassalos (Gwaihir e Landroval, citados na ficha, são da Terceira Era) e não os nomeia, então não devem ser tratados como Gwaihir |
| I035 | 9 | passa | gwaihir | — |
| I036 | 8 | passa | mirkwood, radagast, rhosgobel | — |
| I037 | 7 | corrigir | saroumane | Rosto longo, testa alta e olhos escuros e profundos (era 3018–3019): o rosto está oculto, o que é aceitável pelo estilo do canal, mas a silhueta de perfil não descreve a testa alta nem o rosto longo; Indicação temporal da cena: sem ela, as vestes de muitas cores ficam sem justificativa (só valem a partir de 3018); a plateia de homens num salão com tochas sugere o discurso em Isengard em 3018–3019, mas o prompt não diz isso; Salão de pedra iluminado por tochas com multidão de homens: o livro não registra Saruman discursando assim; a cena pode ser lida como invenção do filme (Uruk-hai em Isengard) ou como cena sem justificativa temporal; Túnica que 'parece branca à primeira vista': correto, mas sem insistir em muitas cores o gerador tende ao branco liso do filme; cabelo 'longo' com barba omitida pode cair no figurino do filme (barba longa bifurcada); 'Simple wooden staff' está livre, mas o cajado não pode estar inteiro depois do balcão de Orthanc em 3019; a cena precisa ficar antes disso |
| I038 | 8 | passa | radagast | — |
| I039 | 5 | corrigir | bree, gandalf, radagast | Bree: casas de pedra (o prompt diz tijolo e enxaimel), voltadas para oeste, e o grande portão onde a Estrada atravessa a sebe; Bree: terreno em volta com campos e bosque domesticado, poucas milhas de extensão; Gandalf: cena de Bree em TA 3018 é do Cinzento, mas o cavalo e o contexto precisam coerência de época (Radagast é encontrado sentado ao lado da estrada, a cavalo); Bree com casas de tijolo e madeira (enxaimel genérico): a ficha exige casas de pedra; Cena contradiz o livro: Gandalf e Radagast não se encontram juntos perto de Bree. Gandalf diz no Conselho que Radagast o esperava à beira da estrada, mas Gandalf chega a Bree só a partir do encontro e o Radagast está sozinho; a cena de os dois lado a lado é invenção; Radagast com 'chapéu marrom' é livre, mas 'songbird empoleirado no cajado' tudo bem; nada proibido de filme no rosto |
| I040 | 7 | corrigir | nazgul | Nove Nazgûl cruzando um rio juntos, à noite, sem contexto: o livro (FotR I.12) mostra os Cavaleiros no Vau do Bruinen de dia, ao amanhecer, ao fim da perseguição, e não em fila noturna e silenciosa. Além disso, a cena não especifica qual episódio é. Se é o Vau, os Nove avançam juntos, mas o rio é rápido e pedregoso, não 'wide shallow' calmo.; Cena não declara qual passagem do cânone representa; o Vau é o único cruzamento de rio em grupo dos Nove nos livros, e ali não eram noturnos nem em fila serena. |
| I041 | 6 | corrigir | mirkwood, radagast | Mirkwood não descrita visualmente: troncos enormes e retorcidos, hera, líquen, folhas escuras, copa escura com luz esverdeada fraca, aparência de muralha negra e ameaçadora; Estações/luz de viagem da Terceira Era tardia: floresta não pode parecer clara ou ensolarada; 'distant forest' sem descrição pode gerar floresta verde-viva e ensolarada, ou a floresta branco-acinzentada do filme (ficha mirkwood); 'Short brown beard' e 'birds near him' são livres, mas o cavalo é obrigatório e está ok; nada proibido em Radagast, apenas 'brown hood' sem chapéu com ninho está ok |
| I042 | 9 | passa | gandalf, isengard, orthanc | — |
| I043 | 8 | passa | gwaihir | — |
| I044 | 8 | passa | gandalf, gwaihir, isengard, orthanc | — |
| I045 | 5 | corrigir | gandalf, gwaihir, isengard, orthanc | Orthanc: pedra negra brilhante 'como molhada' com faces facetadas e arestas vivas; Orthanc: quatro pilares fundidos num só corpo que se abrem em quatro chifres pontiagudos perto do topo, com plataforma entre eles; Isengard: muralha circular de rocha negra com um único portão em arco ao sul, planície em forma de tigela rasa, Orthanc no centro; Isengard: fumaça e vapor subindo dos poços/respiradouros, colunas de pedra e metal ligadas por correntes; Gandalf: chapéu pontudo azul (não cinza) e cajado, barba branca longa; 'tall black pinnacle of smooth dark stone' induz torre lisa, esguia, sem os quatro pilares e os quatro chifres (proibido na ficha de Orthanc); 'old man in a plain grey cloak and grey pointed hat' crava chapéu cinza, figurino de filme (ficha de Gandalf: o chapéu é azul); Gandalf já carregado nas garras sobre a torre sugere que ele foi pego em voo e descreve mal o resgate: o livro diz que Gandalf estava de pé no topo e a águia o levou ('he bore me away'); a cena de voo após o resgate é aceitável, mas a torre precisa ser Orthanc reconhecível; 'lone tower rising from a ring-shaped valley' não mostra a muralha circular única de Isengard nem a planície em tigela |
| I046 | 6 | corrigir | gandalf, gwaihir, isengard, orthanc | Gandalf: chapéu azul (o prompt diz cinza), cachecol prateado, barba branca longa, botas pretas; Isengard: muralha circular de rocha negra saindo do flanco da montanha, alta como penhascos, com planície em forma de tigela (o prompt só diz 'ring of rock'); sem nada verde dentro; colunas de mármore, cobre e ferro ligadas por correntes; vapor vermelho/azul/verde à noite; Orthanc: os sinais estranhos no piso polido e a janela com balcão de grades de ferro acima da porta; o número de degraus (27) é opcional; Gwaihir: Gandalf deve estar de pé no pináculo e a águia deve chegar como mensageira (já está de pé, mas a águia precisa ser descrita como enorme em relação a ele); Chapéu cinza pontudo no Gandalf Cinzento: o chapéu do livro é azul (figurino de Jackson); Fumaça apenas 'pálida': a ficha de Isengard pede vapor iluminado por baixo em vermelho/azul/verde à noite, e fumaça sem a muralha-tigela e as colunas deixa Isengard genérica |
| I047 | 8 | passa | istari | — |
| I048 | 8 | corrigir | gandalf, gwaihir, zirakzigil | Gandalf (ficha gandalf) está só como 'old man' anônimo: falta a descrição de que é o mago resgatado, sem chapéu e sem manto, com cabelo e barba brancos (já presente), sem vestes brancas; Torre de Durin descrita como 'carved in living rock' mas sem a janela 'in the snow' e o pequeno terraço vertiginoso (a janela aparece só como 'gone'); Sinais da batalha: fumaça e vapor já aparecem, mas faltam gelo caído e o flanco do monte rachado pela queda do Balrog; 'wrapped only in a pale wisp of mist' pode ser lido como veste branca, o que contradiz o 'naked' e a proibição de Gandalf de branco no resgate; a névoa pálida pode virar manto branco; 'small, frail, old man' sem cajado/chapéu pode parecer um velho qualquer; não é proibido, mas a ficha pede Gandalf nu, sem chapéu; 'many times larger than a man': a ficha pede águia gigantesca, o que está certo; sem problema aqui |
| I049 | 8 | corrigir | gwaihir, hobbits, orodruin | Gwaihir, Landroval e Meneldor juntos: o prompt tem três águias, mas não deixa claro que são esses três nem que a mais à frente é Gwaihir; Erupção/atividade da montanha: o cone deve estar com fogo reduzido ou em erupção, com rios de lava nos flancos (já presente); Sam deve ser claramente quem carrega ou segura Frodo; 'lie hand in hand' funciona, mas a ficha reforça a mão ferida com o dedo perdido (presente); Hobbits 'with bare large hairy feet' está certo, mas o prompt não diz que são de altura de criança nem que têm feições bondosas e arredondadas; sem isso o gerador pode produzir figuras de proporção humana magra ou anões; Três águias 'swoop down … toward the two figures, dwarfing them': tudo bem, mas 'vast' sem 'natural eagle proportions' pode induzir grifo; vale reforçar duas asas e anatomia de águia-real; Cena de dia/noite não definida: o livro (RotK VI.4) mostra os hobbits em Orodruin com céu escurecido pelo fumo e o sol ainda velado, sem noite de lua; a luz 'smoky red' está ok |
| I050 | 8 | passa | mirkwood, radagast, rhosgobel | — |
| I051 | 8 | passa | radagast | — |

## Cena I031 · passa (8/10)

Thorondor aparece como águia-real gigante, sem sela nem elmo e com envergadura muito maior que os portões (ficha thorondor). Angband é um grande túnel com portões de ferro sob as montanhas, diante de planície devastada, sem torres góticas (ficha angband). Thangorodrim tem três picos negros de cinza e escória, fumaça densa, céu setentrional escurecido, sem neve nem lava nem cone único (ficha thangorodrim). A planície de Ard-galen está descrita na ficha de Angband, então não precisa de ficha própria. O prompt vale para a Primeira Era e não mostra nenhum elemento de filme.

**Sem ficha:** Ard-galen (Anfauglith) (fundo)

## Cena I032 · corrigir (5/10)

O prompt acerta Thangorodrim (três picos, fumaça, céu do norte), a planície devastada, o Beren mortal de orelhas redondas e a ausência de rostos e sangue. Falha em deixar Lúthien como elfa de cabelo escuro de sombra e disfarce de morcego claramente distinto de asas de demônio, em fazer Carcharoth uma presença física na soleira em vez de só uma sombra, e em sugerir a mão perdida (manga rasgada, braço sob a capa, mão fora de quadro) e a luz do Silmaril fora da mão de Lúthien. A memória do livro cobre Carcharoth, que não tem ficha.

**Falta do obrigatório:**
- Luthien: sem o vestido azul e o manto de flores douradas, mas aqui ela está disfarçada, então o disfarce precisa ficar claro e a cena precisa justificar o traje; ela deve ser mostrada como elfa de beleza radiante, olhos cinzentos (de costas/perfil) e cabelo escuro como as sombras do crepúsculo
- Beren: rosto marcado pelo sofrimento e cansaço (apenas sugerido, sem close)
- Angband: portão guardado, com fogo e ferro; ambiente de ferro/escuridão e o aspecto de entrada num túnel sob as Montanhas de Ferro
- Thangorodrim: precipício/rochedo na face e planície devastada (Ard-galen) à frente
- Carcharoth: descrito apenas como 'monstrous wolf' sem os atributos canônicos (imenso lobo de pelagem escura, presas, fogo/ira na soleira); sem ficha, mas é elemento de fundo

**Induz ao proibido / contradiz o livro:**
- Thangorodrim descrito como 'mountains of slag and ash' abaixo do portão e três picos acima: correto em geral, mas sem 'ash and slag' nos próprios picos, o gerador tende a fazer vulcões cônicos ou neve
- Luthien com 'bat-like shadowy robe' pode virar asas de morcego/demônio ou fada; no livro é uma 'dark robe' do cabelo e o disfarce de morcego (bat-fell de Thuringwethil) é tirado ao ser revelada no portão
- Coerência de cena: no livro Beren e Lúthien saem de Angband com o Silmaril e Carcharoth já na soleira; Beren cai e perde a mão; Lúthien não 'ajoelha à distância' numa cena de noite vazia com o lobo apenas uma sombra; Carcharoth está em pessoa, em fúria, na soleira, e não como mera sombra
- Detalhe de 'no wound visible' e 'right arm hidden' contradiz parcialmente a ficha, que pede ferimento sugerido (manga rasgada, braço sob a capa, mão fora de quadro): sem sangue, mas deve sugerir a perda da mão
- Ausência do Silmaril: a cena é de fuga com o Silmaril; sem ele ou sem luz branca cintilante o episódio fica sem sentido, mas o Silmaril não deve estar nas mãos de Lúthien nem brilhar como troféu

**Sem ficha:** Carcharoth (fundo), Ard-galen (fundo)

Prompt original:
```
Romantic 19th-century oil painting, night scene seen from far away: two small figures at the edge of a blasted, ash-grey plain before a colossal iron gate set in a black tunnel mouth beneath mountains of slag and ash; above the gate rise three towering black peaks with thick dark smoke pouring from their tops against a foul, darkened northern sky, faint red firelight glowing from the gate. In the foreground a weary adult mortal man with dark brown hair, plain ragged hunter's clothes and a torn sleeve, lies fallen on the scorched ground, his right arm hidden under his cloak, hand out of frame, no wound visible, rounded human ears; beside him kneels a slender woman with long dark hair like shadows of twilight, wearing a dark, bat-like shadowy robe wrapped around her, seen from behind or in distant profile. Far behind them on the threshold of the gate, the huge shadow of a monstrous wolf lurks in the smoke. No close-up of any face, faces generic, no armor, no weapons, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, night scene seen from far away: at the edge of a blasted, ash-grey plain of scorched earth and filth stretching before a colossal black iron gate set in a vast tunnel mouth beneath the Iron Mountains, three towering black peaks of piled ash and slag rise above the gate, jagged and desolate with a sheer cliff face, thick dark smoke pouring from their tops against a foul, darkened northern sky, faint red firelight glowing from the gate. On the threshold of the gate stands a huge, monstrous wolf, larger than a horse, with shaggy blackish fur, bared fangs and a burning, furious glow in its eyes, only partly lit by the firelight. In the foreground a weary adult mortal man with dark brown hair, plain ragged hunter's clothes and a torn sleeve, lies fallen on the scorched ground, his right arm folded under his dark cloak with the hand out of frame, suffering and exhaustion in his posture, rounded human ears, no blood; beside him kneels a slender elf-maiden with long dark hair as dark as the shadows of twilight, wrapped in a heavy dark shadowy cloak made of her own hair, seen from behind or in distant profile; a soft pale white-silver glimmer of starlike light spills from the ground near the man's fallen hand, no jewel held in her hands. No close-up of any face, faces generic, no armor, no weapons, no horns, no demon wings, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I033 · passa (8/10)

A ficha de Huan pede cão enorme de aparência de lobo/mastim, sem asas, armadura, sela, coleira nem olhos brilhantes, e não é um lobo selvagem nem um cão pequeno. O prompt cumpre tudo isso. A pelagem arenosa/cinza é livre (padrão seguro da ficha). A cena dos animais passando notícia é livre, pois o livro não a descreve. Beleriand aparece só como cenário genérico, sem ficha, mas não é central. Um ponto de cuidado: o prompt não nomeia Huan, o que é correto para o gerador.

**Sem ficha:** Beleriand (fundo)

## Cena I034 · corrigir (5/10)

A cena é fiel ao cap. 19 do Silmarillion (Thorondor e suas águias erguem Beren e Lúthien aos céus diante de Angband sob Thangorodrim), mas o prompt não descreve o obrigatório visível: Angband, Thangorodrim e a roupa de Lúthien. Falta sugerir o ferimento de Beren sem sangue, e Thorondor precisa de escala colossal. Gwaihir só entra na lista por causa da menção às Grandes Águias; na cena são os vassalos anônimos de Thorondor. Sobre a nota: Silmaril e Carcharoth ficam livres de exigência, já que Beren perdeu o Silmaril na mordida e a cena é posterior (conferido na ficha de Beren).

**Falta do obrigatório:**
- Beren: Silmaril e mão direita ausente/ferimento apenas sugerido (manga rasgada, braço sob a capa); aspecto cansado e marcado, cabelo escuro; sem orelha pontuda
- Lúthien: vestido azul como o céu e manto bordado de flores douradas, ou o disfarce de morcego já descartado; olhos cinzentos; cabelo escuro
- Angband: portão como grande entrada em túnel sob as montanhas, de ferro, guardada por orcs; planície devastada (Ard-galen)
- Thangorodrim: picos de cinza e escória, com fumaça densa e céu escurecido ao norte; rochedo na face
- Thorondor: envergadura enorme (30 braças), escala colossal frente às figuras minúsculas

**Induz ao proibido / contradiz o livro:**
- Lúthien com apenas "dark cloak" e sem azul/flores douradas (ficha: roupas brancas/genéricas proibidas; traje padrão azul + manto de flores douradas)
- "black gates" sem descrição pode virar portão gótico ou castelo ao ar livre
- Beren "worn traveller's cloak" e "motionless" sem sugestão da mão perdida nem do Silmaril
- "lightning and fire below" pode virar lava vermelha escorrendo como cenário padrão (proibido na ficha de Thangorodrim)
- "colossal real eagle" pode ser lido como águia do tamanho de uma águia comum; falta enfatizar a escala (30 braças)
- "two other Great Eagles": o livro diz que Thorondor veio com seus vassalos (Gwaihir e Landroval, citados na ficha, são da Terceira Era) e não os nomeia, então não devem ser tratados como Gwaihir

**Sem ficha:** Carcharoth (fundo), Ard-galen / Anfauglith (fundo)

Prompt original:
```
Romantic 19th-century oil painting, First Age of Middle-earth: Thorondor, King of Eagles, a colossal real eagle with golden-brown plumage and an immense wingspan, with two other Great Eagles, lifting two tiny human figures from a dark scorched plain before the black gates of Angband and carrying them up into the clouds; behind them rise the three smoking black volcanic peaks of Thangorodrim, with lightning and fire below. The two figures are tiny and seen from far away: Beren, a man in a worn traveller's cloak, motionless, and Lúthien, a slender elf-woman with long dark hair and a dark cloak; no wound visible. Only two wings and two taloned legs per eagle, not griffins. No close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, First Age of Middle-earth, dark stormy light: the vast eagle Thorondor, King of Eagles, of natural golden-brown golden-eagle plumage, his outstretched wings spanning about thirty fathoms and dwarfing everything below, swoops down with two lesser Great Eagles of his company, and in their huge talons they lift two tiny figures from a blasted, ash-grey, scorched plain (Ard-galen) and bear them up toward the clouds. Below, at the foot of the mountains, a great iron-dark gateway opens like a tunnel mouth under black cliffs, with a few tiny orc silhouettes at its threshold; above it rise the three tall black peaks of Thangorodrim, towers of ash and slag, with dense dark smoke pouring from their summits across a darkened northern sky, a sheer cliff on their face, and only faint red glows in the smoke, no rivers of lava. The two figures are very small and seen from far away: Beren, a dark-haired mortal man (not an elf, no pointed ears) in a ragged traveller's cloak, weary and limp, his right arm hidden under his cloak with a torn sleeve, the hand out of frame; and Lúthien, a slender elf-woman with long dark hair like twilight shadows, in a sky-blue gown and a mantle embroidered with small golden flowers, lifted beside him. Each eagle has only two wings and two taloned legs, natural eagle anatomy, not griffins, no saddle or harness. No close-up of any face, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I035 · passa (9/10)

O prompt segue a ficha de gwaihir: águia de aparência natural em tons de águia-real, gigantesca, com porte para carregar um homem. Proíbe expressamente sela, arreios, cores fantasiosas e traços de grifo ou dragão, e tem só duas asas. A cena é livre (aerie nevado ao amanhecer), não corresponde a nenhum resgate específico, então não há conflito de hora ou de passageiro. O estilo do canal está respeitado: pintura a óleo, sem rosto em close, sem texto.

## Cena I036 · passa (8/10)

Fiel à ficha de Rhosgobel: casa vazia pós-Conselho (TA 3018), na borda oeste da floresta densa, com o vale aberto do Anduin do outro lado, sem árvore no telhado, sem bichos de estimação e sem aranhas. A arquitetura é livre (o livro não descreve a casa). A floresta ao fundo é um muro denso e escuro, sem cair no visual doentio do filme. O Anduin aparece só como horizonte genérico e não bloqueia. Os rostos são evitados e o estilo do canal é respeitado.

**Sem ficha:** Anduin (rio/vale) (fundo)

## Cena I037 · corrigir (7/10)

A ficha pede vestes que cintilam e mudam de cor, anel no dedo, cabelo e barba brancos com mechas negras perto das orelhas e dos lábios, e o prompt acerta nesses pontos, além de evitar o rosto de ator. Falta a barba branca com mechas negras junto à boca, ancorar a cena em 3018 (antes da traição revelada, quando ele ainda convence homens) e evitar a leitura de 'túnica branca lisa' e de um salão genérico de filme. Cenário e multidão são livres, mas é melhor situar a cena em Isengard, com o anel de pedra e Orthanc ao fundo, para não ficar um salão genérico.

**Falta do obrigatório:**
- Rosto longo, testa alta e olhos escuros e profundos (era 3018–3019): o rosto está oculto, o que é aceitável pelo estilo do canal, mas a silhueta de perfil não descreve a testa alta nem o rosto longo
- Indicação temporal da cena: sem ela, as vestes de muitas cores ficam sem justificativa (só valem a partir de 3018); a plateia de homens num salão com tochas sugere o discurso em Isengard em 3018–3019, mas o prompt não diz isso

**Induz ao proibido / contradiz o livro:**
- Salão de pedra iluminado por tochas com multidão de homens: o livro não registra Saruman discursando assim; a cena pode ser lida como invenção do filme (Uruk-hai em Isengard) ou como cena sem justificativa temporal
- Túnica que 'parece branca à primeira vista': correto, mas sem insistir em muitas cores o gerador tende ao branco liso do filme; cabelo 'longo' com barba omitida pode cair no figurino do filme (barba longa bifurcada)
- 'Simple wooden staff' está livre, mas o cajado não pode estar inteiro depois do balcão de Orthanc em 3019; a cena precisa ficar antes disso

Prompt original:
```
Saruman, a tall old wizard with an upright, commanding bearing, seen from behind and slightly from the side, face hidden in shadow and not visible, long white hair with a few strands of black near the ears, wearing a long robe that looks white at first glance but shimmers and shifts in hue between silver, pale blue, violet and soft green as he moves, a plain ring faintly glinting on one raised hand, a simple wooden staff; he stands on a low step among a crowd of men in rough cloaks in a torch-lit stone hall, speaking to them, the men's faces turned toward him in small and indistinct form; warm torchlight against deep shadow; no close-up of any face; romantic 19th-century oil painting in the manner of Claude Lorrain and Thomas Cole, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Saruman, a tall old wizard with an upright, commanding bearing, seen from behind and slightly in profile, face mostly hidden in shadow, only the edge of a long face with a high forehead suggested, white hair and a white beard with a few strands of black showing near the ears and by the lips, wearing a great long cloak that looks white at first glance but shimmers and shifts in hue between silver, pale blue, violet and soft green as he moves, a plain ring faintly glinting on one raised hand, a simple wooden staff in the other; he stands on a low stone step speaking to a crowd of rough men in plain cloaks in a torch-lit stone hall of Isengard, the men's faces turned toward him in small and indistinct form; warm torchlight against deep shadow, a hint of dark smooth black stone walls; no close-up of any face; romantic 19th-century oil painting in the manner of Claude Lorrain and Thomas Cole, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I038 · passa (8/10)

Alinhado à ficha de Radagast: vestes castanho-terra, mago velho, aves ao redor, a cavalo (obrigatório em viagem no TA 3018), barba curta (livre, preferida pela ficha), rosto oculto. Não há elementos de filme (trenó, ninho no chapéu, sujeira). Cenário de colinas verdes no verão é livre, sem contradição com o texto; a ficha cita apenas o encontro numa estrada perto de Bri.

## Cena I039 · corrigir (5/10)

Gandalf está correto (chapéu azul pontudo, capa cinza, cachecol prateado, barba branca, botas pretas) e Radagast vem de cavalo com aves, sem os elementos de filme. Mas Bree está descrita como vila de tijolo e madeira, contra a ficha (casas de pedra, voltadas para oeste, sebe e fosso com grande portão), e falta a vegetação doméstica ao redor. A cena também junta os dois magos na estrada de Bree. No livro, Radagast encontra Gandalf em seu caminho (o cavalo ao lado, na beira da estrada) e o prompt deve mostrar só esse encontro de forma fiel: Radagast sentado, Gandalf chegando ao longe, sem Bree como cenário tão detalhado de vila inglesa.

**Falta do obrigatório:**
- Bree: casas de pedra (o prompt diz tijolo e enxaimel), voltadas para oeste, e o grande portão onde a Estrada atravessa a sebe
- Bree: terreno em volta com campos e bosque domesticado, poucas milhas de extensão
- Gandalf: cena de Bree em TA 3018 é do Cinzento, mas o cavalo e o contexto precisam coerência de época (Radagast é encontrado sentado ao lado da estrada, a cavalo)

**Induz ao proibido / contradiz o livro:**
- Bree com casas de tijolo e madeira (enxaimel genérico): a ficha exige casas de pedra
- Cena contradiz o livro: Gandalf e Radagast não se encontram juntos perto de Bree. Gandalf diz no Conselho que Radagast o esperava à beira da estrada, mas Gandalf chega a Bree só a partir do encontro e o Radagast está sozinho; a cena de os dois lado a lado é invenção
- Radagast com 'chapéu marrom' é livre, mas 'songbird empoleirado no cajado' tudo bem; nada proibido de filme no rosto

Prompt original:
```
On a late-summer road near the village of Bree, a small hill-side village of men with brick and timber houses and lit windows climbing the slope of a round hill behind a hedge and ditch, an elderly wizard in simple earth-brown robes sits on a grassy bank beside the road, seen small and in profile under a soft brown hood or plain brown hat, short brown beard, a few ordinary songbirds and a thrush perched near him on the bank and on his staff, his horse grazing beside him; a little further along the road Gandalf the Grey, an old wizard in a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard hanging over it, bushy eyebrows jutting past the brim, huge black boots, leaning on a plain wooden staff, seen small and from behind, face not visible, walking up leading his own grey horse; both figures small in the frame, warm golden evening light over the road and fields; no close-up of any face, no animal-drawn sled, no hedgehog, no bird nest on the hat, no dirt on the face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
On a late-summer road near the village of Bree, in the evening, a round green hill rises in the background with a large village of about a hundred stone houses of the Big Folk nestling on its western flank, windows facing west and glowing warmly, a deep dike and a thick hedge curving in a half-circle in front of the village with a great wooden gate where the Road crosses on a causeway; small tame fields, hedgerows and patches of woodland around, no tall walls, no towers, no castle; in the foreground an elderly wizard in simple earth-brown robes sits on a grassy bank beside the road, seen small and in profile under a plain brown hood, short brown beard, a few ordinary songbirds and a thrush perched near him on the bank and on his staff, his horse grazing beside him; a little further along the road Gandalf the Grey, an old wizard in a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, a long white beard hanging over it, bushy eyebrows jutting past the brim, huge black boots, leaning on a plain wooden staff, seen small and from behind, face not visible, walking up leading his own grey horse; both figures small in the frame, warm golden evening light over the road and fields; no close-up of any face, no animal-drawn sled, no hedgehog, no bird nest on the hat, no dirt on the face, no brick or half-timbered English cottages; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I040 · corrigir (7/10)

Segundo a ficha nazgul, o prompt acerta no essencial: manto e capuz pretos, só as botas aparecendo nos estribos, rosto vazio sem olhos brilhantes, sem coroa, cavalos negros reais, nove cavaleiros e sem bestas aladas. O problema é a coerência de cena: pelo livro (FotR I.12, memória, a ficha só dá a visão do Vau) os Nove atravessam o Bruinen, não um rio largo e calmo, e na perseguição ao Condado não estavam os nove juntos em cada cena. Corrigi para uma cena fiel: a perseguição ao Vau, com o rio corrente entre rochas e cascalho, mantendo a noite lunar do estilo.

**Induz ao proibido / contradiz o livro:**
- Nove Nazgûl cruzando um rio juntos, à noite, sem contexto: o livro (FotR I.12) mostra os Cavaleiros no Vau do Bruinen de dia, ao amanhecer, ao fim da perseguição, e não em fila noturna e silenciosa. Além disso, a cena não especifica qual episódio é. Se é o Vau, os Nove avançam juntos, mas o rio é rápido e pedregoso, não 'wide shallow' calmo.
- Cena não declara qual passagem do cânone representa; o Vau é o único cruzamento de rio em grupo dos Nove nos livros, e ali não eram noturnos nem em fila serena.

**Sem ficha:** Vau do Bruinen (Ford of Bruinen) (fundo)

Prompt original:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Claude Lorrain: a file of nine riders crossing a wide shallow river at night, seen from far away, tiny against a vast dark landscape under a pale moon with drifting clouds. Each rider is a tall figure crouching in the saddle, wrapped in a long black cloak and deep black hood that falls over the horse's flanks, only the boots in high stirrups showing below; the hoods are filled with empty shadow, no face, no eyes, no glow, no crown, no jewels, no plate armour. Each rides a large, real, full-sized black horse, with ordinary horse anatomy, wading through silver moonlit water that ripples around their legs. Exactly nine riders, all mounted, no winged beasts. Cold blue-grey and black palette, mist over the far bank, no close-up of any face; no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting in the manner of Thomas Cole and Claude Lorrain: a file of nine riders gathered at the bank of a swift, stony, shallow river running between pale gravel banks and low rocky slopes with scattered trees, at night, seen from far away, tiny against a vast dark landscape under a pale moon with drifting clouds. Each rider is a tall figure crouching in the saddle, wrapped in a long black cloak and deep black hood that falls over the horse's flanks, only the boots in high stirrups showing below; the hoods are filled with empty shadow, no face, no eyes, no glow, no crown, no jewels, no plate armour. Each rides a large, real, full-sized black horse with ordinary horse anatomy, hooves splashing in silver moonlit water that ripples around their legs. Exactly nine riders, all mounted on horses, no winged beasts. Cold blue-grey and black palette, mist over the far bank, no close-up of any face; no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I041 · corrigir (6/10)

Radagast está bem descrito (velho mago de vestes castanho-terra, a cavalo, aves, sem rosto, barba curta), conforme a ficha. Mas a floresta distante é genérica: pela ficha de Mirkwood, precisa ser descrita como muralha negra de troncos retorcidos, com hera e folhas escuras, e não como bosque claro.

**Falta do obrigatório:**
- Mirkwood não descrita visualmente: troncos enormes e retorcidos, hera, líquen, folhas escuras, copa escura com luz esverdeada fraca, aparência de muralha negra e ameaçadora
- Estações/luz de viagem da Terceira Era tardia: floresta não pode parecer clara ou ensolarada

**Induz ao proibido / contradiz o livro:**
- 'distant forest' sem descrição pode gerar floresta verde-viva e ensolarada, ou a floresta branco-acinzentada do filme (ficha mirkwood)
- 'Short brown beard' e 'birds near him' são livres, mas o cavalo é obrigatório e está ok; nada proibido em Radagast, apenas 'brown hood' sem chapéu com ninho está ok

Prompt original:
```
Radagast the Brown, an old wizard in earth-brown robes and a brown hood, short brown beard, wooden staff, birds near him, seen small and from behind or in hooded profile, face not visible, galloping away on a brown horse down a long road toward a distant forest, a cloud of birds rising from the trees ahead; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Radagast the Brown, an old wizard in earth-brown robes and a brown hood, short brown beard, wooden staff, small birds fluttering near him, seen small and from behind or in hooded profile, face not visible, galloping away on a brown horse down a long road across open grassland toward a distant dark forest edge; the forest rises ahead like a black and frowning wall of huge gnarled trees with twisted branches, dark long leaves, ivy and lichen hanging from them, deep shadow under the canopy with only a faint greenish gloom, no sunlit or bright green foliage, no pale grey-white trees; a cloud of dark birds rising from the treetops ahead; overcast, dusky light; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I042 · passa (9/10)

Gandalf Cinzento está fiel à ficha: chapéu azul pontudo, capa cinza, cachecol prateado, barba branca, cajado simples, de costas e sem rosto. Orthanc tem pedra negra molhada, quatro pilares fundidos, quatro chifres e plataforma polida com sinais, a ~500 pés. Isengard em 3018 (prisão de Gandalf) está correta: tigela rasa sem verde, muralha de rocha, arco sul único, colunas com correntes e vapor colorido. Sobrancelhas e botas não aparecem, mas não são visíveis de costas e pequeno. A porta leste com 27 degraus fica fora de vista no topo, então não é obrigatória na cena. Noite estrelada combina com Saruman observando as estrelas.

## Cena I043 · passa (8/10)

A ficha de Gwaihir exige águia de aparência natural e gigantesca; o prompt descreve plumagem dourado-amarronzada, sem sela/arreio, sem cores fantasiosas, duas asas, sem traços de dragão/grifo, e diz 'far larger than a man'. A cena é livre (nenhuma ficha cobre o crepúsculo nas montanhas) e lembra o Hobbit (Wargs e orcs nas Montanhas Nebulosas, memória do livro, não da ficha), sem nada de filme. Orcs e lobos aparecem só como fundo distante, então não bloqueiam.

**Sem ficha:** Wargs (lobos de Wargs das Montanhas Nebulosas) (fundo), Orcs (bandos de orcs / Goblins das Montanhas Nebulosas) (fundo)

## Cena I044 · passa (8/10)

Cena fiel à ficha de gwaihir (noite de lua, águia natural gigantesca e sem arreios, Gandalf de pé no topo de Orthanc). Orthanc está bem descrita (pedra negra molhada, quatro pilares, quatro chifres, plataforma com sinais) e Isengard também (anel de rocha, planície em tigela, pilares, poços com cúpula, vapor vermelho e verde, sem árvores). Gandalf está correto como Cinzento, com chapéu azul, capa cinza e cachecol prateado. Não há elemento proibido e o resto é livre.

## Cena I045 · corrigir (5/10)

A águia está correta pela ficha de Gwaihir (aparência natural, plumagem de águia-real, gigantesca, sem sela, noite de lua, Gandalf nas garras). Falham Orthanc (descrita como pináculo liso, proibido), Isengard (sem muralha, portão e vapor) e o chapéu de Gandalf (cinza em vez de azul). Corrigi o chapéu para azul e mantive o rosto invisível; barba e cajado são opcionais por estarem longe.

**Falta do obrigatório:**
- Orthanc: pedra negra brilhante 'como molhada' com faces facetadas e arestas vivas
- Orthanc: quatro pilares fundidos num só corpo que se abrem em quatro chifres pontiagudos perto do topo, com plataforma entre eles
- Isengard: muralha circular de rocha negra com um único portão em arco ao sul, planície em forma de tigela rasa, Orthanc no centro
- Isengard: fumaça e vapor subindo dos poços/respiradouros, colunas de pedra e metal ligadas por correntes
- Gandalf: chapéu pontudo azul (não cinza) e cajado, barba branca longa

**Induz ao proibido / contradiz o livro:**
- 'tall black pinnacle of smooth dark stone' induz torre lisa, esguia, sem os quatro pilares e os quatro chifres (proibido na ficha de Orthanc)
- 'old man in a plain grey cloak and grey pointed hat' crava chapéu cinza, figurino de filme (ficha de Gandalf: o chapéu é azul)
- Gandalf já carregado nas garras sobre a torre sugere que ele foi pego em voo e descreve mal o resgate: o livro diz que Gandalf estava de pé no topo e a águia o levou ('he bore me away'); a cena de voo após o resgate é aceitável, mas a torre precisa ser Orthanc reconhecível
- 'lone tower rising from a ring-shaped valley' não mostra a muralha circular única de Isengard nem a planície em tigela

Prompt original:
```
a colossal Great Eagle of the North, a real eagle of natural appearance with brown and golden golden-eagle plumage, with exactly two wings and two taloned legs only (not a griffin, no dragon traits), far larger than a man, its wingspan several times the height of a man, flying at night under a bright full moon over silver-lit clouds; in its great talons it carries an old man in a plain grey cloak and grey pointed hat, small against the bird, seen from behind and far away so no face is visible; no saddle, no reins, no harness; below, a tall black pinnacle of smooth dark stone, a lone tower rising from a ring-shaped valley with thin smoke drifting from the vale; romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, dramatic moonlight, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
a colossal Great Eagle of the North, a real eagle of natural appearance with brown and golden golden-eagle plumage, with exactly two wings and two taloned legs only (not a griffin, no dragon traits), far larger than a man, its wingspan several times the height of a man, flying at night under a bright full moon over silver-lit clouds; in its great talons it carries an old man in a long grey cloak and a tall pointed blue hat, a long white beard blown by the wind, small against the bird, seen from behind and far away so no face is visible; no saddle, no reins, no harness; far below, the tower of Orthanc: black gleaming stone that looks wet, with sharp-edged many-sided faces, four mighty piers fused into one body that open near the summit into four gaping spear-sharp horns around a narrow polished platform; the tower stands in the centre of Isengard, a vast shallow bowl-shaped plain about a mile across, enclosed by a great circular ring-wall of black rock like towering cliffs joined to the mountain-side, with a single arched gate in the southern wall; inside the ring no green trees, only dark paved roads, rows of stone and iron pillars joined by chains, and pale plumes of vapour and thin smoke drifting up from vents in the ground, faintly lit from beneath; romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, dramatic moonlight, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I046 · corrigir (6/10)

Orthanc está muito bem descrito (pedra negra molhada, quatro pilares, quatro chifres, plataforma, porta leste com escadaria) e a cena noturna de lua com Gandalf no pináculo e a águia natural, sem sela, está de acordo com a ficha de Gwaihir (FotR II.2). Erros: chapéu cinza em vez de azul, falta o cachecol prateado e a barba branca, e Isengard fica sem a muralha circular de rocha negra, as colunas com correntes e o vapor colorido. A águia está correta (marrom-dourada, sem arreio); a escala é boa.

**Falta do obrigatório:**
- Gandalf: chapéu azul (o prompt diz cinza), cachecol prateado, barba branca longa, botas pretas
- Isengard: muralha circular de rocha negra saindo do flanco da montanha, alta como penhascos, com planície em forma de tigela (o prompt só diz 'ring of rock'); sem nada verde dentro; colunas de mármore, cobre e ferro ligadas por correntes; vapor vermelho/azul/verde à noite
- Orthanc: os sinais estranhos no piso polido e a janela com balcão de grades de ferro acima da porta; o número de degraus (27) é opcional
- Gwaihir: Gandalf deve estar de pé no pináculo e a águia deve chegar como mensageira (já está de pé, mas a águia precisa ser descrita como enorme em relação a ele)

**Induz ao proibido / contradiz o livro:**
- Chapéu cinza pontudo no Gandalf Cinzento: o chapéu do livro é azul (figurino de Jackson)
- Fumaça apenas 'pálida': a ficha de Isengard pede vapor iluminado por baixo em vermelho/azul/verde à noite, e fumaça sem a muralha-tigela e as colunas deixa Isengard genérica

Prompt original:
```
A moonlit night over Isengard: the tower of Orthanc rises alone from the centre of a great ring of rock, a tall tower of black, hard stone that gleams as if wet, made of four mighty many-sided piers welded into one body, with sharp chiselled edges on every facet. Near the summit the four piers open into four gaping horn-like pinnacles, sharp as spear points, with a narrow floor of polished stone between them. On this platform stands a tiny figure of Gandalf the Grey, seen small and from behind, in a grey cloak and pointed grey hat, with a long staff, looking up. Deep, narrow windows like little eyes pierce the walls, and on the east side a great high door at the angle of two piers sits atop a flight of broad black stairs. Smoke and vapour from the pits of Isengard drift far below in the pale moonlight. A huge Great Eagle of natural golden-brown plumage, like a real golden eagle but enormous and big enough to carry a man, glides in on wide wings out of the moonlit sky. No saddle, no harness. No close-up of any face; romantic 19th-century oil painting, dramatic moonlight, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
A moonlit night over Isengard, painted as a vast shallow bowl about a mile across, enclosed by a great unbroken ring-wall of black rock that stands like towering cliffs and sweeps out from the flank of the dark mountains behind; nothing green grows inside, only dark paved roads converging on the centre and long lines of pillars of marble, copper and iron joined by heavy chains, with low stone-domed shafts of the pits between them. From the vents, plumes of vapour steam up, lit from beneath with dull red, blue and venomous green light, drifting in the pale moonlight far below the tower. At the centre the tower of Orthanc rises alone, a peak and isle of black, hard stone that gleams as if wet, made of four mighty many-sided piers welded into one body, with sharp chiselled edges on every facet. Near the summit the four piers open into four gaping horn-like pinnacles, sharp as spear points, with a narrow floor of polished stone carved with strange signs between them. Deep, narrow windows like little eyes pierce the walls, and on the east side a great high door at the angle of two piers sits atop a flight of broad black stairs, with a small barred iron balcony window above it. On the platform stands a tiny figure of Gandalf the Grey, seen small and from behind, an old man in a long grey cloak and a tall pointed BLUE hat, a silver scarf at his neck, a long white beard stirring in the wind, leaning on a plain staff and looking up at the sky. A huge Great Eagle of natural golden-brown plumage, like a real golden eagle but enormous, many times larger than the man and big enough to carry him, glides in on wide wings out of the moonlit sky. No saddle, no harness. No close-up of any face; romantic 19th-century oil painting in the manner of Thomas Cole and Bierstadt, dramatic moonlight, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I047 · passa (8/10)

A cena mostra os dois Magos Azuis (Ithryn Luin) indo para o Leste, em robes 'sea-blue', como diz UT: 'they passed into the East with Curunír, but they never returned'. A ficha deixa livre se eles estão juntos e qual a aparência além da cor. O prompt não tem armaduras, cetros cristalinos nem azul-elétrico. Como estão de costas, a forma de homens idosos não é visível, e pode-se reforçá-la com cabelo grisalho e cajados. O deserto do Leste não é descrito pelo livro, então é livre. Passa, mas incluí no corrigido um reforço opcional de idade e do tom sea-blue.

## Cena I048 · corrigir (8/10)

O prompt acerta Gwaihir (águia-real marrom/dourada, duas asas e duas patas, garras, gigantesca), o pico nevado acima do mar de nuvens, o sol forte e alto, a torre em pó com janela sumida e escada entulhada (ficha zirakzigil). O risco é a 'névoa pálida' virar veste branca, o que contradiz o Gandalf nu e ainda não vestido de branco; convém trocar por pele nua coberta apenas por um farrapo cinza e deixar claro que não há vestes brancas. Também falta o terraço estreito sob a janela e o flanco rachado do monte.

**Falta do obrigatório:**
- Gandalf (ficha gandalf) está só como 'old man' anônimo: falta a descrição de que é o mago resgatado, sem chapéu e sem manto, com cabelo e barba brancos (já presente), sem vestes brancas
- Torre de Durin descrita como 'carved in living rock' mas sem a janela 'in the snow' e o pequeno terraço vertiginoso (a janela aparece só como 'gone')
- Sinais da batalha: fumaça e vapor já aparecem, mas faltam gelo caído e o flanco do monte rachado pela queda do Balrog

**Induz ao proibido / contradiz o livro:**
- 'wrapped only in a pale wisp of mist' pode ser lido como veste branca, o que contradiz o 'naked' e a proibição de Gandalf de branco no resgate; a névoa pálida pode virar manto branco
- 'small, frail, old man' sem cajado/chapéu pode parecer um velho qualquer; não é proibido, mas a ficha pede Gandalf nu, sem chapéu
- 'many times larger than a man': a ficha pede águia gigantesca, o que está certo; sem problema aqui

Prompt original:
```
Gwaihir the Windlord, a gigantic real eagle with brown and golden plumage, two wings and two taloned legs only (not a griffin), many times larger than a man, rising on vast outspread wings from the summit of Celebdil, a lone snow-covered and ice-glazed mountain pinnacle high above a sea of cloud that hides the whole world below; in the eagle's talons hangs a small, frail, old man, naked of hat and cloak, wrapped only in a pale wisp of mist, with thin white hair and a white beard blowing in the wind, seen small and from a distance, light as a feather; on the summit behind them lie the shattered remains of a tower carved in living rock, crumbled to dust and broken burned stone, the window gone, the stair choked with rubble, wisps of steam and smoke still rising; the sun shines fiercely and high in a clear sky above the clouds, with no sunset and no forest or river; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Gwaihir the Windlord, a gigantic real eagle with brown and golden plumage, natural eagle anatomy with two wings and two taloned legs only (not a griffin, no saddle, no reins), many times larger than a man, rising on vast outspread wings from the summit of Celebdil, a lone snow-covered and ice-glazed mountain pinnacle, a narrow dizzy eyrie high above a sea of cloud that hides the whole world below; in the eagle's talons hangs a small, frail old man seen small and from a distance, light as a feather, with no hat, no cloak and no staff, bare and gaunt, with only a thin rag of grey-ash cloth about him (definitely not a white robe), thin white hair and a long white beard blowing in the wind, his face turned away and not visible, sunlight seeming to shine through him; on the summit behind them lie the shattered remains of a tower carved in living rock, crumbled to dust and broken burned stone, the lonely window in the snow gone, the ruined stair choked with burned and broken stone, a great crack scarring the mountain flank where something fell, wisps of steam and smoke and falling shards of ice still rising from the peak; the sun shines fiercely and high in a clear sky above the clouds, with no sunset, no forest or river, no winged demon, no lava bridge; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I049 · corrigir (8/10)

O prompt acerta a descrição de Orodruin (cone largo sobre cinza, cume envolto em fumaça, rios de lava, estrada em espiral até a porta escura) e evita a ponte do filme, e os hobbits têm pés peludos, sem barba, mão ferida sem um dedo, de mãos dadas ('two small dark figures, forlorn, hand in hand upon a little hill'). Falta descrever os hobbits como pequenos de altura de criança com feições redondas e bondosas, e reforçar a anatomia natural das águias (duas asas, sem traços de grifo), com os três (Gwaihir, Landroval, Meneldor) identificados pela descrição.

**Falta do obrigatório:**
- Gwaihir, Landroval e Meneldor juntos: o prompt tem três águias, mas não deixa claro que são esses três nem que a mais à frente é Gwaihir
- Erupção/atividade da montanha: o cone deve estar com fogo reduzido ou em erupção, com rios de lava nos flancos (já presente)
- Sam deve ser claramente quem carrega ou segura Frodo; 'lie hand in hand' funciona, mas a ficha reforça a mão ferida com o dedo perdido (presente)

**Induz ao proibido / contradiz o livro:**
- Hobbits 'with bare large hairy feet' está certo, mas o prompt não diz que são de altura de criança nem que têm feições bondosas e arredondadas; sem isso o gerador pode produzir figuras de proporção humana magra ou anões
- Três águias 'swoop down … toward the two figures, dwarfing them': tudo bem, mas 'vast' sem 'natural eagle proportions' pode induzir grifo; vale reforçar duas asas e anatomia de águia-real
- Cena de dia/noite não definida: o livro (RotK VI.4) mostra os hobbits em Orodruin com céu escurecido pelo fumo e o sol ainda velado, sem noite de lua; a luz 'smoky red' está ok

**Sem ficha:** Gorgoroth (fundo), Sammath Naur (fundo)

Prompt original:
```
Romantic 19th-century oil painting, dramatic and sombre: at the foreground a low ashen hillock in the grey plain of Gorgoroth, where two tiny small hobbit figures, thin, filthy with ash, in torn dark clothes, with bare large hairy feet, lie hand in hand, one of them with a bandaged wounded hand missing a finger, the other beside him keeping hold of him; seen from very far away, small and forlorn, no face visible, no beards. Behind them rises Mount Doom, a huge broad ashen volcanic cone on a plain of ash, its reeking summit swathed in heavy smoke and cloud, rivers of molten red-orange rock pouring from chasms in its sides, a spiral road winding up its slope toward a small dark doorway high on the cone; no narrow stone bridge over a lava sea, no snow, no alpine peak, no vegetation. Three vast Great Eagles with natural golden-brown eagle plumage, enormous wingspan, no saddle or harness, no fantastical colours, swoop down through the smoke-lit sky toward the two figures, dwarfing them. Smoky red light from the lava against dark ash-grey clouds, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, dramatic and sombre: in the foreground a low ashen hillock on the grey plain of Gorgoroth, where two tiny hobbit figures, child-sized, round-bodied and thin from starvation, filthy with ash, in torn dark clothes, with bare large feet covered in thick curling brown hair, lie hand in hand, one of them with a bandaged wounded hand missing a finger, the other beside him holding on to him; seen from very far away, small and forlorn, no face visible, no beards, no shoes, no pointed elf ears. Behind them rises Mount Doom, a huge broad ashen volcanic cone rising from a plain of ash, its reeking summit swathed in heavy smoke and cloud, rivers of molten red-orange rock pouring from chasms in its sides, a spiral road winding up its slope toward a small dark doorway high on the cone; no narrow stone bridge over a lava sea, no snow, no alpine peak, no vegetation. Three vast Great Eagles with natural golden eagle anatomy (brown and gold plumage, two wings only, hooked beak, talons, no griffin or dragon traits), enormous wingspan many times the height of a man, no saddle or harness, no fantastical colours, no glowing feathers, swoop down together through the smoke-lit sky toward the two figures, dwarfing them. Smoky red light from the lava against dark ash-grey clouds, no text, no letters, no frame, no blood, no film or actor likeness
```

## Cena I050 · passa (8/10)

Rhosgobel está de acordo com a ficha: casa vazia (pós-Conselho, TA 3018), na borda oeste da floresta, com terras abertas do vale do Anduin ao longe. O prompt afasta as assinaturas do filme (árvore no telhado, musgo, bichos de estimação, aranhas, torre) e não mostra Radagast. Duas ressalvas pequenas: a borda da floresta pede troncos escuros e retorcidos com hera, e a cena é de inverno, que o livro não crava (estação livre). Na primeira ressalva, o Anduin só aparece como vale distante e fica como fundo (central=false).

**Sem ficha:** Anduin (o rio largo no vale distante) (fundo)

## Cena I051 · passa (8/10)

A ficha de radagast pede mago com forma de homem velho, veste castanho-terra, aves e ervas, borda de floresta e viagem a cavalo. O prompt cumpre tudo: robe marrom-terra, cavalo, aves comuns (tordos e pardais), ervas e barba curta (livre). Não há trenó, ninho no chapéu, sujeira de pássaro nem aparência de mendigo, e o estilo do canal é respeitado (figura pequena, de costas, sem rosto). A floresta não é nomeada, então a ficha de mirkwood não é necessária. Um "horse" a passo de pastar é coerente com "grazing horse" do livro.

**Sem ficha:** Mirkwood (borda sul da floresta, aqui só sugerida como "vast ancient wild forest") (fundo)
