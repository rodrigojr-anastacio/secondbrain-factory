"""Em Relevo 009: lista de cenas + HUD amarrados às palavras da voz -> shared/cues9.json (lido pelo Remotion e por mix9.py).
Uso: python3 shared/cenas9.py   (depois de monta_audio_v2.py: usa tempos.json e whisper.json). Dados: dados/series-009.json (INPE)."""
import json, re, unicodedata, sys
from pathlib import Path
A = Path(__file__).parent
tp = json.load(open(A / "tempos.json")); wh = json.load(open(A / "whisper.json"))
BLK = {b["id"]: b for b in tp["blocos"]}; DUR = tp["duracao"]
SER = {k: ({int(a): b for a, b in v.items()} if isinstance(v, dict) else v) for k, v in json.load(open(A.parent / "dados/series-009.json")).items()}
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

cenas = []; hud = []
def cena(t0, kind, **kw): cenas.append({"t0": round(t0, 3), "kind": kind, **kw})
def h(k, t0, t1, **kw): hud.append({"k": k, "t0": round(t0, 3), "t1": round(t1, 3), **kw})
def K(*pts): return [{"t": t, "lon": lo, "lat": la, "z": z} for t, lo, la, z in pts]
def clampc(lon, lat, z):
    x, y = (lon + 76) * 120, (6 - lat) * 120
    if 5280 * z >= 1920: x = min(max(x, 960 / z), 5280 - 960 / z)
    else: x = 5280 / 2
    if 4920 * z >= 1080: y = min(max(y, 540 / z), 4920 - 540 / z)
    else: y = 4920 / 2
    return x, y
def scr(lon, lat, cam):   # posição na tela (px) para câmera final fixa (lon, lat, z)
    cx, cy = clampc(*cam); return round(960 + ((lon + 76) * 120 - cx) * cam[2]), round(540 + ((6 - lat) * 120 - cy) * cam[2])
BV, MAC, SAN, MAN = (-60.67, 2.82), (-51.07, 0.03), (-54.71, -2.44), (-60.02, -3.12)
BRASA, AM, CI, CORAL, NAVY = "#E4220F", "#FFD23F", "#3FD8FF", "#E8505B", "#1F2A44"
LM = {"k": "linha", "lat": -3, "cor": "#FFD23F", "text": "LINHA DE MANAUS (3°S)", "lx": -75.5, "size": 40}
LE = {"lat": 0, "cor": "#FFFFFF", "text": "LINHA DO EQUADOR", "lx": -75.5, "size": 40}
def lin(t0, t1=None, manaus=True, eq=True):
    L = []
    if manaus: L.append({**{k: v for k, v in LM.items() if k != "k"}, "t0": t0, "t1": t1 if t1 else 1e9})
    if eq: L.append({**LE, "t0": t0 + 0.3, "t1": t1 if t1 else 1e9})
    return L
def foco(m, t0, t1, **kw): return {"src": kw.pop("src", "2026"), "m": str(m), "t0": round(t0, 3), "t1": round(t1, 3), **kw}
Z = lambda t0, t1: (round(t0, 3), round(t1, 3))
INF = 1e9

# ============================================================ b01 hook: rio Branco (satélite) -> mapa
b = "b01"; s0 = Bs(b)
cena(0, "foto", src="m9/rio-nov.jpg", z=[1.02, 1.2], pan=[-60, 20], ori="55% 58%", h=1080, w=1920)
h("rotulo", s0 + 0.2, Be(b) + 2, text="RIO BRANCO · BOA VISTA (RR) · SATÉLITE 25 NOV 2026 · SENTINEL-2")
h("ficha", W(b, "12"), W(b, "12") + 5.5, x=1500, y=400, big="12 CM", sub="RÉGUA DO RIO BRANCO · MENOR DA HISTÓRIA ALI", cor=CI, size=150, subsize=24)
h("ficha", W(b, "janeiro") - 0.2, Be(b) + 2.0, x=1500, y=760, big="JAN–MAR", sub="PICO DO FOGO EM RORAIMA", cor=AM, size=100, subsize=26)

# ============================================================ b02: o mapa de novembro, os recordes
b = "b02"; s0 = Bs(b); cam2 = (-57, -1.5, 0.52)
cena(s0, "br", K=K((0, -60.6, 2.9, 1.5), (3.0, -58.5, 0.5, 0.75), (5.8, *cam2)), focos=[foco(11, s0 + 0.6, INF, fall=6.0)], linhas=lin(s0 + 3.5),
     ufs=[{"uf": u, "t0": W(b, "Para") if False else s0 + 5.2, "cor": "#fff"} for u in ("PA", "AP", "RR")])
h("aba", s0 + 0.3, s0 + 3.2, text="AMAZÔNIA · NOV 2026")
h("contador", W(b, "maior"), Be(b) + 1.5, x=1480, y=900, de=0, para=12587, dec=0, un="", label="ACIMA DA LINHA DE MANAUS · MAIOR DESDE 2003", size=96, cor=AM, dur=2.2)
for u, (lo, la) in {"PA": (-52.5, -3.8), "AP": (-52.0, 1.9), "RR": (-61.3, 2.0)}.items():
    x, y = scr(lo, la, cam2); h("carimbo", W(b, {"PA": "Para", "AP": "Amapa", "RR": "Roraima"}[u]) if True else 0, Be(b) + 1.2, x=x, y=y, text="RECORDE", size=66, cor=CORAL, rot=-8)

# ============================================================ b03: sul abaixo da média; "você"; INMET
b = "b03"; s0 = Bs(b)
cena(s0, "br", K=K((0, -57, -1.5, 0.52), (3, -57, -9.5, 0.62), (8.5, -57, -9.5, 0.66), (13, -57, -1.5, 0.55), (Be(b) - s0, -57.5, -1.0, 0.55)),
     focos=[foco(11, s0, INF, linha=-3, fi=0.1)], linhas=lin(s0, None, eq=False),
     ufs=[{"uf": "MT", "t0": s0 + 2.4, "t1": s0 + 9, "cor": "#fff"}, {"uf": "RO", "t0": s0 + 2.4, "t1": s0 + 9, "cor": "#fff"}],
     pinos=[{"lon": SAN[0], "lat": SAN[1], "text": "SANTARÉM", "t0": W(b, "Santarem")}, {"lon": MAC[0], "lat": MAC[1], "text": "MACAPÁ", "t0": W(b, "Macapa")}, {"lon": BV[0], "lat": BV[1], "text": "BOA VISTA", "t0": W(b, "Boa", 0)}],
     imerg=[{"k": "NORTE", "t0": W(b, "prev"), "op": 0.55}])
