# Storyboard do 008 (Em Relevo, temporada Super El Niño, E1: o Pacífico passou 1997 e 2015): plano por bloco
# -> shared/storyboard.json, shared/cenas.json e STORYBOARD.md. Etapa 1 (28/11/2026). Tempos ESTIMADOS (hook 3,3 pal/s, corpo 2,9 pal/s);
# a etapa 2 amarra cada evento à palavra no Whisper (build_cues do 006/007) e grava cues.json.
# Nada aqui é imagem gerada por IA: globo/relevo com NASA Blue Marble NG (GIBS) + ETOPO; anomalia de temperatura do mar NOAA OISST v2.1
# (dados/oisst-008.json e as grades de ~/cache/tmp/el008, script dados/scripts/oisst_calc.py); chuva NASA GPM IMERG (dados/nasa/,
# tools/nasa_chuva.py); gráficos desenhados em código com dado oficial (CPC, RONI); fotos reais com licença (AEN CC0, NOAA domínio público,
# Commons com licença conferida). Créditos SÓ na descrição; na tela só LUGAR · DATA.
# Estilos (visual v2 do 002/005/006/007): A = satélite (Blue Marble + relevo), B = relevo editorial (navy) para dado/rótulo,
# G = dado de satélite sobre o relevo (OISST em brasa / IMERG laranja × azul), doc = papel claro (gráficos de linha e barras).
# ASSINATURA 1: O TERMÔMETRO DO PACÍFICO — a faixa Niño 3.4 desenhada sobre o globo + as 4 curvas diárias (b06–b09, b36): mesma peça da temporada.
# ASSINATURA 2: A MANCHA NA MESMA ESCALA — o Brasil de satélite recortado em cima da mancha ≥ 3 °C (b05, b11) e o contorno de 2015 (b12, b38).
# ASSINATURA 3: ENCOSTOU — bloco oblíquo da costa do Peru e dos Andes com a água em brasa no pé da cordilheira (b14, a mesma da Thumb A).
# Sensibilidade: sem vítimas, sem resgate, sem TV; fotos de chuva sem pessoas em sofrimento; legenda neutra LUGAR · DATA.
import json
from pathlib import Path
A = Path(__file__).parent; R = A.parent
bl = {b["id"]: b for b in json.load(open(A / "blocos.json"))}

FC = "dl/fotos-candidatas/"
PITANGA = FC + "01-pitanga-aereo-cheia-2.jpg"        # Foto: IAT/AEN, 05/11/2026, galeria CC0
PITANGA2 = FC + "02-pitanga-agua-marrom-rodovia.jpg"  # Foto: IAT/AEN, 05/11/2026, galeria CC0
DER = FC + "03-rio-marrom-sobre-rodovia-der.jpg"      # Foto: DER/AEN, 15/10/2026, galeria CC0 (rodovia não identificada: legenda só PARANÁ · OUT 2026)
TAO = "dl/fotos/noaa-tao-boia.jpg"                    # A BAIXAR (etapa 2): NOAA Photo Library / PMEL, técnicos fazendo manutenção de boia TAO no Pacífico equatorial (domínio público)
PERU = "dl/fotos/commons-costa-norte-peru.jpg"        # A BAIXAR (etapa 2): Commons, costa norte do Peru (Piura/Tumbes), licença conferida; legenda só COSTA NORTE DO PERU
AM = "dl/fotos/commons-rio-negro.jpg"                 # A BAIXAR (etapa 2): Commons/Agência Brasil, rio Negro/Manaus com data conferida (out–nov/2026 se houver; senão foto de arquivo com o ano certo na legenda)
GOES = "dl/goes/goes18-geocolor-pacifico.jpg"        # A BAIXAR (etapa 2): NOAA GOES-18 GeoColor/visível do Pacífico equatorial (STAR, domínio público), dia da voz
NAVIO = "dl/fotos/noaa-navio-boia.jpg"               # A BAIXAR (etapa 2): NOAA Photo Library, navio de pesquisa/boia no Pacífico (domínio público), outra foto que não a do b02
RS = "dl/fotos/commons-rs-nov-2026.jpg"               # A BAIXAR (etapa 2): Commons/AEN-RS/Agência Brasil, paisagem do RS em nov/2026 (campo/rio em nível normal), licença e data conferidas; sem tragédia
EO = "dl/fotos/nasa-eo-amazonia-2015.jpg"             # A BAIXAR (etapa 2): NASA Earth Observatory, seca/fumaça na Amazônia 2015–2016 (domínio público)
DC = "dl/fotos/aen-defesa-civil.jpg"                  # A BAIXAR (etapa 2): AEN (galeria CC0), Defesa Civil do PR em ação preventiva (sem vítimas), nov/2026
NA = "dados/nasa/"                                    # IMERG (camadas PNG georreferenciadas já geradas: AM, PR, RS; Brasil em ~/cache/tmp/elnino/imerg)
OI = "dados/oisst-008.json"

