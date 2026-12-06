"""Em Relevo 010: prévias das 3 thumbs (código, US$ 0, sem IA). Dados reais: NOAA CPC Global Unified Temperature (Tmax, anomalia
set–nov/2026 × 1991-2020, cálculo próprio), NASA GIBS Blue Marble NG, NOAA/NESDIS/STAR GOES-19 GeoColor (domínio público),
foto Commons CC BY 4.0 (HVL, Coronel Fabriciano/MG, onda de calor de nov/2023). Uso: python previas.py <a|b|c|todas>."""
import io, json, os, sys, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
K = os.path.dirname(os.path.abspath(__file__)); E = os.path.dirname(K); V = os.path.dirname(E); X = f"{E}/explora"
sys.path.insert(0, os.path.expanduser("~/workspace/fabrica-youtube/canais/em-relevo/temporada-el-nino/thumbs/kit"))
import texto
W, H = 1920, 1080
GIBS = "https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi?SERVICE=WMS&REQUEST=GetMap&VERSION=1.3.0&CRS=EPSG:4326&FORMAT=image/jpeg"
def wms(layer, bbox, w, h, cache):
    if os.path.exists(cache): return Image.open(cache).convert("RGB")
    o, s, l, n = bbox
    im = Image.open(io.BytesIO(urllib.request.urlopen(f"{GIBS}&LAYERS={layer}&BBOX={s},{o},{n},{l}&WIDTH={w}&HEIGHT={h}", timeout=120).read())).convert("RGB")
    im.save(cache, quality=92); return im
def ufs(draw, px, sel=None, cor=(255, 255, 255, 235), w=4, wsel=9):
    for f in json.load(open(os.path.expanduser("~/cache/nasa/ibge-ufs.geojson")))["features"]:
        g = f["geometry"]; ps = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        sig = str(f["properties"].get("codarea", ""))
        for p in ps:
            draw.line([px(x, y) for x, y in p[0]], fill=cor, width=(wsel if sig in (sel or ()) else w), joint="curve")
    if sel:  # selecionados por cima
        for f in json.load(open(os.path.expanduser("~/cache/nasa/ibge-ufs.geojson")))["features"]:
            if str(f["properties"].get("codarea", "")) not in sel: continue
            g = f["geometry"]; ps = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
            for p in ps: draw.line([px(x, y) for x, y in p[0]], fill=cor, width=wsel, joint="curve")

def thumb_a():
    # Calor medido (Tmax set–nov/2026 acima do normal, NOAA CPC) em brasa só onde > +0,5 °C; SP contornado grosso, sem cor
    o, s, l, n = -60.0, -27.5, -36.0, -8.0     # ~16:9 em graus (24 × 19,5 → esticado; ok para prévia)
    bg = wms("BlueMarble_NextGeneration", (o, s, l, n), W, H, f"{X}/bmng-se-co.jpg")
    bg = ImageEnhance.Color(ImageEnhance.Brightness(bg).enhance(1.7)).enhance(1.4).convert("RGBA")
    px = lambda lon, lat: ((lon - o) / (l - o) * W, (n - lat) / (n - s) * H)
    d = np.load(f"{V}/dados/cpc/tmax-son2026.npz"); a, lat, lon = d["anom"], d["lat"], d["lon"]
    # campo → imagem na grade 0,5°, reamostrada suave
    o2, n2 = lon[0] - .25, lat[0] + .25
    rgba = np.zeros((a.shape[0], a.shape[1], 4), np.uint8)
    t = np.clip((np.nan_to_num(a, nan=-9) - 1.0) / 1.5, 0, 1)
    rgba[..., 0] = 255; rgba[..., 1] = (150 - 110 * t).astype(np.uint8); rgba[..., 2] = (30 * (1 - t)).astype(np.uint8)
    rgba[..., 3] = np.where(a > 1.0, (170 + 70 * t), np.where(a > 0.6, 90 * (a - 0.6) / 0.4, 0)).astype(np.uint8)
    campo = Image.fromarray(rgba, "RGBA")
    x0, y0 = px(o2, n2); x1, y1 = px(o2 + .5 * a.shape[1], n2 - .5 * a.shape[0])
    campo = campo.resize((int(x1 - x0), int(y1 - y0)), Image.BICUBIC).filter(ImageFilter.GaussianBlur(10))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); lay.alpha_composite(campo, (int(x0), int(y0)))
    # recorta o oceano (máscara simples: só terra no BMNG é mais escura que mar? usa contorno dos países)
    base = np.array(bg.convert("RGB")).astype(int); mar = (base[..., 2] > base[..., 0] + 25) & (base[..., 0] < 90)
    la = np.array(lay); la[..., 3][mar] = 0; lay = Image.fromarray(la, "RGBA")
    bg.alpha_composite(lay)
    dl = ImageDraw.Draw(bg); ufs(dl, px, sel=("35",))
    cx, cy = px(-46.63, -23.55); dl.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=(255, 255, 255, 255), outline=(14, 20, 38, 255), width=5)
    texto.etiqueta(bg, "SÃO PAULO", (cx - 30, cy - 40), tam=44, fundo=(31, 42, 68), ancora="rd")
    texto.palavra(bg, "E O", (W - 60, 600), tam=170, ancora="rd")
    texto.palavra(bg, "VERÃO?", (W - 60, 1040), tam=250, ancora="rd")
    return bg

