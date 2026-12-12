# Base da thumb C da r2 (12/12/2026): América do Sul em Blue Marble Shaded Relief + Bathymetry (NASA GIBS, domínio público)
# + contorno de PR/SC/RS (IBGE) + pontos da seta Amazônia → Andes → Sul e dos 7 tornados.
# Uso: python -I bases_r2.py <pasta_com_sa.jpg> <pasta_saida_public>
# sa.jpg = GIBS WMS BlueMarble_ShadedRelief_Bathymetry, EPSG:4326, BBOX lat -37..-4, lon -79..-20.33, 1920x1080.
import sys, json
from PIL import Image, ImageDraw, ImageEnhance
tmp, out = sys.argv[1], sys.argv[2]
V = '/home/hermes/workspace/fabrica-youtube/canais/em-relevo/videos/001-tornados-sul/'
W, H = 1920, 1080; L0, L1, T, B = -79.0, -20.33, -4.0, -37.0
px = lambda lon, lat: ((lon - L0) / (L1 - L0) * W, (T - lat) / (T - B) * H)
bm = Image.open(tmp + '/sa.jpg').convert('RGB')
bm = ImageEnhance.Color(bm).enhance(1.35); bm = ImageEnhance.Contrast(bm).enhance(1.1)
d = ImageDraw.Draw(bm)
ufs = json.load(open(V + 'dados/br-ufs.json'))
def rings(g):
    return g['coordinates'] if g['type'] == 'Polygon' else [r for p in g['coordinates'] for r in p]
for f in ufs['features']:
    if f['properties']['codarea'] in ('41', '42', '43'):
        for r in rings(f['geometry']):
            d.line([px(*c) for c in r] + [px(*r[0])], fill=(255, 255, 255), width=3, joint='curve')
bm.save(out + '/C2-base.jpg', quality=92)
cid = {'Maringá': (-51.94, -23.42), 'Chapecó': (-52.62, -27.10), 'Xanxerê': (-52.40, -26.88), 'Erval Grande': (-52.57, -27.54),
       'Rio Negrinho': (-49.52, -26.25), 'Santo Augusto': (-53.78, -27.85), 'Palmeira das Missões': (-53.31, -27.90)}
# seta: umidade da Amazônia → jato de baixos níveis colado aos Andes (Bolívia) → Paraguai → Sul do Brasil (legenda 4:39–5:02)
seta = [(-61.5, -6.5), (-64.5, -13.0), (-63.0, -19.5), (-59.0, -24.0), (-56.3, -25.6)]
rot = {'AMAZÔNIA': (-66.0, -6.2), 'ANDES': (-69.6, -20.5)}
json.dump({'marcas': {k: px(*v) for k, v in cid.items()}, 'seta': [px(*p) for p in seta], 'rotulos': {k: px(*v) for k, v in rot.items()}},
          open(out + '/C2-pontos.json', 'w'), ensure_ascii=False, indent=1)
print('ok')
