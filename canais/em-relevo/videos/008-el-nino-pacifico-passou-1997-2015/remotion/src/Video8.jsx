// Em Relevo 008 (28/11/2026): motor 2D data-driven. Cenas, câmeras e HUD vêm de shared/cues8.json (shared/cenas8.py). Zero IA.
import React, { useLayoutEffect, useState } from 'react';
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig, delayRender, continueRender } from 'remotion';
import cues from '../../shared/cues8.json';
import geo from '../public/m8/geo.json';
import esc from '../public/m8/esc.json';
import oisst from '../public/m8/oisst.json';

const C = { coral: '#E8505B', navy: '#1F2A44', papel: '#E9DCC3', bp: '#FBF8F1', tinta: '#2B2622', am: '#FFD23F', ci: '#3FD8FF', brasa: '#E4220F', laranja: '#FF8A1E', azul: '#2F7FD8' };
const ANTON = 'Anton, Impact, sans-serif', MONO = 'PlexMono, monospace', SERIF = 'Playfair, serif';
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const sm = (p) => { p = cl(p); return p * p * (3 - 2 * p); };
const eo = (p) => 1 - Math.pow(1 - cl(p), 3);
const fadeIO = (t, t0, t1, fi = 0.3, fo = 0.3) => cl((t - t0) / fi) * cl((t1 - t) / fo);
const Check = ({ h = 80, cor = 'currentColor' }) => <svg width={h} height={h} viewBox="0 0 24 24" style={{ verticalAlign: '-0.12em' }}><path d="M3 13 L9 19 L21 5" fill="none" stroke={cor} strokeWidth="4.5" strokeLinecap="round" strokeLinejoin="round" /></svg>;
const Txt = ({ s: tx, h }) => String(tx).split('✓').flatMap((x, i, a) => i < a.length - 1 ? [x, <Check key={i} h={h * 0.8} />] : [x]);
const fmt = (v, d = 1) => v.toFixed(d).replace('.', ',');

// ---------------------------------------------------------------- carregamento
const IMGS = ['pac_anom', 'pac_base', 'pac_relativo', 'costa', 'br', 'br_ed', 'esc_bg', 'esc_m2', 'esc_m3', 'esc_br', 'goes', 'peru_tc', 'manaus', 'rs'].map((n) => 'm8/' + n + (['esc_m2', 'esc_m3', 'esc_br'].includes(n) ? '.png' : '.jpg'))
  .concat(['m8/imerg-PR-anomalia-camada.png', 'm8/imerg-AM-anomalia-camada.png', 'm8/imerg-RS-anomalia-camada.png', 'm8/br-anom.png', 'fotos/01-pitanga-aereo-cheia-2.jpg', 'fotos/02-pitanga-agua-marrom-rodovia.jpg', 'fotos/03-rio-marrom-sobre-rodovia-der.jpg', 'fotos/card002.jpg', 'fotos/logo.png']);
const FONTES = [['Anton', 'Anton-Regular.ttf', '400', 'normal'], ['PlexMono', 'IBMPlexMono-Medium.ttf', '500', 'normal'], ['PlexMono', 'IBMPlexMono-Bold.ttf', '700', 'normal'], ['Playfair', 'PlayfairDisplay-Italic.ttf', '400 900', 'italic']];
const useRecursos = () => {
  const [h] = useState(() => delayRender('fontes+imagens', { timeoutInMilliseconds: 300000 }));
  useLayoutEffect(() => {
    const pf = Promise.all(FONTES.map(([fam, arq, w, st]) => { const f = new FontFace(fam, `url(${staticFile('fonts/' + arq)})`, { weight: w, style: st }); document.fonts.add(f); return f.load(); }));
    const pi = Promise.all(IMGS.map((s) => new Promise((ok) => { const i = new window.Image(); i.onload = ok; i.onerror = ok; i.src = staticFile(s); })));
    Promise.all([pf, pi]).then(() => continueRender(h));
  }, [h]);
};

// ---------------------------------------------------------------- câmera e projeções
const camAt = (K, t) => {
  if (t <= K[0].t) return K[0];
  for (let i = 1; i < K.length; i++) if (t <= K[i].t) { const a = K[i - 1], b = K[i], p = sm((t - a.t) / Math.max(0.001, b.t - a.t)); return { x: a.x + (b.x - a.x) * p, y: a.y + (b.y - a.y) * p, z: a.z * Math.pow(b.z / a.z, p) }; }
  return K[K.length - 1];
};
const PAC = { w: 3800, h: 1300 };
const P = (lon, lat) => [(((lon % 360) + 360) % 360 - 140) * 20, (30 - lat) * 20];
const BR = { w: 5280, h: 4920 };
const B = (lon, lat) => [(lon + 76) * 120, (6 - lat) * 120];
const IM = {
  PR: { px: 0.003515625, x0: -54.9982421875, y0: -22.3017584098, e: 0.0035168196, w: 2048, h: 1308, src: 'm8/imerg-PR-anomalia-camada.png' },
  AM: { px: 0.0087890625, x0: -73.9956054688, y0: 2.495604782, e: 0.008790436, w: 2048, h: 1422, src: 'm8/imerg-AM-anomalia-camada.png' },
  RS: { px: 0.0041992187, x0: -57.9979003906, y0: -26.8020991254, e: 0.0041982507, w: 2048, h: 1715, src: 'm8/imerg-RS-anomalia-camada.png' },
  BR: { px: 0.0196289063, x0: -74.4901855469, y0: 5.5901869159, e: 0.0196261682, w: 2048, h: 2033, src: 'm8/br-anom.png' },
};
const imerg = (k, op = 1) => { const m = IM[k]; const [l, t] = B(m.x0 - m.px / 2, m.y0 + m.e / 2); return <Img src={staticFile(m.src)} style={{ position: 'absolute', left: l, top: t, width: m.w * m.px * 120, height: m.h * m.e * 120, opacity: op }} />; };
const polyStr = (ring, f) => ring.map(([lo, la]) => f(lo, la).join(',')).join(' ');
const UFC = { PR: '41', AM: '13', RS: '43', SC: '42', SP: '35', MS: '50', RR: '14', PA: '15', AP: '16', AC: '12', RO: '11', MA: '21', PI: '22', MT: '51', TO: '17', CE: '23', RN: '24', PB: '25', PE: '26', AL: '27', SE: '28', BA: '29', GO: '52', MG: '31', RJ: '33', ES: '32', DF: '53' };
const ufPolys = (sig) => geo.ufs[UFC[sig]] || [];