h("rotulo", s0 + 2.6, s0 + 9, text="MATO GROSSO · RONDÔNIA: MUITO ABAIXO DA MÉDIA")
h("medidor", W(b, "98"), Be(b) + 1.2, x=1560, y=520, val=98, label="98%", sub="EL NIÑO FORTE/MUITO FORTE · INMET")

# ============================================================ b04: pergunta do título
b = "b04"; s0 = Bs(b)
cena(s0, "br", K=K((0, -58, -8, 0.5), (Be(b) - s0, -57.5, 1.0, 0.52)), focos=[foco(11, s0, INF, opc=0.9)], linhas=lin(s0, None, manaus=False),
     setas=[{"lon": -56.5, "lat": 1.0, "ang": 90, "len": 900, "tr": True, "cor": "#fff", "t0": W(b, "2027"), "t1": W(b, "2027") + 2.0}])
h("pergunta", W(b, "Entao"), Be(b) + 1.0, text="POR QUE O FOGO DA AMAZÔNIA\nSUBIU PARA O NORTE?", sub="E ATÉ QUANDO?", size=76, y=100)

# ============================================================ b05: mapa de novembro (aba 1)
b = "b05"; s0 = Bs(b)
cena(s0, "br", K=K((0, -58, -2.5, 0.5), (Be(b) - s0, -57, -2.0, 0.6)), focos=[foco(11, s0, INF, fall=7)])
h("aba", s0 + 0.2, s0 + 5, text="1 · O MAPA DE NOVEMBRO")
h("contador", W(b, "21|20"), Be(b) + 1.0, x=1480, y=880, de=0, para=21638, dec=0, un="", label="FOCOS NA AMAZÔNIA · NOV 2026", size=96, cor=AM, dur=2.4)
h("rotulo", W(b, "segundo") - 0.3, Be(b) + 1.0, text="2º MAIOR NOVEMBRO DESDE 2003 · INPE (SATÉLITE DE REFERÊNCIA)")

# ============================================================ b06: nov ÷ set por ano
b = "b06"; s0 = Bs(b)
items = [{"lab": ("'" + str(y)[2:]) if y in (2003, 2010, 2015, 2020, 2026) else "", "val": v, "cor": BRASA if y == 2026 else "#7C899E",
          "t": 0.4 + (y - 2003) * 0.14 if y < 2026 else (W(b, "1") - s0 - 0.6), **({"rot": "1,7×", "big": 90} if y == 2026 else {})} for y, v in SER["ratio"].items()]
cena(s0, "colunas", titulo="FOCOS NA AMAZÔNIA: NOVEMBRO ÷ SETEMBRO, POR ANO (INPE)", paineis=[{"x": 170, "y": 240, "w": 1580, "h": 620, "max": 2.0, "gap": 12, "t0": s0, "items": items, "lsize": 30,
     "ref": {"val": 1.0, "t": s0 + 1.0, "label": "NOV = SET"}}],
     notas=[{"x": 170, "y": 960, "t": s0 + 1, "size": 26, "text": "2003 A 2026 · SATÉLITE DE REFERÊNCIA DO INPE"}])
cenas[-1]["paineis"][0]["items"] = [{**i, "t": i["t"]} for i in items]

# ============================================================ b07: acima da linha de Manaus
b = "b07"; s0 = Bs(b)
cena(s0, "br", K=K((0, -60, -3.5, 0.9), (Be(b) - s0, -57, -2.0, 0.6)), focos=[foco(11, s0, INF, linha=-3, fi=0.1)], linhas=lin(s0, None, eq=False))
h("contador", W(b, "12"), Be(b) + 1.3, x=1480, y=860, de=0, para=12587, dec=0, un="", label="ACIMA DA LINHA DE MANAUS · NOV 2026", size=100, cor=AM, dur=2.4)
h("ficha", W(b, "quase"), Be(b) + 1.3, x=1480, y=1010 - 220, big="MÉDIA: 6.712", sub="2003–2025 · QUASE 2× NESTE NOVEMBRO", cor="#FFFFFF", size=70, subsize=24) if False else None
h("rotulo", W(b, "maior") - 0.2, Be(b) + 1.3, text="MAIOR DESDE 2003 · MÉDIA 2003–2025: 6.712 · QUASE 2×")

# ============================================================ b08: UFs e MT
b = "b08"; s0 = Bs(b)
tPA, tAP, tRR, tMT = W(b, "Para"), W(b, "Amapa"), W(b, "Roraima"), W(b, "Mato")
cena(s0, "br", K=K((0, -53, -3, 0.95), (tAP - s0 - 0.5, -53, -3, 0.95), (tAP - s0 + 0.6, -51.8, 1.5, 1.2), (tRR - s0 - 0.3, -51.8, 1.5, 1.2), (tRR - s0 + 0.8, -61, 2.5, 1.2), (tMT - s0 - 0.4, -61, 2.5, 1.2), (tMT - s0 + 0.8, -56, -12, 0.85), (Be(b) - s0, -56, -12, 0.9)),
     focos=[foco(10, s0, tAP - 0.2, fall=1.0), foco(11, tAP - 0.2, tMT - 0.2, fall=0.5), foco(10, tMT - 0.2, INF, fall=0.5)],
     ufs=[{"uf": "PA", "t0": tPA - 0.2, "t1": tAP, "cor": "#fff"}, {"uf": "AP", "t0": tAP - 0.2, "t1": tRR, "cor": "#fff"}, {"uf": "RR", "t0": tRR - 0.2, "t1": tMT, "cor": "#fff"}, {"uf": "MT", "t0": tMT - 0.2, "cor": "#fff"}])
