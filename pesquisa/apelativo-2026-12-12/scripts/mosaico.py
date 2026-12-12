"""Baixa as thumbs (via WARP) dos outliers da seleção (sem clipes/infantil/TV) e monta mosaicos 6x4 numerados."""
import csv, re, subprocess, os, sys
from PIL import Image, ImageDraw
rows=[r for r in csv.DictReader(open('outliers-selecao.csv')) if not re.search(r'ClipZone|JoBlo|Smile and Learn|El 13|TV Brasil|g1|Lectures|Débora|Food Mark|MsMojo|Canal 13',r['canal']+r['titulo'])][:72]
ok=[]
for r in rows:
    p=f"thumbs/{r['id']}.jpg"
    if not os.path.exists(p):
        subprocess.run(['curl','-s','-m','20','-x','socks5h://127.0.0.1:40000','-o',p,f"https://i.ytimg.com/vi/{r['id']}/hqdefault.jpg"])
    if os.path.exists(p) and os.path.getsize(p)>3000: ok.append(r)
w=csv.writer(open('mosaicos/indice.csv','w')); w.writerow(['mosaico','pos','n_selecao','id','titulo','canal','x_mediana'])
for m in range(0,len(ok),24):
    M=Image.new('RGB',(6*320,4*180),'black'); d=ImageDraw.Draw(M)
    for i,r in enumerate(ok[m:m+24]):
        im=Image.open(f"thumbs/{r['id']}.jpg").convert('RGB'); W,H=im.size
        im=im.crop((0,(H-W*9//16)//2,W,(H-W*9//16)//2+W*9//16)).resize((320,180))
        x,y=(i%6)*320,(i//6)*180; M.paste(im,(x,y))
        d.rectangle((x,y,x+44,y+18),fill='yellow'); d.text((x+3,y+3),f"{i+1} {float(r['x_mediana']):.0f}x",fill='black')
        w.writerow([m//24+1,i+1,r['n'],r['id'],r['titulo'],r['canal'],r['x_mediana']])
    M.save(f"mosaicos/mosaico-{m//24+1}.jpg",quality=80)
print(len(ok))
