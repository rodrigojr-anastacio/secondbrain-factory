import csv, re, subprocess, os, glob, datetime as dt, json
OUT=os.path.expanduser('~/workspace/fabrica-youtube/relatorios/algoritmo-yt-2026-12-03/dados')
ROOT=os.path.expanduser('~/workspace/fabrica-youtube')
def q(sql):
    r=subprocess.run(['psql','-d','vida','-At','-F','\t','-c',sql],capture_output=True,text=True,check=True).stdout
    return [l.split('\t') for l in r.splitlines() if l!='']
HOJE=dt.date(2026,12,3)
vids=q("""select canal_slug,coalesce(numero::text,''),youtube_id,publicado_em,coalesce(duracao_s::text,''),coalesce(pasta,''),titulo from youtube.videos where status='publicado' and canal_slug in ('dossie-es','em-relevo','come-again','lugares-guerra-en') order by 1,2,4""")
# Studio CSV
def hms(s):
    p=s.split(':'); return int(p[0])*3600+int(p[1])*60+int(p[2]) if len(p)==3 else None
def num(s):
    s=s.strip()
    if s in('',): return None
    try: return float(s)
    except: return None
studio={}  # id -> (arquivo, dict)
up=os.path.expanduser('~/.claude/uploads/c02cdd42-3eef-4721-bf30-f89d53546f48/')
files=sorted(glob.glob(up+'*Dados_da_tabela.csv'),key=os.path.getmtime)
for f in files:
    mt=dt.date.fromtimestamp(os.path.getmtime(f))
    for r in csv.DictReader(open(f,encoding='utf-8')):
        i=r['Conteúdo'].strip()
        if i=='Total' or not i: continue
        if 'Impressões de miniaturas' not in r: continue
        studio[i]=(os.path.basename(f),mt,r)   # mais recente vence
have={v[2] for v in vids}
for i,(arq,mt,row) in studio.items():
    if i not in have and arq.startswith('81bca5c7'):
        d=dt.datetime.strptime(row['Horário de publicação do vídeo'].strip(),'%b %d, %Y').date()
        vids.append(['dossie-es','',i,d.isoformat(),'','',row['Título do vídeo']+' [fora de youtube.videos; via CSV Studio]'])
