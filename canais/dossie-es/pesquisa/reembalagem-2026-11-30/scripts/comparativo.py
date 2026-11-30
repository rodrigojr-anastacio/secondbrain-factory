"""Comparativo atual × novas (640x360) + prévia de feed (320x180 com título)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[1]; V = R.parents[1] / 'videos'
F = ImageFont.truetype(str(R.parents[1] / 'identidade/fontes/BebasNeue-Regular.ttf'), 40)
T = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf', 17)
def comp(items, saida):
    S = Image.new('RGB', (4 * 660 + 20, 720), (15, 15, 15)); d = ImageDraw.Draw(S)
    for i, (p, lab, tit) in enumerate(items):
        x = 20 + i * 660
        S.paste(Image.open(p).convert('RGB').resize((640, 360)), (x, 10))
        d.text((x, 375), lab, font=F, fill=(233, 223, 201))
        S.paste(Image.open(p).convert('RGB').resize((320, 180)), (x, 440))
        ln, lines = '', []
        for w in tit.split():
            if d.textlength(ln + ' ' + w, font=T) > 320: lines.append(ln); ln = w
            else: ln = (ln + ' ' + w).strip()
        lines.append(ln)
        for k, l in enumerate(lines[:3]): d.text((x, 630 + k * 22), l, font=T, fill=(240, 240, 240))
    S.save(saida, quality=85); print(saida)
comp([(V / '014-yakuza/entrega/thumbs-japao/thumb-A.jpg', 'ATUAL (no ar)', 'YAKUZA: TODA la historia de la mafia japonesa en 13 minutos'),
      (R / 'yakuza/Y1.jpg', 'Y1 · rosto-emocao', '¿Por qué Japón nunca prohibió a la Yakuza?'),
      (R / 'yakuza/Y2.jpg', 'Y2 · conflito-xvy', 'La mafia japonesa que trabajaba para el gobierno'),
      (R / 'yakuza/Y3.jpg', 'Y3 · cena-acao', 'La mafia japonesa tenía 184.000 miembros. Hoy le quedan 17.600')], R / 'yakuza/comparativo-yakuza.jpg')
comp([(V / '015-gru/entrega/thumb-A.jpg', 'ATUAL (no ar)', 'El Empresario Uruguayo que Espiaba para Moscú | Expedientes Secretos del GRU'),
      (R / 'gru/G1.jpg', 'G1 · documento-evidencia', 'Los latinoamericanos que en realidad eran espías rusos'),
      (R / 'gru/G2.jpg', 'G2 · rosto-emocao (famoso)', 'Los espías de Putin con pasaporte latinoamericano'),
      (R / 'gru/G3.jpg', 'G3 · cena-acao (mapa)', 'Los falsos latinoamericanos que engañaron a los nazis y a la OTAN')], R / 'gru/comparativo-gru.jpg')
