#!/usr/bin/env python3
"""Mede uma timeline.json do Come Again? (Remotion PFS): área de tela da mídia por tipo de plano, ampliação
efetiva sobre a resolução nativa, densidade de assets distintos/min e repetição. Uso:
  medir_timeline.py <pasta-do-video> [--json saida.json]
Áreas = geometria dos componentes em src/pfs (1920x1080), medidas no código em 08/12/2026."""
import json, sys, os, collections, subprocess
W, H = 1920, 1080
A = W * H
# área (px²) da janela onde a mídia (foto/clipe/ilustração) aparece, por tipo
def area(p):
    t = p['tipo']
    if t == 'KenBurns': return A
    if t == 'StillParallax': return A if p.get('cheio') else 1504 * 846
    if t == 'TVRetro': return 880 * 660 * 0.95          # tela da TV (cantos arredondados), escala final 1.0
    if t == 'Polaroid':
        n = len(p.get('fotos') or [1]); return n * ((760 - 68) * 640 if n > 1 else (980 - 80) * 760)
    if t in ('ObjetoAnimado', 'Cenario'):
        esc = (p.get('objeto') or {}).get('escala', p.get('escala', 1)) if isinstance(p.get('objeto'), dict) else p.get('escala', 1)
        oh = 700 * esc; asp = p.get('aspecto') or (p.get('objeto') or {}).get('aspecto', 0.36) if isinstance(p.get('objeto'), dict) else p.get('aspecto') or 0.36
        ow = oh * asp
        if ow > W * 0.95: ow = W * 0.95
        return min(ow * oh, A)                          # recorte PNG sobre fundo desenhado
    if t == 'DocGrifo': return min(A, 960 * 960 * 0.75 * 1.0)  # página (asp ~0,75) antes do zoom no grifo
    if t == 'CartaoItem': return 520 * 470 if p.get('img') else 0
    if t == 'NextUp': return 560 * 380 * 0.6 if p.get('img') else 0
    if t == 'CartaoVideo': return 1120 * 630
    return 0                                             # Datilo, Numero, CheckX, LinhaTempo, Grade, Blueprint, Titulo: grafismo, sem mídia
def assets(p):
    out = []
    for k in ('img', 'clip', 'objeto'):
        v = p.get(k)
        if isinstance(v, str) and v: out.append(v)
        elif isinstance(v, dict) and v.get('img'): out.append(v['img'])
    for ft in p.get('fotos') or []:
        if ft.get('img'): out.append(ft['img'])
    return out
def dim(pub, arq):
    sub = 'clips' if arq.lower().endswith(('.mp4', '.webm', '.mov')) else 'img'
    f = os.path.join(pub, sub, arq)
    if not os.path.exists(f): return None
    try:
        o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().split('\n')[0]
        w, h = map(int, o.split(',')[:2]); return w, h
    except Exception: return None
def janela(p):
    t = p['tipo']
    if t == 'KenBurns': return (W, H, max((p.get('de') or [0, 0, 1])[2], (p.get('para') or [0, 0, 1.15])[2]))
    if t == 'StillParallax':
        z = max((p.get('de') or [0, 0, 1.05])[2], (p.get('para') or [0, 0, 1.2])[2]); bw, bh = (W, H) if p.get('cheio') else (1504, 846)
        return (bw, bh, z * 1.18)                       # a cópia desfocada da faixa de baixo vai a z*1.18
    if t == 'TVRetro': return (880, 660, 1.03 + p['dur'] / 1500)
    return None
def main():
    pasta = sys.argv[1]; tl = json.load(open(os.path.join(pasta, 'src', 'timeline.json'))); pub = os.path.join(pasta, 'public')
    fps = tl.get('fps', 30); planos = tl['planos']; total = tl['durationInFrames']
    por_tipo = collections.defaultdict(lambda: [0, 0.0, 0])   # quadros, área·quadros, nº planos
    uso = collections.defaultdict(list)
    amp = []
    for p in planos:
        d = p['dur']; a = area(p) / A
        pt = por_tipo[p['tipo']]; pt[0] += d; pt[1] += a * d; pt[2] += 1
        for x in assets(p): uso[x].append((p['id'], p['from_'], d))
        jn = janela(p)
        if jn and assets(p):
            dm = dim(pub, assets(p)[0])
            if dm:
                bw, bh, z = jn; iw, ih = dm
                cover = max(bw / iw, bh / ih)               # object-fit: cover
                amp.append({'id': p['id'], 'tipo': p['tipo'], 'arq': assets(p)[0], 'nativo': f'{iw}x{ih}', 'cover': round(cover, 2), 'zoom': round(z, 2), 'ampliacao': round(cover * z, 2), 'dur': d})
    com_midia = sum(d for t, (d, ad, n) in por_tipo.items() if ad > 0)
    area_media = sum(ad for (d, ad, n) in por_tipo.values()) / total
    area_midia = sum(ad for (d, ad, n) in por_tipo.values()) / max(1, com_midia)
    # repetição: quadros em que o asset do plano já tinha aparecido antes
    vistos = set(); rep_q = 0; rep_planos = []
    for p in sorted(planos, key=lambda x: x['from_']):
        a = assets(p)
        if a and any(x in vistos for x in a): rep_q += p['dur']; rep_planos.append(p['id'])
        vistos.update(a)
    minutos = total / fps / 60
    distintos = len(uso)
    res = {
        'video': os.path.basename(pasta.rstrip('/')), 'duracao_min': round(minutos, 2), 'planos': len(planos), 'trocas_min': round(len(planos) / minutos, 1),
        'pct_tempo_com_midia': round(100 * com_midia / total, 1), 'area_media_tela_todo_video_pct': round(100 * area_media, 1),
        'area_media_quando_ha_midia_pct': round(100 * area_midia, 1),
        'por_tipo': {t: {'planos': n, 'pct_tempo': round(100 * d / total, 1), 'area_pct': round(100 * ad / d, 1) if d else 0} for t, (d, ad, n) in sorted(por_tipo.items(), key=lambda x: -x[1][0])},
        'assets_distintos': distintos, 'assets_distintos_min': round(distintos / minutos, 1),
        'assets_repetidos': sum(1 for v in uso.values() if len(v) > 1), 'max_repeticoes': max((len(v) for v in uso.values()), default=0),
        'pct_tempo_asset_repetido': round(100 * rep_q / total, 1), 'planos_repetidos': len(rep_planos),
        'top_repetidos': sorted(((k, len(v)) for k, v in uso.items() if len(v) > 1), key=lambda x: -x[1])[:15],
        'ampliacao': {'planos_medidos': len(amp), 'acima_1_3': sum(1 for x in amp if x['ampliacao'] > 1.3), 'acima_1_6': sum(1 for x in amp if x['ampliacao'] > 1.6),
                      'pior': sorted(amp, key=lambda x: -x['ampliacao'])[:10]},
    }
    print(json.dumps(res, ensure_ascii=False, indent=1))
    if '--json' in sys.argv: json.dump(res, open(sys.argv[sys.argv.index('--json') + 1], 'w'), ensure_ascii=False, indent=1)
main()