# embalagem
var=q("""select v.youtube_id,e.letra,e.titulo,e.padrao_titulo,e.padrao_thumb from youtube.embalagem_variantes e join youtube.videos v on v.id=e.video_id where v.youtube_id is not null""")
snap=dict((a,b) for a,b in q("select distinct on (youtube_id) youtube_id,titulo from youtube.embalagem_snapshot order by youtube_id,data desc"))
def norm(s): return re.sub(r'\W+','',s.lower())
varmap={}
for yid,l,t,pt,ph in var: varmap.setdefault(yid,[]).append((l,t,pt,ph))
# tema conhecido <=2 palavras (classificacao manual pelo titulo, ver COLETA.md)
conhecido={'Qs-TusYCr-o':'sim','it37m7pz0hI':'sim','E1Rgm7jbE0g':'sim','gmA0LkJqf_U':'sim','DBLonwmeQ7c':'sim','KxSpEtRs_h0':'parcial','111PXDNOmCU':'sim','CbpoFdrqEBk':'sim','XYhZGpBGjQ0':'sim','YKZ-ZPk5TNM':'sim','I_ehrH5Yrak':'sim','lypeCOdLxjA':'sim','lznXz53WRo8':'sim','1TwfmhQiMY8':'sim','Donlim7AJMg':'sim','4F8D2ewEXbM':'parcial','NxbsgyBJePg':'sim'}
rows=[]
for canal,num_,yid,pub,dur,pasta,tit in vids:
    pub=dt.date.fromisoformat(pub)
    if not dur and yid in studio: dur=str(int(num(studio[yid][2]['Duração']) or 0))
    r={'canal':canal,'numero':num_,'youtube_id':yid,'publicado_em':pub,'dias_desde_pub':(HOJE-pub).days,'titulo_no_ar':snap.get(yid,tit)}
    a=(q(f"select sum(views),sum(minutos),sum(inscritos_ganhos),sum(likes),sum(comentarios),sum(compartilhamentos),min(data),max(data),sum(engaged_views) from youtube.analytics_video_dia where video_id='{yid}'") or [[None]*9])[0]
    v=float(a[0]) if a[0] else None
    r['views_analytics']=int(v) if v else ''
    r['analytics_ate']=a[7]
    mv=q(f"select views,media_assistida_s,pct_assistido from youtube.metricas_video where youtube_id='{yid}' order by data desc limit 1")
    r['views_dataapi_hoje']=mv[0][0] if mv else ''
    r['dur_video_s']=dur
    if v and a[1]:
        r['dur_media_s']=round(float(a[1])*60/v,1)
        r['pct_assistido_calc']=round(float(a[1])*60/v/float(dur)*100,2) if dur else ''
    else: r['dur_media_s']=r['pct_assistido_calc']=''
    r['inscritos_ganhos']=a[2] or ''
    r['inscritos_por_mil_views']=round(float(a[2])/v*1000,2) if v and a[2] else ''
    r['likes_por_mil']=round(float(a[3])/v*1000,2) if v and a[3] else ''
    r['compart_por_mil']=round(float(a[5])/v*1000,2) if v and a[5] else ''
    # studio
    s=studio.get(yid)
    if s:
        arq,mt,row=s
        r['studio_arquivo']=arq; r['studio_data']=mt
        r['impressoes']=int(num(row['Impressões de miniaturas']) or 0) if num(row['Impressões de miniaturas']) is not None else ''
        r['ctr_pct']=num(row['Taxa de cliques na miniatura (%)'])
        r['studio_views']=num(row['Visualizações'])
        r['studio_pct_visualizada']=num(row.get('Porcentagem visualizada média (%)','') or '')
        r['studio_dur_media_s']=hms(row['Duração média da visualização'])
        r['studio_espectadores_unicos']=num(row.get('Espectadores únicos',''))
        r['studio_novos_espectadores']=num(row.get('Novos espectadores','') or '')
    # retencao
    _l=q(f"select max(lido_em) from youtube.analytics_retencao where video_id='{yid}'"); lido=_l[0][0] if _l else None
    if lido and dur:
        ret=dict((float(x),float(y)) for x,y in q(f"select ratio,audiencia_ratio from youtube.analytics_retencao where video_id='{yid}' and lido_em='{lido}'"))
        def at(sec):
            rt=round(sec/float(dur),2)
            return ret.get(min(max(rt,0.01),1.0)) if ret else None
        r['ret_lido_em']=lido
        r['ret_30s']=at(30); r['ret_60s']=at(60); r['ret_50pct_video']=ret.get(0.5)
    # trafego
    tr=q(f"select origem,sum(views) from youtube.analytics_trafego where video_id='{yid}' group by 1")
    tot=sum(float(x[1]) for x in tr)
    for o in ['YT_SEARCH','RELATED_VIDEO','SUBSCRIBER','YT_OTHER_PAGE','YT_CHANNEL','NO_LINK_OTHER','EXT_URL','PLAYLIST','NOTIFICATION','END_SCREEN']:
        x=[float(b) for a_,b in tr if a_==o]
        r['trf_'+o]=round(x[0]/tot*100,1) if tot and x else (0 if tot else '')
    r['trf_total_views']=int(tot) if tot else ''
    # embalagem
    vs=varmap.get(yid,[])
    t_no_ar=norm(snap.get(yid,tit))
    m=[x for x in vs if norm(x[1])==t_no_ar]
    if m: r['embalagem_casada']='titulo_igual'; r['padrao_titulo']=m[0][2]; r['padrao_thumb']=m[0][3]; r['variante']=m[0][0]
    elif vs: r['embalagem_casada']='nao_casou(titulo mudou?)'; r['padrao_titulo']=r['padrao_thumb']=r['variante']=''
    else: r['embalagem_casada']='sem_variantes'; r['padrao_titulo']=r['padrao_thumb']=r['variante']=''
    r['tema_conhecido_2palavras']=conhecido.get(yid,'')
    # srt + QA
    wpm='';prom=''
    if pasta:
        for c in ['entrega/legendas.srt','out/legendas.srt','legendas.srt']:
            p=f"{ROOT}/{pasta}/{c}"
            if os.path.exists(p):
                txt=open(p,encoding='utf-8').read()
                blocks=[b for b in txt.split('\n\n') if '-->' in b]
                words=0
                for b in blocks:
                    ls=b.split('\n'); words+=len(' '.join(ls[2:]).split())
                end=blocks[-1].split('\n')[1].split('-->')[1].strip()
                h,mi,se=end.replace(',','.').split(':'); secs=int(h)*3600+int(mi)*60+float(se)
                wpm=round(words/(secs/60),0); break
        qa=f"{ROOT}/{pasta}/QA.md"
        if os.path.exists(qa):
            for l in open(qa,encoding='utf-8'):
                if re.search('promessa',l,re.I) and re.search(r'\d:\d\d',l):
                    prom=l.strip()[:300]; break
    r['wpm']=wpm; r['promessa_paga_qa_texto']=prom
    rows.append(r)
cols=[]
for r in rows:
    for k in r:
        if k not in cols: cols.append(k)
w=csv.DictWriter(open(OUT+'/videos.csv','w',newline='',encoding='utf-8'),fieldnames=cols)
w.writeheader(); w.writerows(rows)
print(len(rows),len(cols))
