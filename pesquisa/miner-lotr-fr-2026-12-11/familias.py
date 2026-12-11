import csv, re, collections, statistics as st, os
P = os.path.dirname(os.path.abspath(__file__))
FAM = [('Sauron/Anneau/Nazgûl', r'sauron|anneau|nazg|ring|witch.king|mordor|saroumane|saruman'),
 ('Gandalf/Istari/Radagast', r'gandalf|istari|radagast|mithrandir|wizard|magicien'),
 ('Silmarillion/Premier Âge/Valar/Morgoth', r'silmarillion|morgoth|valar|f[ëe]anor|premier [aâ]ge|beren|l[úu]thien|ainur|creation|création|balrog|ungoliant|melkor'),
 ('Númenor/Second Âge', r'n[úu]menor|second [aâ]ge|deuxi[èe]me [aâ]ge|elendil|isildur|second age'),
 ('Elfes (Galadriel/Elrond/Legolas…)', r'\belfes?\b|elves|elrond|galadriel|legolas|cirdan|thranduil|elfe'),
 ('Nains/Moria/Erebor', r'\bnains?\b|dwarf|dwarves|moria|khazad|erebor|durin|smaug'),
 ('Hobbits/Frodon/Bilbo', r'hobbit|frod|bilbo|sam\b|gollum|comt[ée]|shire'),
 ('Rings of Power (série)/films/différences', r'rings of power|anneaux de pouvoir|s[ée]rie|saison|film|diff[ée]rence|livre.{0,12}film|movie|peter jackson|cast|trailer|amazon'),
 ('Théories/Et si/Pourquoi (mystère)', r'pourquoi|et si|why|what if|how |comment|qu.est.il|qu.est devenu|what happened|vraie|vraiment|secret|truth|myst'),
 ('Gondor/Rohan/Hommes/Rois', r'gondor|rohan|aragorn|th[ée]oden|denethor|boromir|hommes|kingdoms|rois'),
 ('Histoire complète/Compilation/Long format', r'histoire compl[èe]te|toute l.histoire|tout savoir|explained|expliqu|complete|full story|in 30|compilation|timeline|chronolog'),
 ('Sommeil/ambiance (long)', r'dormir|sleep|ambiance|ambience|relax')]
RX = re.compile(r"tolkien|seigneur des anneaux|terre du milieu|silmarillion|sauron|saroumane|saruman|morgoth|gandalf|\banneaux?\b|nazg|n[úu]menor|hobbit|\bnains?\b|\bvalar|\belfes?\b|galadriel|balrog|f[ëe]anor|\bmoria\b|frodon|frodo|aragorn|legolas|lord of the rings|middle.earth|\blotr\b|rings of power|\barda\b|mordor|gondor|\brohan\b|\borcs?\b|isengard|\bberen\b|l[úu]thien|\bents?\b|radagast|bilbo|gollum|smaug|erebor|istari|elrond|witch.king|angmar|\bdwarves|\belves\b", re.I)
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
