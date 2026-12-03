"""Análise (03/12/2026): cruza videos.csv com youtube.alcance_diario (Reporting API) e
analytics_video_dia. Só SELECT. Spearman + IC por bootstrap (2000, seed fixa), puro Python.
Rodar de fabrica-youtube/: tools/.venv/bin/python -I relatorios/algoritmo-yt-2026-12-03/dados/analise.py
Saída: dados/analise_saida.txt e dados/por_video.csv
"""
import csv, os, random, datetime as dt, math
import psycopg

AQUI = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(AQUI, 'videos.csv'))))
conn = psycopg.connect('dbname=vida')
cur = conn.cursor()
OUT = []
def p(*a):
    s = ' '.join(str(x) for x in a); OUT.append(s); print(s)

def f(x):
    try: return float(x)
    except: return None

def rank(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0]*len(v); i = 0
    while i < len(o):
        j = i
        while j+1 < len(o) and v[o[j+1]] == v[o[i]]: j += 1
        for k in range(i, j+1): r[o[k]] = (i+j)/2 + 1
        i = j+1
    return r

def pearson(a, b):
    n = len(a); ma = sum(a)/n; mb = sum(b)/n
    sa = math.sqrt(sum((x-ma)**2 for x in a)); sb = math.sqrt(sum((x-mb)**2 for x in b))
    if sa == 0 or sb == 0: return float('nan')
    return sum((x-ma)*(y-mb) for x, y in zip(a, b))/(sa*sb)

def spearman(a, b): return pearson(rank(a), rank(b))

def boot(a, b, n=2000):
    rnd = random.Random(42); res = []
    idx = list(range(len(a)))
    for _ in range(n):
        s = [rnd.choice(idx) for _ in idx]
        r = spearman([a[i] for i in s], [b[i] for i in s])
        if not math.isnan(r): res.append(r)
    res.sort()
    return res[int(.025*len(res))], res[int(.975*len(res))-1]

def corr(nome, pares):
    pares = [(x, y) for x, y in pares if x is not None and y is not None]
    n = len(pares)
    if n < 5: p(f'{nome}: n={n} (insuficiente)'); return
    a = [x for x, _ in pares]; b = [y for _, y in pares]
    r = spearman(a, b); lo, hi = boot(a, b)
    forca = 'forte' if (lo > 0 or hi < 0) and abs(r) >= .6 and n >= 10 else ('sugestivo' if (lo > 0 or hi < 0) else 'anedótico/sem sinal')
    p(f'{nome}: n={n} rho={r:+.2f} IC95[{lo:+.2f},{hi:+.2f}] -> {forca}')

# --- Reporting API por vídeo
cur.execute("""select video_id, data, origem, impressoes, ctr, views from youtube.alcance_diario
               where fonte in ('channel_reach_basic_a1','channel_reach_combined_a1')""")
rep = {}
for vid, d, org, imp, ctr, v in cur.fetchall():
    rep.setdefault(vid, []).append((d, org, imp or 0, float(ctr or 0), v or 0))
cur.execute("select video_id, data, views, minutos from youtube.analytics_video_dia")
ana = {}
for vid, d, v, m in cur.fetchall(): ana.setdefault(vid, {})[d] = (v or 0, float(m or 0))

ORG = {'3': 'browse', '7': 'sugerido', '5': 'busca', '4': 'canal'}
dados = []
for r in rows:
    vid = r['youtube_id']; pub = dt.date.fromisoformat(r['publicado_em'])
    d = dict(canal=r['canal'], num=r['numero'], vid=vid, pub=pub, titulo=r['titulo_no_ar'][:50],
             views=f(r['views_analytics']) or f(r['views_dataapi_hoje']), pct=f(r['pct_assistido_calc']),
             r30=f(r['ret_30s']), r60=f(r['ret_60s']), r50=f(r['ret_50pct_video']),
             insc=f(r['inscritos_por_mil_views']), tema=r['tema_conhecido_2palavras'],
             wpm=f(r['wpm']), ctr_studio=f(r['ctr_pct']), dur=f(r['dur_video_s']),
             trf_browse=f(r['trf_SUBSCRIBER']), trf_sug=f(r['trf_RELATED_VIDEO']), trf_busca=f(r['trf_YT_SEARCH']))
    L = rep.get(vid, [])
    tot = [x for x in L if x[1] == '']
    imp = sum(x[2] for x in tot); clk = sum(x[2]*x[3] for x in tot)
    d['imp_rep'] = imp or None; d['ctr_rep'] = 100*clk/imp if imp else None
    e = [x for x in tot if (x[0]-pub).days <= 1]
    ei = sum(x[2] for x in e); d['imp48'] = ei or None
    d['ctr48'] = 100*sum(x[2]*x[3] for x in e)/ei if ei >= 50 else None
    e7 = [x for x in tot if (x[0]-pub).days <= 6]; ei7 = sum(x[2] for x in e7)
    d['imp7'] = ei7 or None
    d['ctr7'] = 100*sum(x[2]*x[3] for x in e7)/ei7 if ei7 >= 100 else None
    for o, nm in ORG.items():
        s = [x for x in L if x[1] == o]; si = sum(x[2] for x in s)
        d['imp_'+nm] = si; d['ctr_'+nm] = 100*sum(x[2]*x[3] for x in s)/si if si >= 100 else None
    A = ana.get(vid, {})
    d['v7'] = sum(v for dd, (v, m) in A.items() if 0 <= (dd-pub).days <= 6) if A else None
    d['v48'] = sum(v for dd, (v, m) in A.items() if 0 <= (dd-pub).days <= 1) if A else None
    dados.append(d)