// ---------------------------------------------------------------- HUD
const Hud = ({ it, t }) => {
  const a = fadeIO(t, it.t0, it.t1, it.fi ?? 0.3, it.fo ?? 0.3); if (a <= 0) return null;
  const p = eo((t - it.t0) / 0.5);
  const base = { position: 'absolute', opacity: a };
  switch (it.k) {
    case 'aba': return <div style={{ ...base, left: 56, top: 48, background: C.coral, color: C.bp, fontFamily: MONO, fontWeight: 700, fontSize: 34, letterSpacing: 2, padding: '12px 26px', transform: `translateX(${(1 - p) * -60}px)`, boxShadow: '0 6px 20px rgba(0,0,0,.35)' }}>{it.text}</div>;
    case 'rotulo': return <div style={{ ...base, left: 56, bottom: 52, background: 'rgba(31,42,68,.88)', color: C.bp, fontFamily: MONO, fontWeight: 500, fontSize: 28, letterSpacing: 1.5, padding: '10px 22px', borderLeft: `8px solid ${C.am}` }}>{it.text}</div>;
    case 'selo': return <div style={{ ...base, right: 56, bottom: 52, background: 'rgba(251,248,241,.92)', color: C.navy, fontFamily: MONO, fontWeight: 700, fontSize: 24, letterSpacing: 1.5, padding: '8px 18px', borderRadius: 4 }}>{it.text}</div>;
    case 'ficha': return (
      <div style={{ ...base, left: it.x, top: it.y, transform: `translate(-50%,-50%) scale(${0.85 + 0.15 * p})`, background: it.claro ? 'rgba(251,248,241,.96)' : 'rgba(20,28,48,.9)', color: it.claro ? C.navy : C.bp, border: `5px solid ${it.cor || C.am}`, borderRadius: 10, padding: '14px 34px', textAlign: 'center', boxShadow: '0 10px 30px rgba(0,0,0,.4)', maxWidth: it.maxw || 900 }}>
        <div style={{ fontFamily: ANTON, fontSize: it.size || 112, lineHeight: 1.0, color: it.corTexto || it.cor || C.am }}><Txt s={it.big} h={it.size || 112} /></div>
        {it.sub && <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: it.subsize || 25, letterSpacing: 1.5, marginTop: 6 }}>{it.sub}</div>}
      </div>);
    case 'pergunta': return (
      <div style={{ ...base, left: 0, right: 0, bottom: it.y ?? 110, textAlign: 'center', transform: `translateY(${(1 - p) * 40}px)`, whiteSpace: 'pre-line' }}>
        <div style={{ fontFamily: ANTON, fontSize: it.size || 86, lineHeight: 1.05, color: C.bp, textShadow: '0 0 6px #000, 0 4px 18px #000, 4px 4px 0 #14203a', padding: '0 120px' }}>{it.text}</div>
        {it.sub && <div style={{ fontFamily: ANTON, fontSize: 62, color: C.am, marginTop: 8, textShadow: '0 0 6px #000, 0 4px 18px #000' }}>{it.sub}</div>}
      </div>);
    case 'texto': return <div style={{ ...base, left: it.x, top: it.y, transform: 'translate(-50%,-50%)', fontFamily: it.font === 'anton' ? ANTON : MONO, fontWeight: 700, fontSize: it.size || 36, color: it.cor || C.bp, letterSpacing: 1.5, textAlign: 'center', textShadow: it.sombra === false ? 'none' : '0 0 5px #000, 0 2px 10px #000', maxWidth: it.maxw || 1500, lineHeight: 1.15, background: 'rgba(14,22,42,.62)', padding: '8px 26px', borderRadius: 6 }}>{it.text}</div>;
    case 'carimbo': return <div style={{ ...base, left: it.x, top: it.y, transform: `translate(-50%,-50%) rotate(${it.rot ?? -6}deg) scale(${1.4 - 0.4 * eo((t - it.t0) / 0.25)})`, fontFamily: ANTON, fontSize: it.size || 120, color: it.cor || C.coral, border: `10px solid ${it.cor || C.coral}`, padding: '4px 34px', borderRadius: 8, background: 'rgba(251,248,241,.82)', letterSpacing: 4 }}>{it.text}</div>;
    case 'contador': {
      const v = it.de + (it.para - it.de) * eo((t - it.t0) / (it.dur || 1.6));
      return (<div style={{ ...base, left: it.x, top: it.y, transform: 'translate(-50%,-50%)', background: 'rgba(20,28,48,.9)', border: `5px solid ${it.cor || C.am}`, borderRadius: 10, padding: '12px 30px', textAlign: 'center', boxShadow: '0 10px 30px rgba(0,0,0,.4)' }}>
        <div style={{ fontFamily: ANTON, fontSize: it.size || 104, color: it.cor || C.am, lineHeight: 1 }}>{fmt(v, it.dec ?? 1)}<span style={{ fontSize: (it.size || 104) * 0.4 }}> {it.un}</span></div>
        <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 24, letterSpacing: 1.5, color: C.bp, marginTop: 4 }}>{it.label}</div>
      </div>);
    }
    case 'cardvid': return (
      <div style={{ ...base, right: 60, top: 60, width: 520, transform: `translateX(${(1 - p) * 80}px)`, boxShadow: '0 10px 30px rgba(0,0,0,.5)', border: `6px solid ${C.bp}`, background: C.navy }}>
        <Img src={staticFile('fotos/card002.jpg')} style={{ width: '100%', display: 'block' }} />
        <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 22, color: C.bp, padding: '8px 14px', letterSpacing: 1 }}>{it.text || 'VÍDEO 002 · EL NIÑO 2026'}</div>
      </div>);
    case 'botao': {
      const press = cl((t - it.t0 - 1.2) / 0.15) * cl((it.t0 + 1.6 - t) / 0.15 + 1);
      return <div style={{ ...base, right: 80, top: 70, background: '#E63946', color: '#fff', fontFamily: 'Arial, sans-serif', fontWeight: 800, fontSize: 40, padding: '16px 38px', borderRadius: 40, transform: `scale(${1 - 0.06 * press})`, boxShadow: '0 8px 24px rgba(0,0,0,.45)' }}>▶ INSCREVA-SE</div>;
    }
    case 'imagem': return <Img src={staticFile(it.src)} style={{ ...base, left: it.x, top: it.y, width: it.w, transform: `translate(-50%,-50%) scale(${0.9 + 0.1 * p})`, border: it.borda ? `6px solid ${C.bp}` : 'none', boxShadow: '0 10px 30px rgba(0,0,0,.5)' }} />;
    default: return null;
  }
};