h("ficha", tPA, tAP, x=1500, y=300, big="12.457", sub="PARÁ · OUTUBRO · RECORDE", cor=BRASA, size=110, subsize=26)
h("ficha", tAP, tRR, x=1500, y=300, big="1.951", sub="AMAPÁ · NOVEMBRO · RECORDE", cor=BRASA, size=110, subsize=26)
h("ficha", tRR, tMT, x=1500, y=300, big="RECORDE", sub="RORAIMA · OUTUBRO E NOVEMBRO", cor=BRASA, size=84, subsize=26)
h("ficha", tMT, Be(b) + 1.5, x=1460, y=300, big="497", sub="MATO GROSSO · OUTUBRO · MÉDIA: 2.838", cor="#9AA1AD", size=110, subsize=26)

# ============================================================ b09: termômetro do Pacífico
b = "b09"; s0 = Bs(b)
cena(s0, "pac", base="pac_anom", K=K((0, -150, 2, 0.9), (Be(b) - s0, -140, 0, 1.05)), ov=[{"k": "rect", "lon0": -170, "lon1": -120, "lat0": -5, "lat1": 5, "t0": W(b, "faixa"), "cor": "#FFFFFF", "w": 7}])
h("rotulo", s0 + 0.2, Be(b) + 1, text="OCEANO PACÍFICO · FAIXA NIÑO 3.4 · NOAA OISST")
h("ficha", W(b, "3"), Be(b) + 1.5, x=1480, y=330, big="+3,6\u00a0°C", sub="ACIMA DO NORMAL · 28 NOV 2026", cor=BRASA, size=170, subsize=26)
h("ficha", W(b, "limite"), Be(b) + 1.5, x=1480, y=640, big="+0,5 °C", sub="LIMITE DO EL NIÑO", cor="#FFFFFF", size=84, subsize=26)

# ============================================================ b10: calendário da média (aba 2)
b = "b10"; s0 = Bs(b); mm = [("9", "SETEMBRO"), ("10", "OUTUBRO"), ("11", "NOVEMBRO"), ("12", "DEZEMBRO"), ("1", "JANEIRO"), ("2", "FEVEREIRO"), ("3", "MARÇO")]
tm = [0] * 7; tm[0] = W(b, "setembro") - 0.3; tm[2] = W(b, "novembro") - 0.3; tm[6] = W(b, "marco") - 0.3; tm[1] = (tm[0] + tm[2]) / 2
for i in (3, 4, 5): tm[i] = tm[2] + (tm[6] - tm[2]) * (i - 2) / 4
tm[0] = max(tm[0], s0 + 0.2)
fo = []
for i, ((m, nome), t0) in enumerate(zip(mm, tm)):
    t1 = tm[i + 1] + 0.4 if i < 6 else INF
    fo.append(foco(m, t0, t1, src="ref", fi=0.5, fo=0.5, tam=0.9))
    h("texto", t0, (tm[i + 1] if i < 6 else Be(b) + 1.2), x=1650, y=150, text=nome, size=64, font="anton", cor=AM, sombra=True)
cena(s0, "br", K=K((0, -58, -2.5, 0.52), (Be(b) - s0, -57.5, -1.8, 0.58)), focos=fo, linhas=lin(s0))
h("aba", s0 + 0.2, s0 + 5, text="2 · O FOGO QUE MUDA DE ENDEREÇO")
h("ficha", W(b, "sete"), tm[1] + 0.3, x=1480, y=900, big="7 EM 100", sub="ACIMA DA LINHA DE MANAUS · SETEMBRO (MÉDIA)", cor=AM, size=84, subsize=22)
h("ficha", W(b, "metade", 0), tm[3], x=1480, y=900, big="METADE", sub="ACIMA DA LINHA DE MANAUS · NOVEMBRO (MÉDIA)", cor=AM, size=84, subsize=22)
h("ficha", tm[6] + 0.2, Be(b) + 1.3, x=1480, y=900, big="METADE", sub="ACIMA DO EQUADOR · MARÇO (MÉDIA)", cor="#FFFFFF", size=84, subsize=22)

# ============================================================ b11: calendário da seca
b = "b11"; s0 = Bs(b)
cena(s0, "br", K=K((0, -57, -9, 0.6), (Be(b) - s0, -57, 1.0, 0.6)), filter="brightness(1.7) saturate(0.55)", linhas=lin(s0),
     rot=[{"lon": -62, "lat": -8.2, "text": "SECA: JUN–SET", "t0": W(b, "sul"), "cor": "#FFFFFF", "size": 60}, {"lon": -62, "lat": -4.4, "text": "CHUVA VOLTA MAIS TARDE", "t0": W(b, "norte"), "cor": AM, "size": 52},
          {"lon": -62, "lat": 1.6, "text": "SECA: OUT–MAR", "t0": W(b, "Equador"), "cor": BRASA, "size": 60}],
     setas=[{"lon": -50, "lat": -9, "ang": -90, "len": 1050, "w": 16, "cor": AM, "t0": W(b, "anda") - 1.0}])
h("rotulo", W(b, "anda") - 1.0, Be(b) + 1, text="A SECA ANDA PARA O NORTE · O FOGO VAI ATRÁS")

# ============================================================ b12: 2026 × média
b = "b12"; s0 = Bs(b); t20, tn = W(b, "21|20"), W(b, "novembro")
cena(s0, "br", K=K((0, -57.5, -2.0, 0.55), (Be(b) - s0, -57, -2.0, 0.6)),
     focos=[foco(9, s0 + 0.3, t20 - 0.2, src="ref", tam=0.9), foco(9, t20, tn - 0.4, linha=-3, fall=1.2), foco(11, tn - 0.2, INF, linha=-3, fall=1.5)], linhas=lin(s0, None, eq=False))
h("ficha", s0 + 0.4, t20 - 0.2, x=1480, y=860, big="7%", sub="ACIMA DA LINHA · SETEMBRO MÉDIO", cor="#FFFFFF", size=100, subsize=24)
h("ficha", t20, tn - 0.3, x=1480, y=860, big="20%", sub="ACIMA DA LINHA · SET 2026 · 3× O NORMAL", cor=BRASA, size=100, subsize=24)
h("ficha", tn, Be(b) + 1.3, x=1480, y=860, big="QUASE 2×", sub="A MÉDIA DE FOCOS · NOV 2026", cor=BRASA, size=84, subsize=24)

