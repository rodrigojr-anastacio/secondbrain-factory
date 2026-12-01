"""[002] Thumbs v2 "vibrante" (29/11/2026) do 001-80s-toys: mesmos conceitos/textos do EMBALAGEM.md r3, regras de REGRAS.md.
Bases: base/VA_*.jpg e base/VC_pistol.jpg (Codex, fundo verde -> recorte), objetos da B v1 (public/img/O*.png), F01 (cozinha).
Saída: A1 A2 B1 B2 C1 C2 .jpg (1280x720) nesta pasta. Rode: tools/.venv/bin/python thumbs_v2.py"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

AQ = os.path.dirname(os.path.abspath(__file__)); V = os.path.abspath(f"{AQ}/.."); F = f"{V}/public/fonts"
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


PAPEL = "#F4EBDD"
LEG = ["LEAD", "COIN", "DYE", "TRINKETS", "WHISKEY", "SICK"]; OBJS = ["O40", "O43", "O46", "O47", "O49", "O53"]
def cover(im, w=W, h=H):
    im = im.convert("RGB"); r = max(w / im.width, h / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2; return im.crop((x, y, x + w, y + h))
def sombra_txt(base, xy, s, size, cor="white", stroke=8, rot=0):
    txt(base, xy, [(s, cor)], size, stroke=stroke, rot=rot, sombra=(7, 9))

# ================= ORIGINAL (estilo v1 do 001: bases do Codex, texto composto aqui)
def orig_A():
    A = cover(Image.open(f"{AQ}/base/TA.jpg")).convert("RGBA")
    sombra_txt(A, (975, 190), "lead.", 190, "white", 8)
    etiqueta(A, (960, 450), "1906", AMA, -7, 56)
    salvar(A, "../entrega/thumbnail-A") if False else A.convert("RGB").save(f"{AQ}/thumb-A.jpg", quality=90)
def orig_B():
    B = Image.new("RGB", (W, H), PAPEL); d = ImageDraw.Draw(B)
    for x in range(0, W, 40): d.line((x, 0, x, H), fill="#EADFCB", width=1)
    cw, ch = 400, 345
    for i, (o, leg) in enumerate(zip(OBJS, LEG)):
        cx, cy = 40 + (i % 3) * (cw + 20) + cw // 2, 25 + (i // 3) * (ch + 20)
        im = Image.open(f"{V}/public/img/{o}.png").convert("RGBA"); r = min((cw - 40) / im.width, 190 / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
        ox, oy = cx - im.width // 2, cy + 5 + (190 - im.height) // 2
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel("A").point(lambda v: 150 if v > 40 else 0))
        cont = im.getchannel("A").filter(ImageFilter.MaxFilter(9)); bk = Image.new("RGBA", im.size, (21, 18, 28, 255)); bk.putalpha(cont)
        B.paste(sh, (ox + 9, oy + 11), sh); B.paste(bk, (ox, oy), bk); B.paste(im, (ox, oy), im)
        f = font(ANTON, 84 if len(leg) < 6 else 66); y = cy + 215
        d.text((cx + 3, y + 4), leg, font=f, fill="#C9BBA3", anchor="mt"); d.text((cx, y), leg, font=f, fill=VERM if i == 0 else CARV, anchor="mt")
        if i == 0: d.ellipse((cx - 190, cy - 10, cx + 190, cy + 305), outline=VERM, width=12)
    B.save(f"{AQ}/thumb-B.jpg", quality=90)
def orig_C():
    C = cover(Image.open(f"{V}/imagens/F21.jpg")).convert("RGBA")
    circulo(C, (672, 410, 812, 550), VERM, 10)
    sombra_txt(C, (300, 150), "1\u00a2", 260, AMA, 10)
    C.convert("RGB").save(f"{AQ}/thumb-C.jpg", quality=90)

# ================= VIBRANTE (REGRAS.md do 001/thumbs/v2-vibrante)
JAR = saturar(chroma(f"{AQ}/base/VA_jar.jpg"), 1.25, 1.12); PIG = saturar(chroma(f"{AQ}/base/VC_pig.jpg"), 1.25, 1.12)
OBJ = {o: saturar(Image.open(f"{V}/public/img/{o}.png"), 1.35, 1.1) for o in OBJS}
def vib_A():
    A = radial("#5FE3FF", "#1450D8", 0.4, 0.5, raios=18, cor_raio="#FFFFFF", giro=5)
    adesivo(A, JAR, (390, 380), alt=620, rot=-6, borda=16, brilho="#FFFFFF")
    txt(A, (950, 235), [("lead.", "white")], 230, stroke=15, rot=-3)
    etiqueta(A, (960, 520), "1906", AMA, -7, 64)
    salvar(A, "thumb-A-vibrante")
def vib_B():
    B = radial("#3FD0FF", "#0E3FB8", 0.5, 0.5); d = ImageDraw.Draw(B); cw, ch = 420, 360
    for i, (o, leg) in enumerate(zip(OBJS, LEG)):
        cx, cy = 10 + (i % 3) * cw + cw // 2, (i // 3) * ch
        d.rounded_rectangle((cx - 196, cy + 14, cx + 196, cy + ch - 14), 26, fill="#FFFFFF", outline=CARV, width=6)
        im = OBJ[o]; alt = 200 if im.width / im.height < 2.2 else None
        adesivo(B, im, (cx, cy + 130), alt=alt, larg=None if alt else 330, borda=10, preto=5, sombra=(9, 11))
        fl = font(ANTON, 84 if len(leg) < 6 else 64); d.text((cx + 3, cy + 262 + 4), leg, font=fl, fill="#BBBBBB", anchor="mt"); d.text((cx, cy + 262), leg, font=fl, fill=VERM if i == 0 else CARV, anchor="mt")
        if i == 0:
            d.rounded_rectangle((cx - 207, cy + 6, cx + 207, cy + ch - 2), 30, outline=CARV, width=24); d.rounded_rectangle((cx - 203, cy + 10, cx + 203, cy + ch - 6), 28, outline=VERM, width=14)
    salvar(B, "thumb-B-vibrante")
def vib_C():
    C = radial("#FFF27A", "#FF9A1F", 0.62, 0.55, raios=16, cor_raio="#FFFFFF")
    x0, y0, r = adesivo(C, PIG, (740, 430), larg=800, rot=-4, borda=16, brilho="#FFFFFF")
    circulo(C, (930, 395, 1075, 540), VERM, 14)
    txt(C, (230, 170), [("1\u00a2", "white")], 330, stroke=16, rot=-4)
    salvar(C, "thumb-C-vibrante")
orig_A(); orig_B(); orig_C(); vib_A(); vib_B(); vib_C()
