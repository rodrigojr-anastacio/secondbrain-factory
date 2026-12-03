"""Python 3.10+, biblioteca padrão. Execute python3 saida/analise.py."""
import csv
import math
import random
import re
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
IN = HERE.parent / 'entrada'
CHANNELS = ('dossie-es', 'em-relevo', 'come-again')
HIT = 'gmA0LkJqf_U'
END = date(2026, 11, 28)
REACH_END = date(2026, 12, 1)
OLD = {'-gn8AxWwltU', 'wrtyMGsqtcc', 'eqNTXuTJsZA', 'FWGt3YoJ7N4', 'mP5luRmJaUc'}
WRONG = 'Donlim7AJMg'
SHORT = '1_84PKeDlLc'


def read(path):
    with (IN / path).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def db(name):
    return read(f'db/{name}.csv')


def group(rows, key):
    result = defaultdict(list)
    for row in rows:
        result[key(row)].append(row)
    return result


def total(rows, col):
    return sum(float(row[col] or 0) for row in rows)


def divide(a, b):
    return a / b if b else None


def fmt(x, digits=2):
    return '—' if x is None else f'{x:.{digits}f}'.replace('.', ',')


def labels(rows):
    """Desempata por posto médio, recalculado em cada reamostragem."""
    ordered = sorted(range(len(rows)), key=rows.__getitem__)
    ranks = [0] * len(rows)
    lo = 0
    while lo < len(rows):
        hi = lo + 1
        while hi < len(rows) and rows[ordered[hi]] == rows[ordered[lo]]:
            hi += 1
        for j in ordered[lo:hi]:
            ranks[j] = (lo + hi - 1) / 2
        lo = hi
    return ranks


def rho(pairs):
    if len(pairs) < 2:
        return None
    x, y = map(labels, zip(*pairs))
    mid = (len(x)-1)/2
    dx, dy = [v-mid for v in x], [v-mid for v in y]
    scale = math.sqrt(sum(v*v for v in dx)*sum(v*v for v in dy))
    return divide(sum(a*b for a, b in zip(dx, dy)), scale)


def percentile(sorted_values, q):
    pos = q*(len(sorted_values)-1)
    left, right = math.floor(pos), math.ceil(pos)
    return sorted_values[left]+(pos-left)*(sorted_values[right]-sorted_values[left])


def estimate(pairs):
    n = len(pairs)
    point = rho(pairs)
    if point is None or n < 3:
        return point, None, None, 0
    rng = random.Random(20261203)
    sim = sorted(value for _ in range(5000)
                 if (value := rho(rng.choices(pairs, k=n))) is not None)
    if len(sim) < 2500:
        return point, None, None, len(sim)
    return point, percentile(sim, .025), percentile(sim, .975), len(sim)


def date_iso(value):
    return date.fromisoformat(value[:10])


def studio_date(value):
    return datetime.strptime(value, '%b %d, %Y').date()


def ctr(rows):
    return divide(sum(float(r['impressoes'])*float(r['ctr'] or 0) for r in rows)*100,
                  total(rows, 'impressoes'))


def display(value):
    return fmt(value, 1) if isinstance(value, (int, float)) else str(value or '—')


