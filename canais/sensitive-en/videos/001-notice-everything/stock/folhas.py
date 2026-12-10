"""Folhas de conferência dos planos reais: 3 quadros (início/meio/fim) por vídeo ou a foto. Uso: python stock/folhas.py"""
import json, subprocess, os
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.abspath(__file__))
cred = json.load(open(f"{AQ}/CREDITOS.json")); cenas = json.load(open(f"{AQ}/../cenas_stock.json"))
mapa = json.load(open(f"{AQ}/mapa.json")) if os.path.exists(f"{AQ}/mapa.json") else {c["id"]: cred[i]["arquivo"] for i, c in enumerate(cenas)}
json.dump(mapa, open(f"{AQ}/mapa.json", "w"), indent=1)
f = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 15)
rows = []
for c in cenas:
    arq = f"{AQ}/{mapa[c['id']]}"
    ims = []
    if arq.endswith(".mp4"):
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", arq]).decode().strip())
        for k, fr in enumerate((0.12, 0.5, 0.88)):
            out = f"{AQ}/quadros/{c['id']}-{k}.jpg"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(dur * fr), "-i", arq, "-frames:v", "1", "-vf", "scale=320:-2", out], check=True)
            ims.append(Image.open(out))
    else:
        ims = [Image.open(arq).convert("RGB")]
        ims[0].thumbnail((640, 360))
    row = Image.new("RGB", (1300, 200), (25, 25, 30)); d = ImageDraw.Draw(row)
    d.text((5, 5), f"{c['id']} {c['bloco']} [{c['fonte'][6:]}] {c['busca']}  ->  {os.path.basename(arq)}", fill=(255, 255, 255), font=f)
    x = 5
    for im in ims:
        im = im.copy(); im.thumbnail((420 if len(ims) == 3 else 640, 175)); row.paste(im, (x, 24)); x += im.width + 8
    rows.append(row)
for i in range(0, len(rows), 7):
    sh = Image.new("RGB", (1300, 200 * len(rows[i:i + 7])))
    for j, r in enumerate(rows[i:i + 7]): sh.paste(r, (0, 200 * j))
    sh.save(f"{AQ}/quadros/folha-{i // 7 + 1}.jpg", quality=82)
print("ok", len(rows))
