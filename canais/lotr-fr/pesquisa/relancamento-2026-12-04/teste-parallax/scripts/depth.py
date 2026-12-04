"""Mapa de profundidade (Depth Anything V2 Small, ONNX, CPU). Uso: depth.py <modelo.onnx> <img> <saida_png>"""
import sys, time, numpy as np, cv2, onnxruntime as ort
mod, src, out = sys.argv[1:4]
img = cv2.imread(src)[:, :, ::-1].astype(np.float32) / 255.0
H, W = img.shape[:2]
h, w = 518, 924  # múltiplos de 14, ~16:9
x = cv2.resize(img, (w, h), interpolation=cv2.INTER_CUBIC)
x = (x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
x = x.transpose(2, 0, 1)[None].astype(np.float32)
s = ort.InferenceSession(mod, providers=["CPUExecutionProvider"])
t = time.time()
d = s.run(None, {s.get_inputs()[0].name: x})[0].squeeze()
print(f"{src}: inferência {time.time()-t:.1f}s")
d = cv2.resize(d, (W, H), interpolation=cv2.INTER_CUBIC)
d = (d - d.min()) / (d.max() - d.min())  # 1 = perto
cv2.imwrite(out, (d * 65535).astype(np.uint16))
cv2.imwrite(out.replace(".png", "_vis.jpg"), cv2.applyColorMap((d * 255).astype(np.uint8), cv2.COLORMAP_INFERNO))
