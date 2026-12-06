"""Em Relevo 010, rodada 2 do crivo: Thumb A (cena-acao: foto real Agência Brasil, CC BY 3.0 BR, Paulo Pinto, Ibirapuera/SP 09/09/2026)
e Thumb B (documento-evidencia: NASA GPM IMERG, anomalia set–nov/2026 em gradiente real, recorte do Centro-Sul, selo de período).
Thumb C segue em previas.py. Uso: python previas_r2.py <a|b|todas>."""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
from previas import K, E, V, W, H, texto, ufs, thumb_c

def thumb_a_r2():  # r2 (reprovada no crivo r2: "frio" exagerava o dado e repetia o herói da B); guardada só como histórico
    bg = Image.open(f"{V}/dl/abr/_int8789.jpg").convert("RGB")
    w, h = bg.size; ch = int(w * 9 / 16); y0 = int((h - ch) * 0.35)
    bg = bg.crop((0, y0, w, y0 + ch)).resize((W, H), Image.LANCZOS).convert("RGBA")
    texto.etiqueta(bg, "SÃO PAULO · SET 2026", (60, 60), tam=50, fundo=(31, 42, 68))
    texto.palavra(bg, "FRIO NO", (70, 790), tam=210, ancora="ls"); texto.palavra(bg, "EL NIÑO?", (70, 1045), tam=230, ancora="ls")
    return bg

def thumb_a():
    # r3: o lado QUENTE da linha. Brasília, 30/08/2026, "dia mais quente do ano" (Fabio Rodrigues-Pozzebom/Agência Brasil, CC BY 3.0 BR)
    bg = Image.open(f"{V}/dl/abr2/pzzb5237.jpg").convert("RGB")      # 6000×4000
    w, h = bg.size; ch = int(w * 9 / 16); y0 = int((h - ch) * 0.45)
    bg = bg.crop((0, y0, w, y0 + ch)).resize((W, H), Image.LANCZOS)
    bg = ImageEnhance.Contrast(ImageEnhance.Color(bg).enhance(1.15)).enhance(1.08)
    a = np.array(bg).astype(float); a[..., 0] = np.clip(a[..., 0] * 1.06 + 8, 0, 255); a[..., 2] *= 0.90   # tom quente
    bg = Image.fromarray(a.astype(np.uint8)).convert("RGBA")
    texto.etiqueta(bg, "BRASÍLIA · AGO 2026", (60, 60), tam=50, fundo=(31, 42, 68))
    texto.palavra(bg, "AQUI,", (70, 790), tam=240, ancora="ls")
    texto.palavra(bg, "SIM", (70, 1040), tam=260, ancora="ls")
    return bg

def thumb_b():
    o, s_, l, n = -62.0, -27.0, -38.0, -13.5          # 24° × 13,5° = 16:9: a faixa (sul) e o lado de fora (norte)
    bg = Image.new("RGBA", (W, H), (251, 248, 241, 255))
    px = lambda lon, lat: ((lon - o) / (l - o) * W, (n - lat) / (n - s_) * H)
    cam = Image.open(f"{V}/dados/nasa/imerg-SE-CO-set-nov-anomalia-camada.png").convert("RGBA")
    c = np.array(cam).astype(float); r, g, al = c[..., 0], c[..., 1], c[..., 3]
    t0 = np.clip((185 - r) / 150.0, 0, 1)
    pos = (g > r + 15) & (al > 30) & (t0 > 0.25)
    t = np.clip((185 - r) / 150.0, 0, 1)                 # vermelho cai com o excesso (+0 → +600 mm)
    c0, c1 = np.array([190, 222, 245]), np.array([8, 62, 170])
    rgb = c0[None, None, :] * (1 - t[..., None]) + c1[None, None, :] * t[..., None]
    out = np.zeros(c.shape, np.uint8); out[..., :3] = rgb.astype(np.uint8)
    out[..., 3] = np.where(pos, 120 + 135 * t, 0).astype(np.uint8)
    lay = Image.fromarray(out, "RGBA")
    x0, y0 = px(-61.9941406, -8.00586); x1, y1 = px(-61.9941406 + 0.01171875 * cam.size[0], -8.00586 - 0.01172116 * cam.size[1])
    lay = lay.resize((int(x1 - x0), int(y1 - y0)), Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); L.alpha_composite(lay, (int(x0), int(y0)))
    terra = Image.new("L", (W, H), 0); dt = ImageDraw.Draw(terra)
    for f in json.load(open(os.path.expanduser("~/cache/nasa/ne_50m_admin_0_countries.geojson")))["features"]:
        g2 = f["geometry"]; ps = g2["coordinates"] if g2["type"] == "MultiPolygon" else [g2["coordinates"]]
        for pp in ps: dt.polygon([px(x, y) for x, y in pp[0]], fill=255)
    mar = Image.new("RGBA", (W, H), (214, 232, 243, 255)); bg = Image.composite(bg, mar, terra)
    L2 = np.array(L); L2[..., 3] = (L2[..., 3] * (np.array(terra) / 255.0)).astype(np.uint8); bg.alpha_composite(Image.fromarray(L2, "RGBA"))
    d = ImageDraw.Draw(bg); ufs(d, px, sel=("35",), cor=(31, 42, 68, 200), w=3, wsel=7)
    cx, cy = px(-46.63, -23.55); d.ellipse((cx - 17, cy - 17, cx + 17, cy + 17), fill=(232, 80, 91, 255), outline=(251, 248, 241, 255), width=5)
    texto.palavra(bg, "SÃO PAULO", (cx + 30, cy - 30), tam=120, ancora="rd", esp=12)
    texto.etiqueta(bg, "CHUVA · SET–NOV 2026 · NASA", (W - 50, 55), tam=52, fundo=(31, 42, 68), ancora="ra")
    return bg

if __name__ == "__main__":
    q = sys.argv[1]
    for k, fn in (("a", thumb_a), ("b", thumb_b)):
        if q in (k, "todas"):
            im = fn().convert("RGB"); im.resize((1280, 720), Image.LANCZOS).save(f"{E}/previa-{k}-1280.jpg", quality=88)
            im.resize((320, 180), Image.LANCZOS).save(f"{E}/previa-{k}-320.jpg", quality=90); print(k, "ok")
