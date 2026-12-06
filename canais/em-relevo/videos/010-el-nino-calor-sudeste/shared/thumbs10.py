"""Em Relevo 010: as 3 thumbs finais (código, US$ 0, sem IA), uma por conceito do EMBALAGEM.md (aprovado no crivo r3): A cena-acao (Brasília 30/08, "AQUI, SIM"),
B documento-evidencia (mapa IMERG set–nov/2026, "SÃO PAULO"), C numero-estatistica ("2×" sobre céu de onda de calor). Composições em embalagem/kit/ (previas_r2.py, previas.py).
Uso (raiz do repo): tools/.venv/bin/python <este arquivo> [--alt] -> entrega/thumb-A/B/C.jpg (1280×720, < 500 KB) + entrega/thumbnail.jpg (= A)"""
import os, sys
from PIL import Image
R = os.path.expanduser("~/workspace/fabrica-youtube"); V = f"{R}/canais/em-relevo/videos/010-el-nino-calor-sudeste"
sys.path.insert(0, f"{V}/embalagem/kit"); sys.path.insert(0, f"{R}/canais/em-relevo/temporada-el-nino/thumbs/kit")
import previas, previas_r2
OUT = f"{V}/entrega"; os.makedirs(OUT, exist_ok=True)
def salva(im, nome, pasta=OUT):
    im = im.convert("RGB").resize((1280, 720), Image.LANCZOS)
    for q in (90, 84, 78, 72):
        im.save(f"{pasta}/{nome}.jpg", quality=q, optimize=True)
        if os.path.getsize(f"{pasta}/{nome}.jpg") < 500 * 1024: break
    print(nome, os.path.getsize(f"{pasta}/{nome}.jpg") // 1024, "KB")
if __name__ == "__main__":
    salva(previas_r2.thumb_a(), "thumb-A"); salva(previas_r2.thumb_b(), "thumb-B"); salva(previas.thumb_c(), "thumb-C")
    Image.open(f"{OUT}/thumb-A.jpg").save(f"{OUT}/thumbnail.jpg", quality=90)
