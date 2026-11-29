# Em Relevo 008: legendas.srt + capítulos + entrega/pacote/youtube.txt (pares A/B/C = T1/T2/T3) + embalagem/variantes.json + FONTES-E-LICENCAS.md.
# Uso (raiz do repo): tools/.venv/bin/python <este arquivo> <duracao_do_video_em_s>
import json, sys, re
from pathlib import Path
A = Path(__file__).parent; R = A.parent
dur = float(sys.argv[1]) if len(sys.argv) > 1 else json.load(open(A / "cues8.json"))["duracao"]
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
(R / "out").mkdir(exist_ok=True); (R / "entrega/pacote").mkdir(parents=True, exist_ok=True)
open(R / "out/legendas.srt", "w").write("\n".join(out)); open(R / "entrega/legendas.srt", "w").write("\n".join(out))
# ---- capítulos
caps = [(0.0, "A chuva em Pitanga e o Pacífico a 10 mil km"), (tp["b03"]["s"], "A pergunta: o que o Pacífico já faz com o Brasil"), (tp["b06"]["s"], "1 · O termômetro do Pacífico"), (tp["b11"]["s"], "2 · Do tamanho de quantos Brasis"),
        (tp["b14"]["s"], "3 · Encostou"), (tp["b19"]["s"], "4 · A outra régua"), (tp["b23"]["s"], "5 · O que já chegou ao Brasil"), (tp["b32"]["s"], "6 · Até fevereiro"), (tp["b36"]["s"], "A resposta")]
caps_txt = "\n".join(f"{ts(t)} {n}" for t, n in caps)
json.dump([{"t": round(t, 2), "nome": n} for t, n in caps], open(R / "qa/capitulos.json", "w"), ensure_ascii=False, indent=1)
# ---- pacote
M = round(dur / 60)
titulos = [("A", "O Pacífico passou 1997 e 2015: o que o Super El Niño já faz com o Brasil", "Lugar como sujeito + ultrapassagem com marco de tempo + consequência para o Brasil", "mapa-lugar", "costa do Peru e Andes de perto em satélite, a água real (OISST de 27/11) em brasa colada na cordilheira + \"ENCOSTOU\""),
           ("B", "A mancha de mar quente do Super El Niño que já é maior que o Brasil", "O/A [coisa concreta] que [faz algo]", "conflito-xvy", "mancha real ≥ 3 °C (27/11) × Brasil de satélite na mesma escala, fundo claro + \"E NO BRASIL?\""),
           ("C", "Super El Niño: do Pacífico ao Paraná, o que já mudou na chuva", "Super El Niño + trajeto Pacífico → estado + consequência", "cena-acao", "foto aérea real (IAT/AEN, CC0) da cheia em Pitanga (PR), 05/11/2026, sem pessoas + rótulo \"PARANÁ\"")]
