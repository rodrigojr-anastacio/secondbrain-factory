"""Em Relevo 010: camadas georreferenciadas para o Remotion -> remotion/public/m10/. Campo Tmax CPC (vermelho × azul) + linha de anomalia 0; IMERG em gradiente azul.
Mapa-base: br.jpg a 120 px/grau (lon -76..-32, lat 6..-35). Camada CPC: lon -63..-36.5, lat -8..-27.5 (120 px/grau). Roda uma vez: python3 shared/camadas10.py"""
import json, numpy as np
from pathlib import Path
from PIL import Image, ImageFilter
R = Path(__file__).parent.parent; OUT = R / "remotion/public/m10"; OUT.mkdir(parents=True, exist_ok=True)
PPD = 120; LON0, LON1, LAT0, LAT1 = -63.0, -36.5, -8.0, -27.5
W, H = int((LON1 - LON0) * PPD), int((LAT0 - LAT1) * PPD)
def campo(nome, saida):
    z = np.load(R / f"dados/cpc/{nome}.npz"); a, lat, lon = z["anom"], z["lat"], z["lon"]
    # grade 0,5° -> preenche NaN com 0 só para interpolar, máscara de dado separada
    ok = np.isfinite(a).astype(np.float32); v = a.copy()
    for _ in range(60):   # preenche vazios por vizinhança (só para interpolar; a máscara 'ok' esconde)
        if not np.isnan(v).any(): break
        p = np.pad(v, 1, constant_values=np.nan); viz = np.stack([p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]]); m = np.nanmean(viz, 0) if False else None
        s_ = np.nansum(viz, 0); n_ = np.sum(~np.isnan(viz), 0); v = np.where(np.isnan(v) & (n_ > 0), s_ / np.maximum(n_, 1), v)
    v = np.nan_to_num(v).astype(np.float32)
    def up(m):
        im = Image.fromarray(m, "F"); h0, w0 = m.shape
        # extensão da grade em graus: células de 0,5° centradas em lon/lat
        ex = (lon[-1] - lon[0] + 0.5, lat[0] - lat[-1] + 0.5)
        full = im.resize((int(ex[0] * PPD), int(ex[1] * PPD)), Image.BICUBIC)
        canvas = Image.new("F", (W, H), 0.0); x = int(round((lon[0] - 0.25 - LON0) * PPD)); y = int(round((LAT0 - (lat[0] + 0.25)) * PPD))
        canvas.paste(full, (x, y)); return np.array(canvas)
    A = up(v); M = np.clip(up(ok), 0, 1)
    A = np.array(Image.fromarray(A, "F").filter(ImageFilter.GaussianBlur(6))) if False else A
    rgba = np.zeros((H, W, 4), np.uint8)
    q = np.clip(np.abs(A) / 3.0, 0, 1)
    quente = A > 0
    cor_q = np.array([232, 55, 40]); cor_f = np.array([40, 110, 215])
    rgb = np.where(quente[..., None], cor_q[None, None], cor_f[None, None])
    rgba[..., :3] = rgb.astype(np.uint8)
    al = (0.22 + 0.50 * q) * (M > 0.55)
    ramp = np.minimum(np.minimum(np.arange(H)[:, None], H - 1 - np.arange(H)[:, None]), np.minimum(np.arange(W)[None, :], W - 1 - np.arange(W)[None, :])) / 240.0
    al = al * np.clip(ramp, 0, 1)
    rgba[..., 3] = (al * 255).astype(np.uint8)
    Image.fromarray(rgba, "RGBA").save(OUT / f"cpc-{saida}.png")
    # linha: cruzamento de zero na anomalia suavizada, dilatada
    S = A
    sg = S > 0; edge = np.zeros_like(sg)
    edge[:-1] |= sg[:-1] != sg[1:]; edge[:, :-1] |= sg[:, :-1] != sg[:, 1:]
    edge &= (M > 0.9)
    e = Image.fromarray((edge * 255).astype(np.uint8), "L").filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(1.2))
    L = np.zeros((H, W, 4), np.uint8); L[..., :3] = 255; L[..., 3] = np.array(e)
    Image.fromarray(L, "RGBA").save(OUT / f"linha-{saida}.png")
    print(saida, A.min(), A.max())
for n, s in (("tmax-son2026", "son2026"), ("tmax-nov2026", "nov2026"), ("tmax-son2023", "son2023"), ("tmax-son2015", "son2015")): campo(n, s)

def imerg(src, saida):
    cam = Image.open(src).convert("RGBA"); c = np.array(cam).astype(float); r, g, al = c[..., 0], c[..., 1], c[..., 3]
    t = np.clip((185 - r) / 150.0, 0, 1); pos = (g > r + 15) & (al > 30) & (t > 0.25)
    c0, c1 = np.array([190, 222, 245]), np.array([8, 62, 170]); rgb = c0[None, None] * (1 - t[..., None]) + c1[None, None] * t[..., None]
    out = np.zeros(c.shape, np.uint8); out[..., :3] = rgb.astype(np.uint8); hh, ww = pos.shape; ramp = np.minimum(np.minimum(np.arange(hh)[:, None], hh - 1 - np.arange(hh)[:, None]), np.minimum(np.arange(ww)[None, :], ww - 1 - np.arange(ww)[None, :])) / 70.0
    out[..., 3] = (np.where(pos, 120 + 135 * t, 0) * np.clip(ramp, 0, 1)).astype(np.uint8)
    im = Image.fromarray(out, "RGBA").filter(ImageFilter.GaussianBlur(2)); im.save(OUT / f"imerg-{saida}.png"); print(saida, im.size)
imerg(R / "dados/nasa26b/imerg-2026-anomalia-camada.png", "2026")
imerg(R / "dados/nasa23/imerg-2023-anomalia-camada.png", "2023")
