// Amostra game lore (08/12/2026): rig cutout (troca de pose + tween) + parallax 2.5D + contador. Arte própria (Codex).
import React, { useState } from 'react';
import { AbsoluteFill, Audio, Img, Sequence, staticFile, useCurrentFrame, interpolate, Easing, random, delayRender, continueRender } from 'remotion';
import meta from './meta.json';
import en from './tempos-en.json';
import es from './tempos-es.json';

const FPS = 30, W = 1920, H = 1080;
const ease = Easing.bezier(0.33, 0, 0.67, 1);
const lin = (f, a, b, c = 0, d = 1, e = ease) => interpolate(f, [a, b], [c, d], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: e });
const TXT = {
  en: { age: 'AGE', num: 'No.', lugar: 'ERIDANUS II · 2517', noite: 'THAT NIGHT', aviso: 'FAN-MADE · NOT AFFILIATED WITH MICROSOFT OR 343' },
  es: { age: 'EDAD', num: 'N.º', lugar: 'ERIDANUS II · 2517', noite: 'ESA NOCHE', aviso: 'HECHO POR FANS · SIN AFILIACIÓN CON MICROSOFT NI 343' },
};

const useFonts = () => {
  const [h] = useState(() => delayRender('fontes'));
  useState(() => {
    const fs = [['Barlow', 'BarlowCondensed-Bold.ttf'], ['Plex', 'IBMPlexMono-Bold.ttf']].map(([n, f]) => new FontFace(n, `url(${staticFile('fonts/' + f)})`));
    Promise.all(fs.map((f) => f.load())).then((l) => { l.forEach((f) => document.fonts.add(f)); continueRender(h); });
  });
};

// ---------- personagem recortado (rig): posição pelos pés, respiração, sombra de contato ----------
const Boneco = ({ pose, x, y, s, fr, resp = 0.012, bob = 0, flip = false, filtro = '' }) => {
  const m = meta[pose];
  const r = 1 + resp * Math.sin((fr / FPS) * 2 * Math.PI / 2.6);
  return (
    <>
      <div style={{ position: 'absolute', left: x - 170 * s, top: y - 26 * s, width: 340 * s, height: 52 * s, borderRadius: '50%',
        background: 'radial-gradient(ellipse at center, rgba(30,28,20,0.45) 0%, rgba(30,28,20,0) 70%)' }} />
      <div style={{ position: 'absolute', left: x - m.x_centro * s, top: y - m.y_pes * s + bob, width: 1024 * s, height: 1536 * s,
        transformOrigin: `${m.x_centro * s}px ${m.y_pes * s}px`, transform: `scaleY(${r}) scaleX(${(flip ? -1 : 1) * (2 - r)})`, filter: filtro }}>
        <Img src={staticFile(pose + '.png')} style={{ width: '100%', height: '100%' }} />
      </div>
    </>
  );
};

