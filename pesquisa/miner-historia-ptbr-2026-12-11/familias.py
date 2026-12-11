import csv, re, collections, statistics as st, os
P = os.path.dirname(os.path.abspath(__file__))
FAM = [('Brasil', r'brasil|brasileir|independ[eê]ncia|imp[ée]rio do brasil|rep[úu]blica'),
 ('Roma/Grécia', r'\broma|romano|romanos|gr[ée]cia|grego|alexandre|c[ée]sar'),
 ('Egito/Mesopotâmia/Antiguidade', r'egito|egíp|faraó|mesopot|sumér|babil|pirâmide|cleópatra|antig[ao]|civiliza'),
 ('Idade Média/Cruzadas/Vikings', r'idade m[ée]dia|medieval|cruzad|viking|peste|feudal|templ[áa]rios|castelo'),
 ('Guerras mundiais/Nazismo', r'guerra mundial|hitler|nazis|\b[12][ªa] guerra|holocausto|segunda guerra|primeira guerra'),
 ('Guerra Fria/URSS/Rússia', r'guerra fria|urss|sovi[ée]t|r[úu]ssia|stalin|russa'),
 ('Revoluções', r'revolu'),
 ('Impérios (otomano/mongol/persa/inca…)', r'otomano|mongol|persa|inca|asteca|maia|imp[ée]rio|dinastia|china|jap[ãa]o|samurai|ind[ií]a'),
 ('Formato "toda a história/em X minutos"', r'toda a hist[óo]ria|hist[óo]ria (inteira|completa)|em \d+ (min|hora)|resumo|minutos'),
 ('Mistérios/curiosidades', r'mist[ée]rio|curiosidad|enigma|segredo|verdade|descobert|por que|porque|como (era|viviam|morreu)'),
 ('Reis/rainhas/pessoas', r'\brei\b|rainha|imperador|napole|fara[óo]|biografia|quem foi'),
 ('Mapas', r'mapa|mapas')]
RX = re.compile(r'hist[óo]ri|imp[ée]rio|roma|egito|guerra|idade m[ée]dia|civiliza|\brei|rainha|revolu|mongol|otomano|persa|mesopot|brasil|mapa|antig|cruzad|viking|napole|dinastia|cleópatra|alexandre|gr[ée]cia|feudal|s[ée]culo|hitler|urss|stalin|peste', re.I)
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
