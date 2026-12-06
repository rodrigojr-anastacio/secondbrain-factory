"""Séries do vídeo 010: dias de calor por verão (média das 7 capitais) e chuva DJF (% do normal) -> dados/series-010.json (ERA5 via Open-Meteo, cálculo nosso)."""
import json, math
from pathlib import Path
R = Path(__file__).parent.parent
d = json.load(open(R / "era5/era5-cidades.json")); ch = json.load(open(R / "era5/cidades-chuva.json"))
cs = list(d); yrs = [str(y) for y in range(1982, 2026)]
COORD = {"São Paulo": (-23.55, -46.63), "Goiânia": (-16.68, -49.25), "Brasília": (-15.79, -47.88), "Belo Horizonte": (-19.92, -43.94), "Cuiabá": (-15.6, -56.1), "Campo Grande": (-20.47, -54.62), "Rio de Janeiro": (-22.9, -43.2)}
def acha(c):
    la, lo = COORD[c]; return min(ch, key=lambda x: math.hypot(x["latitude"] - la, x["longitude"] - lo))
chuva = {}
for c in cs:
    x = acha(c)["daily"]; tot = {}
    for t, p in zip(x["time"], x["precipitation_sum"]):
        y, m = int(t[:4]), int(t[5:7])
        if m in (12, 1, 2) and p is not None:
            ano = y + 1 if m == 12 else y; tot[ano] = tot.get(ano, 0) + p
    base = [tot[a] for a in range(1992, 2021) if a in tot]; norm = sum(base) / len(base)   # normal 1991-2020 (verões 1992-2020) (só para razão)
    chuva[c] = {str(a): round(100 * tot[a] / norm) for a in tot if 1982 <= a <= 2025}
med = {y: round(sum(d[c]["djf"][y]["dias_p90"] for c in cs) / len(cs), 1) for y in yrs}
rmed = {y: round(sum(chuva[c][y] for c in cs) / len(cs)) for y in yrs}
out = {"media_dias": med, "media_chuva": rmed, "chuva": chuva, "dias": {c: {y: d[c]["djf"][y]["dias_p90"] for y in yrs} for c in cs}, "forte": ["1983", "1998", "2016", "2024"]}
json.dump(out, open(R / "series-010.json", "w"), ensure_ascii=False)
for y in out["forte"]: print(y, med[y], rmed[y], {c[:6]: chuva[c][y] for c in cs})
