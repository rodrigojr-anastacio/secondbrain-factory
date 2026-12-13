import sys, csv, re, statistics as st, collections, os
sys.path.insert(0, "/home/hermes/workspace/fabrica-youtube/tools/mineracao")
from dados import horas
P = os.path.dirname(os.path.abspath(__file__))
FERR = [('ChatGPT','chatgpt|chat gpt|gpt-?[345]|openai'),('Claude','claude'),('Gemini','gemini|notebooklm'),('Midjourney','midjourney'),('CapCut','capcut'),('ElevenLabs','elevenlabs|eleven labs'),('n8n','n8n'),('Make','make\\.com|\\bmake\\b.*automat|integromat'),('Zapier','zapier'),('Notion','notion'),('Airtable','airtable'),('Excel','excel'),('Google Sheets','google sheets|planilhas? google|hojas de c'),('Power BI','power ?bi'),('Canva','canva'),('DaVinci','davinci'),('Premiere','premiere'),('OBS','\\bobs\\b'),('Figma','figma'),('Blender','blender'),('Shopify','shopify'),('WordPress','wordpress'),('Hostinger','hostinger'),('Wix','\\bwix\\b'),('Mailchimp','mailchimp'),('HubSpot','hubspot'),('Cursor','cursor'),('Word/PowerPoint','powerpoint|\\bword\\b'),('Cripto','crypto|cripto|binance|coinbase'),('IA (geral)','\\bai\\b|\\bia\\b|inteligencia artificial|artificial intelligence')]
FERR=[(n,re.compile(r,re.I)) for n,r in FERR]
TUT = re.compile(r'tutorial|how to|c[oó]mo|como |beginner|principiante|iniciante|step|paso|passo|guide|gu[ií]a|course|curso|desde cero|do zero|learn|aprend|full |complete|masterclass|tips|trucos|dicas',re.I)
def ferr(t):
    for n,r in FERR:
        if r.search(t): return n
    return ''
def dias(x): return horas(x['publicado']+'T00:00:00Z')/24
res=[]; dur=[]
for lang in ['.','es','pt']:
    d=os.path.join(P,lang); L='en' if lang=='.' else lang
    rows={}
    for f in ['videos.csv','videos-canais-12m.csv']:
        for x in csv.DictReader(open(f"{d}/{f}")): rows[x['id']]=x
    can={x['canal']:x for x in csv.DictReader(open(f"{d}/canais.csv"))}
    out=[]
    for x in rows.values():
        try: ds=int(x['dur_s']); dd=dias(x)
        except: continue
        if ds<300 or dd>548 or not (TUT.search(x['titulo']) or ferr(x['titulo'])): continue
        c=can.get(x['canal']); m=float(c['mediana_ult30'] or 0) if c else (float(x['mediana_canal']) if x.get('mediana_canal') else 0)
        v=int(x['views']); vph=float(x['vph']); xm=round(v/m,2) if m else ''
        cls='vencedor' if ((m and v>=3*m) or vph>500) else ('floppado' if (m and v<=0.5*m) else '')
        if not cls: continue
        out.append(dict(idioma=L,classe=cls,id=x['id'],canal=x['canal'],inscritos=c['inscritos'] if c else '',canal_criado=c['criado'] if c else '',titulo=x['titulo'],views=v,x_mediana=xm,mediana_canal=int(m),vph=x['vph'],dur_min=round(ds/60,1),publicado=x['publicado'],ferramenta=ferr(x['titulo']),texto_thumb='',rosto_ou_faceless='',gravacao_de_tela=''))
    out.sort(key=lambda r:(r['classe']!='vencedor',-r['views']))
    res+=out
    # duração
    for nome,a,b in [('5-8',5,8),('8-12',8,12),('12-20',12,20),('20-30',20,30),('30-60',30,60),('60+',60,9999)]:
        s=[r for r in out if r['classe']=='vencedor' and a<=r['dur_min']<b]
        t=[r for r in out if a<=r['dur_min']<b]
        dur.append(dict(idioma=L,faixa=nome,n_vencedores=len(s),n_floppados=len(t)-len(s),mediana_views_venc=int(st.median([r['views'] for r in s])) if s else ''))
with open(P+'/vencedores.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(res[0])); w.writeheader(); w.writerows(res)
with open(P+'/duracao.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(dur[0])); w.writeheader(); w.writerows(dur)
print(collections.Counter((r['idioma'],r['classe']) for r in res))
