"""Prévia da Thumb C r3: bloco 3D em corte do vale do Paraná (relevo real, AWS Terrain Tiles z12),
visto de jusante: na frente o corte do cânion na Ponte da Amizade, ao fundo o lago de Itaipu no alto.
Só para o crivo; a arte final é da etapa 2 (Remotion/3D). Sem água inventada: o rio no nível de hoje."""
import math, os, sys, urllib.request, glob, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
Z=12; C=os.path.expanduser("~/cache/itaipu012/tiles")
def txy(lat,lon):
    n=2**Z; return (lon+180)/360*n, (1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
def tile(x,y):
    f=f"{C}/{Z}_{x}_{y}.png"
    if not os.path.exists(f): open(f,"wb").write(urllib.request.urlopen(f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png",timeout=60).read())
    a=np.asarray(Image.open(f).convert("RGB")).astype(float); return a[...,0]*256+a[...,1]+a[...,2]/256-32768
W,S,E,N=-54.665,-25.515,-54.525,-25.36
x0,y0=txy(N,W); x1,y1=txy(S,E); X0,Y0,X1,Y1=int(x0),int(y0),int(x1),int(y1)
H=np.vstack([np.hstack([tile(x,y) for x in range(X0,X1+1)]) for y in range(Y0,Y1+1)])
H=H[int((y0-Y0)*256):int((y1-Y0)*256), int((x0-X0)*256):int((x1-X0)*256)]
H=np.array(Image.fromarray(H.astype(np.float32)).filter(ImageFilter.MedianFilter(3)))
rows,cols=H.shape
gy,gx=np.gradient(H); sl=np.pi/2-np.arctan(np.hypot(gx,gy)*0.12); asp=np.arctan2(-gx,gy)
az,alt=math.radians(300),math.radians(35)
hs=np.clip(np.sin(alt)*np.sin(sl)+np.cos(alt)*np.cos(sl)*np.cos(az-asp),0,1)
riv=H<112; lake=(H>212)&(H<224)&(np.hypot(gx,gy)<0.35)
col=np.stack([0.42+0.45*hs,0.55+0.38*hs,0.30+0.30*hs],-1)
col[riv]=[0.25,0.85,1.0]; col[lake]=[0.16,0.55,0.88]
Wd,Hd=1280,720; SC=2.0
img=Image.new("RGB",(Wd,Hd)); d=ImageDraw.Draw(img)
for yy in range(Hd):  # céu
    t=yy/Hd; d.line([(0,yy),(Wd,yy)],fill=(int(120+100*t),int(170+70*t),int(225+20*t)))
sx=Wd/cols*1.05; ox=-Wd*0.025; base_bottom=Hd+40
VE=2.0
def scr(r,h):  # r: 0=fundo(norte) .. rows-1=frente(sul)
    depth=r/(rows-1)
    y=215+depth*430 - (h-60)*VE*(0.55+0.45*depth)*0.9
    return y
for r in range(rows):
    ys=scr(r,H[r]); cc=(np.clip(col[r]*(0.75+0.25*r/rows),0,1)*255).astype(int)
    for c in range(cols):
        x=ox+c*sx; d.line([(x,ys[c]),(x,ys[c]+8)],fill=tuple(cc[c]),width=int(sx)+2)
# face do corte (frente)
r=rows-1; ys=scr(r,H[r]); bot=scr(r,np.full(cols,-200.0))
for c in range(cols):
    x=ox+c*sx
    for k,(a,b,cor) in enumerate([(0,0.18,(120,84,52)),(0.18,0.55,(74,58,52)),(0.55,1.0,(48,40,40))]):
        y_a=ys[c]+(bot[c]-ys[c])*a; y_b=ys[c]+(bot[c]-ys[c])*b
        d.line([(x,y_a),(x,y_b)],fill=cor,width=int(sx)+2)
    if H[r][c]<112: d.line([(x,ys[c]),(x,ys[c]+10)],fill=(63,216,255),width=int(sx)+2)
img=img.filter(ImageFilter.SMOOTH)
d=ImageDraw.Draw(img)
F="/home/hermes/workspace/fabrica-youtube/pesquisa/canal-clima-2026-11/identidade/fontes/"
anton=[f for f in glob.glob(F+"**/*.ttf",recursive=True) if "Anton" in f][0]
plex=[f for f in glob.glob(F+"**/*.ttf",recursive=True) if "PlexMono" in f.replace("-","") and "Bold" in f]
fb=ImageFont.truetype(anton,170); fs=ImageFont.truetype(plex[0] if plex else anton,34)
# régua do cânion no corte: borda -> rio
cmin=int(np.argmin(H[r])); xr=ox+cmin*sx
rim=float(min(H[r][:cmin].max(),H[r][cmin:].max())); rio=float(H[r][cmin])
y_top=scr(r,np.array([rim]))[0]; y_bot=scr(r,np.array([rio]))[0]
print("rim",rim,"rio",rio,"prof",rim-rio, "y",y_top,y_bot)
xl=xr+150
d.line([(xl,y_top),(xl,y_bot)],fill="#FBF8F1",width=7)
for yy in (y_top,y_bot): d.line([(xl-22,yy),(xl+22,yy)],fill="#FBF8F1",width=7)
def t(xy,s,f,fill,sw=10):
    d.text(xy,s,font=f,fill=fill,stroke_width=sw,stroke_fill="#0E1426")
t((xl+40,y_top-30),"+100 m",fb,"#FFD23F")
rd=int((25.408-25.36)/0.155*(rows-1)); cd=int((-54.589+54.665)/0.14*(cols-1))
yd=scr(rd,np.array([H[rd][cd]]))[0]; xd=ox+cd*sx
d.line([(xd,yd),(xd-150,yd+0)],fill="#FBF8F1",width=5); d.ellipse([xd-7,yd-7,xd+7,yd+7],fill="#FBF8F1")
t((xd-380,yd-60),"ITAIPU",ImageFont.truetype(anton,64),"#FBF8F1",7)
fz=ImageFont.truetype(plex[0] if plex else anton,20)
t((24,Hd-40),"relevo real (Terrain Tiles) · vertical 2x",fz,"#FBF8F1",4)
img.save(sys.argv[1],quality=88); img.resize((320,180),Image.LANCZOS).save(sys.argv[1].replace(".jpg","-320.jpg"),quality=88)
print(H.shape)
