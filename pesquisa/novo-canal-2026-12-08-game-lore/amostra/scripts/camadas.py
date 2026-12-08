"""Recorta uma pintura em camadas por profundidade, com preenchimento atrás de cada camada.
Uso: camadas.py <img> <depth16.png> <saida_dir> <prefixo> '<json cfg>'
cfg: {"limiares":[t1,t2,...], "sujeito":{"semente":[x,y], "limiar":t}, "frente_x_min":0.55}
Saída: <prefixo>_L0.jpg (fundo opaco) e <prefixo>_L1..Ln.png (RGBA), + <prefixo>_labels.jpg
"""
import sys, json, numpy as np, cv2
src, dep, out, pre, cfg = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], json.loads(sys.argv[5])
img = cv2.imread(src)
H, W = img.shape[:2]
d = cv2.imread(dep, cv2.IMREAD_UNCHANGED).astype(np.float32) / 65535
d = cv2.bilateralFilter(d, 9, 0.05, 5)  # suaviza sem borrar bordas
lab = np.zeros((H, W), np.uint8)
for i, t in enumerate(cfg["limiares"], 1):
    lab[d >= t] = i
n = len(cfg["limiares"])
if "sujeito" in cfg:
    s = cfg["sujeito"]
    m = (d >= s["limiar"]).astype(np.uint8)
    k, cc = cv2.connectedComponents(m)
    sx, sy = int(s["semente"][0] * W), int(s["semente"][1] * H)
    lab_id = cc[sy, sx]
    assert lab_id > 0, "semente fora do sujeito"
    subj = cc == lab_id
    subj = cv2.morphologyEx(subj.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)) > 0
    # fora do sujeito, nada acima da camada n-? : rebaixa o que for "perto" mas não sujeito
    n += 1
    lab[subj] = n
# forçar: caixas [x0,y0,x1,y1] (fração) onde d >= min_d vira a camada "label" (ex.: Gandalf no alto da torre)
yy, xx = np.mgrid[0:H, 0:W]
for f in cfg.get("forcar", []):
    x0, y0, x1, y1 = f["box"]
    m = (xx >= x0 * W) & (xx < x1 * W) & (yy >= y0 * H) & (yy < y1 * H) & (d >= f["min_d"]) 
    alvo = f["label"] if f["label"] >= 0 else n
    lab[m & (lab < alvo)] = alvo
cv2.imwrite(f"{out}/{pre}_labels.jpg", cv2.applyColorMap((lab * (255 // max(n, 1))).astype(np.uint8), cv2.COLORMAP_VIRIDIS))

def preencher(base, mask):
    """inpainting Telea em 1/3 da resolução (regiões grandes) + colagem só na máscara"""
    f = 3
    sm = cv2.resize(base, (W // f, H // f), interpolation=cv2.INTER_AREA)
    mm = cv2.resize(mask.astype(np.uint8) * 255, (W // f, H // f), interpolation=cv2.INTER_NEAREST)
    mm = cv2.dilate(mm, np.ones((3, 3), np.uint8))
    fill = cv2.inpaint(sm, mm, 9, cv2.INPAINT_TELEA)
    fill = cv2.GaussianBlur(fill, (0, 0), 2)
    fill = cv2.resize(fill, (W, H), interpolation=cv2.INTER_CUBIC)
    r = base.copy()
    r[mask] = fill[mask]
    return r

# Alfa de cada camada = sua região dilatada (engole a franja da borda); o preenchimento
# da camada de trás fica só por baixo desse alfa, então o quadro parado = original.
RA = 4
A = [None] + [cv2.dilate((lab >= k).astype(np.uint8), np.ones((2 * RA + 1,) * 2, np.uint8)) > 0 for k in range(1, n + 1)]
for k in range(0, n + 1):
    rgb = img.copy()
    if k < n:
        cobre = cv2.erode(A[k + 1].astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        if cobre.any():
            rgb = preencher(img, cobre)
    if k == 0:
        cv2.imwrite(f"{out}/{pre}_L0.jpg", rgb, [cv2.IMWRITE_JPEG_QUALITY, 92])
        continue
    a = cv2.GaussianBlur(A[k].astype(np.float32), (0, 0), 1.3)
    rgba = np.dstack([rgb, (a * 255).astype(np.uint8)])
    cv2.imwrite(f"{out}/{pre}_L{k}.png", rgba, [cv2.IMWRITE_PNG_COMPRESSION, 6])
print(pre, "camadas:", n + 1, "cobertura:", [round(float((lab == k).mean()), 3) for k in range(n + 1)])