# ============================================================ b13: ar que desce; chuva da NASA
b = "b13"; s0 = Bs(b); td = W(b, "descer") if False else W(b, "descer", 0)
cena(s0, "pac", base="pac_anom", K=K((0, -150, 4, 0.9), (td - s0, -130, 2, 1.0)), ov=[{"k": "seta", "lon": -150, "lat": 0, "t0": s0 + 1.0}, {"k": "seta", "lon": -140, "lat": 0, "t0": s0 + 1.4}])
h("texto", s0 + 1.2, td, x=960, y=900, text="AR ÚMIDO SOBE NO MEIO DO PACÍFICO QUENTE", size=44, cor="#FFFFFF")
cena(td - 0.2, "br", K=K((0, -62, 0, 0.5), (Be(b) - td, -58, -2, 0.62)), imerg=[{"k": "NORTE", "t0": td + 1.0, "op": 0.82}], focos=[foco(11, td, INF, opc=0.6)],
     setas=[{"lon": -52 - 3 * i, "lat": 3.5 - 1.0 * i, "ang": 90, "len": 360, "w": 12, "cor": "#FFFFFF", "t0": td + 0.3 + 0.3 * i} for i in range(3)])
h("rotulo", td, Be(b) - 1.5, text="AR DESCE · MENOS NUVEM · CHUVA DE OUT–NOV: LARANJA = ABAIXO DO NORMAL")
h("ficha", W(b, "58"), Be(b) + 1.0, x=1480, y=880, big="58%", sub="DA CHUVA NORMAL NO NORTE · OUT–NOV · NASA", cor=CI, size=110, subsize=24)
h("cardvid", W(b, "card", 0, -0.4), Be(b) + 1, text="VÍDEO 002 · EL NIÑO 2026")

# ============================================================ b14: raios
b = "b14"; s0 = Bs(b)
cena(s0, "br", K=K((0, -58, -2.0, 0.6), (Be(b) - s0, -55, -3.5, 0.7)), focos=[foco(11, s0, INF, opc=0.7)], filter="brightness(1.2) saturate(0.8)")
h("ficha", W(b, "raios"), Be(b) + 1.0, x=960, y=430, big="MENOS DE 1%", sub="DOS FOCOS NA AMAZÔNIA SÃO ACENDIDOS POR RAIOS · NASA", cor=AM, size=150, subsize=28)

# ============================================================ b15: jan–nov 2026 × média
b = "b15"; s0 = Bs(b)
cena(s0, "colunas", titulo="FOCOS NA AMAZÔNIA · JANEIRO A NOVEMBRO", paineis=[{"x": 360, "y": 220, "w": 1000, "h": 640, "max": 120000, "gap": 180, "t0": s0, "lsize": 30,
     "items": [{"lab": "MÉDIA 2003–2025", "val": 105528, "cor": "#7C899E", "t": 0.5, "rot": "105 MIL", "big": 78}, {"lab": "2026", "val": 70125, "cor": BRASA, "t": W(b, "70") - s0 - 0.3, "rot": "70 MIL", "big": 78}]}],
     notas=[{"x": 360, "y": 960, "t": s0 + 1, "size": 26, "text": "SATÉLITE DE REFERÊNCIA DO INPE · BIOMA AMAZÔNIA"}])
h("carimbo", W(b, "endereco") - 0.6, Be(b) + 1.5, x=1480, y=520, text="O FOGO MUDOU\nDE ENDEREÇO", size=80, cor=CORAL, rot=-5)

# ============================================================ b16: inscreva-se
b = "b16"; s0 = Bs(b)
cena(s0, "br", K=K((0, -57, -2, 0.55), (Be(b) - s0, -55.5, -3.0, 0.8)), focos=[foco(11, s0, INF, opc=0.8)])
h("botao", s0 + 0.3, s0 + 2.8, text="INSCREVA-SE")

# ============================================================ b17: Pará
b = "b17"; s0 = Bs(b); tf = s0 + 6.8
cena(s0, "br", K=K((0, -56, -3, 0.95), (6.5, -53, -2.3, 1.1)), focos=[foco(10, s0, INF, fall=1.5), foco(11, s0 + 1.5, INF, fall=2.5)], ufs=[{"uf": "PA", "t0": s0 + 0.5, "cor": "#fff"}],
     rot=[{"lon": SAN[0], "lat": SAN[1] - 0.5, "text": "SANTARÉM", "t0": W(b, "Santarem")}, {"lon": -50.6, "lat": -0.2, "text": "FOZ DO AMAZONAS", "t0": W(b, "foz|afois")}])
cena(tf, "foto", src="m9/modis-pa.jpg", z=[1.0, 1.12], pan=[0, 0], ori="62% 45%", h=1080, w=1920)
h("rotulo", tf + 0.2, tf + 3.2, text="PARÁ · 24 NOV 2026 · NASA MODIS")
cena(tf + 3.4, "br", K=K((0, -53, -2.3, 1.1), (Be(b) - tf - 3.4, -52.5, -2.0, 1.0)), focos=[foco(11, 0, INF, fi=0.1)], ufs=[{"uf": "PA", "t0": 0, "cor": "#fff"}])
h("ficha", W(b, "14"), Be(b) + 1.3, x=1480, y=320, big="14.582", sub="PARÁ · NOV · MÉDIA 8 MIL", cor=BRASA, size=110, subsize=26)

# ============================================================ b18: fumaça até Manaus (NASA)
b = "b18"; s0 = Bs(b)
cena(s0, "foto", src="m9/modis-0101.jpg", z=[1.0, 1.25], pan=[50, -20], h=1080, w=1920)
h("rotulo", s0 + 0.2, Be(b) + 1, text="MANAUS–SANTARÉM · 12 OUT 2026 · NASA MODIS")
h("ficha", W(b, "agosto"), W(b, "setembro", 0, -0.2), x=1480, y=330, big="−95%", sub="CHUVA EM MANAUS · AGOSTO", cor=BRASA, size=130, subsize=26)
h("ficha", W(b, "setembro"), Be(b) + 1.3, x=1480, y=330, big="−60%", sub="CHUVA EM MANAUS · SETEMBRO", cor=BRASA, size=130, subsize=26)

# ============================================================ b19: Amazonas
b = "b19"; s0 = Bs(b)
cena(s0, "br", K=K((0, -58, -3.5, 0.75), (Be(b) - s0, -61.5, -3.2, 1.0)), focos=[foco(10, s0, INF, fall=2.0)], ufs=[{"uf": "AM", "t0": s0 + 0.3, "cor": "#fff"}],
     pinos=[{"lon": MAN[0], "lat": MAN[1], "text": "MANAUS", "t0": W(b, "Manaus")}])
