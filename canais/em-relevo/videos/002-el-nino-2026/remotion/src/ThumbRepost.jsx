// Repost 12/12/2026 do 002 (Super El Niño), RODADA 3: 3 thumbs A/B/C para o "Testar e comparar".
// (r1 e r2 guardadas em repost-2026-12-12/historico/r1|r2/ThumbRepost-r*.jsx). Na r3 só B e C mudaram:
// B documento-evidencia: pluviômetro em vetor com o dado real do INMET (581,6 mm em Dionísio Cerqueira, SC, out/2026),
//   fundo claro, régua em cm, marcador vermelho + "MEIO METRO DE ÁGUA".
// C conflito-xvy: enchente em Rio do Sul (SC), out/2023 × açude seco em Santa Quitéria (CE), fev/2016 (ambas CC BY-SA 4.0),
//   frente a frente com corte em raio, rótulos honestos LUGAR · ANO + "DE NOVO".
// (abaixo, a descrição da r2 de A; B/C da r2 estão no histórico)
// A cena-acao: queimada noturna real em Apuí (AM), 10/08/2020 (Bruno Kelly/Amazônia Real, CC BY 2.0), rótulo honesto
//   "APUÍ (AM) · AGO 2020" + "NÃO ACABOU".
// B mapa-lugar: o Sul do Brasil engolido pelo sistema de tempestades de 04/11/2026 (NASA MODIS Terra via GIBS, domínio
//   público) + UFs do IBGE, SC em vermelho + "ENGOLIU O SUL".
// C documento-evidencia: Manaus sob o véu de fumaça em 09/10/2026 visto pelo MODIS Terra (NASA GIBS, domínio público),
//   mira vermelha em Manaus, carimbo de data + "VISTA DO ESPAÇO".
// Texto composto no código; bases em public/repost/ (scripts em ~/cache/tmp/repost-relevo/002/scripts/bases_r2.py). Sem IA.
import React, { useEffect, useState } from 'react';
import { AbsoluteFill, Img, staticFile, delayRender, continueRender } from 'remotion';

const AMARELO = '#FFD23F', CONTORNO = '#0E1426', BRANCO = '#FBF8F1', VERMELHO = '#E8282D';

const useFontes = () => {
  const [h] = useState(() => delayRender('fontes'));
  useEffect(() => {
    const fs = [new FontFace('Anton', `url(${staticFile('repost/fontes/Anton-Regular.ttf')})`),
      new FontFace('PlexMono', `url(${staticFile('repost/fontes/IBMPlexMono-Bold.ttf')})`, { weight: '700' })];
    Promise.all(fs.map((f) => f.load())).then((ok) => { ok.forEach((f) => document.fonts.add(f)); continueRender(h); });
  }, [h]);
};

const Txt = ({ children, left, top, size, cor = AMARELO, traco = 16, rot = 0, lh = 0.92, align = 'left', width }) => (
  <div style={{ position: 'absolute', left, top, width, textAlign: align, fontFamily: 'Anton', fontSize: size, lineHeight: lh, color: cor,
    WebkitTextStroke: `${traco}px ${CONTORNO}`, paintOrder: 'stroke fill', transform: `rotate(${rot}deg)`,
    textShadow: '0 10px 0 rgba(14,20,38,0.55), 0 22px 48px rgba(0,0,0,0.6)', letterSpacing: '0.01em', whiteSpace: 'nowrap' }}>{children}</div>
);

const Chip = ({ children, left, top, right, bg = CONTORNO, cor = BRANCO, size = 40, rot = 0 }) => (
  <div style={{ position: 'absolute', left, top, right, background: bg, color: cor, fontFamily: 'PlexMono', fontWeight: 700, fontSize: size,
    letterSpacing: '0.06em', padding: '8px 22px', transform: `rotate(${rot}deg)`, boxShadow: '0 12px 30px rgba(0,0,0,0.45)' }}>{children}</div>
);

