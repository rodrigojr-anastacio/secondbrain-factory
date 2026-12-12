"""Junta as minerações (dez/2026) + coleta extra, marca outliers (>=5x mediana do canal, longos, 2025-26)
e mede o lift de cada gatilho de título (outliers x comuns 0.3-1.5x)."""
import csv, json, re, statistics, collections, sys
P='/home/hermes/workspace/fabrica-youtube/pesquisa/'
FONTES={'miner-dossie-es-2026-12-11':('true crime/história','es'),'miner-em-relevo-2026-12-11':('ciência/geografia','pt'),
 'miner-historia-ptbr-2026-12-11':('história','pt'),'miner-lotr-fr-2026-12-11':('games/fantasia lore','fr'),
 'come-again-palavras-chave-2026-12-08':('nostalgia/produtos','en'),'psico-sensivel-2026-12-09':('psicologia','en')}
rows={}
for d,(nicho,idi) in FONTES.items():
    for f in ('videos-canais-12m.csv','videos.csv'):
        try: r=csv.DictReader(open(P+d+'/'+f))
        except FileNotFoundError: continue
        for x in r:
            if x['id'] in rows: continue
            rows[x['id']]=dict(id=x['id'],titulo=x['titulo'],canal=x['canal'],views=int(float(x['views'] or 0)),
                publicado=x['publicado'],dur_s=float(x['dur_s'] or 0),nicho=nicho,fonte=d)
for l in open('bruto/extra.jsonl'):
    e=json.loads(l)
    if not e['id'] or e['id'] in rows or not e['views']: continue
    rows[e['id']]=dict(id=e['id'],titulo=e['titulo'],canal=e['canal'],views=int(e['views']),publicado='ult60',
        dur_s=float(e['dur_s'] or 0),nicho=e['nicho'],fonte='coleta-extra')
V=[r for r in rows.values() if r['dur_s']>=240 and (r['publicado']=='ult60' or r['publicado']>='2025-01-01')]
porc=collections.defaultdict(list)
for r in V: porc[r['canal']].append(r['views'])
for r in V:
    vs=porc[r['canal']]; r['n_canal']=len(vs)
    r['med']=statistics.median(vs) if len(vs)>=8 else None
    r['x']=round(r['views']/r['med'],2) if r['med'] else None
V=[r for r in V if r['x'] is not None and r['n_canal']>=15 and not re.search(r'TEDx|TED\b|Noticias|News|24 Horas|Mix|Music|Radio|Prime Video|Netflix|Telemundo|Univision|CNN|BBC News|Jovem Pan|Globo',r['canal']+' '+r['titulo'])]
OUTC={r['canal'] for r in V if r['x']>=5}
def idioma(t):
    t=t.lower()
    if re.search(r'[ãõç]|\b(você|não|que|como|porque|o que|de|do|da)\b',t) and re.search(r'[ãõ]|você|não|\bdo\b|\bda\b|ção',t): return 'pt'
    if re.search(r'[ñ¿¡]|\b(el|los|las|qué|por qué|nadie|cómo|una)\b',t): return 'es'
    if re.search(r"\b(le|les|des|est|qui|pourquoi|une|du|ce|c'est|n'|jamais)\b",t): return 'fr'
    return 'en'
