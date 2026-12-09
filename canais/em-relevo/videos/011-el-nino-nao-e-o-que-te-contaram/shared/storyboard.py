# Storyboard do 010 (Em Relevo, temporada Super El Niño, E3: por que o calor do Super El Niño parou antes de São Paulo): plano por bloco
# -> shared/storyboard.json, shared/cenas.json e STORYBOARD.md. Etapa 1 (05/12/2026). Tempos ESTIMADOS (hook 3,3 pal/s, corpo 2,9 pal/s);
# a etapa 2 amarra cada evento à palavra no Whisper (build_cues do 006–009) e grava cues.json.
# Nada aqui é imagem gerada por IA: relevo/satélite NASA Blue Marble NG (GIBS) + ETOPO/SRTM; temperatura máxima medida NOAA CPC (cálculo nosso,
# dados/cpc/*.npz); chuva NASA GPM IMERG (dados/nasa/); série ERA5/Copernicus (dados/era5/); termômetro do Pacífico NOAA OISST; satélite
# GOES-19 GeoColor (NOAA/NESDIS/STAR, domínio público; dl/goes/, 26/11–05/12/2026); fotos reais da Agência Brasil (CC BY 3.0 BR) e Commons
# com licença conferida. Créditos SÓ na descrição; na tela só LUGAR · DATA.
# Estilos (visual v2 do 002/005–009): A = satélite (Blue Marble + relevo), B = relevo editorial (navy) para dado/rótulo,
# G = dado sobre o relevo (Tmax CPC em brasa × azul; IMERG em azul), doc = papel claro (barras, linhas, documento).
# ASSINATURA 1: A LINHA — o campo de Tmax medido (CPC) pintado sobre o bloco 3D do Centro-Sul: vermelho ao norte, azul ao sul, e a LINHA
#   (isolinha 0 °C da anomalia, suavizada) desenhada em branco; pinos das capitais com o valor (b03, b06–b08, b15–b19, b24–b26, b37). Thumb A
#   é a foto do lado quente; o mapa é o mesmo dado.
# ASSINATURA 2: A FAIXA DE CHUVA — IMERG set–nov/2026 em gradiente azul real sobre o mesmo bloco, a faixa MS–PR–SP–sul de GO/MG; quando as duas
#   camadas se sobrepõem, a linha do calor corre na borda norte da faixa (b10–b13, b17–b18, b37). Mesma peça da Thumb B.
# ASSINATURA 3: O TERMÔMETRO DO PACÍFICO (temporada) — faixa Niño 3.4 no globo + valor do dia (b09).
# ASSINATURA 4: OS DOIS VERÕES — duas colunas 1983 × 2024 com os dias de calor contados por capital (pontos que acendem, 1 ponto = 1 dia),
#   e a régua "normal ≈ 9–10" (b05, b28–b32, b38–b39). Mesma ideia da Thumb C ("2×").
# Sensibilidade: sem vítimas, sem pessoas em sofrimento, sem TV; enchente de 1983 só como rua/rio alagado de longe; legenda neutra LUGAR · DATA.
import json
from pathlib import Path
A = Path(__file__).parent; R = A.parent
bl = {b["id"]: b for b in json.load(open(A / "blocos.json"))}

