# Em Relevo 011: legendas.srt + capítulos + entrega/pacote/youtube.txt (A/C = T1/T3; B reprovada no crivo) + embalagem/variantes.json + FONTES-E-LICENCAS.md.
# Uso (raiz do repo): tools/.venv/bin/python <este arquivo> <duracao_em_s>
import json, sys, re
from pathlib import Path
A = Path(__file__).parent; R = A.parent
dur = float(sys.argv[1]) if len(sys.argv) > 1 else json.load(open(A / "cues11.json"))["duracao"]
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
caps = [(0.0, "Porto Alegre, 2023"), (tp["b05"]["s"], "1 · O termômetro antigo"), (tp["b09"]["s"], "2 · Três primaveras no Sul"), (tp["b16"]["s"], "3 · A régua da NOAA"), (tp["b20"]["s"], "4 · O piso dos trópicos"),
        (tp["b25"]["s"], "5 · Super?"), (tp["b28"]["s"], "6 · O que o número não diz"), (tp["b33"]["s"], "A resposta")]
caps_txt = "\n".join(f"{ts(t)} {n}" for t, n in caps)
json.dump([{"t": round(t, 2), "nome": n} for t, n in caps], open(R / "qa/capitulos.json", "w"), ensure_ascii=False, indent=1)
M = round(dur / 60)
vs = json.load(open(R / "embalagem/variantes.json"))
bloco = "TESTAR E COMPARAR (2 pares título + thumb; \"Testar e comparar\" do Studio; o par B foi reprovado no crivo r3)\n" + "\n".join(f"{v['letra']}. {v['titulo']}\n   padrão do título: {v['padrao_titulo']}\n   thumb-{v['letra']}.jpg · padrão da thumb: {v['padrao_thumb']} · {v['thumb_conceito']}" for v in vs)
cta = "Se você gosta de ver o clima do Brasil medido no mapa, se inscreva no Em Relevo, curta e mande este vídeo para quem ouviu que este El Niño ia ser o maior de todos. Veja também: o Pacífico que passou 1997 e 2015 (https://youtu.be/1BDzrSF9Xic) e o calor que parou antes de São Paulo (https://youtu.be/jvu9nGBS6P0)."
desc = f"""{cta}

O El Niño de 2026 é o maior desde 1950 pela régua tradicional da NOAA (ONI, 2,73) e, pela régua oficial desde fevereiro (RONI), ainda não é o maior (2,15 contra 2,40 de 1982-83). Neste vídeo: as duas réguas, o piso dos trópicos (o aquecimento de fundo que a régua nova desconta), o que o boletim da NOAA diz (e não diz) e o que o mapa de chuva mostra no Sul: o Rio Grande do Sul com 81% da chuva normal em out–nov, contra 194% em 2023 com um El Niño mais fraco. Probabilidades e números têm fonte e data; o El Niño muda as chances, não garante o resultado.

CAPÍTULOS
{caps_txt}

FONTES
NOAA CPC: ONI e RONI (séries), boletim ENSO Diagnostic Discussion de 12/11/2026, Public Information Statement 26-05 (NWS, 13/01/2026) · NOAA NCEI/PSL: OISST v2.1 (Niño 3.4 e faixa 20°S–20°N, cálculo nosso do piso dos trópicos) · NASA GPM IMERG V07 (GES DISC): chuva out–nov 2015, 2023 e 2026 × média 2001–2020 (cálculo nosso) · NASA GIBS: Blue Marble · Bureau of Meteorology (Austrália) · Painel El Niño nº 6 (INMET e parceiros) · van Oldenborgh et al. (2021, Environmental Research Letters); L'Heureux et al. (2024, Journal of Climate) · IBGE (malhas).

CRÉDITOS DAS IMAGENS (cortadas e redimensionadas, sem outra alteração)
- Porto Alegre e Baixo Jacuí, 20/11/2023: European Union, Copernicus Sentinel-2 imagery (Wikimedia Commons, Attribution).
- Boias do Pacífico: NOAA Photo Library (domínio público; Wea04312, CC BY 2.0 NOAA).
- Pitanga (PR), 05/11/2026: AEN-PR (Agência Estadual de Notícias), CC0.
- Mapas: dados NOAA e NASA citados acima.

MÚSICA E EFEITOS
Kevin MacLeod (incompetech.com): "Echoes of Time", "Ossuary 6 - Air" e "Frozen Star", licença Creative Commons BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Efeitos sonoros sintetizados.
"""
tags = "Super El Niño, El Niño 2026, El Niño maior da história, RONI, ONI, NOAA, régua do El Niño, chuva no Rio Grande do Sul, chuva no Sul, primavera chuvosa, NASA IMERG, Painel El Niño, clima do Brasil, verão 2027"
check = """CHECKLIST DE PUBLICAÇÃO (para o Rodrigo; fora da descrição)
- Studio → Atributos → "Uso de IA" = Sim (voz sintética); não é para crianças; idioma português (Brasil); legendas: legendas.srt (do texto de tela; confira a sincronia).
- "Testar e comparar": 2 thumbs (A e C) + 2 títulos pareados (bloco no topo). Depois do resultado, avise qual venceu.
- Upload manual; janela sugerida: sex 11/12 ou sáb 12/12. Tela final já traz os vídeos 008 e 010.
- O boletim da NOAA de 10/12/2026 sai depois da voz: se mudar o 79% ou o ~60% (b25, b26, b33), avise antes de publicar. Niño 3.4 de 01/12 (3,80) ainda era o pico até 07/12.
- Fotos reais: só Sentinel-2 (Copernicus), boia NOAA e Pitanga (AEN, CC0). Foto de chão de Porto Alegre 2023 e do Amazonas 2026 não foram usadas (sem licença conferida).
"""
txt = bloco + f"\n\nTÍTULO PRINCIPAL (A): {vs[0]['titulo']}\n\nDESCRIÇÃO\n{desc}\nTAGS\n{tags}\n\nCATEGORIA: Educação (27)\nIdioma: português (Brasil)\nDuração: {ts(dur)} (~{M} min)\n\n{check}"
(R / "out/youtube.txt").write_text(txt); (R / "entrega/pacote/youtube.txt").write_text(txt)
(R / "FONTES-E-LICENCAS.md").write_text("# Fontes e licenças: Em Relevo 011\n\nVer CRÉDITOS/FONTES em `entrega/pacote/youtube.txt` e `SOURCES.md`.\nImagens: Copernicus Sentinel-2 (Commons, Attribution), NOAA Photo Library, AEN-PR (CC0). Dados: NOAA CPC/OISST, NASA IMERG/GIBS. Música Kevin MacLeod (CC BY 4.0).\n")
print(len(out), "legendas;"); print(caps_txt)
