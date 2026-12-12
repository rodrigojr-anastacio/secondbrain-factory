"""Bases das thumbs do repost 005 (sem texto; texto vai no Remotion). Uso: python -I bases.py"""
import json, os
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

H = os.path.expanduser('~')
V = f'{H}/workspace/fabrica-youtube/canais/em-relevo/videos/005-enchente-porto-alegre-2024'
OUT = f'{V}/remotion/public/repost'
G = f'{H}/cache/tmp/repost-relevo/005/gibs'
os.makedirs(OUT, exist_ok=True)

# ---------- A: aeroporto alagado (Stuckert/PR, CC BY-SA 2.0) ----------
im = Image.open(f'{V}/dl/fotos/video/aeroporto-salgado-filho-pista-alagada-aereo-2024-05-05.jpg').convert('RGB')
a = im.crop((380, 250, 1660, 970)).resize((1920, 1080), Image.LANCZOS)
a = ImageEnhance.Color(a).enhance(1.25)
a = ImageEnhance.Contrast(a).enhance(1.12)
a = a.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
a.save(f'{OUT}/a-aeroporto.jpg', quality=93)

# ---------- B: chuva IMERG (NASA) recolorida em brasa sobre Blue Marble (NASA), RS inteiro ----------
import numpy as np
lon0, lon1, lat0, lat1 = -59.5, -48.5, -32.3, -27.0   # bbox do bm-b2.jpg
bm = Image.open(f'{G}/bm-b2.jpg').convert('RGB')
bm = ImageEnhance.Color(bm).enhance(1.3)
bm = ImageEnhance.Brightness(bm).enhance(1.15)
cam = Image.open(f'{H}/workspace/fabrica-youtube/canais/em-relevo/amostras-nasa/enchente-rs-2024-camada.png').convert('RGBA')
px, py, x0, y0 = 0.0041992187, -0.0041982507, -57.9979003906, -26.8020991254
# a camada vai de -58.0 a -49.4: cola no lugar certo do quadro
cx0, cy0 = (x0 - lon0) / (lon1 - lon0) * 1920, (lat1 - y0) / (lat1 - lat0) * 1080
sx = px / (lon1 - lon0) * 1920; sy = -py / (lat1 - lat0) * 1080
camr = cam.resize((round(cam.width * sx), round(cam.height * sy)), Image.BICUBIC)
c = Image.new('RGBA', (1920, 1080), (0, 0, 0, 0)); c.paste(camr, (round(cx0), round(-cy0)))
# inverte a escala de cor da camada -> mm
par = [(0,(159,232,255)),(21,(159,232,255)),(105,(63,216,255)),(245,(47,123,255)),(420,(124,58,237)),(574,(232,64,160)),(700,(255,210,63))]
ramp_mm = np.linspace(0, 700, 701)
ramp = np.array([np.interp(ramp_mm, [p[0] for p in par], [p[1][k] for p in par]) for k in range(3)]).T
A = np.asarray(c).astype(float); rgb = A[..., :3]; alf = A[..., 3]
flat = rgb.reshape(-1, 3); idx = np.zeros(len(flat), int)
for s0 in range(0, len(flat), 40000):
    blk = flat[s0:s0 + 40000]
    idx[s0:s0 + 40000] = ((blk[:, None, :] - ramp[None, :, :]) ** 2).sum(-1).argmin(1)
mm = ramp_mm[idx].reshape(rgb.shape[:2])
mm[alf < 10] = 0
# brasa: < 260 mm nada; 260-420 laranja translúcido; 420-560 vermelho; > 560 amarelo quente
brasa = [(260,(255,140,0),0),(340,(255,120,0),120),(440,(235,40,20),200),(560,(255,70,30),225),(640,(255,220,60),240)]
out = np.zeros(A.shape)
for k in range(3): out[..., k] = np.interp(mm, [b[0] for b in brasa], [b[1][k] for b in brasa])
out[..., 3] = np.interp(mm, [b[0] for b in brasa], [b[2] for b in brasa])
c = Image.fromarray(out.astype('uint8'), 'RGBA').filter(ImageFilter.GaussianBlur(5))
geo = json.load(open(f'{V}/shared/geo.json')); pj = geo['proj']
def ll(x, y): return (x / (pj['cos'] * pj['k']) + pj['lon0'], pj['lat0'] - y / pj['k'])
def P(lon, lat): return ((lon - lon0) / (lon1 - lon0) * 1920, (lat1 - lat) / (lat1 - lat0) * 1080)
# só a chuva dentro do RS (o máximo do recorte está no mar)
msk = Image.new('L', (1920, 1080), 0); dm = ImageDraw.Draw(msk)
for poly in geo['estados']['RS']:
    for ring in (poly if isinstance(poly[0][0], list) else [poly]):
        dm.polygon([P(*ll(*p)) for p in ring], fill=255)
msk = msk.filter(ImageFilter.GaussianBlur(2))
r_, g_, b_, a_ = c.split(); a_ = Image.fromarray((np.asarray(a_).astype(float) * np.asarray(msk) / 255).astype('uint8'))
c = Image.merge('RGBA', (r_, g_, b_, a_))
base = bm.convert('RGBA'); base.alpha_composite(c)
d = ImageDraw.Draw(base)
for uf, w in (('SC', 3), ('RS', 7)):
    for poly in geo['estados'][uf]:
        for ring in (poly if isinstance(poly[0][0], list) else [poly]):
            pts = [P(*ll(*p)) for p in ring]
            d.line(pts + pts[:1], fill=(255, 255, 255, 240), width=w, joint='curve')
base.convert('RGB').save(f'{OUT}/b-chuva.jpg', quality=93)
meta = {'POA': P(-51.23, -30.03), 'serra_max': P(-51.45, -29.05), 'StaMaria': P(-53.81, -29.69), 'planalto': P(-52.4, -28.9), 'mm_max': float(mm.max())}

# ---------- C: MODIS Aqua 20/04 x 09/05/2024 (NASA GIBS) ----------
def meia(f):
    m = Image.open(f'{G}/{f}').convert('RGB')   # bbox -32.4,-52.6 a -29.4,-50.0, 1040x1200
    m = m.crop((150, 20, 950, 920)).resize((960, 1080), Image.LANCZOS)
    m = ImageEnhance.Color(m).enhance(1.45)
    m = ImageEnhance.Contrast(m).enhance(1.15)
    return m.filter(ImageFilter.UnsharpMask(radius=2, percent=50, threshold=2))
cc = Image.new('RGB', (1920, 1080))
cc.paste(meia('m-Aqua-2024-04-20.jpg'), (0, 0)); cc.paste(meia('m-Aqua-2024-05-09.jpg'), (960, 0))
cc.save(f'{OUT}/c-antes-depois.jpg', quality=93)
def PC(lon, lat, lado):
    x = (lon + 52.6) / 2.6 * 1040; y = (-29.4 - lat) / 3.0 * 1200
    return ((x - 150) * 1.2 + 960 * lado, (y - 20) * 1.2)
meta['C_POA_dir'] = PC(-51.23, -30.03, 1); meta['C_POA_esq'] = PC(-51.23, -30.03, 0)
meta['C_guaiba_dir'] = PC(-51.25, -30.25, 1)
json.dump(meta, open(f'{H}/cache/tmp/repost-relevo/005/meta.json', 'w'), indent=1)
print(meta)