AB = "dl/abr/"; AB2 = "dl/abr2/"; GO = "dl/goes/"
F_BSB = AB2 + "pzzb5237.jpg"          # Agência Brasil, Fabio Rodrigues-Pozzebom, Brasília 30/08/2026 (dia mais quente do ano), CC BY 3.0 BR — baixada (6000 px)
F_BSB2 = AB2 + "pzzb5391.jpg"         # idem, mesma série (sombrinha sob sol, Museu Nacional) — baixada
F_SP_IBI = AB + "_int8789.jpg"        # Agência Brasil, Paulo Pinto, Ibirapuera/SP 09/09/2026, chuva forte, CC BY 3.0 BR — baixada
F_SP_TR = AB + "_int8926.jpg"         # Agência Brasil, Paulo Pinto, trânsito sob chuva em SP 10/09/2026 — baixada
F_SP_PED = AB + "_int9067.jpg"        # Agência Brasil, Paulo Pinto, pedestres com guarda-chuva em SP 10/09/2026 — baixada
F_RON = "dl/fotos/rondonopolis-calor-ago2026.jpg"   # A BAIXAR: foto de calor em Rondonópolis/MT fim de ago/2026 (Agência Brasil/Gov. MT com licença); plano B: F_BSB2
F_CUI = "dl/fotos/cuiaba-calor-set2026.jpg"         # A BAIXAR: Cuiabá na onda de calor de set/2026 (Agência Brasil/Secom MT CC BY); plano B: F_BSB2 com outro recorte
F_GYN = "dl/fotos/goiania-calor-2026.jpg"           # A BAIXAR: Goiânia sob sol/seca set–out/2026 (Agência Brasil/Commons, licença conferida)
F_PMW = "dl/fotos/palmas-calor.jpg"                 # A BAIXAR: Palmas/TO (Commons, licença conferida), sol forte, sem gente em close
F_CGR = "dl/fotos/campo-grande-chuva-dez2026.jpg"   # A BAIXAR: Campo Grande na frente de 03–04/12/2026 (Agência Brasil/Gov. MS/Prefeitura com licença); plano B: GOES 04/12
F_BH = "dl/fotos/bh-temporal-2026.jpg"              # A BAIXAR: temporal em BH out–nov/2026 (Agência Brasil/PBH com licença), rua molhada, sem vítimas
F_RIO = "dl/fotos/rio-chuva-2026.jpg"               # A BAIXAR: Rio sob chuva out/2026 (Agência Brasil CC BY)
F_SP23 = "dl/fotos/sp-calor-nov2023.jpg"            # A BAIXAR: SP na onda de calor de 13/11/2023 (Agência Brasil CC BY: Paulo Pinto/Rovena Rosa costumam cobrir); plano B: Commons Piracicaba 13/11/2023 já olhado (só céu)
F_POA23 = "dl/fotos/porto-alegre-chuva-2023.jpg"    # A BAIXAR: Guaíba cheio em set–nov/2023 (Agência Brasil CC BY), sem vítimas
F_1983 = "dl/fotos/enchente-1983-sul.jpg"           # A BAIXAR: enchente de 1983 no Sul (Arquivo Nacional/Commons com licença), rua alagada de longe, sem vítimas
F_2014 = "dl/fotos/cantareira-2014.jpg"             # A BAIXAR: represa do Cantareira seca em 2014 (Agência Brasil CC BY)
F_SOL = "dl/fotos-candidatas/c1-C_u_de_Coronel_Fabriciano_MG_durant.jpg"  # Commons, HVL, CC BY 4.0, céu de onda de calor 14/11/2023 (base da Thumb C) — baixada
G_0312 = GO + "20263371500-7200.jpg"  # GOES-19 GeoColor 03/12/2026 15:00 UTC (frente no Centro-Oeste) — baixada
G_0412 = GO + "20263381500-1800.jpg"  # GOES-19 GeoColor 04/12/2026 — baixada
G_SEQ = GO + "2026330..339"           # sequência GOES-19 26/11–05/12/2026 (1800 px; 3 dias em 7200 px) — baixada
CPC = "dados/cpc/"; NA = "dados/nasa/"; E5 = "dados/era5/"
OI = "dados/oisst-010.json"           # A GERAR no dia da voz com ../009-*/dados/scripts/oisst_calc.py (P5: 03/12 = +3,68)
PAINEL = "dl/docs/painel-el-nino-6.pdf"   # A BAIXAR: Painel El Niño nº 6 (gov.br/INPE), página da previsão dez–fev (documento público)

