import csv, re, collections, statistics as st, os
P = os.path.dirname(os.path.abspath(__file__))
FAM = [('Brasil (geografia/relevo/regiões)', r'brasil|brasileir|regi[aã]o|estado|nordeste|sul\b|sudeste|amaz[oô]nia|pantanal|cerrado'),
 ('El Niño / clima / aquecimento', r'el ni[nñ]o|clima|aquecimento|calor|frio|chuva|seca|estiagem|nevasca'),
 ('Desastres/enchentes/tornados/furacões', r'enchente|inunda|tornado|furac|tempestade|tsunami|desliz|trag[eé]dia|desastre'),
 ('Vulcões/terremotos/geologia', r'vulc|terremot|sismo|placas|geolog|erup|mont'),
 ('Rios/oceanos/ilhas', r'\brios?\b|bacia|oceano|mar\b|ilha|lago|cachoeira'),
 ('Desertos/natureza/biomas', r'deserto|floresta|bioma|natureza|selva|geleira|gelo'),
 ('Países/fronteiras/mapas', r'fronteira|mapa|pa[ií]s|pa[ií]ses|continente|territ[oó]rio'),
 ('Cidades/população', r'cidade|popula|habitantes|metr[oó]pole|urbano'),
 ('Recursos/economia geográfica', r'recurso|petr[oó]leo|minera|agro|energia|água|agua'),
 ('"O maior/mais/por que" (curiosidade)', r'maior|menor|mais (alto|profundo|perigoso|quente|frio)|por que|porque|e se\b|o que aconteceria'),
 ('Terra/planeta/espaço', r'\bterra\b|planeta|universo|n[uú]cleo|polo|polos')]
RX = re.compile(r'geografi|relevo|mapa|clima|el ni[nñ]o|vulc|terremot|\brios?\b|bacia|amaz[oô]nia|deserto|oceano|fronteira|cidades?\b|popula|recurso|seca|enchente|furac|tornado|brasil|terra\b|continente|montanha|chuva|calor|geol|pa[ií]s|mundo|planeta|ilha|regi[aã]o|natureza|tsunami', re.I)
def fam(t):
    out = []
    for n, rx in FAM:
        if re.search(rx, t, re.I): out.append(n)
    return out
V = list(csv.DictReader(open(P + '/videos.csv')))
acc = collections.defaultdict(lambda: dict(busca=set(), rel=set(), r2=set(), r3=set(), r4=set(), views=[], out=[], todos=set()))
for x in V:
    if x['formato'] == 'curto' or not RX.search(x['titulo']): continue
    o = x['origem']
    for f in fam(x['titulo']) or ['(outros do nicho)']:
        a = acc[f]
        if x['id'] in a['todos']: continue
        a['todos'].add(x['id']); a['views'].append(int(x['views']))
        if x['outlier'] in ('0', '1') and x['x_mediana']: a['out'].append(int(x['outlier']))
        if 'busca' in o: a['busca'].add(x['id'])
        if 'relacionado' in o: a['rel'].add(x['id'])
        for k in ('r2', 'r3', 'r4'):
            if f'home-{k}' in o: a[k].add(x['id'])
rows = []
for f, a in acc.items():
    rows.append(dict(familia=f, n_distintos=len(a['todos']), n_busca=len(a['busca']), n_relacionados=len(a['rel']), n_home_R2=len(a['r2']), n_home_R3=len(a['r3']), n_home_R4=len(a['r4']), mediana_views=int(st.median(a['views'])), n_com_mediana_canal=len(a['out']), pct_outlier=round(100 * sum(a['out']) / len(a['out']), 1) if a['out'] else ''))
rows.sort(key=lambda r: -r['n_distintos'])
w = csv.DictWriter(open(P + '/familias.csv', 'w', newline=''), list(rows[0])); w.writeheader(); w.writerows(rows)
print('| Família | vídeos | busca | relacionados | home R2 | R3 | R4 | mediana views | % outlier (n com mediana) |\n|---|---|---|---|---|---|---|---|---|')
for r in rows: print(f"| {r['familia']} | {r['n_distintos']} | {r['n_busca']} | {r['n_relacionados']} | {r['n_home_R2']} | {r['n_home_R3']} | {r['n_home_R4']} | {r['mediana_views']:,} | {r['pct_outlier']} ({r['n_com_mediana_canal']}) |".replace(',', '.'))
