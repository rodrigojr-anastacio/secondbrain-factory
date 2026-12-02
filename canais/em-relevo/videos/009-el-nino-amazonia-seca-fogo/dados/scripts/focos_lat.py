"""Em Relevo 009: latitude dos focos (bioma Amazônia, satélite de referência AQUA_M-T) por mês: % ao norte do Equador e ao norte de 3°S; média 2003-2025 × 2026.
Uso: python3 focos_lat.py <dir> > focos-lat.json"""
import sys, zipfile, csv, io, json, collections
D = sys.argv[1]
c = collections.defaultdict(lambda: [0, 0, 0])  # (ano,mes) -> [total, lat>0, lat>-3]
def add(rows, cols, sat=False):
    for r in rows:
        if sat and r[cols['satelite']].strip() != 'AQUA_M-T': continue
        if r[cols['bioma']].strip() != 'Amazônia': continue
        dh = r[cols['data_hora_gmt' if 'data_hora_gmt' in cols else 'data_pas']]
        lat = float(r[cols['lat']]); k = (int(dh[:4]), int(dh[5:7]))
        c[k][0] += 1; c[k][1] += lat > 0; c[k][2] += lat > -3
for y in range(2003, 2026):
    z = zipfile.ZipFile(f"{D}/ref_{y}.zip"); f = io.TextIOWrapper(z.open(z.namelist()[0]), encoding='utf-8', errors='replace')
    rd = csv.reader(f); cols = {k.strip(): i for i, k in enumerate(next(rd))}; add(rd, cols)
for m in range(1, 13):
    try: f = open(f"{D}/br_2026{m:02d}.csv", encoding='utf-8', errors='replace')
    except FileNotFoundError: continue
    rd = csv.reader(f); cols = {k.strip(): i for i, k in enumerate(next(rd))}; add(rd, cols, sat=True)
print(json.dumps({f"{a}-{m:02d}": v for (a, m), v in sorted(c.items())}))