// mira (alvo) vermelha: círculo + 4 traços, sem elipse grande
const Mira = ({ cx, cy, r = 70 }) => {
  const L = r * 1.9, s = 2 * L;
  return (
    <svg style={{ position: 'absolute', left: cx - L, top: cy - L, filter: 'drop-shadow(0 6px 14px rgba(0,0,0,0.55))' }} width={s} height={s}>
      <g stroke={CONTORNO} strokeWidth="22" fill="none" strokeLinecap="round">
        <circle cx={L} cy={L} r={r} />
        <line x1={L} y1={4} x2={L} y2={L - r * 0.55} /><line x1={L} y1={s - 4} x2={L} y2={L + r * 0.55} />
        <line x1={4} y1={L} x2={L - r * 0.55} y2={L} /><line x1={s - 4} y1={L} x2={L + r * 0.55} y2={L} />
      </g>
      <g stroke={VERMELHO} strokeWidth="11" fill="none" strokeLinecap="round">
        <circle cx={L} cy={L} r={r} />
        <line x1={L} y1={4} x2={L} y2={L - r * 0.55} /><line x1={L} y1={s - 4} x2={L} y2={L + r * 0.55} />
        <line x1={4} y1={L} x2={L - r * 0.55} y2={L} /><line x1={s - 4} y1={L} x2={L + r * 0.55} y2={L} />
      </g>
      <circle cx={L} cy={L} r={9} fill={VERMELHO} stroke={BRANCO} strokeWidth="4" />
    </svg>
  );
};


const AZUL = '#1F6FE0', PAPEL = '#F4F0E6';

// B: pluviômetro (0–70 cm), água até 58,16 cm (581,6 mm)
const Pluviometro = () => {
  const x0 = 1250, x1 = 1600, yb = 1000, yt = 70, cm = (yb - yt) / 70, nivel = yb - 58.16 * cm, rx = (x1 - x0) / 2, ry = 34;
  const cx = (x0 + x1) / 2;
  const ticks = [];
  for (let c = 0; c <= 70; c += 5) {
    const y = yb - c * cm, big = c % 10 === 0;
    ticks.push(<line key={'t' + c} x1={x0 - (big ? 70 : 40)} y1={y} x2={x0 - 8} y2={y} stroke={CONTORNO} strokeWidth={big ? 7 : 4} />);
    if (big && c > 0 && c !== 60) ticks.push(<text key={'l' + c} x={x0 - 86} y={y + 16} textAnchor="end" fontFamily="PlexMono" fontWeight="700" fontSize="44" fill={CONTORNO}>{c}</text>);
  }
  return (
    <svg style={{ position: 'absolute', left: 0, top: 0 }} width={1920} height={1080}>
      <defs>
        <linearGradient id="agua" x1="0" x2="1" y1="0" y2="0">
          <stop offset="0" stopColor="#1452B8" /><stop offset="0.45" stopColor="#2F86F0" /><stop offset="1" stopColor="#1452B8" />
        </linearGradient>
        <linearGradient id="vidro" x1="0" x2="1" y1="0" y2="0">
          <stop offset="0" stopColor="#FFFFFF" stopOpacity="0.55" /><stop offset="0.2" stopColor="#FFFFFF" stopOpacity="0.1" />
          <stop offset="0.8" stopColor="#FFFFFF" stopOpacity="0.05" /><stop offset="1" stopColor="#FFFFFF" stopOpacity="0.4" />
        </linearGradient>
      </defs>
      {ticks}
      <text x={x0 - 86} y={yb - 70 * cm + 50} textAnchor="end" fontFamily="PlexMono" fontWeight="700" fontSize="34" fill={CONTORNO}>cm</text>
      {/* corpo do copo */}
      <rect x={x0} y={yt} width={x1 - x0} height={yb - yt} fill="#DCE6EE" />
      <rect x={x0} y={nivel} width={x1 - x0} height={yb - nivel} fill="url(#agua)" />
      <ellipse cx={cx} cy={yb} rx={rx} ry={ry} fill="#1452B8" />
      <ellipse cx={cx} cy={nivel} rx={rx} ry={ry} fill="#7DB8FF" stroke="#1452B8" strokeWidth="4" />
      <rect x={x0} y={yt} width={x1 - x0} height={yb - yt} fill="url(#vidro)" />
      <path d={`M ${x0} ${yt} L ${x0} ${yb} A ${rx} ${ry} 0 0 0 ${x1} ${yb} L ${x1} ${yt}`} fill="none" stroke={CONTORNO} strokeWidth="12" />
      <ellipse cx={cx} cy={yt} rx={rx} ry={ry} fill="none" stroke={CONTORNO} strokeWidth="12" />
      {/* marcador vermelho no nível */}
      <line x1={x0 - 150} y1={nivel} x2={x1 + 30} y2={nivel} stroke={BRANCO} strokeWidth="22" />
      <line x1={x0 - 150} y1={nivel} x2={x1 + 30} y2={nivel} stroke={VERMELHO} strokeWidth="12" />
    </svg>
  );
};

