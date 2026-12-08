"""Recorte por chroma magenta -> PNG com alfa, aparado e alinhado (pés no chão, centro) entre poses do mesmo personagem.
Uso: python -I recorte.py <pasta_chars> <pasta_saida>"""
import sys, json
from pathlib import Path
import numpy as np, cv2

src, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)

def alfa(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.int32)
    b, g, r = [img[..., i].astype(np.int32) for i in range(3)]
    # magenta: R e B altos, G baixo
    mag = ((r - g) > 90) & ((b - g) > 70) & (np.abs(r - b) < 110)
    fundo = mag.astype(np.uint8)
    # só o fundo conectado à borda
    n, lab = cv2.connectedComponents(fundo)
    borda = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(borda))
    a = (~bg).astype(np.uint8) * 255
    # maior componente do personagem + buracos internos magenta (entre braço e corpo) também viram fundo
    a = np.where(mag, 0, a).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > 0).astype(np.uint8))
    keep = np.zeros_like(a)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] > 1500: keep[lab == i] = 255
    a = cv2.erode(keep, np.ones((3, 3), np.uint8), 1)
    a = cv2.GaussianBlur(a, (3, 3), 0.8)
    # despill: reduz magenta na franja
    rgb = img.copy().astype(np.int32)
    lim = np.minimum(rgb[..., 1] + 40, 255)
    franja = (a > 0) & (a < 250)
    for c in (0, 2):
        ch = rgb[..., c]; ch[franja] = np.minimum(ch[franja], lim[franja]); rgb[..., c] = ch
    return np.dstack([rgb.astype(np.uint8), a])

grupos = {"J": ["J1", "J2", "J1C", "J3"], "H": ["H1", "H2", "H3"]}
meta = {}
for g, ids in grupos.items():
    rgba = {i: alfa(cv2.imread(str(src / f"{i}.jpg"))) for i in ids}
    ref = rgba[ids[0]]
    # alinha J1C (piscada) ao J1 por ECC (translação) na região da cabeça
    if g == "J":
        for i in ("J1C", "J2"):
            a1 = cv2.cvtColor(ref[..., :3], cv2.COLOR_BGR2GRAY).astype(np.float32)
            a2 = cv2.cvtColor(rgba[i][..., :3], cv2.COLOR_BGR2GRAY).astype(np.float32)
            y0, y1 = (600, 1500) if i == "J2" else (0, 1536)  # J2: corpo (cabeça muda)
            w = np.eye(2, 3, dtype=np.float32)
            try:
                _, w = cv2.findTransformECC(a1[y0:y1], a2[y0:y1], w, cv2.MOTION_EUCLIDEAN,
                                            (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-5), None, 5)
                rgba[i] = cv2.warpAffine(rgba[i], w, (ref.shape[1], ref.shape[0]), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP)
                print(i, "ECC", np.round(w, 3).tolist())
            except cv2.error as e:
                print(i, "ECC falhou", e)
    for i, im in rgba.items():
        ys, xs = np.where(im[..., 3] > 20)
        meta[i] = {"y_pes": int(ys.max()), "x_centro": int((xs.min() + xs.max()) / 2), "altura": int(ys.max() - ys.min()),
                   "bbox": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]}
        cv2.imwrite(str(out / f"{i}.png"), im)
json.dump(meta, open(out / "meta.json", "w"), indent=1)
print(json.dumps(meta))