G={ # gatilho: regex (multi-idioma, case-insens.)
 'pergunta (?)': r'\?',
 'por que / why': r"\b(why|por ?qu[eé]|pourquoi|porque)\b",
 'o que aconteceu com / what happened': r"what (really )?happened|qu[ée] (le )?pas[oó]|o que aconteceu|ce qui (s')?est pass|qu'est-il arriv|what became",
 'lacuna (isto/this/a verdade/o segredo)': r"\b(this|esto|esta|este|isso|isto|ceci|cette|truth|verdad|verdade|v[ée]rit[ée]|secret|secreto|segredo)\b",
 'contradição (não é/mito/mentira/errado)': r"\b(isn'?t|wasn'?t|not what|myth|mito|mythe|lie|lies|mentira|mensonge|wrong|errad|equivocad|actually|na verdade|en realidad|really)\b",
 'confissão/troca (parei/I quit/I stopped)': r"\b(i (quit|stopped|tried|switched|bought|spent|tested)|parei|dej[eé] de|j'ai (arr[eê]t|test)|why i|i was wrong|eu (testei|comprei))\b",
 'proibido/escondido': r"\b(forbidden|banned|hidden|secret|don'?t want you|prohibid|proibid|ocult|escondid|censur|interdit|cach[ée]|nobody (talks|knows)|nadie (habla|sabe)|ningu[eé]m)",
 'estaca extrema (maior/pior/único/nunca)': r"\b(biggest|largest|worst|best|most|deadliest|only|never|ever|greatest|maior|pior|melhor|[uú]nic|nunca|jam[aá]is|m[aá]s (grande|peligros|letal)|peor|mayor|plus (grand|terrible|dangereu)|pire|seul)",
 '2ª pessoa (você/you/tu)': r"\b(you|your|você|voce|vc|seu|sua|tu|t[uú]|tes|vous|votre|usted)\b",
 'número no título': r"\d",
 'número chocante (mil/milhões/$)': r"(\$|€|r\$)\s?\d|\d+\s?(million|billion|mil|milh|mill|bilh|milliard|k\b|%|years|años|anos|ans)",
 'negatividade/medo': r"\b(dark|darkest|horror|terrifying|scary|disturbing|dangerous|deadly|death|died|dead|kill|murder|evil|brutal|insane|crazy|collapse|destroy|ruin|disaster|oscur|terror|aterrador|peligros|muerte|muri|mat[oó]|asesin|brutal|loco|colaps|destru|sombri|assustador|perigos|morte|morreu|matou|assassin|insano|desastre|ruína|sombre|terrifiant|mort|tu[ée]|meurtre|effondr)",
 'mistério sem resposta': r"\b(mystery|mysterious|unsolved|unexplained|vanished|disappear|misterio|misterios|desapareci|sin resolver|mist[eé]rio|sumiu|desapareceu|myst[eè]re|disparu|inexpliqu)",
 'como/how (explicativo)': r"\b(how|c[oó]mo|comment)\b",
 'CAIXA ALTA (palavra ≥4 letras)': r"\b[A-ZÁÉÍÓÚÃÕÇÑ]{4,}\b",
 'título curto (≤6 palavras)': None,
 'lista/ranking (N coisas)': r"^(top )?\d+ |\b(top \d+|\d+ (things|cosas|coisas|choses|signs|se[ñn]ales|sinais|signes|habits|h[aá]bitos|candies|toys|foods|reasons|razones|motivos|raisons|facts|datos|fatos|mistakes|errores|erros))",
 'geracional/nostalgia (if you were born/anos 80)': r"born (in|between)|\b(19[5-9]0s|[5-9]0s|ann[ée]es [5-9]0|a[nñ]os [5-9]0|anos [5-9]0|childhood|infancia|inf[aâ]ncia|enfance|remember|recuerdas|lembra)",
 'ilegal/banido/sumiu (perda)': r"\b(illegal|banned|discontinued|disappeared|gone|lost|ilegal|prohibid|proibid|perdid|desapareci|sumiu|extint|extinct|disparu|interdit)",
 'tipo de pessoa (people who / psychology of)': r"(people who|psychology of|personas que|pessoas que|les gens qui|if you|si eres|se voc[eê])",
 'parênteses (complemento/promessa)': r"\(",
 'emoji': r"[\U0001F300-\U0001FAFF\u2600-\u27BF]",
 'dois pontos/barra/pipe (rótulo)': r"[:|]",
 'tempo/cronologia ("em X minutos", ano)': r"\b(minutes|minutos|in \d|en \d|em \d|1[0-9]{3}|20[0-2][0-9]|timeline|cronolog)",
}
out=[]
OUT=[r for r in V if r['x']>=5]; COM=[r for r in V if 0.3<=r['x']<=1.5 and r['canal'] in OUTC]  # comuns dos MESMOS canais que tiveram outlier
def tem(g,t):
    if G[g] is None: return len(t.split())<=6
    fl=0 if 'CAIXA' in g else re.I
    return bool(re.search(G[g],t,fl))
res=[]
for g in G:
    o=[r for r in OUT if tem(g,r['titulo'])]; c=sum(tem(g,r['titulo']) for r in COM)
    po=len(o)/len(OUT); pc=c/len(COM)
    ex=sorted(o,key=lambda r:-r['x'])
    # exemplos variando de canal
    seen=set(); exs=[]
    for r in ex:
        if r['canal'] in seen: continue
        seen.add(r['canal']); exs.append(r)
        if len(exs)==3: break
    res.append((g,round(100*po,1),round(100*pc,1),round(po/pc,2) if pc else None,len(o),exs))
res.sort(key=lambda z:-(z[3] or 0))
json.dump([dict(gatilho=a,pct_out=b,pct_com=c,lift=d,n_out=e,ex=[dict(titulo=r['titulo'],canal=r['canal'],views=r['views'],x=r['x'],id=r['id']) for r in f]) for a,b,c,d,e,f in res],open('lift-titulos.json','w'),ensure_ascii=False,indent=1)
w=csv.writer(open('outliers.csv','w'))
w.writerow(['id','link','titulo','canal','nicho','idioma','views','mediana_canal','x_mediana','publicado','dur_min','n_videos_canal','fonte'])
for r in sorted(OUT,key=lambda r:-r['x']):
    w.writerow([r['id'],'https://youtu.be/'+r['id'],r['titulo'],r['canal'],r['nicho'],idioma(r['titulo']),r['views'],int(r['med']),r['x'],r['publicado'],round(r['dur_s']/60,1),r['n_canal'],r['fonte']])
print('base',len(V),'canais',len({r['canal'] for r in V}),'outliers',len(OUT),'comuns',len(COM))
print('outliers por nicho',collections.Counter(r['nicho'] for r in OUT))
print('outliers por idioma',collections.Counter(idioma(r['titulo']) for r in OUT))
for a,b,c,d,e,f in res: print(f'{a:45s} out {b:5} com {c:5} lift {d} n={e} | '+' || '.join(f"{r['titulo'][:60]} ({r['x']}x)" for r in f))
