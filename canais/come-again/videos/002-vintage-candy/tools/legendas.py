"""legendas.srt (tempos reais por frase, da voz por frase) + qa/capitulos.json. Rodar da pasta do vídeo com o venv da fábrica."""
import json, os, re, sys
sys.path.insert(0, os.path.expanduser("~/workspace/fabrica-youtube/tools"))
import tts_fish as T
AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
mapa = json.load(open(f"{AQ}/audio/frases/mapa.json")); blocos = json.load(open(f"{AQ}/blocos.json"))
def ts(t):
    h, m, s = int(t // 3600), int(t % 3600 // 60), t % 60
    return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}".replace(",1000", ",999")
cues = []; sent = []
for b in blocos:
    t = b["ini_est"]
    for fr in mapa[b["id"]]:
        d = len(T.aparar(T.ler(f"{AQ}/audio/frases/{fr['mp3']}"))) / T.SR
        txt = fr["frase"]
        partes = [p.strip() for p in re.split(r"(?<=[,;:…—])\s+", txt)]
        # agrupa em cues de até ~70 caracteres
        grp = []
        for p in partes:
            if grp and len(grp[-1]) + 1 + len(p) <= 70: grp[-1] += " " + p
            else: grp.append(p)
        tot = sum(len(g) for g in grp); a = t
        for g in grp:
            dd = d * len(g) / tot; cues.append((a, a + dd, g)); a += dd
        sent.append((b["id"], t, t + d, txt)); t += d + 0.32
with open(f"{AQ}/out/legendas.srt", "w") as f:
    for i, (a, b2, g) in enumerate(cues, 1): f.write(f"{i}\n{ts(a)} --> {ts(b2)}\n{g}\n\n")
json.dump([dict(bloco=s[0], ini=round(s[1], 2), fim=round(s[2], 2), frase=s[3]) for s in sent], open(f"{AQ}/qa/frases_tempos.json", "w"), ensure_ascii=False, indent=1)
cap = [dict(t=0, titulo="Intro")]; vistos = set()
for b in blocos:
    if b["item"] and b["item"] not in vistos:
        vistos.add(b["item"]); cap.append(dict(t=round(b["ini_est"], 1), titulo=f"No. {b['item']} {b['nome'] or ''}".strip()))
json.dump(cap, open(f"{AQ}/qa/capitulos.json", "w"), ensure_ascii=False, indent=1)
print(len(cues), "cues;", cap)
