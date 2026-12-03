// Em Relevo 009 (02/12/2026): motor 2D data-driven (base do Video8). Cenas, câmeras e HUD vêm de shared/cues9.json (shared/cenas9.py). Zero IA.
import React, { useLayoutEffect, useRef, useState } from 'react';
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig, delayRender, continueRender } from 'remotion';
import cues from '../../shared/cues9.json';
import geo from '../public/m9/geo.json';
import focos26 from '../public/m9/focos-2026.json';
import focosRef from '../public/m9/focos-ref.json';
const C = { coral: '#E8505B', navy: '#1F2A44', papel: '#E9DCC3', bp: '#FBF8F1', tinta: '#2B2622', am: '#FFD23F', ci: '#3FD8FF', brasa: '#E4220F', laranja: '#FF8A1E', azul: '#2F7FD8' };
const ANTON = 'Anton, Impact, sans-serif', MONO = 'PlexMono, monospace', SERIF = 'Playfair, serif';
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const sm = (p) => { p = cl(p); return p * p * (3 - 2 * p); };
const eo = (p) => 1 - Math.pow(1 - cl(p), 3);
const fadeIO = (t, t0, t1, fi = 0.3, fo = 0.3) => cl((t - t0) / fi) * cl((t1 - t) / fo);
const Check = ({ h = 80, cor = 'currentColor' }) => <svg width={h} height={h} viewBox="0 0 24 24" style={{ verticalAlign: '-0.12em' }}><path d="M3 13 L9 19 L21 5" fill="none" stroke={cor} strokeWidth="4.5" strokeLinecap="round" strokeLinejoin="round" /></svg>;
const Txt = ({ s: tx, h }) => String(tx).split('✓').flatMap((x, i, a) => i < a.length - 1 ? [x, <Check key={i} h={h * 0.8} />] : [x]);
const fmt = (v, d = 1) => v.toFixed(d).replace('.', ',');
const IMGS = ['br', 'pac_base', 'pac_anom', 'rio-jun', 'rio-nov', 's2-nov-inset', 'br-n', 'lavrado-bg', 'landsat-rr', 'modis-0101', 'modis-pa', 's2-wide', 's3-rr', 'marco-zero', 'lavrado', 'imerg-NORTE', 'imerg-AM'].map((n) => 'm9/' + n + (n.startsWith('imerg') ? '.png' : '.jpg')).concat(['fotos/card002.jpg', 'fotos/logo.png']);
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
// detalhe do Norte (ajuste 03/12): mesma camada do br.jpg a 240 px/grau, lon -67..-45, lat 6..-4,5 (zoom até 1,9 sem passar de 1,3× de ampliação)
const BRN = { x: (-67 + 76) * 120, y: 0, w: 22 * 120, h: 10.5 * 120 };
const IM = {
  NORTE: { px: 0.0140625, x0: -74.49296875, y0: 5.5929698709, e: 0.0140602582, w: 2048, h: 1394, src: 'm9/imerg-NORTE.png' },
  AM: { px: 0.0087890625, x0: -73.9956054688, y0: 2.4956047820, e: 0.008790436, w: 2048, h: 1422, src: 'm9/imerg-AM.png' },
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
        <div style={{ fontFamily: ANTON, fontSize: it.size || 104, color: it.cor || C.am, lineHeight: 1 }}>{(it.dec ?? 1) === 0 ? String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g, '.') : fmt(v, it.dec ?? 1)}<span style={{ fontSize: (it.size || 104) * 0.4 }}> {it.un}</span></div>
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
    case 'medidor': return <div style={{ ...base, left: it.x - 250, top: it.y - 270, width: 500, height: 360, background: 'rgba(251,248,241,.96)', border: `5px solid ${C.navy}`, borderRadius: 12, boxShadow: '0 10px 30px rgba(0,0,0,.45)' }}><svg width={500} height={360}><Medidor x={250} y={250} val={it.val} t={t} t0={it.t0} label={it.label} sub={it.sub} /></svg></div>;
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
  <MapaCam base={`m9/${s.base}.jpg`} w={PAC.w} h={PAC.h} K={s.K.map((k) => { const [x, y] = P(k.lon, k.lat); return { t: k.t, x, y, z: k.z }; })} t0={s.t0} t={t}>
    {(c) => <OverPac ov={s.ov || []} t={t} c={c} />}
  </MapaCam>);

