import sys, csv, re, statistics as st, collections, os
sys.path.insert(0, "/home/hermes/workspace/fabrica-youtube/tools/mineracao")
from dados import horas
P = os.path.dirname(os.path.abspath(__file__))
RX = re.compile(r"tolkien|seigneur des anneaux|terre du milieu|silmarillion|sauron|saroumane|saruman|morgoth|gandalf|\banneaux?\b|nazg|n[úu]menor|hobbit|\bnains?\b|\bvalar|\belfes?\b|galadriel|balrog|f[ëe]anor|\bmoria\b|frodon|frodo|aragorn|legolas|lord of the rings|middle.earth|\blotr\b|rings of power|\barda\b|mordor|gondor|\brohan\b|\borcs?\b|isengard|\bberen\b|l[úu]thien|\bents?\b|radagast|bilbo|gollum|smaug|erebor|istari|elrond|witch.king|angmar|\bdwarves|\belves\b|\bpalantir|mithrandir|ilúvatar|iluvatar|\bvalinor", re.I)
EXC = re.compile(r'lecture :|chapitre|\bmix\b|mrbeast|minecraft|roblox|gameplay|react|trailer|bande.annonce|clip|full movie|film complet|official|cast |music video|ost\b|soundtrack|karaoke|asmr|ambience|ambiance|sleep|dormir|lego|jeu |game|bloopers|behind the scenes|making of|cosplay|shorts?\b', re.I)
rows = {}
for f in ['videos.csv', 'videos-canais-12m.csv']:
    for x in csv.DictReader(open(f"{P}/{f}")): rows[x['id']] = x
canais = {x['canal']: x for x in csv.DictReader(open(f"{P}/canais.csv"))}
def med(c): return float(canais[c]['mediana_ult30'] or 0) if c in canais else 0
def insc(c): return canais[c]['inscritos'] if c in canais else ''
def dias(x): return horas(x['publicado']+'T00:00:00Z')/24
tema = lambda x: bool(RX.search(x['titulo'])) and not EXC.search(x['titulo'])
out = []
for x in rows.values():
    if x.get('formato') == 'curto' or int(x['dur_s']) < 480 or dias(x) > 548 or not tema(x): continue
    m = med(x['canal']); v = int(x['views']); vph = float(x['vph'] or 0)
    cls = 'vencedor' if ((m and v >= 3*m) or vph > 500) else ('floppado' if (m and v <= 0.5*m) else '')
    if not cls: continue
    ins = insc(x['canal']); pequeno = ''
    try:
        if ins and int(ins) < 50000: pequeno = 'pequeno(<50k)'
    except: pass
    if x['canal'] in canais and canais[x['canal']]['criado'] >= '2025-12-11': pequeno = (pequeno + ' novo(<12m)').strip()
    out.append(dict(classe=cls, id=x['id'], canal=x['canal'], inscritos_canal=ins, titulo=x['titulo'], views=v, x_mediana=round(v/m, 2) if m else '', mediana_canal=int(m), vph=x['vph'], dur_min=round(int(x['dur_s'])/60, 1), publicado=x['publicado'], destaque_pequeno_novo=pequeno, texto_thumb=''))
out.sort(key=lambda r: (r['classe'] != 'vencedor', -r['views']))
with open(P+'/vencedores.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print(collections.Counter(r['classe'] for r in out), sum(1 for r in out if r['destaque_pequeno_novo']), 'de canais pequenos/novos')
faixas = [('<12', 0, 12), ('12-20', 12, 20), ('20-30', 20, 30), ('30-45', 30, 45), ('45+', 45, 9999)]
vids = [x for x in rows.values() if tema(x) and x.get('formato') != 'curto' and int(x['dur_s']) >= 480 and dias(x) <= 365]
res = []
def lin(c, xs):
    for nome, a, b in faixas:
        s = [x for x in xs if a <= int(x['dur_s'])/60 < b]
        if not s: res.append(dict(canal=c, faixa=nome, n=0, mediana_views='', pct_3x='', n_3x=0, n_com_mediana=0)); continue
        com = [x for x in s if med(x['canal'])]; n3 = sum(1 for x in com if int(x['views']) >= 3*med(x['canal']))
        res.append(dict(canal=c, faixa=nome, n=len(s), mediana_views=int(st.median(int(x['views']) for x in s)), pct_3x=round(100*n3/len(com), 1) if com else '', n_3x=n3, n_com_mediana=len(com)))
lin('TODOS', vids)
by = collections.defaultdict(list)
for x in vids: by[x['canal']].append(x)
for c, xs in sorted(by.items(), key=lambda kv: -len(kv[1])):
    if len(xs) >= 8: lin(c, xs)
with open(P+'/duracao.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(res[0])); w.writeheader(); w.writerows(res)
print(len(vids), 'vídeos longos de tema (12m) em', len(by), 'canais'); [print(r) for r in res[:5]]
