# Composição da identidade (10/12/2026). Lê as bases de T (no job: $TMPDIR/ftd; cópias em ./ com A1-4.jpg, C3.jpg, C5.jpg) e grava em O.
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
T='/home/hermes/cache/tmp/ftd/'; O='/home/hermes/workspace/fabrica-youtube/canais/sensitive-en/identidade/'
F='/home/hermes/workspace/fabrica-youtube/canais/sensitive-en/remotion/public/fonts/'
PAPEL=(237,230,216); OCRE=(201,150,46); TINTA=(27,34,48)
def font(nome,tam,peso=None):
    f=ImageFont.truetype(F+nome,tam)
    if peso:
        try: f.set_variation_by_axes([peso])
        except Exception as e: print('var',e)
    return f
# ---------- avatares
crops={1:(0.49,0.47,0.92),2:(0.50,0.55,0.95),3:(0.50,0.47,0.92),4:(0.50,0.40,0.80)}
for i,(cx,cy,s) in crops.items():
    im=Image.open(f'{T}out/A{i}.jpg').convert('RGB'); W=im.width; d=s*W
    x0=max(0,min(W-d,cx*W-d/2)); y0=max(0,min(W-d,cy*W-d/2))
    im=im.crop((int(x0),int(y0),int(x0+d),int(y0+d))).resize((800,800),Image.LANCZOS)
    im=ImageEnhance.Contrast(im).enhance(1.08)
    im.save(f'{O}avatar-{i}.png',optimize=True)
def circ(im,n):
    a=im.resize((n*4,n*4),Image.LANCZOS); m=Image.new('L',a.size,0); ImageDraw.Draw(m).ellipse((0,0)+a.size,fill=255)
    a=a.resize((n,n),Image.LANCZOS); m=m.resize((n,n),Image.LANCZOS); return a,m
rows=4; P=Image.new('RGB',(1500,rows*460+80),(30,30,34)); d=ImageDraw.Draw(P); fl=font('CormorantGaramond-VF.ttf',40,600)
d.text((30,20),'Feels Too Deeply · avatar (800×800; círculo a 98 px e 40 px, fundo claro e escuro)',font=fl,fill=PAPEL)
for r in range(rows):
    i=r+1; y=80+r*460; im=Image.open(f'{O}avatar-{i}.png')
    P.paste(im.resize((420,420)),(30,y)); d.text((470,y),f'avatar-{i}',font=fl,fill=OCRE)
    a,m=circ(im,420); P.paste(a,(480,y+0),m) if False else None
    for k,(bg,x0) in enumerate([((249,249,249),500),((15,15,15),1000)]):
        d.rectangle((x0,y+60,x0+460,y+400),fill=bg)
        a,m=circ(im,300); P.paste(a,(x0+20,y+80),m)
        a,m=circ(im,98); P.paste(a,(x0+340,y+90),m)
        a,m=circ(im,40); P.paste(a,(x0+369,y+240),m)
P.save(f'{O}avatar-opcoes.jpg',quality=88)
# ---------- capas
def capa(base,escala,x0,y0,tx,ty,saida,grad):
    im=Image.open(T+'capa/'+base).convert('RGB'); W=int(im.width*escala); H=int(im.height*escala)
    im=im.resize((W,H),Image.LANCZOS).crop((x0,y0,x0+2560,y0+1440))
    # escurece atrás do texto (degradê horizontal suave)
    g=Image.new('L',(2560,1440),0); gd=ImageDraw.Draw(g)
    gx0,gx1,gy0,gy1=grad; gd.rectangle((gx0,gy0,gx1,gy1),fill=int(255*0.55)); g=g.filter(ImageFilter.GaussianBlur(160))
    im=Image.composite(Image.new('RGB',im.size,TINTA),im,g)
    d=ImageDraw.Draw(im)
    fn=font('CormorantGaramond-VF.ttf',152,600); ft=font('CormorantGaramond-Italic-VF.ttf',58,500)
    nome='Feels Too Deeply'; linha='Psychology for people who feel everything.'
    for dx,dy in [(0,4)]:
        d.text((tx+dx,ty+dy),nome,font=fn,fill=(10,12,18))
    d.text((tx,ty),nome,font=fn,fill=PAPEL)
    bb=d.textbbox((tx,ty),nome,font=fn); yl=bb[3]+34
    d.line((tx+4,yl,tx+120,yl),fill=OCRE,width=4)
    d.text((tx+2,yl+22),linha,font=ft,fill=(222,214,198))
    bt=d.textbbox((tx+2,yl+22),linha,font=ft)
    print(saida,'nome',bb,'linha',bt)
    im.save(O+saida,quality=90)
capa('C3.jpg',1.8,102,0,560,575,'capa-1.jpg',(380,1720,440,960))
capa('C5.jpg',1.6667,0,0,540,560,'capa-2.jpg',(330,1500,420,1000))
# prancha das capas
P=Image.new('RGB',(1360,2*800+90),(30,30,34)); d=ImageDraw.Draw(P)
d.text((30,20),'Feels Too Deeply · capa 2560×1440 · recortes: TV (inteira), desktop 2560×423, celular 1546×423 (área segura)',font=font('CormorantGaramond-VF.ttf',30,600),fill=PAPEL)
for k in range(2):
    im=Image.open(f'{O}capa-{k+1}.jpg').resize((1280,720)); dd=ImageDraw.Draw(im); s=0.5
    dd.rectangle((0,0,1279,719),outline=(154,166,178),width=3)
    dd.rectangle((0,(1440-423)/2*s,1279,(1440+423)/2*s),outline=(120,200,255),width=3)
    dd.rectangle(((2560-1546)/2*s,(1440-423)/2*s,(2560+1546)/2*s,(1440+423)/2*s),outline=(244,184,64),width=4)
    lf=font('CormorantGaramond-VF.ttf',26,600)
    dd.text((10,8),'TV (inteira)',font=lf,fill=(154,166,178)); dd.text((10,(1440-423)/2*s+6),'desktop',font=lf,fill=(120,200,255))
    dd.text(((2560-1546)/2*s+8,(1440+423)/2*s+6),'celular / área segura',font=lf,fill=(244,184,64))
    y=70+k*800; P.paste(im,(40,y)); d.text((40,y+725),f'capa-{k+1}',font=font('CormorantGaramond-VF.ttf',40,600),fill=OCRE)
P.save(f'{O}capa-opcoes.jpg',quality=88)