# id: (estilo, transição, plano principal, camadas/overlays, mídias [(arquivo, palavra-gatilho, formato)])
S = {
# ---------------- HOOK ----------------
"b01": ("A", "", "Abre na FOTO de chão do calor (Rondonópolis, ou plano B a esplanada de Brasília ao sol), push-in 3 s; na palavra 'Brasília', corte seco para a FOTO de Brasília 30/08 (Catedral e Museu, pedestre protegendo os olhos); no fim, a câmera sobe e vira o satélite claro do Centro-Oeste.",
        ["cartão RONDONÓPOLIS (MT) · 31 AGO 2026", "na palavra 'quarenta e dois': termômetro animado 42,3 °C", "cartão BRASÍLIA · 30 AGO 2026"],
        [(F_RON, "Rondonópolis", "tela cheia 3 s, push-in"), (F_BSB, "Brasília", "tela cheia 3 s (mesma da Thumb A)")]),
"b02": ("A", "corte seco com 0,5 s sem trilha + som de chuva", "FOTO Ibirapuera 09/09 (silhuetas de guarda-chuva na passarela), push-in lento; na palavra 'recorde', inserto da foto de trânsito sob chuva (10/09); régua de chuva sobe.",
        ["cartão SÃO PAULO · SET 2026", "régua animada SET/1983 243 MM → SET/2026 254 MM EM 14 DIAS", "chip MAIS CHUVOSO DESDE 1943"],
        [(F_SP_IBI, "São Paulo", "tela cheia 4 s"), (F_SP_TR, "recorde", "inserto 2 s")]),
"b03": ("G", "voo: a câmera sobe da cidade até o Centro-Sul inteiro (whoosh)", "ASSINATURA 1 (estreia): bloco 3D do Centro-Sul (Blue Marble claro + relevo); o campo de Tmax set–nov/2026 se pinta: vermelho ao norte, azul ao sul; a LINHA branca se desenha de oeste para leste; pinos BRASÍLIA · GOIÂNIA · PALMAS acendem do lado quente e SÃO PAULO do lado azul.",
        ["pinos BRASÍLIA · GOIÂNIA · PALMAS (vermelho) × SÃO PAULO (azul)", "na palavra 'linha': a linha branca pulsa", "na palavra 'você': dois chips CENTRO-OESTE / SÃO PAULO"],
        [(CPC + "tmax-son2026.npz", "linha", "campo Tmax"), (F_SP_PED, "guarda-chuva", "inserto 1,5 s")]),
"b04": ("A", "", "Câmera gira devagar sobre o bloco, do lado quente para o lado da chuva, mantendo a linha visível.",
        ["pergunta: POR QUE O CALOR DO SUPER EL NIÑO PAROU ANTES DE SÃO PAULO?", "subtítulo: E NO VERÃO?", "na palavra '1983': dois cartões fantasma VERÃO 1983 × VERÃO 2024 aparecem 1 s e somem (o loop)"], []),
"b05": ("doc", "o mapa encolhe para o canto", "ASSINATURA 4 (estreia rápida): duas colunas lado a lado em papel claro — VERÃO 1983 (azul, poucos pontos) × VERÃO 2024 (laranja, muitos pontos), 1 ponto = 1 dia de calor fora do comum (média das 7 capitais); régua tracejada NORMAL ≈ 9–10.",
        ["colunas 1983: 3,6 DIAS · 2024: 31,6 DIAS", "rótulos CHUVOSO / SECO", "régua NORMAL ≈ 9–10"], [(E5 + "era5-cidades.json", "1983", "dias por verão")]),
# ---------------- 1 · A LINHA ----------------
"b06": ("G", "volta ao mapa", "ASSINATURA 1 inteira: o campo Tmax set–nov/2026 em tela cheia sobre o bloco; legenda simples (vermelho mais quente / azul mais fresco, sem números de escala).",
        ["aba 1 · A LINHA", "selo MÁXIMA MEDIDA · SET–NOV 2026 × NORMAL · NOAA", "legenda MAIS QUENTE / MAIS FRESCO"], [(CPC + "tmax-son2026.npz", "mapa", "campo")]),
"b07": ("G", "", "Zoom em sequência nos pinos: Goiânia e Palmas (fichas vermelhas), depois a cidade de São Paulo e Campo Grande (fichas azuis).",
        ["ficha GOIÂNIA +1,3 °C", "ficha PALMAS +2,5 °C", "ficha SÃO PAULO (CAPITAL) −0,7 °C", "ficha CAMPO GRANDE −1,6 °C"], [(CPC + "tmax-son2026.json", "Goiânia", "valores"), (F_GYN, "Goiânia", "inserto 1,5 s"), (F_SP_IBI, "São Paulo", "inserto 1,5 s, outro recorte")]),
"b08": ("G", "", "A LINHA branca percorre o mapa acompanhando a fala (MT → divisa MS/GO → interior paulista); o noroeste de SP pisca em vermelho; a capital em azul; no fim, a camada de novembro sozinho cruza o mapa 2 s (SP fica levemente vermelho) e volta à estação.",
        ["rótulo A LINHA", "chips NOROESTE DE SP: LADO QUENTE · CAPITAL: LADO FRESCO", "na palavra 'novembro': selo SÓ NOVEMBRO: SP +0,3 °C"], [(CPC + "tmax-nov2026.npz", "novembro", "camada 2 s"), (F_SP_TR, "capital", "inserto 1,5 s")]),
"b09": ("A", "voo longo para oeste por cima dos Andes (sem corte)", "ASSINATURA 3: o globo gira até o Pacífico; a faixa Niño 3.4 se desenha em linha branca e pulsa em brasa (OISST do dia); volta ao Centro-Sul no fim.",
        ["termômetro grande +3,7 °C · 03 DEZ 2026", "régua LIMITE DO EL NIÑO: +0,5 °C"], [(OI, "três vírgula sessenta e oito", "valor do dia")]),
# ---------------- 2 · A FAIXA DE CHUVA ----------------
"b10": ("G", "volta ao bloco do Centro-Sul", "ASSINATURA 2 (estreia): a camada IMERG set–nov/2026 se pinta em gradiente azul sobre o bloco; na palavra 'faixa', o contorno da faixa se desenha (PR–MS–SP–sul de GO/MG) e a câmera a percorre de sudoeste para nordeste.",
        ["aba 2 · A FAIXA DE CHUVA", "selo CHUVA ACIMA DA MÉDIA · SET–NOV 2026 · NASA", "rótulo A FAIXA DE CHUVA"], [(GO + "20263361500-7200.jpg", "satélite", "satélite real 2 s: nuvens sobre o Centro-Sul (GOES-19, 02/12)"), (NA + "imerg-SE-CO-set-nov-anomalia-camada.png", "chuva", "camada (recolorida em azul, como a Thumb B)")]),
"b11": ("G", "", "Zoom no sudoeste do PR (azul mais escuro) com o número; depois a câmera sobe para o norte da faixa, onde o mapa fica quase vazio.",
        ["ficha +200 A +600 MM", "ficha SUDOESTE DO PR: 1.150 MM EM 3 MESES", "rótulo AO NORTE: PERTO DA MÉDIA"], [(NA + "imerg-SE-CO-set-nov.json", "Paraná", "valores")]),
"b12": ("A", "a câmera sobe até ver o continente", "Seta larga branca de vento em altitude curvando sobre o sul do continente (camada desenhada em código, simples); a sequência real do GOES-19 (26/11–05/12) roda em 3 s com as nuvens das frentes entrando pelo sul e desacelerando no Centro-Sul; a faixa IMERG reaparece por baixo como o 'rastro'.",
        ["rótulo VENTO A ~12 KM DE ALTURA", "rótulo FRENTES LENTAS NO CENTRO-SUL", "na palavra 'rastro': a faixa azul acende"], [(G_SEQ, "frentes", "satélite real 3 s (time-lapse)"), (NA + "imerg-SE-CO-set-nov-anomalia-camada.png", "rastro", "camada")]),
"b13": ("G", "", "As duas assinaturas juntas: faixa azul (IMERG) e campo vermelho (CPC) no mesmo bloco; a LINHA do calor corre na borda norte da faixa; ícones simples nuvem (embaixo) × sol (em cima); na palavra 'card', miniatura do 008.",
        ["ícones NUVEM E CHUVA × CÉU ABERTO", "card do vídeo 008 (o Pacífico)"], [(CPC + "tmax-son2026.npz", "sol", "campo"), (F_SP_PED, "nuvem", "inserto 1,5 s"), (F_BSB2, "sol", "inserto 1,5 s")]),
"b14": ("B", "", "Relevo editorial navy; calendário de 4 estações com INVERNO e PRIMAVERA em destaque e VERÃO tracejado.",
        ["calendário INVERNO · PRIMAVERA: MAIS FORTE · VERÃO: VARIA", "selo INMET"], []),
# ---------------- 3 · 2023 × 2026 ----------------
"b15": ("G", "corte com flash branco curto", "ASSINATURA 1 em 2023: o mesmo bloco, o campo Tmax set–nov/2023 — quase tudo vermelho, inclusive SP; a linha branca desce para o sul do mapa.",
        ["aba 3 · 2023 × 2026", "selo SET–NOV 2023", "fichas SÃO PAULO +3,3 °C · CUIABÁ +4,0 °C"], [(CPC + "tmax-son2023.npz", "2023", "campo")]),
"b16": ("A", "", "FOTO de São Paulo na onda de calor de 13/11/2023 (ou céu de calor de 2023 do Commons), push-in; termômetro sobe a 37,7; depois tela dividida 2023 | 2026 com a ficha de SP nos dois lados.",
        ["cartão SÃO PAULO · 13 NOV 2023", "termômetro 37,7 °C · 2ª MAIOR DESDE 1943", "tela dividida SP +3,3 °C | −0,7 °C → 4 °C"], [(F_SP23, "trinta e sete", "tela cheia 3 s"), (F_SOL, "trinta e sete", "plano B: céu de calor 2023")]),
"b17": ("G", "", "Tela dividida: 2023 à esquerda (faixa de chuva sobre o RS, Porto Alegre pino), 2026 à direita (faixa sobre SP); barras de chuva % do normal nos pinos.",
        ["barras 2023: PORTO ALEGRE 199% · SÃO PAULO 106%", "barras 2026: SÃO PAULO 202% · PORTO ALEGRE 110%"], [(E5 + "cidades-chuva.json", "Porto Alegre", "chuva %"), (F_POA23, "Porto Alegre", "inserto 2 s")]),
"b18": ("G", "", "A faixa de 2023 desliza no mapa até a posição de 2026 (morph), com régua de distância 850 KM entre Porto Alegre e São Paulo; depois o pino de Goiânia 2023 acende em vermelho forte.",
        ["régua ~850 KM", "ficha GOIÂNIA 2023: 51% DA CHUVA · +3,1 °C"], [(E5 + "cidades-chuva.json", "Goiânia", "valores")]),
"b19": ("G", "", "Três mini-mapas lado a lado (2015 · 2023 · 2026), cada um com a linha branca; a linha muda de lugar e o desenho é o mesmo.",
        ["mini-mapas 2015 · 2023 · 2026", "fichas 2015: CAMPO GRANDE −0,9 · GOIÂNIA +3,1 · BH +3,3", "selo TRÊS EL NIÑOS, A MESMA LINHA"], [(CPC + "tmax-son2015.npz", "2015", "campo"), (CPC + "tmax-son2023.npz", "2015", "campo"), (CPC + "tmax-son2026.npz", "2015", "campo")]),
"b20": ("B", "", "CTA ponte: o mapa 2026 com a linha volta grande; botão de inscrever 2 s; os pinos das cidades acendem em fila (os dois lados).",
        ["botão INSCREVER-SE (2 s)"], []),
# ---------------- 4 · DE QUE LADO VOCÊ ESTÁ ----------------
"b21": ("A", "a câmera mergulha na faixa, em São Paulo", "FOTO de pedestres com guarda-chuva em SP (10/09); depois três fichas em sequência sobre o mapa da capital (set, out, nov).",
        ["aba 4 · DE QUE LADO VOCÊ ESTÁ", "fichas SET: MAIS CHUVOSO DESDE 1943 · OUT: 2º DA SÉRIE DA PREFEITURA · NOV: 3º DESDE 1961", "ficha SET–NOV: 202% DA CHUVA NORMAL"], [(F_SP_PED, "São Paulo", "tela cheia 3 s")]),
"b22": ("G", "", "Pino de SP com guarda-chuva (ícone) × ventilador riscado; câmera desliza para o Rio: ficha de chuva e de máxima; selo de novembro.",
        ["ficha RIO: 168% DA CHUVA · MÁXIMA PERTO DO NORMAL", "selo NOV: RIO +1,2 °C"], [(F_RIO, "Rio", "inserto 2 s")]),
"b23": ("A", "", "Câmera no meio da faixa (MS); ficha de Campo Grande; depois o satélite GOES-19 real de 03/12 e 04/12 com a frente fria cobrindo MS/MT/GO; FOTO de Campo Grande na chuva de dezembro (plano B: só o GOES).",
        ["ficha CAMPO GRANDE −1,6 °C · 158% DA CHUVA", "cartão FRENTE FRIA · 03–04 DEZ 2026", "ficha CAMPO GRANDE 04/12: MÁX. 27 °C"], [(G_0312, "frente", "satélite real 3 s"), (G_0412, "frente", "satélite real 2 s"), (F_CGR, "Campo Grande", "inserto 2 s")]),
"b24": ("G", "a câmera sobe para o norte da linha", "O campo vermelho cresce; pinos de Goiânia e Brasília; FOTO de Goiânia/Brasília ao sol; no fim, mapa do alerta vermelho de onda de calor (fim de set) em contorno vermelho e pino de Cuiabá com 41 °C previstos.",
        ["fichas GOIÂNIA +1,3 · BRASÍLIA +0,7", "cartão ALERTA VERMELHO · 26–30 SET 2026 · INMET", "ficha CUIABÁ: 41 °C PREVISTOS"], [(F_GYN, "Goiânia", "inserto 2 s"), (F_BSB2, "Brasília", "inserto 2 s, outro recorte")]),
"b25": ("G", "", "Zoom em BH, exatamente na borda azul × vermelho das duas camadas; duas fichas ao mesmo tempo (chuva e máxima); FOTO de temporal em BH; no fim, ícones alternando chuva/sol.",
        ["ficha BH: 187% DA CHUVA", "ficha BH: +0,9 °C · NOV +2,2", "rótulo NA BORDA"], [(F_BH, "temporal", "inserto 2 s"), (E5 + "cidades-chuva.json", "Belo Horizonte", "valores")]),
"b26": ("G", "", "Câmera sobe até Palmas (vermelho mais forte); ficha; depois desce a Cuiabá, quase em cima da linha branca; selo de novembro; FOTO de Palmas/Cuiabá ao sol.",
        ["ficha PALMAS +2,5 °C", "ficha CUIABÁ +0,3 · NOV +2,0", "rótulo QUASE EM CIMA DA LINHA"], [(F_PMW, "Palmas", "inserto 2 s"), (F_CUI, "Cuiabá", "inserto 2 s")]),
"b27": ("A", "", "Câmera alta sobre o bloco inteiro, linha e faixa visíveis; meia volta lenta.",
        ["pergunta O VERÃO VAI REPETIR A PRIMAVERA?"], []),
# ---------------- 5 · 44 VERÕES ----------------
"b28": ("doc", "corte para papel claro", "ASSINATURA 4: grade de 44 colunas finas (verões 1982–2025) × 7 capitais; cada dia de calor fora do comum é um ponto; régua NORMAL ≈ 9–10.",
        ["aba 5 · 44 VERÕES", "selo ERA5 · COPERNICUS · 7 CAPITAIS", "régua NORMAL ≈ 9–10 DIAS"], [(E5 + "era5-cidades.json", "verões", "dias por verão")]),
"b29": ("doc", "", "Os 4 verões de El Niño forte (1983, 1998, 2016, 2024) acendem em laranja na grade; contador 18 × 8,6; depois fichas por capital.",
        ["contador 18 DIAS × 8,6 → 2×", "fichas CUIABÁ 28,5 · GOIÂNIA 19,8 · SÃO PAULO 15,2"], [(E5 + "era5-cidades.json", "dobro", "médias")]),
"b30": ("doc", "", "A coluna de 2024 cresce sozinha até o topo (a mais alta da série); fichas por capital; barras de chuva abaixo de 100%.",
        ["selo 2024: RECORDE DA SÉRIE · 31,6 DIAS", "fichas CUIABÁ 57 · CAMPO GRANDE 49 · SÃO PAULO 29", "barras CHUVA SP 77% · CG 46%"], [(E5 + "era5-cidades.json", "2024", "dias"), (F_SOL, "seco", "inserto 2 s: céu de calor")]),
"b31": ("A", "", "FOTO da enchente de 1983 no Sul (rua alagada de longe); depois volta à grade: a coluna de 1983 quase vazia; Campo Grande com zero.",
        ["cartão SUL · 1983", "selo 1983: 3,6 DIAS · CAMPO GRANDE 0", "rótulo UM DOS 3 VERÕES MAIS FRESCOS DA SÉRIE"], [(F_1983, "Sul", "foto 3 s"), (E5 + "era5-cidades.json", "1983", "dias")]),
"b32": ("doc", "", "Gráfico de dispersão simples: cada verão de El Niño forte como ponto (chuva % no eixo x, dias de calor no y); 1983 no canto chuvoso/fresco, 2024 no canto seco/quente.",
        ["fichas 1983: BH 158% · SP 129% DA CHUVA", "rótulos COM CHUVA: POUCO CALOR · SECO: MUITO"], [(E5 + "cidades-chuva.json", "chuva", "chuva DJF")]),
"b33": ("A", "", "FOTO da represa do Cantareira seca em 2014; ficha; depois a coluna de 2014 acende em cinza na grade (sem El Niño).",
        ["cartão CANTAREIRA · 2014", "ficha SÃO PAULO 2014: 36 DIAS · SEM EL NIÑO"], [(F_2014, "2014", "foto 3 s")]),
# ---------------- 6 · O VERÃO QUE COMEÇA ----------------
"b34": ("doc", "corte", "Página real do Painel El Niño nº 6 (documento público, recorte da previsão) em papel; medidor de probabilidade 79%.",
        ["aba 6 · O VERÃO QUE COMEÇA", "medidor 79% EL NIÑO MUITO FORTE ATÉ FEV · PAINEL EL NIÑO Nº 6"], [(PAINEL, "Painel", "documento 3 s")]),
"b35": ("G", "", "Mapa de previsão simples (código, a partir do texto oficial): Sul/Sudeste em azul tracejado (chuva normal a acima) e o país em laranja translúcido (temperatura acima); a faixa de chuva reaparece sobre o Centro-Sul.",
        ["legenda CHUVA NORMAL A ACIMA (SUL/SUDESTE)", "legenda TEMPERATURA ACIMA DA MÉDIA (MAIOR PARTE DO PAÍS)", "selo PREVISÃO DEZ–FEV · CPTEC/INMET"], [(GO + "20263391500-1800.jpg", "faixa", "satélite real 2 s: GOES-19 05/12, nuvens no Centro-Sul")]),
"b36": ("doc", "", "Cartão de citação do artigo (Grimm 2003, Journal of Climate) com o nome e a UFPR; ilustração simples de duas setas: PRIMAVERA CHUVOSA → JANEIRO MAIS SECO (e vice-versa).",
        ["cartão ALICE GRIMM · UFPR · J. CLIMATE 2003", "setas PRIMAVERA → JANEIRO", "selo TENDÊNCIA, NÃO REGRA"], []),
# ---------------- A RESPOSTA ----------------
"b37": ("G", "a câmera volta ao bloco inteiro", "As duas assinaturas juntas uma última vez: faixa azul sobre SP, campo vermelho ao norte, linha branca na borda; flash para 2023 (faixa no RS) e volta.",
        ["aba A RESPOSTA", "fichas 2026: FAIXA SOBRE SP · 2023: FAIXA NO RS · SP +3,3 °C"], [(NA + "imerg-SE-CO-set-nov-anomalia-camada.png", "faixa", "camada"), (CPC + "tmax-son2026.npz", "norte", "campo"), (F_SP_IBI, "chuva", "inserto 1,5 s, outro recorte")]),
"b38": ("doc", "", "ASSINATURA 4 resolvendo o loop: os cartões VERÃO 1983 × VERÃO 2024 do b04 voltam; o pino de Cuiabá vai para o lado de 2024; depois Goiânia, com as três fichas de primavera.",
        ["ficha CUIABÁ: 3× OS DIAS DE CALOR → LADO 2024", "ficha GOIÂNIA: +3,1 (2015) · +2,3 (2023) · +1,3 (2026) → LADO QUENTE"], [(E5 + "era5-cidades.json", "Cuiabá", "médias"), (F_CUI, "Cuiabá", "inserto 1,5 s")]),
"b39": ("doc", "", "O pino de São Paulo fica no meio, entre os dois cartões, oscilando; duas setas condicionais: SE A FAIXA FICA → 1983; SE A FAIXA SE DESFAZ EM JANEIRO → 2024.",
        ["setas SE A FAIXA FICA → 1983 · SE SE DESFAZ → 2024", "selo TENDÊNCIA, NÃO CERTEZA"], [(F_SP_PED, "São Paulo", "inserto 1,5 s, outro recorte")]),
"b40": ("B", "", "Fecho útil sobre o mapa com a linha: do lado quente, ícones de água e relógio; debaixo da faixa, ícone de SMS 40199; 'manda este vídeo' com os pinos dos dois lados acendendo.",
        ["ficha LADO QUENTE: ÁGUA · HORAS MAIS FRESCAS · AVISOS DO INMET", "ficha DEBAIXO DA FAIXA: CEP POR SMS PARA 40199", "tela final com o vídeo 008"], [(F_BSB2, "lado quente", "reuso 2 s"), (F_SP_IBI, "faixa", "reuso 2 s com outro recorte")]),
}

