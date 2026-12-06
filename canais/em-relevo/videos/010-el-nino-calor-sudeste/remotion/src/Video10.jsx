// Em Relevo 010 (05/12/2026): motor 2D data-driven (base do Video9). Cenas e HUD vêm de shared/cues10.json (shared/cenas10.py). Zero IA.
import React, { useLayoutEffect, useState } from 'react';
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig, delayRender, continueRender } from 'remotion';
import cues from '../../shared/cues10.json';
import geo from '../public/m10/geo.json';
import serie from '../../dados/series-010.json';
const C = { coral: '#E8505B', navy: '#1F2A44', papel: '#E9DCC3', bp: '#FBF8F1', tinta: '#2B2622', am: '#FFD23F', ci: '#3FD8FF', brasa: '#E4220F', laranja: '#FF8A1E', azul: '#2F7FD8', cinza: '#7C899E' };
const ANTON = 'Anton, Impact, sans-serif', MONO = 'PlexMono, monospace';
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const sm = (p) => { p = cl(p); return p * p * (3 - 2 * p); };
const eo = (p) => 1 - Math.pow(1 - cl(p), 3);
const fadeIO = (t, t0, t1, fi = 0.3, fo = 0.3) => cl((t - t0) / fi) * cl((t1 - t) / fo);
const fmt = (v, d = 1) => v.toFixed(d).replace('.', ',');
const IMGS = ['m10/br.jpg', 'm10/cpc-son2026.png', 'm10/cpc-nov2026.png', 'm10/cpc-son2023.png', 'm10/cpc-son2015.png', 'm10/linha-son2026.png', 'm10/linha-son2023.png', 'm10/linha-son2015.png', 'm10/imerg-2026.png', 'm10/imerg-2023.png',
  'fotos/pzzb5237.jpg', 'fotos/pzzb5391.jpg', 'fotos/int8789.jpg', 'fotos/int8926.jpg', 'fotos/int9067.jpg', 'fotos/c0-ondadecal.jpg', 'fotos/card008.jpg', 'fotos/logo.png', 'fotos/goesbr336.jpg', 'fotos/goesbr337.jpg']
  .concat(['330', '331', '332', '333', '334', '335', '336', '337', '338', '339'].map((n) => `fotos/goes${n}.jpg`));
const FONTES = [['Anton', 'Anton-Regular.ttf', '400', 'normal'], ['PlexMono', 'IBMPlexMono-Medium.ttf', '500', 'normal'], ['PlexMono', 'IBMPlexMono-Bold.ttf', '700', 'normal'], ['Playfair', 'PlayfairDisplay-Italic.ttf', '400 900', 'italic']];
const useRecursos = () => {
  const [h] = useState(() => delayRender('fontes+imagens', { timeoutInMilliseconds: 300000 }));
  useLayoutEffect(() => {
    const pf = Promise.all(FONTES.map(([fam, arq, w, st]) => { const f = new FontFace(fam, `url(${staticFile('fonts/' + arq)})`, { weight: w, style: st }); document.fonts.add(f); return f.load(); }));
    const pi = Promise.all(IMGS.map((s) => new Promise((ok) => { const i = new window.Image(); i.onload = ok; i.onerror = ok; i.src = staticFile(s); })));
    Promise.all([pf, pi]).then(() => continueRender(h));
  }, [h]);
};
const Check = ({ h = 80, cor = 'currentColor' }) => <svg width={h} height={h} viewBox="0 0 24 24" style={{ verticalAlign: '-0.12em' }}><path d="M3 13 L9 19 L21 5" fill="none" stroke={cor} strokeWidth="4.5" strokeLinecap="round" strokeLinejoin="round" /></svg>;
const Txt = ({ s: tx, h }) => String(tx).split('✓').flatMap((x, i, a) => i < a.length - 1 ? [x, <Check key={i} h={h * 0.8} />] : [x]);

// ---------------------------------------------------------------- projeção (mesma do 009: br.jpg 120 px/grau, lon -76..-32, lat 6..-35)
const BR = { w: 5280, h: 4920 };
const B = (lon, lat) => [(lon + 76) * 120, (6 - lat) * 120];
const CPC0 = B(-63, -8), CPC_W = 3180, CPC_H = 2340;
const IM = {
  '2026': { x0: -61.9941406, y0: -8.0058585, px: 0.01171875, e: 0.0117169896, w: 2048, h: 2219, src: 'm10/imerg-2026.png' },
  '2023': { x0: -61.9941406, y0: -8.0058585, px: 0.01171875, e: 0.0117169896, w: 2048, h: 2219, src: 'm10/imerg-2023.png' },
};
const UFC = { PR: '41', RS: '43', SC: '42', SP: '35', MS: '50', MT: '51', TO: '17', GO: '52', MG: '31', RJ: '33', ES: '32', DF: '53', BA: '29' };
const TODAS = Object.values(UFC);
const caminho = (pts) => 'M' + pts.map((q) => q.join(',')).join(' L') + ' Z';
const camAt = (K, t) => {
  if (t <= K[0].t) return K[0];
  for (let i = 1; i < K.length; i++) if (t <= K[i].t) { const a = K[i - 1], b = K[i], p = sm((t - a.t) / Math.max(0.001, b.t - a.t)); return { x: a.x + (b.x - a.x) * p, y: a.y + (b.y - a.y) * p, z: a.z * Math.pow(b.z / a.z, p) }; }
  return K[K.length - 1];
};
const clampCam = (c, w, h, VW, VH) => ({ x: w * c.z >= VW ? cl(c.x, VW / 2 / c.z, w - VW / 2 / c.z) : w / 2, y: h * c.z >= VH ? cl(c.y, VH / 2 / c.z, h - VH / 2 / c.z) : h / 2, z: c.z });

