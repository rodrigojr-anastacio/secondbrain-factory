#!/usr/bin/env python3
"""Assets distintos/min e repetição num vídeo de referência (mp4 baixado) a partir da lista de cortes duros
(ffmpeg scene>0.3, pesquisa/ritmo-2026-11-30/dados/cortes/<id>.cuts.txt). 1 quadro no meio de cada plano
(+1 a cada 3 s em plano longo), dHash 16x16; mesmo asset = distância de Hamming ≤ 40/256.
"Repetido" = quadro igual a um plano anterior NÃO vizinho (reaparição). Uso: medir_modelo.py <mp4> <cuts.txt>"""
import sys, subprocess, json, numpy as np
from PIL import Image
import io
mp4, cuts = sys.argv[1], sys.argv[2]
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp4], capture_output=True, text=True).stdout)
c = [0.0] + [float(x) for x in open(cuts) if x.strip()] + [dur]
pts = []
for i in range(len(c) - 1):
    a, b = c[i], c[i + 1]
    if b - a < 0.2: continue
    n = max(1, int((b - a) // 3))
    for k in range(n): pts.append((i, a + (b - a) * (k + 0.5) / n, (b - a) / n))
def quadro(t):
    o = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-vf', 'scale=17:16,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
    a = np.frombuffer(o, dtype=np.uint8)
    if a.size != 17 * 16: return None
    a = a.reshape(16, 17).astype(int); return (a[:, 1:] > a[:, :-1]).flatten()
hs = []
for (i, t, d) in pts:
    h = quadro(t)
    if h is not None and h.sum() > 8: hs.append((i, t, d, h))   # descarta quadro quase liso (tela preta/cartela lisa)
clus = []   # [hash, n, último plano]
rep_t = 0.0; rep_n = 0
for (i, t, d, h) in hs:
    hit = None
    for cl in clus:
        if np.count_nonzero(cl[0] != h) <= 40: hit = cl; break
    if hit is None: clus.append([h, 1, i])
    else:
        if i - hit[2] > 1: rep_t += d; rep_n += 1
        hit[1] += 1; hit[2] = i
m = dur / 60
print(json.dumps({'mp4': mp4.split('/')[-1], 'dur_min': round(m, 2), 'planos_cortes': len(c) - 1, 'amostras': len(hs), 'assets_distintos': len(clus),
                  'assets_distintos_min': round(len(clus) / m, 1), 'reaparicoes': rep_n, 'pct_tempo_reaparicao': round(100 * rep_t / dur, 1),
                  'max_aparicoes_mesmo_asset': max(cl[1] for cl in clus)}, ensure_ascii=False))
