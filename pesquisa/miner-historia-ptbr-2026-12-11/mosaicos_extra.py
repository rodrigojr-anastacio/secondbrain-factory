import csv, subprocess, os
from PIL import Image, ImageDraw
P = os.path.dirname(os.path.abspath(__file__)); T = os.environ['TMPDIR'] + '/thmh'
V = list(csv.DictReader(open(P + '/vencedores.csv')))
CN = {x['canal'] for x in csv.DictReader(open(P + '/canais.csv'))}
win = [x for x in V if x['classe'] == 'vencedor' and x['destaque_pequeno_novo'] and x['x_mediana']]
win = sorted(win, key=lambda x: -float(x['x_mediana']))
seen = {}; sel = []
for x in win:  # até 3 por canal
    if seen.get(x['canal'], 0) >= 3: continue
    seen[x['canal']] = seen.get(x['canal'], 0) + 1; sel.append(x)
sel = sel[:24]
flop = [x for x in V if x['classe'] == 'floppado' and x['destaque_pequeno_novo']]
flop = sorted(flop, key=lambda x: float(x['x_mediana']))[:12]
ours = list(csv.DictReader(open(P + '/nossos-videos.csv')))
def get(i):
    f = f'{T}/{i}.jpg'
    if not os.path.exists(f):
        subprocess.run(['curl', '-s', '--socks5-hostname', '127.0.0.1:40000', '-o', f, f'https://i.ytimg.com/vi/{i}/mqdefault.jpg'])
    return f
def mosaic(items, idf, nome, cols=6):
    w, h = 320, 180; rows = (len(items) + cols - 1) // cols
    c = Image.new('RGB', (cols * w, rows * h), 'white'); d = ImageDraw.Draw(c)
    for k, x in enumerate(items):
        try: im = Image.open(get(idf(x))).convert('RGB').resize((w, h))
        except Exception as e: continue
        c.paste(im, ((k % cols) * w, (k // cols) * h)); d.rectangle([(k % cols) * w, (k // cols) * h, (k % cols) * w + 26, (k // cols) * h + 16], fill='black'); d.text(((k % cols) * w + 3, (k // cols) * h + 2), str(k + 1), fill='white')
    q = 80
    while True:
        c.save(f'{P}/thumbs/{nome}.jpg', quality=q)
        if os.path.getsize(f'{P}/thumbs/{nome}.jpg') < 1_000_000 or q <= 40: break
        q -= 10
mosaic(sel, lambda x: x['id'], 'mosaico-vencedores-pequenos')
mosaic(flop, lambda x: x['id'], 'mosaico-floppados-pequenos')
mosaic(ours, lambda x: x['youtube_id'], 'mosaico-nossas')
with open(P + '/thumbs-vencedores.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['mosaico', 'n', 'id', 'canal', 'titulo', 'views', 'x_mediana', 'dur_min', 'texto_thumb', 'palavras_thumb', 'tipo_imagem', 'rosto', 'cor_dominante', 'composicao'])
    for nome, it, idf in (('vencedores-pequenos', sel, 'id'), ('floppados-pequenos', flop, 'id')):
        for k, x in enumerate(it): w.writerow([nome, k + 1, x['id'], x['canal'], x['titulo'], x['views'], x['x_mediana'], x['dur_min'], '', '', '', '', '', ''])
    for k, x in enumerate(ours): w.writerow(['nossas', k + 1, x['youtube_id'], 'historia-ptbr', x['titulo'], x['views_total_analytics'], '', round(int(x['duracao_s'] or 0) / 60, 1), '', '', '', '', '', ''])
print(len(sel), len(flop), len(ours))