// ---------------------------------------------------------------- HUD
const Hud = ({ it, t }) => {
  const a = fadeIO(t, it.t0, it.t1, it.fi ?? 0.3, it.fo ?? 0.3); if (a <= 0) return null;
  const p = eo((t - it.t0) / 0.5);
  const base = { position: 'absolute', opacity: a };
  switch (it.k) {
    case 'aba': return <div style={{ ...base, left: 56, top: 48, background: C.coral, color: C.bp, fontFamily: MONO, fontWeight: 700, fontSize: 34, letterSpacing: 2, padding: '12px 26px', transform: `translateX(${(1 - p) * -60}px)`, boxShadow: '0 6px 20px rgba(0,0,0,.35)' }}>{it.text}</div>;
    case 'rotulo': return <div style={{ ...base, left: 56, bottom: 52, background: 'rgba(31,42,68,.88)', color: C.bp, fontFamily: MONO, fontWeight: 500, fontSize: 28, letterSpacing: 1.5, padding: '10px 22px', borderLeft: `8px solid ${C.am}`, maxWidth: 1500 }}>{it.text}</div>;
    case 'selo': return <div style={{ ...base, right: 56, top: 48, maxWidth: 1000, background: 'rgba(251,248,241,.92)', color: C.navy, fontFamily: MONO, fontWeight: 700, fontSize: 24, letterSpacing: 1.5, padding: '8px 18px', borderRadius: 4 }}>{it.text}</div>;
    case 'legenda': return <div style={{ ...base, right: 56, top: it.y ?? 150, background: 'rgba(31,42,68,.9)', color: C.bp, fontFamily: MONO, fontWeight: 700, fontSize: 25, letterSpacing: 1.2, padding: '12px 20px', borderRadius: 6, lineHeight: 1.5 }}>
      {it.itens.map((l, i) => <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 12 }}><span style={{ width: 34, height: 20, background: l.cor, display: 'inline-block', borderRadius: 3 }} />{l.text}</div>)}</div>;
    case 'ficha': return (
      <div style={{ ...base, left: it.x, top: it.y, transform: `translate(-50%,-50%) scale(${0.85 + 0.15 * p})`, background: it.claro ? 'rgba(251,248,241,.96)' : 'rgba(20,28,48,.9)', color: it.claro ? C.navy : C.bp, border: `5px solid ${it.cor || C.am}`, borderRadius: 10, padding: '14px 34px', textAlign: 'center', boxShadow: '0 10px 30px rgba(0,0,0,.4)', maxWidth: Math.min(it.maxw || 900, 2 * (1890 - it.x)) }}>
        <div style={{ fontFamily: ANTON, fontSize: it.size || 112, lineHeight: 1.0, whiteSpace: 'nowrap', color: it.corTexto || it.cor || C.am }}><Txt s={it.big} h={it.size || 112} /></div>
        {it.sub && <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: it.subsize || 25, letterSpacing: 1.5, marginTop: 6 }}>{it.sub}</div>}
      </div>);
    case 'pergunta': return (
      <div style={{ ...base, left: 0, right: 0, bottom: it.y ?? 110, textAlign: 'center', transform: `translateY(${(1 - p) * 40}px)`, whiteSpace: 'pre-line' }}>
        <div style={{ fontFamily: ANTON, fontSize: it.size || 86, lineHeight: 1.05, color: C.bp, textShadow: '0 0 6px #000, 0 4px 18px #000, 4px 4px 0 #14203a', padding: '0 120px' }}>{it.text}</div>
        {it.sub && <div style={{ fontFamily: ANTON, fontSize: 62, color: C.am, marginTop: 8, textShadow: '0 0 6px #000, 0 4px 18px #000' }}>{it.sub}</div>}
      </div>);
    case 'texto': return <div style={{ ...base, left: it.x, top: it.y, transform: 'translate(-50%,-50%)', fontFamily: it.font === 'anton' ? ANTON : MONO, fontWeight: 700, fontSize: it.size || 36, color: it.cor || C.bp, letterSpacing: 1.5, textAlign: 'center', textShadow: '0 0 5px #000, 0 2px 10px #000', maxWidth: it.maxw || 1500, lineHeight: 1.15, background: 'rgba(14,22,42,.62)', padding: '8px 26px', borderRadius: 6 }}>{it.text}</div>;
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
        <Img src={staticFile('fotos/card008.jpg')} style={{ width: '100%', display: 'block' }} />
        <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 22, color: C.bp, padding: '8px 14px', letterSpacing: 1 }}>{it.text || 'VÍDEO 008 · O PACÍFICO · NO CANAL'}</div>
      </div>);
    case 'botao': {
      const press = cl((t - it.t0 - 1.2) / 0.15) * cl((it.t0 + 1.6 - t) / 0.15 + 1);
      return <div style={{ ...base, right: 80, top: 70, background: '#E63946', color: '#fff', fontFamily: 'Arial, sans-serif', fontWeight: 800, fontSize: 40, padding: '16px 38px', borderRadius: 40, transform: `scale(${1 - 0.06 * press})`, boxShadow: '0 8px 24px rgba(0,0,0,.45)' }}>▶ INSCREVA-SE</div>;
    }
    case 'medidor': return <div style={{ ...base, left: it.x - 250, top: it.y - 270, width: 500, height: 360, background: 'rgba(251,248,241,.96)', border: `5px solid ${C.navy}`, borderRadius: 12, boxShadow: '0 10px 30px rgba(0,0,0,.45)' }}><svg width={500} height={360}><Medidor x={250} y={250} val={it.val} t={t} t0={it.t0} label={it.label} sub={it.sub} /></svg></div>;
    case 'termometro': {
      const v = it.de + (it.para - it.de) * eo((t - it.t0) / (it.dur || 1.8)); const f = cl((v - 20) / 25);
      return (<div style={{ ...base, left: it.x, top: it.y, transform: 'translate(-50%,-50%)', display: 'flex', alignItems: 'center', gap: 26, background: 'rgba(20,28,48,.9)', border: `5px solid ${C.brasa}`, borderRadius: 14, padding: '16px 34px', boxShadow: '0 10px 30px rgba(0,0,0,.45)' }}>
        <svg width={64} height={230} viewBox="0 0 64 230"><rect x={22} y={10} width={20} height={170} rx={10} fill="#e9e3d6" /><rect x={22} y={10 + 170 * (1 - f)} width={20} height={170 * f + 6} fill={C.brasa} /><circle cx={32} cy={190} r={28} fill={C.brasa} /></svg>
        <div><div style={{ fontFamily: ANTON, fontSize: it.size || 130, color: C.brasa, lineHeight: 1 }}>{fmt(v, 1)}<span style={{ fontSize: 56 }}> °C</span></div><div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 24, color: C.bp, letterSpacing: 1.5, marginTop: 6, maxWidth: 520 }}>{it.label}</div></div>
      </div>);
    }
    default: return null;
  }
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

