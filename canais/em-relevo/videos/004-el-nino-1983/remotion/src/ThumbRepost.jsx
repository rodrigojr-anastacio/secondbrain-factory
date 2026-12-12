// Thumbs do repost (12/12/2026) · 004 El Niño 1983. Bases em public/repost/ (geradas em código, sem IA):
// A conflito-xvy: Brasil partido (IBGE), Sul ciano × sertão rachado · B cena-acao: mãos com torrão seco (LeoNunes, CC BY-SA 3.0)
// C antes-depois (r1, histórico): Landsat 4 MSS 3 jul × 4 ago 1983. r2: B2 = sertão 2013 (Marina P P Lima, CC BY-SA 4.0, mostrada no vídeo em 4:17);
// r3: B3 = mesma foto, texto "NEM METADE / DA CHUVA" (Mombaça, 0:28–0:32) no alto à direita, etiqueta embaixo à direita.
// C3 documento-evidencia = hidrograma da cota diária real do Iguaçu em União da Vitória, out/1982–set/1983 (ANA 65310000; hidro-repost.js), normal 2,5 m (Defesa Civil) × 10,42 m em 18/07/1983.
import React, { useState, useLayoutEffect } from 'react';
import { AbsoluteFill, Img, staticFile, delayRender, continueRender } from 'remotion';
import { HIDRO } from './hidro-repost';
const C = { amarelo: '#FFD23F', contorno: '#0E1426', ciano: '#3FD8FF', branco: '#FBF8F1', vermelho: '#E8282B', laranja: '#DE7628' };
const sombra = '0 12px 0 rgba(14,20,38,0.55), 0 24px 60px rgba(0,0,0,0.55)';
const stroke = (px) => ({ WebkitTextStroke: `${px}px ${C.contorno}`, paintOrder: 'stroke fill' });
const useFontes = () => {
  const [h] = useState(() => delayRender('fontes'));
  useLayoutEffect(() => {
    const fs = [new FontFace('Anton', `url(${staticFile('repost/fonts/Anton-Regular.ttf')})`), new FontFace('PlexMono', `url(${staticFile('repost/fonts/IBMPlexMono-Bold.ttf')})`, { weight: '700' })];
    Promise.all(fs.map((f) => { document.fonts.add(f); return f.load(); })).then(() => continueRender(h));
  }, [h]);
};
const Etiqueta = ({ style, children, fundo = C.contorno, cor = C.branco }) => (
  <div style={{ position: 'absolute', background: fundo, color: cor, fontFamily: 'PlexMono', fontWeight: 700, fontSize: 58, letterSpacing: 3, padding: '6px 26px', boxShadow: '0 12px 30px rgba(0,0,0,0.5)', ...style }}>{children}</div>
);

