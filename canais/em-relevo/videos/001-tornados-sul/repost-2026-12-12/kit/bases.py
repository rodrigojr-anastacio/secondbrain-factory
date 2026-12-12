# Bases das thumbs do repost (12/12/2026). Uso: python -I bases.py <pasta_tmp_com_bm.jpg> <pasta_saida_public>
# A: recorte da foto CC BY 4.0 (A.O Mapping, Piracicaba 2025) sem as placas comerciais. C: Blue Marble Shaded Relief + Bathymetry (NASA GIBS) + UFs IBGE.
import sys, json
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
tmp, out = sys.argv[1], sys.argv[2]
V = '/home/hermes/workspace/fabrica-youtube/canais/em-relevo/videos/001-tornados-sul/'
# A
im = Image.open(V + 'dl/fotos/br-piracicaba-2025-mesociclone.jpg').convert('RGB')
a = im.crop((1900, 1069, 3840, 2160)).resize((1920, 1080), Image.LANCZOS)
a = ImageEnhance.Contrast(a).enhance(1.25); a = ImageEnhance.Color(a).enhance(1.2)
a.save(out + '/A-base.jpg', quality=92)
# C
W, H = 1920, 1080; L0, B0, L1, T1 = -58.5, -33.9, -38.3, -22.54
px = lambda lon, lat: ((lon - L0) / (L1 - L0) * W, (T1 - lat) / (T1 - B0) * H)
bm = Image.open(tmp + '/bmsr.jpg').convert('RGB')
bm = ImageEnhance.Color(bm).enhance(1.5); bm = ImageEnhance.Brightness(bm).enhance(1.12)
ufs = json.load(open(V + 'dados/br-ufs.json'))
mask = Image.new('L', (W, H), 0); md = ImageDraw.Draw(mask)
def rings(g):
    if g['type'] == 'Polygon': return g['coordinates']
    return [r for p in g['coordinates'] for r in p]
for f in ufs['features']:
    if f['properties']['codarea'] in ('41', '42', '43'):
        for r in rings(f['geometry']): md.polygon([px(*c) for c in r], fill=255)
dim = ImageEnhance.Brightness(bm).enhance(0.62)
base = Image.composite(bm, dim, mask.filter(ImageFilter.GaussianBlur(2)))
d = ImageDraw.Draw(base)
for f in ufs['features']:
    sul = f['properties']['codarea'] in ('41', '42', '43')
    for r in rings(f['geometry']):
        d.line([px(*c) for c in r] + [px(*r[0])], fill=(255, 255, 255) if sul else (200, 205, 210), width=6 if sul else 2, joint='curve')
base.save(out + '/C-base.jpg', quality=92)
cid = {'Maringá': (-51.94, -23.42), 'Chapecó': (-52.62, -27.10), 'Xanxerê': (-52.40, -26.88), 'Erval Grande': (-52.57, -27.54),
       'Rio Negrinho': (-49.52, -26.25), 'Santo Augusto': (-53.78, -27.85), 'Palmeira das Missões': (-53.31, -27.90)}
uf = {'PR': (-51.6, -24.75), 'SC': (-50.4, -27.35), 'RS': (-53.3, -29.9)}
json.dump({'marcas': {k: px(*v) for k, v in cid.items()}, 'ufs': {k: px(*v) for k, v in uf.items()}}, open(out + '/C-pontos.json', 'w'), ensure_ascii=False, indent=1)
print('ok')
