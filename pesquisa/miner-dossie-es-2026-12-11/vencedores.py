import csv, re, statistics as st, collections, datetime as dt, os
P=os.path.dirname(os.path.abspath(__file__)); HOJE=dt.date(2026,12,11)
rows={}
for f in ['videos.csv','videos-canais-12m.csv']:
    for x in csv.DictReader(open(f"{P}/{f}")): rows.setdefault(x['id'],x)
canais={x['canal']:x for x in csv.DictReader(open(f"{P}/canais.csv"))}
def med(c): return float(canais[c]['mediana_ult30'] or 0) if c in canais else 0
def insc(c): return canais[c]['inscritos'] if c in canais else ''
def dias(x): return (HOJE-dt.date.fromisoformat(x['publicado'][:10])).days
RX=re.compile(r'mafi|cosa nostra|yakuza|narco|cart[eé]l|c[aá]rtel|cia\b|kgb|mossad|esp[ií]a|gestapo|\bss\b|nazi|guerra fr|secret|desclasific|clasificad|estaf|fraude|banquer|atraco|robo|desaparic|sin resolver|cr[ií]men|crimin|asesin|sociedad|mason|illuminati|dictador|golpe|escobar|capone|padrino|gangster|g[aá]ngster|hampa|mi6|fbi|expediente|archivo|esp[ií]onaje|templari|inquisici|stalin|hitler|gulag|presos|c[aá]rcel|prisi[oó]n|operaci[oó]n|sicari|cartel|chapo|triada|bratva|ndrangheta|camorra|jefe|capo|poder|corrupci|conspiraci|historia (real|secreta|completa|oscura)', re.I)
NOT=re.compile(r'marvel|dragon ball|minecraft|gta|roblox|torres gemelas|televisi[oó]n brasile',re.I)
tema=lambda x: bool(RX.search(x['titulo'])) and not NOT.search(x['titulo'])
out=[]
for x in rows.values():
    if int(x['dur_s'])<480 or dias(x)>548 or not tema(x): continue
    m=med(x['canal']); v=int(x['views']); vph=float(x['vph']); xm=round(v/m,2) if m else ''
    cls='vencedor' if ((m and v>=3*m) or vph>500) else ('floppado' if (m and v<=0.5*m) else '')
    if not cls: continue
    ins=insc(x['canal']); idade_c=canais.get(x['canal'],{}).get('criado','')
    peq=''
    if ins:
        try:
            peq = int(float(ins))<50000 or (HOJE-dt.date.fromisoformat(idade_c[:10])).days<365
        except: pass
    out.append(dict(classe=cls,id=x['id'],canal=x['canal'],inscritos_canal=ins,canal_criado=idade_c,canal_pequeno_ou_novo='sim' if peq else '',titulo=x['titulo'],views=v,x_mediana=xm,mediana_canal=int(m),vph=x['vph'],dur_min=round(int(x['dur_s'])/60,1),publicado=x['publicado'],origem=x['origem'],texto_thumb=''))
out.sort(key=lambda r:(r['classe']!='vencedor',-r['views']))
w=csv.DictWriter(open(f'{P}/vencedores.csv','w',newline=''),fieldnames=list(out[0]));w.writeheader();w.writerows(out)
print(collections.Counter(r['classe'] for r in out), 'pequenos/novos vencedores:',sum(1 for r in out if r['classe']=='vencedor' and r['canal_pequeno_ou_novo']))
# duração: longos do nicho, últimos 12 meses, canais selecionados
faixas=[('<12',0,12),('12-20',12,20),('20-30',20,30),('30-45',30,45),('45+',45,9999)]
vids=[x for x in rows.values() if x['canal'] in canais and tema(x) and 480<=int(x['dur_s']) and dias(x)<=365]
res=[]
for nome,a,b in faixas:
    s=[x for x in vids if a<=int(x['dur_s'])/60<b]
    if not s: res.append(dict(faixa=nome,n=0,mediana_views='',pct_3x='',n_3x=0));continue
    den=[x for x in s if med(x['canal'])]; n3=sum(1 for x in den if int(x['views'])>=3*med(x['canal']))
    res.append(dict(faixa=nome,n=len(s),mediana_views=int(st.median(int(x['views']) for x in s)),pct_3x=round(100*n3/len(den),1) if den else '',n_3x=n3))
w=csv.DictWriter(open(f'{P}/duracao.csv','w',newline=''),fieldnames=list(res[0]));w.writeheader();w.writerows(res)
for r in res: print(r)
print(len(vids),'longos de nicho 12m')