export const ThumbRepost = ({ v }) => {
  useFontes();
  if (v === 'C') return (
    <AbsoluteFill style={{ background: CONTORNO }}>
      <Img src={staticFile('repost/c-agua.jpg')} style={{ position: 'absolute', left: 0, top: 0, width: 1100, height: 1080,
        clipPath: 'polygon(0 0, 1040px 0, 940px 470px, 1010px 560px, 900px 1080px, 0 1080px)' }} />
      <Img src={staticFile('repost/c-seca.jpg')} style={{ position: 'absolute', left: 820, top: 0, width: 1100, height: 1080,
        clipPath: 'polygon(240px 0, 1100px 0, 1100px 1080px, 100px 1080px, 210px 560px, 140px 470px)' }} />
      <svg style={{ position: 'absolute', left: 0, top: 0 }} width={1920} height={1080}>
        <polyline points="1050,0 950,470 1020,560 910,1080" fill="none" stroke={CONTORNO} strokeWidth="44" strokeLinejoin="miter" />
        <polyline points="1050,0 950,470 1020,560 910,1080" fill="none" stroke={VERMELHO} strokeWidth="22" strokeLinejoin="miter" />
      </svg>
      <AbsoluteFill style={{ background: 'linear-gradient(180deg, rgba(14,20,38,0.55) 0%, rgba(14,20,38,0) 38%)' }} />
      <Chip left={36} top={990} size={36}>RIO DO SUL (SC) · OUT 2023</Chip>
      <Chip right={36} top={990} size={36}>SANTA QUITÉRIA (CE) · FEV 2016</Chip>
      <Txt left={0} top={30} width={1920} align="center" size={300} cor={BRANCO}>DE <span style={{ color: AMARELO }}>NOVO</span></Txt>
    </AbsoluteFill>
  );
  if (v === 'B') return (
    <AbsoluteFill style={{ background: PAPEL }}>
      <AbsoluteFill style={{ backgroundImage: 'linear-gradient(rgba(14,20,38,0.06) 2px, transparent 2px), linear-gradient(90deg, rgba(14,20,38,0.06) 2px, transparent 2px)', backgroundSize: '60px 60px' }} />
      <Pluviometro />
      <Chip left={1625} top={192} size={44} bg={VERMELHO}>581,6 mm</Chip>
      <div style={{ position: 'absolute', left: 70, top: 118, fontFamily: 'Anton', fontSize: 268, lineHeight: 1.13, color: CONTORNO, letterSpacing: '0.01em' }}>
        MEIO<br />METRO<br /><span style={{ color: AZUL }}>DE ÁGUA</span>
      </div>
      <Chip left={40} top={40} size={34}>DIONÍSIO CERQUEIRA (SC) · OUT 2026 · INMET</Chip>
    </AbsoluteFill>
  );
  return (
    <AbsoluteFill>
      <Img src={staticFile('repost/a-fogo.jpg')} style={{ width: 1920, height: 1080 }} />
      <Chip left={40} top={40} size={46}>APUÍ (AM) · AGO 2020</Chip>
      <Txt left={980} top={560} size={250} cor={BRANCO} width={900} align="right">NÃO</Txt>
      <Txt left={780} top={790} size={250} cor={AMARELO} width={1100} align="right">ACABOU</Txt>
    </AbsoluteFill>
  );
};