// ---------------------------------------------------------------- mapa (br.jpg + camadas CPC/IMERG + linha + UFs + pinos)
const svgW = (w, h, ch) => <svg width={w} height={h} style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }}>{ch}</svg>;
const Mapa = ({ s, t, VW = 1920, VH = 1080, fx = 0.5 }) => {
  const K = s.K.map((k) => { const [x, y] = B(k.lon, k.lat); return { t: k.t, x, y, z: k.z }; });
  const c = clampCam(camAt(K, t - s.t0), BR.w, BR.h, VW, VH); const k = 1 / c.z; const CX = VW * (s.fx ?? fx);
  const filtro = s.filter ?? 'brightness(1.5) saturate(1.25) contrast(1.05)';
  return (
    <div style={{ position: 'relative', width: VW, height: VH, background: '#0c2347', overflow: 'hidden' }}>
      <div style={{ position: 'absolute', left: 0, top: 0, width: BR.w, height: BR.h, transformOrigin: '0 0', transform: `translate(${CX - c.x * c.z}px, ${VH / 2 - c.y * c.z}px) scale(${c.z})` }}>
        <Img src={staticFile('m10/br.jpg')} style={{ width: BR.w, height: BR.h, filter: filtro }} />
        {(s.imerg || []).map((m, i) => { const o = fadeIO(t, m.t0, m.t1 ?? 1e9, m.fi ?? 0.9, m.fo ?? 0.6); if (o <= 0) return null; const g = IM[m.k]; const [l, tp] = B(g.x0 - g.px / 2, g.y0 + g.e / 2);
          return <Img key={i} src={staticFile(g.src)} style={{ position: 'absolute', left: l, top: tp, width: g.w * g.px * 120, height: g.h * g.e * 120, opacity: o * (m.op ?? 0.85) }} />; })}
        {(s.cpc || []).map((m, i) => { const o = fadeIO(t, m.t0, m.t1 ?? 1e9, m.fi ?? 0.9, m.fo ?? 0.6); if (o <= 0) return null; const wp = m.wipe ? eo((t - m.t0) / m.wipe) : 1;
          return <Img key={i} src={staticFile(`m10/cpc-${m.k}.png`)} style={{ position: 'absolute', left: CPC0[0], top: CPC0[1], width: CPC_W, height: CPC_H, opacity: o * (m.op ?? 1), clipPath: `inset(0 ${(1 - wp) * 100}% 0 0)` }} />; })}
        {(s.linha || []).map((m, i) => { const o = fadeIO(t, m.t0, m.t1 ?? 1e9, 0.4, m.fo ?? 0.5); if (o <= 0) return null; const wp = eo((t - m.t0) / (m.draw ?? 2.6)); const pul = 0.75 + 0.25 * Math.sin((t - m.t0) * 5);
          return <Img key={i} src={staticFile(`m10/linha-${m.k}.png`)} style={{ position: 'absolute', left: CPC0[0], top: CPC0[1], width: CPC_W, height: CPC_H, opacity: o * (wp < 1 ? 1 : pul), clipPath: `inset(0 ${(1 - wp) * 100}% 0 0)`, filter: 'drop-shadow(0 0 6px rgba(0,0,0,.7))' }} />; })}
        {svgW(BR.w, BR.h, <>
          {(s.ufs || []).map((u, i) => { const o = fadeIO(t, u.t0, u.t1 ?? 1e9, 0.6, 0.5); if (o <= 0) return null; return (u.codes || [UFC[u.uf]]).map((cd) => (geo.ufs[cd] || []).map((r, j) => <path key={i + '-' + cd + '-' + j} d={caminho(r.map(([lo, la]) => B(lo, la)))} fill={u.fill || 'none'} fillOpacity={u.fo ?? 0.25} stroke={u.cor || '#fff'} strokeWidth={(u.w ?? 3.5) / c.z} strokeDasharray={u.tr ? `${14 / c.z} ${10 / c.z}` : undefined} strokeLinejoin="round" opacity={o} />)); })}
          {s.brasil && geo.brasil.map((r, j) => <path key={'b' + j} d={caminho(r.map(([lo, la]) => B(lo, la)))} fill="none" stroke="#fff" strokeOpacity={0.55} strokeWidth={2.2 / c.z} strokeLinejoin="round" />)}
        </>)}
        {svgW(BR.w, BR.h, <>
          {(s.pinos || []).map((p, i) => { const o = fadeIO(t, p.t0, p.t1 ?? 1e9, 0.5, 0.4); if (o <= 0) return null; const [x, y] = B(p.lon, p.lat); const cor = p.cor || C.coral; const sz = (p.sz ?? 1) * k; const tl = p.text ? p.text.length + (p.val ? p.val.length + 1.5 : 0) : 0;
            return <g key={i} opacity={o}><circle cx={x} cy={y} r={26 * sz * (1 + 0.12 * Math.sin(t * 5))} fill="none" stroke="#fff" strokeWidth={6 * sz} /><circle cx={x} cy={y} r={11 * sz} fill={cor} stroke="#fff" strokeWidth={3 * sz} />
              {p.text && <rect x={x + 30 * sz} y={y - 34 * sz} width={tl * 31 * sz + 24 * sz} height={66 * sz} fill="rgba(20,28,48,.9)" rx={6 * sz} stroke={cor} strokeWidth={4 * sz} />}
              {p.text && <text x={x + 42 * sz} y={y + 16 * sz} fontFamily={ANTON} fontSize={54 * sz} fill="#fff">{p.text}{p.val ? <tspan fill={cor}>{'  ' + p.val}</tspan> : null}</text>}</g>; })}
          {(s.rot || []).map((o, i) => { const a = fadeIO(t, o.t0, o.t1 ?? 1e9, 0.4, 0.4); if (a <= 0) return null; const [x, y] = B(o.lon, o.lat); return <text key={i} x={x} y={y} fontFamily={ANTON} fontSize={(o.size || 46) * k} fill={o.cor || '#fff'} stroke="#14203a" strokeWidth={7 * k} paintOrder="stroke" opacity={a} textAnchor={o.anc || 'middle'}>{o.text}</text>; })}
          {(s.setas || []).map((a, i) => { const o = fadeIO(t, a.t0, a.t1 ?? 1e9, 0.6, 0.5); if (o <= 0) return null; const [x, y] = B(a.lon, a.lat); const p = eo((t - a.t0) / 1.6); const L2 = a.len * k * p; const ang = a.ang * Math.PI / 180; const ex = x + L2 * Math.cos(ang), ey = y + L2 * Math.sin(ang); const Hh = 46 * k;
            return <g key={i} opacity={o} stroke={a.cor || '#fff'} strokeWidth={(a.w || 12) * k} strokeLinecap="round" fill="none" strokeDasharray={a.tr ? `${22 * k} ${16 * k}` : undefined}><path d={`M${x},${y} L${ex},${ey}`} /><path strokeDasharray="none" d={`M${ex - Hh * Math.cos(ang - 0.5)},${ey - Hh * Math.sin(ang - 0.5)} L${ex},${ey} L${ex - Hh * Math.cos(ang + 0.5)},${ey - Hh * Math.sin(ang + 0.5)}`} /></g>; })}
          {(s.regua || []).map((r, i) => { const o = fadeIO(t, r.t0, r.t1 ?? 1e9, 0.5, 0.4); if (o <= 0) return null; const [x0, y0] = B(r.lon0, r.lat0), [x1, y1] = B(r.lon1, r.lat1); const p = eo((t - r.t0) / 1.4); const ex = x0 + (x1 - x0) * p, ey = y0 + (y1 - y0) * p;
            return <g key={i} opacity={o}><line x1={x0} y1={y0} x2={ex} y2={ey} stroke="#fff" strokeWidth={8 * k} strokeDasharray={`${20 * k} ${12 * k}`} /><text x={(x0 + ex) / 2 + 24 * k} y={(y0 + ey) / 2} fontFamily={ANTON} fontSize={64 * k} fill={C.am} stroke="#14203a" strokeWidth={9 * k} paintOrder="stroke">{r.text}</text></g>; })}
        </>)}
      </div>
    </div>);
};
const CenaMapa = ({ s, t }) => <AbsoluteFill><Mapa s={s} t={t} fx={s.fx ?? 0.42} /></AbsoluteFill>;
// vários mapas lado a lado (2023 × 2026; 2015 · 2023 · 2026)
const CenaMapas = ({ s, t }) => (
  <AbsoluteFill style={{ background: C.navy }}>
    {s.paineis.map((pn, i) => (
      <div key={i} style={{ position: 'absolute', left: pn.x, top: pn.y ?? 0, width: pn.w, height: pn.h ?? 1080, overflow: 'hidden', borderRight: i < s.paineis.length - 1 ? `6px solid ${C.bp}` : 'none' }}>
        <Mapa s={{ ...pn, t0: s.t0 }} t={t} VW={pn.w} VH={pn.h ?? 1080} fx={0.5} />
        <div style={{ position: 'absolute', left: 24, top: 24, background: pn.cor || C.coral, color: C.bp, fontFamily: ANTON, fontSize: 70, padding: '2px 26px', letterSpacing: 3, opacity: cl((t - s.t0) / 0.5) }}>{pn.titulo}</div>
        {(pn.barras || []).map((b, j) => { const o = cl((t - b.t) / 0.6); const hh = 300 * cl(b.val / 220) * eo((t - b.t) / 1.0);
          return <div key={j} style={{ position: 'absolute', left: 30 + j * 190, top: 130, width: 170, opacity: o, background: 'rgba(20,28,48,.78)', padding: '8px 8px 10px', borderRadius: 8 }}><div style={{ fontFamily: ANTON, fontSize: 54, color: b.cor === C.azul ? C.ci : C.am, textAlign: 'center' }}>{b.val}%</div><div style={{ height: hh * 0.8, background: b.cor || C.azul, border: `3px solid ${C.bp}` }} /><div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 20, color: C.bp, textAlign: 'center', marginTop: 4 }}>{b.lab}</div></div>; })}
      </div>))}
  </AbsoluteFill>);

