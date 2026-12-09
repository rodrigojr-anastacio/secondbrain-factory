"""Em Relevo 011: lista de cenas + HUD amarrados à voz -> shared/cues11.json (lido pelo Remotion e por mix11.py).
Uso: python3 shared/cenas11.py (depois de monta_audio_v2.py: usa tempos.json e whisper.json). Tempos por bloco (s0 + deslocamento medido no Whisper)."""
import json, re, unicodedata, sys
from pathlib import Path
A = Path(__file__).parent
tp = json.load(open(A / "tempos.json")); wh = json.load(open(A / "whisper.json"))
BLK = {b["id"]: b for b in tp["blocos"]}
def nn(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn"); return re.sub(r"[^a-z0-9]", "", s)
def Bs(b): return BLK[b]["s"]
def Be(b): return BLK[b]["e"]
def O(b, x): return round(BLK[b]["s"] + x, 3)
def W(b, pal, k=0, off=0.0):
    s, e = BLK[b]["s"] - 0.05, BLK[b]["e"] + 0.05; n = 0
    for w in wh:
        if s <= w["s"] <= e and any(nn(w["w"]).startswith(nn(p)) and nn(p) for p in pal.split("|")):
            if n == k: return round(w["s"] + off, 3)
            n += 1
    print(f"AVISO: palavra '{pal}' ({k}) não achada em {b}", file=sys.stderr); return round(BLK[b]["s"] + 1.0 + off, 3)
TF = Be("b36") + 1.2; DUR = round(TF + 9.0, 3)
cenas = []; hud = []
def cena(t0, kind, **kw): cenas.append({"t0": round(t0, 3), "kind": kind, **kw})
def h(k, t0, t1, **kw): hud.append({"k": k, "t0": round(t0, 3), "t1": round(t1, 3), **kw})
def K(*pts): return [{"t": t, "lon": lo, "lat": la, "z": z} for t, lo, la, z in pts]
INF = 1e9
CORAL, AM, BRASA, AZ, NAVY, CI, BP, LAR = "#E8505B", "#FFD23F", "#E4220F", "#2F7FD8", "#1F2A44", "#3FD8FF", "#FBF8F1", "#FF8A1E"
MARROM, AGUA, CINZA = "#8A5A2B", "#1FA39A", "#7C899E"
RS = (-53.4, -29.6); SUL = (-52.5, -27.6); AM_ = (-63.5, -4.5)

# marcas das réguas (t = quando sobem). Esquerda = ONI (tradicional); direita = RONI (oficial)
def L(lab, val, t, **k): return {"side": "L", "lab": lab, "val": val, "t": t, **k}
def R(lab, val, t, **k): return {"side": "R", "lab": lab, "val": val, "t": t, **k}

# ============================================================ HOOK
b = "b01"; s0 = Bs(b); tb = O(b, 5.2)
cena(0, "foto", src="m11/s2.jpg", z=[1.0, 2.3], ori="28% 76%", pan=[-30, 0], t1=tb)
cena(tb - 0.05, "foto", src="m11/s2.jpg", z=[2.9, 3.5], ori="30% 74%", pan=[-40, 10], t1=Be(b) + 1.3)
h("rotulo", s0 + 0.3, Be(b) + 1.2, text="PORTO ALEGRE · 20 NOV 2023 · SATÉLITE EUROPEU SENTINEL-2")
b = "b02"; s0 = Bs(b); t23 = O(b, 12.0)
cena(s0, "mapa", K=K((0, *RS, 1.0), (Be(b) - s0, RS[0] - 0.5, RS[1] + 0.4, 1.18)), imerg=[{"k": "RS-2026", "t0": s0 + 0.6, "op": 0.92, "fi": 1.6, "wipe": 2.0, "t1": t23 - 0.2}, {"k": "RS-2023", "t0": t23, "op": 0.92, "fi": 0.8, "t1": INF}],
     ufs=[{"uf": "RS", "t0": s0, "cor": "#fff", "w": 4}], fx=0.4)
h("rotulo", s0 + 0.3, t23 - 0.2, text="RIO GRANDE DO SUL · CHUVA OUT–NOV 2026 × MÉDIA · NASA")
h("rotulo", t23, Be(b) + 1.0, text="RIO GRANDE DO SUL · CHUVA OUT–NOV 2023 × MÉDIA · NASA")
h("texto", W(b, "Pacifico", 0, 0), O(b, 7.2), x=1560, y=170, text="ONI +2,73 · RÉGUA TRADICIONAL", size=32, cor=AM)
h("ficha", O(b, 8.0), t23 - 0.2, x=1560, y=330, big="2026: 81%", sub="DA CHUVA NORMAL · OUT–NOV", cor=MARROM, size=96, subsize=24)
h("ficha", t23 + 0.6, Be(b) + 1.0, x=1560, y=330, big="2023: 194%", sub="DA CHUVA NORMAL · OUT–NOV", cor=AGUA, size=96, subsize=24)
b = "b03"; s0 = Bs(b)
cena(s0, "reguas", titulo="DUAS RÉGUAS, UMA PERGUNTA", esq=True, dir=True, dirT=s0 + 3.0, marks=[L("", 2.73, s0 + 1.0, big=True, cor=LAR), R("", 2.40, s0 + 4.0, cor=CINZA), R("", 2.15, s0 + 4.6, big=True, cor=LAR)])
h("selo", s0 + 0.4, Be(b) + 0.5, text="NOAA · ONI × RONI")
h("texto", W(b, "voce", 0, 0.1), Be(b) + 0.6, x=560, y=1015, text="O MAIOR DA HISTÓRIA?", size=40, cor=AM, maxw=700)
h("texto", W(b, "maior", 1, 0.0), Be(b) + 0.6, x=1360, y=1015, text="A MAIOR CHUVA NO SUL?", size=40, cor=CI, maxw=700)
b = "b04"; s0 = Bs(b); tmp = O(b, 5.3)
cena(s0, "pac", img="pac_como", x=[0.32, 0.5], z=[1.0, 1.1], t1=tmp)
cena(tmp, "mapa", K=K((0, *SUL, 0.62), (Be(b) - tmp + 1.2, *RS, 0.95)), imerg=[{"k": "RS-2026", "t0": O(b, 6.6), "t1": O(b, 8.6), "op": 0.92, "fi": 0.4, "fo": 0.5}], ufs=[{"uf": "RS", "t0": tmp, "cor": "#fff"}], fx=0.4)
h("pergunta", O(b, 0.2), W(b, "Depende") + 0.2, text="É OU NÃO É O MAIOR?", y=120)
h("texto", W(b, "duas", 0, 0.0), W(b, "duas", 0, 2.0), x=960, y=900, text="DUAS RÉGUAS · MESMO EL NIÑO", size=40, cor=AM)

# ============================================================ 1 · O TERMÔMETRO ANTIGO
b = "b05"; s0 = Bs(b); tc = O(b, 4.0)
cena(s0, "foto", src="fotos/boia2.jpg", z=[1.0, 1.12], ori="50% 60%", pan=[-20, 0], t1=O(b, 3.0))
cena(O(b, 3.0), "pac", img="pac_como", x=[0.45, 0.5], z=[1.0, 1.1], caixa={"t": tc}, t1=Be(b) + 1.0)
h("aba", s0 + 0.2, s0 + 4.0, text="1 · O TERMÔMETRO ANTIGO")
h("rotulo", s0 + 0.4, O(b, 3.0), text="BOIA DA NOAA NO PACÍFICO (NOAA PHOTO LIBRARY)")
h("rotulo", O(b, 3.2), Be(b) + 1.0, text="CAIXA NIÑO 3.4 · PACÍFICO EQUATORIAL · NOAA OISST")
h("termometro", W(b, "tres|3", 0, -2.0), Be(b) + 1.0, x=1430, y=860, de=0.0, para=3.80, label="NIÑO 3.4 · 01 DEZ 2026", size=110)
h("legenda", W(b, "mais", 0, 0.0), Be(b) + 1.0, y=150, itens=[{"cor": "#FFFFFF00", "text": "PICO DIÁRIO · NIÑO 3.4"}, {"cor": LAR, "text": "1982: +2,76"}, {"cor": AZ, "text": "1997: +2,58"}, {"cor": "#9ADBD2", "text": "2015: +3,29"}])
b = "b06"; s0 = Bs(b)
cena(s0, "reguas", titulo="MÉDIA DE 3 MESES DO TERMÔMETRO DO PACÍFICO · SET–NOV 2026", esq=True, marks=[L("2026 · 2,73", 2.73, O(b, 12.3), big=True, cor=LAR, dur=1.8)])
h("selo", O(b, 14.7), Be(b) + 1.0, text="O MAIOR DESDE 1950 · SET–NOV 2026")
h("rotulo", O(b, 7.2), O(b, 13.0), text="ONI: A RÉGUA TRADICIONAL DA NOAA")
b = "b07"; s0 = Bs(b)
cena(s0, "reguas", titulo="O MESMO TRIMESTRE EM EL NIÑOS ANTERIORES", esq=True, marks=[L("2026 · 2,73", 2.73, 0, big=True, cor=LAR, dur=0.01), L("2015 · 2,59", 2.59, O(b, 1.5), cor=NAVY), L("1997 · 2,37", 2.37, O(b, 5.7), cor=NAVY), L("1982 · 2,14", 2.14, O(b, 9.9), cor=NAVY)])
h("selo", O(b, 14.5), Be(b) + 1.0, text="PELA RÉGUA TRADICIONAL: O MAIOR DESDE 1950")
b = "b08"; s0 = Bs(b)
cena(s0, "mapa", K=K((0, -46, -22.0, 0.45), (7, *SUL, 0.78), (Be(b) - s0, *RS, 0.95)), imerg=[], ufs=[{"uf": "RS", "t0": O(b, 4), "cor": "#fff"}, {"uf": "SC", "t0": O(b, 4), "cor": "#fff"}, {"uf": "PR", "t0": O(b, 4), "cor": "#fff"}], fx=0.4)
h("texto", O(b, 2.5), O(b, 9.0), x=1520, y=240, text="PRIMAVERA CHUVOSA NO SUL\nOUT · NOV", size=40, cor=AM, maxw=640)
h("pergunta", W(b, "Foi", 0, -0.3), Be(b) + 1.0, text="FOI?", y=150, size=150)

# ============================================================ 2 · TRÊS PRIMAVERAS NO SUL
b = "b09"; s0 = Bs(b)
cena(s0, "mapa", K=K((0, RS[0] + 0.5, RS[1] - 1.5, 1.1), (9, RS[0] - 0.2, RS[1] + 0.3, 1.05), (Be(b) - s0, RS[0] - 0.4, RS[1] + 2.0, 1.1)), imerg=[{"k": "RS-2026", "t0": s0 + 0.3, "op": 0.95, "fi": 1.4, "wipe": 3.0}], ufs=[{"uf": "RS", "t0": s0, "cor": "#fff", "w": 4.5}], fx=0.4)
h("aba", s0 + 0.2, s0 + 4.0, text="2 · TRÊS PRIMAVERAS NO SUL")
h("selo", s0 + 0.6, Be(b) + 1.0, text="CHUVA OUT–NOV 2026 × MÉDIA 2001–2020 · NASA · CÁLCULO NOSSO")
h("legenda", W(b, "Marrom", 0, -0.2), Be(b) + 1.0, y=150, itens=[{"cor": MARROM, "text": "ABAIXO DA MÉDIA"}, {"cor": AGUA, "text": "ACIMA DA MÉDIA"}])
b = "b10"; s0 = Bs(b)
cena(s0, "barras", titulo="CHUVA OUT–NOV · % DO NORMAL", rows=[{"lab": "RIO GRANDE DO SUL", "y": 440, "t": s0, "items": [{"ano": "2026", "val": 81, "cor": MARROM, "t": O(b, 2.8)}, {"ano": "2023", "val": 194, "cor": AGUA, "t": O(b, 9.2)}, {"ano": "2015", "val": 156, "cor": "#5CA7C9", "t": O(b, 14.6)}]}])
h("selo", s0 + 0.5, Be(b) + 1.0, text="NASA GPM IMERG · CÁLCULO NOSSO")
b = "b11"; s0 = Bs(b); rs_rows = {"lab": "RIO GRANDE DO SUL", "y": 250, "t": 0, "items": [{"ano": "2026", "val": 81, "cor": MARROM, "t": 0}, {"ano": "2023", "val": 194, "cor": AGUA, "t": 0}, {"ano": "2015", "val": 156, "cor": "#5CA7C9", "t": 0}]}
cena(s0, "barras", titulo="CHUVA OUT–NOV · % DO NORMAL", rows=[rs_rows, {"lab": "SANTA CATARINA", "y": 560, "t": s0 + 0.2, "items": [{"ano": "2026", "val": 126, "cor": MARROM, "t": O(b, 5.8)}, {"ano": "2023", "val": 223, "cor": AGUA, "t": O(b, 8.2)}, {"ano": "2015", "val": 148, "cor": "#5CA7C9", "t": O(b, 11.5)}]}])
h("selo", s0 + 0.5, Be(b) + 1.0, text="NASA GPM IMERG · CÁLCULO NOSSO")
b = "b12"; s0 = Bs(b); tm = O(b, 11.2)
sc_rows = [dict(rs_rows, y=230), {"lab": "SANTA CATARINA", "y": 480, "t": 0, "items": [{"ano": "2026", "val": 126, "cor": MARROM, "t": 0}, {"ano": "2023", "val": 223, "cor": AGUA, "t": 0}, {"ano": "2015", "val": 148, "cor": "#5CA7C9", "t": 0}]},
           {"lab": "PARANÁ", "y": 730, "t": s0 + 0.5, "items": [{"ano": "2026", "val": 172, "cor": AGUA, "t": O(b, 5.2)}, {"ano": "2023", "val": 158, "cor": "#5CA7C9", "t": O(b, 8.2)}, {"ano": "2015", "val": 154, "cor": "#5CA7C9", "t": O(b, 9.6)}]}]
cena(s0, "barras", titulo="CHUVA OUT–NOV · % DO NORMAL", rows=sc_rows, t1=tm)
cena(tm - 0.1, "mapa", K=K((0, -52.0, -26.5, 0.7), (Be(b) - tm + 0.1, -51.8, -26.0, 0.85)), imerg=[{"k": "SUL-2026", "t0": tm, "op": 0.92, "fi": 1.0}],
     ufs=[{"uf": "RS", "t0": tm, "cor": "#fff"}, {"uf": "SC", "t0": tm, "cor": "#fff"}, {"uf": "PR", "t0": tm, "cor": "#fff"}],
     pinos=[{"lon": -51.4, "lat": -25.4, "text": "2026", "val": "CENTRO DA CHUVA", "cor": AGUA, "t0": O(b, 13.0), "t1": INF, "sz": 0.9}, {"lon": -52.9, "lat": -27.3, "text": "2023", "val": "ALTO URUGUAI", "cor": "#9ADBD2", "t0": O(b, 16.0), "t1": INF, "sz": 0.9}], fx=0.4)
h("selo", tm, Be(b) + 1.0, text="CHUVA OUT–NOV 2026 × MÉDIA · NASA")
b = "b13"; s0 = Bs(b)
cena(s0, "mapa", K=K((0, -50.5, -25.8, 0.62), (Be(b) - s0, -52.5, -27.0, 0.72)), imerg=[{"k": "SUL-2026", "t0": s0, "op": 0.8, "fi": 0.01}], ufs=[{"uf": "RS", "t0": s0, "cor": "#fff"}, {"uf": "SC", "t0": s0, "cor": "#fff"}, {"uf": "PR", "t0": s0, "cor": "#fff"}], fx=0.36)
h("cardvid", s0 + 0.6, O(b, 9.5), src="fotos/card008.jpg", text="O PACÍFICO QUE PASSOU 1997 E 2015 · NO CANAL")
h("cardvid", O(b, 10.0), Be(b) + 0.8, src="fotos/card010.jpg", text="O CALOR QUE PAROU ANTES DE SÃO PAULO · NO CANAL")
b = "b14"; s0 = Bs(b)
cena(s0, "mapa", K=K((0, -60.0, -6.0, 0.5), (Be(b) - s0, *AM_, 0.72)), imerg=[{"k": "AM-2026", "t0": s0 + 1.5, "op": 0.92, "fi": 1.4, "wipe": 2.5}], ufs=[{"uf": "AM", "t0": s0, "cor": "#fff", "w": 4}], fx=0.4)
h("rotulo", s0 + 0.4, Be(b) + 1.0, text="AMAZONAS · CHUVA OUT–NOV 2026 × MÉDIA · NASA")
h("ficha", O(b, 5.0), O(b, 8.6), x=1560, y=330, big="2026: 65%", sub="DA CHUVA NORMAL · OUT–NOV", cor=MARROM, size=100, subsize=24)
h("ficha", O(b, 8.7), Be(b) + 1.0, x=1560, y=330, big="2015: 66%", sub="QUASE IGUAL", cor=MARROM, size=100, subsize=24)
b = "b15"; s0 = Bs(b)
cena(s0, "mapa", K=K((0, -53.0, -27.0, 0.68), (Be(b) - s0, -52.0, -27.0, 0.74)), imerg=[{"k": "SUL-2026", "t0": s0, "op": 0.92, "fi": 0.8}], ufs=[{"uf": "RS", "t0": s0, "cor": "#fff"}, {"uf": "SC", "t0": s0, "cor": "#fff"}, {"uf": "PR", "t0": s0, "cor": "#fff"}], fx=0.4)
h("texto", O(b, 3.0), O(b, 9.0), x=1540, y=250, text="PARANÁ: MAIS CHUVOSA DAS TRÊS", size=36, cor=CI, maxw=660)
h("texto", O(b, 6.0), O(b, 9.5), x=1540, y=380, text="RS: ABAIXO DO NORMAL", size=36, cor=AM, maxw=660)
h("texto", W(b, "oficialmente", 0, -0.2), Be(b) + 1.0, x=960, y=900, text="PELA RÉGUA OFICIAL, NEM É O MAIOR", size=44, cor=BP)

# ============================================================ 3 · A RÉGUA DA NOAA
b = "b16"; s0 = Bs(b); tdoc = O(b, 9.6)
cena(s0, "doc", titulo="NWS · PUBLIC INFORMATION STATEMENT 26-05 · 13 JAN 2026", src="fotos/pns1.jpg", ratio=1.2941, z=[1.0, 1.9], ori="50% 33%", dy=0, hl=[{"x": 0.10, "y": 0.318, "w": 0.80, "h": 0.045, "t": O(b, 1.0)}], t1=tdoc)
cena(tdoc, "reguas", titulo="DUAS RÉGUAS", esq=True, dir=True, dirT=tdoc + 0.2, marks=[L("2026 · 2,73", 2.73, 0, big=True, cor=LAR, dur=0.01)])
h("aba", s0 + 0.2, s0 + 4.0, text="3 · A RÉGUA DA NOAA")
h("carimbo", O(b, 0.8), O(b, 7.0), x=1500, y=300, text="1º FEV 2026", size=84, cor=CORAL, rot=-5)
h("ficha", tdoc + 0.6, Be(b) + 1.0, x=1260, y=1000, big="RONI = CAIXA DO PACÍFICO − FAIXA TROPICAL", size=44, cor=CORAL, claro=True, maxw=1500)
b = "b17"; s0 = Bs(b)
cena(s0, "reguas", titulo="O MESMO EL NIÑO, SET–NOV 2026", esq=True, dir=True, dirT=0, marks=[L("2026 · 2,73", 2.73, 0, big=True, cor=LAR, dur=0.01), R("2026 · 2,15", 2.15, O(b, 3.6), big=True, cor=LAR, dur=1.4)], seta={"t": O(b, 3.6), "v0": 2.73, "v1": 2.15})
h("ficha", O(b, 4.0), Be(b) + 1.0, x=960, y=930, big="2,73 → 2,15", size=100, cor=CORAL, claro=True)
b = "b18"; s0 = Bs(b)
cena(s0, "reguas", titulo="AS DUAS RÉGUAS · SET–NOV 2026", esq=True, dir=True, dirT=0, hist=INF,
     marks=[L("2026 · 2,73", 2.73, 0, big=True, cor=LAR, dur=0.01), L("2015 · 2,59", 2.59, 0, cor=NAVY, dur=0.01), L("1997 · 2,37", 2.37, 0, cor=NAVY, dur=0.01), L("1982 · 2,14", 2.14, 0, cor=NAVY, dur=0.01),
            R("1983 · 2,40", 2.40, O(b, 6.0), cor=NAVY), R("1997 · 2,28", 2.28, O(b, 10.4), cor=NAVY), R("2015 · 2,25", 2.25, O(b, 14.0), cor=NAVY), R("2026 · 2,15", 2.15, O(b, 18.0), big=True, cor=LAR)])
h("selo", O(b, 18.5), Be(b) + 1.0, text="2026: 4º LUGAR DESDE 1950 · POR ENQUANTO")
h("ficha", W(b, "Australia", 0, 0.0), O(b, 29.5), x=1560, y=900, big="AUSTRÁLIA (BoM)", sub="24 NOV: ABAIXO DE 1982–83 TAMBÉM", size=56, subsize=24, cor=AZ, claro=True)
b = "b19"; s0 = Bs(b)
cena(s0, "pac", img="pac_como", x=[0.33, 0.62], z=[1.0, 1.06], faixa={"t": O(b, 6.0)}, t1=Be(b) + 1.0)
h("botao", W(b, "inscreve", 0, -0.4), W(b, "inscreve", 0, 2.4), text="")
h("rotulo", O(b, 6.2), Be(b) + 1.0, text="FAIXA TROPICAL INTEIRA · 20°S–20°N · EM VOLTA DO PLANETA")

# ============================================================ 4 · O PISO DOS TRÓPICOS
b = "b20"; s0 = Bs(b); tdesc = W(b, "descontando", 0, 0.0)
cena(s0, "pac2", tdesc=tdesc, rotulos=[{"y": 40, "t": O(b, 3.0), "text": "COMO É"}, {"y": 580, "t": tdesc, "text": "MENOS O PISO DOS TRÓPICOS"}])
h("aba", s0 + 0.2, s0 + 4.0, text="4 · O PISO DOS TRÓPICOS")
h("rotulo", O(b, 0.4), Be(b) + 1.0, text="PACÍFICO · 07 DEZ 2026 · NOAA OISST · ANOMALIA ≥ 2 °C EM LARANJA/VERMELHO")
b = "b21"; s0 = Bs(b)
cena(s0, "escada", titulo="PISO DOS TRÓPICOS NO PICO DE CADA EL NIÑO (°C ACIMA DO NORMAL)", degraus=[
    {"lab": "1982", "val": 0.22, "t": O(b, 14.8), "cor": CINZA}, {"lab": "1997", "val": 0.50, "t": O(b, 20.8), "cor": CINZA}, {"lab": "2015", "val": 0.79, "t": O(b, 24.2), "cor": CINZA},
    {"lab": "2023", "val": 0.94, "t": O(b, 28.0), "cor": CINZA}, {"lab": "2026", "val": 1.53, "t": O(b, 31.0), "cor": LAR}],
    notas=[{"x": 120, "y": 200, "t": O(b, 1.0), "text": "PISO = MÉDIA DA FAIXA 20°S–20°N, EM VOLTA DO PLANETA", "size": 30, "maxw": 1100}, {"x": 120, "y": 250, "t": O(b, 9.6), "text": "CÁLCULO NOSSO · NOAA OISST", "size": 26}])
b = "b22"; s0 = Bs(b)
cena(s0, "empilhada", titulo="TERMÔMETRO ANTIGO = EL NIÑO + PISO (°C, NO PICO)", t1a=O(b, 5.0))
h("selo", O(b, 7.0), Be(b) + 1.0, text="O PISO DE 2026 É O MAIS ALTO DOS CINCO PICOS")
b = "b23"; s0 = Bs(b)
cena(s0, "cartoes", escuro=True, titulo="POR QUE A NOAA MUDOU", itens=[
    {"x": 560, "y": 420, "w": 760, "h": 260, "text": "VAN OLDENBORGH ET AL.", "size": 54, "sub": "2021 · ENVIRONMENTAL RESEARCH LETTERS", "subsize": 26, "cor": CI, "fundo": "rgba(251,248,241,.96)", "corTexto": NAVY, "t": O(b, 4.0)},
    {"x": 1360, "y": 420, "w": 760, "h": 260, "text": "L'HEUREUX ET AL.", "size": 54, "sub": "2024 · JOURNAL OF CLIMATE", "subsize": 26, "cor": CI, "fundo": "rgba(251,248,241,.96)", "corTexto": NAVY, "t": O(b, 8.0)},
    {"x": 960, "y": 780, "w": 1500, "h": 200, "text": "A CHUVA TROPICAL SEGUE O CONTRASTE", "size": 62, "sub": "PACÍFICO MAIS QUENTE QUE O RESTO DA FAIXA TROPICAL", "subsize": 28, "cor": LAR, "fundo": "rgba(251,248,241,.96)", "corTexto": NAVY, "t": O(b, 17.0)}])
b = "b24"; s0 = Bs(b)
cena(s0, "reguas", titulo="2023: A MESMA ONDA, DUAS LEITURAS", esq=True, dir=True, dirT=0, faixas=s0 + 0.4,
     marks=[L("2023 · 1,99", 1.99, O(b, 5.0), big=True, cor=AZ, dur=1.4), R("2023 · 1,42", 1.42, O(b, 11.0), big=True, cor=AZ, dur=1.4)])
h("ficha", O(b, 7.8), O(b, 13.0), x=960, y=1000, big="QUASE MUITO FORTE", size=56, cor=AZ, claro=True)
h("ficha", O(b, 12.8), Be(b) + 1.0, x=960, y=1000, big="MODERADO", size=56, cor=AZ, claro=True)

# ============================================================ 5 · SUPER?
b = "b25"; s0 = Bs(b)
cena(s0, "boletim", titulo="O BOLETIM DA NOAA DE 12 DE NOVEMBRO", lupa=O(b, 4.5), trechos=[
    {"t": s0 + 0.3, "partes": ["Synopsis: El Niño continues to strengthen, with a ", {"txt": "strong-to-very strong El Niño", "t": O(b, 8.6)}, " likely through January-March 2027 (remaining greater than a ", {"txt": "79% chance", "t": O(b, 12.0)}, ")."]},
    {"t": O(b, 2.0), "partes": ["Compared to last month, El Niño strengthened as sea surface temperature anomalies exceeded 4.0°C, extending farther westward across the eastern equatorial Pacific Ocean."]}])
h("aba", s0 + 0.2, s0 + 4.0, text="5 · SUPER?")
b = "b26"; s0 = Bs(b)
cena(s0, "reguas", titulo="O QUE SERIA UM EVENTO HISTÓRICO", esq=False, dir=True, dirT=0, hist=s0 + 0.6, faixas=s0 + 0.3, marks=[R("2026 · 2,15", 2.15, s0 + 0.3, big=True, cor=LAR, dur=1.0)])
h("ficha", O(b, 6.0), Be(b) + 1.0, x=720, y=640, big="~60%", sub="DE CHANCE · OUT–DEZ E NOV–JAN · NOAA 12/11", size=110, subsize=22, cor=CORAL, claro=True)
b = "b27"; s0 = Bs(b)
cena(s0, "linhas", titulo="NOSSA CONTA DIÁRIA: ANOMALIA RELATIVA (SEM AJUSTE OFICIAL)", series=[
    {"ano": "1997", "t": O(b, 5.2), "dur": 1.6, "op": 0.95}, {"ano": "2026", "t": O(b, 5.0), "dur": 2.4}, {"ano": "1982", "t": O(b, 9.2), "dur": 1.6}, {"ano": "2015", "t": O(b, 11.4), "dur": 1.6}])
h("selo", O(b, 1.0), Be(b) + 1.0, text="PICOS: 1982 2,57 · 2015 2,50 · 2026 2,33 · 1997 2,13")
h("ficha", O(b, 14.0), Be(b) + 1.0, x=960, y=990, big="2,15 → 2,5 · A DISTÂNCIA NA RÉGUA OFICIAL", size=52, subsize=24, maxw=1500, cor=CORAL, claro=True)

# ============================================================ 6 · O QUE O NÚMERO NÃO DIZ
b = "b28"; s0 = Bs(b)
cena(s0, "mapas", paineis=[
    {"x": 0, "w": 958, "h": 1080, "src": "m11/s2.jpg", "z": [1.0, 1.6], "ori": "28% 76%", "titulo": "2023", "cor": AGUA, "tsize": 70, "ty": 120, "fichas": [{"text": "CHUVA 194% DO NORMAL", "t": O(b, 12.0), "cor": AGUA}, {"text": "ONI 1,99 · RONI 1,42", "t": O(b, 5.0), "cor": AZ}]},
    {"x": 962, "w": 958, "h": 1080, "K": K((0, *RS, 0.95), (Be(b) - s0, RS[0] - 0.3, RS[1] + 0.3, 1.05)), "imerg": [{"k": "RS-2026", "t0": s0 + 0.5, "op": 0.95}], "ufs": [{"uf": "RS", "t0": s0, "cor": "#fff"}], "titulo": "2026", "cor": MARROM, "tsize": 70, "ty": 120,
     "fichas": [{"text": "CHUVA 81% DO NORMAL", "t": O(b, 20.0), "cor": MARROM}, {"text": "ONI 2,73 · RONI 2,15", "t": O(b, 16.0), "cor": LAR}]}])
h("aba", s0 + 0.2, s0 + 4.0, text="6 · O QUE O NÚMERO NÃO DIZ")
b = "b29"; s0 = Bs(b)
cena(s0, "boletim", titulo="O MESMO BOLETIM", trechos=[
    {"t": s0 + 0.2, "partes": ["Even with a very strong El Niño, the chances of experiencing impacts consistent with El Niño are ", {"txt": "higher, though not guaranteed", "t": O(b, 5.0)}, " (see CPC outlooks for probabilities of seasonal anomalies)."]}])
h("ficha", O(b, 6.0), Be(b) + 1.0, x=960, y=800, big="MAIS PROVÁVEIS, MAS NÃO GARANTIDOS", sub="NOAA 12/11", size=60, subsize=26, cor=CORAL, claro=True, maxw=1600)
b = "b30"; s0 = Bs(b)
cena(s0, "mapas", paineis=[
    {"x": 0, "w": 640, "h": 1080, "K": K((0, -52.0, -26.5, 0.62), (Be(b) - s0, -52.0, -27.5, 0.7)), "imerg": [{"k": "SUL-2015", "t0": s0, "op": 0.95, "fi": 0.3}], "ufs": [{"uf": u, "t0": s0, "cor": "#fff"} for u in ("RS", "SC", "PR")], "titulo": "2015", "cor": AZ, "tsize": 60,
     "pinos": [{"lon": -53.5, "lat": -30.0, "text": "SUL DO RS", "cor": CI, "t0": O(b, 8.6), "t1": INF, "sz": 0.7}]},
    {"x": 640, "w": 640, "h": 1080, "K": K((0, -52.0, -26.5, 0.62), (Be(b) - s0, -52.0, -27.5, 0.7)), "imerg": [{"k": "SUL-2023", "t0": s0, "op": 0.95, "fi": 0.3}], "ufs": [{"uf": u, "t0": s0, "cor": "#fff"} for u in ("RS", "SC", "PR")], "titulo": "2023", "cor": AGUA, "tsize": 60,
     "pinos": [{"lon": -52.9, "lat": -27.3, "text": "ALTO URUGUAI", "cor": CI, "t0": O(b, 11.4), "t1": INF, "sz": 0.7}]},
    {"x": 1280, "w": 640, "h": 1080, "K": K((0, -52.0, -26.5, 0.62), (Be(b) - s0, -52.0, -27.5, 0.7)), "imerg": [{"k": "SUL-2026", "t0": s0, "op": 0.95, "fi": 0.3}], "ufs": [{"uf": u, "t0": s0, "cor": "#fff"} for u in ("RS", "SC", "PR")], "titulo": "2026", "cor": MARROM, "tsize": 60,
     "pinos": [{"lon": -51.4, "lat": -25.4, "text": "CENTRO-SUL DO PR", "cor": CI, "t0": O(b, 14.2), "t1": INF, "sz": 0.7}]}])
h("rotulo", s0 + 0.4, Be(b) + 1.0, text="CHUVA OUT–NOV × MÉDIA · MESMA ESCALA · NASA")
b = "b31"; s0 = Bs(b)
cena(s0, "foto", src="fotos/pit2.jpg", z=[1.0, 1.15], ori="50% 50%", pan=[-30, 0], t1=O(b, 6.6))
cena(O(b, 6.5), "mapa", K=K((0, *RS, 0.9), (Be(b) - O(b, 6.5) + 1.2, RS[0] - 0.4, RS[1] + 0.5, 1.0)), imerg=[{"k": "RS-2026", "t0": O(b, 6.6), "op": 0.95, "fi": 0.6}], ufs=[{"uf": "RS", "t0": O(b, 6.5), "cor": "#fff"}], fx=0.4)
h("rotulo", s0 + 0.3, O(b, 6.4), text="PITANGA (PR) · 05 NOV 2026")
h("texto", O(b, 7.0), Be(b) + 1.0, x=1500, y=300, text="O TAMANHO NÃO DIZ ONDE", size=48, cor=AM, maxw=700)
b = "b32"; s0 = Bs(b)
cena(s0, "cartoes", escuro=False, titulo="PAINEL EL NIÑO · BOLETIM Nº 6 · NOV 2026", itens=[
    {"x": 960, "y": 380, "w": 1500, "h": 260, "text": "DEZ–FEV: CHUVA NORMAL A ACIMA DA MÉDIA", "size": 62, "sub": "EM ÁREAS DO SUL E NO SUDESTE", "subsize": 34, "cor": AGUA, "t": O(b, 3.0)},
    {"x": 960, "y": 650, "w": 1500, "h": 200, "text": "ABAIXO DA MÉDIA NO NORTE", "size": 62, "cor": MARROM, "t": O(b, 9.0)},
    {"x": 960, "y": 900, "w": 1500, "h": 150, "text": "PROBABILIDADE PARA A ESTAÇÃO INTEIRA, NÃO PARA UM DIA OU UMA CIDADE", "size": 36, "font": "mono", "cor": NAVY, "t": O(b, 13.0)}])
h("selo", s0 + 0.5, Be(b) + 1.0, text="GOVERNO FEDERAL · INMET · INPE · ANA · CEMADEN")

# ============================================================ A RESPOSTA
b = "b33"; s0 = Bs(b)
cena(s0, "reguas", titulo="É O MAIOR EL NIÑO DA HISTÓRIA?", esq=True, dir=True, dirT=O(b, 9.8), hist=O(b, 17.5),
     marks=[L("2026 · 2,73", 2.73, O(b, 5.8), big=True, cor=LAR, dur=1.6), R("1983 · 2,40", 2.40, O(b, 16.4), cor=NAVY), R("2026 · 2,15", 2.15, O(b, 14.4), big=True, cor=LAR, dur=1.4)])
h("aba", s0 + 0.2, s0 + 4.0, text="A RESPOSTA")
h("ficha", O(b, 5.0), O(b, 9.6), x=960, y=520, big="TRADICIONAL: SIM", sub="2,73 · O MAIOR DESDE 1950", size=64, subsize=26, cor=LAR, claro=True)
h("ficha", O(b, 13.0), O(b, 19.4), x=960, y=520, big="OFICIAL: AINDA NÃO", sub="2,15 × 2,40 DE 1983", size=64, subsize=26, cor=CORAL, claro=True)
h("ficha", O(b, 20.0), Be(b) + 1.0, x=960, y=520, big="~60% DE VIRAR", sub="NA RÉGUA OFICIAL · NOAA, NOV", size=64, subsize=24, cor=AZ, claro=True)
b = "b34"; s0 = Bs(b)
cena(s0, "pac2", tdesc=O(b, 6.0), rotulos=[{"y": 40, "t": s0 + 0.3, "text": "PACÍFICO + PISO"}, {"y": 580, "t": O(b, 6.0), "text": "SÓ O DESTAQUE DO PACÍFICO"}])
b = "b35"; s0 = Bs(b); tm35 = O(b, 7.0)
cena(s0, "pac", img="pac_como", x=[0.4, 0.62], z=[1.0, 1.08], t1=tm35)
cena(tm35, "mapa", K=K((0, -50.0, -22.0, 0.55), (Be(b) - tm35 + 1.2, *SUL, 0.8)), imerg=[{"k": "SUL-2026", "t0": tm35 + 0.8, "op": 0.92, "fi": 1.0}], ufs=[{"uf": u, "t0": tm35, "cor": "#fff"} for u in ("RS", "SC", "PR")], fx=0.4)
h("texto", O(b, 2.0), tm35, x=960, y=900, text="O TAMANHO DO EL NIÑO: PERGUNTA SOBRE O PACÍFICO", size=40, cor=AM)
h("texto", tm35 + 0.4, Be(b) + 1.0, x=1500, y=250, text="A CHUVA: NO MAPA DA CHUVA", size=44, cor=CI, maxw=700)
h("legenda", W(b, "satelite|NASA", 0, 0.0), Be(b) + 1.0, y=380, itens=[{"cor": AGUA, "text": "SATÉLITE DA NASA"}, {"cor": AZ, "text": "ESTAÇÕES DO INMET"}, {"cor": LAR, "text": "PAINEL EL NIÑO"}])
b = "b36"; s0 = Bs(b)
cena(s0, "mapas", paineis=[
    {"x": 0, "w": 958, "h": 1080, "K": K((0, *RS, 0.95), (Be(b) - s0, RS[0] - 0.3, RS[1] + 0.3, 1.05)), "imerg": [{"k": "RS-2023", "t0": s0, "op": 0.95, "fi": 0.4}], "ufs": [{"uf": "RS", "t0": s0, "cor": "#fff"}], "titulo": "RS · 2023", "cor": AGUA, "tsize": 64, "fichas": [{"text": "194% DO NORMAL", "t": s0 + 1.0, "cor": AGUA}]},
    {"x": 962, "w": 958, "h": 1080, "K": K((0, -51.5, -25.5, 1.0), (Be(b) - s0, -51.5, -25.5, 1.1)), "imerg": [{"k": "SUL-2026", "t0": s0, "op": 0.95, "fi": 0.4}], "ufs": [{"uf": "PR", "t0": s0, "cor": "#fff"}], "titulo": "PR · 2026", "cor": AGUA, "tsize": 64, "fichas": [{"text": "172% DO NORMAL", "t": O(b, 5.0), "cor": AGUA}]}])
h("ficha", O(b, 8.6), O(b, 17.0), x=960, y=300, big="SMS 40199", sub="CADASTRE O SEU CEP · ALERTAS DA DEFESA CIVIL", size=84, subsize=30, cor=AM)
cena(TF, "final", t1=DUR)

# --------------------------------------------------------------- fecha tempos: cada cena vai até o início da próxima
cenas.sort(key=lambda c: c["t0"])
for i, c in enumerate(cenas):
    nxt = cenas[i + 1]["t0"] if i + 1 < len(cenas) else DUR
    c["t1"] = round(nxt, 3)
# cenas com t0 > t1 declarado (cortes internos) já respeitam: t1 de uma cena é sempre o t0 da seguinte
json.dump({"fps": 30, "duracao": DUR, "tf": round(TF, 3), "fim_fala": Be("b36"), "cenas": cenas, "hud": hud}, open(A / "cues11.json", "w"), ensure_ascii=False, indent=1)
print("cenas", len(cenas), "hud", len(hud), "duração", DUR)
