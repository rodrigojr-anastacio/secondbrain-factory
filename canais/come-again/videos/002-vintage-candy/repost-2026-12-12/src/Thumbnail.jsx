// Thumbnail do repost 12/12/2026 (Come Again?, linha apelativa). Texto e marcadores compostos no código, nunca pelo gerador.
// Props: { bg: 'A1.jpg', bgPos, overlays: [...] }. Tipos: text, stamp, circle, arrow, label, xmark, dim.
import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { loadFont as anton } from '@remotion/google-fonts/Anton';
import { loadFont as bowlby } from '@remotion/google-fonts/BowlbyOne';
const { fontFamily: ANTON } = anton();
const { fontFamily: BOWLBY } = bowlby();
const FONT = { anton: ANTON, bowlby: BOWLBY };
const VERM = '#E63946', CARV = '#15121C', AMAR = '#FFD23F';

const stroke = (w, c = CARV) => {
  const s = []; for (let a = 0; a < 360; a += 20) { const r = (a * Math.PI) / 180; s.push(`${(Math.cos(r) * w).toFixed(1)}px ${(Math.sin(r) * w).toFixed(1)}px 0 ${c}`); }
  return s.join(',');
};

const Text = ({ o }) => (
  <div style={{ position: 'absolute', left: o.x, top: o.y, width: o.w, textAlign: o.align || 'left', transform: `rotate(${o.rot || 0}deg)`, transformOrigin: 'left top' }}>
    <span style={{ fontFamily: FONT[o.font || 'anton'], fontSize: o.size, lineHeight: o.lh || 0.95, color: o.color || '#fff', letterSpacing: o.ls || 0,
      textTransform: o.upper === false ? 'none' : 'uppercase', whiteSpace: 'pre-line', display: 'inline-block',
      background: o.box || 'transparent', padding: o.box ? '6px 22px 2px' : 0,
      textShadow: o.box ? 'none' : `${stroke(o.sw ?? 9)}, ${o.shadow ?? '10px 12px 0 rgba(0,0,0,0.55)'}` }}>{o.t}</span>
  </div>
);

const Stamp = ({ o }) => (
  <div style={{ position: 'absolute', left: o.x, top: o.y, transform: `rotate(${o.rot ?? -12}deg)`, border: `${o.bw || 10}px solid ${o.color || VERM}`, borderRadius: 14,
    padding: '4px 22px 0', color: o.color || VERM, fontFamily: ANTON, fontSize: o.size || 90, letterSpacing: 4, lineHeight: 1.05,
    background: o.fill || 'rgba(255,255,255,0.88)', boxShadow: '8px 10px 0 rgba(0,0,0,0.45)' }}>{o.t}</div>
);

const Circle = ({ o }) => (
  <div style={{ position: 'absolute', left: o.x - o.rx, top: o.y - (o.ry || o.rx), width: o.rx * 2, height: (o.ry || o.rx) * 2, borderRadius: '50%',
    border: `${o.bw || 14}px solid ${o.color || VERM}`, boxShadow: '0 0 0 5px rgba(255,255,255,0.9), 6px 8px 0 5px rgba(0,0,0,0.35)', transform: `rotate(${o.rot || 0}deg)` }} />
);

const Arrow = ({ o }) => {
  const dx = o.x2 - o.x1, dy = o.y2 - o.y1, L = Math.hypot(dx, dy), ang = (Math.atan2(dy, dx) * 180) / Math.PI, t = o.th || 26, head = o.head || 70;
  return (
    <svg style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }} width={1280} height={720}>
      <g transform={`translate(${o.x1},${o.y1}) rotate(${ang})`} style={{ filter: 'drop-shadow(6px 8px 0 rgba(0,0,0,0.45))' }}>
        <path d={`M0 ${-t / 2} L${L - head} ${-t / 2} L${L - head} ${-head * 0.7} L${L} 0 L${L - head} ${head * 0.7} L${L - head} ${t / 2} L0 ${t / 2} Z`}
          fill={o.color || VERM} stroke="#fff" strokeWidth={6} strokeLinejoin="round" />
      </g>
    </svg>
  );
};

const Label = ({ o }) => (
  <div style={{ position: 'absolute', left: o.x, top: o.y, width: o.w || 380, textAlign: 'center' }}>
    <span style={{ fontFamily: ANTON, fontSize: o.size || 52, color: o.color || CARV, background: o.box || AMAR, padding: '2px 16px 0', lineHeight: 1.05,
      display: 'inline-block', transform: `rotate(${o.rot || 0}deg)`, boxShadow: '5px 6px 0 rgba(0,0,0,0.4)', textTransform: 'uppercase' }}>{o.t}</span>
  </div>
);

const XMark = ({ o }) => (
  <svg style={{ position: 'absolute', left: o.x - o.s / 2, top: o.y - o.s / 2, overflow: 'visible' }} width={o.s} height={o.s}>
    {[[0, 0, o.s, o.s], [o.s, 0, 0, o.s]].map((l, i) => (
      <g key={i}><line x1={l[0]} y1={l[1]} x2={l[2]} y2={l[3]} stroke="#fff" strokeWidth={(o.th || 22) + 12} strokeLinecap="round" />
        <line x1={l[0]} y1={l[1]} x2={l[2]} y2={l[3]} stroke={o.color || VERM} strokeWidth={o.th || 22} strokeLinecap="round" /></g>
    ))}
  </svg>
);

const Dim = ({ o }) => <div style={{ position: 'absolute', inset: 0, background: o.bg }} />;

const MAP = { text: Text, stamp: Stamp, circle: Circle, arrow: Arrow, label: Label, xmark: XMark, dim: Dim };

export const Thumbnail = ({ bg, bgPos = 'center', bgScale = 1, filter = 'saturate(1.15) contrast(1.08)', overlays = [] }) => (
  <AbsoluteFill style={{ background: CARV, overflow: 'hidden' }}>
    <Img src={staticFile(bg)} style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: bgPos, transform: `scale(${bgScale})`, filter }} />
    {overlays.map((o, i) => { const C = MAP[o.type]; return <C key={i} o={o} />; })}
  </AbsoluteFill>
);