with open(os.path.join(AQUI, 'por_video.csv'), 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(dados[0].keys())); w.writeheader(); w.writerows(dados)

lg = lambda x: math.log10(x+1) if x is not None else None
for canal_set, nome in [(('dossie-es',), 'DOSSIER'), (('dossie-es', 'em-relevo', 'lugares-guerra-en', 'come-again'), 'TODOS')]:
    D = [d for d in dados if d['canal'] in canal_set and d['dur']]  # tira o Short
    p(f'\n=== {nome} (vídeos longos com dado) ===')
    corr('CTR total (Reporting) x log views', [(d['ctr_rep'], lg(d['views'])) for d in D])
    corr('CTR 7d x log views', [(d['ctr7'], lg(d['views'])) for d in D])
    corr('CTR 48h x log views', [(d['ctr48'], lg(d['views'])) for d in D])
    corr('ret 30s x log views', [(d['r30'], lg(d['views'])) for d in D])
    corr('ret 60s x log views', [(d['r60'], lg(d['views'])) for d in D])
    corr('ret 50% x log views', [(d['r50'], lg(d['views'])) for d in D])
    corr('% assistido x log views', [(d['pct'], lg(d['views'])) for d in D])
    corr('CTR total x ret 30s', [(d['ctr_rep'], d['r30']) for d in D])
    corr('CTR total x % assistido', [(d['ctr_rep'], d['pct']) for d in D])
    corr('ret 30s x % assistido', [(d['r30'], d['pct']) for d in D])
    corr('log impressões x log views', [(lg(d['imp_rep']), lg(d['views'])) for d in D])
    corr('%browse x log views', [(d['trf_browse'], lg(d['views'])) for d in D])
    corr('%sugerido x log views', [(d['trf_sug'], lg(d['views'])) for d in D])
    corr('%busca x log views', [(d['trf_busca'], lg(d['views'])) for d in D])
    corr('inscritos/mil x log views', [(d['insc'], lg(d['views'])) for d in D])
    corr('inscritos/mil x % assistido', [(d['insc'], d['pct']) for d in D])
    corr('wpm x ret 60s', [(d['wpm'], d['r60']) for d in D])
    corr('log imp 7d x log views', [(lg(d['imp7']), lg(d['views'])) for d in D])
    corr('ctr_browse x log views', [(d['ctr_browse'], lg(d['views'])) for d in D])
    corr('ctr_sugerido x log views', [(d['ctr_sugerido'], lg(d['views'])) for d in D])

p('\n=== TABELA POR VÍDEO ===')
cols = ['canal', 'num', 'vid', 'pub', 'views', 'imp_rep', 'ctr_rep', 'ctr48', 'ctr7', 'imp7', 'ctr_browse', 'ctr_sugerido', 'imp_browse', 'imp_sugerido', 'r30', 'r60', 'pct', 'insc', 'tema']
p('|'.join(cols))
for d in sorted(dados, key=lambda d: (d['canal'], d['pub'])):
    p('|'.join((f'{d[c]:.2f}' if isinstance(d[c], float) else str(d[c])) for c in cols), '|', d['titulo'])

# tema conhecido x CTR (Dossier)
p('\n=== TEMA CONHECIDO (Dossier) ===')
for t in ('sim', 'parcial', ''):
    S = [d for d in dados if d['canal'] == 'dossie-es' and d['tema'] == t and d['ctr_rep']]
    if S: p(t or 'vazio', 'n=', len(S), 'CTR mediana', sorted(x['ctr_rep'] for x in S)[len(S)//2])

# ONDA: views diárias de cada vídeo do Dossier x views diárias da Cosa Nostra
p('\n=== ONDA (Dossier): views diárias do vídeo x views diárias da Cosa Nostra, mesmos dias ===')
HIT = 'gmA0LkJqf_U'
hitk = [k for k in ana if k.startswith('gmA0LkJqf_')]
if hitk:
    H = ana[hitk[0]]
    for d in dados:
        if d['canal'] != 'dossie-es' or d['vid'].startswith('gmA0'): continue
        k = [kk for kk in ana if kk.startswith(d['vid'])]
        if not k: continue
        A = ana[k[0]]; dias = sorted(set(A) & set(H)); dias = [x for x in dias if (x - d['pub']).days >= 2]
        if len(dias) >= 6:
            corr(f"  {d['vid']} {d['titulo'][:30]}", [(H[x][0], A[x][0]) for x in dias])
    # canal: views diárias totais sem o hit
    p('\nviews/dia do canal sem o hit x hit:')
    todos = {}
    for k, A in ana.items():
        if k.startswith('gmA0'): continue
        if not any(k.startswith(d['vid']) for d in dados if d['canal'] == 'dossie-es'): continue
        for x, (v, m) in A.items(): todos[x] = todos.get(x, 0) + v
    for x in sorted(H):
        if x >= dt.date(2026, 11, 8): p(' ', x, 'hit', H[x][0], 'resto', todos.get(x, 0))
open(os.path.join(AQUI, 'analise_saida.txt'), 'w').write('\n'.join(OUT) + '\n')