h("ficha", W(b, "2"), Be(b) + 1.3, x=1480, y=300, big="2.271", sub="AMAZONAS · OUTUBRO · MÉDIA: 1.620", cor=BRASA, size=110, subsize=26)

# ============================================================ b20: mesmas florestas
b = "b20"; s0 = Bs(b)
cena(s0, "br", K=K((0, -56, -3.2, 0.9), (Be(b) - s0, -54, -2.8, 1.0)), focos=[foco(10, s0, INF), foco(11, s0, INF, opc=0.8)])
h("rotulo", W(b, "mesmas"), Be(b) + 1.3, text="AS MESMAS FLORESTAS DE 2015 E 2023 · NASA")

# ============================================================ b21: Amapá
b = "b21"; s0 = Bs(b); tm_ = s0 + 5.6
cena(s0, "br", K=K((0, -52.5, 2.0, 1.1), (5.5, -51.5, 1.5, 1.5)), focos=[foco(11, s0, INF, fall=2.0)], ufs=[{"uf": "AP", "t0": s0 + 0.3, "cor": "#fff"}], linhas=lin(s0, None, manaus=False))
cena(tm_, "foto", src="m9/marco-zero.jpg", z=[1.0, 1.12], pan=[0, 0], h=1080, w=1920)
h("rotulo", tm_ + 0.2, tm_ + 3.0, text="MARCO ZERO DO EQUADOR · MACAPÁ (AP) · FOTO: ALBENIR SOUSA/GEA")
cena(tm_ + 3.0, "br", K=K((0, -51.5, 1.5, 1.5), (Be(b) - tm_ - 3.0, -51.7, 1.2, 1.4)), focos=[foco(11, 0, INF, fi=0.1)], ufs=[{"uf": "AP", "t0": 0, "cor": "#fff"}], linhas=lin(0, None, manaus=False))
h("ficha", W(b, "1951|1"), Be(b) + 1.3, x=1500, y=300, big="1.951", sub="AMAPÁ · NOVEMBRO · 2,5× A MÉDIA · RECORDE", cor=BRASA, size=110, subsize=26)

# ============================================================ b22: até quando?
b = "b22"; s0 = Bs(b)
cena(s0, "br", K=K((0, -55.5, -0.5, 0.75), (Be(b) - s0, -57, 1.5, 0.9)), focos=[foco(11, s0, INF, fi=0.1, opc=0.8)],
     pinos=[{"lon": SAN[0], "lat": SAN[1], "text": "SANTARÉM", "t0": s0 + 0.3}, {"lon": MAC[0], "lat": MAC[1], "text": "MACAPÁ", "t0": s0 + 0.9}, {"lon": BV[0], "lat": BV[1], "text": "BOA VISTA", "t0": s0 + 1.5}])
h("pergunta", W(b, "Ate"), Be(b) + 1.0, text="ATÉ QUANDO?", size=120, y=120)

# ============================================================ b23: Roraima, acima do Equador (aba 4)
b = "b23"; s0 = Bs(b)
cena(s0, "br", K=K((0, -59, 1.5, 0.9), (Be(b) - s0, -61, 2.6, 1.35)), filter="brightness(1.45) saturate(1.2)", ufs=[{"uf": "RR", "t0": s0 + 0.5, "cor": "#fff", "fill": "#FFD23F", "fo": 0.12}], linhas=lin(s0, None, manaus=False))
h("aba", s0 + 0.2, s0 + 6, text="4 · ACIMA DO EQUADOR")

# ============================================================ b24: calendários Amazonas × Roraima
b = "b24"; s0 = Bs(b); mes = list("JFMAMJJASOND")
def cal(vals, dest):
    return [{"lab": mes[i], "val": v, "cor": BRASA if i in dest else "#7C899E", "t": 0.4 + i * 0.12, **({"rot": str(v), "big": 54} if i in dest else {})} for i, v in enumerate(vals)]
cena(s0, "colunas", titulo="FOCOS MÉDIOS POR MÊS · 2003–2025 (INPE)", paineis=[
    {"x": 130, "y": 300, "w": 800, "h": 520, "max": 4600, "gap": 10, "t0": s0, "titulo": "AMAZONAS: CHUVA DEZ–MAI", "items": cal(SER["am_mes"], {7})},
    {"x": 1010, "y": 300, "w": 800, "h": 520, "max": 700, "gap": 10, "t0": s0, "titulo": "RORAIMA: SECA OUT–MAR", "items": cal(SER["rr_mes"], {2, 9})}])
h("ficha", W(b, "cinco") - 0.5, Be(b) + 1.3, x=1380, y=930, big="MARÇO ≈ 5× OUTUBRO", sub="RORAIMA · FOCOS MÉDIOS", cor=BRASA, size=64, subsize=22)

# ============================================================ b25: rio Branco jun × nov
b = "b25"; s0 = Bs(b)
cena(s0, "split", a="m9/rio-jun.jpg", b="m9/rio-nov.jpg", t1=Be(b))
h("rotulo", s0 + 0.5, Be(b) + 1, text="RIO BRANCO · BOA VISTA (RR) · SENTINEL-2 · 18 JUN × 25 NOV 2026")

# ============================================================ b26: régua e chuva
b = "b26"; s0 = Bs(b)
cena(s0, "colunas", titulo="CHUVA EM RORAIMA · OUTUBRO DE 2026 (EMBRAPA)", paineis=[{"x": 200, "y": 250, "w": 1000, "h": 580, "max": 80, "gap": 180, "t0": s0, "lsize": 30,
     "items": [{"lab": "MÉDIA DE OUTUBRO", "val": 67, "cor": "#7C899E", "t": W(b, "media") - s0 - 0.2, "rot": "67 MM", "big": 78}, {"lab": "OUT 2026", "val": 18.6, "cor": BRASA, "t": W(b, "outubro") - s0, "rot": "18,6 MM", "big": 78}]}])
