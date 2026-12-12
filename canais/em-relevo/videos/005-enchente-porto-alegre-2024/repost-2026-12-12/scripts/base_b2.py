"""Base da thumb B r2 (sem texto): Mercado Público ilhado, 05/05/2024, Gustavo Garbino/PMPA (Commons, Attribution)."""
import os
from PIL import Image, ImageEnhance, ImageFilter
H = os.path.expanduser('~')
V = f'{H}/workspace/fabrica-youtube/canais/em-relevo/videos/005-enchente-porto-alegre-2024'
im = Image.open(f'{V}/dl/fotos/video/mercado-publico-ilhado-aereo-2024-05-05.jpg').convert('RGB')
b = im.crop((0, 200, 1920, 1280))
b = ImageEnhance.Color(b).enhance(1.2)
b = ImageEnhance.Contrast(b).enhance(1.1)
b = b.filter(ImageFilter.UnsharpMask(radius=2, percent=50, threshold=2))
for d in (f'{V}/remotion/public/repost', f'{H}/cache/tmp/repost-relevo/005/rm/public/repost'):
    b.save(f'{d}/b2-mercado.jpg', quality=93)
print(b.size)
