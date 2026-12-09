"""Prévias r2 (Em Relevo 011, US$ 0). A conflito-xvy: o mesmo Pacífico em 07/12/2026 em duas leituras (anomalia OISST × anomalia − piso
dos trópicos 1,53 °C), recorte de perto 160°E–80°W, 17°S–17°N, Blue Marble NG (GIBS). B numero-estatistica: régua graduada com a marca
de 1983 (2,40, RONI) e 2026 parando abaixo (2,15). C documento-evidencia: Sentinel-2 20/11/2023 de perto, água da cheia em ciano (máscara por cor)."""
import os, sys, re, numpy as np
sys.path.insert(0, os.path.expanduser("~/workspace/fabrica-youtube/canais/em-relevo/temporada-el-nino/thumbs/kit"))
from texto import palavra, etiqueta, ANTON
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
D = os.path.expanduser("~/cache/tmp/el011"); OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); V = os.path.dirname(OUT)
W, H = 1920, 1080; PISO = 1.53
TIT = {"a": "Super El Niño: pelo termômetro antigo é o maior; pela NOAA, ainda não",
       "b": "Super El Niño: a régua nova da NOAA que muda o tamanho dele",
       "c": "O maior El Niño do termômetro antigo, e o RS com menos chuva que o normal"}
def anom():
    t = open(f"{D}/glob_340.ascii").read()
    nt, nla, nlo = map(int, re.search(r"anom\[time = (\d+)\]\[lat = (\d+)\]\[lon = (\d+)\]", t).groups())
    vals = []
    for ln in t.split("anom.anom")[1].splitlines()[1:]:
        m = re.match(r"^\[(\d+)\]\[(\d+)\], (.*)$", ln)
        if m: vals.append([float(x) for x in m.group(3).split(",")])
        elif vals and not ln.strip(): break
    a = np.array(vals).reshape(nla, nlo); a[np.abs(a) > 100] = np.nan; return a
def painel(a, desconto, w, h):
    bw = Image.open(f"{D}/bm_w.jpg").convert("RGB"); be = Image.open(f"{D}/bm_e.jpg").convert("RGB")
    bm = Image.new("RGB", (bw.width + be.width, bw.height)); bm.paste(bw, (0, 0)); bm.paste(be, (bw.width, 0)); bm = bm.resize((w, h), Image.LANCZOS)
    arr = np.asarray(bm).astype(np.float32) / 255
    lum = arr.mean(-1, keepdims=True); mar = (arr[..., 2:3] >= arr[..., 0:1]) & (lum < 0.25)
    arr = np.where(mar, np.clip(arr * 0.6 + np.array([0.10, 0.42, 0.78]) * 0.75, 0, 1), np.clip(arr * 1.3, 0, 1))
    yy, xx = np.mgrid[0:h, 0:w]; lon = 160 + xx / w * 120; lat = 17 - yy / h * 34
    i = np.clip(((lat + 89.875) / 0.5).round().astype(int), 0, a.shape[0] - 1); j = np.clip(((lon % 360 - 0.125) / 0.5).round().astype(int), 0, a.shape[1] - 1)
    v = np.nan_to_num(a[i, j], nan=-9) - desconto
    al = np.clip((v - 2.0) / 0.6, 0, 1) * 0.95; t = np.clip((v - 2.0) / 2.5, 0, 1)[..., None]
    cor = np.array([1.0, 0.55, 0.05]) * (1 - t) + np.array([0.92, 0.07, 0.04]) * t
    n = np.clip((v - 4.0) / 1.5, 0, 1)[..., None]; cor = cor * (1 - n) + np.array([1.0, 0.86, 0.3]) * n
    out = arr * (1 - al[..., None]) + cor * al[..., None]
    return Image.fromarray((out * 255).astype(np.uint8)).filter(ImageFilter.SMOOTH)