const CenaFoto = ({ s, t }) => {
  const p = cl((t - s.t0) / Math.max(0.01, s.t1 - s.t0)); const z = s.z[0] + (s.z[1] - s.z[0]) * sm(p);
  const ox = (s.pan?.[0] ?? 0) * (p - 0.5), oy = (s.pan?.[1] ?? 0) * (p - 0.5);
  if (s.caixa) return <AbsoluteFill style={{ background: '#000', overflow: 'hidden' }}><Img src={staticFile(s.bg)} style={{ position: 'absolute', left: 0, top: 0, width: 1920, height: 1080 }} /><Img src={staticFile(s.src)} style={{ position: 'absolute', left: '50%', top: '50%', width: s.caixa, transform: `translate(calc(-50% + ${ox}px), calc(-50% + ${oy}px)) scale(${z})`, boxShadow: '0 14px 40px rgba(0,0,0,.6)' }} /></AbsoluteFill>;
  return <AbsoluteFill style={{ background: '#000', overflow: 'hidden' }}><Img src={staticFile(s.src)} style={{ position: 'absolute', left: '50%', top: '50%', width: s.w || 1920, height: s.h || 'auto', minHeight: s.h ? undefined : 1080, objectFit: 'cover', transform: `translate(calc(-50% + ${ox}px), calc(-50% + ${oy}px)) scale(${z})`, filter: s.filter, transformOrigin: s.ori || '50% 50%' }} /></AbsoluteFill>;
};

// ---------------------------------------------------------------- cenas de documento (papel)
const Papel = ({ children }) => <AbsoluteFill style={{ background: `radial-gradient(ellipse at 30% 20%, ${C.bp} 0%, ${C.papel} 100%)` }}>{children}</AbsoluteFill>;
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
// ---------------------------------------------------------------- focos (canvas, em coordenadas de tela)
const FocosCanvas = ({ layers, t, c }) => {
  const ref = useRef(null);
  useLayoutEffect(() => {
    const cv = ref.current; if (!cv) return; const g = cv.getContext('2d'); g.clearRect(0, 0, 1920, 1080);
    const sx = (lon) => 960 + (B(lon, 0)[0] - c.x) * c.z, sy = (lat) => 540 + (B(0, lat)[1] - c.y) * c.z;
    layers.forEach((L) => {
      const a = fadeIO(t, L.t0, L.t1 ?? 1e9, L.fi ?? 0.5, L.fo ?? 0.5); if (a <= 0) return;
      const pts = L.src === 'ref' ? focosRef[L.m] : focos26[L.m]; if (!pts) return;
      const k = L.fall ? eo((t - L.t0) / L.fall) : 1;
      const r0 = Math.max(2.0, Math.min(10, 1.2 + 3.6 * c.z)) * (L.tam ?? 1);
      const lim = L.linha ?? null;   // cinza abaixo da linha (lat <= linha)
      for (let pass = 0; pass < 2; pass++) {
        for (let i = 0; i < pts.length; i++) {
          const p = pts[i]; if (((i * 0.6180339) % 1) > k) continue;
          const ref = L.src === 'ref'; const x = sx(p[0] + (ref ? ((i * 0.7548) % 1 - 0.5) * 0.25 : 0)), y = sy(p[1] + (ref ? ((i * 0.5698) % 1 - 0.5) * 0.25 : 0)); if (x < -20 || x > 1940 || y < -20 || y > 1100) continue;
          const cinza = lim !== null && p[1] <= lim; const rr = r0 * (L.src === 'ref' ? 0.45 + Math.min(p[2], 3) * 0.3 : 1);
          if (cinza) { if (pass === 1) { g.fillStyle = `rgba(190,190,190,${0.8 * a * (L.opc ?? 1)})`; g.beginPath(); g.arc(x, y, rr * 0.85, 0, 6.2832); g.fill(); } continue; }
          const fant = L.fantasma;
          if (pass === 0) { g.fillStyle = fant ? 'rgba(200,200,200,0.0)' : `rgba(255,70,0,${0.16 * a})`; if (!fant) { g.beginPath(); g.arc(x, y, rr * 2.7, 0, 6.2832); g.fill(); } }
          else { g.fillStyle = fant ? `rgba(215,215,215,${0.55 * a})` : `rgba(255,${150 + (i % 5) * 12},40,${0.95 * a * (L.opc ?? 1)})`; g.beginPath(); g.arc(x, y, rr, 0, 6.2832); g.fill(); }
        }
      }
    });
  });
  return <canvas ref={ref} width={1920} height={1080} style={{ position: 'absolute', left: 0, top: 0, pointerEvents: 'none' }} />;
};

