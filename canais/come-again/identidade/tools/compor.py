# Come Again? (@ComeAgainFiles): gera avatar-1..5.png, banner-1..2.jpg, previa-avatares.jpg e previa-recortes.jpg.
# 100% vetor/código (PIL), sem imagem gerada por IA: custo US$ 0. Fontes OFL em ../fontes.
# Rodar: ~/workspace/fabrica-youtube/tools/.venv/bin/python tools/compor.py   (a partir de canais/come-again/identidade)
import math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(D, *a)

# Paleta "retrô quente" (diferente de Dossier/tinta, historia/bonequinhos e Clearance/azul-noite-amarelo-ciano)
CREAM = (0xF4, 0xE8, 0xD0)
TOMATO = (0xE2, 0x45, 0x2B)
MUSTARD = (0xF2, 0xB3, 0x3D)
TEAL = (0x1E, 0x3D, 0x47)      # azul-petróleo escuro
SEA = (0x2F, 0x7F, 0x7A)       # petróleo médio (apoio)
INK = (0x14, 0x24, 0x2A)

SHRIK = lambda s: ImageFont.truetype(P("fontes", "Shrikhand-Regular.ttf"), s)   # título/“?”
BOWL = lambda s: ImageFont.truetype(P("fontes", "BowlbyOne-Regular.ttf"), s)    # monograma, selos
RIGHT = lambda s: ImageFont.truetype(P("fontes", "Righteous-Regular.ttf"), s)   # tagline
SS = 2  # supersampling dos avatares


# ---------------- utilitários ----------------
def star_poly(cx, cy, r_out, r_in, n, rot=0):
    pts = []
    for i in range(2 * n):
        r = r_out if i % 2 == 0 else r_in
        a = rot + math.pi * i / n
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def sunburst(d, cx, cy, R, n, c1, c2, rot=0):
    for i in range(n):
        a0 = rot + 2 * math.pi * i / n
        a1 = rot + 2 * math.pi * (i + 1) / n
        d.polygon([(cx, cy), (cx + R * math.cos(a0), cy + R * math.sin(a0)),
                   (cx + R * math.cos(a1), cy + R * math.sin(a1))], fill=c1 if i % 2 == 0 else c2)


