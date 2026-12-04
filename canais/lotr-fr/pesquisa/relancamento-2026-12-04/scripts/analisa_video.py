"""Resumo de um vídeo baixado em ~/cache/tmp/mergulho/<id>: WPM, hook, heatmap, trocas/min. Uso: analisa_video.py ID SAIDA_DIR"""
import json, glob, sys, os, re
vid, out = sys.argv[1], sys.argv[2]
d = os.path.expanduser(f"~/cache/tmp/mergulho/{vid}")
info = json.load(open(f"{d}/info.json"))
dur = info["duration"]
def mmss(s): return f"{int(s)//60}:{int(s)%60:02d}"
res = dict(id=vid, titulo=info["title"], canal=info["channel"], views=info.get("view_count"), likes=info.get("like_count"), comentarios=info.get("comment_count"),
           duracao_s=dur, data=info.get("upload_date"), inscritos=info.get("channel_follower_count"), lingua=info.get("language"), tags=(info.get("tags") or [])[:15],
           capitulos=[(mmss(c["start_time"]), c["title"]) for c in (info.get("chapters") or [])])
# heatmap
hm = info.get("heatmap") or []
if hm:
    v = [(h["start_time"], h["value"]) for h in hm]
    picos = sorted(v, key=lambda x: -x[1])[:5]; vales = sorted(v[3:], key=lambda x: x[1])[:3]
    res["heatmap_picos"] = [(mmss(t), round(x, 2)) for t, x in sorted(picos)]
    res["heatmap_vales"] = [(mmss(t), round(x, 2)) for t, x in sorted(vales)]
    res["heatmap_inicio"] = [round(x, 2) for _, x in v[:6]]
    res["heatmap_fim"] = [round(x, 2) for _, x in v[-6:]]
    res["heatmap_serie"] = [round(x, 2) for _, x in v]
# transcrição
fs = sorted(glob.glob(f"{d}/sub.*-orig.json3")) or sorted(glob.glob(f"{d}/sub.*.json3"))
if fs:
    j = json.load(open(fs[0])); linhas = []
    for e in j["events"]:
        if "segs" not in e: continue
        t = "".join(s.get("utf8", "") for s in e["segs"]).replace("\n", " ").strip()
        if t: linhas.append((e["tStartMs"] / 1000, t))
    texto = " ".join(t for _, t in linhas); palavras = len(texto.split())
    res["palavras"] = palavras; res["wpm"] = round(palavras / (dur / 60))
    res["hook_60s"] = " ".join(t for s, t in linhas if s < 60)
    with open(f"{out}/{vid}.txt", "w") as f:
        for s, t in linhas: f.write(f"[{mmss(s)}] {t}\n")
# trocas de plano
cs = [float(x) for x in open(f"{d}/cenas.txt").read().split()] if os.path.exists(f"{d}/cenas.txt") else []
if os.path.exists(f"{d}/cenas.txt"):
    dd = float(open(f"{d}/dur.txt").read()); res["trocas"] = len(cs); res["trocas_min"] = round(len(cs) / (dd / 60), 1)
    por_min = [0] * (int(dd // 60) + 1)
    for c in cs: por_min[int(c // 60)] += 1
    res["trocas_min_primeiros_3"] = round(sum(por_min[:3]) / 3, 1)
json.dump(res, open(f"{out}/{vid}.json", "w"), ensure_ascii=False, indent=1)
print(vid, res["titulo"][:50], "wpm", res.get("wpm"), "trocas/min", res.get("trocas_min"))