// ---------------------------------------------------------------- cenas de mapa
const clampCam = (c, w, h) => {
  const z = Math.max(c.z, Math.min(1920 / w, 1080 / h) * 0.999 > 0 ? 0 : 0);
  const x = w * z >= 1920 ? cl(c.x, 960 / z, w - 960 / z) : w / 2;
  const y = h * z >= 1080 ? cl(c.y, 540 / z, h - 540 / z) : h / 2;
  return { x, y, z };
};
const MapaCam = ({ base, w, h, K, t0, t, filter, children }) => {
  const c = clampCam(camAt(K, t - t0), w, h);
  return (
    <AbsoluteFill style={{ background: '#0c2347', overflow: 'hidden' }}>
      <div style={{ position: 'absolute', left: 0, top: 0, width: w, height: h, transformOrigin: '0 0', transform: `translate(${960 - c.x * c.z}px, ${540 - c.y * c.z}px) scale(${c.z})` }}>
        <Img src={staticFile(base)} style={{ width: w, height: h, filter }} />
        {children(c)}
      </div>
    </AbsoluteFill>);
};
const svgW = (w, h, ch) => <svg width={w} height={h} style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }}>{ch}</svg>;
const caminho = (pts, close = true) => 'M' + pts.map((q) => q.join(',')).join(' L') + (close ? ' Z' : '');
const compr = (pts) => pts.reduce((s, q, i) => i ? s + Math.hypot(q[0] - pts[i - 1][0], q[1] - pts[i - 1][1]) : 0, 0);

const OverPac = ({ ov, t, c }) => ov.map((o, i) => {
  const a = fadeIO(t, o.t0, o.t1 ?? 1e9, o.fi ?? 0.5, o.fo ?? 0.5); if (a <= 0) return null;
  const sw = (o.w || 5) / c.z;
  if (o.k === 'rect') { const [x0, y0] = P(o.lon0, o.lat1), [x1, y1] = P(o.lon1, o.lat0); const pr = eo((t - o.t0) / 1.4), per = 2 * ((x1 - x0) + (y1 - y0));
    return <g key={i} opacity={a}>{svgW(PAC.w, PAC.h, <><rect x={x0} y={y0} width={x1 - x0} height={y1 - y0} fill="none" stroke="#000" strokeWidth={sw + 4 / c.z} strokeOpacity={0.4} strokeDasharray={per} strokeDashoffset={per * (1 - pr)} /><rect x={x0} y={y0} width={x1 - x0} height={y1 - y0} fill="none" stroke={o.cor || '#fff'} strokeWidth={sw} strokeDasharray={per} strokeDashoffset={per * (1 - pr)} /></>)}</g>; }
  if (o.k === 'cont') { const cs = geo[o.which]; return <g key={i} opacity={a}>{svgW(PAC.w, PAC.h, cs.map((r, j) => <path key={j} d={caminho(r)} fill="none" stroke="#fff" strokeWidth={sw} strokeDasharray={`${18 / c.z} ${14 / c.z}`} strokeLinejoin="round" />))}</g>; }
  if (o.k === 'brasil') return <g key={i} opacity={a}>{svgW(PAC.w, PAC.h, geo.brasil.map((r, j) => <path key={j} d={caminho(r.map(([lo, la]) => P(lo, la)))} fill="none" stroke="#fff" strokeWidth={sw} strokeLinejoin="round" />))}</g>;
  if (o.k === 'seta') { const [x0, y0] = P(o.lon, o.lat); const pr = eo((t - o.t0) / 1.3); return <g key={i} opacity={a}>{svgW(PAC.w, PAC.h, <g stroke="#fff" strokeWidth={sw * 1.3} fill="none" strokeLinecap="round"><path d={`M${x0},${y0 + 60 * pr} L${x0},${y0 - 90 * pr}`} /><path d={`M${x0 - 22},${y0 - 90 * pr + 28} L${x0},${y0 - 90 * pr} L${x0 + 22},${y0 - 90 * pr + 28}`} /></g>)}</g>; }
  return null;
});
const Setas = ({ itens, t, t0 }) => <svg width={1920} height={1080} style={{ position: 'absolute', left: 0, top: 0 }}>{itens.map((s, i) => { const p = eo((t - t0 - i * 0.25) / 1.3); const dx = s.dx * p, dy = s.dy * p; const L = Math.hypot(dx, dy); const ang = Math.atan2(dy, dx); const ex = s.x + dx, ey = s.y + dy;
  return <g key={i} stroke={s.cor || '#fff'} strokeWidth={9} strokeLinecap="round" fill="none" opacity={cl(p * 3)}><path d={`M${s.x},${s.y} L${ex},${ey}`} /><path d={`M${ex - 28 * Math.cos(ang - 0.5)},${ey - 28 * Math.sin(ang - 0.5)} L${ex},${ey} L${ex - 28 * Math.cos(ang + 0.5)},${ey - 28 * Math.sin(ang + 0.5)}`} /></g>; })}</svg>;