bloco = "TESTAR E COMPARAR (3 pares título + thumb; \"Testar e comparar\" do Studio)\n" + "\n".join(f"{k}. {t}\n   padrão do título: {pt}\n   thumb-{k}.jpg · padrão da thumb: {pth} · {cn}" for k, t, pt, pth, cn in titulos)
cta = "Se você gosta de ver o clima do Brasil medido no mapa, se inscreva no Em Relevo, curta e mande este vídeo para quem mora no Paraná, em Santa Catarina ou no Amazonas. Para entender o caminho do Pacífico até a chuva, veja o vídeo do El Niño no canal: https://youtu.be/FeSLzHvlkbo"
desc = f"""{cta}

No dia 27 de novembro de 2026, o termômetro tradicional da NOAA marcou 3,5 °C acima do normal no Pacífico equatorial, mais que o pico de 1982, 1997 e 2015 no mesmo trecho. Neste vídeo, a gente mede o Super El Niño no dado de satélite em três réguas (valor, tamanho e lugar), olha o índice relativo oficial da NOAA e mostra, no mapa de chuva da NASA, o que já chegou ao Paraná, ao Amazonas e ao Rio Grande do Sul, e o que as agências esperam até fevereiro. É medida, não previsão: o El Niño muda as chances, não dá ordens.

CAPÍTULOS
{caps_txt}

FONTES
NOAA OISST v2.1 (NCEI / PSL): anomalia diária de temperatura da superfície do mar, base 1991–2020, cálculo próprio de áreas e médias · NOAA/CPC (boletim semanal do ENSO, 12/11 e 18/11/2026; índice relativo RONI) · NASA GPM IMERG (GES DISC): chuva por satélite de 1/10 a 25/11/2026 × média 2001–2020 · ENFEN (Peru): alerta de El Niño costeiro · Bureau of Meteorology (Austrália): atualização do ENSO · INMET: painel El Niño de 29/10/2026 · Jiménez-Muñoz et al. (2016), "Record-breaking warming and extreme drought in the Amazon rainforest during the course of El Niño 2015–2016", Scientific Reports · Defesa Civil (alertas por SMS: CEP para 40199).

CRÉDITOS DAS IMAGENS (cortadas e redimensionadas, sem outra alteração)
- Foto da cheia no viveiro de Pitanga (05/11/2026): IAT / Agência Estadual de Notícias do Paraná (CC0).
- Foto de rodovia alagada (15/10/2026): DER-PR / Agência Estadual de Notícias do Paraná (CC0).
- Imagens de satélite: NASA GIBS (Blue Marble e MODIS Terra, domínio público); NOAA/NESDIS GOES-18 GeoColor (domínio público).
- Mapas: dados NOAA e NASA acima; limites de países Natural Earth e de estados IBGE. Cores dos mapas e esquemas de linha do tempo são ilustrativos.

MÚSICA E EFEITOS
Kevin MacLeod (incompetech.com): "Echoes of Time", "Ossuary 6 - Air" e "Frozen Star", licença Creative Commons BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Efeitos sonoros sintetizados.
"""
tags = "Super El Niño, El Niño 2026, El Niño Brasil, Pacífico mais quente, mancha de mar quente, El Niño 1997, El Niño 2015, chuva no Paraná, chuva no Brasil, Amazonas seca, Rio Grande do Sul chuva, NOAA, NASA, satélite de chuva, clima do Brasil, previsão El Niño, Defesa Civil alerta 40199"
check = """CHECKLIST DE PUBLICAÇÃO (para o Rodrigo; fora da descrição)
- Studio → Atributos → "Uso de IA" = Sim (voz sintética); não é para crianças; idioma português (Brasil); legendas: legendas.srt (gerada do texto de tela; confira a sincronia no Studio).
- "Testar e comparar": 3 thumbs (A/B/C) + 3 títulos pareados (bloco no topo); mp4 1080p. Depois do resultado, avise qual venceu.
- Upload manual; janela sugerida: dom ou seg (produzido na noite de 28/11; decisão do Rodrigo). Card/tela final para o vídeo 002 (FeSLzHvlkbo); sem próximo vídeo.
- Números da noite (OISST até 27/11, IMERG até 25/11, CPC de 12 e 18/11): se subir só depois de alguns dias, os números do vídeo ficam com a data da tela; não prometem o presente.
- Esquemas (linha do tempo dez–abr e mapa do INMET por estados) levam selo SIMPLIFICADO/ESQUEMA; o painel do INMET não foi reproduzido com contorno fino.
- Fotos de satélite (MODIS) substituem fotos de terra do Peru, Manaus e RS (não foi possível confirmar licença de foto nova a tempo); fotos de pessoas: nenhuma.
- Descrição e tags sem "morte/morreu/vítimas".
"""
txt = bloco + f"\n\nTÍTULO PRINCIPAL (A): {titulos[0][1]}\n\nDESCRIÇÃO\n{desc}\nTAGS\n{tags}\n\nCATEGORIA: Educação (27)\nIdioma: português (Brasil)\nDuração: {ts(dur)} (~{M} min)\n\n{check}"
(R / "out/youtube.txt").write_text(txt); (R / "entrega/pacote/youtube.txt").write_text(txt)
vs = [{"letra": k, "titulo": t, "padrao_titulo": pt, "padrao_thumb": pth, "thumb_conceito": cn, "thumb_texto": {"A": "ENCOSTOU", "B": "E NO BRASIL?", "C": "PARANÁ"}[k], "thumb_arquivo": f"entrega/thumb-{k}.jpg"} for k, t, pt, pth, cn in titulos]
json.dump(vs, open(R / "embalagem/variantes.json", "w"), ensure_ascii=False, indent=1)
(R / "FONTES-E-LICENCAS.md").write_text("# Fontes e licenças: Em Relevo 008\n\nVer a seção CRÉDITOS/FONTES de `entrega/pacote/youtube.txt`, `SOURCES.md` e `dl/fotos-candidatas/LICENCAS.md` (fotos IAT/DER, galeria AEN CC0).\nRasters: `shared/gera_assets8.py` (OISST NOAA, IMERG NASA, Blue Marble/MODIS NASA GIBS, GOES-18 NOAA); música Kevin MacLeod (CC BY 4.0).\n")
print(len(out), "legendas;"); print(caps_txt)
