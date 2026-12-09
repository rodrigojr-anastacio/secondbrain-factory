# Pré-QA visual automático

- Alvo: `canais/come-again/videos/003-christmas-toys/preqa` · 99 quadros · modelo `claude-sonnet-5-5` · custo US$ 0.330 · `tools/preqa_visual.py`
- Resultado: **REPROVADO (há bloqueante)** · bloqueante 1 · alto 6 · médio 24 · baixo 21
- Confira cada item no quadro (o modelo erra para os dois lados): falso positivo → anote e siga; defeito real → corrija e refaça os stills do trecho.

| Tempo | Quadro | Severidade | Categoria | Problema |
|---|---|---|---|---|
| 0:35 | Q04 `1050.jpg` | medio | texto_inventado | A ilustração de IA tem várias plaquetas de preço em branco por toda a prateleira. Não há letra falsa, então a dúvida é só estética. A moldura fina de papel não aparece, mas a cena é um cenário em tela cheia, o que é aceitável. |
| 1:05 | Q07 `1950.jpg` | medio | texto_inventado | Os rótulos dos potes de minério e as caixas à direita estão em branco, sem texto. As HQs do manual mostram só desenhos, sem texto inventado visível. A legenda "DON'T OPEN THE ORE JARS." fica sobre o robô do manual com contraste mediano, o que prejudica um pouco a leitura. |
| 1:45 | Q11 `3150.jpg` | medio | moldura | O vídeo CPSC mostra faixas escuras nas bordas esquerda e direita (margem do filme). Falta confirmar se é a moldura intencional de terceiros ou borda do próprio vídeo. |
| 1:55 | Q12 `3450.jpg` | alto | texto_encavalado | O texto "CRUSHED." na parte de baixo é cortado/coberto pela fita de perigo amarela e preta, e a parte inferior das letras fica atrás da fita. "NEXT UP ?" aparece por cima da cabeça da boneca, com espaço antes do "?". |
| 3:15 | Q20 `5850.jpg` | medio | anacronismo | A cena de Charleston, WV, mostra um farol com mar e uma paisagem litorânea ao fundo, o que não combina com o lugar. A bandeira dos EUA é plausível. Na dúvida entre estilo e erro, registrar como médio. |
| 3:35 | Q22 `6450.jpg` | alto | moldura | Faixa preta vertical chapada na borda esquerda do vídeo de arquivo (cerca de 25 px de largura); o clipe não preenche a tela e fica com letterbox lateral. O ideal é recortar ou ampliar o vídeo. |
| 4:15 | Q26 `7650.jpg` | medio | elemento_fora | A etiqueta 'ACCIDENTS' cobre o rosto/olhos da mulher em primeiro plano (sobre os óculos e o telefone), atrapalhando a leitura da cena. |
| 4:55 | Q30 `8850.jpg` | medio | outro | O medidor '1973' com o slider e a etiqueta 'PROPOSED' fica pequeno e com pouco contraste sobre o carrinho e as pilhas de papel à esquerda, com legibilidade fraca. A etiqueta 'PROPOSED' é minúscula. |
| 5:25 | Q33 `9750.jpg` | medio | glifo | No selo 'SOLD OUT' aparece o ícone ⚠ e a palavra 'WARNING' minúscula, que ficam sobrepostos/espremidos no topo do selo. A legibilidade é fraca e o selo está cortado perto da borda do cartão. |
| 5:55 | Q36 `10650.jpg` | medio | texto_encavalado | A etiqueta '12 COMPANIES: NO' fica por cima da cabeça do terceiro ícone rosa e das silhuetas fantasma. Os ícones de pessoas ficam sobre os brinquedos e a mesa, com leitura confusa. A silhueta do meio cobre o boneco. |
| 6:05 | Q37 `10950.jpg` | medio | legenda | O texto 'FREDERICTON, N.B.' está solto no meio da imagem, sobre a fachada e o carro, em fonte fina sem caixa nem sombra. O contraste é fraco e ele parece deslocado. Dúvida se é estilo intencional. |
| 7:45 | Q47 `13950.jpg` | alto | elemento_fora | O rótulo 'SNACKTIME KIDS' (canto superior esquerdo) cobre o início do texto do documento ('PRESS RELEASE' fica ilegível, só aparece 'E RELEASE'). Além disso, a legenda de fonte no canto inferior direito ('Source: U.S. CPSC, 1997 (public domain)') se sobrepõe ao texto do documento e fica encavalada e ilegível. |
| 7:45 | Q47 `13950.jpg` | medio | texto_cortado | A página do documento é ampliada e o texto do último parágrafo fica cortado pela borda inferior ('beloved toys in history.' parcialmente cortado). Pode ser enquadramento intencional de rolagem; registrado por dúvida. |
| 8:05 | Q49 `14550.jpg` | alto | elemento_fora | Cartão/etiqueta decorativo (selo amarelo com faixa colorida) flutua vazio no meio da cena, sobre o rolo de papel de presente. Não tem texto nem função aparente, parece placeholder de rótulo sem conteúdo. |
| 8:35 | Q52 `15450.jpg` | medio | texto_inventado | O selo vermelho 'WARNING / TOP SECRET?' no canto superior direito cobre parte do cartão e do ícone. O texto parece não ter relação com o item Furby. Dúvida entre estilo e defeito. |
| 8:55 | Q54 `16050.jpg` | alto | anacronismo | Filmagem em P&B de 1947 (U.S. Army Signal Corps) usada no item Furby (1998-1999), de época incompatível. A fachada tem letreiro 'MARKET' parcialmente cortado no topo, e a faixa superior cobre parte do letreiro. |
| 9:15 | Q56 `16650.jpg` | medio | elemento_fora | A foto CC BY 2.0 mostra pessoas fantasiadas de pelúcia bebendo e comendo, sem relação clara com Furby. O rótulo 'NO MICROPHONE MEMORY' cobre o rosto da pessoa do meio e parte da cena. O copo tem texto legível ('din!'). |
| 9:25 | Q57 `16950.jpg` | medio | elemento_fora | A etiqueta azul "ON A SCHEDULE" fica em cima dos olhos/testa da coruja (Furby) e cobre parte do rosto do personagem principal. Se não for posicionamento intencional, deve ser reposicionada. |
| 10:05 | Q61 `18150.jpg` | medio | outro | Clipe de arquivo (anúncio de TV, 1992) com resolução baixa, muito borrado e pixelado, em moldura fina sobre fundo escuro. Pode ser aceitável como vídeo de terceiros com moldura, mas a legibilidade e a nitidez são fracas. |
| 10:35 | Q64 `19050.jpg` | medio | tela_preta | Quadro quase preto (RGB 13,12,18) com apenas "ON" e cursor rosa no meio da esquerda. Provavelmente é animação de digitação sobre fundo escuro intencional, mas sem mídia por trás (a bíblia pede grafismo sobre foto). Confirmar se o fundo escuro é intencional e se aparece mídia no resto do plano. |
| 10:55 | Q66 `19650.jpg` | medio | tela_preta | Quadro quase todo preto (RGB 13,12,18) com apenas a citação “DENYING THE ALLEGATIONS.” à esquerda e enorme área vazia à direita. Parece cartão de citação intencional, mas contraria a regra de grafismo sobre foto/mídia em tela cheia e pode ser tela preta fora de transição. Registrado como dúvida entre estilo e defeito. |
| 12:05 | Q73 `21750.jpg` | medio | texto_inventado | As caixas de brinquedo da ilustração de IA têm etiquetas em branco, bege, e as embalagens têm símbolos pequenos e indefinidos. Não há letra falsa legível, mas as etiquetas vazias parecem placeholders. O número 2,759,400 tampa boa parte das caixas. |
| 12:25 | Q75 `22350.jpg` | alto | tela_preta | Quadro quase todo preto/cinza escuro (RGB 13,12,18) com apenas o texto “B e cursor rosa no meio-esquerda. Se for a animação de digitação de uma citação, é intencional, mas o quadro fica vazio, sem mídia, e foge da regra de grafismo sobre foto do item. Confirmar que não é uma tela preta fora de transição. |
| 13:05 | Q79 `23550.jpg` | medio | elemento_fora | O objeto recortado, uma cápsula rosa quebrada, é bem pequeno e tem estilo de ilustração chapada sobre uma foto de arquivo real. Parece pequeno demais, não tem relação óbvia com o tema Magnetix e destoa do restante do quadro. Pode ser flutuação intencional do ObjetoAnimado, mas a escala fica fraca. |
| 14:05 | Q85 `25350.jpg` | medio | fundo/faixa | Quadro quase todo em fundo escuro liso (RGB 13,12,18), sem mídia, apenas texto com efeito de digitação. O texto está em animação e não é defeito. Mas a regra de 'mídia na tela ≥75% do tempo' e 'grafismo sobre foto' pede fundo com foto do item e não fundo vazio. Dúvida entre estilo e defeito. |
| 14:25 | Q87 `25950.jpg` | medio | fundo/faixa | Quadro com fundo escuro liso e só o texto 'THE HOLE.' no meio, sem foto de fundo. A bíblia pede grafismo sobre foto/still escurecido, não sobre fundo vazio. Pode ser estilo de transição, mas não há mídia. |
| 15:15 | Q92 `27450.jpg` | medio | moldura | A página do documento ocupa só cerca de 75% da largura, com faixas escuras chapadas dos dois lados (esquerda e direita). Pode ser exceção pontual de documento, mas contraria a regra de mídia em tela cheia. |
| 15:15 | Q92 `27450.jpg` | medio | texto_encavalado | O carimbo vermelho 'SENATE · SEPT 2007' cobre parte do título do documento ('TOY SAFETY STANDARDS'), prejudicando a leitura dessa linha. Pode ser intencional como carimbo. |
| 15:45 | Q95 `28350.jpg` | medio | moldura | A página do documento (SEC. 101) ocupa cerca de 40% da largura e fica inclinada sobre fundo escuro, longe da tela cheia exigida. Pode ser exceção pontual de documento, mas o texto fica pequeno e de leitura fraca. |
| 16:05 | Q97 `28950.jpg` | medio | moldura | Três clipes em grade (dois à esquerda, um grande à direita) separados por faixas pretas grossas, sem preencher a tela cheia. Isso foge da regra de mídia grande (um plano, tela cheia) e as faixas pretas parecem margem de imagem. Pode ser colagem intencional de clipes CPSC, então é dúvida entre estilo e defeito. |
| 16:25 | Q99 `29550.jpg` | bloqueante | tela_preta | Tela quase toda preta (luminância 6) fora de transição. Só aparecem a faixa de topo 'PULLED FROM SHELVES • CHRISTMAS TOYS' e a legenda 'Source: U.S. CPSC, 2009 (CC BY)'. O clipe de vídeo não carregou ou ficou preto, e o selo 'LEAD PAINT 2007' sumiu. |

