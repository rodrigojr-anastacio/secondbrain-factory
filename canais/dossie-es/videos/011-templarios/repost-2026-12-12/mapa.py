# Base da thumb B (repost 12/12/2026, rodada 2 após o crivo r1): Península Ibérica em cor papel sobre fundo escuro (ardósia),
# UMA cruz templária grande em Monzón cercada por um anel de fogueiras (o cerco de 1309), cruzes menores e espaçadas em
# Calatrava e Mallorca (Peñíscola, Barcelona e Miravet ficam de fora: embolam com o anel de Monzón a 168 px). Contorno real Natural Earth 1:50m. Texto (TEMPLARIOS) é composto no Remotion (RB).
# Uso: python mapa.py saida.jpg
import json, math, random, sys
from PIL import Image, ImageDraw, ImageFilter
S = 2; W, H = 1280 * S, 720 * S
ESC = 66 * S                       # px por grau de latitude
LON_C, LAT_TOP = -2.6, 44.45       # centro horizontal; latitude do topo
def P(lon, lat):
    return (W / 2 + (lon - LON_C) * ESC * math.cos(math.radians(40)), (LAT_TOP - lat) * ESC)
g = json.load(open('/home/hermes/cache/nasa/ne_50m_admin_0_countries.geojson'))
FUNDO = (28, 34, 42); MAR_RISCO = (38, 46, 56); PAPEL = (233, 223, 201); TINTA = (20, 20, 20); ROJO = (179, 38, 30)
im = Image.new('RGB', (W, H), FUNDO); d = ImageDraw.Draw(im)
for y in range(0, H, 9 * S):
    d.line([(0, y), (W, y)], fill=MAR_RISCO, width=S)
def polys(f):
    t = f['geometry']['type']; c = f['geometry']['coordinates']
    return [p[0] for p in c] if t == 'MultiPolygon' else [c[0]]
cor = {'Spain': PAPEL, 'Portugal': (196, 187, 168), 'Andorra': PAPEL,
       'France': (62, 70, 80), 'Italy': (62, 70, 80), 'Switzerland': (62, 70, 80), 'Morocco': (52, 59, 68), 'Algeria': (52, 59, 68)}
feats = [(f['properties'].get('NAME') or f['properties'].get('ADMIN'), f) for f in g['features']]
feats = [(n, f) for n, f in feats if n in cor]
for n, f in feats:
    for ring in polys(f):
        d.polygon([P(a, b) for a, b in ring], fill=cor[n])
for n, f in feats:
    for ring in polys(f):
        pts = [P(a, b) for a, b in ring]
        d.line(pts + [pts[0]], fill=TINTA if n in ('Spain', 'Portugal') else (24, 28, 34), width=4 * S, joint='curve')
def cruz(dr, x, y, r, contorno):
    a = r * 0.32
    for ang in range(4):
        th = math.radians(ang * 90)
        def R(px, py): return (x + px * math.cos(th) - py * math.sin(th), y + px * math.sin(th) + py * math.cos(th))
        dr.polygon([R(-a * 0.55, 0), R(a * 0.55, 0), R(a * 1.25, -r), R(-a * 1.25, -r)], fill=ROJO, outline=TINTA, width=contorno)
    dr.ellipse([x - a * 0.6, y - a * 0.6, x + a * 0.6, y + a * 0.6], fill=ROJO)
# anel de fogueiras em volta de Monzón (brilho em camada separada)
mx, my = P(0.19, 41.91)
R_ANEL, N = 96 * S, 12
brilho = Image.new('L', (W, H), 0); db = ImageDraw.Draw(brilho)
fogos = []
for i in range(N):
    t = 2 * math.pi * i / N + 0.2
    fx, fy = mx + R_ANEL * math.cos(t), my + R_ANEL * 0.92 * math.sin(t)
    fogos.append((fx, fy)); db.ellipse([fx - 26 * S, fy - 26 * S, fx + 26 * S, fy + 26 * S], fill=255)
brilho = brilho.filter(ImageFilter.GaussianBlur(14 * S))
laranja = Image.new('RGB', (W, H), (235, 95, 20))
im = Image.composite(laranja, im, brilho.point(lambda v: int(v * 0.85)))
d = ImageDraw.Draw(im)
for fx, fy in fogos:   # chama: gota vermelha com miolo amarelo
    h = 30 * S
    d.polygon([(fx, fy - h), (fx + 11 * S, fy - 4 * S), (fx + 8 * S, fy + 9 * S), (fx - 8 * S, fy + 9 * S), (fx - 11 * S, fy - 4 * S)], fill=ROJO, outline=TINTA)
    d.polygon([(fx, fy - h * 0.55), (fx + 6 * S, fy + 1 * S), (fx, fy + 7 * S), (fx - 6 * S, fy + 1 * S)], fill=(250, 196, 70))
# cruzes: Monzón grande; as outras pequenas e afastadas (Calatrava, Mallorca)
for lon, lat, r in [(-3.83, 39.07, 30), (2.95, 39.62, 28)]:
    x, y = P(lon, lat); cruz(d, x, y, r * S, 2 * S)
cruz(d, mx, my, 66 * S, 4 * S)
random.seed(7)
noise = Image.effect_noise((W // 4, H // 4), 18).resize((W, H)).convert('L')
im = Image.blend(im, Image.merge('RGB', (noise, noise, noise)), 0.05)
im.resize((1280, 720), Image.LANCZOS).save(sys.argv[1], quality=95)
