"""Prévias das 3 thumbs do Em Relevo 011 (etapa 1, US$ 0, só código + dado real).
A mapa-lugar: Blue Marble NG (NASA GIBS) + anomalia NOAA OISST 07/12/2026 >= 1,5 °C em brasa + Brasil contornado + "QUAL RÉGUA?".
B numero-estatistica: papel claro, "2,7" cinza riscado -> "2,1" amarelo (ONI x RONI set–nov/2026, NOAA/CPC).
C documento-evidencia: Sentinel-2 (Copernicus/UE) 20/11/2023, cheia do Jacuí/Guaíba, selo "RS · NOV 2023" + "MAIS FRACO?".
Saída: embalagem/previa-{a,b,c}-1280.jpg, -320.jpg, previas-320-com-titulo.jpg."""
import os, re, sys, json, numpy as np
sys.path.insert(0, os.path.expanduser("~/workspace/fabrica-youtube/canais/em-relevo/temporada-el-nino/thumbs/kit"))
from texto import palavra, etiqueta, ANTON
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.expanduser("~/cache/tmp/el011"); OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.dirname(OUT); W, H = 1920, 1080
TIT = {"a": "Super El Niño: pelo termômetro antigo é o maior; pela NOAA, ainda não",
       "b": "A régua nova da NOAA que muda o tamanho do Super El Niño",
       "c": "Por que choveu menos no Sul neste Super El Niño do que em 2023"}
def anom():
    t = open(f"{D}/glob_340.ascii").read()
    nt, nla, nlo = map(int, re.search(r"anom\[time = (\d+)\]\[lat = (\d+)\]\[lon = (\d+)\]", t).groups())
    vals = []
    for ln in t.split("anom.anom")[1].splitlines()[1:]:
        m = re.match(r"^\[(\d+)\]\[(\d+)\], (.*)$", ln)
        if m: vals.append([float(x) for x in m.group(3).split(",")])
        elif vals and not ln.strip(): break
    a = np.array(vals).reshape(nla, nlo); a[np.abs(a) > 100] = np.nan
    return a  # lat -89.875..+89.625 passo 0.5 ; lon 0.125..359.625 passo 0.5
def proj(lon, lat, bbox=(-180, -50, -30, 34)):
    x = (lon - bbox[0]) / (bbox[2] - bbox[0]) * W; y = (bbox[3] - lat) / (bbox[3] - bbox[1]) * H; return x, y
def thumb_a():
    bm = Image.open(f"{D}/bm.jpg").convert("RGB").resize((W, H), Image.LANCZOS)
    arr = np.asarray(bm).astype(np.float32) / 255
    lum = arr.mean(-1, keepdims=True); mar = (arr[..., 2:3] >= arr[..., 0:1]) & (lum < 0.25)
    arr = np.where(mar, np.clip(arr * 0.6 + np.array([0.10, 0.42, 0.78]) * 0.75, 0, 1), np.clip(arr * 1.3, 0, 1))  # oceano azul vivo (temporada), nunca preto
    a = anom(); yy, xx = np.mgrid[0:H, 0:W]
    lon = -180 + xx / W * 150; lat = 34 - yy / H * 84
    i = np.clip(((lat + 89.875) / 0.5).round().astype(int), 0, a.shape[0] - 1); j = np.clip((((lon % 360) - 0.125) / 0.5).round().astype(int), 0, a.shape[1] - 1)
    v = a[i, j]; v = np.where(np.isnan(v), -9, v)
    al = np.clip((v - 2.0) / 0.8, 0, 1) * 0.95
    cor = np.zeros((H, W, 3)); t = np.clip((v - 2.0) / 2.5, 0, 1)[..., None]
    cor = np.array([1.0, 0.55, 0.05]) * (1 - t) + np.array([0.92, 0.07, 0.04]) * t
    nucleo = np.clip((v - 4.0) / 1.5, 0, 1)[..., None]; cor = cor * (1 - nucleo) + np.array([1.0, 0.86, 0.3]) * nucleo
    out = arr * (1 - al[..., None]) + cor * al[..., None]
    im = Image.fromarray((out * 255).astype(np.uint8)).filter(ImageFilter.SMOOTH).convert("RGBA")
    g = json.load(open(f"{D}/br.json")); d = ImageDraw.Draw(im)
    geoms = [f["geometry"] for f in g["features"]] if "features" in g else [g["geometry"] if "geometry" in g else g]
    for ge in geoms:
        polys = ge["coordinates"] if ge["type"] == "MultiPolygon" else [ge["coordinates"]]
        for p in polys:
            pts = [proj(x, y) for x, y in p[0]]; d.line(pts + [pts[0]], fill=(255, 255, 255, 255), width=9, joint="curve")
    palavra(im, "QUAL", (70, 560), tam=220); palavra(im, "RÉGUA?", (70, 780), tam=220)
    return im.convert("RGB")
