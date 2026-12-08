#!/usr/bin/env python3
"""Pré-QA de mídia do Come Again? (08/12/2026, pedido do Rodrigo assistindo ao 001/002: borrão, mídia pequena, pouca mídia e repetição).
Lê src/timeline.json + public/ de um vídeo e REPROVA (código 1) se:
  R1 repetição: o mesmo asset aparece em 2+ planos (mesmo arquivo, mesmo conteúdo por md5 ou imagem quase igual por dHash ≤ 6/64).
     Clipe: o mesmo arquivo pode voltar só em TRECHO NÃO SOBREPOSTO (outro momento do filme = outro plano). Exceção: 1 plano com
     "callback": true (callback intencional, marcado no storyboard).
  R2 tamanho: < 80% dos planos com mídia em tela cheia (área ≥ 85%), ou mídia em < 75% do tempo.
  R3 densidade: < 12 assets distintos por minuto (piso; meta 18–23, ToyAutopsy mediu 23,3/min em 08/12/2026).
  R4 borrão: zoom de câmera > 1,3; StillParallax com moldura além da cota; Fundo com desfoque; still ampliado > 1,65× o nativo em tela cheia;
     clipe em tela cheia com largura nativa < 640 px.
Uso (python da fábrica, precisa de PIL/numpy):
  ~/workspace/fabrica-youtube/tools/.venv/bin/python canais/come-again/remotion/tools/checar_midia.py <pasta do vídeo> [--json saida.json]
Grava também <pasta>/preqa/checar_midia.json. Áreas = geometria dos componentes de src/pfs (1920×1080)."""
import json, sys, os, hashlib, subprocess, collections
W, H = 1920, 1080
A = W * H
CHEIO = {'KenBurns', 'VideoCheio'}
SO_GRAFICO = {'Datilo', 'Numero', 'Número', 'CheckX', 'LinhaTempo', 'EntaoAgora', 'Grade', 'Blueprint', 'TituloVideo'}


def area(p):
    t = p['tipo']
    if t == 'VideoCheio' and p.get('moldura'): return 1780 * 1001
    if t in CHEIO: return A
    if t == 'StillParallax': return A if p.get('cheio', True) is not False else 1504 * 846
    if t == 'TVRetro': return 880 * 660 * 0.95
    if t == 'Polaroid':
        n = len(p.get('fotos') or [1]); return n * ((760 - 68) * 640 if n > 1 else (980 - 80) * 760)
    if t in ('ObjetoAnimado', 'Cenario'):
        o = p.get('objeto') if isinstance(p.get('objeto'), dict) else {}
        esc = o.get('escala', p.get('escala', 1)); asp = o.get('aspecto', p.get('aspecto', 0.36))
        oh = 700 * esc; ow = min(W * 0.95, oh * asp)
        fundo_img = isinstance(p.get('fundo'), str) and p['fundo'].lower().endswith(('.png', '.jpg', '.jpeg', '.webp'))
        return A if fundo_img else min(ow * oh, A)          # cenário em tela cheia conta como mídia cheia
    if t == 'DocGrifo': return 960 * 960 * 0.75
    if t == 'CartaoItem': return 520 * 470 if p.get('img') else 0
    if t == 'NextUp': return 560 * 380 * 0.6 if p.get('img') else 0
    if t == 'CartaoVideo': return 1120 * 630
    if t in SO_GRAFICO:                                      # gráfico sobre foto/vídeo de fundo conta como mídia cheia
        fu = p.get('fundo')
        return A if isinstance(fu, str) and fu.lower().endswith(('.png', '.jpg', '.jpeg', '.webp', '.mp4')) else 0
    return 0


