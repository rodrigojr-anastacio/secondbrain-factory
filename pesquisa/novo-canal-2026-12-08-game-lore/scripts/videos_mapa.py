import csv, re, sys, os, statistics, collections
sys.path.insert(0, os.path.expanduser('~/workspace/fabrica-youtube/tools'))
O = '.'
exec(open('scripts/canais_videos.py').read().split('KW = re.compile')[0].split("from trends")[0].replace("sys.path.insert","pass #")) if False else None
src = open('scripts/canais_videos.py').read()
ns = {}
exec('import re\n' + src[src.index('FRAN = '):src.index('KW = re.compile')], ns)
fran, tipo = ns['fran'], ns['tipo']
chs = {r['canal_id']: r for r in csv.DictReader(open('canais.csv'))}
vids = {r['id']: r for r in csv.DictReader(open('videos_canais_12m.csv'))}
GAME = re.compile(r'lore|game|jogo|juego|jeu|spiel|zelda|halo|souls|playtime|hitman|kratos|god of war', re.I)
LANGBY = {'en':'en','es':'es','pt':'pt','fr':'fr','de':'de'}
for l in LANGBY:
    for r in csv.DictReader(open(f'{l}/refs.csv')):
        if r['id'] in vids or r['na_janela'] != 'True' or int(r['idade_d']) > 365 or int(r['dur_s']) < 180: continue
        ch = chs.get(r['channel_id'])
        idioma = ch['idioma'] if ch else ('en' if r['canal'] in ('Born in Lore',) else l)
        views = int(r['views']); d = max(int(r['idade_d']),1)
        vids[r['id']] = dict(id=r['id'], titulo=r['titulo'], canal=r['canal'], canal_id=r['channel_id'], idioma=idioma, views=views, vph=round(views/(d*24),1), dur_s=r['dur_s'], data=r['data'], idade_d=d, jogo_franquia=fran(r['titulo']), tipo_personagem=tipo(r['titulo']), x_mediana=r['x_mediana'])
rows = []
for r in vids.values():
    if not (r['jogo_franquia'] or GAME.search(r['titulo'])): continue
    if r['jogo_franquia'].startswith('('): continue
    r['views'] = int(r['views'])
    ch = chs.get(r['canal_id'])
    if ch and ch['mediana_ult10'] and float(ch['mediana_ult10']) > 0:
        r['x_mediana'] = round(r['views']/float(ch['mediana_ult10']), 1)
    rows.append(r)
by = collections.defaultdict(list)
for r in rows: by[r['idioma']].append(r)
out = []
for l in by: out += sorted(by[l], key=lambda r: -r['views'])[:60]
fn = ['id','titulo','canal','idioma','views','vph','dur_s','data','idade_d','x_mediana','jogo_franquia','tipo_personagem','canal_id']
with open('videos.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=fn, extrasaction='ignore'); w.writeheader(); w.writerows(sorted(out, key=lambda r:(r['idioma'], -r['views'])))
print({l: len(by[l]) for l in by}, len(out))
# saturação: títulos "entire story" style
ES = re.compile(r'entire|complete|full story|full lore|whole|complet|toda|todo|toute|tout|ganze|komplett|gesamt|explained|explicad|expliqu|erkl[aä]rt|timeline|cronolog|chronolog', re.I)
sat = collections.defaultdict(lambda: collections.defaultdict(list))
for r in rows:
    if r['jogo_franquia'] and ES.search(r['titulo']): sat[r['jogo_franquia']][r['idioma']].append(r)
langs = ['en','es','pt','fr','de']
with open('saturacao_franquia_idioma.csv','w',newline='') as f:
    w = csv.writer(f); w.writerow(['franquia']+[f'{l}_n' for l in langs]+[f'{l}_top_views' for l in langs]+['total_views'])
    for fr, d in sorted(sat.items(), key=lambda kv:-sum(r['views'] for l in kv[1].values() for r in l)):
        w.writerow([fr]+[len(d.get(l,[])) for l in langs]+[max((r['views'] for r in d.get(l,[])), default=0) for l in langs]+[sum(r['views'] for l in d.values() for r in l)])
print(open('saturacao_franquia_idioma.csv').read())