h("ficha", s0 + 0.4, W(b, "outubro") - 0.3, x=1560, y=360, big="12 CM", sub="RÉGUA DE BOA VISTA · 26 NOV 2026", cor=CI, size=130, subsize=26)
h("ficha", W(b, "partes"), Be(b) + 1.3, x=1560, y=760, big="61 DIAS", sub="SEM CHUVA EM PARTES DE 7 MUNICÍPIOS", cor=BRASA, size=100, subsize=24)

# ============================================================ b27: o rio secou antes do pico
b = "b27"; s0 = Bs(b); tc = s0 + 2.6
cena(s0, "foto", src="m9/rio-nov.jpg", z=[1.0, 1.1], pan=[30, 0], h=1080, w=1920)
h("ficha", s0 + 0.2, tc + 1, x=960, y=900, big="O RIO SECOU ANTES DO PICO DO FOGO", sub="BOA VISTA · NOV 2026", cor=AM, size=64, subsize=24) if False else h("pergunta", s0 + 0.2, tc, text="O RIO SECOU ANTES\nDO PICO DO FOGO", size=84, y=120)
def serieRR(k): return [{"lab": ("'" + str(y)[2:]) if y in (2003, 2010, 2020, 2026) else "", "val": v, "cor": BRASA if y == 2026 else "#7C899E", "t": 0.2 + (y - 2003) * 0.07, **({"rot": str(v), "big": 54} if y == 2026 else {})} for y, v in SER[k].items()]
cena(tc, "colunas", titulo="RORAIMA · FOCOS POR ANO (INPE)", paineis=[
    {"x": 120, "y": 300, "w": 800, "h": 520, "max": 560, "gap": 8, "t0": tc, "titulo": "OUTUBRO", "items": serieRR("rr_out"), "lsize": 24},
    {"x": 1000, "y": 300, "w": 800, "h": 520, "max": 560, "gap": 8, "t0": tc, "titulo": "NOVEMBRO", "items": serieRR("rr_nov"), "lsize": 24}])
h("rotulo", tc + 0.3, Be(b) + 1.3, text="RORAIMA: RECORDE EM OUTUBRO E NOVEMBRO, OS MESES MAIS FRACOS DA TEMPORADA")

# ============================================================ b28: Roraima, focos, terras indígenas
b = "b28"; s0 = Bs(b); tl = s0 + 10.6
cena(s0, "br", K=K((0, -60.8, 2.8, 1.5), (10, -60.4, 3.2, 1.9)), focos=[foco(9, s0, INF, fall=1.0), foco(10, s0, INF, fall=1.5), foco(11, s0, INF, fall=2.0)], ufs=[{"uf": "RR", "t0": s0, "cor": "#fff"}],
     pinos=[{"lon": -59.83, "lat": 3.36, "text": "BONFIM", "t0": W(b, "Bom")}, {"lon": -59.62, "lat": 3.88, "text": "NORMANDIA", "t0": W(b, "Normandia")}, {"lon": -61.13, "lat": 1.82, "text": "CARACARAÍ", "t0": W(b, "Cara")}],
     manchas=[{"lon": -60.15, "lat": 4.1, "rx": 0.62, "ry": 0.85, "cor": "#FFFFFF", "t0": W(b, "terras", 0, -0.3), "t1": tl}])
h("ficha", W(b, "1951|1"), tl, x=1640, y=290, big="1.135", sub="FOCOS EM RORAIMA · SET–NOV", cor=BRASA, size=110, subsize=26)
h("ficha", W(b, "terco"), tl, x=1640, y=620, big="35,8%", sub="EM TERRAS INDÍGENAS · ÁREA APROXIMADA DA RAPOSA SERRA DO SOL", cor="#FFFFFF", size=90, subsize=22)
cena(tl, "foto", src="m9/lavrado.jpg", bg="m9/lavrado-bg.jpg", caixa=1600, z=[1.0, 1.06], pan=[0, 0], h=1080, w=1920)
h("rotulo", tl + 0.2, Be(b) + 1, text="LAVRADO DE RORAIMA · FOTO: MAISSA QUEIROZ (CC BY 4.0)")

# ============================================================ b29: proibição
b = "b29"; s0 = Bs(b)
cena(s0, "br", K=K((0, -61, 2.6, 1.3), (Be(b) - s0, -61, 2.4, 1.45)), filter="brightness(1.3) saturate(1.0)", ufs=[{"uf": "RR", "t0": s0 + 0.2, "cor": "#fff", "fill": "#E8505B", "fo": 0.2}])
h("ficha", W(b, "15"), Be(b) + 1.5, x=480, y=300, big="15 OUT", sub="PROIBIDA QUALQUER QUEIMADA EM RORAIMA", cor=CORAL, size=110, subsize=24)
h("ficha", W(b, "45"), Be(b) + 1.5, x=1480, y=300, big="+45 DIAS", sub="A PARTIR DE DEZEMBRO · ATÉ MEADOS DE JAN", cor=AM, size=110, subsize=24)

# ============================================================ b30: 1997–1998
b = "b30"; s0 = Bs(b)
cena(s0, "br", K=K((0, -61, 2.4, 1.2), (Be(b) - s0, -61, 2.3, 1.3)), filter="grayscale(0.7) sepia(0.45) brightness(1.3)", ufs=[{"uf": "RR", "t0": s0, "cor": "#fff"}],
     manchas=[{"lon": -61.0, "lat": 2.4, "rx": 0.9, "ry": 0.8, "cor": "#E4220F", "t0": W(b, "dezenas") - 0.3}])
h("ficha", s0 + 0.3, Be(b) + 1.3, x=1480, y=320, big="1997–1998", sub="RORAIMA · EL NIÑO FORTE", cor=AM, size=76, subsize=26)
h("ficha", W(b, "dezenas"), Be(b) + 1.3, x=1480, y=640, big="DEZENAS DE MILHARES DE KM²", sub="SEGUNDO PESQUISADORES DO INPA", cor=BRASA, size=46, subsize=24)
h("selo", W(b, "dezenas"), Be(b) + 1.3, text="REPRESENTAÇÃO · NÃO É O CONTORNO REAL")

