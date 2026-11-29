"""Thumbs v2 "vibrante" (29/11/2026) do 001-80s-toys: mesmos conceitos/textos do EMBALAGEM.md r3, regras de REGRAS.md.
Bases: base/VA_*.jpg e base/VC_pistol.jpg (Codex, fundo verde -> recorte), objetos da B v1 (public/img/O*.png), F01 (cozinha).
Saída: A1 A2 B1 B2 C1 C2 .jpg (1280x720) nesta pasta. Rode: tools/.venv/bin/python thumbs_v2.py"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

AQ = os.path.dirname(os.path.abspath(__file__)); V = os.path.abspath(f"{AQ}/../.."); F = f"{V}/public/fonts"
W, H = 1280, 720
CARV, AMA, CIA, MAG, VERM, VERDE, LAR = "#15121C", "#FFD23F", "#22D3EE", "#FF3D8B", "#E63946", "#2BC46B", "#FF8C1A"
ANTON = "Anton-Regular.ttf"
def font(n, s): return ImageFont.truetype(f"{F}/{n}", s)
def rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

# ---------- fundos
def radial(c_in, c_out, cx=0.5, cy=0.45, w=W, h=H, raios=0, cor_raio=None, giro=0):
    y, x = np.mgrid[0:h, 0:w].astype(float); r = np.sqrt(((x - cx * w) / w) ** 2 + ((y - cy * h) / h) ** 2) / 0.75
    r = np.clip(r, 0, 1)[..., None] ** 1.3; a, b = np.array(rgb(c_in), float), np.array(rgb(c_out), float)
    im = a * (1 - r) + b * r
    if raios:
        ang = (np.degrees(np.arctan2(y - cy * h, x - cx * w)) + giro) % (360 / raios)
        m = (ang < 180 / raios)[..., None] * (1 - r) * 0.22; cr = np.array(rgb(cor_raio or "#FFFFFF"), float)
        im = im * (1 - m) + cr * m
    return Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).convert("RGBA")

# ---------- recorte de fundo verde chapado (+ tira o vazamento verde)
def chroma(path):
    a = np.asarray(Image.open(path).convert("RGB")).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    verde = g - np.maximum(r, b); alfa = np.clip(1 - (verde - 40) / 70, 0, 1)
    g2 = np.where(verde > 0, np.maximum(r, b) + np.clip(verde, 0, 25) * 0.2, g); a[..., 1] = g2
    im = Image.fromarray(a.astype(np.uint8)); m = Image.fromarray((alfa * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5))
    im.putalpha(m); return im.crop(im.getbbox())

def saturar(im, s=1.3, c=1.1):
    al = im.getchannel("A") if im.mode == "RGBA" else None; x = ImageEnhance.Contrast(ImageEnhance.Color(im.convert("RGB")).enhance(s)).enhance(c)
    if al: x = x.convert("RGBA"); x.putalpha(al)
    return x

def adesivo(base, im, xy, alt=None, larg=None, rot=0, borda=14, preto=5, sombra=(14, 16), brilho=None):
    """objeto recortado com contorno branco grosso + filete preto + sombra dura (+ glow opcional), centrado em xy"""
    im = im.convert("RGBA")
    r = (alt / im.height) if alt else (larg / im.width); im = im.resize((max(1, round(im.width * r)), max(1, round(im.height * r))), Image.LANCZOS)
    p = borda + preto + 40; c = Image.new("RGBA", (im.width + 2 * p, im.height + 2 * p), (0, 0, 0, 0)); c.paste(im, (p, p), im); im = c
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    A = im.getchannel("A").point(lambda v: 255 if v > 90 else 0)
    def dil(n): return A.filter(ImageFilter.MaxFilter(n | 1)).filter(ImageFilter.GaussianBlur(1))
    branco, preto_m = dil(2 * borda + 1), dil(2 * (borda + preto) + 1)
    x0, y0 = int(xy[0] - im.width / 2), int(xy[1] - im.height / 2)
    if brilho:
        g = Image.new("RGBA", im.size, rgb(brilho) + (0,)); g.putalpha(dil(2 * (borda + preto) + 31).filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * 0.9)))
        base.alpha_composite(g, (x0, y0))
    sh = Image.new("RGBA", im.size, (21, 18, 28, 0)); sh.putalpha(preto_m.point(lambda v: int(v * 0.85)))
    base.alpha_composite(sh, (x0 + sombra[0], y0 + sombra[1]))
    for m, col in ((preto_m, (21, 18, 28)), (branco, (255, 255, 255))):
        L = Image.new("RGBA", im.size, col + (0,)); L.putalpha(m); base.alpha_composite(L, (x0, y0))
    base.alpha_composite(im, (x0, y0))
    return x0 + p, y0 + p, r

def txt(base, xy, partes, size, stroke=14, rot=0, sombra=(9, 12)):
    """partes = [(texto, cor), ...] numa linha; contorno carvão grosso + sombra dura"""
    f = font(ANTON, size); d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    ws = [d0.textlength(s, font=f) for s, _ in partes]; tw = sum(ws); asc, desc = f.getmetrics(); pad = stroke + 40
    L = Image.new("RGBA", (int(tw) + 2 * pad + sombra[0], asc + desc + 2 * pad + sombra[1]), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for dx, dy, sombra_on in ((sombra[0], sombra[1], True), (0, 0, False)):
        x = pad
        for (s, c), w in zip(partes, ws):
            col = CARV if sombra_on else c
            d.text((x + dx, pad + dy), s, font=f, fill=col, stroke_width=stroke, stroke_fill=CARV); x += w
    L = L.crop(L.getbbox())
    if rot: L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    base.alpha_composite(L, (int(xy[0] - L.width / 2), int(xy[1] - L.height / 2)))

def etiqueta(base, xy, s, cor, rot, size=40, tcor=CARV):
    f = font(ANTON, size); bb = ImageDraw.Draw(Image.new("RGBA", (1, 1))).textbbox((0, 0), s, font=f)
    w, h = bb[2] + 36, bb[3] + 26; L = Image.new("RGBA", (w + 30, h + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle((16, 16, w + 14, h + 14), fill=CARV); d.rectangle((6, 6, w, h), fill=cor, outline=CARV, width=6); d.text((24, 14), s, font=f, fill=tcor)
    L = L.rotate(rot, expand=True, resample=Image.BICUBIC); base.alpha_composite(L, (int(xy[0] - L.width / 2), int(xy[1] - L.height / 2)))

def seta(base, p0, p1, cor=VERM, larg=26, cab=70):
    """seta vermelha grossa com contorno branco e preto (estilo MrBeast)"""
    d = ImageDraw.Draw(base); ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    q = (p1[0] - cab * 0.8 * math.cos(ang), p1[1] - cab * 0.8 * math.sin(ang))
    pts = [p1, (p1[0] - cab * math.cos(ang - 0.5), p1[1] - cab * math.sin(ang - 0.5)), (p1[0] - cab * math.cos(ang + 0.5), p1[1] - cab * math.sin(ang + 0.5))]
    for w_extra, col in ((22, CARV), (12, "white"), (0, cor)):
        d.line([p0, q], fill=col, width=larg + w_extra)
        if w_extra: d.polygon(pts, fill=col, outline=col, width=w_extra)
        else: d.polygon(pts, fill=col)
    d.ellipse((p0[0] - larg / 2, p0[1] - larg / 2, p0[0] + larg / 2, p0[1] + larg / 2), fill=cor)

def circulo(base, box, cor=VERM, w=14):
    d = ImageDraw.Draw(base); x0, y0, x1, y1 = box
    d.ellipse((x0 - 5, y0 - 5, x1 + 5, y1 + 5), outline=CARV, width=w + 10); d.ellipse((x0, y0, x1, y1), outline=cor, width=w)

def salvar(im, nome):
    p = f"{AQ}/{nome}.jpg"; im.convert("RGB").save(p, quality=92); print(nome, os.path.getsize(p) // 1024, "KB")

# ---------- objetos
DART = saturar(chroma(f"{AQ}/base/VA_dart.jpg"), 1.2); BAL = saturar(chroma(f"{AQ}/base/VA_balloon.jpg"), 1.15)
CLK = saturar(chroma(f"{AQ}/base/VA_clackers.jpg"), 1.15); GUN = saturar(chroma(f"{AQ}/base/VC_pistol.jpg"), 1.25, 1.15)

# ---------- A: dardo gigante + "too late." + 3 etiquetas pequenas
def thumbA(fundo, nome, com_seta=False):
    A = fundo
    adesivo(A, BAL, (205, 430), alt=380, rot=8)
    adesivo(A, CLK, (1065, 500), alt=380, rot=-6)
    adesivo(A, DART, (555, 370), alt=650, rot=12, borda=16, brilho="#FFFFFF")
    txt(A, (985, 125), [("too late.", "white")], 175, stroke=14, rot=-3)
    etiqueta(A, (690, 470), "BANNED 1988", AMA, -7, 40)
    etiqueta(A, (205, 655), "WARNING 1994", CIA, 6, 40)
    etiqueta(A, (1085, 665), "SEIZED 1985", MAG, -5, 40)
    
    salvar(A, nome)
thumbA(radial("#FFF27A", "#FF9A1F", 0.45, 0.45, raios=18, cor_raio="#FFFFFF"), "A1")
thumbA(radial("#5FE3FF", "#1450D8", 0.45, 0.45, raios=18, cor_raio="#FFFFFF", giro=5), "A2")

# ---------- B: grade 3x2 com atraso em anos, objetos-adesivo maiores, baú com círculo + seta
OBJ = {o: saturar(Image.open(f"{V}/public/img/{o}.png"), 1.35, 1.1) for o in ("O10", "O01", "O15", "O22", "O17", "O19")}
def anos(base, cx, y, a, b, size=96, s_cor=CARV):
    f = font(ANTON, size); d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    w1, wa, w2 = (d0.textlength(s, font=f) for s in (a, "→", b)); tot = w1 + wa + w2 + 28
    txt(base, (cx, y), [(a + " ", VERM), ("→", "white"), (" " + b, VERDE)], size, stroke=11, sombra=(6, 8))
def thumbB(fundo, nome, painel=None):
    B = fundo; itens = [("O10", "'85", "'89"), ("O01", "'70", "'88"), ("O15", "'77", "'99"), ("O22", "'82", "'88"), ("O17", "'83", "'09"), ("O19", "'80", "'94")]
    cw, ch = 420, 360
    for i, (o, a, b) in enumerate(itens):
        cx, cy = 10 + (i % 3) * cw + cw // 2, (i // 3) * ch
        if painel:
            d = ImageDraw.Draw(B); d.rounded_rectangle((cx - 196, cy + 14, cx + 196, cy + ch - 14), 26, fill=painel, outline=CARV, width=6)
        im = OBJ[o]; alt = 205 if im.width / im.height < 2.2 else None
        adesivo(B, im, (cx, cy + 128), alt=alt, larg=None if alt else 330, borda=10, preto=5, sombra=(9, 11))
        anos(B, cx, cy + 292, a, b, size=88)
        if o == "O17":
            d = ImageDraw.Draw(B); d.rounded_rectangle((cx - 207, cy + 6, cx + 207, cy + ch - 2), 30, outline=CARV, width=24); d.rounded_rectangle((cx - 203, cy + 10, cx + 203, cy + ch - 6), 28, outline=VERM, width=14)
    salvar(B, nome)
thumbB(radial("#FFF27A", "#FFB21F", 0.5, 0.5, raios=20, cor_raio="#FFFFFF"), "B1")
thumbB(radial("#3FD0FF", "#0E3FB8", 0.5, 0.5), "B2", painel="#FFFFFF")

# ---------- C: antes (sem ponta, apagado) × hoje (ponta laranja, vibrante)
def sem_laranja(im):
    a = np.asarray(im).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (r > 150) & (r - b > 90) & (g < r * 0.75)
    m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7))) > 0
    a[m, :3] = [30, 30, 34]; return Image.fromarray(a.astype(np.uint8), "RGBA")
def cozinha(desat=0.35, esc=0.75, blur=0):
    k = Image.open(f"{V}/imagens/F01.jpg").convert("RGB"); r = max(640 / k.width, 720 / k.height)
    k = k.resize((round(k.width * r), round(k.height * r)), Image.LANCZOS); x = min(max(0, 380), k.width - 640); k = k.crop((x, 0, x + 640, 720))
    if blur: k = k.filter(ImageFilter.GaussianBlur(blur))
    k = ImageEnhance.Brightness(ImageEnhance.Color(k).enhance(desat)).enhance(esc); return k.convert("RGBA")
def laranja(pos):
    ox, oy, r = pos; a = np.asarray(GUN).astype(int); R, G, B, A = (a[..., k] for k in range(4))
    ys, xs = np.nonzero((A > 128) & (R > 180) & (R - B > 90) & (G < R * 0.8) & (G > 40))
    return ox + xs.min() * r, oy + ys.min() * r, ox + xs.max() * r, oy + ys.max() * r
def thumbC(direita, nome, modo):
    C = Image.new("RGBA", (W, H)); C.alpha_composite(direita, (640, 0))
    if modo == 1:   # mesma arma grande dos dois lados; esquerda sem ponta em cozinha apagada
        C.alpha_composite(cozinha(0.3, 0.62, blur=6), (0, 0))
        adesivo(C, sem_laranja(GUN), (325, 440), larg=560, borda=10, preto=5)
        pos = adesivo(C, GUN, (935, 450), larg=530, borda=14, brilho=LAR)
        x0, y0, x1, y1 = laranja(pos); circulo(C, (x0 - 45, y0 - 45, x1 + 45, y1 + 45), VERM, 14)
    else:           # foto original da cozinha (só levemente apagada) × arma vibrante + seta na ponta
        C.alpha_composite(cozinha(0.55, 0.8), (0, 0))
        pos = adesivo(C, GUN, (935, 440), larg=560, borda=14, brilho="#FFFFFF")
        x0, y0, x1, y1 = laranja(pos); seta(C, (x1 - 150, y1 + 230), ((x0 + x1) / 2, y1 + 22))
    d = ImageDraw.Draw(C); d.rectangle((632, 0, 648, H), fill=CARV); d.rectangle((636, 0, 644, H), fill=AMA)
    txt(C, (640, 112), [("WHY ", "white"), ("ORANGE?", LAR)], 170, stroke=15)
    etiqueta(C, (140, 655), "1987", "#F4EBDD", -4, 54); etiqueta(C, (1135, 660) if modo == 1 else (760, 660), "TODAY", "white", 4, 54)
    salvar(C, nome)
thumbC(radial("#5FE3FF", "#1450D8", 0.5, 0.55, w=640, raios=14, cor_raio="#FFFFFF"), "C1", 1)
thumbC(radial("#FFF27A", "#FF9A1F", 0.5, 0.55, w=640, raios=14, cor_raio="#FFFFFF"), "C2", 2)
