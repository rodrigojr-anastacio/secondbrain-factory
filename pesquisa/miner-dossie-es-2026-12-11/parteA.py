import subprocess, csv, io, collections, datetime as dt
def q(sql):
    o = subprocess.run(["psql","-d","vida","--csv","-c",sql],capture_output=True,text=True,check=True).stdout
    return list(csv.DictReader(io.StringIO(o)))
C="dossie-es"
D=lambda s: dt.date.fromisoformat(s[:10])
vids = q(f"select id,numero,titulo,status,youtube_id,publicado_em,duracao_s from youtube.videos where canal_slug='{C}' and coalesce(youtube_id,'')<>''")
yt = {v['youtube_id']:v for v in vids}
dia = q(f"select video_id,data,views,minutos,duracao_media_s,pct_media,inscritos_ganhos,likes,comentarios from youtube.analytics_video_dia where canal_slug='{C}'")
alc = q(f"select video_id,data,impressoes,ctr from youtube.alcance_diario where canal_slug='{C}' and origem=''")
traf = q(f"select video_id,origem,sum(views) v from youtube.analytics_trafego where canal_slug='{C}' group by 1,2")
det = q(f"select video_id,tipo,detalhe,detalhe_titulo,detalhe_canal,views from youtube.analytics_trafego_detalhe where canal_slug='{C}' and rodada=(select max(rodada) from youtube.analytics_trafego_detalhe where canal_slug='{C}')")
ret = q(f"select video_id,ratio,audiencia_ratio from youtube.analytics_retencao where canal_slug='{C}' and rodada=(select max(rodada) from youtube.analytics_retencao where canal_slug='{C}') order by video_id,ratio")
var = q("select v.youtube_id,e.letra,e.padrao_titulo,e.padrao_thumb,e.thumb_texto,e.titulo,e.vencedora,e.share_pct,e.origem from youtube.embalagem_variantes e join youtube.videos v on v.id=e.video_id where v.canal_slug='dossie-es' order by v.numero,e.letra")
cont = {r['video_id']:r for r in q(f"select video_id,max(views) views from youtube.videos_contador where canal_slug='{C}' group by 1")}
sv = q(f"select youtube_id,exportado_em,views,impressoes,ctr_pct,pct_visualizada,media_assistida_s,periodo_inicio,periodo_fim from youtube.studio_video where canal_slug='{C}' order by exportado_em")
DAYS=collections.defaultdict(dict)
for r in dia: DAYS[r['video_id']][D(r['data'])]=r
ALC=collections.defaultdict(dict)
for r in alc: ALC[r['video_id']][D(r['data'])]=r
ids = sorted(set(DAYS)|set(yt))
last = max(D(r['data']) for r in dia)
def pub(i):
    v=yt.get(i)
    if v and v['publicado_em']: return D(v['publicado_em'])
    ds=[d for d,r in DAYS[i].items() if int(r['views'] or 0)>0]
    return min(ds) if ds else None
def num(x): return float(x) if x not in ('',None) else 0.0
out=[]
for i in ids:
    p=pub(i); v=yt.get(i,{})
    days=DAYS[i]; tot=sum(int(r['views'] or 0) for r in days.values())
    def win(n): return sum(int(r['views'] or 0) for d,r in days.items() if p and p<=d<p+dt.timedelta(days=n))
    imp=sum(num(r['impressoes']) for r in ALC[i].values())
    clk=sum(num(r['impressoes'])*num(r['ctr']) for r in ALC[i].values())
    imp7=sum(num(r['impressoes']) for d,r in ALC[i].items() if p and p<=d<p+dt.timedelta(days=7))
    clk7=sum(num(r['impressoes'])*num(r['ctr']) for d,r in ALC[i].items() if p and p<=d<p+dt.timedelta(days=7))
    mins=sum(num(r['minutos']) for r in days.values())
    pcts=[(num(r['pct_media']),int(r['views'] or 0)) for r in days.values() if int(r['views'] or 0)>0 and r['pct_media']!='']
    pct=sum(a*b for a,b in pcts)/sum(b for a,b in pcts) if pcts else ''
    durm=[(num(r['duracao_media_s']),int(r['views'] or 0)) for r in days.values() if int(r['views'] or 0)>0 and r['duracao_media_s']!='']
    avg_s=sum(a*b for a,b in durm)/sum(b for a,b in durm) if durm else ''
    dur=v.get('duracao_s') or (round(avg_s/(pct/100)) if pct and avg_s else '')
    # retenção 60s
    R=[(num(r['ratio']),num(r['audiencia_ratio'])) for r in ret if r['video_id']==i]
    r60=''; 
    if R and dur:
        t=min(60/float(dur),1.0)
        lo=[x for x in R if x[0]<=t]; hi=[x for x in R if x[0]>=t]
        if lo and hi:
            a,b=lo[-1],hi[0]; r60=round(a[1] if a[0]==b[0] else a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0]),4)
    t5=next((a for r_,a in R if abs(r_-0.05)<1e-6),'')
    t10=next((a for r_,a in R if abs(r_-0.10)<1e-6),'')
    tr={r['origem']:int(r['v']) for r in traf if r['video_id']==i}; ttot=sum(tr.values()) or 1
    d_=[r for r in det if r['video_id']==i]
    srch=sorted([r for r in d_ if r['tipo']=='YT_SEARCH'],key=lambda r:-int(r['views']))[:3]
    rel=sorted([r for r in d_ if r['tipo']=='RELATED_VIDEO'],key=lambda r:-int(r['views']))[:3]
    vw=[x for x in var if x['youtube_id']==i]
    win_=[x for x in vw if x['vencedora']=='t']
    out.append(dict(youtube_id=i,numero=v.get('numero',''),titulo=v.get('titulo',''),publicado=p,dur_s=dur,
      views_total_analytics=tot,views_contador=cont.get(i,{}).get('views',''),views_48h=win(2),views_7d=win(7),views_28d=win(28),
      impressoes=int(imp),ctr_pct=round(100*clk/imp,2) if imp else '',impressoes_7d=int(imp7),ctr_7d_pct=round(100*clk7/imp7,2) if imp7 else '',
      horas=round(mins/60,1),pct_media_assistida=round(pct,1) if pct!='' else '',media_assistida_s=round(avg_s) if avg_s!='' else '',
      ret_5pct_video=t5,ret_10pct_video=t10,ret_60s=r60,
      trafego_busca_pct=round(100*tr.get('YT_SEARCH',0)/ttot,1),trafego_sugeridos_pct=round(100*tr.get('RELATED_VIDEO',0)/ttot,1),
      trafego_navegacao_pct=round(100*(tr.get('NO_LINK_OTHER',0)+tr.get('YT_OTHER_PAGE',0)+tr.get('SUBSCRIBER',0)+tr.get('NOTIFICATION',0))/ttot,1),
      trafego_canal_pct=round(100*tr.get('YT_CHANNEL',0)/ttot,1),trafego_shorts_pct=round(100*tr.get('SHORTS',0)/ttot,1),trafego_ext_pct=round(100*tr.get('EXT_URL',0)/ttot,1),
      top_busca=' | '.join(f"{r['detalhe']} ({r['views']})" for r in srch),top_relacionados=' | '.join(f"{(r['detalhe_titulo'] or r['detalhe'])[:50]} - {r['detalhe_canal']} ({r['views']})" for r in rel),
      ab_vencedora=';'.join(f"{x['letra']}:{x['titulo']}|thumb:{x['thumb_texto']}|{x['padrao_thumb']}|share {x['share_pct']}%" for x in win_),
      ab_variantes=len(vw),inscritos_ganhos=sum(int(r['inscritos_ganhos'] or 0) for r in days.values())))