# ============================================================ b31: fevereiro de 2024 (aba 5)
b = "b31"; s0 = Bs(b); tb2 = s0 + 6.4
cena(s0, "foto", src="m9/landsat-rr.jpg", z=[1.0, 1.25], pan=[-40, 20], h=1080, w=1920)
h("aba", s0 + 0.2, s0 + 4, text="5 · O PICO DO FOGO")
h("rotulo", s0 + 0.5, tb2, text="RORAIMA · 23 FEV 2024 · NASA LANDSAT 9 (COR FALSA: CICATRIZ DE FOGO EM MARROM)")
fev = [{"lab": ("'" + str(y)[2:]) if y in (2003, 2010, 2020, 2026) else "", "val": v, "cor": BRASA if y == 2024 else "#7C899E", "t": 0.2 + (y - 2003) * 0.08, **({"rot": "2.057", "big": 64} if y == 2024 else {})} for y, v in SER["rr_fev"].items()]
cena(tb2, "colunas", titulo="RORAIMA · FOCOS EM FEVEREIRO, POR ANO (INPE)", paineis=[{"x": 150, "y": 260, "w": 1620, "h": 560, "max": 2300, "gap": 12, "t0": tb2, "items": fev, "lsize": 28}])
h("ficha", W(b, "cinco") - 0.2, Be(b) + 1.3, x=640, y=300, big="5× A MÉDIA", sub="FEVEREIRO DE 2024 · O MAIOR DA SÉRIE", cor=BRASA, size=84, subsize=24)

# ============================================================ b32: Sentinel-2
b = "b32"; s0 = Bs(b)
cena(s0, "foto", src="m9/s2-wide.jpg", z=[1.0, 3.4], pan=[0, 0], ori="51% 57.8%", h=1080, w=1920)
h("rotulo", s0 + 0.2, Be(b) + 1, text="RORAIMA · 22 FEV 2024 · SENTINEL-2 (COPERNICUS) · P. MARKUSE")

# ============================================================ b33: jan–mar por ano
b = "b33"; s0 = Bs(b)
jm = [{"lab": ("'" + str(y)[2:]) if y in (2003, 2010, 2016, 2020, 2024) else "", "val": v, "cor": BRASA if y in (2016, 2024) else "#7C899E", "t": 0.3 + (y - 2003) * 0.09, **({"rot": str(y), "big": 54} if y in (2016, 2024) else {})} for y, v in SER["jan_mar"].items()]
cena(s0, "colunas", titulo="FOCOS NA AMAZÔNIA · JANEIRO A MARÇO, POR ANO (INPE)", paineis=[{"x": 150, "y": 260, "w": 1620, "h": 560, "max": 9000, "gap": 12, "t0": s0, "items": jm, "lsize": 28}])
h("ficha", W(b, "tres"), Be(b) + 1.3, x=1300, y=250, big="≈ 3× O NORMAL", sub="RORAIMA · JAN–MAR DESSES DOIS ANOS", cor=BRASA, size=76, subsize=24)

# ============================================================ b34: pesquisa
b = "b34"; s0 = Bs(b)
cena(s0, "br", K=K((0, -61, 2.4, 1.4), (Be(b) - s0, -60.5, 2.8, 1.5)), focos=[foco(2, s0, INF, src="ref", tam=1.1)], ufs=[{"uf": "RR", "t0": s0, "cor": "#fff"}])
h("rotulo", s0 + 0.3, Be(b) + 1, text="PESQUISA (2017) · RORAIMA APÓS O EL NIÑO DE 2015–2016")
h("ficha", W(b, "distancia"), W(b, "Ou", 0), x=1480, y=330, big="1 · ESTRADAS", sub="ONDE A GENTE CHEGA", cor=AM, size=84, subsize=24)
h("ficha", W(b, "efeito"), Be(b) + 1.3, x=1480, y=330, big="2 · EL NIÑO", sub="ONDE A CHUVA SOME", cor=CI, size=84, subsize=24)

# ============================================================ b35: previsão
b = "b35"; s0 = Bs(b)
cena(s0, "br", K=K((0, -60, 1.0, 0.7), (Be(b) - s0, -61, 2.4, 1.1)), imerg=[{"k": "NORTE", "t0": s0 + 0.3, "op": 0.7}], filter="brightness(1.3) saturate(1.0)")
h("ficha", W(b, "previsao"), Be(b) + 1.5, x=1400, y=860, big="ATÉ FEVEREIRO", sub="CHUVA ABAIXO DA MÉDIA NO NORTE · PREVISÃO OFICIAL · INMET", cor=AM, size=72, subsize=22)
h("rotulo", W(b, "rio") - 0.1, Be(b) + 1.5, text="RIO BRANCO: NO FUNDO · BOA VISTA · 26 NOV 2026")

# ============================================================ b36: chuva do Amazonas (aba 6)
b = "b36"; s0 = Bs(b)
cena(s0, "br", K=K((0, -64, 0.5, 0.7), (Be(b) - s0, -62, -3.0, 0.85)), imerg=[{"k": "AM", "t0": s0 + 0.2, "op": 0.8}, {"k": "NORTE", "t0": s0 + 0.2, "op": 0.55}], filter="brightness(1.3) saturate(1.0)", pinos=[{"lon": MAN[0], "lat": MAN[1], "text": "MANAUS", "t0": W(b, "Manaus")}])
h("aba", s0 + 0.2, s0 + 5, text="6 · A CHUVA QUE FALTA")
h("rotulo", s0 + 0.5, W(b, "Amazonas", 0) - 0.3, text="CHUVA EM OUT–NOV 2026 · ANOMALIA · NASA GPM IMERG (LARANJA = ABAIXO)")
h("ficha", W(b, "65"), Be(b) + 1.3, x=1480, y=300, big="65%", sub="DA CHUVA NORMAL NO AMAZONAS · OUT–NOV", cor=CI, size=130, subsize=24)
h("ficha", W(b, "15") if False else W(b, "dezembro"), Be(b) + 1.3, x=1480, y=640, big="15,83 M", sub="RIO NEGRO EM MANAUS · 1 DEZ 2026", cor="#FFFFFF", size=90, subsize=24)

# ============================================================ b37: Rondônia
b = "b37"; s0 = Bs(b)
cena(s0, "br", K=K((0, -60, -6, 0.8), (Be(b) - s0, -62.5, -10.8, 1.1)), imerg=[{"k": "NORTE", "t0": s0, "op": 0.7}], focos=[foco(10, s0, INF, fall=1.5)], ufs=[{"uf": "RO", "t0": s0 + 0.5, "cor": "#fff"}])
h("rotulo", W(b, "Mas", 0), Be(b) + 1, text="RONDÔNIA · OUT 2026 · SECO, MAS COM POUCO FOGO")
h("ficha", W(b, "303"), Be(b) + 1.3, x=1480, y=300, big="303", sub="RONDÔNIA · OUTUBRO · MÉDIA: 2.214", cor="#FFFFFF", size=120, subsize=26)