const CenaPac = ({ s, t }) => (
  <MapaCam base={`m8/${s.base}.jpg`} w={PAC.w} h={PAC.h} K={s.K.map((k) => { const [x, y] = P(k.lon, k.lat); return { t: k.t, x, y, z: k.z }; })} t0={s.t0} t={t}>
    {(c) => <OverPac ov={s.ov || []} t={t} c={c} />}
  </MapaCam>);

const CenaBr = ({ s, t }) => (
  <MapaCam base={`m8/${s.base || 'br'}.jpg`} w={BR.w} h={BR.h} K={s.K.map((k) => { const [x, y] = B(k.lon, k.lat); return { t: k.t, x, y, z: k.z }; })} t0={s.t0} t={t} filter={s.filter}>
    {(c) => (<>
      {(s.imerg || []).map((m, i) => { const o = fadeIO(t, m.t0, m.t1 ?? 1e9, m.fi ?? 0.8, 0.5); return o > 0 ? <div key={i} style={{ opacity: o }}>{imerg(m.k, m.op ?? 0.92)}</div> : null; })}
      {svgW(BR.w, BR.h, <>
        {(s.ufs || []).map((u, i) => { const o = fadeIO(t, u.t0, u.t1 ?? 1e9, 0.6, 0.5); if (o <= 0) return null; return ufPolys(u.uf).map((r, j) => <path key={i + '-' + j} d={caminho(r.map(([lo, la]) => B(lo, la)))} fill={u.fill || 'none'} fillOpacity={u.fo ?? 0.55} stroke={u.cor || '#fff'} strokeWidth={(u.w || 4) / c.z} strokeOpacity={o} opacity={o} strokeLinejoin="round" />); })}
        {s.brasil && geo.brasil.map((r, j) => <path key={'b' + j} d={caminho(r.map(([lo, la]) => B(lo, la)))} fill="none" stroke="#fff" strokeWidth={3 / c.z} strokeLinejoin="round" />)}
        {(s.pinos || []).map((p, i) => { const o = fadeIO(t, p.t0, p.t1 ?? 1e9, 0.5, 0.4); if (o <= 0) return null; const [x, y] = B(p.lon, p.lat); const k = 1 / c.z; return <g key={i} opacity={o}><circle cx={x} cy={y} r={26 * k * (1 + 0.15 * Math.sin(t * 5))} fill="none" stroke={C.coral} strokeWidth={6 * k} /><circle cx={x} cy={y} r={10 * k} fill={C.coral} />{p.lon2 !== undefined && (() => { const [x2, y2] = B(p.lon2, p.lat2); return <><line x1={x} y1={y} x2={x2} y2={y2} stroke="#fff" strokeWidth={5 * k} strokeDasharray={`${16 * k} ${10 * k}`} /><circle cx={x2} cy={y2} r={12 * k} fill="#fff" stroke={C.navy} strokeWidth={4 * k} /></>; })()}</g>; })}
        {(s.setas || []).map((a, i) => { const o = fadeIO(t, a.t0, a.t1 ?? 1e9, 0.6, 0.5); if (o <= 0) return null; const [x, y] = B(a.lon, a.lat); const k = 1 / c.z; const p = eo((t - a.t0) / 1.4); const L = a.len * k * p; const ang = a.ang * Math.PI / 180; const ex = x + L * Math.cos(ang), ey = y + L * Math.sin(ang); const H = 34 * k; return <g key={i} opacity={o} stroke={a.cor || '#fff'} strokeWidth={9 * k} strokeLinecap="round" fill="none"><path d={`M${x},${y} L${ex},${ey}`} /><path d={`M${ex - H * Math.cos(ang - 0.5)},${ey - H * Math.sin(ang - 0.5)} L${ex},${ey} L${ex - H * Math.cos(ang + 0.5)},${ey - H * Math.sin(ang + 0.5)}`} /></g>; })}
      </>)}
    </>)}
  </MapaCam>);

// escala (sinusoidal de áreas iguais)
const CenaEsc = ({ s, t }) => {
  const [bx, by] = esc.br_centro; const ar = (xx) => xx;
  const K = s.K.map((k) => ({ t: k.t, x: k.x, y: k.y, z: k.z }));
  const bpos = s.br ? camAtBr(s.br, t - s.t0) : { x: bx, y: by };
  return (
    <MapaCam base="m8/esc_bg.jpg" w={esc.EW} h={esc.EH} K={K} t0={s.t0} t={t}>
      {(c) => (<>
        {(s.camadas || []).map((m, i) => { const o = fadeIO(t, m.t0, m.t1 ?? 1e9, 0.8, 0.5); return o > 0 ? <Img key={i} src={staticFile(`m8/${m.k}.png`)} style={{ position: 'absolute', left: 0, top: 0, width: esc.EW, height: esc.EH, opacity: o * (m.op ?? 1) }} /> : null; })}
        {s.br && <Img src={staticFile('m8/esc_br.png')} style={{ position: 'absolute', left: bpos.x - esc.BW / 2, top: bpos.y - esc.BH / 2, width: esc.BW, height: esc.BH, filter: 'drop-shadow(6px 8px 10px rgba(0,0,0,.45))', opacity: fadeIO(t, s.t0, s.t1, 0.4, 0.4) }} />}
        {svgW(esc.EW, esc.EH, (s.conts || []).map((o, i) => { const a = fadeIO(t, o.t0, o.t1 ?? 1e9, 0.6, 0.5); if (a <= 0) return null; const list = o.src === '3' ? esc.cont3['2026_3'] : esc.cont2[o.src]; return <g key={i} opacity={a} transform={`translate(${o.dx || 0},${o.dy || 0})`}>{list.map((r, j) => <path key={j} d={caminho(r)} fill="none" stroke={o.cor || '#fff'} strokeWidth={(o.w || 7) / c.z} strokeDasharray={`${22 / c.z} ${16 / c.z}`} strokeLinejoin="round" />)}</g>; }))}
        {(s.rot || []).map((o, i) => { const a = fadeIO(t, o.t0, o.t1 ?? 1e9, 0.4, 0.4); return a > 0 ? <text key={i} x={o.x} y={o.y} fontFamily={ANTON} fontSize={(o.size || 64) / c.z} fill={o.cor || '#fff'} stroke="#14203a" strokeWidth={6 / c.z} paintOrder="stroke" opacity={a} textAnchor="middle">{o.text}</text> : null; })}
      </>)}
    </MapaCam>);
};
const camAtBr = (K, t) => { if (t <= K[0].t) return K[0]; for (let i = 1; i < K.length; i++) if (t <= K[i].t) { const a = K[i - 1], b = K[i], p = sm((t - a.t) / Math.max(0.001, b.t - a.t)); return { x: a.x + (b.x - a.x) * p, y: a.y + (b.y - a.y) * p }; } return K[K.length - 1]; };