const CenaBr9 = ({ s, t }) => {
  const K = s.K.map((k) => { const [x, y] = B(k.lon, k.lat); return { t: k.t, x, y, z: k.z }; });
  const c = clampCam(camAt(K, t - s.t0), BR.w, BR.h);
  return (
    <AbsoluteFill style={{ background: '#0c2347', overflow: 'hidden' }}>
      <div style={{ position: 'absolute', left: 0, top: 0, width: BR.w, height: BR.h, transformOrigin: '0 0', transform: `translate(${960 - c.x * c.z}px, ${540 - c.y * c.z}px) scale(${c.z})` }}>
        <Img src={staticFile('m9/br.jpg')} style={{ width: BR.w, height: BR.h, filter: s.filter ?? 'brightness(1.55) saturate(1.3) contrast(1.05)' }} />
        <Img src={staticFile('m9/br-n.jpg')} style={{ position: 'absolute', left: BRN.x, top: BRN.y, width: BRN.w, height: BRN.h, filter: s.filter ?? 'brightness(1.55) saturate(1.3) contrast(1.05)' }} />
        {(s.imerg || []).map((m, i) => { const o = fadeIO(t, m.t0, m.t1 ?? 1e9, m.fi ?? 0.8, 0.5); return o > 0 ? <div key={i} style={{ opacity: o }}>{imerg(m.k, m.op ?? 0.8)}</div> : null; })}
        {svgW(BR.w, BR.h, <>
          {(s.ufs || []).map((u, i) => { const o = fadeIO(t, u.t0, u.t1 ?? 1e9, 0.6, 0.5); if (o <= 0) return null; return ufPolys(u.uf).map((r, j) => <path key={i + '-' + j} d={caminho(r.map(([lo, la]) => B(lo, la)))} fill={u.fill || 'none'} fillOpacity={u.fo ?? 0.25} stroke={u.cor || '#fff'} strokeWidth={(u.w || 3.5) / c.z} strokeDasharray={u.tr ? `${14 / c.z} ${10 / c.z}` : undefined} strokeLinejoin="round" opacity={o} />); })}
          {s.brasil && geo.brasil.map((r, j) => <path key={'b' + j} d={caminho(r.map(([lo, la]) => B(lo, la)))} fill="none" stroke="#fff" strokeOpacity={0.6} strokeWidth={2.5 / c.z} strokeLinejoin="round" />)}
          {(s.manchas || []).map((m, i) => { const o = fadeIO(t, m.t0, m.t1 ?? 1e9, 0.8, 0.6); if (o <= 0) return null; const [x, y] = B(m.lon, m.lat); return <ellipse key={i} cx={x} cy={y} rx={m.rx * 120} ry={m.ry * 120} fill={m.cor || C.laranja} fillOpacity={0.4 * o} stroke={m.cor || C.laranja} strokeWidth={5 / c.z} strokeOpacity={o} strokeDasharray={`${18 / c.z} ${12 / c.z}`} transform={`rotate(${m.rot || 0} ${x} ${y})`} />; })}
        </>)}
      </div>
      <FocosCanvas layers={s.focos || []} t={t} c={c} />
      <div style={{ position: 'absolute', left: 0, top: 0, width: BR.w, height: BR.h, transformOrigin: '0 0', transform: `translate(${960 - c.x * c.z}px, ${540 - c.y * c.z}px) scale(${c.z})` }}>
        {svgW(BR.w, BR.h, <>
          {(s.linhas || []).map((l, i) => { const o = fadeIO(t, l.t0, l.t1 ?? 1e9, 0.6, 0.5); if (o <= 0) return null; const y = B(0, l.lat)[1], k = 1 / c.z; const pr = eo((t - l.t0) / 1.0);
            return <g key={i} opacity={o}><line x1={B(-75, 0)[0]} x2={B(-75, 0)[0] + (B(-34, 0)[0] - B(-75, 0)[0]) * pr} y1={y} y2={y} stroke={l.cor || '#fff'} strokeWidth={(l.w || 5) * k} strokeDasharray={`${26 * k} ${16 * k}`} />
              <text x={c.x - 900 / c.z} y={((y - c.y) * c.z + 540 < 110) ? y + 52 * k : y - 14 * k} fontFamily={ANTON} fontSize={(l.size || 46) * k} fill={l.cor || '#fff'} stroke="#14203a" strokeWidth={7 * k} paintOrder="stroke">{l.text}</text></g>; })}
          {(s.pinos || []).map((p, i) => { const o = fadeIO(t, p.t0, p.t1 ?? 1e9, 0.5, 0.4); if (o <= 0) return null; const [x, y] = B(p.lon, p.lat); const k = 1 / c.z; return <g key={i} opacity={o}><circle cx={x} cy={y} r={26 * k * (1 + 0.15 * Math.sin(t * 5))} fill="none" stroke="#fff" strokeWidth={6 * k} /><circle cx={x} cy={y} r={10 * k} fill={C.coral} stroke="#fff" strokeWidth={3 * k} />{p.text && <rect x={x + 30 * k} y={y - 30 * k} width={p.text.length * 33 * k + 20 * k} height={62 * k} fill="rgba(20,28,48,.88)" rx={6 * k} />}{p.text && <text x={x + 40 * k} y={y + 16 * k} fontFamily={ANTON} fontSize={56 * k} fill="#fff" stroke="#14203a" strokeWidth={9 * k} paintOrder="stroke">{p.text}</text>}</g>; })}
          {(s.rot || []).map((o, i) => { const a = fadeIO(t, o.t0, o.t1 ?? 1e9, 0.4, 0.4); if (a <= 0) return null; const [x, y] = B(o.lon, o.lat); const k = 1 / c.z; return <text key={i} x={x} y={y} fontFamily={ANTON} fontSize={(o.size || 46) * k} fill={o.cor || '#fff'} stroke="#14203a" strokeWidth={7 * k} paintOrder="stroke" opacity={a} textAnchor={o.anc || 'middle'}>{o.text}</text>; })}
          {(s.setas || []).map((a, i) => { const o = fadeIO(t, a.t0, a.t1 ?? 1e9, 0.6, 0.5); if (o <= 0) return null; const [x, y] = B(a.lon, a.lat); const k = 1 / c.z; const p = eo((t - a.t0) / 1.6); const L2 = a.len * k * p; const ang = a.ang * Math.PI / 180; const ex = x + L2 * Math.cos(ang), ey = y + L2 * Math.sin(ang); const Hh = 46 * k;
            return <g key={i} opacity={o} stroke={a.cor || '#fff'} strokeWidth={(a.w || 12) * k} strokeLinecap="round" fill="none" strokeDasharray={a.tr ? `${22 * k} ${16 * k}` : undefined}><path d={`M${x},${y} L${ex},${ey}`} /><path strokeDasharray="none" d={`M${ex - Hh * Math.cos(ang - 0.5)},${ey - Hh * Math.sin(ang - 0.5)} L${ex},${ey} L${ex - Hh * Math.cos(ang + 0.5)},${ey - Hh * Math.sin(ang + 0.5)}`} /></g>; })}
        </>)}
      </div>
    </AbsoluteFill>);
};