def thumb_b():
    # Chuva real da NASA (GPM IMERG V07): anomalia set–nov/2026 × 2001-2020 (tools/nasa_chuva.py), só o excesso, em ciano, sobre papel claro
    o, s_, l, n = -58.5, -27.2, -40.5, -17.07
    bg = Image.new("RGBA", (W, H), (251, 248, 241, 255))
    px = lambda lon, lat: ((lon - o) / (l - o) * W, (n - lat) / (n - s_) * H)
    cam = Image.open(f"{V}/dados/nasa/imerg-SE-CO-set-nov-anomalia-camada.png").convert("RGBA")
    c = np.array(cam).astype(int); r, g, b, al = c[..., 0], c[..., 1], c[..., 2], c[..., 3]
    exc = (g > r + 75) & (al > 40)                      # tons verde-azulados = acima da média
    forca = np.clip((g - r - 75) / 60.0, 0, 1)
    out = np.zeros(c.shape, np.uint8); out[..., 0] = 0; out[..., 1] = 105; out[..., 2] = 225
    out[..., 3] = np.where(exc, 170 + 85 * forca, 0).astype(np.uint8)
    lay = Image.fromarray(out, "RGBA")
    # georreferência da camada: -61.994, -8.006, 0.0117187/px
    x0, y0 = px(-61.9941406, -8.00586); x1, y1 = px(-61.9941406 + 0.01171875 * cam.size[0], -8.00586 - 0.01172116 * cam.size[1])
    lay = lay.resize((int(x1 - x0), int(y1 - y0)), Image.BICUBIC).filter(ImageFilter.GaussianBlur(3))
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); L.alpha_composite(lay, (int(x0), int(y0)))
    # oceano em azul-claro (países Natural Earth): pinta terra de branco-papel e o resto de azul claro
    terra = Image.new("L", (W, H), 0); dt = ImageDraw.Draw(terra)
    for f in json.load(open(os.path.expanduser("~/cache/nasa/ne_50m_admin_0_countries.geojson")))["features"]:
        g2 = f["geometry"]; ps = g2["coordinates"] if g2["type"] == "MultiPolygon" else [g2["coordinates"]]
        for pp in ps: dt.polygon([px(x, y) for x, y in pp[0]], fill=255)
    mar = Image.new("RGBA", (W, H), (205, 226, 240, 255)); bg = Image.composite(bg, mar, terra)
    L2 = np.array(L); L2[..., 3] = (L2[..., 3] * (np.array(terra) / 255.0)).astype(np.uint8); bg.alpha_composite(Image.fromarray(L2, "RGBA"))
    d = ImageDraw.Draw(bg); ufs(d, px, sel=("35",), cor=(31, 42, 68, 255), w=3, wsel=8)
    cx, cy = px(-46.63, -23.55); d.ellipse((cx - 15, cy - 15, cx + 15, cy + 15), fill=(232, 80, 91, 255), outline=(31, 42, 68, 255), width=5)
    texto.palavra(bg, "SÃO PAULO", (cx + 20, cy - 60), tam=130, ancora="ld")
    return bg

def thumb_c():
    # número próprio: dias de calor (Tmax ≥ p90 do verão) nos verões de El Niño forte ≈ 2× (ERA5, 7 capitais); foto real de céu de onda de calor
    bg = Image.open(f"{V}/dl/fotos-candidatas/c1-C_u_de_Coronel_Fabriciano_MG_durant.jpg").convert("RGB")
    w, h = bg.size; ch = int(w * 9 / 16); bg = bg.crop((0, int(h * 0.12), w, int(h * 0.12) + ch)).resize((W, H), Image.LANCZOS)
    bg = ImageEnhance.Color(ImageEnhance.Brightness(bg).enhance(1.05)).enhance(1.25).convert("RGBA")
    texto.palavra(bg, "2×", (90, 820), tam=620, ancora="ls", esp=22)
    texto.palavra(bg, "DIAS", (1130, 470), tam=190, ancora="la", cor=(251, 248, 241))
    texto.palavra(bg, "QUENTES?", (1130, 700), tam=190, ancora="la", cor=(251, 248, 241))
    return bg

if __name__ == "__main__":
    q = sys.argv[1]
    for k, fn in (("a", thumb_a), ("b", thumb_b), ("c", thumb_c)):
        if q in (k, "todas"):
            im = fn().convert("RGB"); im.save(f"{E}/previa-{k}-1280.jpg", quality=90) if False else im.resize((1280, 720), Image.LANCZOS).save(f"{E}/previa-{k}-1280.jpg", quality=88)
            im.resize((320, 180), Image.LANCZOS).save(f"{E}/previa-{k}-320.jpg", quality=90); print(k, "ok")