// foto / satélite em tela cheia com Ken Burns
const CenaFoto = ({ s, t }) => {
  const p = cl((t - s.t0) / Math.max(0.01, s.t1 - s.t0)); const z = s.z[0] + (s.z[1] - s.z[0]) * sm(p);
  const ox = (s.pan?.[0] ?? 0) * (p - 0.5), oy = (s.pan?.[1] ?? 0) * (p - 0.5);
  return <AbsoluteFill style={{ background: '#000', overflow: 'hidden' }}><Img src={staticFile(s.src)} style={{ position: 'absolute', left: '50%', top: '50%', width: s.w || 1920, height: s.h || 'auto', minHeight: s.h ? undefined : 1080, objectFit: 'cover', transform: `translate(calc(-50% + ${ox}px), calc(-50% + ${oy}px)) scale(${z})`, filter: s.filter }} /></AbsoluteFill>;
};

// ---------------------------------------------------------------- cenas de documento (papel)
const Papel = ({ children }) => <AbsoluteFill style={{ background: `radial-gradient(ellipse at 30% 20%, ${C.bp} 0%, ${C.papel} 100%)` }}>{children}</AbsoluteFill>;
const Curvas = ({ s, t }) => {
  const x0 = 210, x1 = 1640, y0 = 900, y1 = 230, vmin = 0.5, vmax = 4.0, N = 58;
  const X = (i) => x0 + i * (x1 - x0) / (N - 1), Y = (v) => y0 - (v - vmin) / (vmax - vmin) * (y0 - y1);
  const ser = { 1982: oisst.nino34_diario_1982_01out_30nov.slice(0, N), 1997: oisst.nino34_diario_1997_01out_30nov.slice(0, N), 2015: oisst.nino34_diario_2015_01out_30nov.slice(0, N), 2026: Object.values(oisst.nino34_diario_2026).slice(0, N) };
  const cor = { 1982: '#A9AFBC', 1997: '#7C899E', 2015: '#3C5A86', 2026: C.brasa };
  const larg = { 1982: 7, 1997: 7, 2015: 8, 2026: 15 };
  const cena = (ano) => { const tt = s.curvas[ano]; if (tt === undefined) return null; const pr = eo((t - tt) / 2.6); if (pr <= 0) return null;
    const n = Math.max(2, Math.floor(N * pr)); const pts = ser[ano].slice(0, n).map((v, i) => [X(i), Y(v)]);
    const end = pts[pts.length - 1];
    return <g key={ano}><path d={'M' + pts.map((q) => q.join(',')).join(' L')} fill="none" stroke={cor[ano]} strokeWidth={larg[ano]} strokeLinejoin="round" strokeLinecap="round" />
      {pr > 0.9 && <text x={end[0] + 18} y={end[1] + (ano == 1982 ? 34 : ano == 1997 ? -4 : ano == 2015 ? 40 : -6)} fontFamily={ANTON} fontSize={ano == 2026 ? 76 : 54} fill={cor[ano]}>{ano}</text>}</g>; };
  const dia = s.contaDias ? Math.round(eo((t - s.contaDias) / 2.2) * 58) : 0, acima = s.contaDias ? Math.round(eo((t - s.contaDias) / 2.2) * 56) : 0;
  return (<Papel>
    <svg width={1920} height={1080}>
      <rect x={x0 - 30} y={y1 - 40} width={x1 - x0 + 330} height={y0 - y1 + 110} fill="rgba(255,255,255,.35)" stroke={C.navy} strokeOpacity={0.25} strokeWidth={2} />
      {[1, 2, 3].map((v) => <g key={v}><line x1={x0} x2={x1} y1={Y(v)} y2={Y(v)} stroke={C.navy} strokeOpacity={0.15} strokeWidth={2} /><text x={x0 - 14} y={Y(v) + 10} fontFamily={MONO} fontWeight="700" fontSize={26} fill={C.navy} textAnchor="end">+{v}</text></g>)}
      <line x1={x0} x2={x1} y1={Y(0.5)} y2={Y(0.5)} stroke={C.navy} strokeWidth={3} />
      <text x={x0 - 14} y={Y(0.5) + 10} fontFamily={MONO} fontWeight="700" fontSize={26} fill={C.navy} textAnchor="end">+0,5</text>
      <text x={x0} y={y1 - 56} fontFamily={MONO} fontWeight="700" fontSize={28} fill={C.navy}>NIÑO 3.4 · ANOMALIA DIÁRIA (°C) · NOAA OISST</text>
      {[[0, '1 OUT'], [31, '1 NOV'], [57, '27 NOV']].map(([i, l]) => <text key={l} x={X(i)} y={y0 + 46} fontFamily={MONO} fontWeight="700" fontSize={28} fill={C.navy} textAnchor="middle">{l}</text>)}
      <g opacity={cl((t - (s.refT ?? s.t0)) / 0.6)}><line x1={x0} x2={x1} y1={Y(3.29)} y2={Y(3.29)} stroke={C.navy} strokeWidth={4} strokeDasharray="14 10" /><text x={x0 - 14} y={Y(3.29) - 34} fontFamily={MONO} fontWeight="700" fontSize={22} fill={C.navy} textAnchor="end">PICO 2015</text><text x={x0 - 14} y={Y(3.29) + 8} fontFamily={ANTON} fontSize={46} fill={C.navy} textAnchor="end">3,29</text></g>
      {[1982, 1997, 2015, 2026].map(cena)}
      {s.ponto && t > s.ponto && (() => { const i = 53; const pp = eo((t - s.ponto) / 0.5); return <g opacity={pp}><circle cx={X(i)} cy={Y(3.7)} r={26 * pp + 4} fill="none" stroke={C.navy} strokeWidth={6} /><circle cx={X(i)} cy={Y(3.7)} r={10} fill={C.navy} /><text x={X(i) - 24} y={Y(3.7) - 40} fontFamily={ANTON} fontSize={58} fill={C.navy} textAnchor="end">3,7 · 23 NOV</text></g>; })()}
    </svg>
    {s.contaDias && t > s.contaDias && <div style={{ position: 'absolute', right: 60, bottom: 40, fontFamily: ANTON, fontSize: 60, color: C.brasa, background: 'rgba(255,255,255,.7)', padding: '2px 22px' }}>{acima} DE {Math.max(dia, 0)} DIAS ACIMA DO PICO DE 2015</div>}
  </Papel>);
};
const Barras = ({ s, t }) => {
  const v = s.orient === 'v'; const bx = s.box || [200, 190, 1520, 700]; const [X0, Y0, W, H] = bx;
  const n = s.items.length; const gap = 40;
  return (<Papel>
    <div style={{ position: 'absolute', left: X0, top: Y0 - 90, fontFamily: MONO, fontWeight: 700, fontSize: 34, color: C.navy, letterSpacing: 1.5 }}>{s.titulo}</div>
    <svg width={1920} height={1080}>
      {s.ref && <g opacity={cl((t - s.ref.t) / 0.6)}><line x1={v ? X0 : X0 + W * s.ref.val / s.max} x2={v ? X0 + W : X0 + W * s.ref.val / s.max} y1={v ? Y0 + H - H * s.ref.val / s.max : Y0} y2={v ? Y0 + H - H * s.ref.val / s.max : Y0 + H} stroke={C.navy} strokeWidth={4} strokeDasharray="14 10" /><text x={v ? X0 + W + 14 : X0 + W * s.ref.val / s.max + 12} y={v ? Y0 + H - H * s.ref.val / s.max + 9 : Y0 + 30} fontFamily={MONO} fontWeight="700" fontSize={24} fill={C.navy} textAnchor="start">{s.ref.label}</text></g>}
      {s.med && <g opacity={cl((t - s.med.t) / 0.5)}><Medidor x={s.med.x} y={s.med.y} val={s.med.val} t={t} t0={s.med.t} label={s.med.label} sub={s.med.sub} /></g>}
      {!v && s.items.map((it, i) => { const bh = (H - gap * (n - 1)) / n, y = Y0 + i * (bh + gap); return <g key={'tr' + i}><rect x={X0} y={y} width={W * 0.97} height={bh} fill="rgba(31,42,68,.07)" rx={4} /><text x={X0 - 18} y={y + bh / 2 + 14} fontFamily={ANTON} fontSize={56} fill={C.navy} fillOpacity={0.45} textAnchor="end">{it.lab}</text></g>; })}
      {s.items.map((it, i) => { const pr = eo((t - it.t) / 1.1); if (pr <= 0) return null; const val = it.val * pr;
        if (v) { const bw = (W - gap * (n - 1)) / n, x = X0 + i * (bw + gap), h = H * val / s.max; return <g key={i}><rect x={x} y={Y0 + H - h} width={bw} height={h} fill={it.cor} rx={4} /><text x={x + bw / 2} y={Y0 + H - h - 16} fontFamily={ANTON} fontSize={66} fill={it.cor === C.brasa ? C.brasa : C.navy} textAnchor="middle" stroke={C.bp} strokeWidth={12} paintOrder="stroke">{fmt(it.val * pr, 2)}</text><text x={x + bw / 2} y={Y0 + H + 48} fontFamily={MONO} fontWeight="700" fontSize={26} fill={C.navy} textAnchor="middle">{it.lab}</text></g>; }
        const bh = (H - gap * (n - 1)) / n, y = Y0 + i * (bh + gap), w = W * val / s.max; return <g key={i}><text x={X0 - 18} y={y + bh / 2 + 14} fontFamily={ANTON} fontSize={56} fill={C.navy} textAnchor="end">{it.lab}</text><rect x={X0} y={y} width={w} height={bh} fill={it.cor} rx={4} /><text x={X0 + w + 16} y={y + bh / 2 + 22} fontFamily={ANTON} fontSize={74} fill={it.cor === C.brasa ? C.brasa : C.navy}>{fmt(val, 1)}</text></g>; })}
    </svg>
    {s.nota && <div style={{ position: 'absolute', left: X0, bottom: 44, fontFamily: MONO, fontWeight: 500, fontSize: 24, color: C.navy }}>{s.nota}</div>}
  </Papel>);
};
const Medidor = ({ x, y, val, t, t0, label, sub }) => {
  const R = 190, cx = x, cy = y; const p = eo((t - t0) / 1.8); const ang = Math.PI * (1 - (val / 100) * p);
  const ex = cx + R * Math.cos(ang), ey = cy - R * Math.sin(ang);
  return (<g>
    <path d={`M${cx - R},${cy} A${R},${R} 0 0 1 ${cx + R},${cy}`} fill="none" stroke="rgba(31,42,68,.2)" strokeWidth={46} strokeLinecap="round" />
    <path d={`M${cx - R},${cy} A${R},${R} 0 0 1 ${ex},${ey}`} fill="none" stroke={C.brasa} strokeWidth={46} strokeLinecap="round" />
    <text x={cx} y={cy - 20} fontFamily={ANTON} fontSize={110} fill={C.navy} textAnchor="middle">{label}</text>
    <text x={cx} y={cy + 44} fontFamily={MONO} fontWeight="700" fontSize={24} fill={C.navy} textAnchor="middle">{sub}</text>
  </g>);
};
const Reguas = ({ s, t }) => {
  const cards = s.cards; const w = 380, gap = 40, x0 = (1920 - (cards.length * w + (cards.length - 1) * gap)) / 2;
  return (<Papel>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 110, textAlign: 'center', fontFamily: MONO, fontWeight: 700, fontSize: 40, color: C.navy, letterSpacing: 2 }}>{s.titulo}</div>
    {cards.map((c, i) => { const on = t >= c.t; const p = eo((t - c.t) / 0.5); return (
      <div key={i} style={{ position: 'absolute', left: x0 + i * (w + gap), top: 260, width: w, height: 640, background: on ? C.bp : 'rgba(255,255,255,.4)', border: `6px ${on ? 'solid' : 'dashed'} ${c.cinza ? '#9aa1ad' : on ? C.coral : C.navy}`, borderRadius: 14, textAlign: 'center', boxShadow: on ? '0 14px 34px rgba(0,0,0,.25)' : 'none' }}>
        <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 28, color: C.navy, marginTop: 30, letterSpacing: 1.5 }}>RÉGUA {i + 1}</div>
        <div style={{ fontFamily: ANTON, fontSize: 84, color: c.cinza ? '#9aa1ad' : C.navy, marginTop: 10 }}>{c.nome}</div>
        <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 26, color: C.navy, margin: '14px 24px 0', minHeight: 70 }}>{c.sub}</div>
        <div style={{ fontFamily: ANTON, fontSize: 150, color: c.cinza ? '#9aa1ad' : C.brasa, opacity: on ? p : 0.15, marginTop: 24 }}>{c.cinza ? '…' : <Check h={130} />}</div>
        <div style={{ fontFamily: ANTON, fontSize: 56, color: c.cinza ? '#9aa1ad' : C.brasa, opacity: on ? p : 0 }}>{c.res}</div>
      </div>); })}
  </Papel>);
};
const Timeline = ({ s, t }) => {
  const meses = ['DEZ', 'JAN', 'FEV', 'MAR', 'ABR 2027']; const x0 = 200, x1 = 1720, y0 = 700; const X = (i) => x0 + (i / 4) * (x1 - x0);
  const pr = eo((t - s.t0 - 0.5) / 3.0);
  const alt = [0.55, 1.0, 1.0, 0.7, 0.25];   // esquema: força relativa (não é dado numérico)
  const pts = alt.map((a, i) => [X(i), y0 - 300 * a * pr]);
  return (<Papel>
    <svg width={1920} height={1080}>
      <path d={`M${X(0)},${y0} L${pts.map((q) => q.join(',')).join(' L')} L${X(4)},${y0} Z`} fill={C.brasa} fillOpacity={0.85} />
      <path d={`M${pts.map((q) => q.join(',')).join(' L')}`} fill="none" stroke={C.am} strokeWidth={10} strokeLinejoin="round" />
      <line x1={x0} x2={x1} y1={y0} y2={y0} stroke={C.navy} strokeWidth={5} />
      {meses.map((m, i) => <text key={m} x={X(i)} y={y0 + 60} fontFamily={ANTON} fontSize={54} fill={C.navy} textAnchor="middle">{m}</text>)}
      <text x={x0} y={170} fontFamily={MONO} fontWeight="700" fontSize={30} fill={C.navy}>FORÇA DO EL NIÑO · ESQUEMA (NÃO É CURVA DE DADOS)</text>
      <g opacity={cl((t - s.medT) / 0.5)}><Medidor x={1440} y={330} val={79} t={t} t0={s.medT} label="> 79%" sub="FORTE OU MUITO FORTE ATÉ JAN–MAR" /></g>
    </svg>
  </Papel>);
};
const Cartoes = ({ s, t }) => (
  <Papel>
    {s.cards.map((c, i) => { const p = eo((t - c.t) / 0.5); const risca = cl((t - c.risca) / 0.5); return (
      <div key={i} style={{ position: 'absolute', left: 146 + i * 416, top: 250, width: 380, height: 500, background: C.bp, border: `6px solid ${C.navy}`, borderRadius: 12, textAlign: 'center', opacity: p, transform: `translateY(${(1 - p) * 60}px) rotate(${(i - 1.5) * 1.4}deg)`, boxShadow: '0 14px 34px rgba(0,0,0,.25)' }}>
        <div style={{ fontFamily: ANTON, fontSize: 130, color: C.navy, marginTop: 40 }}>{c.ano}</div>
        <div style={{ fontFamily: ANTON, fontSize: 100, color: '#5C6B88', marginTop: 10 }}>{c.val}</div>
        <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 22, color: C.navy, marginTop: 10 }}>PICO OUT–NOV (°C)</div>
        <div style={{ position: 'absolute', left: 20, right: 20, top: 230, height: 14, background: C.coral, transform: `scaleX(${risca}) rotate(-8deg)`, transformOrigin: '0 50%' }} />
      </div>); })}
    {(() => { const p = eo((t - s.t2026) / 0.6); return <div style={{ position: 'absolute', left: 146 + 3 * 416, top: 250, width: 380, height: 500, background: C.bp, border: `8px solid ${C.brasa}`, borderRadius: 12, textAlign: 'center', opacity: p, transform: `translateY(${(1 - p) * 60}px) scale(${0.9 + 0.1 * p})`, boxShadow: '0 14px 34px rgba(228,34,15,.35)' }}>
      <div style={{ fontFamily: ANTON, fontSize: 130, color: C.brasa, marginTop: 40 }}>2026</div>
      <div style={{ fontFamily: ANTON, fontSize: 130, color: C.brasa, marginTop: 4 }}>3,5</div>
      <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 22, color: C.navy, marginTop: 10 }}>MÉDIA DE 27 NOV (°C)</div>
    </div>; })()}
  </Papel>);