// ---------------------------------------------------------------- tela dividida (rio Branco junho × novembro)
const CenaSplit = ({ s, t }) => {
  const p = (t - s.t0) / Math.max(0.1, s.t1 - s.t0); const x = 960 + 420 * Math.sin(p * Math.PI * 1.15 - 0.35) * 0.9;
  const im = (src, extra) => <Img src={staticFile(src)} style={{ position: 'absolute', left: 0, top: 0, width: 1920, height: 1080, objectFit: 'cover', ...extra }} />;
  return (<AbsoluteFill style={{ background: '#000', overflow: 'hidden' }}>
    <AbsoluteFill style={{ transform: `scale(${1.02 + 0.04 * p})` }}>{im(s.b)}<AbsoluteFill style={{ clipPath: `inset(0 ${1920 - x}px 0 0)` }}>{im(s.a)}</AbsoluteFill></AbsoluteFill>
    <div style={{ position: 'absolute', left: x - 5, top: 0, width: 10, height: 1080, background: C.bp, boxShadow: '0 0 18px rgba(0,0,0,.6)' }} />
    <div style={{ position: 'absolute', left: 60, top: 60, background: C.navy, color: C.bp, fontFamily: ANTON, fontSize: 76, padding: '4px 30px', letterSpacing: 3 }}>JUNHO</div>
    <div style={{ position: 'absolute', right: 60, top: 60, background: C.coral, color: C.bp, fontFamily: ANTON, fontSize: 76, padding: '4px 30px', letterSpacing: 3 }}>NOVEMBRO</div>
  </AbsoluteFill>);
};

