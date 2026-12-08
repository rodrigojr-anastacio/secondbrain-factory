"""Alinha BG3B (olhos abertos) ao BG3A (ECC afim) e grava só o rosto como PNG de quadro inteiro com alfa macio."""
import sys, numpy as np, cv2
a = cv2.imread("img/BG3A.jpg"); b = cv2.imread("img/BG3B.jpg")
ga = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32); gb = cv2.cvtColor(b, cv2.COLOR_BGR2GRAY).astype(np.float32)
w = np.eye(2, 3, dtype=np.float32)
_, w = cv2.findTransformECC(ga, gb, w, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), None, 7)
print("ECC", np.round(w, 4).tolist())
bw = cv2.warpAffine(b, w, (a.shape[1], a.shape[0]), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP)
cx, cy, rx, ry = [int(v) for v in sys.argv[1:5]]
m = np.zeros(a.shape[:2], np.float32)
cv2.ellipse(m, (cx, cy), (rx, ry), 0, 0, 360, 1.0, -1)
m = cv2.GaussianBlur(m, (0, 0), 14)
cv2.imwrite("cut/cam/p3_olhos.png", np.dstack([bw, (m * 255).astype(np.uint8)]))
comp = (a * (1 - m[..., None]) + bw * m[..., None]).astype(np.uint8)
cv2.imwrite("cut/cam/p3_olhos_teste.jpg", comp[cy - 260:cy + 260, cx - 400:cx + 400])
dif = np.abs(a.astype(int) - bw.astype(int)).mean(); print("dif média quadro inteiro", round(dif, 2))
