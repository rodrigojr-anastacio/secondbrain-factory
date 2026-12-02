"""Em Relevo 009: pontos dos focos (bioma Amazônia; 2026 = AQUA_M-T) para o Remotion. Saídas em remotion/public/m9/:
focos-2026.json {mes: [[lon,lat],...]} (lat/lon a 0,05°); focos-ref.json {mes: [[lon,lat,n_medio_por_ano],...]} (média 2003–2025, células de 0,25°).
Uso: python3 pontos_json.py <dir ~/cache/tmp/el009>"""
import sys, zipfile, csv, io, json, collections
D = sys.argv[1]; OUT = __file__.rsplit('/dados/', 1)[0] + '/remotion/public/m9/'
def rows(f):
    rd = csv.reader(f); cols = {k.strip(): i for i, k in enumerate(next(rd))}; return rd, cols
ref = collections.defaultdict(collections.Counter)
for y in range(2003, 2026):
    z = zipfile.ZipFile(f"{D}/ref_{y}.zip"); rd, c = rows(io.TextIOWrapper(z.open(z.namelist()[0]), encoding='utf-8', errors='replace'))
    dc = 'data_hora_gmt' if 'data_hora_gmt' in c else 'data_pas'
    for r in rd:
        if r[c['bioma']].strip() != 'Amazônia': continue
        m = int(r[c[dc]][5:7]); ref[m][(round(round(float(r[c['lon']]) * 4) / 4, 2), round(round(float(r[c['lat']]) * 4) / 4, 2))] += 1
json.dump({str(m): [[k[0], k[1], round(v / 23, 2)] for k, v in cn.items() if v / 23 >= 0.04] for m, cn in ref.items()}, open(OUT + 'focos-ref.json', 'w'))
cur = {}
for m in range(1, 13):
    try: f = open(f"{D}/br_2026{m:02d}.csv", encoding='utf-8', errors='replace')
    except FileNotFoundError: continue
    rd, c = rows(f); s = set()
    for r in rd:
        if r[c['satelite']].strip() != 'AQUA_M-T' or r[c['bioma']].strip() != 'Amazônia': continue
        s.add((round(float(r[c['lon']]), 2), round(float(r[c['lat']]), 2)))
    cur[str(m)] = sorted(s)
json.dump(cur, open(OUT + 'focos-2026.json', 'w'))
print({k: len(v) for k, v in cur.items()}, {k: len(v) for k, v in ref.items()})