// ---------------------------------------------------------------- colunas (papel)
const Colunas = ({ s, t }) => (
  <Papel>
    {s.titulo && <div style={{ position: 'absolute', left: 90, top: 56, fontFamily: MONO, fontWeight: 700, fontSize: 34, color: C.navy, letterSpacing: 1.5 }}>{s.titulo}</div>}
    <svg width={1920} height={1080}>
      {s.paineis.map((pn, k) => {
        const n = pn.items.length, gap = pn.gap ?? 10, bw = (pn.w - gap * (n - 1)) / n; const Y = (v) => pn.y + pn.h - pn.h * v / pn.max;
        return (<g key={k}>
          {pn.titulo && <text x={pn.x} y={pn.y - 30} fontFamily={MONO} fontWeight="700" fontSize={pn.tsize || 30} fill={C.navy}>{pn.titulo}</text>}
          <line x1={pn.x - 10} x2={pn.x + pn.w + 10} y1={pn.y + pn.h} y2={pn.y + pn.h} stroke={C.navy} strokeWidth={4} />
          {pn.ref && <g opacity={cl((t - pn.ref.t) / 0.6)}><line x1={pn.x} x2={pn.x + pn.w} y1={Y(pn.ref.val)} y2={Y(pn.ref.val)} stroke={C.navy} strokeWidth={4} strokeDasharray="14 10" /><text x={pn.x + 8} y={Y(pn.ref.val) - 12} fontFamily={MONO} fontWeight="700" fontSize={26} fill={C.navy}>{pn.ref.label}</text></g>}
          {pn.items.map((it, i) => { const pr = eo((t - (pn.t0 ?? 0) - (it.t ?? i * 0.07)) / 0.9); if (pr <= 0) return null; const h = pn.h * it.val / pn.max * pr, x = pn.x + i * (bw + gap);
            return (<g key={i}><rect x={x} y={pn.y + pn.h - h} width={bw} height={h} fill={it.cor || '#7C899E'} rx={3} />
              {it.rot !== undefined && <text x={x + bw / 2} y={pn.y + pn.h - h - 14} fontFamily={ANTON} fontSize={it.big || 60} fill={it.cor === C.brasa ? C.brasa : C.navy} textAnchor="middle" stroke={C.bp} strokeWidth={8} paintOrder="stroke" opacity={pr}>{it.rot}</text>}
              {it.lab && <text x={x + bw / 2} y={pn.y + pn.h + 40} fontFamily={MONO} fontWeight="700" fontSize={pn.lsize || 26} fill={C.navy} textAnchor="middle">{it.lab}</text>}</g>); })}
        </g>);
      })}
    </svg>
    {(s.notas || []).map((n, i) => <div key={i} style={{ position: 'absolute', left: n.x, top: n.y, fontFamily: MONO, fontWeight: 700, fontSize: n.size || 28, color: C.navy, opacity: cl((t - n.t) / 0.5), maxWidth: n.maxw || 900 }}>{n.text}</div>)}
  </Papel>);

