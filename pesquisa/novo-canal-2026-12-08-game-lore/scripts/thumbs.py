import csv, subprocess, os, sys
from PIL import Image, ImageDraw
R = list(csv.DictReader(open('videos.csv')))
os.makedirs('thumbs/raw', exist_ok=True)
tot = 0
for l, n in [('en',16),('es',8),('pt',8),('fr',8),('de',8)]:
    rs = sorted([r for r in R if r['idioma']==l], key=lambda r:-int(r['views']))[:n]
    if l=='en' and not any(r['id']=='J05aisOkqzI' for r in rs): rs.append({'id':'J05aisOkqzI','views':'89398','canal':'Story of X'})
    ims = []
    for r in rs:
        f = f'thumbs/raw/{r["id"]}.jpg'
        if not os.path.exists(f):
            for q in ('maxresdefault','hqdefault'):
                subprocess.run(['curl','-s','--max-time','20','--socks5-hostname','127.0.0.1:40000','-o',f,f'https://i.ytimg.com/vi/{r["id"]}/{q}.jpg'])
                if os.path.getsize(f) > 5000: break
        try: ims.append((Image.open(f).convert('RGB'), r))
        except Exception as e: print('falhou', r['id'])
    tot += len(ims)
    cols = 4; w, h = 400, 225; rows = (len(ims)+cols-1)//cols
    M = Image.new('RGB', (cols*w, rows*h), 'white')
    for i, (im, r) in enumerate(ims):
        im = im.resize((w, h)); d = ImageDraw.Draw(im); d.rectangle([0,0,150,16], fill='black'); d.text((3,2), f'{i+1} {int(r["views"])//1000}k {r["canal"][:14]}', fill='white')
        M.paste(im, ((i%cols)*w, (i//cols)*h))
    M.save(f'thumbs/mosaico-{l}.jpg', quality=70, optimize=True)
    open(f'thumbs/mosaico-{l}.txt','w').write('\n'.join(f'{i+1}\t{r["id"]}\t{r["canal"]}\t{r["views"]}' for i,(im,r) in enumerate(ims)))
    print(l, len(ims), os.path.getsize(f'thumbs/mosaico-{l}.jpg')//1024, 'KB')
print(tot)
