import React from 'react';
import { AbsoluteFill, interpolate, random, useCurrentFrame } from 'remotion';

// Atmosfera por camadas de código (determinística, sem parallax e sem vídeo de IA): bíblia v2 / visual.md.
const W = 1920, H = 1080;
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' };
const wrapX = (x, span) => ((x % span) + span) % span;
const MOON = { I004: [0.73, 0.1], I044: [0.6, 0.1], I045: [0.6, 0.1], I046: [0.45, 0.1], I043: [0.5, 0.1], I042: [0.5, 0.12], I003: [0.5, 0.1] };

const Dust = ({ seed, n = 46 }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ mixBlendMode: 'screen' }}>
      {Array.from({ length: n }, (_, i) => {
        const r = (k) => random(`${seed}d${i}${k}`);
        const x = wrapX(r('x') * W + Math.sin(f / (50 + r('s') * 60) + i) * 40 + f * (0.12 + r('v') * 0.2), W);
        const y = wrapX(r('y') * H - f * (0.12 + r('w') * 0.18), H);
        const tw = 0.35 + 0.65 * Math.abs(Math.sin(f / (24 + r('t') * 40) + i * 3));
        const s = 2 + r('z') * 4.5;
        return <div key={i} style={{ position: 'absolute', left: x, top: y, width: s, height: s, borderRadius: '50%', background: '#ffe2a0', opacity: 0.55 * tw, boxShadow: '0 0 8px 2px rgba(255,214,140,.55)' }} />;
      })}
    </AbsoluteFill>
  );
};

const Clouds = ({ seed, dark }) => {
  const f = useCurrentFrame();
  const col = dark ? '30,36,52' : '255,244,224';
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      {Array.from({ length: 6 }, (_, i) => {
        const r = (k) => random(`${seed}c${i}${k}`);
        const w = 700 + r('w') * 600, h = 130 + r('h') * 110;
        const span = W + w;
        const x = wrapX(r('x') * span + f * (0.55 + r('v') * 0.6), span) - w;
        const y = 20 + r('y') * 330;
        return <div key={i} style={{ position: 'absolute', left: x, top: y, width: w, height: h, borderRadius: '50%',
          background: `radial-gradient(ellipse at center, rgba(${col},${dark ? 0.34 : 0.3}) 0%, rgba(${col},0) 70%)`, filter: 'blur(14px)' }} />;
      })}
    </AbsoluteFill>
  );
};

const Leaves = ({ seed, n = 18 }) => {
  const f = useCurrentFrame();
  const cols = ['#c9822b', '#a8b043', '#8aa03a', '#d6a13a', '#b5642a'];
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      {Array.from({ length: n }, (_, i) => {
        const r = (k) => random(`${seed}l${i}${k}`);
        const sp = 1.1 + r('v') * 1.4;
        const y = wrapX(r('y') * (H + 200) + f * sp, H + 200) - 100;
        const x = wrapX(r('x') * W + Math.sin(f / (26 + r('s') * 30) + i) * 70 + f * 0.35, W);
        const rot = f * (1.2 + r('r') * 2) + r('o') * 360;
        const s = 14 + r('z') * 14;
        return <div key={i} style={{ position: 'absolute', left: x, top: y, width: s, height: s * 0.55, borderRadius: '70% 0 70% 0',
          background: cols[i % cols.length], opacity: 0.8, transform: `rotate(${rot}deg) scaleX(${0.6 + 0.4 * Math.abs(Math.cos(f / 14 + i))})`,
          boxShadow: '0 0 3px rgba(0,0,0,.35)' }} />;
      })}
    </AbsoluteFill>
  );
};

const Birds = ({ seed, n = 4 }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      {Array.from({ length: n }, (_, i) => {
        const r = (k) => random(`${seed}b${i}${k}`);
        const span = W + 300;
        const x = wrapX(r('x') * span + f * (2.4 + r('v') * 1.4), span) - 150;
        const y = 80 + r('y') * 320 + Math.sin(f / 40 + i * 2) * 18;
        const flap = 0.55 + 0.45 * Math.sin(f / 3.2 + i);
        const s = 0.7 + r('z') * 0.7;
        return (
          <svg key={i} width={46} height={22} viewBox="0 0 46 22" style={{ position: 'absolute', left: x, top: y, transform: `scale(${s})` }}>
            <path d={`M2 ${14 - 10 * flap} Q12 ${8} 23 14 Q34 ${8} 44 ${14 - 10 * flap}`} fill="none" stroke="#1d160e" strokeWidth={2.6} strokeLinecap="round" opacity={0.78} />
          </svg>
        );
      })}
    </AbsoluteFill>
  );
};

const Mist = ({ seed, kind }) => {
  const f = useCurrentFrame();
  const green = kind === 'verde';
  const col = green ? '170,205,150' : '236,232,222';
  const y0 = kind === 'vale' ? 560 : 760;
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      {Array.from({ length: 4 }, (_, i) => {
        const r = (k) => random(`${seed}m${i}${k}`);
        const w = 1200 + r('w') * 700, h = (kind === 'vale' ? 150 : 190) + r('h') * 90;
        const span = W + w;
        const x = wrapX(r('x') * span + f * (0.35 + r('v') * 0.45) * (i % 2 ? -1 : 1), span) - w;
        const y = y0 + (i - 1.5) * 70 + Math.sin(f / 90 + i) * 14;
        return <div key={i} style={{ position: 'absolute', left: x, top: y, width: w, height: h, borderRadius: '50%',
          background: `radial-gradient(ellipse at center, rgba(${col},${green ? 0.34 : 0.3}) 0%, rgba(${col},0) 70%)`, filter: 'blur(22px)' }} />;
      })}
    </AbsoluteFill>
  );
};

