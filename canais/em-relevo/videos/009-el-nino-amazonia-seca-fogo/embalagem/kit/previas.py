"""Em Relevo 009: prévias das 3 thumbs (código, US$ 0, sem IA). Dados reais: NASA GIBS (Blue Marble NG, HLS), INPE focos nov/2026 (AQUA_M-T),
NASA Earth Observatory/Landsat 9 (23/02/2024, domínio público). Uso: python previas.py <a|b|c|todas>. Saída: embalagem/previa-*.jpg"""
import csv, io, json, os, sys, urllib.request
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
K = os.path.dirname(os.path.abspath(__file__)); E = os.path.dirname(K); X = f"{E}/explora"
sys.path.insert(0, os.path.expanduser("~/workspace/fabrica-youtube/canais/em-relevo/temporada-el-nino/thumbs/kit"))
import texto  # Anton com contorno + etiqueta Plex Mono (kit da temporada)
W, H = 1920, 1080
GIBS = "https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi?SERVICE=WMS&REQUEST=GetMap&VERSION=1.3.0&CRS=EPSG:4326&FORMAT=image/jpeg"

def wms(layer, bbox, w, h, time=None, cache=None):
    if cache and os.path.exists(cache): return Image.open(cache).convert("RGB")
    s, o, n, l = bbox[1], bbox[0], bbox[3], bbox[2]
    url = f"{GIBS}&LAYERS={layer}&BBOX={s},{o},{n},{l}&WIDTH={w}&HEIGHT={h}" + (f"&TIME={time}" if time else "")
    im = Image.open(io.BytesIO(urllib.request.urlopen(url, timeout=120).read())).convert("RGB")
    if cache: im.save(cache, quality=92)
    return im

def thumb_a():
    # Norte da Amazônia em satélite claro + focos reais de nov/2026 + Equador + UFs. bbox 16:9
    o, s, l, n = -66.5, -7.0, -45.5, 4.8
    bg = wms("BlueMarble_NextGeneration", (o, s, l, n), W, H, cache=f"{X}/bmng-norte.jpg")
    bg = ImageEnhance.Color(ImageEnhance.Brightness(bg).enhance(1.75)).enhance(1.45).convert("RGBA")
    px = lambda lon, lat: ((lon - o) / (l - o) * W, (n - lat) / (n - s) * H)
    # contornos UF
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for f in json.load(open(os.path.expanduser("~/cache/nasa/ibge-ufs.geojson")))["features"]:
        g = f["geometry"]; ps = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for p in ps: d.line([px(x, y) for x, y in p[0]], fill=(255, 255, 255, 230), width=4)
    bg.alpha_composite(lay)
    # focos (INPE, AQUA_M-T, bioma Amazônia, nov/2026)
    fogo = Image.new("RGBA", (W, H), (0, 0, 0, 0)); df = ImageDraw.Draw(fogo)
    for r in csv.DictReader(open(os.path.expanduser("~/cache/tmp/el009/br_202611.csv"), encoding="utf-8", errors="replace")):
        if r["satelite"].strip() != "AQUA_M-T" or r["bioma"].strip() != "Amazônia": continue
        x, y = px(float(r["lon"]), float(r["lat"]))
        if 0 <= x < W and 0 <= y < H: df.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(255, 120, 20, 235))
    glow = fogo.filter(ImageFilter.GaussianBlur(14)); bg.alpha_composite(glow); bg.alpha_composite(glow); bg.alpha_composite(fogo)
    nucleo = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bg.alpha_composite(fogo.filter(ImageFilter.GaussianBlur(3)))
    # Equador
    y0 = px(0, 0)[1]; de = ImageDraw.Draw(bg)
    for x in range(0, W, 46): de.line((x, y0, x + 28, y0), fill=(255, 255, 255, 255), width=7)
    texto.etiqueta(bg, "EQUADOR", (40, y0 - 70), tam=40, fundo=(31, 42, 68))
    texto.palavra(bg, "EM", (W - 70, 470), tam=170, ancora="ra")
    texto.palavra(bg, "NOVEMBRO?", (W - 70, 1030), tam=230, ancora="rd")
    return bg

