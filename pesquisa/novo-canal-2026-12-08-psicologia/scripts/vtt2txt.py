import re,glob,os,csv,html
T={r["id"]:r for r in csv.DictReader(open("videos.csv"))}
for f in sorted(glob.glob(os.path.expanduser("~/cache/tmp/cap/*.vtt"))):
    id=os.path.basename(f).split(".")[0]; lines=[]; last=""
    for blk in open(f).read().split("\n\n"):
        L=[l for l in blk.split("\n") if l.strip()]
        if not L or "-->" not in L[0]: continue
        m=re.match(r"(\d+):(\d+):(\d+)",L[0]); t=int(m[1])*3600+int(m[2])*60+int(m[3])
        body=[html.unescape(re.sub(r"<[^>]+>","",l)).strip() for l in L[1:]]; body=[b for b in body if b]
        if not body: continue
        x=body[-1]
        if x==last or x in ("[music]","[Music]"): continue
        lines.append("[%d:%02d] %s"%(t//60,t%60,x)); last=x
    r=T.get(id,{})
    open("transcricoes/%s.txt"%id,"w").write("# %s · %s · %s views · legenda automática do YouTube (idioma original; não é Whisper)\n"%(r.get("canal","?"),r.get("titulo","?"),r.get("views","?"))+"\n".join(lines)+"\n")
    print(id,len(lines),sum(len(l.split())-1 for l in lines))
