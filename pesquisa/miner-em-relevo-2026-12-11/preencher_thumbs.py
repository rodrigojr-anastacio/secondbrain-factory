import csv, os
P = os.path.dirname(os.path.abspath(__file__))
# (texto, tipo_imagem, rosto, cor, composicao)
V = {1:("DO INÍCIO AO FIM","ilustração IA estilo pergaminho (máscara de faraó + pirâmides)","máscara/faraó","dourado/vermelho","texto vermelho enorme em cima, personagem central"),
2:("DO INÍCIO AO FIM","ilustração estilo pergaminho (Dom Pedro II + mapa)","sim (retrato)","dourado/verde/vermelho","mesmo template do 1"),
3:("RUSSIA 862 – 2026","cartoon traço limpo, Putin em 1º plano e cidade em chamas","sim (Putin caricato)","cinza/laranja","texto à direita (país + intervalo de anos), pessoa à esquerda"),
4:("EL FIN DE ROMA","foto-realista IA escura (imperador + ruínas) + selo 4K","sim","preto/dourado","texto pequeno ao centro; selo 4K"),
5:("FRANÇA 843 – 2026","cartoon, Macron + Torre Eiffel/Notre Dame em chamas","sim (Macron caricato)","azul/laranja","mesmo template do 3"),
6:("IMPOSSÍVEL PARA A ÉPOCA","foto-realista IA (mulher egípcia + bloco de pedra içado)","sim","dourado","texto topo esquerda, 3 palavras"),
7:("ONDE TUDO COMEÇOU","foto-realista IA (zigurate + sacerdote)","sim (lado)","bege/dourado","texto grande embaixo, 3 palavras"),
8:("EL FIN DE EGIPTO","foto-realista IA escura (máscara de faraó + pirâmide em chamas) + selo 4K","máscara","preto/dourado","texto central, selo 4K"),
9:("1 TIRO E O MUNDO EXPLODIU","cartoon bonequinho de cabeça redonda + dominó de países + mapa","sim (bonequinho assustado)","vermelho/amarelo","texto direita em 3 linhas, personagem esquerda"),
10:("O FIM DOS INCAS","foto-realista IA (rosto inca + Machu Picchu)","sim (rosto grande)","dourado/preto","texto embaixo, rótulo 'documentário histórico'"),
11:("ALEXANDRIA","foto-realista IA (mulher + porto antigo)","sim","azul/bege","1 palavra enorme embaixo"),
12:("(sem texto) rosto de idoso + túmulo + vulto","foto-real IA de relato de terror","sim (idoso)","verde/cinza","canal de terror, não de história; sem texto"),
13:("ROMA A HISTÓRIA INTEIRA","cartoon bonequinho de cabeça redonda (César) + paisagem","sim (bonequinho)","roxo/dourado","texto direita, bonequinho esquerda"),
14:("DO INÍCIO AO FIM","ilustração estilo pergaminho (rei assírio/babilônico)","sim","azul/dourado","mesmo template do 1"),
15:("SEGUNDA GUERRA MUNDIAL","cartoon cinza (Hitler no palanque, dinossauro) plano e estilizado","sim (caricato)","cinza/vermelho","texto em cima 2 linhas"),
16:("A QUEDA DE ROMA","foto-realista IA (busto de César + Coliseu em chamas)","sim (busto)","preto/laranja","texto centro-baixo, 4 palavras"),
17:("FIM DO EGITO A QUEDA DOS FARAÓS","foto-realista IA (faraó sério + chamas)","sim","dourado/laranja","texto embaixo, subtítulo"),
18:("(sem texto)","foto-realista IA (faraó, sábio grego, centurião, pirâmide, Coliseu)","sim","dourado","grupo de personagens"),
19:("A HISTÓRIA DA INGLATERRA EM 15 MIN DE STONEHENGE A HOJE","cartoon bonequinhos de cabeça redonda + linha do tempo 3000 a.C.–HOJE","sim (bonequinhos)","azul/vermelho","texto grande no topo, tempo embaixo"),
20:("ESFINGE","foto-realista IA (esfinge + máscara dourada) + selo 4K","máscara","dourado","título translúcido no topo"),
21:("A HISTÓRIA DA RÚSSIA 1547","ilustração IA realista (Ivan IV com machado + Kremlin)","sim","dourado/laranja","texto topo, data embaixo"),
22:("IMPÉRIO ROMANO","estilo HQ com foto do apresentador sorrindo + Coliseu","sim (apresentador)","amarelo/vermelho","texto esquerda, rosto direita"),
23:("A HISTÓRIA DO TERRITÓRIO DE ISRAEL 3000 a.C. – 1948","colagem IA com mapa/bandeira/personagens","sim (vários)","azul/laranja","texto topo, muita informação"),
24:("1914–1918 PRIMEIRA GUERRA MUNDIAL","vetorial minimalista (carro em Sarajevo + trincheiras)","não","bege/cinza","texto topo, número de anos grande")}
F = {1:("EGITO ANTIGO","vetorial minimalista (pirâmide sobre fundo degradê)","não","laranja/bege","texto topo, 2 palavras"),
2:("VOCÊ","foto-real IA (homem em armadura entre lanças) + seta","sim","cinza/vermelho","1 palavra com seta"),
3:("MITOLOGIA NÓRDICA","foto-realista IA (deuses na montanha)","sim (pequenos)","azul/cinza","texto embaixo esquerda"),
4:("NÃO ERA PRA EU ESTAR AQUI","foto-real (homem + hospital + vulto)","sim","verde/cinza","texto topo direita, canal de terror"),
5:("LA HISTORIA DEL IMPERIO INCA","foto-realista IA (inca + conquistador + Machu Picchu)","sim","dourado","texto embaixo, selo canal"),
6:("O GRITO DO IPIRANGA O FILME 7 DE SETEMBRO DE 1822","foto-real IA (D. Pedro a mula ao pôr do sol)","sim (pequeno)","laranja/verde","texto direita, 3 linhas"),
7:("STALIN","vetorial minimalista (rosto meio dividido)","sim","cinza/vermelho","1 palavra topo"),
8:("EL JAPÓN FEUDAL","foto-realista IA (samurai + castelo + mapa)","sim","bege/marrom","texto embaixo, 3 palavras"),
9:("(sem texto) idoso + casal em foto antiga","foto-real IA de relato de terror","sim","cinza/marrom","sem texto"),
10:("SIGIRIYA","IA 3D estilizada (homem + rocha)","sim","verde/laranja","1 palavra topo direita"),
11:("LAS EXPEDICIONES CHINAS A AFRICA","foto-realista IA (almirante chinês + mapa)","sim","dourado/azul","texto embaixo, 5 palavras"),
12:("OTOMANOS DA TRIBO AO IMPÉRIO","foto-realista IA (sultão + cerco)","sim","vermelho/dourado","texto topo, 5 palavras")}
O = {1:("2560 a.C. · 30 a.C. | JÁ ERA ANTIGA","bonequinho cabeça redonda (egípcia) + pirâmide","sim","laranja/amarelo","faixa de datas + 2–3 palavras"),
2:("1757 | CHUVA × CANHÃO","bonequinhos face a face (iluminação de tempestade)","sim","azul/amarelo","conflito xvy"),
3:("1891 · 1979 | COROA × TURBANTE","bonequinhos face a face, raio no meio","sim","vermelho/azul/ouro","conflito xvy"),
4:("210 a.C. | IMORTAL?","bonequinho (imperador) + esfera + exército de terracota","sim","marrom/dourado","pergunta"),
5:("1511 · 2026 | NADA MUDOU?","antes × depois, bonequinhos","sim","azul/amarelo","tela dividida"),
6:("DE NOVO? 410","bonequinho chorando + Coliseu em chamas","sim","preto/laranja","pergunta curta"),
7:("TUDO ISSO?","mapa da Rússia vermelho gigante","não","preto/vermelho","mapa + 2 palavras"),
8:("FRANÇA 486 – 2026","bonequinho (rei) + paisagem colorida, estilo igual ao 9","sim","azul/verde","país + intervalo (template antigo)"),
9:("ALEMANHA 9 – 2026","bonequinho + paisagem colorida","sim","azul/verde","país + intervalo (template antigo)"),
10:("1281 | SÓ SORTE?","bonequinho com tocha + onda/tempestade","sim","azul/preto","pergunta"),
11:("IGUAIS?","bonequinho (Douglass) apontando para a janela","sim","azul/marrom","pergunta 1 palavra"),
12:("CADÊ?","bonequinho (guarda) + marcos de fronteira","sim","laranja/verde","pergunta 1 palavra"),
13:("NEM O POLITBURO","bonequinho (Iéltsin) em supermercado","sim","vermelho/amarelo","frase 3 palavras"),
14:("MINHA!","bonequinho (Jaime VI) coroando-se","sim","laranja/vermelho","1 palavra"),
15:("REI DAS ESPANHAS","bonequinho (rei) com 5 coroas","sim","laranja","3 palavras"),
16:("SEM COMPRADOR","bonequinho (guajiro) + sacos de açúcar + navio","sim","laranja/azul","2 palavras")}
rows = list(csv.reader(open(P + '/thumbs-vencedores.csv')))
h = rows[0]; out = [h]
for r in rows[1:]:
    t = {'vencedores-pequenos': V, 'floppados-pequenos': F, 'nossas': O}[r[0]].get(int(r[1]))
    if t:
        r[8] = t[0]; r[9] = len([w for w in t[0].replace('|', ' ').replace('(sem texto)', '').split() if w.strip('–·0123456789.')]) if t[0].startswith('(sem') is False else 0
        r[10], r[11], r[12], r[13] = t[1], t[2], t[3], t[4]
    out.append(r)
csv.writer(open(P + '/thumbs-vencedores.csv', 'w', newline='')).writerows(out)