// ---------------------------------------------------------------- foto / GOES
const CenaFoto = ({ s, t }) => {
  const p = cl((t - s.t0) / Math.max(0.01, s.t1 - s.t0)); const z = s.z[0] + (s.z[1] - s.z[0]) * sm(p);
  const ox = (s.pan?.[0] ?? 0) * (p - 0.5), oy = (s.pan?.[1] ?? 0) * (p - 0.5);
  if (s.caixa) return <AbsoluteFill style={{ background: '#000', overflow: 'hidden' }}><Img src={staticFile(s.bg || s.src)} style={{ position: 'absolute', left: 0, top: 0, width: 1920, height: 1080, objectFit: 'cover', filter: 'blur(28px) brightness(.6)', transform: 'scale(1.1)' }} /><Img src={staticFile(s.src)} style={{ position: 'absolute', left: '50%', top: '50%', width: s.caixa, transform: `translate(calc(-50% + ${ox}px), calc(-50% + ${oy}px)) scale(${z})`, boxShadow: '0 14px 40px rgba(0,0,0,.6)' }} /></AbsoluteFill>;
  return <AbsoluteFill style={{ background: '#000', overflow: 'hidden' }}><Img src={staticFile(s.src)} style={{ position: 'absolute', left: '50%', top: '50%', width: s.w || 1920, minHeight: 1080, objectFit: 'cover', transform: `translate(calc(-50% + ${ox}px), calc(-50% + ${oy}px)) scale(${z})`, transformOrigin: s.ori || '50% 50%', filter: s.filter }} /></AbsoluteFill>;
};
const CenaGoes = ({ s, t }) => {   // sequência de quadros com fusão; foco (ori) no Centro-Sul
  const n = s.srcs.length; const p = cl((t - s.t0) / Math.max(0.01, s.t1 - s.t0)); const f = p * (n - 1); const i = Math.min(n - 2, Math.floor(f)); const a = n === 1 ? 1 : f - i;
  const z = s.z[0] + (s.z[1] - s.z[0]) * sm(p);
  const im = (src, op) => <Img src={staticFile(src)} style={{ position: 'absolute', left: 0, top: 0, width: 1920, height: 1080, objectFit: 'cover', objectPosition: s.pos || '70% 20%', opacity: op, transform: `scale(${z})`, transformOrigin: s.ori || '65% 20%' }} />;
  return (<AbsoluteFill style={{ background: '#000', overflow: 'hidden' }}>{n === 1 ? im(s.srcs[0], 1) : <>{im(s.srcs[i], 1)}{im(s.srcs[i + 1], a)}</>}
    {s.datas && <div style={{ position: 'absolute', left: 56, top: 48, background: C.navy, color: C.bp, fontFamily: MONO, fontWeight: 700, fontSize: 34, padding: '10px 24px', letterSpacing: 2 }}>{s.datas[Math.min(n - 1, Math.round(f))]}</div>}</AbsoluteFill>);
};