def assets(p):
    out = []
    for k in ('img', 'clip', 'objeto', 'frente'):
        v = p.get(k)
        if isinstance(v, str) and v: out.append(v)
        elif isinstance(v, dict) and v.get('img'): out.append(v['img'])
    for ft in p.get('fotos') or []:
        if isinstance(ft, dict) and ft.get('img'): out.append(ft['img'])
    fu = p.get('fundo')
    if isinstance(fu, str) and fu.lower().endswith(('.png', '.jpg', '.jpeg', '.webp', '.mp4')): out.append(fu)
    return [os.path.basename(x) for x in out]


def ehclipe(a): return a.lower().endswith(('.mp4', '.webm', '.mov'))


def arquivo(pub, a): return os.path.join(pub, 'clips' if ehclipe(a) else 'img', a)


def md5(f):
    h = hashlib.md5()
    with open(f, 'rb') as fh:
        for b in iter(lambda: fh.read(1 << 20), b''): h.update(b)
    return h.hexdigest()


def dim(f):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f],
                       capture_output=True, text=True).stdout.strip().split('\n')[0]
    try: w, h = map(int, o.split(',')[:2]); return w, h
    except Exception: return None


def dhash(f):
    try:
        from PIL import Image
        im = Image.open(f).convert('L').resize((9, 8))
        px = list(im.tobytes())
        return sum(1 << i for i in range(64) if px[(i // 8) * 9 + i % 8] < px[(i // 8) * 9 + i % 8 + 1])
    except Exception: return None


def main():
    pasta = sys.argv[1]
    tl = json.load(open(os.path.join(pasta, 'src', 'timeline.json')))
    pub = os.path.join(pasta, 'public')
    fps = tl.get('fps', 30); total = tl['durationInFrames']; minutos = total / fps / 60
    planos = sorted(tl['planos'], key=lambda p: p['from_'])
    erros, avisos = [], []
    # ---------- R1 repetição ----------
    cache = {}
    def ident(a):
        if a not in cache:
            f = arquivo(pub, a)
            cache[a] = (md5(f) if os.path.exists(f) else 'ausente:' + a, None if ehclipe(a) or not os.path.exists(f) else dhash(f))
        return cache[a]
    vistos = {}       # chave de conteúdo → lista de (plano, ini, fim)
    hashes = []       # (dhash, asset, plano)
    callbacks = 0; rep = []
    for p in planos:
        cb = bool(p.get('callback'))
        for a in assets(p):
            m, dh = ident(a)
            ini = p.get('inicio', 0) or 0; fim = ini + p['dur']
            ja = vistos.get(m, [])
            if ehclipe(a):
                choque = [x for x in ja if not (fim <= x[1] or ini >= x[2])]
            else:
                choque = ja
                if not choque and dh is not None:
                    choque = [(pl, 0, 0) for (h2, a2, pl) in hashes if a2 != a and bin(h2 ^ dh).count('1') <= 6]
            if choque:
                if cb and callbacks == 0: callbacks += 1
                else: rep.append({'plano': p['id'], 'asset': a, 'ja_em': [x[0] for x in choque][:5]})
            vistos.setdefault(m, []).append((p['id'], ini, fim))
            if dh is not None: hashes.append((dh, a, p['id']))
    if rep: erros.append(f'R1 repetição: {len(rep)} uso(s) de asset já visto (ex.: ' + '; '.join(f"{r['plano']} {r['asset']} ← {','.join(r['ja_em'])}" for r in rep[:6]) + ')')
    # ---------- R2 tamanho ----------
    com_midia = [p for p in planos if area(p) > 0]
    cheios = [p for p in com_midia if area(p) / A >= 0.85]
    q_midia = sum(p['dur'] for p in com_midia)
    pct_cheio = 100 * len(cheios) / max(1, len(com_midia)); pct_tempo_midia = 100 * q_midia / total
    if pct_cheio < 80: erros.append(f'R2 tamanho: só {pct_cheio:.0f}% dos planos com mídia estão em tela cheia (≥ 85% da área); mínimo 80%')
    if pct_tempo_midia < 75: erros.append(f'R2 tamanho: mídia (foto/vídeo/ilustração) em só {pct_tempo_midia:.0f}% do tempo; mínimo 75% (ponha Datilo/Numero/CheckX sobre foto de fundo)')
    molduras = collections.Counter(p['tipo'] for p in com_midia if area(p) / A < 0.85)
    # ---------- R3 densidade ----------
    distintos = len(vistos); dmin = distintos / minutos
    if dmin < 12: erros.append(f'R3 densidade: {dmin:.1f} assets distintos/min (piso 12; meta 18–23)')
    elif dmin < 18: avisos.append(f'R3 densidade: {dmin:.1f}/min passa o piso, abaixo da meta 18–23')
    # ---------- R4 borrão ----------
    zoom_alto, amp_alta, clipe_baixo = [], [], []
    for p in planos:
        t = p['tipo']
        if t in ('KenBurns', 'StillParallax'):
            z = max((p.get('de') or [0, 0, 1])[2], (p.get('para') or [0, 0, 1.12])[2])
            if z > 1.3: zoom_alto.append(f"{p['id']}({z})")
            a = assets(p)
            if a and not ehclipe(a[0]) and os.path.exists(arquivo(pub, a[0])):
                d = dim(arquivo(pub, a[0]))
                if d:
                    amp = max(W / d[0], H / d[1]) * min(z, 1.3)
                    if amp > 1.65: amp_alta.append(f"{p['id']} {a[0]} {d[0]}x{d[1]} → {amp:.2f}×")
        if t == 'VideoCheio':
            a = assets(p)
            if a and os.path.exists(arquivo(pub, a[0])):
                d = dim(arquivo(pub, a[0]))
                if d and d[0] < 640: clipe_baixo.append(f"{p['id']} {a[0]} {d[0]}x{d[1]}")
        if p.get('desfoque') or (isinstance(p.get('fundo_desfoque'), (int, float)) and p['fundo_desfoque'] > 0):
            erros.append(f"R4 borrão: {p['id']} usa desfoque")
    if zoom_alto: erros.append(f'R4 borrão: zoom de câmera > 1,3 em {len(zoom_alto)} plano(s): ' + ', '.join(zoom_alto[:8]))
    if amp_alta: erros.append(f'R4 borrão: still ampliado > 1,65× o nativo em {len(amp_alta)} plano(s): ' + '; '.join(amp_alta[:6]))
    if clipe_baixo: erros.append(f'R4 borrão: clipe < 640 px em tela cheia em {len(clipe_baixo)} plano(s): ' + '; '.join(clipe_baixo[:6]))
    res = {'video': os.path.basename(os.path.abspath(pasta)), 'duracao_min': round(minutos, 2), 'planos': len(planos),
           'pct_planos_midia_cheia': round(pct_cheio, 1), 'pct_tempo_com_midia': round(pct_tempo_midia, 1), 'molduras': dict(molduras),
           'assets_distintos': distintos, 'assets_distintos_min': round(dmin, 1), 'repeticoes': len(rep), 'callbacks': callbacks,
           'repetidos': rep[:40], 'erros': erros, 'avisos': avisos, 'aprovado': not erros}
    os.makedirs(os.path.join(pasta, 'preqa'), exist_ok=True)
    json.dump(res, open(os.path.join(pasta, 'preqa', 'checar_midia.json'), 'w'), ensure_ascii=False, indent=1)
    if '--json' in sys.argv: json.dump(res, open(sys.argv[sys.argv.index('--json') + 1], 'w'), ensure_ascii=False, indent=1)
    print(('APROVADO' if not erros else 'REPROVADO') + f" · {res['video']}: {pct_cheio:.0f}% planos de mídia em tela cheia · mídia {pct_tempo_midia:.0f}% do tempo · "
          f"{dmin:.1f} assets distintos/min · {len(rep)} repetição(ões)")
    for e in erros: print(' ✗ ' + e)
    for a in avisos: print(' ! ' + a)
    sys.exit(0 if not erros else 1)


main()