def thumb_b():
    im = Image.new("RGBA", (W, H), (251, 248, 241, 255)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(ANTON, 520)
    d.text((60, 520), "2,73", font=ImageFont.truetype(ANTON, 400), fill=(150, 150, 150), anchor="lm")
    d.line((50, 580, 640, 450), fill=(232, 80, 91), width=46)
    # seta
    d.line((680, 520, 800, 520), fill=(31, 42, 68), width=30); d.polygon([(800, 470), (865, 520), (800, 570)], fill=(31, 42, 68))
    palavra(im, "2,15", (890, 520), tam=560, ancora="lm", esp=18)
    etiqueta(im, "NOAA · SET–NOV 2026", (W // 2, 990), tam=64, fundo=(31, 42, 68), ancora="mm")
    return im.convert("RGB")
def thumb_c():
    src = Image.open(f"{V}/dl/commons/copernicus-2023-11-20.jpg").convert("RGB")
    sx = src.width / 1400; box = (int(390 * sx), int(440 * sx), int(1150 * sx), int(440 * sx) + int(760 * sx * 9 / 16))
    im = src.crop(box).resize((W, H), Image.LANCZOS)
    arr = np.asarray(im).astype(np.float32) / 255; arr = np.clip((arr - 0.03) * 1.2, 0, 1); im = Image.fromarray((arr * 255).astype(np.uint8)).convert("RGBA")
    etiqueta(im, "RS · NOV 2023", (70, 70), tam=60, fundo=(31, 42, 68))
    palavra(im, "MAIS", (1180, 540), tam=220); palavra(im, "FRACO?", (1180, 760), tam=220)
    return im.convert("RGB")
ims = {"a": thumb_a(), "b": thumb_b(), "c": thumb_c()}
f = ImageFont.truetype(ANTON, 26)
grade = Image.new("RGB", (3 * 340 + 20, 270), (255, 255, 255)); g = ImageDraw.Draw(grade)
for k, (n, im) in enumerate(ims.items()):
    im.resize((1280, 720), Image.LANCZOS).save(f"{OUT}/previa-{n}-1280.jpg", quality=88)
    p = im.resize((320, 180), Image.LANCZOS); p.save(f"{OUT}/previa-{n}-320.jpg", quality=90)
    grade.paste(p, (10 + k * 340, 10))
    fs = ImageFont.truetype(os.path.expanduser("~/workspace/fabrica-youtube/pesquisa/canal-clima-2026-11/identidade/fontes/Anton-Regular.ttf"), 17)
    txt = TIT[n]; linhas = [txt[:42], txt[42:]] if len(txt) > 42 else [txt]
    for li, l in enumerate(linhas): g.text((10 + k * 340, 198 + li * 22), l.strip(), font=fs, fill=(20, 20, 20))
grade.save(f"{OUT}/previas-320-com-titulo.jpg", quality=90)
print("ok")