// ---------------------------------------------------------------- papel: grade de 44 verões, colunas, dispersão, cartões
const Papel = ({ children }) => <AbsoluteFill style={{ background: `radial-gradient(ellipse at 30% 20%, ${C.bp} 0%, ${C.papel} 100%)` }}>{children}</AbsoluteFill>;
const ANOS = Array.from({ length: 44 }, (_, i) => String(1982 + i));
const CenaGrade = ({ s, t }) => {
  const x0 = 130, W = 1680, y0 = 200, Hh = 640, max = 35, bw = W / 44; const Y = (v) => y0 + Hh - Hh * v / max;
  const cor = (y) => { let c = C.cinza; for (const d of s.dest || []) if (t >= d.t && d.anos.includes(y)) c = d.cor; return c; };
  return (<Papel>
    <div style={{ position: 'absolute', left: 90, top: 128, fontFamily: MONO, fontWeight: 700, fontSize: 32, color: C.navy, letterSpacing: 1.5 }}>{s.titulo}</div>
    <svg width={1920} height={1080}>
      <line x1={x0 - 10} x2={x0 + W + 10} y1={y0 + Hh} y2={y0 + Hh} stroke={C.navy} strokeWidth={4} />
      <g opacity={s.pronto ? 1 : cl((t - s.t0 - 1.0) / 0.6)}><rect x={x0} y={Y(10)} width={W} height={Y(9) - Y(10)} fill="rgba(31,42,68,.14)" /><line x1={x0} x2={x0 + W} y1={Y(9.5)} y2={Y(9.5)} stroke={C.navy} strokeWidth={3} strokeDasharray="14 10" /><text x={x0 + 10} y={Y(10) - 56} fontFamily={MONO} fontWeight="700" fontSize={26} fill={C.navy}>NORMAL ≈ 9–10 DIAS</text></g>
      {ANOS.map((y, i) => { const v = serie.media_dias[y]; const so = s.solo; const ti = s.t0 + 0.4 + i * 0.045; let pr = s.pronto ? 1 : eo((t - ti) / 0.7); if (so && so.ano === y) pr = eo((t - so.t) / 2.2) * (t >= s.t0 ? 1 : 0); if (pr <= 0) return null; const h = Hh * v / max * pr; const x = x0 + i * bw; const dest = (s.dest || []).some((d) => t >= d.t && d.anos.includes(y));
        return (<g key={y}><rect x={x + 3} y={y0 + Hh - h} width={bw - 6} height={h} fill={cor(y)} rx={2} />
          {(dest || (s.rotulos || []).includes(y)) && <text x={x + bw / 2} y={y0 + Hh + 36} fontFamily={MONO} fontWeight="700" fontSize={21} fill={C.navy} textAnchor="middle" transform={`rotate(-60 ${x + bw / 2} ${y0 + Hh + 36})`}>{y}</text>}
          {dest && <text x={x + bw / 2} y={y0 + Hh - h - 10} fontFamily={ANTON} fontSize={32} fill={C.navy} textAnchor="middle" stroke={C.bp} strokeWidth={6} paintOrder="stroke">{fmt(v, 1)}</text>}</g>); })}
      {[0, 10, 20, 30].map((v) => <text key={v} x={x0 - 22} y={Y(v) + 8} fontFamily={MONO} fontWeight="700" fontSize={22} fill={C.navy} textAnchor="end">{v}</text>)}
    </svg>
    <div style={{ position: 'absolute', left: 90, top: 1000, fontFamily: MONO, fontWeight: 700, fontSize: 24, color: C.navy }}>DIAS DE CALOR FORA DO COMUM POR VERÃO (DEZ–FEV) · MÉDIA DE 7 CAPITAIS</div>
  </Papel>);
};
const Colunas = ({ s, t }) => (
  <Papel>
    {s.titulo && <div style={{ position: 'absolute', left: 90, top: 128, fontFamily: MONO, fontWeight: 700, fontSize: 32, color: C.navy, letterSpacing: 1.5 }}>{s.titulo}</div>}
    <svg width={1920} height={1080}>
      {s.paineis.map((pn, k) => {
        const n = pn.items.length, gap = pn.gap ?? 24, bw = (pn.w - gap * (n - 1)) / n; const Y = (v) => pn.y + pn.h - pn.h * v / pn.max;
        return (<g key={k}>
          {pn.titulo && <text x={pn.x} y={pn.y - 34} fontFamily={MONO} fontWeight="700" fontSize={pn.tsize || 30} fill={C.navy}>{pn.titulo}</text>}
          <line x1={pn.x - 10} x2={pn.x + pn.w + 10} y1={pn.y + pn.h} y2={pn.y + pn.h} stroke={C.navy} strokeWidth={4} />
          {pn.ref && <g opacity={cl((t - pn.ref.t) / 0.6)}><line x1={pn.x} x2={pn.x + pn.w} y1={Y(pn.ref.val)} y2={Y(pn.ref.val)} stroke={C.navy} strokeWidth={4} strokeDasharray="14 10" /><text x={pn.x + 8} y={Y(pn.ref.val) - 12} fontFamily={MONO} fontWeight="700" fontSize={26} fill={C.navy}>{pn.ref.label}</text></g>}
          {pn.items.map((it, i) => { const pr = eo((t - (it.t ?? pn.t0 + i * 0.2)) / 0.9); if (pr <= 0) return null; const h = pn.h * it.val / pn.max * pr, x = pn.x + i * (bw + gap);
            return (<g key={i}><rect x={x} y={pn.y + pn.h - h} width={bw} height={h} fill={it.cor || C.cinza} rx={3} />
              <text x={x + bw / 2} y={pn.y + pn.h - h - 14} fontFamily={ANTON} fontSize={it.big || 64} fill={C.navy} textAnchor="middle" stroke={C.bp} strokeWidth={8} paintOrder="stroke" opacity={pr}>{it.rot}</text>
              {it.lab && <text x={x + bw / 2} y={pn.y + pn.h + 40} fontFamily={MONO} fontWeight="700" fontSize={pn.lsize || 26} fill={C.navy} textAnchor="middle">{it.lab}</text>}</g>); })}
        </g>);
      })}
    </svg>
    {(s.notas || []).map((n, i) => <div key={i} style={{ position: 'absolute', left: n.x, top: n.y, fontFamily: MONO, fontWeight: 700, fontSize: n.size || 28, color: C.navy, opacity: cl((t - n.t) / 0.5), maxWidth: n.maxw || 1200 }}>{n.text}</div>)}
  </Papel>);