const MES = { '01': 'JAN', '02': 'FEV', '03': 'MAR', '04': 'ABR', '05': 'MAI', '06': 'JUN', '07': 'JUL', '08': 'AGO', '09': 'SET', '10': 'OUT', '11': 'NOV', '12': 'DEZ' };
const Hidrograma = () => {
  const Y = (m) => 1000 - m * 80; const [px, py] = HIDRO.pico;
  return (
    <svg style={{ position: 'absolute', left: 0, top: 0 }} width="1920" height="1080">
      <defs>
        <linearGradient id="ah" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={C.ciano} stopOpacity="0.95" /><stop offset="1" stopColor="#0B4F7A" stopOpacity="0.55" /></linearGradient>
      </defs>
      {[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].map((m) => <line key={m} x1="90" x2="1830" y1={Y(m)} y2={Y(m)} stroke="rgba(251,248,241,0.10)" strokeWidth="2" />)}
      {HIDRO.meses.map(([x]) => <line key={x} x1={x} x2={x} y1="120" y2="1000" stroke="rgba(251,248,241,0.10)" strokeWidth="2" />)}
      <path d={HIDRO.area} fill="url(#ah)" />
      <path d={HIDRO.linha} fill="none" stroke={C.ciano} strokeWidth="8" strokeLinejoin="round" />
      <line x1="90" x2="1830" y1={Y(2.5)} y2={Y(2.5)} stroke={C.branco} strokeWidth="8" strokeDasharray="28 16" />
      <circle cx={px} cy={py} r="62" fill="none" stroke={C.vermelho} strokeWidth="14" />
      {HIDRO.meses.map(([x, k]) => <text key={k} x={x + 8} y="1050" fontFamily="PlexMono" fontWeight="700" fontSize="30" fill="rgba(251,248,241,0.75)">{MES[k.slice(5)]}{k.slice(5) === '01' || k.slice(5) === '10' ? ' ' + k.slice(2, 4) : ''}</text>)}
    </svg>
  );
};
export const ThumbRepost = ({ v }) => {
  useFontes();
  return (
    <AbsoluteFill style={{ background: '#101830' }}>
      {v === 'A' && <>
        <Img src={staticFile('repost/base-a.png')} style={{ width: 1920, height: 1080 }} />
        <div style={{ position: 'absolute', left: 1290, top: 150, fontFamily: 'Anton', fontSize: 250, lineHeight: 1, color: C.laranja, textShadow: sombra, ...stroke(16) }}>SECOU</div>
        <div style={{ position: 'absolute', left: 940, top: 760, fontFamily: 'Anton', fontSize: 250, lineHeight: 1, color: C.ciano, textShadow: sombra, ...stroke(16) }}>ALAGOU</div>
      </>}
      {v === 'B' && <>
        <Img src={staticFile('repost/base-b.png')} style={{ width: 1920, height: 1080, objectFit: 'cover' }} />
        <AbsoluteFill style={{ background: 'linear-gradient(270deg, rgba(14,20,38,0.55) 0%, rgba(14,20,38,0.25) 45%, rgba(14,20,38,0) 65%)' }} />
        <div style={{ position: 'absolute', right: 70, top: 150, textAlign: 'right', fontFamily: 'Anton', fontSize: 270, lineHeight: 0.98, color: C.amarelo, textShadow: sombra, ...stroke(16) }}>5º ANO<br />SEGUIDO</div>
        <svg style={{ position: 'absolute', left: 0, top: 0 }} width="1920" height="1080">
          <ellipse cx="745" cy="575" rx="225" ry="125" fill="none" stroke={C.vermelho} strokeWidth="18" transform="rotate(-6 745 575)" />
        </svg>
      </>}
      {v === 'C' && <>
        <Img src={staticFile('repost/base-c.jpg')} style={{ width: 1920, height: 1080 }} />
        <div style={{ position: 'absolute', left: 954, top: 0, width: 12, height: 1080, background: C.branco, boxShadow: '0 0 24px rgba(0,0,0,0.6)' }} />
        <Etiqueta style={{ left: 40, top: 40 }}>3 JUL 1983</Etiqueta>
        <Etiqueta style={{ right: 40, top: 40 }} fundo={C.vermelho}>4 AGO 1983</Etiqueta>
        <svg style={{ position: 'absolute', left: 0, top: 0 }} width="1920" height="1080">
          <ellipse cx="1330" cy="430" rx="215" ry="330" fill="none" stroke={C.vermelho} strokeWidth="18" transform="rotate(-8 1330 430)" />
        </svg>
        <div style={{ position: 'absolute', left: 0, width: 1920, top: 770, textAlign: 'center', fontFamily: 'Anton', fontSize: 270, lineHeight: 1, color: C.amarelo, textShadow: sombra, ...stroke(16) }}>VIROU LAGO</div>
      </>}
      {v === 'B2' && <>
        <Img src={staticFile('repost/base-b2.jpg')} style={{ width: 1920, height: 1080 }} />
        <AbsoluteFill style={{ background: 'linear-gradient(180deg, rgba(14,20,38,0.35) 0%, rgba(14,20,38,0) 45%)' }} />
        <div style={{ position: 'absolute', left: 60, top: 10, fontFamily: 'Anton', fontSize: 255, lineHeight: 1.0, color: C.amarelo, textShadow: sombra, ...stroke(16) }}>SEM ÁGUA<br /><span style={{ color: C.branco }}>NENHUMA</span></div>
        <div style={{ position: 'absolute', left: 70, top: 540, width: 700, height: 22, background: C.vermelho, boxShadow: '0 8px 20px rgba(0,0,0,0.5)' }} />
        <Etiqueta style={{ left: 40, bottom: 40, fontSize: 44 }}>SERTÃO (NE) · ESTIAGEM · 2013</Etiqueta>
      </>}
      {v === 'B3' && <>
        <Img src={staticFile('repost/base-b2.jpg')} style={{ width: 1920, height: 1080 }} />
        <AbsoluteFill style={{ background: 'linear-gradient(200deg, rgba(14,20,38,0.45) 0%, rgba(14,20,38,0.15) 35%, rgba(14,20,38,0) 55%)' }} />
        <div style={{ position: 'absolute', right: 60, top: 20, textAlign: 'right', fontFamily: 'Anton', lineHeight: 1.0, color: C.branco, textShadow: sombra, ...stroke(16) }}>
          <div style={{ fontSize: 235 }}>NEM <span style={{ color: C.amarelo }}>METADE</span></div>
          <div style={{ fontSize: 235 }}>DA CHUVA</div>
        </div>
        <Etiqueta style={{ right: 40, bottom: 40, fontSize: 44 }}>SERTÃO (NE) · ESTIAGEM · 2013</Etiqueta>
      </>}
      {v === 'C3' && <>
        <AbsoluteFill style={{ background: 'linear-gradient(180deg, #16233F 0%, #0E1426 100%)' }} />
        <Hidrograma />
        <div style={{ position: 'absolute', left: 80, top: 40, fontFamily: 'Anton', lineHeight: 0.95, color: C.amarelo, textShadow: sombra, ...stroke(16) }}>
          <div style={{ fontSize: 290 }}>4 VEZES</div>
          <div style={{ fontSize: 185, color: C.branco }}>O NORMAL</div>
        </div>
        <Etiqueta style={{ left: 1565, top: 120, fontSize: 44, textAlign: 'center', lineHeight: 1.15 }} fundo={C.vermelho}>18 JUL 83<br />10,42 m</Etiqueta>
        <Etiqueta style={{ left: 110, top: 860, fontSize: 42 }}>NORMAL · 2,5 m</Etiqueta>
        <Etiqueta style={{ right: 100, top: 900, fontSize: 30, padding: '4px 18px' }}>RIO IGUAÇU · UNIÃO DA VITÓRIA (PR) · COTA DIÁRIA · ANA</Etiqueta>
      </>}
    </AbsoluteFill>
  );
};
