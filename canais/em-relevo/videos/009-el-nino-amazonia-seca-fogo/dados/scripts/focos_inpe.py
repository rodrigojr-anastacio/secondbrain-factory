"""Em Relevo 009: focos de calor INPE (satélite de referência AQUA_M-T), por mês/UF/bioma Amazônia.
Fonte: INPE Programa Queimadas, dataserver-coids.inpe.br/queimadas/queimadas/focos/csv (anual/Brasil_sat_ref 2003-2025; mensal/Brasil 2026 filtrado em AQUA_M-T).
Uso: python3 focos_inpe.py <dir com ref_AAAA.zip e br_2026MM.csv> > focos-inpe.json"""
import sys, zipfile, csv, io, json, collections
D = sys.argv[1]
cnt = collections.Counter()  # (ano, mes, uf, bioma)
def soma(rows, cols):
    for r in rows:
        dh = r[cols['data_hora_gmt']] if 'data_hora_gmt' in cols else r[cols['data_pas']]
        ano, mes = int(dh[:4]), int(dh[5:7])
        cnt[(ano, mes, r[cols['estado']].strip().upper(), r[cols['bioma']].strip())] += 1
for y in range(2003, 2026):
    z = zipfile.ZipFile(f"{D}/ref_{y}.zip")
    for n in z.namelist():
        if not n.endswith('.csv'): continue
        f = io.TextIOWrapper(z.open(n), encoding='utf-8', errors='replace')
        rd = csv.reader(f); h = next(rd); cols = {k.strip(): i for i, k in enumerate(h)}
        soma(rd, cols)
for m in ('01','02','03','04','05','06','07','08','09','10','11','12'):
    try: f = open(f"{D}/br_2026{m}.csv", encoding='utf-8', errors='replace')
    except FileNotFoundError: continue
    rd = csv.reader(f); h = next(rd); cols = {k.strip(): i for i, k in enumerate(h)}
    soma((r for r in rd if r[cols['satelite']].strip() == 'AQUA_M-T'), cols)
out = collections.defaultdict(dict)
for (a, m, uf, b), n in cnt.items():
    out[f"{a}-{m:02d}"].setdefault(b, {})
    out[f"{a}-{m:02d}"][b][uf] = out[f"{a}-{m:02d}"][b].get(uf, 0) + n
print(json.dumps(out, ensure_ascii=False, sort_keys=True))
