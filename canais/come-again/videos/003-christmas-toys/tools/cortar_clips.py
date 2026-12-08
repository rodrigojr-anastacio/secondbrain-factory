#!/usr/bin/env python3
"""cortar_clips.py: recorta os trechos de vídeo real do 003 (sem áudio, H.264, cropdetect p/ tirar tarja preta,
largura ≤ 1920) em public/clips/ e grava midia/clips.json. Fontes e licenças: FONTES abaixo (conferidas em 08/12/2026)."""
import json, subprocess, collections, re, os, sys
V = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B, T, OUT = f"{V}/midia/brutos", f"{V}/midia/terceiros", f"{V}/public/clips"
os.makedirs(OUT, exist_ok=True)
CC = "CC BY 3.0 (YouTube 'Creative Commons Attribution', campo license do .info.json)"
FONTES = {  # chave: (arquivo, título/dono, ano do material, link, tipo, crédito em tela, licença)
 "aqua_cpsc": (f"{B}/cpsc_Wfpv-9XxId4.mp4", "U.S. CPSC, 'CPSC Recall History | Aqua Dots Recall' (2022)", "https://www.youtube.com/watch?v=Wfpv-9XxId4", "liberado", "Source: U.S. CPSC, 2022 (CC BY)", CC),
 "mag_cpsc": (f"{B}/cpsc_SoB8V3wQi34.mp4", "U.S. CPSC, 'CPSC Recall History | High-powered Magnets' (2022)", "https://www.youtube.com/watch?v=SoB8V3wQi34", "liberado", "Source: U.S. CPSC, 2022 (CC BY)", CC),
 "ports": (f"{B}/cpsc_1WQie4cKJLk.mp4", "U.S. CPSC, 'Holiday Toy Safety: CPSC at the Ports' (2018)", "https://www.youtube.com/watch?v=1WQie4cKJLk", "liberado", "Source: U.S. CPSC, 2018 (CC BY)", CC),
 "lab2011": (f"{B}/cpsc_2weOcnXZ2xU.mp4", "U.S. CPSC, 'Tour Our Product Testing Lab' (2011)", "https://www.youtube.com/watch?v=2weOcnXZ2xU", "liberado", "Source: U.S. CPSC, 2011 (CC BY)", CC),
 "lab2022": (f"{B}/cpsc_WqvNZ338cQ4.mp4", "U.S. CPSC, '#CPSC50 | NPTEC Montage' (2022)", "https://www.youtube.com/watch?v=WqvNZ338cQ4", "liberado", "Source: U.S. CPSC, 2022 (CC BY)", CC),
 "town2009": (f"{B}/cpsc_5nRGf_e4I_E.mp4", "U.S. CPSC, 'Town Hall Meeting: Toy Safety', Nova York, 17/11/2009", "https://www.youtube.com/watch?v=5nRGf_e4I_E", "liberado", "Source: U.S. CPSC, 2009 (CC BY)", CC),
 "cpsc50": (f"{B}/cpsc_eLtQlbNyJiQ.mp4", "U.S. CPSC, 'CPSC 50th Anniversary | 50 Years of Service' (2022)", "https://www.youtube.com/watch?v=eLtQlbNyJiQ", "liberado", "Source: U.S. CPSC, 2022 (CC BY)", CC),
 "welcome": (f"{B}/cpsc_Iqyo8i9hGDM.mp4", "U.S. CPSC, 'Welcome to CPSC' (filme de c. fim dos anos 1970; PSA Archive, postado 2023)", "https://www.youtube.com/watch?v=Iqyo8i9hGDM", "liberado", "Source: U.S. CPSC, c. 1978 (CC BY)", CC),
 "risks": (f"{B}/cpsc_L5eX6xLiZMg.mp4", "U.S. CPSC, 'To Eliminate All Unreasonable Risks' (Creative Arts Studio p/ CPSC, c. 1974)", "https://www.youtube.com/watch?v=L5eX6xLiZMg", "liberado", "Source: U.S. CPSC, c. 1974 (CC BY)", CC),
 "claus": (f"{B}/cpsc_X8HSsB350QU.mp4", "FDA Bureau of Product Safety, 'Safety Claus' (PSA, início dos anos 1970; CPSC PSA Archive)", "https://www.youtube.com/watch?v=X8HSsB350QU", "liberado", "Source: U.S. FDA Bureau of Product Safety, early 1970s (CC BY via CPSC)", CC),
 "sadie": (f"{B}/cpsc_pC2umB8tSpM.mp4", "U.S. CPSC, 'Santa's Helper - Safety Sadie' (PSA, anos 1970)", "https://www.youtube.com/watch?v=pC2umB8tSpM", "liberado", "Source: U.S. CPSC, 1970s (CC BY)", CC),
 "nye": (f"{B}/cpsc_5GxmZ6p0O4I.mp4", "U.S. CPSC, 'Louis Nye Toy Safety PSAs' (anos 1970)", "https://www.youtube.com/watch?v=5GxmZ6p0O4I", "liberado", "Source: U.S. CPSC, 1970s (CC BY)", CC),
 "brown": (f"{B}/cpsc_vXWSN1ZdneI.mp4", "U.S. CPSC, 'CPSC 50th Anniversary | Chair Ann Brown 1994-2001' (2022)", "https://www.youtube.com/watch?v=vXWSN1ZdneI", "liberado", "Source: U.S. CPSC, 2022 (CC BY)", CC),
 "stratton": (f"{B}/cpsc_yxT7-EbPG0M.mp4", "U.S. CPSC, 'CPSC 50th Anniversary | Chair Hal Stratton 2002-2006' (2022)", "https://www.youtube.com/watch?v=yxT7-EbPG0M", "liberado", "Source: U.S. CPSC, 2022 (CC BY)", CC),
 "newsreel45": (f"{B}/ia_1945-12-10_Christmas_Brings_Joy_To_Everyone.mp4", "Universal Newsreel, 'Christmas Brings Joy To Everyone', 10/12/1945", "https://archive.org/details/1945-12-10_Christmas_Brings_Joy_To_Everyone", "liberado", "Source: Universal Newsreel, 1945 (public domain)", "Public domain (Universal Newsreels doados aos EUA/NARA; licenseurl publicdomain no item)"),
 "blast46": (f"{B}/ia_1946-07-08_First_Pictures_Atomic_Blast.mp4", "Universal Newsreel, 'First Pictures Atomic Blast!', 08/07/1946 (Operation Crossroads, Exército e Marinha)", "https://archive.org/details/1946-07-08_First_Pictures_Atomic_Blast", "liberado", "Source: Universal Newsreel, 1946 (public domain)", "Public domain (Universal Newsreels; licenseurl publicdomain)"),
 "atom53": (f"{B}/ia_isforAto1953.mp4", "John Sutherland Productions p/ General Electric, 'A Is for Atom' (1953)", "https://archive.org/details/isforAto1953", "liberado", "Source: 'A Is for Atom', 1953 (public domain)", "Public domain (marca PD no item; copyright não renovado). ALERTA: filme patrocinado pela GE; não usar o letreiro final com a logo"),
 "bikini49": (f"{B}/ia_BikiniRadiobiologicalLaboratory.mp4", "U.S. Atomic Energy Commission / Univ. of Washington / USAF, 'Bikini Radiobiological Laboratory' (1949)", "https://archive.org/details/BikiniRadiobiologicalLaboratory", "liberado", "Source: U.S. Atomic Energy Commission, 1949 (public domain)", "Public domain (obra federal; marca PD no item, cópia do NARA)"),
 "oakridge47": (f"{B}/ia_111-adc-10043.mp4", "U.S. Army Signal Corps, 'Atomic Energy Plant' (Oak Ridge/Clinton Laboratories, 28/04/1947), NARA 111-ADC-10043", "https://archive.org/details/111-adc-10043", "liberado", "Source: U.S. Army Signal Corps, 1947 (public domain)", "Public domain (obra federal, NARA RG 111)"),
 "control60": (f"{B}/ia_ControllingAtomicEnergy.mp4", "United World Films / Handel Film Corp., 'Controlling Atomic Energy' (1960)", "https://archive.org/details/ControllingAtomicEnergy", "liberado", "Source: United World Films, 1960 (public domain)", "Public domain (marca PD no item). ALERTA: título traz aviso de copyright MCMLX; PD depende de não renovação (não conferido no Copyright Office)"),
 # terceiros
 "elmo_ad": (f"{T}/yt_0rKuuO9YMQQ.mp4", "Tyco Preschool, comercial de TV 'Tickle Me Elmo' (1996), upload 'Echoes of PlayTime'", "https://www.youtube.com/watch?v=0rKuuO9YMQQ", "terceiro", "Source: Tyco TV ad, 1996", "Terceiro, fair use (≤ 5 s, sem áudio, moldura, comentário)"),
 "wtol96": (f"{T}/yt_teAiBuTx8-o.mp4", "WTOL 11 (Toledo, OH), reportagem de 29/11/1996 'The early bird gets the Elmo' (WTOL 11 Vault)", "https://www.youtube.com/watch?v=teAiBuTx8-o", "terceiro", "Source: WTOL 11, 1996", "Terceiro, fair use. ALERTA: emissora Tegna; Content ID possível"),
 "cbs8_99": (f"{T}/ia_PWqoDAWsL-Y.mkv", "News 8 / KFMB San Diego, hot toys 1999 (espelho no Internet Archive do canal CBS 8 San Diego)", "https://archive.org/details/youtube-PWqoDAWsL-Y", "terceiro", "Source: KFMB News 8 San Diego, 1999", "Terceiro, fair use. ALERTA: afiliada CBS (Tegna); Content ID possível"),
 "furby_ad": (f"{T}/yt_KzZNzWYFe5M.mp4", "Tiger Electronics, comercial de TV 'Furby' (1998)", "https://www.youtube.com/watch?v=KzZNzWYFe5M", "terceiro", "Source: Tiger Electronics TV ad, 1998", "Terceiro, fair use"),
 "pw99": (f"{T}/yt_PWOFcivTPVE.mp4", "Fisher-Price, comercial 'Power Wheels' (1999)", "https://www.youtube.com/watch?v=PWOFcivTPVE", "terceiro", "Source: Power Wheels TV ad, 1999", "Terceiro, fair use"),
 "pw92": (f"{T}/yt_NADftDUn458.mp4", "Kransco, comercial 'Power Wheels Jeep' (1992)", "https://www.youtube.com/watch?v=NADftDUn458", "terceiro", "Source: Power Wheels TV ad, 1992", "Terceiro, fair use"),
 "cpk83": (f"{T}/yt_-lHVPTjtS8E.mp4", "Coleco, comercial 'Cabbage Patch Kids' (1983), upload Retropolis", "https://www.youtube.com/watch?v=-lHVPTjtS8E", "terceiro", "Source: Coleco TV ad, 1983", "Terceiro, fair use. Obs.: marca d'água 'Retropolis' no canto"),
 "cpknews83": (f"{T}/yt_QRVhdrU1joA.mp4", "Telejornal local de dezembro de 1983 sobre a corrida às Cabbage Patch Kids (Wilkes-Barre, PA e Clifton, NJ), upload Retropond", "https://www.youtube.com/watch?v=QRVhdrU1joA", "terceiro", "Source: local TV news, Dec. 1983", "Terceiro, fair use. ALERTA: emissora de origem não identificada no upload"),
 "snack96": (f"{T}/yt_7klOSs47QiU.mp4", "Mattel, comercial 'Cabbage Patch Kids Snacktime Kids' (1996), upload Retropolis", "https://www.youtube.com/watch?v=7klOSs47QiU", "terceiro", "Source: Mattel TV ad, 1996", "Terceiro, fair use. Obs.: marca d'água 'Retropolis'"),
 "magnetix05": (f"{T}/yt_eC5rlSGjYVw.mp4", "RoseArt, comercial 'Magnetix MagnaWorld' (2005)", "https://www.youtube.com/watch?v=eC5rlSGjYVw", "terceiro", "Source: RoseArt TV ad, 2005", "Terceiro, fair use"),
 "aqua07": (f"{T}/yt_nHh0so2Rb1Q.mp4", "Spin Master/Moose, comercial 'Aqua Dots' (2007)", "https://www.youtube.com/watch?v=nHh0so2Rb1Q", "terceiro", "Source: Aqua Dots TV ad, 2007", "Terceiro, fair use"),
 "wwii": (f"{T}/yt_RYk76VF2AmU.mp4", "The National WWII Museum, 'Atomic Energy Lab | From the Collection' (vídeo do museu)", "https://www.youtube.com/watch?v=RYk76VF2AmU", "terceiro", "Source: The National WWII Museum", "Terceiro (museu), fair use; licença padrão do YouTube"),
}
# (arquivo, item, fonte, in_s, dur_s, mostra)
CLIPS = [
 # 1 Gilbert U-238
 ("rv_gilbert_1","1-gilbert","wwii",12.5,3.0,"Kit Gilbert U-238 aberto sobre a mesa do museu (tampa com ilustração do menino)"),
 ("rv_gilbert_2","1-gilbert","wwii",24.5,3.0,"Tampa vermelha com 'GILBERT U-238' em close"),
 ("rv_gilbert_3","1-gilbert","wwii",28.5,3.0,"Letreiro 'Atomic Energy Lab' na tampa do kit"),
 ("rv_gilbert_4","1-gilbert","wwii",68.5,3.0,"Interior do kit: instrumentos e compartimentos em close"),
 ("rv_gilbert_5","1-gilbert","wwii",76.5,3.0,"Potes de amostras de minério do kit"),
 ("rv_gilbert_6","1-gilbert","wwii",88.5,3.0,"Manuais do kit ('Atomic Energy', 'Prospecting for Uranium')"),
 ("rv_gilbert_7","1-gilbert","atom53",234.0,3.0,"Animação: três átomos U-234, U-235 e U-238 lado a lado"),
 ("rv_gilbert_8","1-gilbert","atom53",522.0,3.0,"Animação: pirâmide laranja com o rótulo 'URANIUM'"),
 ("rv_gilbert_9","1-gilbert","atom53",534.0,3.0,"Animação: pirâmide de U-238 ao lado de um grão de U-235"),
 ("rv_gilbert_10","1-gilbert","atom53",606.0,3.0,"Animação: placas 'URANIUM 92' com U-235 e U-238"),
 ("rv_gilbert_11","1-gilbert","atom53",54.5,3.0,"Animação: gigante de energia atômica de braços cruzados"),
 ("rv_gilbert_12","1-gilbert","atom53",648.0,3.0,"Animação: diagrama reator → caldeira → turbina → gerador"),
 ("rv_gilbert_13","1-gilbert","blast46",246.0,2.5,"B-29 em voo sobre nuvens rumo ao teste de Bikini (1946)"),
 ("rv_gilbert_14","1-gilbert","blast46",324.5,3.0,"Clarão e domo da bomba no horizonte do mar (Bikini, 1946)"),
 ("rv_gilbert_15","1-gilbert","blast46",361.0,3.0,"Cogumelo atômico subindo ao longe"),
 ("rv_gilbert_16","1-gilbert","blast46",376.0,3.0,"Cogumelo atômico grande, quadro cheio"),
 ("rv_gilbert_17","1-gilbert","bikini49",1109.0,3.0,"Painel de contador de radiação de laboratório (1949)"),
 ("rv_gilbert_18","1-gilbert","bikini49",1118.0,3.0,"Mãos manipulando amostras sob o contador"),
 ("rv_gilbert_19","1-gilbert","bikini49",1032.0,3.0,"Bancada de laboratório com instrumentos"),
 ("rv_gilbert_20","1-gilbert","bikini49",946.0,3.0,"Pesquisadora ao microscópio no laboratório"),
 ("rv_gilbert_21","1-gilbert","oakridge47",264.0,3.0,"Técnicos ajoelhados medindo radiação com detector portátil (Oak Ridge)"),
 ("rv_gilbert_22","1-gilbert","oakridge47",270.0,3.0,"Detector portátil de radiação em uso, close"),
 ("rv_gilbert_23","1-gilbert","oakridge47",222.0,3.0,"Contador numérico e cronômetro na mão, close"),
 ("rv_gilbert_24","1-gilbert","oakridge47",66.0,3.0,"Placa 'DANGER - DO NOT OPERATE' em máquina"),
 ("rv_gilbert_25","1-gilbert","oakridge47",288.0,3.0,"Placa 'PROHIBITED AREA' das Clinton Laboratories"),
 ("rv_gilbert_26","1-gilbert","oakridge47",18.0,3.0,"Fileiras de frascos/cilindros metálicos numa bancada"),
 ("rv_gilbert_27","1-gilbert","control60",195.0,3.0,"Detector de radiação portátil com mostrador, close (1960)"),
 ("rv_gilbert_28","1-gilbert","control60",291.0,2.5,"Mão segurando pequena amostra (esfera/minério), close"),
 ("rv_gilbert_30","1-gilbert","claus",26.5,2.5,"Caixa 'CHEMISTRY LAB' na oficina do Papai Noel (PSA de segurança, anos 70)"),
 ("rv_gilbert_31","1-gilbert","claus",28.5,1.8,"Papai Noel segura a caixa do 'Chemistry Lab' com crianças ilustradas"),
 # 2 Cabbage Patch 1983
 ("rv_cpk83_1","2-cpk1983","cpknews83",0.3,3.0,"Loja lotada em 1983, multidão diante das prateleiras"),
 ("rv_cpk83_2","2-cpk1983","cpknews83",4.0,3.0,"Caixa da Cabbage Patch Kid nas mãos de um comprador"),
 ("rv_cpk83_3","2-cpk1983","cpknews83",8.5,3.0,"Empurra-empurra de compradores em Wilkes-Barre, PA"),
 ("rv_cpk83_4","2-cpk1983","cpknews83",24.0,3.0,"Multidão de compradores entrando na loja"),
 ("rv_cpk83_5","2-cpk1983","cpknews83",28.5,3.0,"Boneca Cabbage Patch em close"),
 ("rv_cpk83_6","2-cpk1983","cpknews83",72.0,3.0,"Corredor de loja tomado de gente"),
 ("rv_cpk83_7","2-cpk1983","cpk83",18.0,3.0,"Comercial de 1983: boneca Cabbage Patch de óculos em close"),
 ("rv_cpk83_8","2-cpk1983","cpk83",27.0,2.5,"Comercial: boneca na folha de repolho com o logotipo Cabbage Patch Kids (Coleco)"),
 # 3 Snacktime
 ("rv_snack_1","3-snacktime","snack96",4.5,3.0,"Comercial: boneca Snacktime com batata na boca (mecanismo que mastiga)"),
 ("rv_snack_2","3-snacktime","snack96",13.5,1.5,"Boca da boneca Snacktime em close"),
 ("rv_snack_3","3-snacktime","snack96",25.5,3.0,"Duas bonecas Snacktime com os petiscos de plástico (estúdio)"),
 ("rv_snack_4","3-snacktime","brown",16.5,2.5,"Ann Brown, presidente da CPSC em 1994–2001, em entrevista por vídeo (2022)"),
 # 4 Tickle Me Elmo
 ("rv_elmo_1","4-elmo","elmo_ad",4.0,2.5,"Comercial de 1996: rosto do Tickle Me Elmo em close"),
 ("rv_elmo_2","4-elmo","elmo_ad",13.0,2.0,"Comercial: Elmo de pelúcia rindo, close"),
 ("rv_elmo_3","4-elmo","elmo_ad",25.0,2.5,"Comercial: linha de pelúcias Sesame Street com 'Tickle Me Elmo' (Tyco)"),
 ("rv_elmo_4","4-elmo","wtol96",0.5,3.0,"Fila de madrugada diante da loja, 29/11/1996"),
 ("rv_elmo_5","4-elmo","wtol96",4.0,3.0,"Multidão de casacos esperando no escuro"),
 ("rv_elmo_6","4-elmo","wtol96",36.0,3.0,"Compradores avançando pelos corredores com carrinhos"),
 ("rv_elmo_7","4-elmo","wtol96",52.5,3.0,"Tickle Me Elmo na caixa, close"),
 ("rv_elmo_8","4-elmo","wtol96",64.5,3.0,"Corredor de brinquedos lotado de compradores"),
 ("rv_elmo_9","4-elmo","town2009",6.0,2.5,"Loja de brinquedos cheia na Times Square (2009)"),
 # 5 Furby / NSA
 ("rv_furby_1","5-furby","furby_ad",1.5,3.0,"Comercial de 1998: olhos e bico do Furby se mexendo, close"),
 ("rv_furby_2","5-furby","furby_ad",9.0,1.5,"Comercial: Furby cinza e rosa em close"),
 ("rv_furby_3","5-furby","furby_ad",27.0,1.5,"Comercial: quatro Furbys em grade"),
 ("rv_furby_4","5-furby","oakridge47",391.0,2.8,"Cartaz 'PROTECT Your Country's SECRETS!' (1947), para o segredo de Estado"),
 ("rv_furby_5","5-furby","cbs8_99",18.5,2.5,"Prateleiras de brinquedos lotadas no Natal de 1999"),
 # 6 Power Wheels
 ("rv_pw_1","6-powerwheels","pw92",1.5,3.0,"Comercial de 1992: Jeep Power Wheels vermelho em close, sem criança"),
 ("rv_pw_2","6-powerwheels","pw92",6.0,3.0,"Roda e lateral do Jeep elétrico"),
 ("rv_pw_3","6-powerwheels","pw92",12.0,2.5,"Roda do Power Wheels na terra"),
 ("rv_pw_4","6-powerwheels","pw92",24.0,3.0,"Dois Jeeps Power Wheels (rosa e vermelho) em estúdio"),
 ("rv_pw_5","6-powerwheels","pw99",3.0,3.0,"Comercial de 1999: crianças andando em Power Wheels no quintal (plano aberto)"),
 ("rv_pw_6","6-powerwheels","pw99",15.0,1.5,"Comercial de 1999: veículos Power Wheels no gramado"),
 ("rv_pw_7","6-powerwheels","cbs8_99",0.0,3.0,"Criança de costas num carrinho elétrico no corredor da loja (1999)"),
 ("rv_pw_8","6-powerwheels","newsreel45",59.5,2.5,"1945: crianças pedalando carrinhos de brinquedo numa loja (antepassado do carro elétrico)"),
 # 7 Magnetix
 ("rv_mag_1","7-magnetix","magnetix05",4.0,2.5,"Comercial de 2005: cidade montada com Magnetix MagnaWorld"),
 ("rv_mag_2","7-magnetix","magnetix05",15.0,3.0,"Torre-relógio de peças magnéticas"),
 ("rv_mag_3","7-magnetix","magnetix05",18.0,3.0,"Prédios coloridos de Magnetix com carrinhos"),
 ("rv_mag_4","7-magnetix","mag_cpsc",3.5,3.5,"Lata de ímãs esféricos recolhidos (recall CPSC 2021; ilustra ímãs pequenos, não é Magnetix)"),
 ("rv_mag_5","7-magnetix","mag_cpsc",10.0,3.5,"Pirâmide de esferas magnéticas na lata, close"),
 ("rv_mag_6","7-magnetix","stratton",12.0,2.5,"Hal Stratton, presidente da CPSC em 2002–2006, em entrevista por vídeo (2022)"),
 # 8 Aqua Dots
 ("rv_aqua_1","8-aquadots","aqua_cpsc",0.5,3.0,"Pote de Aqua Dots tombado com contas espalhadas (cartela de recall da CPSC, 2007)"),
 ("rv_aqua_2","8-aquadots","aqua_cpsc",4.0,3.5,"Pote de Aqua Dots com rótulo, close"),
 ("rv_aqua_3","8-aquadots","aqua_cpsc",10.0,3.5,"Contas coloridas rolando na mesa"),
 ("rv_aqua_4","8-aquadots","aqua07",0.0,3.0,"Comercial de 2007: caneta colocando contas Aqua Dots na bandeja"),
 ("rv_aqua_5","8-aquadots","aqua07",8.5,3.0,"Comercial: mão montando figura de contas na bandeja"),
 ("rv_aqua_6","8-aquadots","aqua07",36.0,3.0,"Comercial: tigelas cheias de contas coloridas ('675 Aqua Dots')"),
 # 9 chumbo 2007 → CPSIA
 ("rv_chumbo_1","9-chumbo-cpsia","ports",0.3,2.8,"Armazém do porto com pilhas de caixas e bandeira dos EUA"),
 ("rv_chumbo_2","9-chumbo-cpsia","ports",4.0,2.0,"Mãos abrindo caixa de brinquedos importados"),
 ("rv_chumbo_3","9-chumbo-cpsia","ports",26.0,2.2,"Inspetor federal examinando caixa no chão do armazém"),
 ("rv_chumbo_4","9-chumbo-cpsia","ports",40.5,2.8,"Corredor entre paletes de caixas com inspetoras ao fundo"),
 ("rv_chumbo_5","9-chumbo-cpsia","ports",48.2,2.0,"Caminhão com contêiner no porto"),
 ("rv_chumbo_6","9-chumbo-cpsia","ports",50.2,2.5,"Empilhadeira entre paletes de caixas"),
 ("rv_chumbo_7","9-chumbo-cpsia","ports",60.0,2.0,"Tela do analisador XRF (detector de chumbo), close"),
 ("rv_chumbo_8","9-chumbo-cpsia","ports",76.5,2.8,"Analisador XRF encostado em caixas de brinquedo"),
 ("rv_chumbo_9","9-chumbo-cpsia","ports",80.2,1.8,"Analisador XRF na mão, close"),
 ("rv_chumbo_10","9-chumbo-cpsia","lab2011",16.5,3.0,"Laboratório da CPSC: tela de análise com leitura de Pb (ppm) em plástico"),
 ("rv_chumbo_11","9-chumbo-cpsia","lab2011",144.0,3.0,"Engenheiro da CPSC com trenzinho de brinquedo em teste"),
 ("rv_chumbo_12","9-chumbo-cpsia","lab2011",160.0,3.0,"Brinquedo de argolas coloridas no laboratório"),
 ("rv_cpsia_1","9-chumbo-cpsia","cpsc50",28.2,2.5,"Cartela 'Consumer Product Safety Improvement Act 2008' (vídeo dos 50 anos da CPSC)"),
 ("rv_cpsia_2","9-chumbo-cpsia","town2009",102.5,3.0,"Corredor de brinquedos com compradores, Natal de 2009 (pós-lei)"),
 ("rv_cpsia_3","9-chumbo-cpsia","town2009",106.0,3.0,"Corredor de loja de brinquedos, plano aberto"),
 ("rv_cpsia_4","9-chumbo-cpsia","town2009",44.0,2.5,"Cartaz '4 Keys to Holiday Toy Safety' da CPSC"),
 ("rv_cpsia_5","9-chumbo-cpsia","town2009",4.0,2.0,"Times Square no inverno de 2009"),
 # geral: Natal / agência
 ("rv_natal_1","geral-natal","claus",14.2,2.0,"Painel 'NAUGHTY / NICE' na oficina do Papai Noel"),
 ("rv_natal_2","geral-natal","claus",16.5,2.5,"Papai Noel na oficina de brinquedos colorida"),
 ("rv_natal_3","geral-natal","claus",20.0,2.0,"Soldadinho de chumbo gigante ao lado do Papai Noel"),
 ("rv_natal_4","geral-natal","claus",24.2,2.0,"Boneca de vestido branco no balcão do Papai Noel"),
 ("rv_natal_5","geral-natal","sadie",28.5,3.0,"Seção de brinquedos de loja nos anos 70 com placa 'TO SANTA'"),
 ("rv_natal_6","geral-natal","sadie",39.5,2.2,"Fila de crianças para ver o Papai Noel (plano aberto, crianças de costas)"),
 ("rv_natal_7","geral-natal","nye",24.0,2.0,"Mãos examinando brinquedo, close"),
 ("rv_natal_8","geral-natal","nye",36.0,2.0,"Mãos com gatinho de brinquedo branco"),
 ("rv_natal_9","geral-natal","nye",64.0,1.8,"Caixa de papelão cheia de brinquedos"),
 ("rv_natal_10","geral-natal","nye",78.5,2.0,"Dinossauro de brinquedo metálico cheio de pontas sobre a mesa"),
 ("rv_natal_11","geral-natal","newsreel45",40.0,3.0,"1945: multidão de compradores de Natal com Papai Noel"),
 ("rv_natal_12","geral-natal","newsreel45",54.0,3.0,"1945: crianças em cavalinhos de balanço na loja"),
 ("rv_natal_13","geral-natal","newsreel45",74.0,2.8,"1945: meninos diante de uma maquete de trem elétrico"),
 ("rv_natal_14","geral-natal","newsreel45",81.0,2.8,"1945: maquete de trem com ponte metálica, criança ao fundo"),
 ("rv_natal_15","geral-natal","newsreel45",90.0,2.5,"1945: Papai Noel com crianças"),
 ("rv_cpsc_1","geral-cpsc","welcome",36.0,3.0,"Porta de vidro 'Welcome to the U.S. Consumer Product Safety Commission'"),
 ("rv_cpsc_2","geral-cpsc","welcome",145.0,2.5,"Mãos digitando num terminal (relatos de acidente), close"),
 ("rv_cpsc_3","geral-cpsc","welcome",204.0,2.0,"Máquina de teste de impacto com capacete no laboratório da CPSC (anos 70)"),
 ("rv_cpsc_4","geral-cpsc","welcome",272.0,3.0,"Funcionária folheia o Federal Register"),
 ("rv_cpsc_5","geral-cpsc","welcome",216.0,3.0,"Teste de impacto com vidro estilhaçado"),
 ("rv_cpsc_6","geral-cpsc","risks",144.0,3.0,"Computador 'DATA 100' de relatórios de acidentes (anos 70)"),
 ("rv_cpsc_7","geral-cpsc","risks",530.0,3.0,"Atendentes da linha direta da CPSC ao telefone"),
 ("rv_cpsc_8","geral-cpsc","risks",672.0,3.0,"Equipamento de laboratório de testes, close"),
 ("rv_cpsc_9","geral-cpsc","risks",680.0,3.0,"Gráfico de dano a tecido × tempo de exposição"),
 ("rv_cpsc_10","geral-cpsc","lab2022",36.0,2.0,"Pato de borracha nas mãos de técnico de laboratório da CPSC"),
 ("rv_cpsc_11","geral-cpsc","lab2022",38.0,2.0,"Imagem de raio X de produto no monitor do laboratório"),
 ("rv_cpsc_12","geral-cpsc","lab2022",22.0,2.0,"Laboratório de testes da CPSC (NPTEC)"),
]