// ---------- contador (HUD) ----------
const Contador = ({ fr, t, lang, entra, rola }) => {
  const T = TXT[lang];
  const f0 = entra * FPS;
  const pop = interpolate(fr, [f0, f0 + 6, f0 + 10], [0, 1.15, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  if (fr < f0) return null;
  const k = rola ? lin(fr, (rola - 0.5) * FPS, rola * FPS, 0, 1, Easing.bezier(0.5, 0, 0.2, 1)) : 0;
  const lin1 = <div style={{ height: 120, display: 'flex', alignItems: 'center' }}>{T.age}&nbsp;<span style={{ color: '#ff9a2e' }}>6</span></div>;
  const lin2 = <div style={{ height: 120, display: 'flex', alignItems: 'center' }}>{T.num}&nbsp;<span style={{ color: '#ff9a2e' }}>117</span></div>;
  return (
    <div style={{ position: 'absolute', left: 80, top: 70, transform: `scale(${pop})`, transformOrigin: 'left top' }}>
      <div style={{ fontFamily: 'Plex', fontSize: 22, letterSpacing: 4, color: '#dfe7d6', opacity: 0.85, marginBottom: 6 }}>SUBJECT · JOHN</div>
      <div style={{ background: 'rgba(24,30,26,0.82)', border: '3px solid #c9d3b8', borderRadius: 6, padding: '0 28px', height: 120, overflow: 'hidden',
        fontFamily: 'Barlow', fontSize: 104, color: '#f1f4ea', letterSpacing: 2, boxShadow: '0 6px 0 rgba(0,0,0,0.35)' }}>
        <div style={{ transform: `translateY(${-120 * k}px)` }}>{lin1}{lin2}</div>
      </div>
    </div>
  );
};

const Rotulo = ({ fr, txt, ini }) => {
  const n = Math.floor(Math.max(0, fr - ini * FPS) / 1.6);
  if (fr < ini * FPS) return null;
  return (
    <div style={{ position: 'absolute', left: 80, bottom: 80, fontFamily: 'Plex', fontSize: 34, letterSpacing: 6, color: '#f6efe0',
      background: 'rgba(20,24,22,0.7)', padding: '10px 20px', borderLeft: '6px solid #ff9a2e' }}>{txt.slice(0, n)}{n < txt.length && fr % 10 < 5 ? '▌' : ''}</div>
  );
};

const Poeira = ({ fr, n, seed, cor, area }) => {
  const t = fr / FPS;
  return (
    <svg width={W} height={H} style={{ position: 'absolute', left: 0, top: 0 }}>
      {Array.from({ length: n }).map((_, i) => {
        const r = (k) => random(`${seed}-${i}-${k}`);
        const x = area[0] + r(1) * area[2] + Math.sin(t * 0.4 + r(2) * 6) * 30;
        const y = area[1] + ((r(3) * area[3] - t * (8 + r(4) * 14)) % area[3] + area[3]) % area[3];
        return <circle key={i} cx={x} cy={y} r={1 + r(5) * 2.2} fill={cor} opacity={0.25 + 0.5 * Math.abs(Math.sin(t * (0.5 + r(6)) + r(7) * 6))} />;
      })}
    </svg>
  );
};

// ---------- planos ----------
const Plano1 = ({ fr, dur }) => {     // capacete: parallax + reflexo correndo no visor
  const e = lin(fr, 0, dur);
  const cam = (f) => ({ s: 1.06 + 0.06 * e * (0.25 + 0.75 * f), x: -30 * e * (0.25 + 0.75 * f), y: -6 * e * f });
  const L = (src, f, extra) => { const c = cam(f); return (
    <AbsoluteFill style={{ transformOrigin: '65% 50%', transform: `translate(${c.x}px,${c.y}px) scale(${c.s})` }}>
      <Img src={staticFile(src)} style={{ width: W, height: H }} />{extra}
    </AbsoluteFill>); };
  const sweep = lin(fr, 0.9 * FPS, 2.6 * FPS, -0.4, 1.4);
  const reflexo = (
    <div style={{ position: 'absolute', left: 0, top: 0, width: W, height: H, WebkitMaskImage: `url(${staticFile('p1_visor.png')})`, WebkitMaskSize: '100% 100%',
      background: `linear-gradient(105deg, rgba(255,255,255,0) ${sweep * 100 - 10}%, rgba(255,250,225,0.75) ${sweep * 100}%, rgba(255,255,255,0) ${sweep * 100 + 8}%)`,
      mixBlendMode: 'screen' }} />
  );
  const brilho = 0.55 + 0.45 * lin(fr, 0, 0.8 * FPS);
  return (
    <AbsoluteFill style={{ background: '#0c1218', filter: `brightness(${brilho})` }}>
      {L('p1_L0.jpg', 0)}
      <Poeira fr={fr} n={40} seed="p1" cor="#cfe0ff" area={[700, 0, 700, 700]} />
      {L('p1_L1.png', 1, reflexo)}
    </AbsoluteFill>
  );
};

const Patio = ({ fr, t0b3, close, durB3, lang, palavras }) => {   // pátio: John (rig) e Halsey entrando
  const T = TXT[lang];
  const sJ = 0.36, xJ = 620, yChao = 950;
  // John: pisca (J1C 4 quadros) e vira a cabeça (J2) quando a Halsey aparece
  const tb = fr / FPS;
  const vira = !close && tb > 1.0;
  const piscaEm = close ? [0.7, 2.6] : [0.55, 3.9];
  const pisca = piscaEm.some((p) => tb >= p && tb < p + 0.13);
  const poseJ = vira ? (pisca ? 'J2' : 'J2') : (pisca ? 'J1C' : 'J1');
  // Halsey: anda da direita (troca H1/H2 a cada 6 quadros + bob), para e aponta
  const tPara = 2.3;
  const tAponta = Math.max(tPara + 0.25, (palavras.find((p) => p.ini >= t0b3 && /picks|escoge/i.test(p.w)) || { ini: t0b3 + 2.8 }).ini - t0b3);
  const xH = interpolate(tb, [0.4, tPara], [2250, 1330], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.quad) });
  const andando = tb > 0.4 && tb < tPara;
  const passo = Math.floor(fr / 6) % 2;
  const poseH = tb >= tAponta ? 'H3' : (andando ? (passo ? 'H2' : 'H1') : 'H1');
  const bobH = andando ? -Math.abs(Math.sin((fr / 6) * Math.PI / 2)) * 10 : 0;
  const apontaPop = tb >= tAponta ? interpolate(fr - tAponta * FPS, [0, 4, 8], [0.97, 1.02, 1], { extrapolateRight: 'clamp' }) : 1;
  const z = close ? 1.95 + 0.08 * lin(fr, 0, 2 * FPS) : 1.04 + 0.03 * lin(fr, 0, durB3 * FPS);
  const origem = close ? '31% 40%' : '55% 60%';
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ transformOrigin: origem, transform: `scale(${z})` }}>
        <Img src={staticFile('BG2.jpg')} style={{ width: W, height: H }} />
        <Boneco pose={poseJ} x={xJ} y={yChao} s={sJ} fr={fr} />
        {!close && <div style={{ position: 'absolute', left: 0, top: 0, width: W, height: H, transformOrigin: `${xH}px ${yChao}px`, transform: `scale(${apontaPop})` }}>
          <Boneco pose={poseH} x={xH} y={yChao + 6} s={0.47} fr={fr} bob={bobH} resp={andando ? 0 : 0.01} /></div>}
      </AbsoluteFill>
      {!close && <Rotulo fr={fr} txt={T.lugar} ini={0.3} />}
    </AbsoluteFill>
  );
};