const Cartao = ({ s, t }) => (
  <AbsoluteFill style={{ background: `radial-gradient(ellipse at 30% 20%, #2c3d63 0%, ${C.navy} 100%)` }}>
    {s.tipo === 'celular' && (<>
      <div style={{ position: 'absolute', left: 280, top: 110, width: 380, height: 760, background: '#0f1626', border: '10px solid #cdd3df', borderRadius: 54, boxShadow: '0 20px 50px rgba(0,0,0,.6)' }}>
        <div style={{ margin: '90px 26px 0', background: '#fff', borderRadius: 22, padding: '20px 22px', color: '#111', fontFamily: 'Arial, sans-serif', fontWeight: 700, fontSize: 30, opacity: eo((t - s.t0 - 0.5) / 0.5), transform: `translateY(${(1 - eo((t - s.t0 - 0.5) / 0.5)) * -40}px)` }}>⚠ DEFESA CIVIL ALERTA<div style={{ fontWeight: 400, fontSize: 26, marginTop: 8 }}>Chuva intensa na sua região. Procure local seguro.</div></div>
      </div>
      <div style={{ position: 'absolute', left: 760, top: 180, width: 1000 }}>
        <div style={{ fontFamily: ANTON, fontSize: 92, color: C.am, lineHeight: 1.05 }}>ALERTAS DA DEFESA CIVIL</div>
        <div style={{ fontFamily: ANTON, fontSize: 70, color: C.bp, marginTop: 30, opacity: eo((t - s.t0 - 1.2) / 0.5) }}>SMS COM O SEU CEP PARA <span style={{ color: C.am }}>40199</span></div>
        <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 36, color: C.ci, marginTop: 44, opacity: eo((t - s.t0 - 6.0) / 0.5), letterSpacing: 1.5 }}>AMAZONAS: ACOMPANHE O NÍVEL DOS RIOS</div>
      </div></>)}
    {s.tipo === 'final' && (<>
      <Img src={staticFile('fotos/logo.png')} style={{ position: 'absolute', left: 230, top: 150, width: 360, borderRadius: 180, opacity: eo((t - s.t0) / 0.8) }} />
      <div style={{ position: 'absolute', left: 230, top: 540, fontFamily: ANTON, fontSize: 120, color: C.bp, opacity: eo((t - s.t0 - 0.3) / 0.8) }}>EM RELEVO</div>
      <div style={{ position: 'absolute', left: 230, top: 690, fontFamily: MONO, fontWeight: 700, fontSize: 34, color: C.am, letterSpacing: 2, opacity: eo((t - s.t0 - 0.6) / 0.8), maxWidth: 800 }}>O CLIMA DO BRASIL NO MAPA</div>
      <div style={{ position: 'absolute', right: 150, top: 220, width: 880, border: `8px solid ${C.bp}`, boxShadow: '0 20px 50px rgba(0,0,0,.6)', opacity: eo((t - s.t0 - 0.4) / 0.8) }}>
        <Img src={staticFile('fotos/card002.jpg')} style={{ width: '100%', display: 'block' }} />
        <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 28, color: C.bp, padding: '12px 18px', background: C.navy, letterSpacing: 1 }}>EL NIÑO 2026 · NO CANAL</div>
      </div></>)}
  </AbsoluteFill>);