def load_studio(catalog, alt, snapshots):
    last = {}
    variants = {}
    print('## Inventário Studio manual')
    for path in sorted((IN / 'studio-csv').glob('*.csv')):
        rows = read(path.relative_to(IN))
        if 'Data' in rows[0]:
            ids = {r.get('Conteúdo','').strip() for r in rows} - {''}
            channel = ','.join(sorted({catalog.get(i, {}).get('canal_slug') or
                                       alt.get(i, {}).get('canal') or 'historia-ptbr provável'
                                       for i in ids}))
            if not ids:
                channel = {'5389ddd1': 'historia-ptbr provável (primeira atividade 03/11)',
                           '5a8a58fe': 'dossie-es (252 views, par do gráfico)',
                           '915380b4': 'dossie-es provável (primeira atividade 04/11)'}.get(path.name[:8], '?')
            print(path.name[:8], channel, rows[0]['Data'], 'a', rows[-1]['Data'])
            continue
        totals = rows[0]
        ids = {r['Conteúdo'].strip(): r for r in rows[1:]}
        channels = {catalog.get(i, {}).get('canal_slug') or alt.get(i, {}).get('canal')
                    for i in ids} - {None}
        if not channels:
            channels = {'historia-ptbr provável'}
        fixed = {}
        for i, r in ids.items():
            if r['Duração']:
                variants[i] = int(r['Duração'])
            for s in snapshots.get(i, []):
                if (r['Visualizações'] == s['views'] and
                        r['Impressões de miniaturas'] == s['impressoes']):
                    fixed[(s['exportado_em'], s['periodo_fim'])] = fixed.get(
                        (s['exportado_em'], s['periodo_fim']), 0)+1
            if i not in last or int(r['Visualizações'] or 0) >= int(last[i]['Visualizações'] or 0):
                last[i] = r
        print(path.name[:8], '/'.join(sorted(channels)), totals['Visualizações'],
              'views; exportação/fim com coincidências', fixed or 'sem data confirmada')
    return last, variants


def interpolate(points, position):
    for (a, x), (b, y) in zip(points, points[1:]):
        if a <= position <= b:
            return x+(position-a)/(b-a)*(y-x)
    return None


# Auditoria manual: frase que inicia a primeira resposta específica ao título,
# ou que enuncia a premissa quando o título promete a história completa.
# Thumb só entra quando o texto/conceito do par candidato é identificável.
CUES = {
    'Qs-TusYCr-o': ('001-cia', 'la operaba la CIA', ''),
    'it37m7pz0hI': ('002-mossad', 'De una oficina sin nombre', ''),
    'E1Rgm7jbE0g': ('003-fbi', 'Y de los secretos', ''),
    HIT: ('004-cosa-nostra', 'Esta es TODA', ''),
    'I_ehrH5Yrak': ('005-kgb', 'Esta es TODA', ''),
    'DBLonwmeQ7c': ('006-masones', 'Esta es TODA', ''),
    'KxSpEtRs_h0': ('007-ss', 'médico de las SS', ''),
    '111PXDNOmCU': ('008-inquisicion', 'Esta es TODA', ''),
    'CbpoFdrqEBk': ('009-gestapo', 'Y de cómo sus hombres llegaron', ''),
    'XYhZGpBGjQ0': ('010-cartel-medellin', 'extradición', ''),
    'YKZ-ZPk5TNM': ('011-templarios', 'el abuelo de este rey', 'crió a un niño huérfano'),
    'lypeCOdLxjA': ('012-mi6', 'el mapa salió de una oficina', ''),
    'lznXz53WRo8': ('013-nuremberg', 'Esta es TODA', 'La palabra es genocidio'),
    '1TwfmhQiMY8': ('014-yakuza', 'en la puerta y en las tarjetas', ''),
    '4F8D2ewEXbM': ('018-asi-era-mafia-siciliana-1962', 'formar parte de la mafia siciliana', 'Dijiste que sí'),
    'bG6-E4qjXYc': ('001-tornados-sul', '7 tornados confirmados', ''),
    'I5KpDKy6r3E': ('003-seca-1877', 'quase ninguém fala dela', ''),
    '5OZV77PbSw8': ('005-enchente-porto-alegre-2024', 'ela é pouca perto da água', ''),
    '1BDzrSF9Xic': ('008-el-nino-pacifico-passou-1997-2015', 'O Pacífico passou 1997', ''),
    'FeSLzHvlkbo': ('002-el-nino-2026', 'compare com os grandes El Niños', ''),
    '5VbgQq8fhyI': ('001-80s-toys', 'these are the most dangerous', 'The rule came too late'),
}
# Proxies editoriais binárias, independentes dos resultados. Tema = família,
# não demanda externa. Linhas sem classificação ficam ausentes.
MAFIA = {HIT, 'XYhZGpBGjQ0', '1TwfmhQiMY8', '4F8D2ewEXbM', 'NxbsgyBJePg'}
RECOGNITION = {
    **dict.fromkeys([HIT, 'I_ehrH5Yrak', 'Qs-TusYCr-o', 'E1Rgm7jbE0g',
                    'KxSpEtRs_h0', 'CbpoFdrqEBk', 'it37m7pz0hI', 'XYhZGpBGjQ0',
                    '1TwfmhQiMY8', 'FeSLzHvlkbo', '2WH4ducITO0', '1BDzrSF9Xic'], 1),
    **dict.fromkeys(['lypeCOdLxjA', 'YKZ-ZPk5TNM', 'lznXz53WRo8', 'DBLonwmeQ7c',
                    '111PXDNOmCU','7fvdCeXaag0','I5KpDKy6r3E','bG6-E4qjXYc','5OZV77PbSw8'], 0),
}