def probe(f):
    o = subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip().split(",")
    return int(o[0]), int(o[1])

def cropdetect(src, ini, dur):
    r = subprocess.run(["ffmpeg","-v","info","-ss",str(ini),"-i",src,"-t",str(dur),"-vf","cropdetect=24:2:0","-an","-f","null","-"],capture_output=True,text=True).stderr
    c = collections.Counter(re.findall(r"crop=(\d+:\d+:\d+:\d+)", r))
    return c.most_common(1)[0][0] if c else None

def hms(s):
    m, s = divmod(s, 60); return f"{int(m)}:{s:04.1f}"

out = []
only = set(sys.argv[1:])
for nome, item, fk, ini, dur, mostra in CLIPS:
    src, dono, link, tipo, cred, lic = FONTES[fk]
    dst = f"{OUT}/{nome}.mp4"
    if not only or nome in only:
        w0, h0 = probe(src)
        cr = cropdetect(src, ini, dur)
        vf = []
        if cr:
            cw, ch, cx, cy = map(int, cr.split(":"))
            if (cw < 0.9 * w0 or ch < 0.9 * h0) and cw >= 320:
                vf.append(f"crop={cw}:{ch}:{cx}:{cy}")
        if fk in ("aqua_cpsc", "mag_cpsc"):  # tira a cartela lateral da CPSC (recorte 4:3 do lado direito)
            vf = ["crop=1200:900:720:120"]
        vf.append("scale='if(lt(iw,640),640,min(1920,iw))':-2:flags=lanczos")
        vf.append("format=yuv420p")
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(ini),"-i",src,"-t",str(dur),"-an","-vf",",".join(vf),
                        "-c:v","libx264","-preset","medium","-crf","18","-r","30",dst],check=True)
    w, h = probe(dst)
    d = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",dst],capture_output=True,text=True).stdout)
    out.append(dict(arquivo=f"{nome}.mp4", vaga=nome, item=item, dur=round(d,2), tipo=tipo, cred=cred, mostra=mostra,
                    origem=dono, inout=f"{hms(ini)}–{hms(ini+dur)}", ini=ini, largura=w, altura=h, link=link,
                    licenca=lic, licenca_conferida="08/12/2026"))
json.dump(out, open(f"{V}/midia/clips.json","w"), ensure_ascii=False, indent=1)
print(len(out), "recortes;", sum(x["dur"] for x in out if x["tipo"]=="terceiro"), "s de terceiro;",
      "menor largura", min(x["largura"] for x in out))