21 item(ns) de severidade baixa só no PREQA-visual.json (use --incluir-baixo para listar).

## Sinais automáticos (PIL, sem IA)

- Q01 (0:05): faixa uniforme na borda topo: 6% do quadro, cor RGB(16,15,21)
- Q01 (0:05): faixa uniforme na borda esquerda: 3% do quadro, cor RGB(15,14,20)
- Q17 (2:45): faixa uniforme na borda base: 33% do quadro, cor RGB(13,12,18)
- Q18 (2:55): faixa uniforme na borda base: 5% do quadro, cor RGB(49,30,25)
- Q48 (7:55): faixa uniforme na borda base: 33% do quadro, cor RGB(13,12,18)
- Q64 (10:35): faixa uniforme na borda base: 33% do quadro, cor RGB(13,12,18)
- Q66 (10:55): faixa uniforme na borda base: 33% do quadro, cor RGB(13,12,18)
- Q75 (12:25): faixa uniforme na borda base: 33% do quadro, cor RGB(13,12,18)
- Q85 (14:05): faixa uniforme na borda base: 33% do quadro, cor RGB(13,12,18)
- Q87 (14:25): faixa uniforme na borda base: 33% do quadro, cor RGB(13,12,18)
- Q93 (15:25): faixa uniforme na borda base: 33% do quadro, cor RGB(13,12,18)
- Q99 (16:25): luminância média 6 (< 15: tela preta?)