def stamp(value):
    h, m, s = value.replace(',', '.').split(':')
    return int(h)*3600+int(m)*60+float(s)


def cues(channel, video):
    if video not in CUES:
        return None, None
    folder, title, thumb = CUES[video]
    srt = (IN / 'videos' / channel / folder / 'legendas.srt').read_text(encoding='utf-8-sig')
    lines = re.findall(r'(\d\d:\d\d:\d\d,\d+) --> (\S+)\n(.+?)(?=\n\n|\Z)', srt, re.S)
    output = []
    for term in (title, thumb):
        hits = [(stamp(start), stamp(end), ' '.join(line.split()))
                for start, end, line in lines if term and term.casefold() in ' '.join(line.split()).casefold()]
        if hits:
            print('SRT', video, term, hits[0])
        elif term:
            print('SRT SEM MATCH', video, term)
        output.append(hits[0][1] if hits else None)
    return tuple(output)


def window(rows, pub, start, stop):
    return [r for r in rows if start <= (date_iso(r['data'])-pub).days <= stop]


def snapshot(rows):
    latest = max((r['rodada'] for r in rows), default='')
    return [r for r in rows if r['rodada'] == latest]


def main():
    catalog_rows = db('videos')
    cat = {r['youtube_id']: r for r in catalog_rows if r['youtube_id']}
    collect = {r['youtube_id']: r for r in read('videos_coleta_claude.csv')}
    studios = group(db('studio_video'), lambda r: r['youtube_id'])
    last_studio, studio_durations = load_studio(cat, collect, studios)
    days = group(db('analytics_video_dia'), lambda r: r['video_id'])
    reach_raw = db('alcance_diario')
    reach = group([r for r in reach_raw if r['fonte']=='channel_reach_basic_a1'], lambda r: r['video_id'])
    mix = group([r for r in reach_raw if r['fonte']=='channel_reach_combined_a1'], lambda r: r['video_id'])
    traffic = group(db('analytics_trafego'), lambda r: r['video_id'])
    detail = group([r for r in db('analytics_trafego_detalhe') if r['tipo']=='RELATED_VIDEO'],
                   lambda r: r['video_id'])
    retention = group(db('analytics_retencao'), lambda r: r['video_id'])
    metrics = group(db('metricas_video'), lambda r: r['youtube_id'])
    public = group(db('analytics_publico'), lambda r: (r['canal_slug'],r['video_id'],r['dimensao']))
    variants = db('embalagem_variantes')
    print('\nVariantes', len(variants), 'com resultado',
          sum(bool(r['vencedora'] or r['resultado_em'] or r['share_pct']) for r in variants))
    print('\n## Dados por vídeo')
    data = []
    for i, r in sorted(cat.items(), key=lambda it: (it[1]['canal_slug'], it[1]['publicado_em'], it[0])):
        if i in OLD | {WRONG, SHORT}:
            continue
        channel = r['canal_slug']
        s = last_studio.get(i, {})
        d = days[i]
        pub = (date_iso(r['publicado_em']) if r['publicado_em'] else
               studio_date(s['Horário de publicação do vídeo']) if s else None)
        inferred = pub is None
        if inferred:
            pub = min(date_iso(x['data']) for x in reach[i])
        length = int(r['duracao_s'] or studio_durations.get(i, 0) or
                     collect.get(i, {}).get('dur_video_s') or 0)
        end_age = (END-pub).days
        views = total(d, 'views') if end_age >= 0 else None
        w7, r7 = window(d,pub,0,6), window(reach[i],pub,0,6)
        w0, r0 = window(d,pub,0,2), window(reach[i],pub,0,2)
        w1, r1 = window(d,pub,3,6), window(reach[i],pub,3,6)
        w14, r14 = window(d,pub,0,13), window(reach[i],pub,0,13)
        good7 = len({r['data'] for r in w7}) == 7
        good0 = len({r['data'] for r in w0}) == 3
        reach7 = (REACH_END-pub).days >= 6 and bool(r7)
        curve = sorted((float(x['ratio']),float(x['audiencia_ratio']))
                       for x in snapshot(retention[i]))
        tt = {key:total(rows,'views') for key,rows in group(traffic[i],lambda x:x['origem']).items()}
        own_ids = {identity for identity, meta in cat.items()
                   if meta['canal_slug']==channel and identity not in OLD} | ({WRONG} if channel=='dossie-es' else set())
        det = snapshot(detail[i])
        own = total([x for x in det if x['detalhe'] in own_ids],'views')
        identified = [x for x in det if re.fullmatch(r'[\w-]{11}',x['detalhe'])]
        external = total([x for x in identified if x['detalhe'] not in own_ids],'views')
        promise, thumbnail = cues(channel,i)
        title = s.get('Título do vídeo') or r['titulo']
        matches = [x for x in variants if x['video_id']==r['id'] and x['titulo'].casefold()==title.casefold()]
        thumb_obj = None
        patterns = {x['padrao_thumb'] for x in matches}
        if len(patterns)==1:
            thumb_obj = int('objeto-simbolo' in patterns)
        if i=='1TwfmhQiMY8':
            print('Nota Yakuza: título e SRT correspondem à versão correta; variantes ligadas ao ID errado no catálogo.')
        max_metric = max(metrics[i],key=lambda x:x['data'],default={})
        pct7 = divide(sum(float(x['pct_media'])*float(x['views']) for x in w7),
                      total(w7,'views')) if good7 else None
        avg7 = divide(sum(float(x['duracao_media_s'])*float(x['views']) for x in w7),
                      total(w7,'views')) if good7 else None
        values = dict(id=i, canal=channel, pub=pub, inferred=inferred, title=title,
                      views=views, views7=total(w7,'views') if good7 else None,
                      views14=total(w14,'views') if len(w14)==14 else None,
                      imp14=total(r14,'impressoes') if (REACH_END-pub).days>=13 and r14 else None,
                      mafia=int(i in MAFIA) if channel=='dossie-es' else None,
                      imp7=total(r7,'impressoes') if reach7 else None,
                      ctr7=ctr(r7) if reach7 else None, pct7=pct7, avg7=avg7,
                      length=length or None, weekend=int(pub.weekday()>=5) if not inferred else None,
                      fame=RECOGNITION.get(i), titlefull=int(bool(re.search(r'(?i)toda la historia|historia completa',title))) if channel=='dossie-es' else None,
                      thumbobj=thumb_obj, promise=promise, thumbtime=thumbnail,
                      r30=interpolate(curve,30/length)*100 if length and curve else None,
                      r60=interpolate(curve,60/length)*100 if length and curve else None,
                      r50=interpolate(curve,.5)*100 if curve else None,
                      search=divide(tt.get('YT_SEARCH',0)*100,sum(tt.values())),
                      browse=divide(tt.get('SUBSCRIBER',0)*100,sum(tt.values())),
                      suggested=divide(tt.get('RELATED_VIDEO',0)*100,sum(tt.values())),
                      own=divide(own*100,own+external),
                      third=divide(external*100,own+external), do=own, de=external,
                      hit_from=total([x for x in det if x['detalhe']==HIT],'views'),
                      sub7=divide(total(w7,'inscritos_ganhos')*1000,total(w7,'views')) if good7 else None,
                      v0=total(w0,'views') if good0 else None,
                      v1=total(w1,'views') if good7 else None,
                      i0=total(r0,'impressoes') if (REACH_END-pub).days>=2 and r0 else None,
                      i1=total(r1,'impressoes') if reach7 else None,
                      c0=ctr(r0) if (REACH_END-pub).days>=2 else None,
                      p0=divide(sum(float(x['pct_media'])*float(x['views']) for x in w0),total(w0,'views')) if good0 else None,
                      studio= s.get('Visualizações'), latest=max_metric.get('views'),
                      studio_impr=s.get('Impressões de miniaturas'),studio_ctr=s.get('Taxa de cliques na miniatura (%)'),
                      cum_pct=divide(sum(float(x['pct_media'])*float(x['views']) for x in d),total(d,'views')),
                      pct_minutes=divide(total(d,'minutos')*6000,(views or 0)*length),
                      traffic_n=sum(tt.values()), reach_n=len(r7), det_related=tt.get('RELATED_VIDEO'),
                      studio_pct=s.get('Porcentagem visualizada média (%)'))
        data.append(values)
        print('VÍDEO', channel,i,pub,'inferida' if inferred else '',
              '|',' '.join(f'{key}={display(values[key])}' for key in
                ('views','views7','imp7','reach_n','ctr7','pct7','avg7','r30','r60','r50','sub7',
                 'browse','suggested','search','do','de','hit_from','det_related','studio','studio_impr',
                 'studio_ctr','latest','cum_pct','pct_minutes','studio_pct')))
    for c in CHANNELS:
        previous = None
        for x in sorted((r for r in data if r['canal']==c and not r['inferred']),key=lambda r:r['pub']):
            x['gap'] = (x['pub']-previous).days if previous else None
            previous = x['pub']

    print('\n## Correlações')
    print('| Cruzamento | Canal | n | ρ | IC 95% | Força |')
    print('|---|---|---:|---:|---|---|')
    fields = [('imp14','views14'),('c0','imp14'),('imp7','views7'),('ctr7','views7'),('ctr7','imp7'),('p0','v1'),('p0','i1'),
              ('c0','v1'),('c0','i1'),('i0','i1'),('v0','v1'),
              *((metric,outcome) for metric in ('pct7','avg7','length','r30','r60','r50',
                'browse','suggested','search','own','third','titlefull','thumbobj','fame','mafia',
                'promise','thumbtime','weekend','gap','sub7') for outcome in ('views7','imp7'))]
    for a,b in fields:
        for ch in (*CHANNELS,'Todos','Dossier sem Cosa Nostra'):
            if ch=='Dossier sem Cosa Nostra' and (a,b) not in {
                   ('imp7','views7'),('c0','i1'),('pct7','views7'),('pct7','imp7'),
                   ('r30','views7'),('suggested','views7'),('promise','views7')}:
                continue
            selected = [r for r in data if (r['canal']==ch or ch=='Todos'
                        or (ch=='Dossier sem Cosa Nostra' and r['canal']=='dossie-es' and r['id']!=HIT))
                        and r.get(a) is not None and r.get(b) is not None]
            pairs = [(r[a],r[b]) for r in selected]
            n = len(pairs)
            point,lo,hi,valid = estimate(pairs)
            if point is None:
                force = 'Sem estimativa'
            elif n>=8 and lo is not None and lo*hi>0 and abs(point)>=.7:
                force = 'Forte descritivo'
            elif n>=5 and abs(point)>=.35:
                force = 'Sugestivo'
            else:
                force = 'Anedótico/fraco'
            ci = f'[{fmt(lo)}; {fmt(hi)}]' if lo is not None else '—'
            print(f'| {a} × {b} | {ch} | {n} | {fmt(point)} | {ci} | {force} |')
    print('\n## Trajetórias (cada linha é uma semana de idade; última pode estar censurada)')
    for r in data:
        i,pub=r['id'],r['pub']
        buckets=[]
        for a in range(0,max((REACH_END-pub).days,0)+1,7):
            b=a+6
            w=window(days[i],pub,a,b)
            rr=window(reach[i],pub,a,b)
            tr=window(traffic[i],pub,a,b)
            buckets.append(f'D{a}–{b}: V{int(total(w,"views")) if w else "—"}, I{int(total(rr,"impressoes")) if rr else "—"}, CTR{fmt(ctr(rr))}, sugest{int(total([x for x in tr if x["origem"]=="RELATED_VIDEO"],"views"))}')
        print(i,*buckets,sep=' | ')
    print('\n## Sequência Cosa Nostra e vizinhos')
    for offset in range(20):
        when=date(2026,11,9)+timedelta(days=offset)
        vals=[]
        for i in (HIT,'I_ehrH5Yrak','KxSpEtRs_h0','CbpoFdrqEBk','Qs-TusYCr-o','it37m7pz0hI','E1Rgm7jbE0g'):
            w=[x for x in days[i] if x['data']==str(when)]
            rr=[x for x in reach[i] if x['data']==str(when)]
            vals.append(f'{int(total(w,"views"))}/{int(total(rr,"impressoes"))}')
        print(when,*vals)
    print('IDs na ordem: Cosa Nostra, KGB, SS, Gestapo, CIA, Mossad, FBI; views/impressões')
    for c in CHANNELS:
        subset=[x for x in data if x['canal']==c]
        print(c,'n catálogo longo',len(subset),'n views',sum(x['views'] is not None for x in subset),
              'views Analytics',sum(x['views'] or 0 for x in subset),
              'origens identificadas próprias/terceiras',sum(x['do'] for x in subset),sum(x['de'] for x in subset))
        for dim in ('subscribedStatus','deviceType','country'):
            pop=snapshot(public[c,'',dim])
            print(c,dim,[(r['chave'],r['views'],r['viewer_pct']) for r in sorted(pop,key=lambda r:float(r['views'] or 0),reverse=True)[:5]])
    for i in (HIT,'I_ehrH5Yrak','KxSpEtRs_h0','5VbgQq8fhyI','FeSLzHvlkbo','5OZV77PbSw8'):
        print('ORIGEM',i,[(k,int(total(w,'impressoes')),fmt(ctr(w))) for k,w in
                         sorted(group(mix[i],lambda r:r['origem']).items())])
        print('REFERÊNCIAS',i,[(r['detalhe'],r['views'],r['detalhe_titulo'],r['detalhe_canal'])
                         for r in sorted(snapshot(detail[i]),key=lambda x:float(x['views']),reverse=True)[:5]])
    print('\n## Auditoria da coleta auxiliar')
    for r in data:
        row=collect.get(r['id'],{})
        if row.get('views_analytics') and float(row['views_analytics'])!=r['views']:
            print('Views divergentes',r['id'],row['views_analytics'],r['views'])
    for i in (HIT,'5VbgQq8fhyI','Donlim7AJMg','2WH4ducITO0'):
        print(i,'Analytics',int(total(days[i],'views')),'Reporting',int(total(reach[i],'impressoes')),
              fmt(ctr(reach[i])),'Data API', [(x['data'],x['views']) for x in sorted(metrics[i],key=lambda x:x['data'])[-3:]])
    print('Família máfia/cartel (Dossier), views7:',[(r['id'], r['views7'],int(r['id'] in MAFIA)) for r in data
          if r['canal']=='dossie-es' and r['views7'] is not None])


if __name__=='__main__':
    main()
