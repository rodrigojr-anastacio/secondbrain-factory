"""Contact sheet dos stills: stills/GRADE.jpg (5 colunas, 384×216 por quadro, nome embaixo).
Uso: python tools/grade.py <dir do projeto> [saida]"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
saida = Path(sys.argv[2]) if len(sys.argv) > 2 else R / 'stills/GRADE.jpg'
arqs = sorted(p for p in (R / 'stills').glob('*.jpg') if p.name != saida.name and not p.name.startswith('GRADE'))
tw, th, lab, cols = 384, 216, 28, 5
rows = (len(arqs) + cols - 1) // cols
g = Image.new('RGB', (cols * tw, rows * (th + lab)), (21, 18, 28))
d = ImageDraw.Draw(g)
try: fn = ImageFont.truetype(str(R / 'public/fonts/IBMPlexMono-Bold.ttf'), 17)
except Exception: fn = ImageFont.load_default()
for i, a in enumerate(arqs):
    im = Image.open(a).convert('RGB').resize((tw, th))
    x, y = (i % cols) * tw, (i // cols) * (th + lab)
    g.paste(im, (x, y)); d.text((x + 6, y + th + 4), a.stem, font=fn, fill=(255, 210, 63))
g.save(saida, quality=82); print(saida, len(arqs))
