"""Em Relevo 008: lista de cenas + HUD amarrados às palavras da voz -> shared/cues8.json (lido pelo Remotion e por mix8.py).
Uso: python3 shared/cenas8.py   (depois de monta_audio_v2.py: usa tempos.json e whisper.json)"""
import json, re, unicodedata, sys
from pathlib import Path
A = Path(__file__).parent
tp = json.load(open(A / "tempos.json")); wh = json.load(open(A / "whisper.json")); bl = json.load(open(A / "blocos.json"))
BLK = {b["id"]: b for b in tp["blocos"]}; DUR = tp["duracao"]
def nn(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn"); return re.sub(r"[^a-z0-9]", "", s)
def Bs(b): return BLK[b]["s"]
def Be(b): return BLK[b]["e"]
def W(b, pal, k=0, off=0.0):
    """início (s) da k-ésima ocorrência da palavra `pal` (prefixo, sem acento) dentro do bloco."""
    s, e = BLK[b]["s"] - 0.05, BLK[b]["e"] + 0.05; n = 0
    for w in wh:
        if s <= w["s"] <= e and nn(w["w"]).startswith(nn(pal)):
            if n == k: return round(w["s"] + off, 3)
            n += 1
    print(f"AVISO: palavra '{pal}' ({k}) não achada em {b}", file=sys.stderr); return round(BLK[b]["s"] + 1.0 + off, 3)

cenas = []; hud = []
def cena(t_start, kind, **kw):
    kw.pop("t0", None); kw.pop("t1", None); cenas.append({"t0": round(t_start, 3), "kind": kind, **kw})
def h(k, t0, t1, **kw): hud.append({"k": k, "t0": round(t0, 3), "t1": round(t1, 3), **kw})

# ---- projeções (espelham Video8.jsx)
def P(lon, lat): return (((lon % 360) + 360) % 360 - 140) * 20, (30 - lat) * 20
def Bp(lon, lat): return (lon + 76) * 120, (6 - lat) * 120
def scr_br(lon, lat, cam):
    x, y = Bp(lon, lat); cx, cy = Bp(cam["lon"], cam["lat"]); return round(960 + (x - cx) * cam["z"]), round(540 + (y - cy) * cam["z"])
esc = json.load(open(A.parent / "remotion/public/m8/esc.json")); HOME = esc["br_centro"]; YC = esc["EH"] / 2

# ============================================================ b01: Pitanga (foto) -> mapa do PR com IMERG
t_sat = W("b01", "satelite", 0, -0.2)
cena(0.0, "foto", src="fotos/01-pitanga-aereo-cheia-2.jpg", z=[1.05, 1.18], w=1920, pan=[-50, 0])
CAM_PR = [{"t": 0, "lon": -51.6, "lat": -24.4, "z": 2.0}, {"t": 6, "lon": -51.6, "lat": -24.7, "z": 2.4}]
cena(t_sat, "br", base="br", K=CAM_PR, imerg=[{"k": "PR", "t0": t_sat + 0.5, "t1": 1e9, "fi": 1.0}], ufs=[{"uf": "PR", "t0": t_sat, "cor": "#fff", "w": 5}])
h("rotulo", 0.3, Be("b01"), text="PITANGA (PR) · 5 NOV 2026")
h("ficha", W("b01", "176", 0, -0.3), Be("b01") + 0.3, x=960, y=330, big="176%", sub="DA CHUVA NORMAL · PARANÁ · 1 OUT–25 NOV", cor="#3FD8FF", corTexto="#fff", size=150)

# ============================================================ b02: voo ao Pacífico
cena(Bs("b02") - 0.7, "pac", base="pac_anom", K=[{"t": 0, "lon": -80, "lat": -6, "z": 1.0}, {"t": 4.0, "lon": -105, "lat": -3, "z": 0.95}, {"t": 10.5, "lon": -140, "lat": 0, "z": 0.9}],
     ov=[{"k": "rect", "lon0": -170, "lat0": -5, "lon1": -120, "lat1": 5, "t0": W("b02", "tres", 0, 0.6), "t1": 1e9, "cor": "#fff", "w": 6}])
h("rotulo", Bs("b02"), Be("b02"), text="PACÍFICO EQUATORIAL · 27 NOV 2026")
h("texto", Bs("b02") + 0.6, W("b02", "tres", 0, -0.2), x=960, y=120, text="A 10 MIL KM DE PITANGA", size=54, font="anton", cor="#fff")
h("ficha", W("b02", "tres", 0, 0.2), W("b02", "maiores", 0, -0.1), x=960, y=350, big="+3,5 °C", sub="ACIMA DO NORMAL · MÉDIA DO DIA · 27 NOV 2026", cor="#FF6A2A", corTexto="#FFD23F", size=150)
h("selo", Bs("b02") + 1, Be("b02"), text="NOAA OISST · SATÉLITE")

# ============================================================ b03: três cartões
cena(Bs("b03") - 0.35, "cartoes", t2026=W("b03", "media", 0, -0.2), cards=[
    {"ano": "1982", "val": "2,47", "t": W("b03", "1982", 0, -0.5), "risca": W("b03", "1982", 0, 1.6)},
    {"ano": "1997", "val": "2,58", "t": W("b03", "1997", 0, -0.5), "risca": W("b03", "1997", 0, 1.6)},
    {"ano": "2015", "val": "3,29", "t": W("b03", "quinze", 0, -0.5) if False else W("b03", "2015", 0, -0.5), "risca": W("b03", "2015", 0, 1.3)}])
h("selo", Bs("b03"), Be("b03"), text="MÉDIA DO DIA · TERMÔMETRO TRADICIONAL NOAA")

# ============================================================ b04: a pergunta (mapa largo + contorno 2015 piscando)
cena(Bs("b04") - 0.35, "pac", base="pac_anom", K=[{"t": 0, "lon": -105, "lat": -4, "z": 0.86}, {"t": 17, "lon": -98, "lat": -4, "z": 0.9}],
     ov=[{"k": "brasil", "t0": Bs("b04"), "t1": 1e9}, {"k": "cont", "which": "c2015", "t0": W("b04", "mancha"), "t1": W("b04", "mancha", 0, 3.2), "w": 5}])
h("pergunta", Bs("b04") + 0.4, W("b04", "resposta", 0, -0.4), text="O PACÍFICO PASSOU 1997 E 2015.\nO QUE ISSO JÁ FAZ COM O BRASIL?", size=70, sub="E ATÉ FEVEREIRO?", y=70)
h("texto", W("b04", "mancha"), W("b04", "mancha", 0, 3.4), x=620, y=250, text="CONTORNO TRACEJADO: A MANCHA DE 2015", size=34, cor="#fff")

# ============================================================ b05: tamanho (mancha ≥ 3 °C x Brasil)
K5 = [{"t": 0, "x": 4350, "y": YC + 40, "z": 0.7}, {"t": 9.5, "x": 3900, "y": YC + 40, "z": 0.72}]
cena(Bs("b05") - 0.35, "esc", K=K5, camadas=[{"k": "esc_m3", "t0": Bs("b05"), "t1": 1e9, "fi": 0.8}], t1=Be("b05") + 0.7,
     br=[{"t": 0, "x": HOME[0], "y": HOME[1]}, {"t": W("b05", "8", 0, -0.3) - Bs("b05") + 0.35, "x": HOME[0], "y": HOME[1]}, {"t": W("b05", "8", 0, 1.6) - Bs("b05") + 0.35, "x": 3750, "y": YC + 50}])
h("contador", W("b05", "catorze", 0, 0.0) if False else W("b05", "14", 0, 0.0), Be("b05") + 0.6, x=470, y=190, de=0, para=14.3, dec=1, un="MI KM²", label="MANCHA ≥ 3 °C · 27 NOV 2026", cor="#FF6A2A", size=96)
h("contador", W("b05", "brasil", 1, 0.0) if False else W("b05", "inteiro", 0, 0.0), Be("b05") + 0.6, x=1450, y=190, de=0, para=8.5, dec=1, un="MI KM²", label="BRASIL INTEIRO", cor="#FFFFFF", size=96)

# ============================================================ b06: faixa Niño 3.4
cena(Bs("b06") - 0.35, "pac", base="pac_anom", K=[{"t": 0, "lon": -110, "lat": -2, "z": 0.9}, {"t": 7, "lon": -145, "lat": 0, "z": 1.5}, {"t": 14, "lon": -145, "lat": 0, "z": 1.6}],
     ov=[{"k": "rect", "lon0": -170, "lat0": -5, "lon1": -120, "lat1": 5, "t0": Bs("b06") + 1.0, "t1": 1e9, "w": 7}])
h("aba", Bs("b06"), Bs("b06") + 4.5, text="1 · O TERMÔMETRO DO PACÍFICO")
h("texto", W("b06", "faixa", 0, 0.0), W("b06", "meio", 0, 0.0), x=960, y=210, text="FAIXA NIÑO 3.4 · 5°S–5°N · 170°O–120°O", size=42, cor="#fff")
h("ficha", W("b06", "limite", 0, -0.2), Be("b06") + 0.5, x=1500, y=860, big="+0,5 °C", sub="LIMITE DO EL NIÑO", cor="#fff", corTexto="#fff", size=90)

# ============================================================ b07/b08: curvas
cena(Bs("b07") - 0.35, "curvas", t0=Bs("b07") - 0.35, refT=W("b07", "3", 0, 0), curvas={"1982": W("b07", "curvas", 0, 0.6), "1997": W("b07", "curvas", 0, 1.8), "2015": W("b07", "2015", 0, -0.6)})
cena(Bs("b08") - 0.35, "curvas", t0=Bs("b08") - 0.35, refT=Bs("b07"), curvas={"1982": 0, "1997": 0, "2015": 0, "2026": Bs("b08")}, contaDias=W("b08", "56", 0, -0.2) if True else 0, ponto=W("b08", "23", 0, 0.5))
# (nas curvas das cenas anteriores, tempos <= t0 mostram a linha já completa)
h("rotulo", Bs("b07"), Be("b08"), text="NIÑO 3.4 · 1 OUT–27 NOV · NOAA OISST")

# ============================================================ b09: boletim semanal
cena(Bs("b09") - 0.35, "barras", orient="h", titulo="BOLETIM SEMANAL NOAA/CPC · SEMANA MAIS ALTA DE CADA EVENTO (°C)", max=3.6, box=[330, 250, 1250, 560], items=[
    {"lab": "1997", "val": 2.3, "cor": "#7C899E", "t": W("b09", "1997", 0, -0.2)}, {"lab": "2015", "val": 3.0, "cor": "#3C5A86", "t": W("b09", "2015", 0, -0.2)}, {"lab": "2026", "val": 3.3, "cor": "#E4220F", "t": W("b09", "18", 0, 0.8)}],
     nota="2026: SEMANA DE 18 NOV · FONTE: NOAA/CPC")

# ============================================================ b10: as três réguas
cena(Bs("b10") - 0.35, "reguas", titulo="AS TRÊS RÉGUAS DO PACÍFICO", cards=[
    {"nome": "VALOR", "sub": "QUANTOS °C ACIMA DO NORMAL", "t": Bs("b10") - 0.3, "res": "+3,5 °C"},
    {"nome": "TAMANHO", "sub": "QUANTOS BRASIS DE ÁGUA QUENTE", "t": W("b10", "segunda", 0, -0.2), "res": "> BRASIL"},
    {"nome": "LUGAR", "sub": "ONDE A MANCHA ENCOSTA", "t": 1e9, "res": ""}])

# ============================================================ b11/b12: mancha ≥3 e ≥2 + contornos
cena(Bs("b11") - 0.35, "esc", K=[{"t": 0, "x": 4350, "y": YC + 40, "z": 0.7}, {"t": 12, "x": 3900, "y": YC + 30, "z": 0.7}], camadas=[{"k": "esc_m3", "t0": 0, "t1": 1e9, "fi": 0.01}], t1=Be("b11") + 0.7,
     br=[{"t": 0, "x": HOME[0], "y": HOME[1]}, {"t": 2.0, "x": HOME[0], "y": HOME[1]}, {"t": 7.0, "x": 3750, "y": YC + 50}])
h("aba", Bs("b11"), Bs("b11") + 4.5, text="2 · DO TAMANHO DE QUANTOS BRASIS")
h("rotulo", Bs("b11"), Be("b11"), text="MANCHA ≥ 3 °C · 27 NOV 2026 · MESMA ESCALA")
cena(Bs("b12") - 0.35, "esc", K=[{"t": 0, "x": 3500, "y": YC, "z": 0.66}, {"t": 18.5, "x": 3500, "y": YC, "z": 0.7}], camadas=[{"k": "esc_m2", "t0": Bs("b12"), "t1": 1e9, "fi": 1.0}, {"k": "esc_m3", "t0": 0, "t1": 1e9, "fi": 0.01}], t1=Be("b12") + 0.7,
     conts=[{"src": "2015", "t0": W("b12", "2015", 0, -0.2), "t1": 1e9, "cor": "#fff"}, {"src": "1997", "t0": W("b12", "1997", 0, -0.2), "t1": 1e9, "cor": "#FFD23F"}],
     br=[{"t": 0, "x": 3750, "y": YC + 50}, {"t": 1, "x": 3750, "y": YC + 50}], rot=[])
h("rotulo", Bs("b12"), Be("b12"), text="MANCHA ≥ 2 °C · 27 NOV · 2026 × 2015 × 1997")
h("contador", W("b12", "2026", 0, 1.2), Be("b12") + 0.6, x=420, y=900, de=0, para=22.7, dec=0, un="MI KM²", label="2026 · ≥ 2 °C", cor="#FF6A2A", size=84)
h("contador", W("b12", "2015", 0, 0.0), Be("b12") + 0.6, x=960, y=900, de=0, para=11.3, dec=0, un="MI KM²", label="2015 · MESMO DIA", cor="#FFFFFF", size=84)
h("contador", W("b12", "1997", 0, 0.0), Be("b12") + 0.6, x=1500, y=900, de=0, para=10.9, dec=0, un="MI KM²", label="1997 · MESMO DIA", cor="#FFD23F", size=84)
h("carimbo", W("b12", "dobro", 0, 0.0), Be("b12") + 0.8, x=960, y=330, text="O DOBRO", size=130)

# ============================================================ b13: nuvens / GOES
cena(Bs("b13") - 0.35, "foto", src="m8/goes.jpg", z=[1.05, 1.45], w=1920, h=1920, pan=[-260, -120])
h("rotulo", Bs("b13"), Be("b13"), text="PACÍFICO · SATÉLITE GOES-18 · NOAA")
h("texto", W("b13", "ar"), Be("b13"), x=960, y=140, text="ONDE O MAR ESQUENTA, O AR QUENTE E ÚMIDO SOBE", size=42, cor="#fff")

# ============================================================ b14–b16: encostou (bloco da costa)
cena(Bs("b14") - 0.35, "costa", t0=Bs("b14") - 0.35, t1=Be("b14") + 0.7, z=[1.0, 1.12], pan=[-80, 30])
h("aba", Bs("b14"), Bs("b14") + 4.5, text="3 · ENCOSTOU")
h("ficha", W("b14", "6", 0, -0.2), Be("b14") + 0.5, x=960, y=330, big="+6,5 °C", sub="COSTA · NIÑO 1+2 · DIA 27 NOV 2026", cor="#FF6A2A", corTexto="#FFD23F", size=160)
h("rotulo", Bs("b14"), Be("b14"), text="COSTA DO PERU E EQUADOR · 27 NOV 2026")
cena(Bs("b15") - 0.35, "foto", src="m8/peru_tc.jpg", z=[1.0, 1.25], w=1920, h=1920, pan=[0, -90])
h("rotulo", Bs("b15"), W("b15", "no", 1, 0) if False else W("b15", "1997", 0, -0.6), text="COSTA NORTE DO PERU · MODIS · NASA · 20 NOV 2026")
cena(W("b15", "1997", 0, -0.6), "costa", t0=W("b15", "1997", 0, -0.6), t1=Be("b16") + 0.7, z=[1.12, 1.0], pan=[60, 0], setasT=Bs("b16"),
     setas=[{"x": 700, "y": 760, "dx": 0, "dy": -200}, {"x": 900, "y": 820, "dx": 0, "dy": -230}, {"x": 1100, "y": 780, "dx": 0, "dy": -200}, {"x": 500, "y": 700, "dx": 0, "dy": -170}])
hud.append({"k": "painelbarras_dummy", "t0": 0, "t1": 0})
cenas[-1]["painel"] = [{"t0": W("b15", "1997", 0, -0.4), "t1": Be("b15") + 0.5, "titulo": "COSTA (NIÑO 1+2) · BOLETIM SEMANAL (°C)", "max": 6.0, "items": [
    {"lab": "1997", "val": 4.0, "cor": "#7C899E", "t": W("b15", "1997", 0, -0.2)}, {"lab": "2015", "val": 2.7, "cor": "#3C5A86", "t": W("b15", "2015", 0, -0.2)}, {"lab": "2026", "val": 5.7, "cor": "#E4220F", "t": Bs("b15") + 1.0}]}]
h("selo", W("b15", "peru", 0, 0), Be("b15") + 0.3, text="ALERTA DE EL NIÑO COSTEIRO · ENFEN (PERU)")
h("rotulo", W("b15", "1997", 0, -0.4), Be("b16"), text="PERU E EQUADOR · NOAA/CPC · 18 NOV")
h("texto", W("b16", "onde"), Be("b16"), x=960, y=140, text="ONDE O MAR ESQUENTA, O AR SOBE", size=56, font="anton", cor="#fff")

# ============================================================ b17: ar desce na Amazônia (mapa editorial)
cam17 = {"lon": -56, "lat": -12, "z": 0.34}
cena(Bs("b17") - 0.35, "br", base="br_ed", K=[{"t": 0, **cam17}, {"t": 18, "lon": -56, "lat": -12, "z": 0.37}],
     ufs=[{"uf": u, "t0": W("b17", "amazonia", 0, -0.5), "fill": "#FF8A1E", "fo": 0.5, "cor": "#FF8A1E", "w": 3} for u in ("AM", "PA", "RO", "AC", "RR")] +
         [{"uf": u, "t0": W("b17", "sul", 0, -0.2), "fill": "#2F7FD8", "fo": 0.55, "cor": "#7fb6ff", "w": 3} for u in ("PR", "SC", "RS")], brasil=True,
     setas=[{"lon": -64, "lat": -1, "ang": 90, "len": 150, "t0": W("b17", "desc") , "cor": "#FFD23F"}, {"lon": -58, "lat": -2, "ang": 90, "len": 150, "t0": W("b17", "desc", 0, 0.3), "cor": "#FFD23F"}, {"lon": -68, "lat": -3, "ang": 90, "len": 150, "t0": W("b17", "desc", 0, 0.6), "cor": "#FFD23F"}])
h("rotulo", Bs("b17"), Be("b17"), text="AR DESCE · MENOS NUVEM (AMAZÔNIA)")
h("cardvid", W("b17", "card", 0, -0.6), Be("b17") + 0.4)

# ============================================================ b18: botão + régua dupla
cena(Bs("b18") - 0.35, "pac", base="pac_anom", K=[{"t": 0, "lon": -145, "lat": 0, "z": 1.2}, {"t": 13, "lon": -145, "lat": 0, "z": 1.35}],
     ov=[{"k": "rect", "lon0": -170, "lat0": -5, "lon1": -120, "lat1": 5, "t0": 0, "t1": 1e9, "w": 7}])
h("botao", W("b18", "inscreve", 0, -0.2), W("b18", "inscreve", 0, 3.0))
h("texto", W("b18", "agora"), Be("b18"), x=960, y=860, text="DUAS RÉGUAS: A DO TERMÔMETRO E A RELATIVA", size=44, font="anton", cor="#fff")

# ============================================================ b19: régua relativa (pac_anom -> pac_relativo)
cena(Bs("b19") - 0.35, "pac", base="pac_anom", K=[{"t": 0, "lon": -150, "lat": 0, "z": 0.9}, {"t": 11, "lon": -150, "lat": 0, "z": 0.95}],
     ov=[{"k": "rect", "lon0": -170, "lat0": -5, "lon1": -120, "lat1": 5, "t0": 0, "t1": 1e9, "w": 7}])
cena(W("b19", "descont", 0, -0.2), "pac", base="pac_relativo", K=[{"t": 0, "lon": -150, "lat": 0, "z": 0.95}, {"t": 6, "lon": -150, "lat": 0, "z": 0.99}],
     ov=[{"k": "rect", "lon0": -170, "lat0": -5, "lon1": -120, "lat1": 5, "t0": 0, "t1": 1e9, "w": 7}])
h("aba", Bs("b19"), Bs("b19") + 4.5, text="4 · A OUTRA RÉGUA")
h("texto", Bs("b19") + 0.8, W("b19", "descont", 0, -0.3), x=960, y=210, text="ÍNDICE RELATIVO (RONI) · OFICIAL NA NOAA DESDE FEV/2026", size=40, cor="#fff")
h("ficha", W("b19", "descont", 0, 0.2), Be("b19") + 0.4, x=960, y=900, big="FAIXA − TRÓPICOS", sub="O OCEANO TROPICAL INTEIRO É DESCONTADO", cor="#fff", corTexto="#fff", size=80)

# ============================================================ b20/b21: RONI
cena(Bs("b20") - 0.35, "barras", orient="v", titulo="RONI · ÍNDICE RELATIVO · PICO TRIMESTRAL (°C) · NOAA/CPC", max=2.8, box=[300, 270, 1320, 560], items=[
    {"lab": "1982–83", "val": 2.40, "cor": "#A9AFBC", "t": W("b20", "1982", 0, -0.3)}, {"lab": "1997–98", "val": 2.28, "cor": "#7C899E", "t": W("b20", "1997", 0, -0.3)},
    {"lab": "2015–16", "val": 2.25, "cor": "#3C5A86", "t": W("b20", "quinze", 0, -0.3) if False else W("b20", "2015", 0, -0.3)}, {"lab": "2026 (AGO–OUT)", "val": 1.97, "cor": "#E4220F", "t": W("b20", "agosto", 0, 0.3)}],
     nota="2026: TRIMESTRE AGO–OUT")
h("selo", Bs("b20"), Be("b20"), text="NOAA/CPC · RONI")
cena(Bs("b21") - 0.35, "barras", orient="v", titulo="RONI · ÍNDICE RELATIVO · PICO TRIMESTRAL (°C) · NOAA/CPC", max=2.8, box=[200, 270, 980, 560], items=[
    {"lab": "1982–83", "val": 2.40, "cor": "#A9AFBC", "t": 0}, {"lab": "1997–98", "val": 2.28, "cor": "#7C899E", "t": 0}, {"lab": "2015–16", "val": 2.25, "cor": "#3C5A86", "t": 0}, {"lab": "2026", "val": 1.97, "cor": "#E4220F", "t": 0}],
     ref={"val": 2.5, "label": "2,5 · MAIOR DESDE 1950", "t": W("b21", "2", 0, 0.0)}, med={"val": 60, "t": W("b21", "60", 0, -0.2), "x": 1500, "y": 640, "label": "~60%", "sub": "CHANCE DE PASSAR DE 2,5 · OUT–JAN"},
     nota="CHANCE, NÃO CERTEZA · CPC, 12 NOV 2026")

# ============================================================ b22: Brasil de satélite + IMERG
cena(Bs("b22") - 0.35, "br", base="br", K=[{"t": 0, "lon": -54, "lat": -14, "z": 0.27}, {"t": 21, "lon": -54, "lat": -14, "z": 0.31}], brasil=True,
     imerg=[{"k": "BR", "t0": W("b22", "chuva", 1, -0.5), "t1": 1e9, "fi": 1.5}])
h("selo", Bs("b22"), W("b22", "mas"), text="BOM (AUSTRÁLIA) · RELATIVO AINDA < 1982–83")

# ============================================================ b23–b31: chuva medida (IMERG)
cena(Bs("b23") - 0.35, "br", base="br", K=[{"t": 0, "lon": -54, "lat": -14, "z": 0.30}, {"t": 14, "lon": -53, "lat": -16, "z": 0.34}], brasil=True, imerg=[{"k": "BR", "t0": 0, "t1": 1e9, "fi": 0.01}])
h("aba", Bs("b23"), Bs("b23") + 4.5, text="5 · O QUE JÁ CHEGOU AO BRASIL")
h("rotulo", Bs("b23"), Be("b23"), text="NASA · CHUVA MEDIDA POR SATÉLITE · 1 OUT–25 NOV 2026")
h("selo", Bs("b23") + 2, Be("b23"), text="GPM IMERG · NASA GES DISC")
CPR = {"lon": -52.0, "lat": -24.6, "z": 2.3}
cena(Bs("b24") - 0.35, "br", base="br", K=[{"t": 0, **CPR}, {"t": 13, "lon": -51.8, "lat": -24.7, "z": 2.7}], imerg=[{"k": "PR", "t0": 0, "t1": 1e9, "fi": 0.01}], ufs=[{"uf": "PR", "t0": 0, "cor": "#fff", "w": 5}])
h("rotulo", Bs("b24"), Be("b24"), text="PARANÁ · 1 OUT–25 NOV 2026")
h("contador", W("b24", "590", 0, 0.0), Be("b24") + 0.5, x=480, y=210, de=0, para=590, dec=0, un="MM", label="MÉDIA DO ESTADO · NORMAL: 323 MM", cor="#3FD8FF", size=100)
h("ficha", W("b24", "176", 0, 0.0) if False else Be("b24") - 2.6, Be("b24") + 0.5, x=1450, y=210, big="176%", sub="DO NORMAL", cor="#3FD8FF", corTexto="#fff", size=110)
cena(Bs("b25") - 0.35, "br", base="br", K=[{"t": 0, "lon": -52.2, "lat": -24.75, "z": 2.8}, {"t": 11, "lon": -52.1, "lat": -24.75, "z": 3.4}], imerg=[{"k": "PR", "t0": 0, "t1": 1e9, "fi": 0.01}],
     pinos=[{"lon": -52.55, "lat": -24.75, "t0": W("b25", "868", 0, -0.2), "t1": 1e9, "lon2": -51.76, "lat2": -24.76}])
h("ficha", W("b25", "868", 0, 0.0), Be("b25") + 0.4, x=960, y=240, big="868 MM", sub="EM 8 SEMANAS · CENTRO-SUL DO PARANÁ", cor="#3FD8FF", corTexto="#fff", size=130)
h("texto", W("b25", "80"), Be("b25") + 0.4, x=960, y=900, text="~80 KM ATÉ O VIVEIRO DE PITANGA ○", size=40, cor="#fff")
h("rotulo", Bs("b25"), Be("b25"), text="PARANÁ · CENTRO-SUL · 1 OUT–25 NOV 2026")
cena(Bs("b26") - 0.35, "foto", src="fotos/03-rio-marrom-sobre-rodovia-der.jpg", z=[1.08, 1.2], w=1920, pan=[-60, 0])
h("rotulo", Bs("b26"), Be("b26"), text="PARANÁ · 15 OUT 2026")
h("texto", W("b26", "solo"), Be("b26") + 0.3, x=960, y=900, text="SOLO ENCHARCADO = MAIS ENXURRADA", size=48, font="anton", cor="#fff")
CAM = {"lon": -64.5, "lat": -3.5, "z": 0.95}
cena(Bs("b27") - 0.35, "br", base="br", K=[{"t": 0, "lon": -60, "lat": -8, "z": 0.7}, {"t": 4, **CAM}, {"t": 14, "lon": -64, "lat": -3.5, "z": 1.1}], imerg=[{"k": "AM", "t0": 1.2, "t1": 1e9, "fi": 1.2}], ufs=[{"uf": "AM", "t0": 0, "cor": "#fff", "w": 5}])
h("rotulo", Bs("b27"), Be("b27"), text="AMAZONAS · 1 OUT–25 NOV 2026")
h("contador", W("b27", "211", 0, 0.0), Be("b27") + 0.4, x=480, y=210, de=0, para=211, dec=0, un="MM", label="NORMAL: 337 MM", cor="#FF8A1E", size=100)
h("ficha", W("b27", "62", 0, 0.0) if False else W("b27", "62", 0, 0.0), Be("b27") + 0.4, x=1450, y=210, big="62%", sub="FALTARAM ~4 DE CADA 10 LITROS", cor="#FF8A1E", corTexto="#fff", size=110)
cena(Bs("b28") - 0.35, "foto", src="m8/manaus.jpg", z=[1.0, 1.2], w=1920, h=1440, pan=[0, 0])
h("rotulo", Bs("b28"), W("b28", "faltou") , text="AMAZONAS · RIO NEGRO · SATÉLITE MODIS · NASA · 15 NOV 2026")
cena(W("b28", "faltou", 0, -0.3), "br", base="br", K=[{"t": 0, "lon": -64, "lat": -3.5, "z": 1.1}, {"t": 6, "lon": -63, "lat": -3.5, "z": 1.25}], imerg=[{"k": "AM", "t0": 0, "t1": 1e9, "fi": 0.01}], ufs=[{"uf": "AM", "t0": 0, "cor": "#fff", "w": 5}])
h("rotulo", W("b28", "faltou", 0, -0.3), Be("b28"), text="AMAZONAS · 1 OUT–25 NOV 2026")
cena(Bs("b29") - 0.35, "br", base="br", K=[{"t": 0, "lon": -53.4, "lat": -29.6, "z": 1.9}, {"t": 19, "lon": -53.4, "lat": -29.8, "z": 2.2}], imerg=[{"k": "RS", "t0": 0, "t1": 1e9, "fi": 0.01}], ufs=[{"uf": "RS", "t0": 0, "cor": "#fff", "w": 5}])
h("rotulo", Bs("b29"), Be("b29"), text="RIO GRANDE DO SUL · 1 OUT–25 NOV 2026")
h("texto", W("b29", "2023") , W("b29", "satelite", 0, -0.2), x=960, y=900, text="2023 · 2024 · MUITA GENTE ESPERAVA O ESTADO DEBAIXO D'ÁGUA DE NOVO", size=34, cor="#fff")
h("contador", W("b29", "268", 0, 0.0), Be("b29") + 0.4, x=480, y=210, de=0, para=268, dec=0, un="MM", label="NORMAL: 318 MM", cor="#FF8A1E", size=100)
h("ficha", W("b29", "78", 0, 0.0) if False else W("b29", "78", 0, 0.0), Be("b29") + 0.4, x=1450, y=210, big="78%", sub="ABAIXO DA MÉDIA", cor="#FF8A1E", corTexto="#fff", size=110)
cena(Bs("b30") - 0.35, "br", base="br", K=[{"t": 0, "lon": -52.5, "lat": -26.5, "z": 1.0}, {"t": 17, "lon": -52.5, "lat": -26.5, "z": 1.1}], imerg=[{"k": "PR", "t0": 0, "t1": 1e9, "fi": 0.01}, {"k": "RS", "t0": 0, "t1": 1e9, "fi": 0.01}], brasil=True)
h("rotulo", Bs("b30"), Be("b30"), text="SUL DO BRASIL · 1 OUT–25 NOV 2026")
h("texto", Bs("b30") + 0.5, W("b30", "ate", 0, -0.2), x=960, y=140, text="EL NIÑO MUDA AS CHANCES · NÃO DÁ ORDENS", size=52, font="anton", cor="#fff")
h("selo", W("b30", "imet", 0, -0.2), Be("b30"), text="INMET · NOV–JAN: SUL COM MAIS CHANCE DE CHUVA ACIMA")
C31 = {"lon": -54, "lat": -17.0, "z": 0.26}
cena(Bs("b31") - 0.35, "br", base="br", K=[{"t": 0, **C31}, {"t": 13, **C31}], imerg=[{"k": "BR", "t0": 0, "t1": 1e9, "fi": 0.01}], brasil=True)
for (lon, lat, big, cor, tx) in ((-52, -24.6, "176%", "#3FD8FF", W("b31", "azul")), (-64.5, -4, "62%", "#FF8A1E", W("b31", "laranja")), (-53.4, -29.6, "78%", "#FF8A1E", W("b31", "media", 0, 0.5))):
    x, y = scr_br(lon, lat, C31); y -= 40 if lat < -28 else 0; h("ficha", tx, Be("b31") + 0.4, x=x, y=y, big=big, cor=cor, corTexto="#fff", size=84)
h("rotulo", Bs("b31"), Be("b31"), text="BRASIL · CHUVA 1 OUT–25 NOV 2026 × MÉDIA 2001–2020")

# ============================================================ b32–b35
cena(Bs("b32") - 0.35, "timeline", t0=Bs("b32") - 0.35, medT=W("b32", "79", 0, -0.5))
h("aba", Bs("b32"), Bs("b32") + 4.5, text="6 · ATÉ FEVEREIRO")
h("selo", Bs("b32"), Be("b32"), text="NOAA/CPC · BOLETIM DE 12 NOV 2026")
cena(Bs("b33") - 0.35, "br", base="br_ed", K=[{"t": 0, "lon": -54, "lat": -14, "z": 0.33}, {"t": 17, "lon": -54, "lat": -14, "z": 0.36}], brasil=True,
     ufs=[{"uf": u, "t0": W("b33", "sul", 0, 0), "fill": "#2F7FD8", "fo": 0.6, "cor": "#7fb6ff", "w": 3} for u in ("PR", "SC", "RS", "SP", "MS")] +
         [{"uf": u, "t0": W("b33", "norte", 0, 0), "fill": "#FF8A1E", "fo": 0.6, "cor": "#ffb866", "w": 3} for u in ("AM", "PA", "RR", "AP", "AC", "RO", "MA", "PI")])
h("selo", Bs("b33"), Be("b33"), text="INMET · PAINEL EL NIÑO · 29 OUT 2026 · SIMPLIFICADO: ESTADOS CITADOS")
h("texto", Bs("b33") + 0.5, W("b33", "imet", 0, -0.3), x=960, y=140, text="AUSTRÁLIA: PICO EM DEZEMBRO OU JANEIRO", size=52, font="anton", cor="#fff")
cena(Bs("b34") - 0.35, "br", base="br_ed", K=[{"t": 0, "lon": -54, "lat": -14, "z": 0.36}, {"t": 9, "lon": -54, "lat": -14, "z": 0.38}], brasil=True,
     ufs=[{"uf": u, "t0": 0, "fill": "#E8505B", "fo": 0.5, "cor": "#ff9aa2", "w": 3} for u in ("AM", "PA", "RR", "AP", "AC", "RO", "MA", "PI", "CE", "RN", "PB", "PE", "AL", "SE", "BA", "MT", "TO", "GO", "DF", "MG", "ES", "RJ", "SP", "MS", "PR", "SC")])
h("texto", Bs("b34"), Be("b34"), x=960, y=130, text="TEMPERATURA ACIMA DO NORMAL EM QUASE TODO O PAÍS", size=48, font="anton", cor="#fff")
h("ficha", W("b34", "probabilidade", 0, -0.2), Be("b34") + 0.4, x=960, y=900, big="PROBABILIDADE", sub="AUMENTA A CHANCE · NÃO MARCA DIA NEM CIDADE", cor="#fff", corTexto="#fff", size=80)
cena(Bs("b35") - 0.35, "br", base="br", K=[{"t": 0, "lon": -62, "lat": -9, "z": 0.42}, {"t": 17, "lon": -62, "lat": -9, "z": 0.5}], ufs=[{"uf": u, "t0": 0, "cor": "#FFD23F", "w": 3} for u in ("AM", "PA", "RO", "AC", "RR", "MT")])
h("rotulo", Bs("b35"), Be("b35"), text="AMAZÔNIA · SECA RECORDE 2015–2016 · SCIENTIFIC REPORTS")
h("texto", W("b35", "pacifico", 0, 0.0), Be("b35") + 0.3, x=960, y=900, text="O PACÍFICO ESFRIA PRIMEIRO; O CHÃO DO BRASIL DEMORA MAIS", size=44, font="anton", cor="#fff")

# ============================================================ b36–b38: a resposta
cena(Bs("b36") - 0.35, "pac", base="pac_anom", K=[{"t": 0, "lon": -110, "lat": -5, "z": 0.86}, {"t": 17, "lon": -100, "lat": -5, "z": 0.9}],
     ov=[{"k": "brasil", "t0": 0, "t1": 1e9}, {"k": "rect", "lon0": -170, "lat0": -5, "lon1": -120, "lat1": 5, "t0": 0, "t1": 1e9, "w": 6}])
h("aba", Bs("b36"), Bs("b36") + 4.5, text="A RESPOSTA")
h("ficha", W("b36", "leitura", 0, 0.0), Be("b36") + 0.5, x=330, y=870, big="VALOR ✓", sub="ACIMA DE 1997 E 2015 DESDE OUTUBRO", cor="#FFD23F", corTexto="#fff", size=64, maxw=560)
h("ficha", W("b36", "mancha", 0, 0.0), Be("b36") + 0.5, x=960, y=870, big="TAMANHO ✓", sub="O DOBRO DA ÁREA (≥ 2 °C)", cor="#FFD23F", corTexto="#fff", size=64, maxw=560)
h("ficha", W("b36", "ponta", 0, 0.0), Be("b36") + 0.5, x=1590, y=870, big="LUGAR ✓", sub="COLADA NO PERU", cor="#FFD23F", corTexto="#fff", size=64, maxw=560)
cena(Bs("b37") - 0.35, "br", base="br", K=[{"t": 0, **C31}, {"t": 15, "lon": -54, "lat": -17.0, "z": 0.27}], imerg=[{"k": "BR", "t0": 0, "t1": 1e9, "fi": 0.01}], brasil=True)
h("ficha", Bs("b37") + 0.2, W("b37", "mas", 0, -0.2), x=960, y=900, big="RÉGUA RELATIVA: AINDA NÃO", sub="PODE PASSAR ATÉ JANEIRO", cor="#c7ccd6", corTexto="#fff", size=64, maxw=1100)
for (lon, lat, big, cor, tx) in ((-52, -24.6, "176%", "#3FD8FF", W("b37", "176", 0, -0.2)), (-64.5, -4, "62%", "#FF8A1E", W("b37", "amazonas", 0, 0.0)), (-53.4, -29.6, "RS: FORA", "#FF8A1E", W("b37", "grande", 0, 0.0))):
    x, y = scr_br(lon, lat, C31); y -= 40 if lat < -28 else 0; h("ficha", tx, Be("b37") + 0.4, x=x, y=y, big=big, cor=cor, corTexto="#fff", size=72 if big != "RS: FORA" else 48)
cena(Bs("b38") - 0.35, "esc", K=[{"t": 0, "x": 3500, "y": YC, "z": 0.66}, {"t": 15, "x": 3500, "y": YC, "z": 0.7}], camadas=[{"k": "esc_m2", "t0": 0, "t1": 1e9, "fi": 0.01}], t1=Be("b38") + 0.7,
     conts=[{"src": "2015", "t0": W("b38", "por", 0, 0.0), "t1": 1e9, "cor": "#fff", "dy": -115}, {"src": "2015", "t0": W("b38", "cabe", 0, -0.4), "t1": 1e9, "cor": "#FFD23F", "dy": 300}])
h("rotulo", Bs("b38"), Be("b38"), text="MANCHA ≥ 2 °C · 27 NOV · 2026 × 2015 (MESMO DIA)")
h("carimbo", W("b38", "cabe", 0, 0.0), Be("b38") + 0.8, x=960, y=300, text="CABE DUAS VEZES", size=110)
h("texto", W("b38", "por", 0, 0.0), W("b38", "cabe", 0, -0.4), x=960, y=190, text="CONTORNO DE 2015 (TRACEJADO)", size=40, cor="#fff")

# ============================================================ b39/b40
cena(Bs("b39") - 0.35, "cartao", tipo="celular", t0=Bs("b39") - 0.35)
cena(Bs("b40") - 0.35, "cartao", tipo="final", t0=Bs("b40") - 0.35)

# ---- abas de capítulo automáticas já em h(); fecha a última cena
cenas.sort(key=lambda c: c["t0"])
for i, c in enumerate(cenas): c["t1"] = round(cenas[i + 1]["t0"] if i + 1 < len(cenas) else DUR, 3)
hud[:] = [x for x in hud if x["k"] != "painelbarras_dummy"]
caps = []; ult = None
for b in bl:
    nome = b["cap"]
    if nome != ult: caps.append({"nome": nome, "t": BLK[b["id"]]["s"], "bloco": b["id"]}); ult = nome
anc = [{"t": c["t0"], "kind": c["kind"]} for c in cenas]
json.dump({"fps": 30, "duracao": DUR, "fim_fala": BLK["b40"]["e"], "cenas": cenas, "hud": hud, "capitulos": caps, "anc": anc}, open(A / "cues8.json", "w"), ensure_ascii=False, indent=0)
print(len(cenas), "cenas;", len(hud), "hud; duração", DUR)
