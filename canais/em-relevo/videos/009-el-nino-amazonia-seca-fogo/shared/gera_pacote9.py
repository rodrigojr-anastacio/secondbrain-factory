# Em Relevo 009: legendas.srt + capítulos + entrega/pacote/youtube.txt (pares A/B/C = T1/T2/T3) + embalagem/variantes.json + FONTES-E-LICENCAS.md.
# Uso (raiz do repo): tools/.venv/bin/python <este arquivo> <duracao_do_video_em_s>
import json, sys, re
from pathlib import Path
A = Path(__file__).parent; R = A.parent
dur = float(sys.argv[1]) if len(sys.argv) > 1 else json.load(open(A / "cues9.json"))["duracao"]
tp = {b["id"]: b for b in json.load(open(A / "tempos.json"))["blocos"]}; bl = json.load(open(A / "blocos.json")); wh = json.load(open(A / "whisper.json"))
ts = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
def sr(t): h, r = divmod(t, 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"
# ---- SRT: texto de tela (com dígitos e acentos) cortado em trechos ≤ 80 caracteres; tempo pelas palavras do Whisper do bloco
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
(R / "out").mkdir(exist_ok=True); (R / "entrega/pacote").mkdir(parents=True, exist_ok=True); (R / "qa").mkdir(exist_ok=True)
open(R / "out/legendas.srt", "w").write("\n".join(out)); open(R / "entrega/legendas.srt", "w").write("\n".join(out))
# ---- capítulos
caps = [(0.0, "Boa Vista, 26 de novembro: o rio e o fogo"), (tp["b04"]["s"], "A pergunta: por que o fogo subiu para o norte"), (tp["b05"]["s"], "1 · O mapa de novembro"), (tp["b10"]["s"], "2 · O fogo que muda de endereço"),
        (tp["b16"]["s"], "3 · Pará e Amapá"), (tp["b23"]["s"], "4 · Acima do Equador"), (tp["b31"]["s"], "5 · O pico do fogo"), (tp["b36"]["s"], "6 · A chuva que falta"), (tp["b38"]["s"], "A resposta")]
caps_txt = "\n".join(f"{ts(t)} {n}" for t, n in caps)
json.dump([{"t": round(t, 2), "nome": n} for t, n in caps], open(R / "qa/capitulos.json", "w"), ensure_ascii=False, indent=1)
# ---- pacote
M = round(dur / 60)
titulos = [("A", "Super El Niño: por que o fogo da Amazônia subiu para o norte", "Super El Niño: por que [lugar] [anomalia]", "mapa-lugar", "focos reais do INPE de nov/2026 em brasa no norte da Amazônia, satélite claro, UFs contornadas, linha do Equador + \"EM NOVEMBRO?\""),
           ("B", "O rio de Roraima que secou antes do pico do fogo", "O/A [coisa concreta] que [faz algo]", "antes-depois", "rio Branco em Boa Vista no satélite (NASA HLS) com a água medida (OPERA DSWx-HLS) em ciano: cheia larga em 18/06 × canal estreito entre bancos de areia em 25/11/2026; rótulos JUNHO / NOVEMBRO"),
           ("C", "Super El Niño: o fogo no norte da Amazônia pode ir até março", "Super El Niño + lugar + marco de tempo", "documento-evidencia", "uma frente de fogo em brasa com fumaça branca em Roraima, Sentinel-2 de perto (22/02/2024, CC BY 2.0) + \"RORAIMA\" e selo \"FEV 2024\"")]
bloco = "TESTAR E COMPARAR (3 pares título + thumb; \"Testar e comparar\" do Studio)\n" + "\n".join(f"{k}. {t}\n   padrão do título: {pt}\n   thumb-{k}.jpg · padrão da thumb: {pth} · {cn}" for k, t, pt, pth, cn in titulos)
cta = "Se você gosta de ver o clima do Brasil medido no mapa, se inscreva no Em Relevo, curta e mande este vídeo para quem mora em Roraima, no Amapá ou no Pará. Para entender o caminho do Pacífico até a chuva, veja o vídeo do El Niño no canal: https://youtu.be/FeSLzHvlkbo"
desc = f"""{cta}

Em novembro de 2026, o satélite de referência do INPE contou 21.638 focos de fogo na Amazônia, o segundo maior novembro desde 2003, e 12.587 deles ficaram acima da linha de Manaus (3°S), o maior número desde 2003. Pará, Amapá e Roraima bateram recorde de focos, enquanto Mato Grosso e Rondônia ficaram bem abaixo da média. Neste vídeo, o mapa mostra como o Super El Niño empurrou a seca e o fogo para o norte, o que o satélite de chuva da NASA mediu e por que, acima do Equador, em Roraima, o pico do fogo costuma vir de janeiro a março. É medida e probabilidade, não certeza: o El Niño muda as chances, não dá ordens.

CAPÍTULOS
{caps_txt}

FONTES
INPE, Programa Queimadas (dados abertos): focos de calor do satélite de referência (AQUA_M-T), bioma Amazônia, 2003–2026, cálculo próprio de médias, razões e totais · NASA GPM IMERG (GES DISC): chuva por satélite, out–nov/2026 × média · NASA GIBS: Blue Marble, HLS (Harmonized Landsat Sentinel-2) e OPERA DSWx-HLS (NASA/JPL, água em superfície; thumbnail B) · Copernicus Sentinel-2 L2A (ESA, via Earth Search/AWS): rio Branco em Boa Vista em 18/06 e 25/11/2026 · NASA Earth Observatory: Landsat 9 (23/02/2024) e MODIS (12/10/2026) · NASA MODIS Aqua (24/11/2026) · NOAA OISST v2.1 (NCEI/PSL): Niño 3.4 em 28/11/2026 · Governo de Roraima / Defesa Civil / Femarh (régua do rio Branco, focos e proibição de queimadas, nota de 27/11/2026) · Embrapa Roraima (chuva de outubro) · Serviço Geológico do Brasil / ANA (boletim de monitoramento, rio Negro em 1/12/2026) · INMET (prognóstico e probabilidade de El Niño, 1/12/2026) · Barbosa & Fearnside (1999), incêndios de 1997–98 em Roraima, INPA · Fonseca et al. (2017), fogo em Roraima após o El Niño de 2015–2016 · Limites estaduais IBGE; países Natural Earth.

CRÉDITOS DAS IMAGENS (cortadas e redimensionadas, sem outra alteração)
- Imagem do Sentinel-2 (22/02/2024): contém dados modificados do Copernicus Sentinel [2024], processados por Pierre Markuse (CC BY 2.0, via Wikimedia Commons).
- Imagens do rio Branco em Boa Vista (18/06 e 25/11/2026): contém dados modificados do Copernicus Sentinel [2026].
- Marco Zero do Equador, Macapá (20/03/2023): Albenir Sousa / Governo do Estado do Amapá (GEA), CC BY 3.0 (Wikimedia Commons).
- Lavrado em Roraima: Maissa Queiroz, CC BY 4.0 (Wikimedia Commons).
- Imagens de satélite: NASA (domínio público) e NOAA (domínio público). Na thumbnail B, a água em ciano é a medição NASA/JPL OPERA sobre a imagem HLS.
- Mapas: dados INPE, NASA e NOAA acima; as manchas de 1997–98 e de risco para 2027 são representações, não contornos oficiais.

MÚSICA E EFEITOS
Kevin MacLeod (incompetech.com): "Echoes of Time", "Ossuary 6 - Air" e "Frozen Star", licença Creative Commons BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Efeitos sonoros sintetizados.
"""
tags = "Super El Niño, El Niño 2026, fogo na Amazônia, queimadas Amazônia, focos de calor INPE, Roraima, rio Branco seca, Boa Vista, Pará queimadas, Amapá, Equador, Amazônia seca, NASA, satélite, clima do Brasil, previsão El Niño, queimadas 2027"
check = """CHECKLIST DE PUBLICAÇÃO (para o Rodrigo; fora da descrição)
- Studio → Atributos → "Uso de IA" = Sim (voz sintética); não é para crianças; idioma português (Brasil); legendas: legendas.srt (gerada do texto de tela; confira a sincronia no Studio).
- "Testar e comparar": 3 thumbs (A/B/C) + 3 títulos pareados (bloco no topo); mp4 1080p. Depois do resultado, avise qual venceu.
- Upload manual; janela sugerida: ver planejamento da noite (decisão do Rodrigo). Card/tela final para o vídeo 002 (FeSLzHvlkbo); sem próximo vídeo.
- Os números são INPE (satélite de referência, série 2003–2026) com corte em novembro; Niño 3.4 de 28/11 e rio Negro de 1/12 ficam com a data na fala. Focos de dezembro não entram.
- Fotos reais: Marco Zero (CC BY 3.0, GEA) e lavrado (CC BY 4.0): crédito na descrição. Sem foto do rio Branco seco em Boa Vista (licença não confirmada): o gancho usa o Sentinel-2 de 25/11 (troca do HLS em 03/12, `ajuste-satelite/AUDITORIA.md`); sem foto de queimada no Pará (plano B: MODIS).
- Manchas de 1997–98 e de risco para 2027 têm selo REPRESENTAÇÃO / previsão NASA; terras indígenas só como área aproximada, sem foto.
- Descrição e tags sem "morte/morreu/vítimas".
"""
txt = bloco + f"\n\nTÍTULO PRINCIPAL (A): {titulos[0][1]}\n\nDESCRIÇÃO\n{desc}\nTAGS\n{tags}\n\nCATEGORIA: Educação (27)\nIdioma: português (Brasil)\nDuração: {ts(dur)} (~{M} min)\n\n{check}"
(R / "out/youtube.txt").write_text(txt); (R / "entrega/pacote/youtube.txt").write_text(txt)
vs = [{"letra": k, "titulo": t, "padrao_titulo": pt, "padrao_thumb": pth, "thumb_conceito": cn, "thumb_texto": {"A": "EM NOVEMBRO?", "B": "JUNHO / NOVEMBRO", "C": "RORAIMA"}[k], "thumb_arquivo": f"entrega/thumb-{k}.jpg"} for k, t, pt, pth, cn in titulos]
json.dump(vs, open(R / "embalagem/variantes.json", "w"), ensure_ascii=False, indent=1)
(R / "FONTES-E-LICENCAS.md").write_text("# Fontes e licenças: Em Relevo 009\n\nVer a seção CRÉDITOS/FONTES de `entrega/pacote/youtube.txt`, `SOURCES.md`.\nFotos: Marco Zero (Albenir Sousa/GEA, CC BY 3.0, Commons) e lavrado (Maissa Queiroz, CC BY 4.0, Commons) em `dl/fotos/`; satélite NASA/NOAA/Copernicus (Sentinel-2 por Pierre Markuse, CC BY 2.0) em `dl/fotos-candidatas/`.
Ajuste de 03/12/2026 (`ajuste-satelite/AUDITORIA.md`): rio Branco em Boa Vista = Copernicus Sentinel-2 L2A de 18/06 e 25/11/2026 (Earth Search/AWS; "contém dados modificados do Copernicus Sentinel [2026]"); MODIS Aqua 24/11/2026 pedido ao NASA GIBS na resolução nativa (domínio público); detalhe do mapa-base no Norte = NASA GIBS Blue Marble (domínio público). Sem Google/Esri/Planet.\nDados: INPE Queimadas (`dados/`), NASA IMERG, NOAA OISST; música Kevin MacLeod (CC BY 4.0).\n")
print(len(out), "legendas;"); print(caps_txt)