out.sort(key=lambda r:(str(r['publicado']),))
w=csv.DictWriter(open('nossos-videos.csv','w',newline=''),fieldnames=list(out[0]));w.writeheader();w.writerows(out)
# studio snapshots
w=csv.DictWriter(open('nossos-studio-snapshots.csv','w',newline=''),fieldnames=list(sv[0])+['titulo']);w.writeheader()
for r in sv: r['titulo']=yt.get(r['youtube_id'],{}).get('titulo','');w.writerow(r)
# variantes todas
w=csv.DictWriter(open('nossos-ab-variantes.csv','w',newline=''),fieldnames=list(var[0])+['video_titulo']);w.writeheader()
for r in var: r['video_titulo']=yt.get(r['youtube_id'],{}).get('titulo','');w.writerow(r)
# tendência semanal: canal e por vídeo
mc=q("select data,inscritos,views,videos from youtube.metricas_canal where channel_id=(select channel_id from youtube.canais where slug='dossie-es') order by data")
def wk(d): return d-dt.timedelta(days=d.weekday())
W=collections.defaultdict(lambda:dict(views=0,imp=0,clk=0,subs=0,novos=0))
for i in ids:
    for d,r in DAYS[i].items():
        W[wk(d)]['views']+=int(r['views'] or 0); W[wk(d)]['subs']+=int(r['inscritos_ganhos'] or 0)
    for d,r in ALC[i].items():
        W[wk(d)]['imp']+=num(r['impressoes']); W[wk(d)]['clk']+=num(r['impressoes'])*num(r['ctr'])
for i in ids:
    p=pub(i)
    if p: W[wk(p)]['novos']+=1
insc={}
for r in mc: insc[wk(D(r['data']))]=(r['inscritos'],r['views'],r['videos'])
rows=[]
for k in sorted(W):
    x=W[k]; rows.append(dict(semana_inicio=k,views_semana=x['views'],impressoes=int(x['imp']),ctr_pct=round(100*x['clk']/x['imp'],2) if x['imp'] else '',inscritos_ganhos=x['subs'],videos_publicados_na_semana=x['novos'],inscritos_total_fim_semana=insc.get(k,('',))[0],views_total_canal=insc.get(k,('','',''))[1]))
w=csv.DictWriter(open('nossos-tendencia.csv','w',newline=''),fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
# diário canal
dd=collections.defaultdict(lambda:[0,0,0])
for i in ids:
    for d,r in DAYS[i].items(): dd[d][0]+=int(r['views'] or 0)
    for d,r in ALC[i].items(): dd[d][1]+=num(r['impressoes']); dd[d][2]+=num(r['impressoes'])*num(r['ctr'])
w=csv.writer(open('nossos-tendencia-diaria.csv','w',newline=''));w.writerow(['data','views','impressoes','ctr_pct'])
for d in sorted(dd): w.writerow([d,dd[d][0],int(dd[d][1]),round(100*dd[d][2]/dd[d][1],2) if dd[d][1] else ''])
# views por vídeo por dias desde publicação (semana 1..n)
w=csv.writer(open('nossos-videos-curva-semanal.csv','w',newline=''));w.writerow(['youtube_id','titulo','publicado','sem1','sem2','sem3','sem4','sem5'])
for r in out:
    p=r['publicado']
    if not p: continue
    s=[sum(int(x['views'] or 0) for d,x in DAYS[r['youtube_id']].items() if p+dt.timedelta(days=7*k)<=d<p+dt.timedelta(days=7*(k+1))) for k in range(5)]
    w.writerow([r['youtube_id'],r['titulo'],p]+s)
print(last,len(out))
