#!/usr/bin/env python3
"""Coleta canais e vídeos do nicho (Data API, 1 un. por chamada). Gera canais.csv, videos.csv, uploads_cache.json."""
import csv, json, os, re, statistics, sys, datetime
sys.path.insert(0, os.path.expanduser('~/workspace/fabrica-youtube/tools'))
from trends import yt_client, segundos, chunks
O = os.path.expanduser('~/workspace/fabrica-youtube/pesquisa/novo-canal-2026-12-08-game-lore')
HOJE = datetime.date(2026, 12, 8)
NOMES = {
 'en': ['Story of X','JarGames','Lore Speedrun','KinoMakesSense','TheStoryofGames','NeddyTheNoodle','Gaming Harry','Green Links','Kateri Lore','Arcyst','Gingy','Marzilla','Lore Fortress','OverusedBruh','Born in Lore','The Black Mastadonte','Rizo Explains','Lore Drop','The Whole Saga'],
 'es': ['Creepy Squad','IamZarok','sotfer','ENMINUTOS','LABRA SAN','JWulen 2','EL IVORI','Cultura VJ'],
 'pt': ['Um Cara que Analisa','Clark Games','Porão do OrdJogos','Terrorizando','gmat','Killuazito','Liberato','Nerd All Stars'],
 'fr': ['Alex HDH','Nzo','Exitium','Mush','Chez Bubulle','Le Sorcefeur','Nibor'],
 'de': ['Xander','MadMars Gaming','Spell','Vendyr Deutsch','Amemos','Zockerbude','Schmerle','Syrric Deutsch'],
}
LANG_FIX = {'Born in Lore':'en','KinoMakesSense':'en','Story of X':'en'}
FRAN = [('Hitman|Agent 47|Agente 47|Agent 47','Hitman'),('God of War|Kratos|GOD OF WAR','God of War'),('Zelda|Link ','Zelda'),('Halo|Master Chief','Halo'),('Resident Evil','Resident Evil'),('Outlast','Outlast'),('Poppy Playtime','Poppy Playtime'),('Fortnite','Fortnite'),('GTA|Niko','GTA'),('Cyberpunk','Cyberpunk'),('Fallout','Fallout'),('Elder Scrolls|Skyrim','Elder Scrolls'),('Silent Hill','Silent Hill'),('Dark Souls|Elden Ring|Bloodborne|Armored Core','FromSoftware'),('Gears','Gears of War'),('Kingdom Hearts','Kingdom Hearts'),('Warcraft|StarCraft|Diablo','Blizzard'),('Witcher','Witcher'),('Valorant|League of Legends','Riot'),('Deadlock|Portal|Half-Life','Valve'),('Doom','DOOM'),('Warframe','Warframe'),('Borderlands','Borderlands'),('Mortal Kombat|Tekken|Street Fighter|fighting|Fighting','Fighting games'),('Genshin|Wuthering','Gacha'),('Control','Control'),('Horizon','Horizon'),('Cult of The Lamb','Cult of the Lamb'),('Dead Space','Dead Space'),('Hollow Knight|Silksong','Hollow Knight'),('Assassin','Assassin\'s Creed'),('Final Fantasy','Final Fantasy'),('One Piece','(anime)'),('Wolverine|X-Men|X Men|Avengers','(Marvel)'),('Dumbledore|Sirius|McGonagall','(Harry Potter)')]
def fran(t):
    for rx, n in FRAN:
        if re.search(rx, t): return n
    return ''
def tipo(t):
    t = t.lower()
    if re.search(r'every |all characters|todos|tous|alle |characters', t): return 'elenco/vários'
    if re.search(r'timeline|cronolog|chronolog|saga|franchise|entire history|history of|complete lore|lore', t): return 'franquia/lore'
    return 'personagem/jogo'
KW = re.compile(r'story|lore|histor|historia|história|histoire|geschichte|timeline|explained|explicad|cronolog|saga|storyline|recap|retold|character', re.I)
yt = yt_client(); cota = 0
refs = {}
for l in NOMES:
    for r in csv.DictReader(open(f'{O}/{l}/refs.csv')):
        refs.setdefault(r['id'], {**r, 'busca_idioma': l})
cid = {}
for r in refs.values():
    for l, ns in NOMES.items():
        if r['canal'].strip().startswith(tuple(n.strip() for n in ns)) or any(r['canal'].strip()==n for n in ns):
            cid.setdefault(r['canal_id'] if 'canal_id' in r else r['channel_id'], (r['canal'], LANG_FIX.get(r['canal'].strip(), l)))
