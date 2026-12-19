"""Prévia (esboço) da Thumb A mapa-lugar: lago de Itaipu + cânion do Paraná em relevo sombreado claro (Terrain Tiles z11).
Só para o crivo; a arte final é da etapa 2 (Remotion, satélite claro + relevo 3D oblíquo)."""
import math, os, sys, urllib.request, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
Z=11; C=os.path.expanduser("~/cache/itaipu012/tiles")
def txy(lat,lon):
    n=2**Z; return (lon+180)/360*n, (1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
def tile(x,y):
    f=f"{C}/{Z}_{x}_{y}.png"
    if not os.path.exists(f): open(f,"wb").write(urllib.request.urlopen(f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png",timeout=60).read())
    a=np.asarray(Image.open(f).convert("RGB")).astype(float); return a[...,0]*256+a[...,1]+a[...,2]/256-32768
W,S,E,N=-55.05,-25.95,-54.15,-24.95
x0,y0=txy(N,W); x1,y1=txy(S,E)
X0,Y0,X1,Y1=int(x0),int(y0),int(x1),int(y1)
H=np.vstack([np.hstack([tile(x,y) for x in range(X0,X1+1)]) for y in range(Y0,Y1+1)])
px0=int((x0-X0)*256); py0=int((y0-Y0)*256); px1=int((x1-X0)*256); py1=int((y1-Y0)*256)
H=H[py0:py1,px0:px1]
gy,gx=np.gradient(H); sl=np.pi/2-np.arctan(np.hypot(gx,gy)*0.5); asp=np.arctan2(-gx,gy)
az,alt=math.radians(315),math.radians(40)
hs=np.sin(alt)*np.sin(sl)+np.cos(alt)*np.cos(sl)*np.cos(az-asp); hs=np.clip(hs,0,1)
base=np.stack([0.80+0.15*hs,0.78+0.12*hs,0.62+0.10*hs],-1)  # terra clara (papel/oliva)
green=np.array([0.45,0.62,0.35]); base=base*0.55+green*0.45*hs[...,None]+0.1
lake=(H>215)&(H<223)&(np.hypot(gx,gy)<0.6)
river=(H<120)
img=(np.clip(base,0,1)*255).astype(np.uint8)
img[lake]=(40,150,230); img[river]=(63,216,255)
rv=np.array(Image.fromarray((river*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7)))>0; img[rv&~river]=(14,20,38)
im=Image.fromarray(img).resize((1280,720),Image.LANCZOS)
d=ImageDraw.Draw(im)
F="/home/hermes/workspace/fabrica-youtube/pesquisa/canal-clima-2026-11/identidade/fontes/"
import glob
anton=[f for f in glob.glob(F+"**/*.ttf",recursive=True) if "Anton" in f][0]
plex=[f for f in glob.glob(F+"**/*.ttf",recursive=True) if "PlexMono" in f.replace("-","") and "Bold" in f]
f1=ImageFont.truetype(anton,150); f2=ImageFont.truetype(plex[0] if plex else anton,40)
def t(xy,s,f,fill):
    d.text(xy,s,font=f,fill=fill,stroke_width=10,stroke_fill="#0E1426")
t((640,470),"ATÉ ONDE?",f1,"#FFD23F")
d.line([(560,250),(650,322)],fill="#FBF8F1",width=6)
t((380,200),"ITAIPU",f2,"#FBF8F1")
im.save(sys.argv[1],quality=88); im.resize((320,180),Image.LANCZOS).save(sys.argv[1].replace(".jpg","-320.jpg"),quality=88)
print("ok", H.shape)