def text_shadow(d, xy, t, font, fill, shadow, off, anchor="mm", stroke=0, stroke_fill=None):
    x, y = xy
    for k in range(1, off + 1, max(1, off // 12)):
        d.text((x + k, y + k), t, font=font, fill=shadow, anchor=anchor, stroke_width=stroke, stroke_fill=shadow)
    d.text((x + off, y + off), t, font=font, fill=shadow, anchor=anchor, stroke_width=stroke, stroke_fill=shadow)
    d.text((x, y), t, font=font, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=stroke_fill or fill)


def arc_text(img, text, cx, cy, r, mid_deg, font, col, top=True, spacing=0):
    d = ImageDraw.Draw(img)
    widths = [d.textlength(c, font=font) + spacing for c in text]
    ang_total = sum(widths) / r
    a = math.radians(mid_deg) - (ang_total / 2 if top else -ang_total / 2)
    for c, wd in zip(text, widths):
        step = wd / r
        am = a + (step / 2 if top else -step / 2)
        tile = Image.new("RGBA", (int(font.size * 2), int(font.size * 2)), (0, 0, 0, 0))
        ImageDraw.Draw(tile).text((tile.width / 2, tile.height / 2), c, font=font, fill=col, anchor="mm")
        rot = -math.degrees(am) - 90 if top else -math.degrees(am) + 90
        tile = tile.rotate(rot, resample=Image.BICUBIC, expand=True)
        x, y = cx + r * math.cos(am), cy + r * math.sin(am)
        img.alpha_composite(tile, (int(x - tile.width / 2), int(y - tile.height / 2)))
        a += step if top else -step


def halftone(img, box, col, step, rmax, direction="diag"):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = box
    for y in range(int(y0), int(y1), step):
        for x in range(int(x0), int(x1), step):
            t = ((x - x0) / (x1 - x0) + (y - y0) / (y1 - y0)) / 2 if direction == "diag" else (y - y0) / (y1 - y0)
            r = rmax * max(0, 1 - t)
            if r > 0.6:
                d.ellipse([x - r, y - r, x + r, y + r], fill=col)


def tv(d, cx, cy, w, body, screen, trim, ink, knob=None, s=1):
    """TV retrô de tubo (anos 60-70) centrada em (cx, cy) com largura w. Retorna a caixa da tela."""
    h = w * 0.78
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    lw = max(2, int(w * 0.022))
    # antenas
    d.line([(cx, y0 + 4 * s), (cx - w * 0.30, y0 - h * 0.42)], fill=ink, width=lw)
    d.line([(cx, y0 + 4 * s), (cx + w * 0.26, y0 - h * 0.46)], fill=ink, width=lw)
    for (ax, ay) in ((cx - w * 0.30, y0 - h * 0.42), (cx + w * 0.26, y0 - h * 0.46)):
        rr = w * 0.03
        d.ellipse([ax - rr, ay - rr, ax + rr, ay + rr], fill=trim, outline=ink, width=lw // 2 + 1)
    d.ellipse([cx - w * 0.09, y0 - h * 0.09, cx + w * 0.09, y0 + h * 0.07], fill=body, outline=ink, width=lw)
    # pés
    for fx in (x0 + w * 0.16, x1 - w * 0.16):
        d.polygon([(fx - w * 0.05, y1 - 2), (fx + w * 0.05, y1 - 2), (fx + w * 0.07 * (1 if fx > cx else -1) + 0, y1 + h * 0.12),
                   (fx + w * 0.03 * (1 if fx > cx else -1), y1 + h * 0.12)], fill=ink)
    # corpo
    d.rounded_rectangle([x0, y0, x1, y1], radius=w * 0.10, fill=body, outline=ink, width=lw)
    # painel lateral
    px0 = x1 - w * 0.24
    d.rounded_rectangle([px0, y0 + h * 0.12, x1 - w * 0.06, y1 - h * 0.12], radius=w * 0.03, fill=trim, outline=ink, width=lw // 2 + 1)
    for i, ky in enumerate((y0 + h * 0.30, y0 + h * 0.52)):
        kr = w * 0.055
        kx = (px0 + x1 - w * 0.06) / 2
        d.ellipse([kx - kr, ky - kr, kx + kr, ky + kr], fill=knob or body, outline=ink, width=lw // 2 + 1)
        d.line([(kx, ky), (kx + kr * 0.7 * math.cos(-0.9 - i), ky + kr * 0.7 * math.sin(-0.9 - i))], fill=ink, width=lw // 2 + 1)
    for i in range(3):
        gy = y0 + h * (0.68 + i * 0.07)
        d.line([(px0 + w * 0.03, gy), (x1 - w * 0.09, gy)], fill=ink, width=max(1, lw // 2))
    # tela
    sb = (x0 + w * 0.07, y0 + h * 0.11, px0 - w * 0.04, y1 - h * 0.11)
    d.rounded_rectangle([sb[0] - lw, sb[1] - lw, sb[2] + lw, sb[3] + lw], radius=w * 0.09, fill=ink)
    d.rounded_rectangle(sb, radius=w * 0.08, fill=screen)
    return sb


# ---------------- avatares ----------------
def avatar(n):
    S = 800 * SS
    c = S / 2
    if n == 1:  # "?" gigante dentro de balão de fala, sobre fundo tomate com raios
        img = Image.new("RGBA", (S, S), TOMATO + (255,))
        d = ImageDraw.Draw(img)
        sunburst(d, c, c * 1.02, S, 24, TOMATO, (0xD2, 0x3A, 0x22), rot=0.07)
        # balão (elipse + rabicho), sombra petróleo deslocada
        bx0, by0, bx1, by1 = 120 * SS, 110 * SS, 680 * SS, 610 * SS
        tail = [(250 * SS, 540 * SS), (190 * SS, 700 * SS), (380 * SS, 590 * SS)]
        o = 22 * SS
        d.ellipse([bx0 + o, by0 + o, bx1 + o, by1 + o], fill=TEAL)
        d.polygon([(x + o, y + o) for x, y in tail], fill=TEAL)
        d.ellipse([bx0, by0, bx1, by1], fill=CREAM, outline=INK, width=12 * SS)
        d.polygon(tail, fill=CREAM)
        d.line([tail[0], tail[1], tail[2]], fill=INK, width=12 * SS, joint="curve")
        d.ellipse([bx0 + 12 * SS, by0 + 12 * SS, bx1 - 12 * SS, by1 - 12 * SS], fill=CREAM)
        d.polygon([(258 * SS, 560 * SS), (205 * SS, 670 * SS), (360 * SS, 585 * SS)], fill=CREAM)
        text_shadow(d, (c + 4 * SS, 372 * SS), "?", SHRIK(470 * SS), TOMATO, TEAL, 16 * SS)
        # brilhos mostarda
        for (sx, sy, r) in ((640, 150, 46), (700, 250, 26), (110, 300, 30)):
            d.polygon(star_poly(sx * SS, sy * SS, r * SS, r * 0.38 * SS, 4, rot=-math.pi / 2), fill=MUSTARD, outline=INK)
    elif n == 2:  # TV retrô mostarda com "?" na tela
        img = Image.new("RGBA", (S, S), TEAL + (255,))
        d = ImageDraw.Draw(img)
        halftone(img, (0, 0, S, S), SEA, 34 * SS, 9 * SS)
        d.ellipse([c - 330 * SS, c - 300 * SS, c + 330 * SS, c + 360 * SS], fill=(0x24, 0x4A, 0x55))
        sb = tv(d, c, c + 70 * SS, 560 * SS, MUSTARD, CREAM, TOMATO, INK, knob=CREAM, s=SS)
        scx, scy = (sb[0] + sb[2]) / 2, (sb[1] + sb[3]) / 2
        # linhas de varredura discretas
        for y in range(int(sb[1]) + 10 * SS, int(sb[3]), 14 * SS):
            d.line([(sb[0] + 20 * SS, y), (sb[2] - 20 * SS, y)], fill=(0xEA, 0xDB, 0xBE), width=3 * SS)
        text_shadow(d, (scx, scy + 4 * SS), "?", SHRIK(300 * SS), TOMATO, TEAL, 10 * SS)
        # reflexo
        d.arc([sb[0] + 18 * SS, sb[1] + 16 * SS, sb[0] + 140 * SS, sb[1] + 130 * SS], 190, 260, fill=(255, 255, 255), width=8 * SS)
    elif n == 4:  # selo do avatar-3 sem "FILES": "COME" em cima, "AGAIN" embaixo, "?" grande no centro
        img = Image.new("RGBA", (S, S), CREAM + (255,))
        d = ImageDraw.Draw(img)
        sunburst(d, c, c, S, 32, CREAM, (0xEC, 0xDC, 0xBC))
        d.polygon(star_poly(c + 16 * SS, c + 16 * SS, 392 * SS, 352 * SS, 30), fill=TEAL)
        d.polygon(star_poly(c, c, 392 * SS, 352 * SS, 30), fill=TOMATO, outline=INK)
        d.ellipse([c - 318 * SS, c - 318 * SS, c + 318 * SS, c + 318 * SS], fill=CREAM, outline=INK, width=8 * SS)
        d.ellipse([c - 290 * SS, c - 290 * SS, c + 290 * SS, c + 290 * SS], outline=TOMATO, width=6 * SS)
        arc_text(img, "COME", c, c, 222 * SS, -90, BOWL(92 * SS), TEAL, True, 14 * SS)
        arc_text(img, "AGAIN", c, c, 222 * SS, 90, BOWL(92 * SS), TEAL, False, 14 * SS)
        d = ImageDraw.Draw(img)
        for ang in (180, 0):
            x = c + 232 * SS * math.cos(math.radians(ang))
            d.polygon(star_poly(x, c, 30 * SS, 12 * SS, 4, rot=-math.pi / 2), fill=MUSTARD, outline=INK)
        text_shadow(d, (c - 4 * SS, c + 6 * SS), "?", SHRIK(330 * SS), TOMATO, TEAL, 14 * SS)
    elif n == 5:  # logotipo "Come / Again?" empilhado, Shrikhand, em disco tomate
        img = Image.new("RGBA", (S, S), CREAM + (255,))
        d = ImageDraw.Draw(img)
        sunburst(d, c, c, S, 32, CREAM, (0xF6, 0xD8, 0x8E))
        R = 372 * SS
        d.ellipse([c - R + 18 * SS, c - R + 18 * SS, c + R + 18 * SS, c + R + 18 * SS], fill=TEAL)
        d.ellipse([c - R, c - R, c + R, c + R], fill=TOMATO, outline=INK, width=10 * SS)
        r2 = R - 26 * SS
        d.ellipse([c - r2, c - r2, c + r2, c + r2], outline=MUSTARD, width=6 * SS)
        text_shadow(d, (c, c - 90 * SS), "Come", SHRIK(178 * SS), CREAM, TEAL, 10 * SS)
        text_shadow(d, (c, c + 80 * SS), "Again?", SHRIK(178 * SS), CREAM, TEAL, 10 * SS)
        for (sx, sy, r) in ((c - 255 * SS, c - 250 * SS, 34), (c + 265 * SS, c + 235 * SS, 26)):
            d.polygon(star_poly(sx, sy, r * SS, r * 0.38 * SS, 4, rot=-math.pi / 2), fill=MUSTARD, outline=INK)
    else:  # selo serrilhado com monograma "CA?"
        img = Image.new("RGBA", (S, S), CREAM + (255,))
        d = ImageDraw.Draw(img)
        sunburst(d, c, c, S, 32, CREAM, (0xEC, 0xDC, 0xBC))
        d.polygon(star_poly(c + 16 * SS, c + 16 * SS, 392 * SS, 352 * SS, 30), fill=TEAL)
        d.polygon(star_poly(c, c, 392 * SS, 352 * SS, 30), fill=TOMATO, outline=INK)
        d.ellipse([c - 318 * SS, c - 318 * SS, c + 318 * SS, c + 318 * SS], fill=CREAM, outline=INK, width=8 * SS)
        d.ellipse([c - 290 * SS, c - 290 * SS, c + 290 * SS, c + 290 * SS], outline=TOMATO, width=6 * SS)
        arc_text(img, "COME AGAIN", c, c, 232 * SS, -90, BOWL(64 * SS), TEAL, True, 8 * SS)
        arc_text(img, "FILES", c, c, 232 * SS, 90, BOWL(64 * SS), TEAL, False, 14 * SS)
        for ang in (180, 0):
            x = c + 232 * SS * math.cos(math.radians(ang))
            d.polygon(star_poly(x, c, 22 * SS, 9 * SS, 4, rot=-math.pi / 2), fill=MUSTARD, outline=INK)
        d = ImageDraw.Draw(img)
        text_shadow(d, (c - 4 * SS, c + 4 * SS), "CA?", BOWL(205 * SS), TOMATO, TEAL, 12 * SS)
    img = img.convert("RGB").resize((800, 800), Image.LANCZOS)
    img.save(P(f"avatar-{n}.png"), optimize=True)
    return img


# ---------------- banners ----------------
W, H = 2560, 1440
SAFE = (507, 508, 2053, 931)  # área segura 1546x423 centrada


def check_safe(d, xy, t, font, anchor="mm", extra=0):
    x0, y0, x1, y1 = d.textbbox(xy, t, font=font, anchor=anchor)
    box = (x0, y0, x1 + extra, y1 + extra)
    assert box[0] >= SAFE[0] and box[1] >= SAFE[1] and box[2] <= SAFE[2] and box[3] <= SAFE[3], ("texto fora da área segura", t, box, SAFE)


def scatter_icons(img, seed, avoid, cols):
    """Doodles retrô (?, estrelas, polaroids, TVs, raios) espalhados fora da caixa 'avoid'."""
    rnd = random.Random(seed)
    d = ImageDraw.Draw(img)
    placed = []
    tries = 0
    while len(placed) < 46 and tries < 4000:
        tries += 1
        x, y = rnd.uniform(40, W - 40), rnd.uniform(40, H - 40)
        r = rnd.uniform(38, 95)
        if avoid[0] - r - 40 < x < avoid[2] + r + 40 and avoid[1] - r - 40 < y < avoid[3] + r + 40:
            continue
        if any(math.hypot(x - px, y - py) < (r + pr) * 1.25 for px, py, pr in placed):
            continue
        placed.append((x, y, r))
        kind = rnd.choice(["q", "q", "star", "polaroid", "tv", "burst", "dot"])
        col = rnd.choice(cols)
        if kind == "q":
            tile = Image.new("RGBA", (int(r * 3), int(r * 3)), (0, 0, 0, 0))
            ImageDraw.Draw(tile).text((tile.width / 2, tile.height / 2), "?", font=SHRIK(int(r * 2.1)), fill=col, anchor="mm")
            tile = tile.rotate(rnd.uniform(-25, 25), resample=Image.BICUBIC)
            img.alpha_composite(tile, (int(x - tile.width / 2), int(y - tile.height / 2)))
        elif kind == "star":
            d.polygon(star_poly(x, y, r * 0.8, r * 0.3, 4, rot=-math.pi / 2), fill=col)
        elif kind == "burst":
            d.polygon(star_poly(x, y, r * 0.8, r * 0.55, 12, rot=rnd.uniform(0, 1)), fill=col)
        elif kind == "dot":
            d.ellipse([x - r * 0.3, y - r * 0.3, x + r * 0.3, y + r * 0.3], fill=col)
        elif kind == "polaroid":
            tile = Image.new("RGBA", (int(r * 3), int(r * 3)), (0, 0, 0, 0))
            td = ImageDraw.Draw(tile)
            t0 = tile.width / 2
            td.rectangle([t0 - r * 0.8, t0 - r * 0.9, t0 + r * 0.8, t0 + r * 0.95], fill=CREAM, outline=INK, width=4)
            td.rectangle([t0 - r * 0.65, t0 - r * 0.75, t0 + r * 0.65, t0 + r * 0.45], fill=col if col != CREAM else MUSTARD)
            td.text((t0, t0 - r * 0.15), "?", font=SHRIK(int(r * 0.9)), fill=CREAM if col != CREAM else TOMATO, anchor="mm")
            tile = tile.rotate(rnd.uniform(-20, 20), resample=Image.BICUBIC)
            img.alpha_composite(tile, (int(x - tile.width / 2), int(y - tile.height / 2)))
        else:
            tv(d, x, y, r * 1.5, col, CREAM, TOMATO if col != TOMATO else MUSTARD, INK)
    return img


def banner(n):
    if n == 1:
        # raios mostarda/creme a partir do centro, título creme com sombra petróleo em placa tomate
        img = Image.new("RGBA", (W, H), CREAM + (255,))
        d = ImageDraw.Draw(img)
        sunburst(d, W / 2, H / 2, W * 1.2, 40, CREAM, (0xF6, 0xD8, 0x8E), rot=0.04)
        halftone(img, (0, 0, W, H), (0xE9, 0xC7, 0x7E), 30, 8)
        scatter_icons(img, 11, SAFE, [TOMATO, TEAL, SEA, MUSTARD])
        d = ImageDraw.Draw(img)
        # placa
        pb = (SAFE[0] + 40, SAFE[1] + 20, SAFE[2] - 40, SAFE[3] - 20)
        d.rounded_rectangle([pb[0] + 22, pb[1] + 22, pb[2] + 22, pb[3] + 22], radius=60, fill=TEAL)
        d.rounded_rectangle(pb, radius=60, fill=TOMATO, outline=INK, width=8)
        d.rounded_rectangle([pb[0] + 20, pb[1] + 20, pb[2] - 20, pb[3] - 20], radius=44, outline=MUSTARD, width=5)
        cx = W / 2
        t, f = "Come Again?", SHRIK(205)
        check_safe(d, (cx, SAFE[1] + 175), t, f, extra=14)
        text_shadow(d, (cx, SAFE[1] + 175), t, f, CREAM, TEAL, 14)
        s, f2 = "WAIT… THAT WAS REAL?", RIGHT(70)
        check_safe(d, (cx, SAFE[1] + 335), s, f2)
        d.text((cx, SAFE[1] + 335), s, font=f2, fill=MUSTARD, anchor="mm")
    else:
        # fundo petróleo com doodles; título creme à direita da TV, tagline longa
        img = Image.new("RGBA", (W, H), TEAL + (255,))
        halftone(img, (0, 0, W, H), (0x26, 0x4B, 0x56), 32, 9)
        scatter_icons(img, 23, SAFE, [TOMATO, MUSTARD, SEA, CREAM])
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([SAFE[0] - 10, SAFE[1] - 10, SAFE[2] + 10, SAFE[3] + 10], radius=50, fill=TEAL)
        # TV com "?" à esquerda
        tvx, tvy, tvw = SAFE[0] + 175, SAFE[1] + 242, 290
        sb = tv(d, tvx, tvy, tvw, MUSTARD, CREAM, TOMATO, INK, knob=CREAM)
        text_shadow(d, ((sb[0] + sb[2]) / 2, (sb[1] + sb[3]) / 2 + 2), "?", SHRIK(150), TOMATO, TEAL, 6)
        tx = SAFE[0] + 380
        t, f = "Come Again?", SHRIK(152)
        check_safe(d, (tx, SAFE[1] + 30), t, f, anchor="la", extra=12)
        text_shadow(d, (tx, SAFE[1] + 30), t, f, CREAM, TOMATO, 12, anchor="la")
        d.rectangle([tx + 6, SAFE[1] + 275, tx + 380, SAFE[1] + 285], fill=MUSTARD)
        s, f2 = "The weird true stories behind everyday things.", RIGHT(48)
        check_safe(d, (tx + 4, SAFE[1] + 325), s, f2, anchor="la")
        d.text((tx + 4, SAFE[1] + 325), s, font=f2, fill=MUSTARD, anchor="la")
    img = img.convert("RGB")
    q = 90
    while True:
        img.save(P(f"banner-{n}.jpg"), quality=q, optimize=True)
        if os.path.getsize(P(f"banner-{n}.jpg")) < 1_000_000 or q <= 60:
            break
        q -= 5
    return img


# ---------------- prévias ----------------
def previa(banners):
    PW = 1280
    sc = PW / W
    tiles = []
    lab = RIGHT(22)
    for i, b in enumerate(banners, 1):
        t = b.resize((PW, int(H * sc)), Image.LANCZOS).convert("RGB")
        dd = ImageDraw.Draw(t, "RGBA")
        cy0, cy1 = (H - 423) / 2 * sc, (H + 423) / 2 * sc
        dd.rectangle([0, cy0, PW - 1, cy1], outline=(255, 220, 0), width=3)
        dd.rectangle([SAFE[0] * sc, SAFE[1] * sc, SAFE[2] * sc, SAFE[3] * sc], outline=(0, 255, 0), width=3)
        dd.rectangle([0, 0, PW, 34], fill=(0, 0, 0, 170))
        dd.text((10, 6), f"banner-{i}: TV = tudo | amarelo = desktop 2560x423 | verde = celular/area segura 1546x423", font=lab, fill=(255, 255, 255))
        tiles.append(t)
        tiles.append(b.crop((0, (H - 423) // 2, W, (H + 423) // 2)).resize((PW, int(423 * sc)), Image.LANCZOS))  # desktop
        tiles.append(b.crop(SAFE).resize((773, 211), Image.LANCZOS))  # celular
    h = sum(t.height for t in tiles) + 20 * (len(tiles) + 1)
    out = Image.new("RGB", (PW + 40, h), (30, 30, 30))
    y = 20
    for t in tiles:
        out.paste(t, (20, y))
        y += t.height + 20
    out.save(P("previa-recortes.jpg"), quality=86)

    av = Image.new("RGB", (5 * 340 + 40, 340 + 150), (40, 40, 40))
    ad = ImageDraw.Draw(av)
    for i in range(1, 6):
        a = Image.open(P(f"avatar-{i}.png")).convert("RGB")
        m = Image.new("L", (800, 800), 0)
        ImageDraw.Draw(m).ellipse([0, 0, 799, 799], fill=255)
        x = 20 + (i - 1) * 340
        av.paste(a.resize((300, 300), Image.LANCZOS), (x, 20), m.resize((300, 300), Image.LANCZOS))
        av.paste(a.resize((98, 98), Image.LANCZOS), (x + 101, 340), m.resize((98, 98), Image.LANCZOS))
        ad.text((x + 150, 455), f"avatar-{i}", font=lab, fill=(220, 220, 220), anchor="mm")
    av.save(P("previa-avatares.jpg"), quality=90)


if __name__ == "__main__":
    for i in (1, 2, 3, 4, 5):
        avatar(i)
    bs = [banner(i) for i in (1, 2)]
    previa(bs)
    for f in sorted(os.listdir(D)):
        if f.endswith(("png", "jpg")):
            print(f, os.path.getsize(P(f)) // 1024, "KB")