def thumb_a():
    a = anom(); im = Image.new("RGBA", (W, H))
    im.paste(painel(a, 0, W, H // 2), (0, 0)); im.paste(painel(a, PISO, W, H // 2), (0, H // 2))
    d = ImageDraw.Draw(im); d.rectangle((0, H // 2 - 6, W, H // 2 + 6), fill=(251, 248, 241))
    palavra(im, "QUAL RÉGUA?", (W // 2, H // 2), tam=210, ancora="mm")
    return im.convert("RGB")
def thumb_b():
    im = Image.new("RGBA", (W, H), (251, 248, 241, 255)); d = ImageDraw.Draw(im)
    x0, x1, y0, y1 = 760, 1160, 90, 1000   # régua vertical: 0 em y1, 2,5 em y0
    def y(v): return y1 - ((v - 1.5) / 1.0) * (y1 - y0)   # trecho 1,5 (forte) → 2,5 (histórico)
    d.rounded_rectangle((x0, y0 - 30, x1, y1 + 30), 24, fill=(255, 214, 64), outline=(14, 20, 38), width=10)
    f = ImageFont.truetype(ANTON, 54)
    for k in range(15, 26):
        v = k / 10; L = 120 if k % 5 == 0 else 60
        d.line((x0, y(v), x0 + L, y(v)), fill=(14, 20, 38), width=8 if k % 5 == 0 else 5)
        if k % 5 == 0: d.text((x0 + 140, y(v)), f"{v:.1f}".replace(".", ","), font=f, fill=(14, 20, 38), anchor="lm")
    # 1983 (2,40) em coral; 2026 (2,15) em navy
    d.line((x0 - 330, y(2.40), x1 + 40, y(2.40)), fill=(232, 80, 91), width=22)
    palavra(im, "1983", (x0 - 350, y(2.40)), tam=190, ancora="rm", cor=(232, 80, 91), contorno=(251, 248, 241), esp=10, sombra=False)
    d.polygon([(x1 + 40, y(2.15)), (x1 + 160, y(2.15) - 70), (x1 + 160, y(2.15) + 70)], fill=(14, 20, 38))
    d.line((x1 + 150, y(2.15), x1 + 260, y(2.15)), fill=(14, 20, 38), width=30)
    palavra(im, "2026", (x1 + 280, y(2.15)), tam=230, ancora="lm", esp=16)
    return im.convert("RGB")
def thumb_c():
    src = Image.open(f"{V}/dl/commons/copernicus-2023-11-20.jpg").convert("RGB"); sx = src.width / 1400
    box = (int(240 * sx), int(590 * sx), int(240 * sx) + int(300 * sx), int(590 * sx) + int(300 * sx * 9 / 16))
    im = src.crop(box).resize((W, H), Image.LANCZOS); arr = np.asarray(im).astype(np.float32)
    r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
    agua = (r > g * 0.98) & (r > b * 1.05) & (r > 70) & (r < 200) & ((r - b) > 12)   # água barrenta (marrom) × lavoura verde
    m = Image.fromarray((agua * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(2))
    mk = np.asarray(m).astype(np.float32)[..., None] / 255 * 0.85
    out = arr * (1 - mk) + np.array([63, 216, 255]) * mk
    im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    etiqueta(im, "RS · 20 NOV 2023", (70, 70), tam=60, fundo=(31, 42, 68))
    palavra(im, "MAIS", (1220, 560), tam=220); palavra(im, "FRACO?", (1220, 780), tam=220)
    return im.convert("RGB"), float(agua.mean())
ims = {"a": thumb_a(), "b": thumb_b()}; c, frac = thumb_c(); ims["c"] = c; print("fração de água (C):", round(frac, 2))
grade = Image.new("RGB", (3 * 340 + 20, 270), (255, 255, 255)); g = ImageDraw.Draw(grade)
fs = ImageFont.truetype(ANTON, 17)
for k, (n, im) in enumerate(ims.items()):
    im.resize((1280, 720), Image.LANCZOS).save(f"{OUT}/previa-{n}-r2-1280.jpg", quality=88)
    p = im.resize((320, 180), Image.LANCZOS); p.save(f"{OUT}/previa-{n}-r2-320.jpg", quality=90); grade.paste(p, (10 + k * 340, 10))
    txt = TIT[n]; cut = txt.rfind(" ", 0, 42); linhas = [txt[:cut], txt[cut:]] if len(txt) > 42 else [txt]
    for li, l in enumerate(linhas): g.text((10 + k * 340, 198 + li * 22), l.strip(), font=fs, fill=(20, 20, 20))
grade.save(f"{OUT}/previas-r2-320-com-titulo.jpg", quality=90); print("ok")