const CenaDisp = ({ s, t }) => {   // dispersão: x = chuva (% do normal), y = dias de calor; um ponto por verão de El Niño forte
  const x0 = 220, y0 = 190, W = 1380, Hh = 680; const X = (v) => x0 + W * (v - 50) / 100, Y = (v) => y0 + Hh - Hh * v / 40;
  return (<Papel>
    <div style={{ position: 'absolute', left: 90, top: 128, fontFamily: MONO, fontWeight: 700, fontSize: 32, color: C.navy, letterSpacing: 1.5 }}>{s.titulo}</div>
    <svg width={1920} height={1080}>
      <line x1={x0} x2={x0 + W} y1={y0 + Hh} y2={y0 + Hh} stroke={C.navy} strokeWidth={4} /><line x1={x0} x2={x0} y1={y0} y2={y0 + Hh} stroke={C.navy} strokeWidth={4} />
      <line x1={X(100)} x2={X(100)} y1={y0} y2={y0 + Hh} stroke={C.navy} strokeWidth={3} strokeDasharray="12 10" opacity={0.6} /><text x={X(100) + 10} y={y0 + 30} fontFamily={MONO} fontWeight="700" fontSize={24} fill={C.navy}>CHUVA NORMAL</text>
      <line x1={x0} x2={x0 + W} y1={Y(9.5)} y2={Y(9.5)} stroke={C.navy} strokeWidth={3} strokeDasharray="12 10" opacity={0.6} /><text x={x0 + W - 6} y={Y(9.5) - 10} fontFamily={MONO} fontWeight="700" fontSize={24} fill={C.navy} textAnchor="end">DIAS DE CALOR: NORMAL</text>
      {[60, 80, 100, 120, 140].map((v) => <text key={v} x={X(v)} y={y0 + Hh + 40} fontFamily={MONO} fontWeight="700" fontSize={24} fill={C.navy} textAnchor="middle">{v}%</text>)}
      <text x={x0 + W / 2} y={y0 + Hh + 84} fontFamily={MONO} fontWeight="700" fontSize={26} fill={C.navy} textAnchor="middle">CHUVA DO VERÃO (% DO NORMAL, MÉDIA DAS 7 CAPITAIS)</text>
      {[0, 10, 20, 30, 40].map((v) => <text key={v} x={x0 - 18} y={Y(v) + 8} fontFamily={MONO} fontWeight="700" fontSize={24} fill={C.navy} textAnchor="end">{v}</text>)}
      {s.pontos.map((p, i) => { const pr = eo((t - p.t) / 0.8); if (pr <= 0) return null; const x = X(serie.media_chuva[p.ano]), y = Y(serie.media_dias[p.ano]);
        return <g key={i} opacity={pr}><circle cx={x} cy={y} r={26 * (0.6 + 0.4 * pr)} fill={p.cor} stroke={C.navy} strokeWidth={5} /><text x={x + 40} y={y + 14} fontFamily={ANTON} fontSize={52} fill={C.navy} stroke={C.bp} strokeWidth={8} paintOrder="stroke">{p.ano}</text></g>; })}
    </svg>
    {(s.notas || []).map((n, i) => <div key={i} style={{ position: 'absolute', left: n.x, top: n.y, fontFamily: ANTON, fontSize: n.size || 44, color: n.cor || C.navy, opacity: cl((t - n.t) / 0.6), maxWidth: n.maxw || 600, lineHeight: 1.1 }}>{n.text}</div>)}
  </Papel>);
};
// cartões livres (calendário, citação, painel, setas, loop 1983 × 2024)
const CenaCartoes = ({ s, t }) => (
  <AbsoluteFill style={{ background: s.escuro ? `radial-gradient(ellipse at 30% 20%, #2c3d63 0%, ${C.navy} 100%)` : `radial-gradient(ellipse at 30% 20%, ${C.bp} 0%, ${C.papel} 100%)` }}>
    {s.titulo && <div style={{ position: 'absolute', left: 90, top: 128, fontFamily: MONO, fontWeight: 700, fontSize: 32, color: s.escuro ? C.bp : C.navy, letterSpacing: 1.5 }}>{s.titulo}</div>}
    <svg width={1920} height={1080} style={{ position: 'absolute', left: 0, top: 0 }}>
      {(s.itens || []).filter((i) => i.k === 'seta').map((i, j) => { const p = eo((t - i.t) / 1.0); if (p <= 0) return null; const ex = i.x0 + (i.x1 - i.x0) * p, ey = i.y0 + (i.y1 - i.y0) * p; const ang = Math.atan2(i.y1 - i.y0, i.x1 - i.x0);
        return <g key={j} stroke={i.cor || C.navy} strokeWidth={12} strokeLinecap="round" fill="none"><line x1={i.x0} y1={i.y0} x2={ex} y2={ey} /><path d={`M${ex - 40 * Math.cos(ang - 0.5)},${ey - 40 * Math.sin(ang - 0.5)} L${ex},${ey} L${ex - 40 * Math.cos(ang + 0.5)},${ey - 40 * Math.sin(ang + 0.5)}`} /></g>; })}
    </svg>
    {(s.itens || []).filter((i) => i.k !== 'seta').map((i, j) => {
      const a = eo((t - i.t) / 0.6); if (a <= 0) return null; const mv = i.to ? sm((t - i.tm) / 1.2) : 0; const x = i.x + (i.to ? (i.to[0] - i.x) * mv : 0), y = i.y + (i.to ? (i.to[1] - i.y) * mv : 0);
      const bg = i.fundo || (s.escuro ? 'rgba(251,248,241,.08)' : C.bp);
      return (<div key={j} style={{ position: 'absolute', left: x, top: y, width: i.w, minHeight: i.h, display: 'flex', flexDirection: 'column', justifyContent: 'center', transform: `translate(-50%,-50%) scale(${0.9 + 0.1 * a})`, opacity: a * (i.op ?? 1), background: bg, border: `6px ${i.tr ? 'dashed' : 'solid'} ${i.cor || C.navy}`, borderRadius: 14, padding: '18px 26px', textAlign: 'center', boxShadow: '0 8px 24px rgba(0,0,0,.2)', color: i.corTexto || (s.escuro ? C.bp : C.navy) }}>
        <div style={{ fontFamily: i.font === 'mono' ? MONO : ANTON, fontWeight: i.font === 'mono' ? 700 : 400, fontSize: i.size || 64, lineHeight: 1.05, whiteSpace: 'pre-line' }}>{i.text}</div>
        {i.sub && <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: i.subsize || 26, marginTop: 8, letterSpacing: 1, whiteSpace: 'pre-line' }}>{i.sub}</div>}
      </div>); })}
  </AbsoluteFill>);

