"""Pós-processa timeline-A/B.json (gerados pelo roteiro.py com a duração real da voz): injeta aspecto+grifo dos documentos (docs_pos.json)
e copia a variante A para timeline.json. Rodar depois de `python3 roteiro.py`."""
import json, os
AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pos = json.load(open(f"{AQ}/docs_pos.json"))
for var in "AB":
    f = f"{AQ}/remotion/src/timeline-{var}.json"; tl = json.load(open(f))
    for p in tl["planos"]:
        if p["tipo"] == "CheckX":                                   # ícone quadrado (o recorte largo era cortado no cartão)
            p["itens"] = [[(c[0].replace(".png", "-q.png") if str(c[0]).startswith("O0") else c[0]), c[1]] for c in p["itens"]]
        if p["tipo"] == "CartaoItem":                               # produto na bolha do cartão (antes: "?")
            p["img"] = "O01-q.png" if p["num"] == 1 else "O02-q.png"
        if p["tipo"] == "DocGrifo" and p["img"] in pos:
            p["aspecto"] = pos[p["img"]]["aspecto"]; p["grifo"] = pos[p["img"]]["grifo"]
    json.dump(tl, open(f, "w"), ensure_ascii=False, indent=1)
    if var == "A": json.dump(tl, open(f"{AQ}/remotion/src/timeline.json", "w"), ensure_ascii=False, indent=1)
print("ok")
