import subprocess, sys, json, os, numpy as np
from PIL import Image, ImageDraw
T=os.environ['TMPDIR']+'/anim'; OUT=os.path.dirname(os.path.abspath(__file__))
CL=[('sox_a','J05aisOkqzI',38),('sox_b','J05aisOkqzI',358),('sox_c','J05aisOkqzI',131),('sox_d','J05aisOkqzI',500),
('bil_a','cB5AnPSKXr8',397),('bil_b','cB5AnPSKXr8',100),('bil_c','cB5AnPSKXr8',300),
('kino_a','7faIg38uyCQ',992),('kino_b','7faIg38uyCQ',859),('kino_c','7faIg38uyCQ',437),('nik_a','ySkFwNVdsPo',200)]
W,H=214,120
res={}
for n,id,s in CL:
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-t','10','-i',f'{T}/{id}.mp4','-vf',f'scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(np.float32)
    d=np.abs(np.diff(a,axis=0)).mean(axis=(1,2))   # 30fps
    cuts=int((d>12).sum())
    hold=float((d<0.15).mean())          # frames identical to previous
    small=float(((d>=0.15)&(d<1.0)).mean())
    # runs: group of consecutive frames separated by "change" (d>=0.5, <12) -> frames per pose
    ch=np.where((d>=0.5)&(d<12))[0]
    gaps=np.diff(ch); 
    runs=[]; r=1
    for x in d[:]:
        if x<0.5: r+=1
        else: runs.append(r); r=1
    runs=np.array(runs)
    # step test: of changes, how many are isolated (neighbors static) => stepped/limited animation
    iso=0;tot=0
    for i in ch:
        tot+=1
        if (i==0 or d[i-1]<0.5) and (i+1>=len(d) or d[i+1]<0.5): iso+=1
    # global motion energy: frames with continuous change (>=3 consecutive d>=0.5)
    cont=0;c=0
    for x in d:
        if 0.5<=x<12: c+=1
        else:
            if c>=3: cont+=c
            c=0
    if c>=3: cont+=c
    res[n]=dict(video=id,start=s,frames=len(a),cuts=cuts,hold_frac=round(hold,2),small_frac=round(small,2),isolated_change_frac=round(iso/max(tot,1),2),continuous_motion_frac=round(cont/len(d),2),median_run_frames=float(np.median(runs)) if len(runs) else 0,mean_d=round(float(d.mean()),2))
    # grade 12 fps
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-t','10','-i',f'{T}/{id}.mp4','-vf','fps=12,scale=160:90','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    f=np.frombuffer(raw,np.uint8).reshape(-1,90,160,3)[:120]
    cols=10; rows=(len(f)+cols-1)//cols
    g=Image.new('RGB',(cols*160,rows*90))
    dr=ImageDraw.Draw(g)
    for i,fr in enumerate(f):
        g.paste(Image.fromarray(fr),((i%cols)*160,(i//cols)*90)); dr.text(((i%cols)*160+2,(i//cols)*90+2),str(i),fill=(255,255,0))
    g.save(f'{OUT}/grades/{n}.jpg',quality=72)
    # also save diff series
    res[n]['d30']=[round(float(x),1) for x in d]
json.dump(res,open(f'{OUT}/metricas.json','w'))
for n,v in res.items():
    print(n,{k:x for k,x in v.items() if k!='d30'})