const CartaoFinal = ({ s, t }) => (
  <AbsoluteFill style={{ background: `radial-gradient(ellipse at 30% 20%, #2c3d63 0%, ${C.navy} 100%)` }}>
    <Img src={staticFile('fotos/logo.png')} style={{ position: 'absolute', left: 230, top: 150, width: 360, borderRadius: 180, opacity: eo((t - s.t0) / 0.8) }} />
    <div style={{ position: 'absolute', left: 230, top: 540, fontFamily: ANTON, fontSize: 120, color: C.bp, opacity: eo((t - s.t0 - 0.3) / 0.8) }}>EM RELEVO</div>
    <div style={{ position: 'absolute', left: 230, top: 690, fontFamily: MONO, fontWeight: 700, fontSize: 34, color: C.am, letterSpacing: 2, opacity: eo((t - s.t0 - 0.6) / 0.8), maxWidth: 800 }}>O CLIMA DO BRASIL NO MAPA</div>
    <div style={{ position: 'absolute', right: 150, top: 220, width: 880, border: `8px solid ${C.bp}`, boxShadow: '0 20px 50px rgba(0,0,0,.6)', opacity: eo((t - s.t0 - 0.4) / 0.8) }}>
      <Img src={staticFile('fotos/card008.jpg')} style={{ width: '100%', display: 'block' }} />
      <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 28, color: C.bp, padding: '12px 18px', background: C.navy, letterSpacing: 1 }}>O PACÍFICO PASSOU DO LIMITE · NO CANAL</div>
    </div>
  </AbsoluteFill>);

const CENAS = { mapa: CenaMapa, mapas: CenaMapas, foto: CenaFoto, goes: CenaGoes, grade: CenaGrade, colunas: Colunas, disp: CenaDisp, cartoes: CenaCartoes, final: CartaoFinal };

export const Video10 = () => {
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