def thumb_b():
    # rio Branco em Boa Vista: HLS (NASA) + máscara de água real OPERA DSWx-HLS (NASA/JPL) pintada em ciano; 18/06/2026 × 25/11/2026
    import numpy as np
    bbox = (-60.69, 2.785, -60.60, 2.835)
    def quadro(data, nome):
        base = wms("HLS_S30_Nadir_BRDF_Adjusted_Reflectance,HLS_L30_Nadir_BRDF_Adjusted_Reflectance", bbox, 2560, 1422, data, f"{X}/hls-bv2-{nome}.jpg")
        mp = f"{X}/dswx-hi-{data}.png"
        if not os.path.exists(mp):
            s_, o_, n_, l_ = bbox[1], bbox[0], bbox[3], bbox[2]
            urllib.request.urlretrieve(f"{GIBS.replace('image/jpeg','image/png')}&TRANSPARENT=TRUE&LAYERS=OPERA_L3_Dynamic_Surface_Water_Extent-HLS&BBOX={s_},{o_},{n_},{l_}&WIDTH=2560&HEIGHT=1422&TIME={data}", mp)
        m = np.array(Image.open(mp).convert("RGBA")); arr = np.array(ImageEnhance.Color(base).enhance(1.2)).astype(float)
        agua = ((m[:, :, 0] == 0) & (m[:, :, 1] == 0) & (m[:, :, 2] == 255)) | ((m[:, :, 0] == 180) & (m[:, :, 1] == 213))
        arr[agua] = arr[agua] * 0.15 + np.array([63, 216, 255]) * 0.85
        return Image.fromarray(arr.astype("uint8")).crop((40, 0, 40 + 1280, 1422)).resize((960, 1066), Image.LANCZOS)
    a, b = quadro("2026-06-18", "20260618"), quadro("2026-11-25", "1125")
    im = Image.new("RGBA", (W, H), (251, 248, 241, 255)); cx = W // 2
    im.paste(a, (0, 7)); im.paste(b, (cx, 7))
    d = ImageDraw.Draw(im); d.rectangle((cx - 7, 0, cx + 7, H), fill=(251, 248, 241))
    texto.etiqueta(im, "JUNHO", (60, 60), tam=70, fundo=(31, 42, 68))
    texto.etiqueta(im, "NOVEMBRO", (cx + 60, 60), tam=70, fundo=(232, 80, 91))
    return im

def thumb_c():
    # Sentinel-2 (cor natural realçada + sobreposição IR), 22/02/2024, Copernicus/Pierre Markuse, CC BY 2.0 (Commons): frente de fogo em Roraima
    Image.MAX_IMAGE_PIXELS = None
    src = Image.open(f"{X}/fotos/markuse2_full.jpg").convert("RGB")  # 9930x5356
    cx, cy = 5074, 3097; w, h = 680, 383
    c = src.crop((cx - int(w * 0.62), cy - h // 2, cx + int(w * 0.38), cy + h // 2)).resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Contrast(ImageEnhance.Color(c).enhance(1.15)).enhance(1.08).convert("RGBA")
    texto.palavra(im, "RORAIMA", (70, 60), tam=230, ancora="la")
    texto.etiqueta(im, "FEV 2024", (90, 400), tam=56, fundo=(31, 42, 68))
    return im

def salva(nome, im):
    im = im.convert("RGB"); im.resize((1280, 720), Image.LANCZOS).save(f"{E}/previa-{nome}-1280.jpg", quality=88)
    im.resize((320, 180), Image.LANCZOS).save(f"{E}/previa-{nome}-320.jpg", quality=90)

if __name__ == "__main__":
    q = sys.argv[1] if len(sys.argv) > 1 else "todas"
    for k, f in (("a", thumb_a), ("b", thumb_b), ("c", thumb_c)):
        if q in (k, "todas"): salva(k, f())