LIC = {AB: ("Agência Brasil (Paulo Pinto), CC BY 3.0 BR", "baixada"), AB2: ("Agência Brasil (Fabio Rodrigues-Pozzebom), CC BY 3.0 BR", "baixada"),
       GO: ("NOAA/NESDIS/STAR GOES-19 GeoColor (domínio público)", "baixada"), F_SOL: ("Wikimedia Commons, HVL, CC BY 4.0", "baixada"),
       CPC: ("NOAA PSL/CPC Global Unified Temperature (cálculo nosso)", "gerado"), NA: ("NASA GPM IMERG (GES DISC), domínio público", "gerado"),
       E5: ("Copernicus/ECMWF ERA5 via Open-Meteo (CC BY 4.0), cálculo nosso", "gerado"), OI: ("NOAA OISST v2.1 (NCEI/PSL), domínio público", "A GERAR no dia da voz"),
       PAINEL: ("Painel El Niño nº 6 (INMET/INPE/ANA/Cemaden/SGB/Sedec/Censipam), documento público", "A BAIXAR"),
       "dl/fotos/": ("Agência Brasil (CC BY 3.0 BR) / Commons / governos estaduais — licença a conferir por arquivo", "A BAIXAR (plano B no comentário do arquivo)")}

def main():
    ids = list(bl)
    falta = [i for i in ids if i not in S]; sobra = [i for i in S if i not in bl]
    assert not falta and not sobra, (falta, sobra)
    t = 0.4; out = []; cenas = []
    for i in ids:
        x = bl[i]; w = len(x["fala"].split()); r = 3.3 if x["marcha"] == 1 else 2.9; d = w / r + 0.6
        est, tr, plano, camadas, midias = S[i]
        out.append({"id": i, "cap": x["cap"], "t_est": round(t, 1), "dur_est": round(d, 1), "estilo": est, "transicao": tr,
                    "plano": plano, "camadas": camadas, "midias": [{"arquivo": a, "gatilho": g, "formato": f} for a, g, f in midias]})
        cenas.append({"bloco": i, "tipo": "mapa" if est in "ABG" else est, "estilo": est, "descricao": plano})
        for a, g, f in midias:
            cenas.append({"bloco": i, "tipo": "foto" if a.startswith("dl/") else "dado", "arquivo": a, "gatilho": g, "formato": f})
        t += d
    json.dump({"_doc": "Etapa 1: plano por bloco (tempos estimados). A etapa 2 converte em cues.json amarrado ao Whisper.",
               "duracao_est_s": round(t, 1), "blocos": out}, open(A / "storyboard.json", "w"), ensure_ascii=False, indent=1)
    json.dump({"_doc": "Lista plana de planos/mídias (nenhuma imagem de IA; dados NOAA/NASA/Copernicus, satélite GOES-19, fotos Agência Brasil/Commons com licença conferida).", "cenas": cenas},
              open(A / "cenas.json", "w"), ensure_ascii=False, indent=1)
    for f in ("storyboard.json", "cenas.json"):
        (R / f).write_text((A / f).read_text())
    arquivos = sorted({m["arquivo"] for b in out for m in b["midias"]})
    reais = [a for a in arquivos if a.startswith("dl/")]
    est = {k: sum(b["dur_est"] for b in out if b["estilo"] == k) for k in ("A", "B", "G", "doc")}
    eventos = sum(1 + len(b["camadas"]) + len(b["midias"]) for b in out)
    tf = [b["t_est"] for b in out if any(m["arquivo"].startswith("dl/") for m in b["midias"])]
    gaps = [round(y - x) for x, y in zip(tf, tf[1:])]
    L = ["# Storyboard: Em Relevo 010 (Por que o calor do Super El Niño parou antes de São Paulo)", "",
         f"Etapa 1 (05/12/2026). Fonte: `shared/storyboard.py` → `shared/storyboard.json`, `shared/cenas.json` (cópias na raiz; regenere com `python3 shared/storyboard.py`). "
         f"Duração estimada **~{int(t//60)}:{int(t%60):02d}**; {len(out)} blocos; ~{eventos} eventos visuais (~{eventos/(t/60):.0f}/min, alvo 2–4 s por evento); "
         f"tempo por estilo: A {est['A']:.0f} s · B {est['B']:.0f} s · G {est['G']:.0f} s · doc {est['doc']:.0f} s. **Zero imagem de IA**; {len(arquivos)} mídias/dados distintos, {len(reais)} imagens reais (satélite + fotos); custo de imagem US$ 0.",
         f"Imagem real (foto ou satélite real) nos tempos ~{', '.join(f'{int(x//60)}:{int(x%60):02d}' for x in tf)} (maior intervalo ~{max(gaps) if gaps else 0} s; regra da temporada: imagem real a cada ≤ 60–90 s).", "",
         "## Linguagem visual (a do 002/005–009, visual v2)",
         "- **A = satélite** (Blue Marble + relevo ETOPO/SRTM) para lugar e impacto; **B = relevo editorial** (navy) para dado e rótulo; **G = dado sobre o relevo** (Tmax CPC vermelho × azul, IMERG em azul); **doc = papel claro** para barras, grade de verões e documento.",
         "- Câmera sempre em movimento até 2:00 (regra da temporada); trocas A↔B só no corte; cada evento amarrado à palavra (gatilho) na etapa 2. Legenda só LUGAR · DATA; créditos só na descrição.", "",
         "## Assinaturas e fio condutor (a linha no mapa)",
         "1. **A linha** (b03, b06–b08, b13, b15–b19, b24–b27, b37): o campo de Tmax medido (NOAA CPC, `dados/cpc/*.npz`) sobre o bloco 3D do Centro-Sul, vermelho ao norte e azul ao sul, com a isolinha 0 da anomalia em branco e pinos das capitais com o valor. Em 2023 e 2015 o mesmo mapa, com a linha em outro lugar.",
         "2. **A faixa de chuva** (b10–b13, b17–b18, b37): IMERG set–nov/2026 em gradiente azul (a mesma recoloração da Thumb B, `embalagem/kit/previas_r2.py thumb_b`); com as duas camadas juntas, a linha corre na borda norte da faixa.",
         "3. **O termômetro do Pacífico** (b09): peça da temporada (do 008/009) com o valor do dia.",
         "4. **Os dois verões** (b04–b05, b28–b33, b38–b39): grade de 44 verões × 7 capitais em papel claro, 1 ponto = 1 dia de calor fora do comum (ERA5), 1983 × 2024 em destaque; os cartões 1983 × 2024 do loop voltam na RESPOSTA.", "",
         "## Peças novas (prioridade; simplifique de baixo para cima se faltar tempo)",
         "1. **Campo Tmax CPC no bloco 3D**: exportar os `.npz` (2026, nov/2026, 2023, 2015) como PNG RGBA georreferenciado (vermelho > +0,3 °C, azul < −0,3 °C, transparente no meio) + a isolinha 0 suavizada como GeoJSON (skimage/contour ou marching squares em numpy) para o Remotion.",
         "2. **Faixa IMERG** recolorida em azul (código já na `previas_r2.py`) + morph 2023 → 2026 (para 2023, rodar `tools/nasa_chuva.py --inicio 2023-09-01 --fim 2023-11-30 --bbox=-62,-34,-38,-13.5 --anomalia --mascara`; inclui o RS).",
         "3. **Grade dos 44 verões** e dispersão chuva × dias a partir de `dados/era5/era5-cidades.json` (precisa acrescentar a chuva DJF por verão: `dados/scripts/era5_cidades.py` já baixa a série diária em `cidades-chuva.json`).",
         "4. **GOES-19**: time-lapse 26/11–05/12 (`dl/goes/`, 1800 px) para as frentes; 03/12 e 04/12 em 7200/1800 px para a frente de dezembro.",
         "5. Termômetro do Pacífico: reaproveitar a peça do 008/009 com `../009-*/dados/scripts/oisst_calc.py` (gera `dados/oisst-010.json` no dia da voz).", "",
         "## Mídias reais e dados", "| arquivo | blocos | licença/crédito (descrição) | status |", "|---|---|---|---|"]
    for a in arquivos:
        bs = ", ".join(b["id"] for b in out if any(m["arquivo"] == a for m in b["midias"]))
        cred, st = next((v for k, v in LIC.items() if a.startswith(k)), ("", ""))
        L.append(f"| `{a}` | {bs} | {cred} | {st} |")
    L += ["", "## Plano por bloco", "| bloco | t est. | estilo | plano | camadas |", "|---|---|---|---|---|"]
    for b in out:
        L.append(f'| {b["id"]} | {int(b["t_est"]//60)}:{int(b["t_est"]%60):02d} | {b["estilo"]} | {b["plano"]} | {" · ".join(b["camadas"])} |')
    L += ["", "## Sensibilidade",
          "Sem vítimas, sem pessoas em sofrimento, sem TV; fotos de chuva e calor com gente de longe ou de costas; enchente de 1983 só como rua/rio alagado de longe; legendas neutras LUGAR · DATA. A foto de Brasília é de 30/08 (véspera da primavera): nunca legendar como setembro nem usar como prova da primavera (crivo r3)."]
    (R / "STORYBOARD.md").write_text("\n".join(L) + "\n")
    print(len(out), "blocos;", f"{t:.0f} s;", eventos, "eventos;", len(arquivos), "mídias;", "reais em", tf, "gaps", gaps)

if __name__ == "__main__":
    main()