print(len(cid), 'canais')
canais, videos = [], {}
cache = {}
for chunk in chunks(list(cid), 50):
    cota += 1
    resp = yt.channels().list(part='snippet,statistics,contentDetails', id=','.join(chunk)).execute()
    for it in resp['items']:
        ch = it['id']; up = it['contentDetails']['relatedPlaylists']['uploads']
        ups, tok = [], None
        for _ in range(20):
            cota += 1
            q = yt.playlistItems().list(part='contentDetails', playlistId=up, maxResults=50, **({'pageToken': tok} if tok else {})).execute()
            ups += [(x['contentDetails']['videoId'], x['contentDetails'].get('videoPublishedAt', '')[:10]) for x in q['items']]
            tok = q.get('nextPageToken')
            if not tok: break
        cache[ch] = {'ups': ups, 'snip': it['snippet'], 'stat': it['statistics']}
json.dump({k: {'n': len(v['ups'])} for k, v in cache.items()}, open(f'{O}/uploads_cache.json', 'w'))
# videos.list: últimos 12 meses + 12 mais recentes de cada canal
need = {}
for ch, v in cache.items():
    ups = v['ups']  # mais novo primeiro
    for i, (vid, d) in enumerate(ups):
        if i < 12 or (d and (HOJE - datetime.date.fromisoformat(d)).days <= 365): need[vid] = ch
vd = {}
for chunk in chunks(list(need), 50):
    cota += 1
    for it in yt.videos().list(part='snippet,statistics,contentDetails', id=','.join(chunk)).execute()['items']:
        vd[it['id']] = it
print('videos', len(vd), 'cota ~', cota)
def vrow(it, ch):
    sn, st = it['snippet'], it.get('statistics', {})
    d = sn['publishedAt'][:10]; idade = max((HOJE - datetime.date.fromisoformat(d)).days, 1)
    views = int(st.get('viewCount', 0))
    return dict(id=it['id'], titulo=sn['title'], canal=sn['channelTitle'], canal_id=ch, idioma=cid[ch][1], views=views, vph=round(views/(idade*24), 1), dur_s=segundos(it['contentDetails']['duration']), data=d, idade_d=idade, jogo_franquia=fran(sn['title']), tipo_personagem=tipo(sn['title']))
for ch, v in cache.items():
    ups = v['ups']; ds = [d for _, d in ups if d]
    rows = [vrow(vd[vid], ch) for vid, _ in ups if vid in vd]
    longos = [r for r in rows if r['dur_s'] >= 180]
    ult10 = longos[:10]
    med = statistics.median([r['views'] for r in ult10]) if ult10 else 0
    out = 0
    for r in rows:
        r['x_mediana'] = round(r['views']/med, 1) if med else ''
        if med and r['views'] >= 3*med and r['dur_s'] >= 180: out += 1
        videos[r['id']] = r
    r12 = [r for r in rows if r['idade_d'] <= 365]
    vph10 = statistics.median([r['vph'] for r in ult10[:5]]) if ult10 else 0
    freq = round(len(r12)/12, 1)
    s = v['stat']
    canais.append(dict(canal=cid[ch][0], canal_id=ch, idioma=cid[ch][1], inscritos=s.get('subscriberCount', ''), n_videos=s.get('videoCount', ''), views_totais=s.get('viewCount', ''), primeiro_video=min(ds) if ds else '', criado=v['snip']['publishedAt'][:10], videos_12m=len(r12), por_mes=freq, mediana_ult10=med, vph_mediano_ult5=vph10, outliers_3x_ult=out))
    print(cid[ch][0], s.get('subscriberCount'), med)
# garante os de busca (refs) dentro dos 12m que não estejam nos canais
for vid, r in refs.items():
    if vid not in videos and int(r['idade_d'] or 9999) <= 365 and r['na_janela'] == 'True':
        pass
with open(f'{O}/canais.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(canais[0])); w.writeheader(); w.writerows(sorted(canais, key=lambda x: (x['idioma'], -int(x['inscritos'] or 0))))
rows = [r for r in videos.values() if r['idade_d'] <= 365 and KW.search(r['titulo']) and r['dur_s'] >= 180]
rows.sort(key=lambda r: -r['views'])
with open(f'{O}/videos_canais_12m.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print('cota total ~', cota, 'rows', len(rows))
