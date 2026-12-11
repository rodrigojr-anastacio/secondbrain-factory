import csv,re,statistics as st,collections
FAM=[('mafia italiana/siciliana/Cosa Nostra',r'cosa nostra|mafia (italiana|siciliana)|siciliana|padrino|corleone|ndrangheta|camorra|capone|gangster|g[aá]ngster|mafios|riina|provenzano|hampa'),
('mafia rusa / yakuza / triadas / outras',r'mafia rusa|bratva|yakuza|triada|mafia japon|mafia alban|vory'),
('narcos e cárteles',r'narco|c[aá]rtel|cartel|escobar|chapo|sinaloa|medell|droga'),
('CIA / FBI / agências ocidentais',r'\bcia\b|\bfbi\b|mi6|\bnsa\b|mkultra|agencia central'),
('KGB / GRU / URSS / Stalin',r'kgb|\bgru\b|stalin|gulag|sovi[eé]tic|urss|bratva'),
('Mossad / Israel / Oriente Médio',r'mossad|israel|savak|\bisi\b|irán|iran'),
('espiões e espionagem (geral)',r'esp[ií]a|espionaje|guerra fr'),
('nazismo / SS / Gestapo / pós-guerra',r'nazi|\bss\b|gestapo|hitler|reich|holocaust|n[uú]remberg|segunda guerra'),
('casos sem solução / desaparições / crimes',r'desaparic|sin resolver|misterios|asesino|crimen|crímen|criminal|secuestr|serial'),
('ditadores / golpes de Estado',r'dictador|golpe de estado|golpe|dictadura|pinochet|regimen'),
('sociedades secretas / templários / Inquisição',r'masone|mas[oó]n|sociedades? secreta|illuminati|templari|inquisici'),
('estafas / banqueiros / assaltos / dinheiro',r'estafa|fraude|banquer|atraco|robo|banco|soros|dinero|magnate|imperio'),
('arquivos desclassificados / segredos de Estado',r'desclasific|clasificad|expediente|secreto'),
]
H=collections.defaultdict(int)
for x in csv.DictReader(open('home-rodadas.csv')):
    if x['rodada'] in ('2','3','4') and x['short']!='True':
        for n,rx in FAM:
            if re.search(rx,x['titulo'],re.I): H[n]+=1;break
v={}
for f in ['videos.csv','videos-canais-12m.csv']:
    for x in csv.DictReader(open(f)): v.setdefault(x['id'],x)
rows=[]
busca=collections.defaultdict(set);rel=collections.defaultdict(set)
for x in csv.DictReader(open('videos.csv')):
    for n,rx in FAM:
        if re.search(rx,x['titulo'],re.I):
            if 'busca' in x['origem']: busca[n].add(x['id'])
            if 'relacionado' in x['origem']: rel[n].add(x['id'])
            break
out=[]
for n,rx in FAM:
    s=[x for x in v.values() if int(x['dur_s'])>=480 and re.search(rx,x['titulo'],re.I) and not any(re.search(r2,x['titulo'],re.I) for m,r2 in FAM[:FAM.index((n,rx))])]
    o=[x for x in s if x['outlier']=='1']
    out.append(dict(familia=n,n_busca=len(busca[n]),n_relacionados=len(rel[n]),n_home_R2_R4=H[n],**{"n_videos_longos":len(s)},mediana_views=int(st.median(int(x['views']) for x in s)) if s else '',pct_outlier=round(100*len(o)/max(1,len([x for x in s if x['mediana_canal']])),1) if s else ''))
w=csv.DictWriter(open('familias.csv','w',newline=''),fieldnames=list(out[0]));w.writeheader();w.writerows(out)
print('| família | busca | relacionados | home R2–R4 | longos | mediana views | % outlier |\n|---|---|---|---|---|---|---|')
for r in out: print(f"| {r['familia']} | {r['n_busca']} | {r['n_relacionados']} | {r['n_home_R2_R4']} | {r["n_videos_longos"]} | {r['mediana_views']} | {r['pct_outlier']} |")