const CartaoFinal = ({ s, t }) => (
  <AbsoluteFill style={{ background: `radial-gradient(ellipse at 30% 20%, #2c3d63 0%, ${C.navy} 100%)` }}>
    <Img src={staticFile('fotos/logo.png')} style={{ position: 'absolute', left: 230, top: 150, width: 360, borderRadius: 180, opacity: eo((t - s.t0) / 0.8) }} />
    <div style={{ position: 'absolute', left: 230, top: 540, fontFamily: ANTON, fontSize: 120, color: C.bp, opacity: eo((t - s.t0 - 0.3) / 0.8) }}>EM RELEVO</div>
    <div style={{ position: 'absolute', left: 230, top: 690, fontFamily: MONO, fontWeight: 700, fontSize: 34, color: C.am, letterSpacing: 2, opacity: eo((t - s.t0 - 0.6) / 0.8), maxWidth: 800 }}>O CLIMA DO BRASIL NO MAPA</div>
    <div style={{ position: 'absolute', right: 150, top: 220, width: 880, border: `8px solid ${C.bp}`, boxShadow: '0 20px 50px rgba(0,0,0,.6)', opacity: eo((t - s.t0 - 0.4) / 0.8) }}>
      <Img src={staticFile('fotos/card002.jpg')} style={{ width: '100%', display: 'block' }} />
      <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 28, color: C.bp, padding: '12px 18px', background: C.navy, letterSpacing: 1 }}>EL NIÑO 2026 · NO CANAL</div>
    </div>
  </AbsoluteFill>);

const CENAS = { pac: CenaPac, br: CenaBr9, foto: CenaFoto, split: CenaSplit, colunas: Colunas, final: CartaoFinal };

export const Video9 = () => {
  useRecursos();
  const frame = useCurrentFrame(); const { fps } = useVideoConfig(); const t = frame / fps;
  const cena = cues.cenas.find((c) => t >= c.t0 && t < c.t1) || cues.cenas[cues.cenas.length - 1];
  const Comp = CENAS[cena.kind];
  return (
    <AbsoluteFill style={{ background: '#000' }}>
      <AbsoluteFill>{Comp ? <Comp s={cena} t={t} /> : null}</AbsoluteFill>
      {cues.hud.filter((h) => t >= h.t0 - 0.01 && t <= h.t1 + 0.5).map((h, i) => <Hud key={i} it={h} t={t} />)}
    </AbsoluteFill>);
};
