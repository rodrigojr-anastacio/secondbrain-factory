"""Em Relevo 010: lista de cenas + HUD amarrados às palavras da voz -> shared/cues10.json (lido pelo Remotion e por mix10.py).
Uso: python3 shared/cenas10.py (depois de monta_audio_v2.py: usa tempos.json e whisper.json). Camadas: shared/camadas10.py; séries: dados/series-010.json."""
import json, re, unicodedata, sys
from pathlib import Path
A = Path(__file__).parent
tp = json.load(open(A / "tempos.json")); wh = json.load(open(A / "whisper.json"))
BLK = {b["id"]: b for b in tp["blocos"]}
def nn(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn"); return re.sub(r"[^a-z0-9]", "", s)
def Bs(b): return BLK[b]["s"]
def Be(b): return BLK[b]["e"]
def W(b, pal, k=0, off=0.0):
    s, e = BLK[b]["s"] - 0.05, BLK[b]["e"] + 0.05; n = 0
    for w in wh:
        if s <= w["s"] <= e and any(nn(w["w"]).startswith(nn(p)) and nn(p) for p in pal.split("|")):
            if n == k: return round(w["s"] + off, 3)
            n += 1
    print(f"AVISO: palavra '{pal}' ({k}) não achada em {b}", file=sys.stderr); return round(BLK[b]["s"] + 1.0 + off, 3)
TF = Be("b40") + 1.2; DUR = round(TF + 9.0, 3)
cenas = []; hud = []
def cena(t0, kind, **kw): cenas.append({"t0": round(t0, 3), "kind": kind, **kw})
def h(k, t0, t1, **kw): hud.append({"k": k, "t0": round(t0, 3), "t1": round(t1, 3), **kw})
def K(*pts): return [{"t": t, "lon": lo, "lat": la, "z": z} for t, lo, la, z in pts]
INF = 1e9
CORAL, AM, BRASA, AZ, NAVY, CI, BP = "#E8505B", "#FFD23F", "#E4220F", "#2F7FD8", "#1F2A44", "#3FD8FF", "#FBF8F1"
CID = {"SP": (-46.63, -23.55), "BSB": (-47.88, -15.79), "GYN": (-49.25, -16.68), "PMW": (-48.33, -10.18), "CGB": (-56.10, -15.60), "CGR": (-54.62, -20.47),
       "BH": (-43.94, -19.92), "RIO": (-43.20, -22.90), "POA": (-51.23, -30.03), "ROO": (-54.64, -16.47)}
def pino(c, t0, text, cor=CORAL, t1=INF, val=None, sz=1): return {"lon": CID[c][0], "lat": CID[c][1], "text": text, "val": val, "cor": cor, "t0": round(t0, 3), "t1": t1, "sz": sz}
OV = (-49.5, -17.8, 0.6)
def ov(t0=0, t1=None): return (t0, *OV)
LADO_Q = lambda t0: [pino("BSB", t0, "BRASÍLIA", BRASA), pino("GYN", t0 + 0.3, "GOIÂNIA", BRASA), pino("PMW", t0 + 0.6, "PALMAS", BRASA), pino("CGB", t0 + 0.9, "CUIABÁ", BRASA)]
SPN = lambda t0: pino("SP", t0, "SÃO PAULO", "#7FB2FF")

# ============================================================ b01: hook (Rondonópolis no mapa → Brasília na foto)
b = "b01"; s0 = Bs(b); tb = W(b, "Brasilia")
cena(0, "mapa", K=K((0, *CID["ROO"], 1.25), (tb - s0 + 0.2, CID["ROO"][0] + 1.2, CID["ROO"][1] + 0.6, 1.0)), cpc=[], pinos=[pino("ROO", s0 + 0.5, "RONDONÓPOLIS (MT)", BRASA, sz=1.0)], filter="brightness(1.45) saturate(1.2)")
h("termometro", W(b, "quarenta|42|42,3"), tb + 0.4, x=1440, y=420, de=26, para=42.3, label="31 AGO 2026 · RONDONÓPOLIS (MT)", size=150)
h("rotulo", s0 + 0.3, tb, text="RONDONÓPOLIS (MT) · 31 AGO 2026 · SATÉLITE")
cena(tb - 0.05, "foto", src="fotos/pzzb5237.jpg", z=[1.0, 1.1], ori="55% 50%", pan=[-40, 0])
h("rotulo", tb + 0.1, Be(b) + 1.0, text="BRASÍLIA · 30 AGO 2026")
h("carimbo", W(b, "nem|primavera") - 0.2, Be(b) + 0.8, x=1400, y=240, text="AINDA É INVERNO", size=90, cor=CORAL, rot=-5) if False else None

# ============================================================ b02: São Paulo, setembro de chuva
b = "b02"; s0 = Bs(b); tr = W(b, "recorde")
cena(s0, "foto", src="fotos/int9067.jpg", z=[1.0, 1.12], pan=[-30, 0])
h("rotulo", s0 + 0.2, tr, text="SÃO PAULO · SET 2026")
cena(tr - 0.1, "foto", src="fotos/int8789.jpg", z=[1.0, 1.1], pan=[30, 0])
h("rotulo", tr, Be(b) + 1.0, text="SÃO PAULO · SET 2026")
h("ficha", tr + 0.3, Be(b) + 1.0, x=1480, y=330, big="MAIS CHUVOSO", sub="SETEMBRO DESDE 1943 · SÃO PAULO", cor=CI, size=84, subsize=26)

# ============================================================ b03: a linha (estreia): campo Tmax set–nov/2026
b = "b03"; s0 = Bs(b); tl = W(b, "linha")
cena(s0, "mapa", K=K(ov(0), (4, -50, -17.0, 0.64), (Be(b) - s0, -49.5, -17.5, 0.6)), cpc=[{"k": "son2026", "t0": s0 + 0.2, "wipe": 3.0}], linha=[{"k": "son2026", "t0": tl - 0.3, "draw": 2.6}],
     pinos=[pino("BSB", s0 + 2.5, "BRASÍLIA", BRASA), pino("GYN", s0 + 2.8, "GOIÂNIA", BRASA), SPN(s0 + 3.4)])
h("aba", s0 + 0.2, s0 + 3.5, text="O MAPA")
h("ficha", W(b, "voce|Se", 0) - 0.1, Be(b) + 0.5, x=1600, y=250, big="CENTRO-OESTE", sub="SENTIU NA PELE", cor=BRASA, size=70, subsize=24)
h("ficha", W(b, "abriu") - 0.5, Be(b) + 0.5, x=1600, y=470, big="SÃO PAULO", sub="ABRIU O GUARDA-CHUVA", cor=AZ, size=70, subsize=24)

# ============================================================ b04: pergunta do título + loop 1983 × 2024
b = "b04"; s0 = Bs(b); t83 = W(b, "1983")
cena(s0, "mapa", K=K((0, -47, -17.5, 0.6), (Be(b) - s0, -52, -17.5, 0.6)), cpc=[{"k": "son2026", "t0": s0}], linha=[{"k": "son2026", "t0": s0, "draw": 0.1}], pinos=[pino("BSB", s0, "BRASÍLIA", BRASA), pino("GYN", s0, "GOIÂNIA", BRASA), SPN(s0)])
h("pergunta", W(b, "Entao"), W(b, "mapa") - 0.2, text="POR QUE O CALOR DO SUPER EL NIÑO\nPAROU ANTES DE SÃO PAULO?", sub="E NO VERÃO?", size=70, y=780)
h("texto", t83 - 0.2, t83 + 1.6, x=640, y=300, text="VERÃO 1983", size=64, font="anton", cor=CI)
h("texto", t83 - 0.2, t83 + 1.6, x=1280, y=300, text="VERÃO 2024", size=64, font="anton", cor="#FF8A1E")

# ============================================================ b05: os dois verões (colunas rápidas)
b = "b05"; s0 = Bs(b)
cena(s0, "colunas", titulo="DIAS DE CALOR FORA DO COMUM NO VERÃO · MÉDIA DE 7 CAPITAIS",
     paineis=[{"x": 440, "y": 240, "w": 1040, "h": 620, "max": 35, "gap": 160, "ref": {"val": 9.5, "t": s0 + 1.0, "label": "NORMAL ≈ 9–10"},
               "items": [{"lab": "VERÃO 1983 · CHUVOSO", "val": 3.6, "rot": "3,6", "cor": AZ, "t": W(b, "1983") - s0 + s0 - 0.2}, {"lab": "VERÃO 2024 · SECO", "val": 31.6, "rot": "31,6", "cor": "#FF8A1E", "t": W(b, "2024") - 0.2}], "lsize": 28}])

# ============================================================ b06–b08: a primeira peça (campo Tmax) em tela cheia, fichas, a linha
b = "b06"; s0 = Bs(b)
cena(s0, "mapa", K=K(ov(0), (Be(b) - s0, -50.5, -17.5, 0.64)), cpc=[{"k": "son2026", "t0": s0}], linha=[{"k": "son2026", "t0": s0, "draw": 0.1, "fo": 0.5}])
h("aba", s0 + 0.2, s0 + 3.5, text="1 · A LINHA")
h("selo", s0 + 0.5, Be(b) + 1, text="MÁXIMA MEDIDA · SET–NOV 2026 × NORMAL · NOAA")
h("legenda", W(b, "Vermelho") - 0.1, Be(b) + 1.0, y=150, itens=[{"cor": "#E83728", "text": "MAIS QUENTE"}, {"cor": "#2F6FD7", "text": "MAIS FRESCO"}])
b = "b07"; s0 = Bs(b); tgy, tpm, tsp, tcg = W(b, "Goiania"), W(b, "Palmas"), W(b, "Sao|cidade"), W(b, "Campo")
cena(s0, "mapa", K=K((0, -49.0, -14.0, 0.8), (tpm - s0 + 0.5, -48.5, -12.5, 1.0), (tsp - s0 - 0.4, -48.5, -12.5, 1.0), (tsp - s0 + 1.0, -49.5, -21.5, 0.9), (Be(b) - s0, -50, -21.5, 0.9)),
     cpc=[{"k": "son2026", "t0": s0}], pinos=[pino("GYN", tgy - 0.2, "GOIÂNIA", BRASA, val="+1,3"), pino("PMW", tpm - 0.2, "PALMAS", BRASA, val="+2,5"), pino("SP", tsp - 0.2, "SÃO PAULO", "#7FB2FF", val="−0,7"), pino("CGR", tcg - 0.2, "C. GRANDE", "#7FB2FF", val="−1,6")])
h("ficha", tgy - 0.1, tsp - 0.4, x=1580, y=300, big="+1,3 °C", sub="GOIÂNIA · MÁXIMA SET–NOV", cor=BRASA, size=120, subsize=26)
h("ficha", tpm, tsp - 0.4, x=1580, y=600, big="+2,5 °C", sub="PALMAS", cor=BRASA, size=100, subsize=26)
h("ficha", tsp - 0.1, Be(b) + 1.0, x=1580, y=300, big="−0,7 °C", sub="CIDADE DE SÃO PAULO · MÁXIMA MÉDIA", cor=AZ, size=120, subsize=26)
h("ficha", tcg, Be(b) + 1.0, x=1580, y=600, big="−1,6 °C", sub="CAMPO GRANDE", cor=AZ, size=100, subsize=26)
b = "b08"; s0 = Bs(b); tmn, tsp8, tnov = W(b, "Mato"), W(b, "paulista"), W(b, "Novo|Novembro")
cena(s0, "mapa", K=K((0, -50.5, -17.0, 0.7), (tsp8 - s0, -50, -21.0, 0.85), (tnov - s0 - 0.3, -49.5, -20.0, 0.8), (Be(b) - s0, -49.5, -19.0, 0.72)),
     cpc=[{"k": "son2026", "t0": s0, "t1": tnov - 0.2, "fo": 0.6}, {"k": "nov2026", "t0": tnov, "t1": Be(b) + 0.4, "fi": 0.8}], linha=[{"k": "son2026", "t0": s0, "draw": Be("b08") - s0 - 5.0 if False else 7.0}],
     pinos=[pino("SP", s0 + 5.0, "CAPITAL", "#7FB2FF")], rot=[{"lon": -50.2, "lat": -20.3, "text": "NOROESTE DE SP", "t0": W(b, "noroeste"), "size": 40, "cor": "#FFD0C8"}])
h("rotulo", s0 + 0.3, tnov - 0.3, text="A LINHA")
h("ficha", W(b, "noroeste"), tnov - 0.2, x=1600, y=330, big="LADO QUENTE", sub="NOROESTE DE SÃO PAULO", cor=BRASA, size=70, subsize=24)
h("ficha", W(b, "capital|A"), tnov - 0.2, x=1600, y=560, big="LADO FRESCO", sub="A CAPITAL", cor=AZ, size=70, subsize=24)
h("selo", tnov, Be(b) + 0.8, text="SÓ NOVEMBRO · SÃO PAULO +0,3 °C · ESTAÇÃO INTEIRA −0,7 °C")

# ============================================================ b09: termômetro do Pacífico
b = "b09"; s0 = Bs(b)
cena(s0, "cartoes", escuro=True, titulo="OCEANO PACÍFICO · FAIXA NIÑO 3.4 · NOAA OISST", itens=[
    {"k": "caixa", "x": 700, "y": 560, "w": 760, "h": 420, "text": "+3,68 °C", "size": 190, "sub": "ACIMA DO NORMAL · 03 DEZ 2026", "subsize": 30, "cor": BRASA, "corTexto": BRASA, "fundo": "rgba(251,248,241,.96)", "t": s0 + 0.4},
    {"k": "caixa", "x": 1440, "y": 560, "w": 560, "h": 300, "text": "+0,5 °C", "size": 130, "sub": "LIMITE DO EL NIÑO", "subsize": 30, "cor": BP, "corTexto": NAVY, "fundo": "rgba(251,248,241,.96)", "t": W(b, "meio|comeca")}])
cena(s0 + 0.0, "cartoes", escuro=True, titulo="OCEANO PACÍFICO · FAIXA NIÑO 3.4 · NOAA OISST", itens=cenas.pop()["itens"])

# ============================================================ b10–b13: a segunda peça (faixa de chuva)
b = "b10"; s0 = Bs(b); tfx = W(b, "faixa", 0)
cena(s0, "mapa", K=K(ov(0), (6, -52.5, -21.5, 0.66), (Be(b) - s0, -46, -20.0, 0.66)), imerg=[{"k": "2026", "t0": s0 + 0.2, "op": 0.9, "fi": 2.0}],
     pinos=[SPN(s0 + 6)])
h("aba", s0 + 0.2, s0 + 3.5, text="2 · A FAIXA DE CHUVA")
h("selo", s0 + 0.5, Be(b) + 1, text="CHUVA ACIMA DA MÉDIA · SET–NOV 2026 · NASA")
h("rotulo", tfx - 0.2, Be(b) + 1.0, text="A FAIXA DE CHUVA: PARANÁ · MATO GROSSO DO SUL → SÃO PAULO → SUL DE GOIÁS E MINAS")
b = "b11"; s0 = Bs(b); tpr = W(b, "sudoeste"); tnr = W(b, "norte")
cena(s0, "mapa", K=K((0, -50, -23.0, 0.9), (tpr - s0 + 0.5, -52.8, -26.0, 1.1), (tnr - s0 - 0.4, -52.8, -26.0, 1.1), (tnr - s0 + 1.2, -48.5, -17.0, 0.7), (Be(b) - s0, -48.5, -17.0, 0.7)), imerg=[{"k": "2026", "t0": s0, "op": 0.9}])
h("ficha", W(b, "200|duzentos|Em") - 0.1, tpr - 0.2, x=1580, y=300, big="+200 A +600 MM", sub="ACIMA DO NORMAL · EM BOA PARTE DA FAIXA", cor=CI, size=84, subsize=26)
h("ficha", tpr, tnr - 0.2, x=1580, y=300, big="1.150 MM", sub="SUDOESTE DO PARANÁ · 3 MESES", cor=CI, size=110, subsize=26)
h("rotulo", tnr - 0.1, Be(b) + 1.0, text="AO NORTE DA FAIXA: CHUVA PERTO DA MÉDIA")
b = "b12"; s0 = Bs(b); tra = W(b, "rastro")
cena(s0, "goes", srcs=[f"fotos/goes{d}.jpg" for d in ("330", "332", "334", "336", "337", "338")], datas=["30 NOV 2026", "02 DEZ 2026", "04 DEZ 2026", "06 DEZ 2026"][:0] or None, z=[1.0, 1.22], pos="68% 15%", ori="72% 22%", t1=tra - 0.2)
cena(tra - 0.2, "mapa", K=K((0, -50, -22.0, 0.66), (Be(b) - tra + 0.2, -48, -20.5, 0.7)), imerg=[{"k": "2026", "t0": tra - 0.2, "op": 0.9}])
h("rotulo", s0 + 0.4, tra - 0.2, text="VENTO A ~12 KM DE ALTURA MAIS FORTE SOBRE O SUL · FRENTES FRIAS LENTAS NO CENTRO-SUL · GOES-19")
h("rotulo", tra, Be(b) + 1.0, text="O RASTRO DAS FRENTES: CHUVA ACUMULADA SET–NOV 2026 · NASA")
b = "b13"; s0 = Bs(b); tcd = W(b, "card")
cena(s0, "mapa", K=K((0, -49.5, -17.5, 0.6), (Be(b) - s0, -49.5, -18.0, 0.66)), cpc=[{"k": "son2026", "t0": s0, "op": 0.75}], imerg=[{"k": "2026", "t0": s0, "op": 0.8}], linha=[{"k": "son2026", "t0": s0, "draw": 0.1}])
h("ficha", W(b, "Debaixo|nuvem") - 0.1, W(b, "Fora") - 0.1, x=1480, y=720, big="NUVEM E CHUVA", sub="SEGURAM A TEMPERATURA", cor=AZ, size=70, subsize=24)
h("ficha", W(b, "Fora"), Be(b) + 1, x=1480, y=560, big="CÉU ABERTO E SOL", sub="DIA APÓS DIA", cor=BRASA, size=70, subsize=24)
h("cardvid", tcd - 0.3, Be(b) + 1.5, text="VÍDEO 008 · O PACÍFICO PASSOU DO LIMITE")

# ============================================================ b14: calendário
b = "b14"; s0 = Bs(b)
cena(s0, "cartoes", titulo="EL NIÑO NO SUDESTE · QUANDO A INFLUÊNCIA É MAIS FORTE", itens=[
    {"k": "caixa", "x": 330, "y": 480, "w": 360, "h": 380, "text": "INVERNO", "size": 70, "sub": "MAIS FORTE", "cor": AZ, "t": s0 + 0.4},
    {"k": "caixa", "x": 760, "y": 480, "w": 360, "h": 380, "text": "PRIMAVERA", "size": 70, "sub": "MAIS FORTE", "cor": AZ, "t": s0 + 0.9},
    {"k": "caixa", "x": 1190, "y": 480, "w": 360, "h": 380, "text": "VERÃO", "size": 70, "sub": "VARIA DE UM EPISÓDIO PARA OUTRO", "subsize": 24, "cor": "#FF8A1E", "tr": True, "t": W(b, "verao")},
    {"k": "caixa", "x": 1620, "y": 480, "w": 360, "h": 380, "text": "OUTONO", "size": 70, "cor": "#7C899E", "t": s0 + 1.4, "op": 0.5}])
h("selo", W(b, "INMET|INMÉT|segundo") , Be(b) + 1, text="FONTE: INMET")

# ============================================================ b15–b19: 2023 × 2026
b = "b15"; s0 = Bs(b)
cena(s0, "mapa", K=K(ov(0), (Be(b) - s0, -49.5, -18.3, 0.62)), cpc=[{"k": "son2023", "t0": s0 + 0.2, "wipe": 2.0}], linha=[{"k": "son2023", "t0": s0 + 1.5, "draw": 2.2}], pinos=[SPN(s0 + 2.0) | {"cor": BRASA}, pino("CGB", s0 + 2.4, "CUIABÁ", BRASA)])
h("aba", s0 + 0.2, s0 + 3.5, text="3 · 2023 × 2026")
h("selo", s0 + 0.5, Be(b) + 1, text="MÁXIMA MEDIDA · SET–NOV 2023 × NORMAL · NOAA")
h("ficha", W(b, "Sao|paulo", 0) + 0.3, Be(b) + 1, x=1580, y=300, big="+3,3 °C", sub="SÃO PAULO · 2023", cor=BRASA, size=120, subsize=26)
h("ficha", W(b, "Cuiaba"), Be(b) + 1, x=1580, y=560, big="+4,0 °C", sub="CUIABÁ · 2023", cor=BRASA, size=110, subsize=26)
b = "b16"; s0 = Bs(b); tmx = W(b, "Mesmo")
cena(s0, "foto", src="fotos/c0-ondadecal.jpg", z=[1.0, 1.1], caixa=1500, bg="fotos/c0-ondadecal.jpg", pan=[0, 0])
h("rotulo", s0 + 0.2, tmx, text="PIRACICABA (SP) · 13 NOV 2023")
h("termometro", W(b, "37|trinta"), tmx + 0.2, x=1580, y=300, de=30, para=37.7, label="CAPITAL PAULISTA · 13 NOV 2023 · 2ª MAIOR MARCA DESDE 1943", size=130)
cena(tmx - 0.1, "mapas", paineis=[
    {"x": 0, "w": 960, "titulo": "2023", "cor": BRASA, "K": K((0, -47, -22, 0.7)), "cpc": [{"k": "son2023", "t0": tmx - 0.1}], "pinos": [pino("SP", tmx, "SP", BRASA, val="+3,3", sz=1.2)]},
    {"x": 960, "w": 960, "titulo": "2026", "cor": AZ, "K": K((0, -47, -22, 0.7)), "cpc": [{"k": "son2026", "t0": tmx - 0.1}], "pinos": [pino("SP", tmx, "SP", "#7FB2FF", val="−0,7", sz=1.2)]}])
h("ficha", tmx + 0.8, Be(b) + 1, x=960, y=900, big="4 °C DE DIFERENÇA", sub="MESMO FENÔMENO · MESMA ESTAÇÃO · MÁXIMAS DE SÃO PAULO", cor=AM, size=84, subsize=26)
b = "b17"; s0 = Bs(b); t23, t26 = W(b, "2023"), W(b, "2026")
cena(s0, "mapas", paineis=[
    {"x": 0, "w": 960, "titulo": "2023", "cor": NAVY, "K": K((0, -50.0, -25.5, 0.5)), "imerg": [{"k": "2023", "t0": s0 + 0.2}], "pinos": [pino("POA", s0 + 1, "P. ALEGRE", "#FFFFFF", sz=1.1), pino("SP", s0 + 1, "SP", "#FFFFFF", sz=1.1)],
     "barras": [{"x": 250, "val": 199, "lab": "P. ALEGRE", "t": t23 + 0.5, "cor": AZ}, {"x": 560, "val": 106, "lab": "SÃO PAULO", "t": t23 + 1.2, "cor": "#7C899E"}]},
    {"x": 960, "w": 960, "titulo": "2026", "cor": NAVY, "K": K((0, -50.0, -25.5, 0.5)), "imerg": [{"k": "2026", "t0": s0 + 0.2}], "pinos": [pino("POA", s0 + 1, "P. ALEGRE", "#FFFFFF", sz=1.1), pino("SP", s0 + 1, "SP", "#FFFFFF", sz=1.1)],
     "barras": [{"x": 250, "val": 110, "lab": "P. ALEGRE", "t": t26 + 0.5, "cor": "#7C899E"}, {"x": 560, "val": 202, "lab": "SÃO PAULO", "t": t26 + 1.2, "cor": AZ}]}])
h("rotulo", s0 + 0.5, Be(b) + 1, text="CHUVA SET–NOV · % DO NORMAL 1991–2020 · NASA IMERG")
b = "b18"; s0 = Bs(b); tgo = W(b, "Goiania")
cena(s0, "mapa", K=K((0, -49, -23.3, 0.62), (Be(b) - s0, -49, -23.3, 0.62)), imerg=[{"k": "2023", "t0": s0, "t1": W(b, "uns") + 0.5, "fo": 1.2}, {"k": "2026", "t0": W(b, "uns") + 0.2, "fi": 1.6}],
     regua=[{"lon0": CID["POA"][0], "lat0": CID["POA"][1], "lon1": CID["SP"][0], "lat1": CID["SP"][1], "text": "~850 KM", "t0": s0 + 0.8}], pinos=[pino("POA", s0 + 0.5, "P. ALEGRE", "#FFFFFF"), SPN(s0 + 0.5), pino("GYN", tgo, "GOIÂNIA", BRASA)])
h("ficha", tgo - 0.2, Be(b) + 1, x=1580, y=300, big="51% DA CHUVA", sub="GOIÂNIA 2023 · MÁXIMAS +3 °C", cor=BRASA, size=80, subsize=26)
b = "b19"; s0 = Bs(b)
def mini(ano, tit, cor, cp, pins): return {"w": 640, "y": 190, "h": 640, "titulo": tit, "cor": cor, "K": K((0, -47.5, -17.5, 0.23)), "cpc": [{"k": cp, "t0": s0 + 0.2}], "linha": [{"k": cp, "t0": s0 + 0.8, "draw": 1.8}], "pinos": pins}
cena(s0, "mapas", paineis=[
    {"x": 0, **mini(2015, "2015", "#8A5A14", "son2015", [pino("CGR", s0 + 1, "C. GRANDE", "#7FB2FF", val="−0,9", sz=0.6), pino("GYN", s0 + 1.4, "GOIÂNIA", BRASA, val="+3,1", sz=0.6), pino("BH", s0 + 1.8, "BH", BRASA, val="+3,3", sz=0.6)])},
    {"x": 640, **mini(2023, "2023", BRASA, "son2023", [pino("GYN", s0 + 2.0, "GOIÂNIA", BRASA, sz=0.6), pino("SP", s0 + 2.0, "SP", BRASA, sz=0.6)])},
    {"x": 1280, **mini(2026, "2026", AZ, "son2026", [pino("GYN", s0 + 2.4, "GOIÂNIA", BRASA, sz=0.6), pino("SP", s0 + 2.4, "SP", "#7FB2FF", sz=0.6)])}])
h("ficha", W(b, "Tres"), Be(b) + 1.0, x=960, y=900, big="TRÊS EL NIÑOS, A MESMA LINHA", sub="MUDA SÓ ONDE ELA PASSA", cor=AM, size=76, subsize=26)

# ============================================================ b20: CTA ponte
b = "b20"; s0 = Bs(b)
cena(s0, "mapa", K=K(ov(0), (Be(b) - s0, -49.5, -17.5, 0.62)), cpc=[{"k": "son2026", "t0": s0}], linha=[{"k": "son2026", "t0": s0, "draw": 0.1}],
     pinos=[pino("BSB", s0 + 1.8, "BRASÍLIA", BRASA), pino("GYN", s0 + 2.2, "GOIÂNIA", BRASA), pino("CGB", s0 + 3.0, "CUIABÁ", BRASA), SPN(s0 + 3.6), pino("CGR", s0 + 4.0, "C. GRANDE", "#7FB2FF")])
h("botao", W(b, "inscreve|inscrevo"), W(b, "inscreve|inscrevo") + 2.6)

# ============================================================ b21–b23: de baixo da faixa
b = "b21"; s0 = Bs(b); tsp = W(b, "Sao|paulo", 0); tou, tno = W(b, "outubro"), W(b, "novembro|terceiro")
cena(s0, "foto", src="fotos/int8926.jpg", z=[1.0, 1.1], pan=[30, 0], t1=tsp + 1.0)
cena(tsp + 1.0, "mapa", K=K((0, -46.63, -22.8, 1.0), (Be(b) - tsp - 1.0, -47.5, -22.5, 0.9)), imerg=[{"k": "2026", "t0": tsp + 1.0, "op": 0.7}], pinos=[SPN(tsp + 1.2)])
h("aba", s0 + 0.2, s0 + 3.2, text="4 · DE QUE LADO VOCÊ ESTÁ")
h("ficha", tsp + 0.4, tou - 0.1, x=1580, y=300, big="SET: 1º", sub="SETEMBRO MAIS CHUVOSO DESDE 1943", cor=CI, size=100, subsize=26)
h("ficha", tou - 0.1, tno - 0.1, x=1580, y=300, big="OUT: 2º", sub="2º OUTUBRO MAIS CHUVOSO · SÉRIE DA PREFEITURA", cor=CI, size=100, subsize=24, maxw=980)
h("ficha", tno - 0.1, W(b, "soma") - 0.1, x=1580, y=300, big="NOV: 3º", sub="3º NOVEMBRO MAIS CHUVOSO DESDE 1961", cor=CI, size=100, subsize=26)
h("ficha", W(b, "soma"), Be(b) + 1.0, x=1580, y=300, big="202%", sub="DA CHUVA NORMAL · SET–NOV · SÃO PAULO", cor=CI, size=130, subsize=26)
b = "b22"; s0 = Bs(b); trj = W(b, "Rio", 0); tnv = W(b, "novembro|Mas")
cena(s0, "mapa", K=K((0, -46.63, -23.55, 0.95), (trj - s0 - 0.3, -46.63, -23.55, 0.95), (trj - s0 + 1.2, -43.6, -22.7, 1.0), (Be(b) - s0, -43.6, -22.7, 1.0)), imerg=[{"k": "2026", "t0": s0, "op": 0.7}], cpc=[{"k": "son2026", "t0": s0, "op": 0.35}],
     pinos=[SPN(s0 + 0.3), pino("RIO", trj, "RIO", "#7FB2FF")])
h("ficha", s0 + 0.5, trj - 0.2, x=1580, y=300, big="GUARDA-CHUVA", sub="EM VEZ DE VENTILADOR · SÃO PAULO", cor=CI, size=80, subsize=26)
h("ficha", trj, tnv - 0.1, x=1580, y=300, big="+68% CHUVA", sub="RIO · MÁXIMA PERTO DO NORMAL", cor=CI, size=90, subsize=26)
h("selo", tnv, Be(b) + 1.0, text="NOVEMBRO: RIO +1,2 °C")
b = "b23"; s0 = Bs(b); tcg = W(b, "Campo"); tdz = W(b, "dezembro")
cena(s0, "mapa", K=K((0, -54.6, -20.5, 0.9), (tdz - s0 - 0.5, -54.6, -20.5, 0.95)), imerg=[{"k": "2026", "t0": s0, "op": 0.7}], cpc=[{"k": "son2026", "t0": s0, "op": 0.4}], pinos=[pino("CGR", s0 + 0.4, "C. GRANDE", "#7FB2FF", val="−1,6")], t1=tdz - 0.3)
cena(tdz - 0.3, "goes", srcs=["fotos/goesbr336.jpg", "fotos/goesbr337.jpg"], z=[1.0, 1.1], pos="50% 50%", ori="45% 45%", datas=["03 DEZ 2026 · GOES-19", "04 DEZ 2026 · GOES-19"])
h("ficha", tcg, tdz - 0.3, x=1580, y=300, big="−1,6 °C", sub="CAMPO GRANDE · PRIMAVERA MAIS FRESCA DAS CAPITAIS QUE MEDIMOS", cor=AZ, size=100, subsize=24, maxw=1000)
h("ficha", tcg + 3.0, tdz - 0.3, x=1580, y=600, big="+58% CHUVA", sub="CAMPO GRANDE · SET–NOV", cor=CI, size=84, subsize=26)
h("selo", tdz, Be(b) + 1.0, text="FRENTE FRIA · 03–04 DEZ 2026 · GOES-19")
h("ficha", W(b, "27|vinte"), Be(b) + 1.0, x=1580, y=300, big="27 °C", sub="MÁXIMA DE CAMPO GRANDE · 4 DEZ", cor=AZ, size=120, subsize=26)

# ============================================================ b24–b26: do lado quente e a borda
b = "b24"; s0 = Bs(b); tgy, tbs, tal = W(b, "Goiania"), W(b, "Brasilia"), W(b, "alerta")
cena(s0, "mapa", K=K((0, -49.0, -14.5, 0.85), (Be(b) - s0, -48.5, -15.0, 0.85)), cpc=[{"k": "son2026", "t0": s0}], pinos=[pino("GYN", tgy - 0.2, "GOIÂNIA", BRASA, val="+1,3"), pino("BSB", tbs - 0.2, "BRASÍLIA", BRASA, val="+0,7"), pino("CGB", tal, "CUIABÁ", BRASA)],
     ufs=[{"uf": u, "t0": tal, "cor": "#FF3B30", "w": 7, "fill": "#FF3B30", "fo": 0.18} for u in ("MT", "GO", "DF", "TO", "MS")])
h("aba", s0 + 0.2, s0 + 3.0, text="DO LADO QUENTE")
h("ficha", tgy, tal - 0.2, x=1580, y=300, big="+1,3 °C", sub="GOIÂNIA · MÁXIMAS DA PRIMAVERA", cor=BRASA, size=110, subsize=26)
h("ficha", tbs, tal - 0.2, x=1580, y=600, big="+0,7 °C", sub="BRASÍLIA", cor=BRASA, size=100, subsize=26)
h("carimbo", tal, tal + 3.5, x=1480, y=270, text="ALERTA VERMELHO", size=76, cor=BRASA, rot=-4)
h("ficha", W(b, "41|quarenta"), Be(b) + 1.0, x=1480, y=560, big="41 °C", sub="PREVISTOS EM CUIABÁ · INMET · FIM DE SETEMBRO", cor=BRASA, size=130, subsize=24)
b = "b25"; s0 = Bs(b); tbo = W(b, "87|oitenta")
cena(s0, "mapa", K=K((0, -43.94, -19.92, 1.15), (Be(b) - s0, -44.5, -19.5, 1.0)), cpc=[{"k": "son2026", "t0": s0, "op": 0.9}], imerg=[{"k": "2026", "t0": s0, "op": 0.75}], linha=[{"k": "son2026", "t0": s0, "draw": 0.1}], pinos=[pino("BH", s0 + 0.3, "BELO HORIZONTE", "#FFFFFF")])
h("rotulo", s0 + 0.3, Be(b) + 1.0, text="NA BORDA DA FAIXA")
h("ficha", tbo - 0.2, W(b, "nov|Em") - 0.1, x=1560, y=300, big="+87% CHUVA", sub="BELO HORIZONTE · SET–NOV", cor=CI, size=100, subsize=26)
h("ficha", tbo + 1.0, W(b, "nov|Em") - 0.1, x=1580, y=560, big="+0,9 °C", sub="MÁXIMA DA PRIMAVERA · QUASE 1 GRAU ACIMA", cor=BRASA, size=100, subsize=24)
h("ficha", W(b, "nov|Em"), Be(b) + 1.0, x=1580, y=720, big="NOV: +2,2 °C", sub="BELO HORIZONTE", cor=BRASA, size=84, subsize=26)
b = "b26"; s0 = Bs(b); tpm, tcb = W(b, "Palmas"), W(b, "Cuiaba")
cena(s0, "mapa", K=K((0, -48.3, -11.0, 1.0), (tcb - s0 - 0.6, -48.3, -11.0, 1.0), (tcb - s0 + 1.0, -53.5, -15.5, 0.9), (Be(b) - s0, -53.5, -15.5, 0.9)), cpc=[{"k": "son2026", "t0": s0}], linha=[{"k": "son2026", "t0": s0, "draw": 0.1}],
     pinos=[pino("PMW", s0 + 0.4, "PALMAS", BRASA, val="+2,5"), pino("CGB", tcb - 0.2, "CUIABÁ", BRASA)])
h("ficha", s0 + 0.5, tcb - 0.2, x=1580, y=300, big="+2,5 °C", sub="PALMAS · PRIMAVERA MAIS QUENTE DAS CAPITAIS QUE MEDIMOS", cor=BRASA, size=110, subsize=22, maxw=1000)
h("ficha", tcb, W(b, "novembro|esquentou"), x=1580, y=300, big="+0,3 °C", sub="CUIABÁ · QUASE EM CIMA DA LINHA", cor=BRASA, size=110, subsize=26)
h("ficha", W(b, "novembro|esquentou"), Be(b) + 1.0, x=1580, y=300, big="NOV: +2,0 °C", sub="CUIABÁ · SÓ NOVEMBRO", cor=BRASA, size=100, subsize=26)
b = "b27"; s0 = Bs(b)
cena(s0, "mapa", K=K((0, -49.5, -17.5, 0.6), (Be(b) - s0 + 0.5, -49.5, -18.0, 0.55)), cpc=[{"k": "son2026", "t0": s0, "op": 0.7}], imerg=[{"k": "2026", "t0": s0, "op": 0.7}], linha=[{"k": "son2026", "t0": s0, "draw": 0.1}])
h("pergunta", s0 + 0.3, Be(b) + 0.9, text="O VERÃO VAI REPETIR A PRIMAVERA?", size=84, y=120)

# ============================================================ b28–b33: 44 verões
b = "b28"; s0 = Bs(b)
cena(s0, "grade", titulo="44 VERÕES · 1982–2025 · 7 CAPITAIS · ERA5 / COPERNICUS", t_ini=s0)
h("aba", s0 + 0.2, s0 + 3.0, text="5 · 44 VERÕES")
h("selo", s0 + 1, Be(b) + 1, text="ERA5 · COPERNICUS · MÁXIMA ENTRE OS 10% MAIS QUENTES")
b = "b29"; s0 = Bs(b); tc, tgo, tsp = W(b, "Cuiaba"), W(b, "Goiania"), W(b, "Sao|paulo|Em")
cenas[-1]["t1"] = s0  # a grade continua: cena nova com os verões de El Niño forte acesos
cena(s0, "grade", pronto=True, titulo="44 VERÕES · 1982–2025 · 7 CAPITAIS · ERA5 / COPERNICUS", dest=[{"t": s0 + 0.6, "anos": ["1983", "1998", "2016", "2024"], "cor": "#FF8A1E"}], rotulos=[])
h("contador", s0 + 1.2, tc - 0.1, x=900, y=300, de=9.5, para=18, dec=0, un="DIAS", label="MÉDIA DOS 4 VERÕES DE EL NIÑO FORTE · O DOBRO", size=110, cor=AM, dur=2.0)
h("ficha", tc - 0.1, tgo - 0.2, x=900, y=330, big="28,5", sub="CUIABÁ · DIAS DE CALOR", cor="#FF8A1E", size=96, subsize=26)
h("ficha", tgo, tsp - 0.2, x=900, y=330, big="~20", sub="GOIÂNIA", cor="#FF8A1E", size=96, subsize=26)
h("ficha", tsp, Be(b) + 1.2, x=900, y=330, big="15", sub="SÃO PAULO", cor="#FF8A1E", size=96, subsize=26)
b = "b30"; s0 = Bs(b); t24 = W(b, "2024"); tch = W(b, "choveu")
cena(s0, "grade", pronto=True, solo={"ano": "2024", "t": t24 - 0.1}, titulo="44 VERÕES · 1982–2025 · 7 CAPITAIS · ERA5 / COPERNICUS", dest=[{"t": s0, "anos": ["1983", "1998", "2016"], "cor": "#C9A57A"}, {"t": t24 - 0.2, "anos": ["2024"], "cor": BRASA}])
h("selo", t24, tch, text="2024: RECORDE DA SÉRIE · 31,6 DIAS")
cena(tch - 0.3, "colunas", titulo="VERÃO 2024 · DIAS DE CALOR FORA DO COMUM E CHUVA",
     paineis=[{"x": 160, "y": 240, "w": 780, "h": 560, "max": 72, "gap": 40, "titulo": "DIAS DE CALOR", "ref": {"val": 9.5, "t": tch, "label": "NORMAL ≈ 9–10"},
               "items": [{"lab": "CUIABÁ", "val": 57, "rot": "57", "cor": BRASA, "t": t24 + 0.3}, {"lab": "C. GRANDE", "val": 49, "rot": "49", "cor": BRASA, "t": t24 + 1.0}, {"lab": "SÃO PAULO", "val": 29, "rot": "29", "cor": BRASA, "t": t24 + 1.7}], "lsize": 24},
              {"x": 1060, "y": 240, "w": 700, "h": 560, "max": 120, "gap": 120, "titulo": "CHUVA (% DO NORMAL)", "ref": {"val": 100, "t": tch, "label": "NORMAL"},
               "items": [{"lab": "SÃO PAULO", "val": 77, "rot": "77%", "cor": "#C9A57A", "t": tch + 0.4}, {"lab": "C. GRANDE", "val": 46, "rot": "<50%", "cor": "#C9A57A", "t": tch + 1.4}], "lsize": 24}])
b = "b31"; s0 = Bs(b); t83 = W(b, "1983"); tcg = W(b, "Campo")
cena(s0, "grade", pronto=True, titulo="44 VERÕES · 1982–2025 · 7 CAPITAIS · ERA5 / COPERNICUS", dest=[{"t": t83 - 0.5, "anos": ["1983"], "cor": AZ}])
h("selo", W(b, "Sudeste|No"), Be(b) + 1, text="1983: 3,6 DIAS DE CALOR · UM DOS 3 VERÕES MAIS FRESCOS DA SÉRIE")
h("ficha", tcg, Be(b) + 1, x=900, y=300, big="C. GRANDE: 0", sub="NENHUM DIA DE CALOR FORA DO COMUM · 1983", cor=AZ, size=80, subsize=24)
b = "b32"; s0 = Bs(b)
cena(s0, "disp", titulo="OS 4 VERÕES DE EL NIÑO FORTE · CHUVA × DIAS DE CALOR",
     pontos=[{"ano": "1983", "cor": AZ, "t": s0 + 1.0}, {"ano": "1998", "cor": "#C9A57A", "t": s0 + 1.6}, {"ano": "2016", "cor": "#C9A57A", "t": s0 + 2.0}, {"ano": "2024", "cor": BRASA, "t": s0 + 2.4}],
     notas=[{"x": 1480, "y": 560, "t": W(b, "chuva", 1), "text": "COM CHUVA: POUCO CALOR", "cor": AZ, "size": 38, "maxw": 300}, {"x": 330, "y": 230, "t": W(b, "seco|O"), "text": "SECO: MUITO CALOR", "cor": BRASA, "size": 38, "maxw": 360}])
h("ficha", Bs(b) + 1.2, Be(b) + 0.5, x=1480, y=240, big="1983: BH +58% · SP +29%", sub="CHUVA SOBRE O NORMAL", cor=AZ, size=40, subsize=22, claro=True, maxw=700)
b = "b33"; s0 = Bs(b)
cena(s0, "grade", pronto=True, titulo="44 VERÕES · 1982–2025 · 7 CAPITAIS · ERA5 / COPERNICUS", dest=[{"t": s0 + 0.2, "anos": ["2014"], "cor": "#7C899E"}, {"t": s0 + 0.2, "anos": ["1983"], "cor": AZ}, {"t": s0 + 0.2, "anos": ["2024"], "cor": BRASA}], rotulos=["2014"])
h("ficha", W(b, "2014"), Be(b) + 1, x=900, y=300, big="SP 2014: 36 DIAS", sub="CAPITAL PAULISTA · MÉDIA DAS 7: 18,4 · SEM EL NIÑO", cor="#7C899E", corTexto="#1F2A44", claro=True, size=84, subsize=24, maxw=900)

# ============================================================ b34–b36: o verão que começa
b = "b34"; s0 = Bs(b)
cena(s0, "cartoes", titulo="O VERÃO QUE COMEÇA · PREVISÃO OFICIAL", itens=[
    {"k": "caixa", "x": 560, "y": 560, "w": 820, "h": 520, "text": "PAINEL EL NIÑO Nº 6", "size": 62, "sub": "INMET · INPE · ANA · CEMADEN · SGB · SEDEC · CENSIPAM\nPREVISÃO DEZ–FEV", "subsize": 25, "cor": NAVY, "t": s0 + 0.3}])
h("aba", s0 + 0.2, s0 + 3.0, text="6 · O VERÃO QUE COMEÇA")
h("medidor", 1400 + 0, 560, t0=W(b, "79"), t1=Be(b) + 1.2, val=79, label="79%", sub="EL NIÑO MUITO FORTE ATÉ FEV") if False else None
hud.append({"k": "medidor", "t0": round(W(b, "79"), 3), "t1": round(Be(b) + 1.2, 3), "x": 1440, "y": 560, "val": 79, "label": "79%", "sub": "EL NIÑO MUITO FORTE ATÉ FEV"})
b = "b35"; s0 = Bs(b); ttp = W(b, "temperatura")
cena(s0, "mapa", K=K((0, -49.5, -20.0, 0.52), (Be(b) - s0, -49.5, -19.0, 0.55)), imerg=[{"k": "2026", "t0": Be(b) - 5.0, "op": 0.7, "fi": 1.2}],
     ufs=[{"codes": ["41", "42", "43", "35", "31", "33", "32"], "t0": s0 + 0.3, "t1": ttp - 0.1, "cor": "#4FA3FF", "w": 5, "fill": "#4FA3FF", "fo": 0.3, "tr": True},
          {"codes": [c for c in ("11", "12", "13", "14", "15", "16", "17", "21", "22", "23", "24", "25", "26", "27", "28", "29", "50", "51", "52", "53", "35", "31", "33", "32") if True], "t0": ttp, "cor": "#FF8A1E", "w": 4, "fill": "#FF8A1E", "fo": 0.22}], brasil=True)
h("selo", s0 + 0.4, Be(b) + 1, text="PREVISÃO DEZ–FEV · CPTEC/INMET")
h("legenda", s0 + 0.5, ttp - 0.1, y=150, itens=[{"cor": "#4FA3FF", "text": "CHUVA NORMAL A ACIMA (SUL/SUDESTE)"}])
h("legenda", ttp, Be(b) + 1, y=150, itens=[{"cor": "#FF8A1E", "text": "TEMPERATURA ACIMA DA MÉDIA (MAIOR PARTE DO PAÍS)"}])
b = "b36"; s0 = Bs(b); tal = W(b, "Alice|pesquisadora")
cena(s0, "cartoes", titulo="A OUTRA PISTA", itens=[
    {"k": "caixa", "x": 960, "y": 330, "w": 1300, "h": 230, "text": "ALICE GRIMM · UFPR", "size": 78, "sub": "J. CLIMATE · 2003 · EL NIÑO E A CHUVA DO CENTRO-LESTE DO BRASIL", "subsize": 25, "cor": NAVY, "t": tal - 0.2},
    {"k": "caixa", "x": 470, "y": 700, "w": 560, "h": 240, "text": "PRIMAVERA\nCHUVOSA", "size": 66, "cor": AZ, "t": W(b, "Primavera", 1)},
    {"k": "seta", "x0": 770, "y0": 700, "x1": 1150, "y1": 700, "cor": NAVY, "t": W(b, "virar")},
    {"k": "caixa", "x": 1450, "y": 700, "w": 560, "h": 240, "text": "JANEIRO\nMAIS SECO", "size": 66, "cor": "#FF8A1E", "t": W(b, "virar") + 0.3},
    {"k": "caixa", "x": 960, "y": 960, "w": 760, "h": 70, "text": "TENDÊNCIA, NÃO REGRA", "size": 40, "cor": "#7C899E", "t": W(b, "tendencia")}])

# ============================================================ b37–b40: a resposta
b = "b37"; s0 = Bs(b); tpq = W(b, "Porque"); t23 = W(b, "2023")
cena(s0, "mapa", K=K(ov(0), (tpq - s0, -49.5, -17.5, 0.6), (t23 - s0 - 0.2, -49.5, -19.0, 0.62)), cpc=[{"k": "son2026", "t0": s0 + 0.2, "op": 0.8}], linha=[{"k": "son2026", "t0": s0 + 0.2, "draw": 1.0}], imerg=[{"k": "2026", "t0": tpq + 0.4, "op": 0.75}], pinos=[SPN(s0 + 0.5), pino("BSB", tpq + 2.5, "BRASÍLIA", BRASA), pino("GYN", tpq + 2.8, "GOIÂNIA", BRASA)], t1=t23 - 0.2)
cena(t23 - 0.2, "mapa", K=K((0, -49.5, -24.3, 0.62), (Be(b) - t23 + 0.2, -49.5, -24.3, 0.62)), imerg=[{"k": "2023", "t0": t23 - 0.2, "op": 0.85}], cpc=[{"k": "son2023", "t0": t23 - 0.2, "op": 0.55}], pinos=[pino("POA", t23, "P. ALEGRE", "#FFFFFF"), pino("SP", t23 + 0.6, "SP", BRASA, val="+3,3")])
h("aba", s0 + 0.2, s0 + 2.6, text="A RESPOSTA")
h("pergunta", s0 + 0.3, tpq - 0.1, text="POR QUE O CALOR DO SUPER EL NIÑO\nPAROU ANTES DE SÃO PAULO?", size=64, y=800)
h("ficha", tpq + 0.6, t23 - 0.3, x=1600, y=300, big="FAIXA SOBRE SP", sub="2026 · DEBAIXO: CHUVA RECORDE · AO NORTE: SOL", cor=CI, size=84, subsize=24, maxw=1000)
h("ficha", t23, Be(b) + 1.0, x=1470, y=300, big="2023: FAIXA NO RS", sub="E SÃO PAULO: +3,3 °C", cor=BRASA, size=66, subsize=26)
b = "b38"; s0 = Bs(b); tcb, tgy = Bs(b) + 3.8, W(b, "Goiania")
cena(s0, "cartoes", titulo="PARA QUAL VERÃO OS NÚMEROS APONTAM?", itens=[
    {"k": "caixa", "x": 500, "y": 330, "w": 640, "h": 300, "text": "VERÃO 1983", "size": 84, "sub": "CHUVOSO · 3,6 DIAS DE CALOR", "cor": AZ, "t": s0},
    {"k": "caixa", "x": 1420, "y": 330, "w": 640, "h": 300, "text": "VERÃO 2024", "size": 84, "sub": "SECO · 31,6 DIAS DE CALOR", "cor": "#FF8A1E", "t": s0},
    {"k": "caixa", "x": 960, "y": 880, "w": 560, "h": 120, "text": "CUIABÁ", "size": 64, "cor": BRASA, "to": [1420, 600], "tm": tcb + 0.5, "t": tcb - 0.3},
    {"k": "caixa", "x": 960, "y": 1000, "w": 560, "h": 100, "text": "GOIÂNIA", "size": 56, "cor": BRASA, "to": [1420, 740], "tm": tgy + 0.5, "t": tgy - 0.3}])
h("ficha", tcb, tgy - 0.2, x=960, y=950, big="3× OS DIAS DE CALOR", sub="CUIABÁ NOS VERÕES DE EL NIÑO FORTE → LADO DE 2024", cor=BRASA, size=64, subsize=22, claro=True, maxw=1100) if False else None
b = "b39"; s0 = Bs(b); tfi, tdes = W(b, "ficar|continuar|Se", 0), W(b, "desfizer")
cena(s0, "cartoes", titulo="PARA SÃO PAULO, DEPENDE DA FAIXA", itens=[
    {"k": "caixa", "x": 420, "y": 400, "w": 560, "h": 330, "text": "VERÃO 1983", "size": 76, "sub": "MENOS CALOR QUE A MÉDIA", "cor": AZ, "t": s0},
    {"k": "caixa", "x": 1500, "y": 400, "w": 560, "h": 330, "text": "VERÃO 2024", "size": 76, "sub": "CALOR DE RECORDE", "cor": "#FF8A1E", "t": s0},
    {"k": "caixa", "x": 960, "y": 400, "w": 340, "h": 130, "text": "SÃO PAULO", "size": 54, "cor": NAVY, "t": s0 + 0.5},
    {"k": "caixa", "x": 560, "y": 760, "w": 800, "h": 200, "text": "SE A FAIXA FICA → 1983", "size": 50, "sub": "PREVISÃO OFICIAL DE CHUVA", "cor": AZ, "t": tfi},
    {"k": "caixa", "x": 1380, "y": 760, "w": 800, "h": 200, "text": "SE ELA SE DESFAZ EM JANEIRO → 2024", "size": 44, "sub": "PESQUISA DA UFPR", "cor": "#FF8A1E", "t": tdes - 0.2},
    {"k": "caixa", "x": 960, "y": 960, "w": 760, "h": 70, "text": "TENDÊNCIA, NÃO CERTEZA", "size": 40, "cor": "#7C899E", "t": W(b, "tendencia")}])
b = "b40"; s0 = Bs(b); tqu, tdb, tma = W(b, "quente"), W(b, "Debaixo"), W(b, "manda")
cena(s0, "mapa", K=K((0, -49.5, -18.0, 0.6), (Be(b) - s0 + 0.5, -49.5, -18.5, 0.62)), cpc=[{"k": "son2026", "t0": s0, "op": 0.7}], imerg=[{"k": "2026", "t0": s0, "op": 0.7}], linha=[{"k": "son2026", "t0": s0, "draw": 0.1}],
     pinos=[pino("CGB", tqu, "CUIABÁ", BRASA), pino("GYN", tqu + 0.8, "GOIÂNIA", BRASA), SPN(tdb), pino("BH", tma, "BH", "#FFFFFF")])
h("ficha", tqu - 0.1, tdb - 0.2, x=1600, y=300, big="LADO QUENTE", sub="ÁGUA POR PERTO · HORAS MAIS FRESCAS · AVISOS DO INMET", cor=BRASA, size=80, subsize=24, maxw=1000)
h("ficha", tdb, Be(b) + 1.2, x=1600, y=300, big="DEBAIXO DA FAIXA", sub="CEP POR SMS PARA 40199 · ALERTAS DA DEFESA CIVIL", cor=AZ, size=76, subsize=24, maxw=1000)
cena(TF, "final")

# ---- fecho: t1 de cada cena (a cena pode trazer t1 próprio) e limites do HUD
cenas.sort(key=lambda c: c["t0"])
for i, c in enumerate(cenas):
    nxt = cenas[i + 1]["t0"] if i + 1 < len(cenas) else DUR
    c["t1"] = round(nxt, 3)
    if c["kind"] in ("foto", "goes"): c["t1"] = round(nxt, 3)
def fimbloco(t):
    for b_ in BLK.values():
        if b_["s"] - 0.05 <= t <= b_["e"] + 0.9: return b_["e"]
    return DUR
for hh in hud:
    lim = min(DUR, fimbloco(hh["t0"]) + (0.6 if hh["k"] in ("rotulo", "selo", "legenda") else 0.3)); hh["t1"] = min(hh["t1"], lim)
hud[:] = [x for x in hud if x["t1"] > x["t0"]]
json.dump({"fps": 30, "duracao": DUR, "fim_fala": Be("b40"), "cenas": cenas, "hud": hud}, open(A / "cues10.json", "w"), ensure_ascii=False)
mx = max(c["t1"] - c["t0"] for c in cenas); print(len(cenas), "cenas;", len(hud), "itens de HUD; cena mais longa", round(mx, 1), "s; duração", DUR)
