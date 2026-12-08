import sys, os, re, json, csv
sys.path.insert(0, os.path.expanduser('~/workspace/fabrica-youtube/tools'))
from trends import yt_client
yt = yt_client(); O = os.path.expanduser('~/workspace/fabrica-youtube/pesquisa/novo-canal-2026-12-08-game-lore')
ids = ['J05aisOkqzI','7faIg38uyCQ','cB5AnPSKXr8','wrGdPgHHQz8','gZzMbMH0INk','Ik74HuIuxYU','SSU43T7ERIA','p92gDy6E2uM','YEJQLCS6DFE','sK1OjOCK_Pc']
rows = list(csv.DictReader(open(f'{O}/videos.csv')))
for l in ['en','pt','es','fr','de']:
    ids += [r['id'] for r in sorted([r for r in rows if r['idioma']==l], key=lambda r:-int(r['views']))[:4]]
ids = list(dict.fromkeys(ids))
RX = re.compile(r'copyright|fair use|footage|all rights|no ai|made with|animation|animated|art by|artist|credits?|music by|ai[- ]generated|claim|monetiz|disclaimer|belongs to|property of|direitos|derechos|droits|urheber', re.I)
out = {}
for i in range(0, len(ids), 50):
    for it in yt.videos().list(part='snippet,status,contentDetails', id=','.join(ids[i:i+50])).execute()['items']:
        d = it['snippet']['description']
        hits = [l.strip()[:220] for l in d.split('\n') if RX.search(l)]
        out[it['id']] = dict(canal=it['snippet']['channelTitle'], titulo=it['snippet']['title'], licenca=it['status'].get('license'), conteudo_alterado=it['status'].get('containsSyntheticMedia'), made_for_kids=it['status'].get('madeForKids'), regiao_bloqueada=it['contentDetails'].get('regionRestriction'), tags=it['snippet'].get('tags', [])[:8], linhas_relevantes=hits[:6])
com = {}
CR = re.compile(r'copyright|claim|demonet|strike|takedown|nintendo|ubisoft|square|sony|microsoft|ai[ -]?(art|generated|slop|voice)|\bAI\b|animat|art style|made this|how (did|do) you|software|after effects', re.I)
for id in ids[:10]:
    try:
        r = yt.commentThreads().list(part='snippet', videoId=id, maxResults=100, order='relevance', textFormat='plainText').execute()
        cs = [x['snippet']['topLevelComment']['snippet']['textDisplay'].replace('\n',' ')[:200] for x in r['items']]
        com[id] = [c for c in cs if CR.search(c)][:8]
    except Exception as e: com[id] = [f'erro: {str(e)[:80]}']
json.dump({'videos': out, 'comentarios': com}, open(f'{O}/direitos.json','w'), ensure_ascii=False, indent=1)
for k,v in out.items(): print(k, v['canal'][:16], v['licenca'], v['conteudo_alterado'], v['linhas_relevantes'][:3])
for k,v in com.items(): print('COM',k, v[:5])
