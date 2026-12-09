import sys, csv, json, re, statistics as st, datetime as dt, collections, os
sys.path.insert(0, "/home/hermes/workspace/fabrica-youtube/tools/mineracao")
from dados import horas, idade
P = os.path.dirname(os.path.abspath(__file__))
RX = re.compile(r'sensitiv|empath(?!y)|feel(s|ing)? (too much|everything|deeply|so much)|overthink|deep think|cry easily|people who cry|too aware|hypervigil|introvert|quiet (people|person|ones)|go(es)? quiet|overwhelm|overstimul', re.I)
rows = {}
for f in ['videos.csv', 'videos-canais-12m.csv']:
    for x in csv.DictReader(open(f"{P}/{f}")): rows[x['id']] = x
canais = {x['canal']: x for x in csv.DictReader(open(f"{P}/canais.csv"))}
ext = json.load(open(P + "/bruto/extras-canais.json"))
extn = {e['canal']: e for e in ext.values()}
for e in ext.values():
    for v in e['videos'].values():
        if v['id'] in rows: continue
        vph = v['views']/horas(v['publicado'])
        rows[v['id']] = dict(id=v['id'], titulo=v['titulo'], canal=v['canal'], views=v['views'], idade=idade(v['publicado']), publicado=v['publicado'][:10], dur_s=v['dur_s'], formato='longo' if v['dur_s']>180 else 'curto', vph=round(vph,1), vph_gt_500=int(vph>500), mediana_canal='', x_mediana='', outlier='', origem='aba-canal-extra', termo='', palavras_titulo=0)
def med(c):
    if c in canais: return float(canais[c]['mediana_ult30'] or 0)
    if c in extn: return float(extn[c]['mediana_ult30'] or 0)
    return 0
def insc(c):
    if c in canais: return canais[c]['inscritos']
    return extn.get(c, {}).get('inscritos', '')
def dias(x): return horas(x['publicado']+'T00:00:00Z')/24
tema = lambda x: bool(RX.search(x['titulo'])) and not re.search(r'\bmix\b|deep house|frequency|music|meditation', x['titulo'], re.I)
tc = {x['canal'] for x in rows.values() if tema(x) and int(x['dur_s'])>=480}
out = []
for x in rows.values():
    if not tema(x) or int(x['dur_s'])<480 or dias(x)>548: continue
    m = med(x['canal']); v = int(x['views']); xm = round(v/m,2) if m else ''
    vph = float(x['vph'])
    cls = 'vencedor' if ((m and v>=3*m) or vph>500) else ('floppado' if (m and v<=0.5*m) else '')
    if not cls: continue
    out.append(dict(classe=cls, id=x['id'], canal=x['canal'], titulo=x['titulo'], views=v, x_mediana=xm, mediana_canal=int(m), vph=x['vph'], dur_min=round(int(x['dur_s'])/60,1), publicado=x['publicado'], inscritos_canal=insc(x['canal']), texto_thumb=''))
out.sort(key=lambda r:(r['classe']!='vencedor', -r['views']))
with open(P+'/vencedores.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print(collections.Counter(r['classe'] for r in out))
# duração
faixas=[('<12',0,12),('12-20',12,20),('20-30',20,30),('30-45',30,45),('45+',45,9999)]
vids12=[x for x in rows.values() if x['canal'] in tc and int(x['dur_s'])>=480 and dias(x)<=365]
res=[]
def lin(c,xs):
    m=med(c) if c!='TODOS' else None
    for nome,a,b in faixas:
        s=[x for x in xs if a<=int(x['dur_s'])/60<b]
        if not s: res.append(dict(canal=c,faixa=nome,n=0,mediana_views='',pct_3x='',n_3x=0)); continue
        if c=='TODOS': n3=sum(1 for x in s if med(x['canal']) and int(x['views'])>=3*med(x['canal'])); den=sum(1 for x in s if med(x['canal']))
        else: n3=sum(1 for x in s if m and int(x['views'])>=3*m); den=len(s) if m else 0
        res.append(dict(canal=c,faixa=nome,n=len(s),mediana_views=int(st.median(int(x['views']) for x in s)),pct_3x=round(100*n3/den,1) if den else '',n_3x=n3))
lin('TODOS',vids12)
by=collections.defaultdict(list)
for x in vids12: by[x['canal']].append(x)
for c,xs in sorted(by.items(), key=lambda kv:-len(kv[1])):
    if len(xs)>=8: lin(c,xs)
with open(P+'/duracao.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(res[0])); w.writeheader(); w.writerows(res)
print(len(vids12),'vídeos 12m longos em',len(by),'canais')
for r in res[:5]: print(r)
