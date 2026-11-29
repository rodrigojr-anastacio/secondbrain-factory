"""Gera src/demo.json (composição Demo: 1 plano de cada componente) e stills/quadros.txt (nome → quadro absoluto para os stills de teste).
Uso: python3 tools/gerar_demo.py <dir do projeto>"""
import json, sys
from pathlib import Path
R = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
planos, quadros, t = [], [], 0
def add(_id, dur, q, **props):
    global t
    planos.append({"id": _id, "tipo": props.pop("tipo", _id), 'from_': t, 'dur': dur, **props})
    for i, rel in enumerate(q):
        quadros.append((_id if len(q) == 1 or i == len(q) - 1 else f"{_id}-inicio", t + rel))
    t += dur
add('CartaoItem', 90, [4, 50], num=8, nome='LAWN DARTS', anos='1950s–1988', selo="DON'T THROW UP", img='dardo.png', fundo='quintal.jpg')
add('Polaroid', 90, [8, 60], fotos=[{'img': 'foto-quintal-1970s.jpg', 'legenda': 'BACKYARD FUN', 'rot': -5, 'cred': 'Illustration'}, {'img': 'foto-dardo.jpg', 'legenda': 'STEEL TIP!', 'rot': 4}], fundo='sala-retro.jpg')
add('TVRetro', 90, [4, 50], clip='filme_criancas-parquinho_1979.mp4', cred='Source: public film, 1979 (test)', fundo='sala-retro.jpg')
add('TVRetro-lab', 90, [50], tipo='TVRetro', clip='filme_teste-laboratorio-impacto_1974.mp4', cred='Source: public film, 1974 (test)', pb=True, cor='magenta', fundo='memphis')
add('KenBurns', 90, [3, 60], img='quintal.jpg', de=[0.5, 0.5, 1.0], para=[0.75, 0.6, 1.35], cred='Illustration', trans='whip',
    rotulos=[{'t': 10, 'txt': '1/2 POUND', 'x': 0.27, 'y': 0.3, 'cor': 'amarelo', 'rot': -5}, {'t': 22, 'txt': 'STEEL TIP', 'x': 0.7, 'y': 0.68, 'cor': 'vermelho', 'rot': 4}])
add('DocGrifo', 120, [20, 100], img='documento.jpg', grifo='banned', carimbo='BANNED · DEC 1988', cred='Source: placeholder document')
add('Numero', 90, [12, 60], de=0, ate=6700, prefixo='~', rotulo='ER VISITS', sub='1978–1988')
add('Mapa2D', 90, [16, 60], estado='CA', pino='RIVERSIDE · 1987', titulo='WHERE IT HAPPENED')
add('LinhaTempo', 120, [30, 100], marcos=[['1950s', 'SOLD'], ['1970', 'ADULTS ONLY'], ['1988', 'BANNED'], ['TODAY', 'STILL ON EBAY?']])
add('CheckX', 120, [20, 100], titulo='SAFE TO THROW?', itens=[['foto-dardo.jpg', False], ['FOAM TIP', True], ['ADULTS ONLY', True], ['KIDS READ IT', False]])
add('Blueprint-arco', 120, [30, 90], tipo='Blueprint', modo='arco', cotas=['~20 FT', 'FALLS TIP-FIRST'], notas=['STEEL TIP', '~1/2 LB'], fig='FIG. 1 · LAWN DART')
add('Blueprint-batida', 90, [12, 38], tipo='Blueprint', modo='estilhaco', fase='batida', cotas=['TOP', 'BOTTOM'])
add('Blueprint-estilhaco', 90, [30, 60], tipo='Blueprint', modo='estilhaco', fase='estilhaco', cotas=['CRACK', 'SHATTERS'])
add('Blueprint-teste', 120, [10, 75], tipo='Blueprint', modo='teste', cotas=['5 LB · 10 DROPS'])
add('NextUp', 60, [6, 40], texto='NEXT UP')
add('Datilo', 120, [30, 110], linhas=['APRIL 1987.', 'A 7-YEAR-OLD GIRL WAS PLAYING', 'IN HER OWN YARD.'], destaque=['IN HER OWN YARD.'], fundo='cidade-noite.jpg', cabecalho='RIVERSIDE, CA · 1987')
add('Cenario', 90, [10, 40], camadas=[{'img': 'camada-ceu.jpg', 'prof': 0}, {'img': 'camada-cerca.png', 'prof': 0.4}, {'img': 'camada-gramado.png', 'prof': 1}],
    objeto={'img': 'dardo.png', 'anim': 'cair-cravar', 'x': 0.5, 'y': 0.86, 'escala': 0.8}, rotulos=[{'t': 26, 'txt': 'HALF A POUND', 'x': 0.27, 'y': 0.3, 'cor': 'amarelo'}])
add('ObjetoAnimado', 90, [40], fundo='sala-retro.jpg', objeto='O02.png', anim='balancar', rotulos=[{'t': 10, 'txt': 'AT EYE LEVEL', 'x': 0.27, 'y': 0.3, 'cor': 'magenta'}])
add('ClipeIA', 90, [45], clip='teste-clipe-ia.mp4', rotulo_ia='AI RECREATION', fundo='memphis')
add('StillParallax', 90, [60], img='quintal.jpg', de=[0.4, 0.5, 1.05], para=[0.6, 0.55, 1.25], frente='camada-gramado.png', rotulo_ia='ILLUSTRATION')
add('TituloVideo', 90, [3, 50], texto='THE MOST DANGEROUS 80s TOYS EVER SOLD', fita=True)
add('Grade', 90, [60], total=4, marcados=3, icone='crianca', legenda='UNDER 15', rotulos=[{'t': 22, 'txt': '3 IN 4', 'x': 0.8, 'y': 0.22, 'cor': 'magenta'}])
add('Embalagem', 90, [50], img='foto-dardo.jpg', etiqueta='$9.99', rotulos=[{'t': 24, 'txt': 'FAMILY GAME!', 'x': 0.75, 'y': 0.25, 'cor': 'ciano'}])
add('Placeholder', 60, [30], tipo='KenBurns', img='C99-nao-existe.png', de=[0.5, 0.5, 1], para=[0.5, 0.5, 1.1])
demo = {'fps': 30, 'durationInFrames': t, 'planos': planos,
        'overlays': {'letreiro': {'texto': '80s TOYS · PULLED FROM SHELVES · ', 'de': 90, 'ate': t}, 'selo': [{'de': 180, 'ate': t, 'num': 8, 'nome': 'LAWN DARTS'}]}}
(R / 'src/demo.json').write_text(json.dumps(demo, ensure_ascii=False, indent=1))
(R / 'stills').mkdir(exist_ok=True)
(R / 'stills/quadros.txt').write_text('\n'.join(f'{n} {q}' for n, q in quadros) + '\n')
print(t, len(planos), len(quadros))