const Quarto = ({ fr, dur, tOlhos }) => {   // quarto: parallax + clone abre os olhos
  const e = lin(fr, 0, dur);
  const fo = tOlhos * FPS;
  const choque = fr >= fo ? lin(fr, fo, fo + 0.6 * FPS, 0, 1, Easing.out(Easing.cubic)) : 0;
  const cam = (f) => ({ s: 1.06 + (0.05 * e + 0.06 * choque) * (0.3 + 0.7 * f), x: (24 * e) * (0.3 + 0.7 * f), y: (-10 * e) * f });
  const olho = lin(fr, fo, fo + 3, 0, 1, Easing.linear);
  const L = (src, f, extra) => { const c = cam(f); return (
    <AbsoluteFill style={{ transformOrigin: '40% 52%', transform: `translate(${c.x}px,${c.y}px) scale(${c.s})` }}>
      <Img src={staticFile(src)} style={{ width: W, height: H }} />{extra}
    </AbsoluteFill>); };
  const luzLua = 0.5 + 0.5 * Math.sin(fr / FPS * 1.3);
  return (
    <AbsoluteFill style={{ background: '#0b1020' }}>
      {L('p3_L0.jpg', 0)}
      {L('p3_L1.png', 0.4)}
      <Poeira fr={fr} n={30} seed="p3" cor="#bcd2ff" area={[1150, 100, 700, 700]} />
      {L('p3_L2.png', 1, <Img src={staticFile('p3_olhos.png')} style={{ position: 'absolute', left: 0, top: 0, width: W, height: H, opacity: olho }} />)}
      <AbsoluteFill style={{ background: `radial-gradient(ellipse at 80% 25%, rgba(140,170,255,${0.08 + 0.04 * luzLua}) 0%, rgba(0,0,0,0) 55%)` }} />
      <AbsoluteFill style={{ background: 'radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,20,0.55) 100%)', opacity: 0.6 + 0.4 * choque }} />
    </AbsoluteFill>
  );
};