const Costa = ({ s, t }) => {
  const p = cl((t - s.t0) / (s.t1 - s.t0)); const z = s.z[0] + (s.z[1] - s.z[0]) * sm(p);
  return <AbsoluteFill style={{ background: '#9bc3ea', overflow: 'hidden' }}><Img src={staticFile('m8/costa.jpg')} style={{ position: 'absolute', left: '50%', top: '50%', width: 2112, height: 1188, transform: `translate(calc(-50% + ${(s.pan?.[0] ?? 0) * (p - 0.5)}px), calc(-50% + ${(s.pan?.[1] ?? 0) * (p - 0.5)}px)) scale(${z})` }} />
    <Setas itens={s.setas || []} t={t} t0={s.setasT ?? s.t0} /></AbsoluteFill>;
};

const CENAS = { pac: CenaPac, br: CenaBr, esc: CenaEsc, foto: CenaFoto, curvas: Curvas, barras: Barras, reguas: Reguas, timeline: Timeline, cartoes: Cartoes, cartao: Cartao, costa: Costa };

export const Video8 = () => {
  useRecursos();
  const frame = useCurrentFrame(); const { fps } = useVideoConfig(); const t = frame / fps;
  const cena = cues.cenas.find((c) => t >= c.t0 && t < c.t1) || cues.cenas[cues.cenas.length - 1];
  const Comp = CENAS[cena.kind]; const dentro = 1;   // corte seco: o fade-in escuro reprovava na conferência SSIM (quadro 5115, como o fade final do 006)
  return (
    <AbsoluteFill style={{ background: '#000' }}>
      <AbsoluteFill style={{ opacity: dentro }}>{Comp ? <Comp s={cena} t={t} /> : null}</AbsoluteFill>
      {(cena.painel || []).map((p, i) => <PainelBarras key={'p' + i} p={p} t={t} />)}
      {cues.hud.filter((h) => t >= h.t0 - 0.01 && t <= h.t1 + 0.5).map((h, i) => <Hud key={i} it={h} t={t} />)}
    </AbsoluteFill>);
};

const PainelBarras = ({ p, t }) => {
  const a = fadeIO(t, p.t0, p.t1, 0.4, 0.4); if (a <= 0) return null; const n = p.items.length;
  return (<div style={{ position: 'absolute', right: 56, top: 150, width: 640, background: 'rgba(251,248,241,.96)', border: `6px solid ${C.navy}`, borderRadius: 12, padding: '22px 30px', opacity: a, boxShadow: '0 14px 34px rgba(0,0,0,.4)' }}>
    <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 26, color: C.navy, marginBottom: 14 }}>{p.titulo}</div>
    {p.items.map((it, i) => { const pr = eo((t - it.t) / 1.0); return (<div key={i} style={{ display: 'flex', alignItems: 'center', margin: '12px 0' }}>
      <div style={{ width: 110, fontFamily: ANTON, fontSize: 48, color: C.navy }}>{it.lab}</div>
      <div style={{ height: 52, width: 380 * (it.val / p.max) * pr, background: it.cor, borderRadius: 4 }} />
      <div style={{ marginLeft: 14, fontFamily: ANTON, fontSize: 54, color: it.cor === C.brasa ? C.brasa : C.navy, opacity: pr }}>{fmt(it.val, 1)}</div></div>); })}
  </div>);
};