# id: (estilo, transição, plano principal, camadas/overlays, mídias [(arquivo, palavra-gatilho, formato)])
S = {
# ---------------- HOOK ----------------
"b01": ("A", "", "Abre na FOTO real de Pitanga em tela cheia (drone, água cor de ferrugem, galpões verdes ilhados), com leve push-in; na palavra 'satélite', a foto encolhe para um canto e a câmera sobe para o Paraná de satélite com a camada IMERG em azul.",
        ["cartão PITANGA (PR) · 5 NOV 2026", "na palavra 'cento e setenta e seis': ficha 176% DA CHUVA NORMAL (1 OUT–25 NOV)"],
        [(PITANGA, "água", "tela cheia 4 s, push-in"), (NA + "imerg-PR-anomalia-camada.png", "satélite", "camada sobre o PR")]),
"b02": ("A", "voo longo para oeste por cima dos Andes (whoosh)", "A câmera sobe do Paraná, atravessa o continente e os Andes e desce sobre o Pacífico equatorial (globo Blue Marble); a anomalia OISST de 27/11 acende em brasa. No meio do voo, por 2 s, a FOTO NOAA de técnicos numa boia TAO (gente no oceano: quem mede).",
        ["régua 10 MIL KM entre Pitanga e o meio do Pacífico", "na palavra 'três vírgula cinco': termômetro grande +3,5 °C · 27 NOV 2026", "selo pequeno OISST (NOAA)"],
        [(TAO, "boias", "inserto 2 s, canto inferior"), (OI, "três vírgula cinco", "valor do dia")]),
"b03": ("doc", "corte seco", "Três cartões de ano entram e são riscados em sequência, no ritmo da fala: 1982 · 1997 · 2015 (cada um com o seu valor máximo de out–nov ao lado: 2,47 · 2,58 · 3,29), e o 2026 em brasa por cima.",
        ["ficha 3,5 · 2026 (MÉDIA DO DIA · TERMÔMETRO TRADICIONAL NOAA)", "ficha semanal oficial 3,3 · 18 NOV (CPC)"], []),
"b04": ("A", "", "Volta ao globo; a câmera gira devagar para pôr o Brasil e o Pacífico no mesmo quadro (a mancha à esquerda, o Brasil à direita).",
        ["pergunta: O PACÍFICO PASSOU 1997 E 2015. O QUE ISSO JÁ FAZ COM O BRASIL?", "subtítulo: E ATÉ FEVEREIRO?", "na palavra 'mancha de 2015': contorno tracejado aparece 1 s e some (o loop)"], []),
"b05": ("G", "", "ASSINATURA 2: a mancha ≥ 3 °C de 27/11 recortada e posta na projeção de áreas iguais; o Brasil de satélite desliza por cima, na mesma escala (a cena da Thumb B, em movimento).",
        ["contador 14,3 MI KM² (≥ 3 °C · 27 NOV 2026)", "contador BRASIL 8,5 MI KM²"], [(OI, "catorze", "área")]),
# ---------------- 1 · O TERMÔMETRO DO PACÍFICO ----------------
"b06": ("A", "voo de volta ao Pacífico (sem corte)", "ASSINATURA 1: sobre o globo, o retângulo da faixa Niño 3.4 (5°S–5°N, 170°W–120°W) se desenha em linha branca; a câmera desce até ele; a água dentro dele pulsa.",
        ["aba 1 · O TERMÔMETRO DO PACÍFICO", "rótulo FAIXA NIÑO 3.4 · NOAA", "régua LIMITE DO EL NIÑO: +0,5 °C"], [(TAO, "todo dia", "reuso do b02 com outro recorte (a boia de perto), inserto 2 s")]),
"b07": ("doc", "transição: o retângulo vira o eixo do gráfico", "As curvas diárias do Niño 3.4 (OISST, média móvel 7 dias, 1/10–27/11) se desenham da esquerda para a direita: 1982 (cinza claro), 1997 (cinza), 2015 (azul-ardósia, chega a 3,3).",
        ["eixo só com 1 OUT · 1 NOV · 27 NOV", "rótulos de ano na ponta de cada linha", "linha de referência 3,29 (PICO 2015)"], [(OI, "curvas", "séries diárias 1982/1997/2015")]),
"b08": ("doc", "", "A linha de 2026 entra em brasa, grossa, já acima da linha de 3,29; um contador de dias soma 56/58; no dia 23/11, um ponto acende no 3,7.",
        ["contador 56 DE 58 DIAS ACIMA DO PICO DE 2015", "ponto 3,7 · 23 NOV"], [(OI, "dois mil e vinte e seis", "série diária 2026")]),
"b09": ("B", "", "Ficha do boletim semanal do CPC: quatro barras horizontais grossas (semana mais alta de cada evento): 1997 2,3 · 2015 3,0 · 2026 3,3 (18/11).",
        ["selo BOLETIM SEMANAL NOAA/CPC · 18 NOV 2026"], []),
"b10": ("doc", "", "O gráfico recua e fica pequeno; ao lado aparecem dois ícones-régua vazios: TAMANHO e LUGAR (o fio das três réguas).",
        ["três réguas: VALOR ✓ · TAMANHO · LUGAR (ícones em SVG)"], [(GOES, "réguas", "satélite real do Pacífico hoje, 3 s, fundo do gráfico")]),
# ---------------- 2 · DO TAMANHO DE QUANTOS BRASIS ----------------
"b11": ("G", "corte para a vista de cima", "Mancha ≥ 3 °C vista de cima no Pacífico (posição real, até a costa da América do Sul) e o Brasil de satélite deslizando para dentro dela (mesma escala).",
        ["aba 2 · DO TAMANHO DE QUANTOS BRASIS", "rótulo ≥ 3 °C · 27 NOV 2026"], []),
"b12": ("G", "", "A régua baixa: a mancha cresce até ≥ 2 °C (22,7 mi km²); por cima, o contorno tracejado branco da mancha ≥ 2 °C de 27/11/2015 (11,3) e depois o de 27/11/1997 (10,9).",
        ["contadores 2026 ≈ 23 · 2015 11 · 1997 11 (MI KM², MESMO DIA)", "carimbo de texto O DOBRO (sem som)"], [(OI, "dois graus", "áreas por limiar")]),
"b13": ("A", "a câmera desliza para leste por cima da mancha", "Voo rasante para leste sobre a mancha; nuvens reais (Blue Marble) sobem levemente sobre a água mais quente; a costa da América do Sul aparece no horizonte.",
        ["seta fina AR QUENTE E ÚMIDO SOBE"], [(GOES, "nuvens", "nuvens reais sobre a mancha, 3 s")]),
# ---------------- 3 · ENCOSTOU ----------------
"b14": ("A", "pouso oblíquo na costa", "ASSINATURA 3: bloco oblíquo da costa do Peru e do Equador com os Andes em relevo (ETOPO + Blue Marble), a água em brasa colada no pé da cordilheira (OISST 27/11) — a cena da Thumb A.",
        ["aba 3 · ENCOSTOU", "ficha COSTA (NIÑO 1+2) +6,5 °C · 27 NOV 2026"], []),
"b15": ("A", "", "FOTO real da costa norte do Peru (praia/porto) por 3 s; volta ao bloco com três barras: 1997 4,0 · 2015 2,7 · 2026 5,7 (semana de 18/11).",
        ["legenda COSTA NORTE DO PERU", "selo ALERTA DE EL NIÑO COSTEIRO · ENFEN (PERU) · MAGNITUDE EXTRAORDINÁRIA ATÉ FEV/2027"], [(PERU, "Peru", "tela cheia 3 s")]),
"b16": ("A", "câmera sobe para ver o continente inteiro", "Setas brancas de ar subindo sobre a água quente, colada ao continente; a faixa de nuvens (camada simplificada, desenhada em código) se aproxima da costa.",
        ["rótulo ONDE O MAR ESQUENTA, O AR SOBE"], []),
"b17": ("B", "", "Mapa editorial da América do Sul: seta de ar descendo sobre a Amazônia (área em laranja leve); sobre o Sul, setas em azul. Na palavra 'card', miniatura do vídeo 002 entra no canto superior direito.",
        ["rótulo AR DESCE · MENOS NUVEM (AMAZÔNIA)", "card do vídeo 002 (El Niño 2026)"], []),
"b18": ("B", "", "Ponte: botão INSCREVA-SE animado 2 s sobre o mapa; depois, o termômetro da faixa Niño 3.4 reaparece com uma segunda escala ao lado (vazia).",
        ["botão INSCREVA-SE (2 s)", "rótulo DUAS RÉGUAS"], []),
# ---------------- 4 · A OUTRA RÉGUA ----------------
"b19": ("B", "", "O Pacífico tropical inteiro (20°N–20°S) acende numa cor quente fraca; a faixa Niño 3.4 continua em brasa; a cor de fundo é 'subtraída' (some) e a brasa da faixa diminui — a régua relativa em imagem.",
        ["aba 4 · A OUTRA RÉGUA", "rótulo ÍNDICE RELATIVO (RONI) · OFICIAL NA NOAA DESDE FEV/2026", "equação simples FAIXA − TRÓPICOS"], [(NAVIO, "NOAA", "inserto 2 s: quem mede")]),
"b20": ("doc", "", "Barras verticais grossas do RONI: 1982-83 2,40 · 1997-98 2,28 · 2015-16 2,25 · 2026 (ago–out) 1,97; a de 2026 fica mais baixa, em brasa.",
        ["selo NOAA/CPC · RONI · TRIMESTRE AGO–OUT 2026"], []),
"b21": ("doc", "", "Linha horizontal em 2,5 (MAIOR DESDE 1950) sobre as barras; um medidor de probabilidade (meia-lua) enche até 60%.",
        ["ficha ~60% DE CHANCE · OUT–DEZ/NOV–JAN (CPC, 12 NOV 2026)", "rótulo CHANCE, NÃO CERTEZA"], []),
"b22": ("A", "a câmera vira do Pacífico para o Brasil", "Globo gira de oeste para leste até o Brasil de satélite; na palavra 'chuva', a camada IMERG do Brasil (anomalia laranja × azul) começa a aparecer.",
        ["selo BOM (AUSTRÁLIA) · 24 NOV: RELATIVO AINDA ABAIXO DE 1982-83"], [(GOES, "espaço", "disco inteiro real com o Brasil, 3 s"), (NA, "chuva", "camada IMERG Brasil")]),
# ---------------- 5 · O QUE JÁ CHEGOU AO BRASIL ----------------
"b23": ("G", "", "Brasil de satélite com a camada IMERG de anomalia (1/10–25/11 × 2001–2020) se pintando estado por estado; relógio de meia em meia hora no canto.",
        ["aba 5 · O QUE JÁ CHEGOU AO BRASIL", "rótulo NASA · CHUVA MEDIDA POR SATÉLITE · 1 OUT–25 NOV 2026"], [(NA, "satélite", "camada IMERG Brasil")]),
"b24": ("G", "zoom até o Paraná", "Zoom no Paraná em relevo; a camada azul pulsa; FOTO de Pitanga (outro quadro: a rodovia molhada) por 2 s.",
        ["contador 590 MM × 323 NORMAL", "ficha 176%", "legenda PITANGA (PR) · 5 NOV 2026"], [(NA + "imerg-PR-anomalia-camada.png", "Paraná", "camada PR"), (PITANGA2, "Pitanga", "inserto 2 s")]),
"b25": ("G", "", "A câmera desce até o ponto de 868 mm (−24,75/−52,55) no centro-sul; um pino coral; régua 80 KM até Pitanga.",
        ["pino 868 MM EM 8 SEMANAS", "régua ~80 KM ATÉ PITANGA"], []),
"b26": ("A", "", "FOTO real (DER/AEN, 15/10) de água marrom sobre uma rodovia do Paraná, tela cheia, leve pan.",
        ["legenda PARANÁ · 15 OUT 2026", "rótulo SOLO ENCHARCADO = MAIS ENXURRADA"], [(DER, "previsão", "tela cheia 4 s")]),
"b27": ("G", "câmera sobe para o norte por cima do Brasil", "Voo do Paraná ao Amazonas; a camada IMERG em laranja aparece no Amazonas; contorno do estado em branco.",
        ["contador 211 MM × 337 NORMAL", "ficha 62%", "ícone 4 DE 10 LITROS FALTARAM"], [(NA + "imerg-AM-anomalia-camada.png", "Amazonas", "camada AM")]),
"b28": ("A", "", "FOTO real do rio Negro/Manaus (Commons/Agência Brasil, data na legenda) por 3 s; volta ao satélite com céu limpo sobre a floresta.",
        ["legenda AMAZONAS · <data da foto>"], [(AM, "floresta", "tela cheia 3 s")]),
"b29": ("G", "voo para o sul até o RS", "Rio Grande do Sul em relevo; a camada IMERG mostra laranja (abaixo da média) na maior parte do estado; ao lado, mini-linha do tempo 2023 · 2024 com ícone de cheia (sem foto de tragédia).",
        ["contador 268 MM × 318 NORMAL", "ficha 78% · ABAIXO DA MÉDIA"], [(NA + "imerg-RS-anomalia-camada.png", "Rio Grande do Sul", "camada RS"), (RS, "contrário", "tela cheia 3 s; legenda RIO GRANDE DO SUL · NOV 2026")]),
"b30": ("G", "", "Recuo para o Sul inteiro: o azul concentrado no Paraná, o laranja no RS; rótulo do INMET para os próximos meses.",
        ["rótulo EL NIÑO MUDA AS CHANCES · NÃO DÁ ORDENS", "selo INMET · NOV–JAN: SUL COM MAIS CHANCE DE CHUVA ACIMA"], []),
"b31": ("G", "recuo para o Brasil inteiro", "O Brasil inteiro com a anomalia IMERG: azul do PR a MG, laranja no Norte; os três números (176% · 62% · 78%) fixados sobre os estados.",
        ["legenda de cor ABAIXO / ACIMA DA MÉDIA"], [(NA, "país inteiro", "camada IMERG Brasil")]),
# ---------------- 6 · ATÉ FEVEREIRO ----------------
"b32": ("doc", "", "Linha do tempo horizontal dez · jan · fev · mar · abr 2027 com uma faixa em brasa que cresce até dez/jan e afina depois; medidor > 79%.",
        ["aba 6 · ATÉ FEVEREIRO", "ficha > 79%: FORTE OU MUITO FORTE ATÉ JAN–MAR (CPC, 12 NOV)", "rótulo ENFRAQUECE NO INÍCIO DE 2027"], [(FC + "04-pitanga-aereo-cheia-1.jpg", "daqui para frente", "fundo esmaecido 3 s atrás da linha do tempo; legenda PITANGA (PR) · 5 NOV 2026")]),
"b33": ("B", "", "Mapa editorial do Brasil pintado com o prognóstico do INMET (nov–jan): Sul e partes do SE/CO para o azul; Norte e áreas do NE para o laranja (só as áreas citadas, sem inventar contorno fino).",
        ["selo INMET · PAINEL EL NIÑO · 29 OUT 2026", "selo BOM: PICO EM DEZ OU JAN"], []),
"b34": ("B", "", "O mesmo mapa ganha uma camada de temperatura (acima do normal quase todo o país); rótulo de probabilidade.",
        ["rótulo PROBABILIDADE: AUMENTA A CHANCE, NÃO MARCA DIA NEM CIDADE"], []),
"b35": ("A", "", "Satélite da Amazônia (Blue Marble) com etiqueta 2015–2016; mini-gráfico simples (sem números inventados) de uma faixa de seca que passa do pico do Pacífico para o ano seguinte.",
        ["etiqueta SECA RECORDE NA AMAZÔNIA · 2015–2016 (SCIENTIFIC REPORTS)", "rótulo O PACÍFICO ESFRIA PRIMEIRO"], [(EO, "Amazônia", "tela cheia 3 s; legenda AMAZÔNIA · 2015")]),
# ---------------- A RESPOSTA ----------------
"b36": ("A", "recuo para o globo com Pacífico e Brasil (sem corte)", "Globo com o Pacífico e o Brasil; as três réguas acendem uma a uma: VALOR (curva 2026 em miniatura), TAMANHO (mancha × Brasil), LUGAR (costa em brasa).",
        ["aba A RESPOSTA", "fichas VALOR ✓ · TAMANHO ✓ · LUGAR ✓"], []),
"b37": ("G", "", "A quarta régua (relativa) aparece em cinza 'ainda não'; o globo gira para o Brasil e os três números da chuva acendem (176% · 62% · 78%).",
        ["ficha RÉGUA RELATIVA: AINDA NÃO (PODE ATÉ JAN)"], []),
"b38": ("G", "0,8 s sem trilha antes da revelação", "PAGAMENTO DO LOOP: vista de cima, a mancha ≥ 2 °C de 27/11/2026 em brasa; por cima, o contorno tracejado da mesma mancha em 27/11/2015, que cabe duas vezes dentro (o contorno é duplicado lado a lado para mostrar).",
        ["rótulos 2026 · 2015 (MESMO DIA)", "carimbo CABE DUAS VEZES"], [(OI, "contorno", "áreas 2026/2015")]),
"b39": ("B", "", "Card de serviço: celular simples com alerta; mapa do PR/SC em azul e do AM em laranja ao fundo.",
        ["card ALERTAS DA DEFESA CIVIL: SMS COM O SEU CEP PARA 40199", "rótulo AMAZONAS: ACOMPANHE O NÍVEL DOS RIOS"], [(DC, "Defesa Civil", "fundo esmaecido 3 s; legenda PARANÁ · NOV 2026")]),
"b40": ("B", "", "Encerramento: miniatura do vídeo 002 (El Niño 2026), logo do canal, mapa do Brasil com PR, SC e AM destacados ('manda para quem mora lá').",
        ["card do vídeo 002", "logo EM RELEVO"], []),
}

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
    json.dump({"_doc": "Lista plana de planos/mídias (nenhuma imagem de IA; satélite/dado NOAA/NASA, fotos AEN CC0, NOAA domínio público, Commons com licença).", "cenas": cenas},
              open(A / "cenas.json", "w"), ensure_ascii=False, indent=1)
    arquivos = sorted({m["arquivo"] for b in out for m in b["midias"]})
    fotos = [a for a in arquivos if a.startswith("dl/")]
    est = {k: sum(b["dur_est"] for b in out if b["estilo"] == k) for k in ("A", "B", "G", "doc")}
    eventos = sum(1 + len(b["camadas"]) + len(b["midias"]) for b in out)
    tf = [b["t_est"] for b in out if any(m["arquivo"].startswith("dl/") for m in b["midias"])]
    gaps = [round(y - x) for x, y in zip(tf, tf[1:])]
    L = ["# Storyboard: Em Relevo 008 (Super El Niño: o Pacífico passou 1997 e 2015)", "",
         f"Etapa 1 (28/11/2026). Fonte: `shared/storyboard.py` → `shared/storyboard.json`, `shared/cenas.json` (regenere com `python3 shared/storyboard.py`). "
         f"Duração estimada **~{int(t//60)}:{int(t%60):02d}**; {len(out)} blocos; ~{eventos} eventos visuais (~{eventos/(t/60):.0f}/min, alvo 2–4 s por evento); "
         f"tempo por estilo: A {est['A']:.0f} s · B {est['B']:.0f} s · G {est['G']:.0f} s · doc {est['doc']:.0f} s. **Zero imagem de IA**; {len(arquivos)} mídias/dados distintos, {len(fotos)} fotos reais; custo de imagem US$ 0.",
         f"Fotos reais nos tempos ~{', '.join(f'{int(x//60)}:{int(x%60):02d}' for x in tf)} (maior intervalo ~{max(gaps) if gaps else 0} s; regra da temporada: imagem real a cada ≤ 60–90 s, completar com satélite real NASA nos trechos de dado).", "",
         "## Linguagem visual (a do 002/005–007, visual v2)",
         "- **A = satélite** (Blue Marble + relevo ETOPO/SRTM) para lugar e impacto; **B = relevo editorial** (navy) para dado e rótulo; **G = dado de satélite sobre o relevo** (OISST em brasa, IMERG laranja × azul); **doc = papel claro** para as curvas do termômetro e as barras.",
         "- Câmera sempre em movimento até 2:00 (regra da temporada: nada de crossfade parado antes de 2:00); trocas A↔B só no corte; cada evento amarrado à palavra (gatilho) na etapa 2. Legenda só LUGAR · DATA; créditos só na descrição.", "",
         "## Assinaturas e fio condutor",
         "1. **O termômetro do Pacífico** (b02–b03, b06–b10, b36): a faixa Niño 3.4 desenhada no globo + as 4 curvas diárias OISST (1982/1997/2015 em cinza, 2026 em brasa). Mesma peça para toda a temporada.",
         "2. **A mancha na mesma escala** (b05, b11–b12, b38): o Brasil de satélite recortado sobre a mancha ≥ 3 °C (projeção de áreas iguais) e o contorno tracejado de 2015 (≥ 2 °C) que paga o loop.",
         "3. **Encostou** (b14–b16, b36): o bloco oblíquo da costa do Peru e dos Andes, com a água em brasa no pé da cordilheira (a cena da Thumb A).",
         "4. **As três réguas** (b10, b36–b37): VALOR · TAMANHO · LUGAR (+ a régua relativa em cinza).", "",
         "## Peças novas (prioridade; simplifique de baixo para cima se faltar tempo)",
         "1. **Curvas do Niño 3.4** (dados/oisst-008.json; atualizar até o dia da voz com `dados/scripts/oisst_calc.py` + as séries 1982/1997/2015 já salvas).",
         "2. **Mancha ≥ 3 °C / ≥ 2 °C em projeção de áreas iguais + Brasil recortado** (código das prévias em `embalagem/kit/previas.py` e `temporada-el-nino/thumbs/kit/`; grades OISST de 27/11 de 2026/2015/1997 em `~/cache/tmp/el008/a*.ascii`; contorno 2015 a partir de a2015).",
         "3. **Bloco oblíquo da costa** (kit `r3.py` da temporada, mesmo still da Thumb A).",
         "4. **Camadas IMERG** — já geradas para AM/PR/RS (`dados/nasa/`); Brasil em `~/cache/tmp/elnino/imerg/br-out-nov-anomalia-camada.png` (copiar para `dados/nasa/`).",
         "5. Barras (CPC semanal, Niño 1+2, RONI), medidor de probabilidade, linha do tempo e cards: componentes existentes do 002/007.", "",
         "## Mídias reais e dados", "| arquivo | blocos | licença/crédito (descrição) | status |", "|---|---|---|---|"]
    lic = {PITANGA: ("Foto: IAT/AEN (galeria CC0)", "baixada"), PITANGA2: ("Foto: IAT/AEN (galeria CC0)", "baixada"), DER: ("Foto: DER/AEN (galeria CC0)", "baixada"),
           TAO: ("NOAA (domínio público)", "A BAIXAR na etapa 2: NOAA Photo Library/PMEL, boia TAO com técnicos"),
           PERU: ("Wikimedia Commons, licença a conferir por arquivo", "A BAIXAR na etapa 2"),
           AM: ("Commons/Agência Brasil (CC BY 3.0 BR), data a conferir", "A BAIXAR na etapa 2"),
           GOES: ("NOAA/NESDIS GOES-18 (domínio público)", "A BAIXAR na etapa 2 (dia da voz)"), NAVIO: ("NOAA (domínio público)", "A BAIXAR na etapa 2"),
           RS: ("Commons/AEN-RS/Agência Brasil, licença a conferir", "A BAIXAR na etapa 2"), EO: ("NASA Earth Observatory (domínio público)", "A BAIXAR na etapa 2"),
           DC: ("AEN (galeria CC0)", "A BAIXAR na etapa 2"),
           NA: ("NASA GPM IMERG (GES DISC), domínio público", "gerado"), OI: ("NOAA OISST v2.1 (NCEI/PSL), domínio público", "gerado")}
    for a in arquivos:
        bs = ", ".join(b["id"] for b in out if any(m["arquivo"] == a for m in b["midias"]))
        cred, st = next((v for k, v in lic.items() if a.startswith(k)), ("", ""))
        L.append(f"| `{a}` | {bs} | {cred} | {st} |")
    L += ["", "## Plano por bloco", "| bloco | t est. | estilo | plano | camadas |", "|---|---|---|---|---|"]
    for b in out:
        L.append(f'| {b["id"]} | {int(b["t_est"]//60)}:{int(b["t_est"]%60):02d} | {b["estilo"]} | {b["plano"]} | {" · ".join(b["camadas"])} |')
    L += ["", "## Sensibilidade",
          "Sem foto de pessoa ferida, resgate ou TV; fotos de chuva sem pessoas em sofrimento (Pitanga e DER: sem pessoas); 2023/2024 no RS só como ícone na linha do tempo, sem foto de tragédia; vítimas não são citadas; legendas neutras LUGAR · DATA."]
    (R / "STORYBOARD.md").write_text("\n".join(L) + "\n")
    print(len(out), "blocos;", f"{t:.0f} s;", eventos, "eventos;", len(arquivos), "mídias;", "fotos em", tf, "gaps", gaps)

if __name__ == "__main__":
    main()
