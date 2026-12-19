"""Esboço de LAYOUT da Thumb B r3 (não é a arte): cena IA da margem de Foz com o rio cheio entrando nas 1as ruas
+ recorte real de Itaipu (J04, domínio público) em moldura, separado da cena (sem geografia inventada)."""
import sys, glob, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1280,720; im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
for y in range(H): t=y/H; d.line([(0,y),(W,y)],fill=(int(40+40*t),int(48+40*t),int(62+40*t)))  # céu de tempestade
# planalto da margem (direita/alto) e o vale (esquerda/baixo) em diagonal
d.polygon([(380,720),(1280,180),(1280,720)],fill=(70,78,60))
random.seed(3)
for i in range(46):  # casas brancas, telhado laranja, na borda
    x=random.randint(560,1240); y=random.randint(240,700)
    if y < 720-(x-380)*0.6+40: continue
    w=random.randint(50,80); h=int(w*0.6)
    d.rectangle([x,y,x+w,y+h],fill=(236,232,222)); d.polygon([(x-6,y),(x+w//2,y-h//2),(x+w+6,y)],fill=(214,96,44))
# rio cheio: torrente marrom-clara com espuma branca entrando nas primeiras ruas
d.polygon([(0,330),(0,720),(520,720),(700,560),(640,500),(470,470),(260,360)],fill=(176,128,74))
for i in range(260):
    x=random.randint(0,690); y=random.randint(340,720)
    if y> 330+ (x)*0.55 - 20: d.ellipse([x,y,x+random.randint(8,30),y+random.randint(4,10)],fill=(245,240,230))
d.line([(470,470),(640,500),(700,560),(520,720)],fill=(250,250,250),width=10)
im=im.filter(ImageFilter.GaussianBlur(1.2)); d=ImageDraw.Draw(im)
F="/home/hermes/workspace/fabrica-youtube/pesquisa/canal-clima-2026-11/identidade/fontes/"
anton=[f for f in glob.glob(F+"**/*.ttf",recursive=True) if "Anton" in f][0]
plex=[f for f in glob.glob(F+"**/*.ttf",recursive=True) if "PlexMono" in f.replace("-","") and "Bold" in f][0]
# recorte real de Itaipu em moldura
j=Image.open("dl/thumbs-base/J04.jpg").convert("RGB"); jw,jh=j.size
j=j.crop((int(jw*0.05),int(jh*0.12),int(jw*0.95),int(jh*0.62))).resize((400,230),Image.LANCZOS)
im.paste((251,248,241),(842,26,1254,268)); im.paste(j,(848,32))
d.text((860,200),"ITAIPU",font=ImageFont.truetype(anton,54),fill="#FBF8F1",stroke_width=6,stroke_fill="#0E1426")
d.text((40,520),"QUAIS RUAS?",font=ImageFont.truetype(anton,150),fill="#FFD23F",stroke_width=10,stroke_fill="#0E1426")
d.rectangle([30,30,250,78],fill=(255,107,74)); d.text((44,38),"HIPÓTESE",font=ImageFont.truetype(plex,32),fill="#0E1426")
d.text((300,40),"[IA] margem de Foz, rio cheio entrando nas 1as ruas",font=ImageFont.truetype(plex,20),fill="#FBF8F1")
im.save(sys.argv[1],quality=88); im.resize((320,180),Image.LANCZOS).save(sys.argv[1].replace(".jpg","-320.jpg"),quality=88)
