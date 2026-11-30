import json,re,sys,bisect,statistics as st
IDS=['3Ika6QR1TPE','30jxZ2CMUHc','GgmUXIcYshE','GI_cNBkEc-E','2P87ieWQpRU','Wjq6nIOg0w4','PZxGZWeoNXE','ot51FtzLbK8']
OUT='/home/hermes/workspace/fabrica-youtube/canais/come-again/pesquisa/ritmo-2026-11-30/dados/'
def words(id):
    t=json.load(open(id+'.en.json3'));w=[]
    for e in t['events']:
        if 'segs' not in e: continue
        for s in e['segs']:
            u=s['utf8'].strip()
            if u and u!='\n': w.append((e['tStartMs']/1000+s.get('tOffsetMs',0)/1000,u))
    return w
def mmss(s): return f"{int(s//60)}:{int(s%60):02d}"
def heat(d):
    h=d.get('heatmap') or []
    if not h: return None
    v=[x['value'] for x in h]; 
    peaks=[(mmss(h[i]['start_time']),round(v[i],2)) for i in range(len(h)) if v[i]>=0.8 and v[i]>=max(v[max(0,i-3):i+4])]
    vales=[(mmss(h[i]['start_time']),round(v[i],2)) for i in range(len(h)) if v[i]<=0.2 and v[i]<=min(v[max(0,i-3):i+4])]
    return peaks,vales,v
def analyse(id,cutsfile=None,info=None,w=None,chap=None):
    d=info or json.load(open(id+'.info.json'));dur=d['duration']
    w=w or words(id);times=[x[0] for x in w]
    cuts=[float(x) for x in open(cutsfile or id+'.cuts.txt').read().split()]
    nw=len(w);r={'id':id,'titulo':d.get('title'),'dur':dur,'palavras':nw,'wpm':round(nw/(dur/60),1)}
    spoken=(times[-1]-times[0])/60; r['wpm_falado']=round(nw/spoken,1)
    r['trocas_total']=len(cuts);r['trocas_min']=round(len(cuts)/(dur/60),1)
    r['trocas_por_minuto']=[sum(1 for c in cuts if m*60<=c<(m+1)*60) for m in range(int(dur//60)+1)]
    r['trocas_hook_0_30']=sum(1 for c in cuts if c<30);r['trocas_hook_30_60']=sum(1 for c in cuts if 30<=c<60)
    r['wpm_30s']=[bisect.bisect_left(times,(i+1)*30)-bisect.bisect_left(times,i*30) for i in range(int(dur//30)+1)]
    r['wpm_30s']=[x*2 for x in r['wpm_30s']]
    ch=chap if chap is not None else [(c['start_time'],c['title']) for c in (d.get('chapters') or [])]
    r['capitulos']=[]
    for i,(s,tt) in enumerate(ch):
        e=ch[i+1][0] if i+1<len(ch) else dur
        a,b=bisect.bisect_left(times,s),bisect.bisect_left(times,e)
        ws=[x[1] for x in w[a:b]]
        r['capitulos'].append({'ini':mmss(s),'ini_s':s,'dur_s':round(e-s),'titulo':tt,'wpm':round(len(ws)/((e-s)/60)),'trocas_min':round(sum(1 for c in cuts if s<=c<e)/((e-s)/60),1),'abre':' '.join(ws[:28]),'fecha':' '.join(ws[-30:])})
    txt=' '.join(x[1] for x in w).lower()
    def pos(pat):
        return [mmss(times[bisect.bisect_left(range(0),0)] ) for _ in []]
    # ocorrências com tempo
    def occ(pat):
        out=[];
        # índice de caracteres -> tempo
        idx=0;cm=[]
        for t,u in w: cm.append((idx,t)); idx+=len(u)+1
        starts=[c[0] for c in cm]
        for m in re.finditer(pat,txt):
            k=bisect.bisect_right(starts,m.start())-1; out.append(round(cm[k][1]))
        return out
    r['but']=len(occ(r'\bbut\b'));r['but_while']=len(occ(r'\bbut while\b'));r['pergunta_retorica_aprox']=len(occ(r'\b(why|how|what|would you|did you|do you|could|was it|is it|can you)\b[^.]{0,80}\?')) 
    r['cta_ocorrencias_s']={k:occ(p) for k,p in {'subscribe':r'subscrib','comment':r'comment','like':r'\blike (the|this) video|hit (the )?like|smash','watch_next':r'watch next|next video|previous video|my last video|video on the screen','follow':r'follow'}.items()}
    r['hook_literal_60s']=' '.join(x[1] for x in w if x[0]<60)
    r['ultimos_45s']=' '.join(x[1] for x in w if x[0]>=times[-1]-45)
    hh=heat(d)
    if hh: r['heat_picos']=hh[0];r['heat_vales']=hh[1];r['heat_min']=round(min(hh[2]),2);r['heat_media']=round(st.mean(hh[2]),2);r['heat_0_30s']=round(st.mean([x for x,hm in zip(hh[2],d['heatmap']) if hm['end_time']<=30] or [0]),2)
    r['views']=d.get('view_count');r['likes']=d.get('like_count');r['coment']=d.get('comment_count');r['data']=d.get('upload_date');r['inscritos_canal']=d.get('channel_follower_count');r['canal']=d.get('channel')
    r['descricao_ini']=(d.get('description') or '')[:500]
    return r,w
if __name__=='__main__':
    for id in IDS:
        r,w=analyse(id)
        json.dump(r,open(OUT+id+'.analise.json','w'),indent=1,ensure_ascii=False)
        open(OUT+id+'.transcricao.txt','w').write('\n'.join(f"[{mmss(t)}] {u}" for t,u in [(w[i][0],' '.join(x[1] for x in w[i:i+25])) for i in range(0,len(w),25)]))
        d=json.load(open(id+'.info.json')); json.dump({'id':id,'title':d['title'],'heatmap':d.get('heatmap'),'chapters':d.get('chapters')},open(OUT+id+'.heatmap.json','w'))
        print(id,r['canal'],r['views'],r['dur'],r['wpm'],r['trocas_min'],[c['ini'] for c in r['capitulos']][:3],len(r['capitulos']),r.get('heat_vales'))
