import json,math,random,sys
from PIL import Image,ImageDraw,ImageFilter
S=2; W,H=1280*S,720*S
lon0,lon1=-14.2,4.9; lat0=35.8; lat1=lat0+(lon1-lon0)*0.76/(16/9)
k=math.cos(math.radians(40.5))
def P(lon,lat):
    x=(lon-lon0)/(lon1-lon0)*W
    y=(lat1-lat)/(lat1-lat0)*H
    return (x,y)
g=json.load(open('/home/hermes/cache/nasa/ne_50m_admin_0_countries.geojson'))
PAPEL=(233,223,201); TINTA=(26,26,26); ROJO=(179,38,30)
im=Image.new('RGB',(W,H),PAPEL); d=ImageDraw.Draw(im)
# hachura do mar
for y in range(0,H,14*S//2):
    d.line([(0,y),(W,y)],fill=(214,203,178),width=1*S)
def polys(f):
    t=f['geometry']['type']; c=f['geometry']['coordinates']
    return [p[0] for p in c] if t=='MultiPolygon' else [c[0]]
outros=['Portugal','France','Andorra','Italy','Switzerland','United Kingdom','Belgium','Monaco']
cores={'Spain':(200,164,106)}
for f in g['features']:
    n=f['properties'].get('NAME') or f['properties'].get('ADMIN')
    if n not in outros+['Spain']: continue
    for ring in polys(f):
        pts=[P(a,b) for a,b in ring]
        if n=='Spain':
            d.polygon(pts,fill=cores['Spain'])
        else:
            d.polygon(pts,fill=(224,214,190))
for f in g['features']:
    n=f['properties'].get('NAME') or f['properties'].get('ADMIN')
    if n not in outros+['Spain']: continue
    for ring in polys(f):
        pts=[P(a,b) for a,b in ring]
        d.line(pts+[pts[0]],fill=TINTA if n=='Spain' else (120,112,98),width=(6 if n=='Spain' else 3)*S//2*1, joint='curve')
def cruz(lon,lat,r):
    x,y=P(lon,lat); a=r*0.32
    # cruz pátea simples: 4 trapézios
    for ang in range(4):
        th=math.radians(ang*90)
        def R(px,py): return (x+px*math.cos(th)-py*math.sin(th), y+px*math.sin(th)+py*math.cos(th))
        poly=[R(-a*0.55,0),R(a*0.55,0),R(a*1.25,-r),R(-a*1.25,-r)]
        d.polygon(poly,fill=ROJO,outline=TINTA,width=3)
    d.ellipse([x-a*0.6,y-a*0.6,x+a*0.6,y+a*0.6],fill=ROJO)
lugares=[('Monzón',0.19,41.91,64),('Miravet',0.60,41.04,36),('Peñíscola',0.41,40.36,36),('Calatrava',-3.83,39.07,40),
 ('Palma',2.65,39.57,36),('Barcelona',2.17,41.39,32)]
for n,lo,la,r in sorted(lugares,key=lambda x:x[3]):
    cruz(lo,la,r*S)
# textura de papel
random.seed(7)
noise=Image.effect_noise((W//4,H//4),18).resize((W,H)).convert('L')
im=Image.blend(im,Image.merge('RGB',(noise,noise,noise)),0.06)
im=im.resize((1280,720),Image.LANCZOS)
im.save(sys.argv[1],quality=95)