## Quadros

Q01=0:05, Q02=0:15, Q03=0:25, Q04=0:35, Q05=0:45, Q06=0:55, Q07=1:05, Q08=1:15, Q09=1:25, Q10=1:35, Q11=1:45, Q12=1:55, Q13=2:05, Q14=2:15, Q15=2:25, Q16=2:35, Q17=2:45, Q18=2:55, Q19=3:05, Q20=3:15, Q21=3:25, Q22=3:35, Q23=3:45, Q24=3:55, Q25=4:05, Q26=4:15, Q27=4:25, Q28=4:35, Q29=4:45, Q30=4:55, Q31=5:05, Q32=5:15, Q33=5:25, Q34=5:35, Q35=5:45, Q36=5:55, Q37=6:05, Q38=6:15, Q39=6:25, Q40=6:35, Q41=6:45, Q42=6:55, Q43=7:05, Q44=7:15, Q45=7:25, Q46=7:35, Q47=7:45, Q48=7:55, Q49=8:05, Q50=8:15, Q51=8:25, Q52=8:35, Q53=8:45, Q54=8:55, Q55=9:05, Q56=9:15, Q57=9:25, Q58=9:35, Q59=9:45, Q60=9:55, Q61=10:05, Q62=10:15, Q63=10:25, Q64=10:35, Q65=10:45, Q66=10:55, Q67=11:05, Q68=11:15, Q69=11:25, Q70=11:35, Q71=11:45, Q72=11:55, Q73=12:05, Q74=12:15, Q75=12:25, Q76=12:35, Q77=12:45, Q78=12:55, Q79=13:05, Q80=13:15, Q81=13:25, Q82=13:35, Q83=13:45, Q84=13:55, Q85=14:05, Q86=14:15, Q87=14:25, Q88=14:35, Q89=14:45, Q90=14:55, Q91=15:05, Q92=15:15, Q93=15:25, Q94=15:35, Q95=15:45, Q96=15:55, Q97=16:05, Q98=16:15, Q99=16:25