const Shafts = ({ seed }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ mixBlendMode: 'screen', overflow: 'hidden' }}>
      {[0, 1, 2].map((i) => {
        const pulse = 0.55 + 0.45 * Math.sin(f / (40 + i * 15) + i * 2);
        const x = 160 + i * 380 + random(`${seed}s${i}`) * 240;
        return <div key={i} style={{ position: 'absolute', left: x, top: -140, width: 150 + i * 40, height: 1500, transform: 'rotate(-22deg)', transformOrigin: 'top center',
          background: 'linear-gradient(180deg, rgba(255,226,160,.5) 0%, rgba(255,226,160,0) 82%)', opacity: 0.28 * pulse, filter: 'blur(26px)' }} />;
      })}
    </AbsoluteFill>
  );
};

const MoonHalo = ({ img }) => {
  const f = useCurrentFrame();
  const [mx, my] = MOON[img] || [0.7, 0.14];
  const p = 0.8 + 0.2 * Math.sin(f / 55);
  return <AbsoluteFill style={{ mixBlendMode: 'screen', background: `radial-gradient(circle at ${mx * 100}% ${my * 100}%, rgba(210,225,255,${0.34 * p}) 0%, rgba(210,225,255,0) 24%)` }} />;
};

const Smoke = ({ seed, n = 7 }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      {Array.from({ length: n }, (_, i) => {
        const r = (k) => random(`${seed}f${i}${k}`);
        const life = 130 + r('l') * 80;
        const ph = ((f + r('p') * life) % life) / life;
        const x = 250 + r('x') * (W - 500) + Math.sin(ph * 6 + i) * 40;
        const y = 720 - ph * 330 - r('y') * 120;
        const s = 90 + ph * 190;
        return <div key={i} style={{ position: 'absolute', left: x - s / 2, top: y - s / 2, width: s, height: s, borderRadius: '50%',
          background: 'radial-gradient(circle, rgba(185,178,170,.4) 0%, rgba(185,178,170,0) 70%)', opacity: Math.sin(ph * Math.PI) * 0.9, filter: 'blur(14px)' }} />;
      })}
    </AbsoluteFill>
  );
};

const Embers = ({ seed, n = 34 }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ mixBlendMode: 'screen', overflow: 'hidden' }}>
      {Array.from({ length: n }, (_, i) => {
        const r = (k) => random(`${seed}e${i}${k}`);
        const life = 110 + r('l') * 120;
        const ph = ((f + r('p') * life) % life) / life;
        const x = r('x') * W + Math.sin(ph * 9 + i) * 36;
        const y = 1000 - ph * (600 + r('h') * 250);
        const s = 2.5 + r('z') * 4;
        const fl = 0.6 + 0.4 * Math.sin(f / 3 + i * 5);
        return <div key={i} style={{ position: 'absolute', left: x, top: y, width: s, height: s, borderRadius: '50%', background: '#ff9a3c',
          opacity: (1 - ph) * fl, boxShadow: '0 0 10px 3px rgba(255,140,50,.7)' }} />;
      })}
    </AbsoluteFill>
  );
};

const Rain = ({ seed, dur }) => {
  const f = useCurrentFrame();
  const snow = interpolate(f, [dur * 0.35, dur * 0.6], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      {Array.from({ length: 70 }, (_, i) => {
        const r = (k) => random(`${seed}r${i}${k}`);
        const sp = 14 - snow * 10.5 + r('v') * 3;
        const y = wrapX(r('y') * (H + 100) + f * sp, H + 100) - 50;
        const x = wrapX(r('x') * W - f * (4.5 - snow * 3.6) + Math.sin(f / 30 + i) * snow * 30, W);
        const rainA = (1 - snow) * 0.5, snowA = snow * 0.85;
        return (
          <React.Fragment key={i}>
            {rainA > 0.02 && <div style={{ position: 'absolute', left: x, top: y, width: 1.6, height: 26, background: 'rgba(205,220,235,.9)', opacity: rainA, transform: 'rotate(14deg)' }} />}
            {snowA > 0.02 && <div style={{ position: 'absolute', left: x, top: y, width: 4 + r('z') * 5, height: 4 + r('z') * 5, borderRadius: '50%', background: '#fff', opacity: snowA, filter: 'blur(.6px)' }} />}
          </React.Fragment>
        );
      })}
    </AbsoluteFill>
  );
};

export const Atmos = ({ tags, seed, img, dur }) => {
  const t = (tags || '').toLowerCase();
  if (!t || t === 'nenhuma') return null;
  const dark = t.includes('lua') || ['I004', 'I044', 'I045', 'I046', 'I043', 'I042'].includes(img);
  return (
    <AbsoluteFill style={{ pointerEvents: 'none' }}>
      {t.includes('nuvens') && <Clouds seed={seed} dark={dark} />}
      {t.includes('névoa de vale') && <Mist seed={seed} kind="vale" />}
      {t.includes('névoa rasteira') && <Mist seed={seed} kind="rasteira" />}
      {t.includes('esverdeada') && <Mist seed={seed} kind="verde" />}
      {t.includes('brilho') && <Shafts seed={seed} />}
      {t.includes('lua') && <MoonHalo img={img} />}
      {t.includes('vapor') && <Smoke seed={seed} />}
      {t.includes('brasas') && <Embers seed={seed} />}
      {t.includes('chuva') && <Rain seed={seed} dur={dur} />}
      {t.includes('folhas') && <Leaves seed={seed} />}
      {t.includes('pássaros') && <Birds seed={seed} />}
      {t.includes('poeira') && <Dust seed={seed} />}
    </AbsoluteFill>
  );
};
