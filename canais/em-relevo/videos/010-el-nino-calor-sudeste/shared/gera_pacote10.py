# Em Relevo 010: legendas.srt + capítulos + entrega/pacote/youtube.txt (A/B/C = T1/T2/T3) + embalagem/variantes.json + FONTES-E-LICENCAS.md.
# Uso (raiz do repo): tools/.venv/bin/python <este arquivo> <duracao_em_s>
import json, sys, re
from pathlib import Path
A = Path(__file__).parent; R = A.parent
dur = float(sys.argv[1]) if len(sys.argv) > 1 else json.load(open(A / "cues10.json"))["duracao"]
tp = {b["id"]: b for b in json.load(open(A / "tempos.json"))["blocos"]}; bl = json.load(open(A / "blocos.json")); wh = json.load(open(A / "whisper.json"))
ts = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
def sr(t): h, r = divmod(t, 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"
cards = []
for b in bl:
    t0, t1 = tp[b["id"]]["s"], tp[b["id"]]["e"]
    ws = [w for w in wh if t0 - 0.05 <= w["s"] <= t1 + 0.05]; n = len(ws)
    txt = re.sub(r"\s*\|\s*", " ", b["tela"]).strip(); pal = txt.split()
    chunks, cur = [], []
    for p in pal:
        if sum(len(x) + 1 for x in cur) + len(p) > 80 and cur: chunks.append(cur); cur = []
        cur.append(p)
        if p.endswith((".", "?", "!")) and sum(len(x) + 1 for x in cur) > 40: chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    tot = len(pal); acc = 0
    for ch in chunks:
        i = min(n - 1, round(acc / tot * n)); acc += len(ch)
        cards.append([ws[i]["s"] if n else t0, " ".join(ch), t1])
out = []; fim_ant = 0
for i, (s, tx, t1) in enumerate(cards):
    prox = cards[i + 1][0] if i + 1 < len(cards) and cards[i + 1][0] > s else t1
    a = max(fim_ant + 0.01, s - 0.05); b = max(min(prox - 0.02, t1 + 0.2), a + 0.8); fim_ant = b
    lin = tx if len(tx) <= 42 else (lambda w: (lambda k: " ".join(w[:k]) + "\n" + " ".join(w[k:]))(min(range(1, len(w)), key=lambda k: abs(len(" ".join(w[:k])) - len(" ".join(w[k:]))))))(tx.split())
    out.append(f"{i+1}\n{sr(a)} --> {sr(b)}\n{lin}\n")
for d in ("out", "entrega/pacote", "qa", "embalagem"): (R / d).mkdir(parents=True, exist_ok=True)
open(R / "out/legendas.srt", "w").write("\n".join(out)); open(R / "entrega/legendas.srt", "w").write("\n".join(out))
caps = [(0.0, "Rondonópolis e São Paulo: dois termômetros"), (tp["b04"]["s"], "A pergunta"), (tp["b06"]["s"], "1 · A linha"), (tp["b10"]["s"], "2 · A faixa de chuva"),
        (tp["b15"]["s"], "3 · 2023 × 2026"), (tp["b21"]["s"], "4 · De que lado você está"), (tp["b28"]["s"], "5 · 44 verões"), (tp["b34"]["s"], "6 · O verão que começa"), (tp["b37"]["s"], "A resposta")]
caps_txt = "\n".join(f"{ts(t)} {n}" for t, n in caps)
json.dump([{"t": round(t, 2), "nome": n} for t, n in caps], open(R / "qa/capitulos.json", "w"), ensure_ascii=False, indent=1)
M = round(dur / 60)
vs = json.load(open(R / "embalagem/variantes.json"))
bloco = "TESTAR E COMPARAR (3 pares título + thumb; \"Testar e comparar\" do Studio)\n" + "\n".join(f"{v['letra']}. {v['titulo']}\n   padrão do título: {v['padrao_titulo']}\n   thumb-{v['letra']}.jpg · padrão da thumb: {v['padrao_thumb']} · {v['thumb_conceito']}" for v in vs)
cta = "Se você gosta de ver o clima do Brasil medido no mapa, se inscreva no Em Relevo, curta e mande este vídeo para quem mora em São Paulo, Goiânia ou Cuiabá. Para entender o caminho do Pacífico até a chuva, veja o vídeo do El Niño no canal: https://youtu.be/1BDzrSF9Xic"
desc = f"""{cta}

Nesta primavera, o El Niño mais forte em décadas não esquentou o Sudeste por igual: em São Paulo, setembro teve a chuva mais forte desde 1943 e a máxima da capital ficou abaixo do normal, enquanto Goiânia, Palmas e Brasília tiveram calor acima da média. Neste vídeo, o mapa de temperatura (NOAA CPC) e o mapa de chuva (NASA GPM IMERG) mostram a faixa de chuva que parou sobre São Paulo, a comparação com 2023, e 44 verões em sete capitais mostram o que costuma vir depois: em média o dobro de dias de calor nos verões de El Niño forte, com dois finais, 1983 (fresco) e 2024 (recorde). É medida e probabilidade, não certeza: o El Niño muda as chances, não dá ordens.

CAPÍTULOS
{caps_txt}

FONTES
NOAA PSL: CPC Global Unified Temperature (Tmax, anomalia set–nov/2026, set–nov/2023 e set–nov/2015 × 1991–2020) e OISST v2.1 (Niño 3.4 em 03/12/2026) · NASA GPM IMERG V07 (GES DISC): chuva por satélite, set–nov/2026 e 2023 × média 2001–2020 · ERA5 (Copernicus/ECMWF) via Open-Meteo Archive API: chuva e temperatura máxima por capital, 44 verões (dez/1982 a fev/2025), dias acima do percentil 90 local · INMET (chuva de setembro de 2026, 37,7 °C em 13/11/2023, prognóstico) · Painel El Niño nº 6 (INMET e parceiros) · CGE/Prefeitura de São Paulo e Climatempo (série de chuva da capital) · Grimm (2003), Grimm, Barros & Doyle (2000) e Kousky et al. (1984) sobre El Niño e chuva na América do Sul · NOAA GOES-19 (imagens de satélite, 26/11–05/12/2026) · Limites estaduais IBGE.

CRÉDITOS DAS IMAGENS (cortadas e redimensionadas, sem outra alteração)
- Brasília, 30/08/2026: Fabio Rodrigues-Pozzebom / Agência Brasil, CC BY 3.0 BR.
- São Paulo, setembro de 2026: Paulo Pinto / Agência Brasil, CC BY 3.0 BR.
- Onda de calor em Piracicaba (SP), 13/11/2023: Erik dos Santos, CC0 (Wikimedia Commons).
- Céu de onda de calor em Coronel Fabriciano (MG), 14/11/2023 (thumbnail C): HVL, CC BY 4.0 (Wikimedia Commons).
- Imagens de satélite: NOAA GOES-19 (domínio público). Mapas: dados NOAA, NASA e ERA5/Copernicus citados acima.

MÚSICA E EFEITOS
Kevin MacLeod (incompetech.com): "Echoes of Time", "Ossuary 6 - Air" e "Frozen Star", licença Creative Commons BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Efeitos sonoros sintetizados.
"""
tags = "Super El Niño, El Niño 2026, calor no Brasil, verão 2027, previsão do verão, São Paulo chuva, onda de calor, Goiânia calor, Cuiabá calor, faixa de chuva, NASA IMERG, NOAA, INMET, Painel El Niño, clima do Brasil, temperatura máxima, El Niño 1983"
check = """CHECKLIST DE PUBLICAÇÃO (para o Rodrigo; fora da descrição)
- Studio → Atributos → "Uso de IA" = Sim (voz sintética); não é para crianças; idioma português (Brasil); legendas: legendas.srt (gerada do texto de tela; confira a sincronia no Studio).
- "Testar e comparar": 3 thumbs (A/B/C) + 3 títulos pareados (bloco no topo); mp4 1080p. Depois do resultado, avise qual venceu.
- Upload manual; janela sugerida: dom ou seg (decisão do Rodrigo). Card/tela final: vídeo 008 (1BDzrSF9Xic); sem próximo vídeo.
- Niño 3.4 de 03/12 fica com a data na fala; o verão (dez–fev) é probabilidade do Painel El Niño nº 6, não certeza.
- Thumb C usa foto de Coronel Fabriciano (HVL, CC BY 4.0): crédito na descrição. Fotos do vídeo: Agência Brasil (CC BY 3.0 BR) e Piracicaba (CC0).
- Descrição e tags sem "morte/morreu/vítimas".
"""
txt = bloco + f"\n\nTÍTULO PRINCIPAL (A): {vs[0]['titulo']}\n\nDESCRIÇÃO\n{desc}\nTAGS\n{tags}\n\nCATEGORIA: Educação (27)\nIdioma: português (Brasil)\nDuração: {ts(dur)} (~{M} min)\n\n{check}"
(R / "out/youtube.txt").write_text(txt); (R / "entrega/pacote/youtube.txt").write_text(txt)
(R / "FONTES-E-LICENCAS.md").write_text("# Fontes e licenças: Em Relevo 010\n\nVer CRÉDITOS/FONTES em `entrega/pacote/youtube.txt` e `SOURCES.md`.\nFotos: Agência Brasil (Fabio Rodrigues-Pozzebom; Paulo Pinto), CC BY 3.0 BR; Piracicaba (Erik dos Santos, CC0) e Coronel Fabriciano (HVL, CC BY 4.0) via Commons; GOES-19 NOAA (domínio público). Dados: NOAA CPC/OISST, NASA IMERG, ERA5 (CC BY 4.0). Música Kevin MacLeod (CC BY 4.0).\n")
print(len(out), "legendas;"); print(caps_txt)
