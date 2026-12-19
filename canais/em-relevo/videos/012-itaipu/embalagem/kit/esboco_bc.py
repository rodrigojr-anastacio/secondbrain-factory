"""Esboços de LAYOUT (não são a arte) das Thumbs B e C r2: foto real + zonas onde a etapa 2 aplica a dramatização IA.
Só para o crivo ver composição, foco e texto a 320x180."""
import glob, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F="/home/hermes/workspace/fabrica-youtube/pesquisa/canal-clima-2026-11/identidade/fontes/"
anton=[f for f in glob.glob(F+"**/*.ttf",recursive=True) if "Anton" in f][0]
plex=([f for f in glob.glob(F+"**/*.ttf",recursive=True) if "Plex" in f and "Bold" in f] or [anton])[0]
def T(d,xy,s,size,fill,font=anton,anchor="la"):
    d.text(xy,s,font=ImageFont.truetype(font,size),fill=fill,stroke_width=max(4,size//14),stroke_fill="#0E1426",anchor=anchor)
def cover(im,W=1280,H=720):
    r=max(W/im.width,H/im.height); im=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
    x=(im.width-W)//2; y=(im.height-H)//2; return im.crop((x,y,x+W,y+H))
# B: barragem ao longe (J04 reduzida no alto), margem com casas no 1º plano (zona IA), rio subido
j=Image.open("dl/thumbs-base/J04.jpg").convert("RGB")
B=cover(j); d=ImageDraw.Draw(B,"RGBA")
d.polygon([(0,430),(520,380),(1280,470),(1280,720),(0,720)],fill=(110,80,50,215))
d.polygon([(0,520),(300,470),(380,720),(0,720)],fill=(200,190,170,235))
for i in range(5): d.rectangle([20+i*60,520-i*10,70+i*60,560-i*10],fill=(170,70,50,255))
T(d,(640,470),"[IA] rio subido até a borda do cânion, entrando nas 1ªs ruas",26,"#FBF8F1",plex,"mm")
T(d,(1250,690),"FOZ DO IGUAÇU",110,"#FFD23F",anchor="rs")
d.rectangle([30,30,250,80],fill="#E8505B"); T(d,(140,55),"HIPÓTESE",34,"#FBF8F1",plex,"mm")
B.save("embalagem/esboco-b-r2.jpg",quality=86)
# C: V08 dividida; direita = zona IA de galgamento caindo no cânion
v=Image.open(glob.glob("dl/previas/*23650938123*")[0]).convert("RGB")
C=cover(v); R=C.crop((640,0,1280,720)); R=Image.blend(R,Image.new("RGB",R.size,(120,95,70)),0.45)
C.paste(R,(640,0)); d=ImageDraw.Draw(C,"RGBA"); d.line([(640,0),(640,720)],fill="#FBF8F1",width=8)
T(d,(960,330),"[IA] lago passando por cima\nda crista e caindo no cânion",28,"#FBF8F1",plex,"mm")
T(d,(320,40),"HOJE",120,"#FBF8F1",anchor="mt"); T(d,(960,40),"10 MIL ANOS",110,"#FFD23F",anchor="mt")
d.rectangle([1010,650,1250,700],fill="#E8505B"); T(d,(1130,675),"HIPÓTESE",34,"#FBF8F1",plex,"mm")
C.save("embalagem/esboco-c-r2.jpg",quality=86)
m=Image.new("RGB",(980,190),"white")
for i,f in enumerate(["embalagem/previa-a.jpg","embalagem/esboco-b-r2.jpg","embalagem/esboco-c-r2.jpg"]):
    m.paste(Image.open(f).resize((320,180),Image.LANCZOS),(5+i*325,5))
m.save("embalagem/esbocos-320-r2.jpg",quality=88); print("ok")