# ============================================================ b38: a resposta (aba)
b = "b38"; s0 = Bs(b); t20, tn = W(b, "21|20"), W(b, "novembro")
cena(s0, "br", K=K((0, -57.5, -2.0, 0.55), (Be(b) - s0, -57, -1.8, 0.6)),
     focos=[foco(9, s0 + 0.2, t20 - 0.2, src="ref", fantasma=True, tam=0.9), foco(9, t20, tn - 0.4, linha=-3, fall=1.2), foco(11, tn - 0.2, INF, linha=-3, fall=1.5), foco(11, tn - 0.2, INF, src="ref", fantasma=True, tam=0.8, opc=0.4)], linhas=lin(s0, None, eq=False))
h("aba", s0 + 0.2, s0 + 5, text="A RESPOSTA")
h("ficha", t20, tn - 0.3, x=1480, y=860, big="20% · 3×", sub="ACIMA DA LINHA DE MANAUS · SET 2026", cor=BRASA, size=100, subsize=24)
h("ficha", tn, Be(b) + 1.3, x=1480, y=860, big="RECORDE", sub="NOVEMBRO 2026 · SÉRIE DESDE 2003", cor=BRASA, size=100, subsize=24)

# ============================================================ b39: fecho do porquê
b = "b39"; s0 = Bs(b)
cena(s0, "br", K=K((0, -58, -1.5, 0.6), (Be(b) - s0, -60.5, 2.2, 1.0)), imerg=[{"k": "NORTE", "t0": s0 + 0.3, "op": 0.6}], focos=[foco(11, s0, INF, fi=0.1)], linhas=lin(s0, None, manaus=False))
h("ficha", W(b, "3"), Be(b) + 1.3, x=1560, y=300, big="+3,6\u00a0°C", sub="PACÍFICO · 28 NOV 2026", cor=BRASA, size=84, subsize=22)
h("ficha", W(b, "58"), Be(b) + 1.3, x=1560, y=580, big="58%", sub="DA CHUVA NO NORTE · OUT–NOV", cor=CI, size=84, subsize=22)
h("rotulo", W(b, "Equador"), Be(b) + 1.3, text="ACIMA DO EQUADOR: SECA ATÉ MARÇO")
h("imagem", W(b, "rio") - 0.2, Be(b) + 1.3, src="m9/s2-nov-inset.jpg", x=1580, y=240, w=520, borda=True)

# ============================================================ b40: o loop
b = "b40"; s0 = Bs(b)
cena(s0, "br", K=K((0, -58, 0, 0.55), (Be(b) - s0, -57.5, -8.2, 0.6)), filter="brightness(1.35) saturate(1.1)", linhas=lin(s0, None, manaus=False),
     setas=[{"lon": -56, "lat": 3.5, "ang": 90, "len": 1300, "tr": True, "w": 16, "cor": "#FFFFFF", "t0": s0 + 0.8}],
     manchas=[{"lon": -57, "lat": -10.5, "rx": 5.5, "ry": 2.4, "cor": "#FF8A1E", "t0": W(b, "agosto") - 0.5}],
     rot=[{"lon": -57, "lat": -10.5, "text": "AGO–SET 2027", "t0": W(b, "agosto") - 0.5, "size": 64, "cor": "#FFFFFF"}])
h("rotulo", W(b, "agosto") - 0.5, Be(b) + 1.3, text="PICO DO RISCO DE FOGO · SUL DA AMAZÔNIA E PARAGUAI · PREVISÃO NASA")

# ============================================================ b41: fecho útil
b = "b41"; s0 = Bs(b); tf = DUR - 10.0
cena(s0, "br", K=K((0, -57, 1.0, 0.7), (tf - s0, -57, 1.2, 0.75)), filter="brightness(1.35) saturate(1.1)", ufs=[{"uf": u, "t0": s0 + 0.3, "cor": "#fff"} for u in ("RR", "AP", "PA")],
     pinos=[{"lon": BV[0], "lat": BV[1], "text": "BOA VISTA", "t0": W(b, "manda")}, {"lon": MAC[0], "lat": MAC[1], "text": "MACAPÁ", "t0": W(b, "manda") + 0.4}, {"lon": SAN[0], "lat": SAN[1], "text": "SANTARÉM", "t0": W(b, "manda") + 0.8}])
h("ficha", W(b, "Roraima", 1) - 0.2, W(b, "Fogo") - 0.2, x=1480, y=820, big="PROIBIDA", sub="QUALQUER QUEIMADA EM RORAIMA ATÉ MEADOS DE JAN", cor=CORAL, size=100, subsize=24)
h("ficha", W(b, "Fogo"), tf + 1, x=1480, y=820, big="193", sub="FOGO FORA DE CONTROLE · BOMBEIROS", cor=AM, size=150, subsize=26)
cena(tf, "final")

# ---- fecho: t1 de cada cena
cenas.sort(key=lambda c: c["t0"])
for i, c in enumerate(cenas): c["t1"] = round(cenas[i + 1]["t0"] if i + 1 < len(cenas) else DUR, 3)
def fimbloco(t):
    for b_ in BLK.values():
        if b_["s"] - 0.05 <= t <= b_["e"] + 0.9: return b_["e"]
    return DUR
for hh in hud:
    lim = min(DUR, fimbloco(hh["t0"]) + 0.3 if hh["k"] not in ("rotulo",) else fimbloco(hh["t0"]) + 0.6)
    hh["t1"] = min(hh["t1"], lim)
fim_fala = BLK["b41"]["e"]
json.dump({"fps": 30, "duracao": DUR, "fim_fala": fim_fala, "cenas": cenas, "hud": hud}, open(A / "cues9.json", "w"), ensure_ascii=False)
mx = 0
for i, c in enumerate(cenas): mx = max(mx, c["t1"] - c["t0"])
print(len(cenas), "cenas;", len(hud), "itens de HUD; cena mais longa", round(mx, 1), "s")