const Porta = ({ fr, dur, t117 }) => {   // corredor: porta abre, placa ganha 117, menino vira silhueta
  const f1 = t117 * FPS;
  const ab = lin(fr, f1, f1 + 1.1 * FPS, 0, 1, Easing.bezier(0.6, 0, 0.3, 1));
  const e = lin(fr, 0, dur);
  const z = 1.03 + 0.07 * e;
  const D = { x0: 635, x1: 1290, y0: 345, y1: 852, seam: 962 };
  const folha = (lado) => {
    const x0 = lado < 0 ? D.x0 : D.seam, x1 = lado < 0 ? D.seam : D.x1;
    const dx = lado * ab * (x1 - x0 + 10);
    return (
      <div style={{ position: 'absolute', left: x0 - D.x0, top: 0, width: x1 - x0, height: D.y1 - D.y0, overflow: 'hidden', transform: `translateX(${dx}px)` }}>
        <Img src={staticFile('BG4.jpg')} style={{ position: 'absolute', left: -x0, top: -D.y0, width: W, height: H }} />
      </div>
    );
  };
  const placa = lin(fr, f1 + 4, f1 + 14);
  return (
    <AbsoluteFill style={{ background: '#000' }}>
      <AbsoluteFill style={{ transformOrigin: '50% 55%', transform: `scale(${z})` }}>
        <Img src={staticFile('BG4.jpg')} style={{ width: W, height: H }} />
        <div style={{ position: 'absolute', left: D.x0, top: D.y0, width: D.x1 - D.x0, height: D.y1 - D.y0, overflow: 'hidden',
          background: 'radial-gradient(ellipse at 50% 60%, #fffbe8 0%, #ffd9a0 35%, #f08a3a 75%, #5a3420 100%)' }}>
          {folha(-1)}{folha(1)}
        </div>
        <div style={{ position: 'absolute', left: 690, top: 172, width: 540, height: 106, display: 'flex', alignItems: 'center', justifyContent: 'center',
          fontFamily: 'Barlow', fontSize: 92, letterSpacing: 18, color: '#1d2320', opacity: placa, textShadow: '0 1px 0 rgba(255,255,255,0.25)' }}>117</div>
        <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 62%, rgba(255,214,150,${0.55 * ab}) 0%, rgba(255,160,80,${0.25 * ab}) 35%, rgba(0,0,0,0) 70%)`, mixBlendMode: 'screen' }} />
        <Boneco pose="J3" x={962} y={1010} s={0.42} fr={fr} filtro={`brightness(${1 - 0.72 * ab}) saturate(${1 - 0.6 * ab})`} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const Take = ({ lang }) => {
  useFonts();
  const fr = useCurrentFrame();
  const tp = lang === 'en' ? en : es;
  const B = Object.fromEntries(tp.blocos.map((b) => [b.id, b]));
  const P = tp.palavras;
  const corte = (id) => Math.round((B[id].ini - 0.12) * FPS);
  const c2 = corte('B2'), c3 = corte('B3'), c4 = corte('B4'), c5 = corte('B5'), fim = Math.ceil(tp.dur * FPS);
  const tRem = (P.find((p) => p.ini >= B.B4.ini && /remember|recuerda/i.test(p.w)) || { ini: B.B4.fim - 1.5 }).ini;
  const t117 = (P.find((p) => p.ini >= B.B5.ini && /^(1|one|uno)\b/i.test(p.w)) || { ini: B.B5.fim - 1.4 }).ini;
  const fade = interpolate(fr, [fim - 14, fim - 1], [1, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return (
    <AbsoluteFill style={{ background: '#000', opacity: fade }}>
      <Audio src={staticFile(`mix-${lang}.wav`)} />
      <Sequence durationInFrames={c2}><Plano1 fr={fr} dur={c2} /></Sequence>
      <Sequence from={c2} durationInFrames={c3 - c2}><PatioSeq close lang={lang} P={P} t0b3={B.B3.ini} durB3={0} /></Sequence>
      <Sequence from={c3} durationInFrames={c4 - c3}><PatioSeq lang={lang} P={P} t0b3={B.B3.ini} durB3={(c4 - c3) / FPS} /></Sequence>
      <Sequence from={c4} durationInFrames={c5 - c4}><QuartoSeq dur={c5 - c4} tOlhos={tRem - c4 / FPS} /></Sequence>
      <Sequence from={c5}><PortaSeq dur={fim - c5} t117={t117 - c5 / FPS} /></Sequence>
      {fr >= c4 && fr < c4 + 1.4 * FPS && <div style={{ position: 'absolute', right: 80, bottom: 80, fontFamily: 'Plex', fontSize: 30, letterSpacing: 8, color: '#cfd9ff',
        opacity: interpolate(fr - c4, [0, 6, 1.1 * FPS, 1.4 * FPS], [0, 1, 1, 0]) }}>{TXT[lang].noite}</div>}
      <Contador fr={fr} lang={lang} entra={B.B2.ini + 0.25} rola={t117} />
      <div style={{ position: 'absolute', right: 30, top: 24, fontFamily: 'Plex', fontSize: 15, letterSpacing: 2, color: 'rgba(255,255,255,0.55)' }}>{TXT[lang].aviso}</div>
    </AbsoluteFill>
  );
};

const PatioSeq = (p) => { const fr = useCurrentFrame(); return <Patio fr={fr} close={p.close} lang={p.lang} palavras={p.P} t0b3={p.t0b3} durB3={p.durB3} />; };
const QuartoSeq = (p) => { const fr = useCurrentFrame(); return <Quarto fr={fr} dur={p.dur} tOlhos={p.tOlhos} />; };
const PortaSeq = (p) => { const fr = useCurrentFrame(); return <Porta fr={fr} dur={p.dur} t117={p.t117} />; };
