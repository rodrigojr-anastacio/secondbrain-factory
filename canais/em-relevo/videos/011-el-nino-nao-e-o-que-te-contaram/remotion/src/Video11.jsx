// Em Relevo 011 (09/12/2026): motor 2D data-driven (base do Video10). Cenas e HUD vêm de shared/cues11.json (shared/cenas11.py). Zero IA.
import React, { useLayoutEffect, useState } from 'react';
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig, delayRender, continueRender } from 'remotion';
import cues from '../../shared/cues11.json';
import geo from '../public/m11/geo.json';
import IMM from '../public/m11/imerg.json';
import serie from '../../dados/series-011.json';
const C = { coral: '#E8505B', navy: '#1F2A44', papel: '#E9DCC3', bp: '#FBF8F1', tinta: '#2B2622', am: '#FFD23F', ci: '#3FD8FF', brasa: '#E4220F', laranja: '#FF8A1E', azul: '#2F7FD8', cinza: '#7C899E', marrom: '#8A5A2B', agua: '#1FA39A' };
const ANTON = 'Anton, Impact, sans-serif', MONO = 'PlexMono, monospace';
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const sm = (p) => { p = cl(p); return p * p * (3 - 2 * p); };
const eo = (p) => 1 - Math.pow(1 - cl(p), 3);
const fadeIO = (t, t0, t1, fi = 0.3, fo = 0.3) => cl((t - t0) / fi) * cl((t1 - t) / fo);
const fmt = (v, d = 1) => v.toFixed(d).replace('.', ',');
const IMGS = ['m11/br.jpg', 'm11/pac_base.jpg', 'm11/pac_como.jpg', 'm11/pac_menos.jpg', 'm11/s2.jpg', 'fotos/pit1.jpg', 'fotos/pit2.jpg', 'fotos/boia2.jpg', 'fotos/boia6.jpg', 'fotos/boia1.jpg', 'fotos/pns1.jpg', 'fotos/logo.png', 'fotos/card008.jpg', 'fotos/card010.jpg']
  .concat(Object.keys(IMM).map((k) => `m11/imerg-${k}.png`));
const FONTES = [['Anton', 'Anton-Regular.ttf', '400', 'normal'], ['PlexMono', 'IBMPlexMono-Medium.ttf', '500', 'normal'], ['PlexMono', 'IBMPlexMono-Bold.ttf', '700', 'normal'], ['Playfair', 'PlayfairDisplay-Italic.ttf', '400 900', 'italic']];
const useRecursos = () => {
  const [h] = useState(() => delayRender('fontes+imagens', { timeoutInMilliseconds: 300000 }));
  useLayoutEffect(() => {
    const pf = Promise.all(FONTES.map(([fam, arq, w, st]) => { const f = new FontFace(fam, `url(${staticFile('fonts/' + arq)})`, { weight: w, style: st }); document.fonts.add(f); return f.load(); }));
    const pi = Promise.all(IMGS.map((s) => new Promise((ok) => { const i = new window.Image(); i.onload = ok; i.onerror = ok; i.src = staticFile(s); })));
    Promise.all([pf, pi]).then(() => continueRender(h));
  }, [h]);
};

// ---------------------------------------------------------------- projeção (br.jpg 120 px/grau, lon -76..-32, lat 6..-35)
const BR = { w: 5280, h: 4920 };
const B = (lon, lat) => [(lon + 76) * 120, (6 - lat) * 120];
const IM = Object.fromEntries(Object.entries(IMM).map(([k, g]) => [k, { ...g, src: `m11/imerg-${k}.png` }]));
const UFC = { PR: '41', RS: '43', SC: '42', SP: '35', AM: '13' };
const caminho = (pts) => 'M' + pts.map((q) => q.join(',')).join(' L') + ' Z';
const camAt = (K, t) => {
  if (t <= K[0].t) return K[0];
  for (let i = 1; i < K.length; i++) if (t <= K[i].t) { const a = K[i - 1], b = K[i], p = sm((t - a.t) / Math.max(0.001, b.t - a.t)); return { x: a.x + (b.x - a.x) * p, y: a.y + (b.y - a.y) * p, z: a.z * Math.pow(b.z / a.z, p) }; }
  return K[K.length - 1];
};
const clampCam = (c, w, h, VW, VH, CX = VW / 2) => ({ x: w * c.z >= VW ? cl(c.x, CX / c.z, w - (VW - CX) / c.z) : w / 2, y: h * c.z >= VH ? cl(c.y, VH / 2 / c.z, h - VH / 2 / c.z) : h / 2, z: c.z });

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
        <div style={{ fontFamily: ANTON, fontSize: it.size || 112, lineHeight: 1.0, whiteSpace: 'nowrap', color: it.corTexto || it.cor || C.am }}>{it.big}</div>
        {it.sub && <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: it.subsize || 25, letterSpacing: 1.5, marginTop: 6 }}>{it.sub}</div>}
      </div>);
    case 'pergunta': return (
      <div style={{ ...base, left: 0, right: 0, bottom: it.y ?? 110, textAlign: 'center', transform: `translateY(${(1 - p) * 40}px)`, whiteSpace: 'pre-line' }}>
        <div style={{ fontFamily: ANTON, fontSize: it.size || 86, lineHeight: 1.05, color: C.bp, textShadow: '0 0 6px #000, 0 4px 18px #000, 4px 4px 0 #14203a', padding: '0 120px' }}>{it.text}</div>
        {it.sub && <div style={{ fontFamily: ANTON, fontSize: 62, color: C.am, marginTop: 8, textShadow: '0 0 6px #000, 0 4px 18px #000' }}>{it.sub}</div>}
      </div>);
    case 'texto': return <div style={{ ...base, left: it.x, top: it.y, transform: 'translate(-50%,-50%)', fontFamily: it.font === 'anton' ? ANTON : MONO, fontWeight: 700, fontSize: it.size || 36, color: it.cor || C.bp, letterSpacing: 1.5, textAlign: 'center', textShadow: '0 0 5px #000, 0 2px 10px #000', maxWidth: it.maxw || 1500, lineHeight: 1.15, background: 'rgba(14,22,42,.62)', padding: '8px 26px', borderRadius: 6 }}>{it.text}</div>;
    case 'carimbo': return <div style={{ ...base, left: it.x, top: it.y, transform: `translate(-50%,-50%) rotate(${it.rot ?? -6}deg) scale(${1.4 - 0.4 * eo((t - it.t0) / 0.25)})`, fontFamily: ANTON, fontSize: it.size || 120, color: it.cor || C.coral, border: `10px solid ${it.cor || C.coral}`, padding: '4px 34px', borderRadius: 8, background: 'rgba(251,248,241,.82)', letterSpacing: 4 }}>{it.text}</div>;
    case 'cardvid': return (
      <div style={{ ...base, right: 60, top: 60, width: 520, transform: `translateX(${(1 - p) * 80}px)`, boxShadow: '0 10px 30px rgba(0,0,0,.5)', border: `6px solid ${C.bp}`, background: C.navy }}>
        <Img src={staticFile(it.src)} style={{ width: '100%', display: 'block' }} />
        <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 22, color: C.bp, padding: '8px 14px', letterSpacing: 1 }}>{it.text}</div>
      </div>);
    case 'botao': {
      const press = cl((t - it.t0 - 1.2) / 0.15) * cl((it.t0 + 1.6 - t) / 0.15 + 1);
      return <div style={{ ...base, right: 80, top: 70, background: '#E63946', color: '#fff', fontFamily: 'Arial, sans-serif', fontWeight: 800, fontSize: 40, padding: '16px 38px', borderRadius: 40, transform: `scale(${1 - 0.06 * press})`, boxShadow: '0 8px 24px rgba(0,0,0,.45)' }}>▶ INSCREVA-SE</div>;
    }
    case 'termometro': {
      const v = it.de + (it.para - it.de) * eo((t - it.t0) / (it.dur || 1.8)); const f = cl(v / 4.5);
      return (<div style={{ ...base, left: it.x, top: it.y, transform: 'translate(-50%,-50%)', display: 'flex', alignItems: 'center', gap: 26, whiteSpace: 'nowrap', background: 'rgba(20,28,48,.92)', border: `5px solid ${C.brasa}`, borderRadius: 14, padding: '16px 34px', boxShadow: '0 10px 30px rgba(0,0,0,.45)' }}>
        <svg width={64} height={230} viewBox="0 0 64 230"><rect x={22} y={10} width={20} height={170} rx={10} fill="#e9e3d6" /><rect x={22} y={10 + 170 * (1 - f)} width={20} height={170 * f + 6} fill={C.brasa} /><circle cx={32} cy={190} r={28} fill={C.brasa} /></svg>
        <div><div style={{ fontFamily: ANTON, fontSize: it.size || 130, color: C.brasa, lineHeight: 1, whiteSpace: 'nowrap' }}>+{fmt(v, 2)}<span style={{ fontSize: 56 }}> °C</span></div><div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 24, color: C.bp, letterSpacing: 1.5, marginTop: 6, maxWidth: 520 }}>{it.label}</div></div>
      </div>);
    }
    default: return null;
  }
};

// ---------------------------------------------------------------- mapa (br.jpg + camadas IMERG + UFs + pinos)
const svgW = (w, h, ch) => <svg width={w} height={h} style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }}>{ch}</svg>;
const Mapa = ({ s, t, VW = 1920, VH = 1080, fx = 0.5 }) => {
  const K = s.K.map((k) => { const [x, y] = B(k.lon, k.lat); return { t: k.t, x, y, z: k.z }; });
  const CX = VW * (s.fx ?? fx); const c = clampCam(camAt(K, t - s.t0), BR.w, BR.h, VW, VH, CX); const k = 1 / c.z;
  const filtro = s.filter ?? 'brightness(1.5) saturate(1.1) contrast(1.05)';
  return (
    <div style={{ position: 'relative', width: VW, height: VH, background: '#0c2347', overflow: 'hidden' }}>
      <div style={{ position: 'absolute', left: 0, top: 0, width: BR.w, height: BR.h, transformOrigin: '0 0', transform: `translate(${CX - c.x * c.z}px, ${VH / 2 - c.y * c.z}px) scale(${c.z})` }}>
        <Img src={staticFile('m11/br.jpg')} style={{ width: BR.w, height: BR.h, filter: filtro }} />
        {(s.imerg || []).map((m, i) => { const o = fadeIO(t, m.t0, m.t1 ?? 1e9, m.fi ?? 0.9, m.fo ?? 0.6); if (o <= 0) return null; const g = IM[m.k]; const [l, tp] = B(g.x0 - g.px / 2, g.y0 + g.e / 2); const wp = m.wipe ? eo((t - m.t0) / m.wipe) : 1;
          return <Img key={i} src={staticFile(g.src)} style={{ position: 'absolute', left: l, top: tp, width: g.w * g.px * 120, height: g.h * g.e * 120, opacity: o * (m.op ?? 0.9), clipPath: `inset(0 ${(1 - wp) * 100}% 0 0)` }} />; })}
        {svgW(BR.w, BR.h, <>
          {(s.ufs || []).map((u, i) => { const o = fadeIO(t, u.t0, u.t1 ?? 1e9, 0.6, 0.5); if (o <= 0) return null; return (u.codes || [UFC[u.uf]]).map((cd) => (geo.ufs[cd] || []).map((r, j) => <path key={i + '-' + cd + '-' + j} d={caminho(r.map(([lo, la]) => B(lo, la)))} fill={u.fill || 'none'} fillOpacity={u.fo ?? 0.25} stroke={u.cor || '#fff'} strokeWidth={(u.w ?? 3.5) / c.z} strokeDasharray={u.tr ? `${14 / c.z} ${10 / c.z}` : undefined} strokeLinejoin="round" opacity={o} />)); })}
          {(s.pinos || []).map((p, i) => { const o = fadeIO(t, p.t0, p.t1 ?? 1e9, 0.5, 0.4); if (o <= 0) return null; const [x, y] = B(p.lon, p.lat); const cor = p.cor || C.coral; const sz = (p.sz ?? 1) * k; const tl = p.text ? p.text.length + (p.val ? p.val.length + 1.5 : 0) : 0;
            return <g key={i} opacity={o}><circle cx={x} cy={y} r={26 * sz * (1 + 0.12 * Math.sin(t * 5))} fill="none" stroke="#fff" strokeWidth={6 * sz} /><circle cx={x} cy={y} r={11 * sz} fill={cor} stroke="#fff" strokeWidth={3 * sz} />
              {p.text && <rect x={x + 30 * sz} y={y - 34 * sz} width={tl * 31 * sz + 24 * sz} height={66 * sz} fill="rgba(20,28,48,.9)" rx={6 * sz} stroke={cor} strokeWidth={4 * sz} />}
              {p.text && <text x={x + 42 * sz} y={y + 16 * sz} fontFamily={ANTON} fontSize={54 * sz} fill="#fff">{p.text}{p.val ? <tspan fill={cor}>{'  ' + p.val}</tspan> : null}</text>}</g>; })}
          {(s.rot || []).map((o, i) => { const a = fadeIO(t, o.t0, o.t1 ?? 1e9, 0.4, 0.4); if (a <= 0) return null; const [x, y] = B(o.lon, o.lat); return <text key={i} x={x} y={y} fontFamily={ANTON} fontSize={(o.size || 46) * k} fill={o.cor || '#fff'} stroke="#14203a" strokeWidth={7 * k} paintOrder="stroke" opacity={a} textAnchor={o.anc || 'middle'}>{o.text}</text>; })}
        </>)}
      </div>
    </div>);
};
const CenaMapa = ({ s, t }) => <AbsoluteFill><Mapa s={s} t={t} fx={s.fx ?? 0.42} /></AbsoluteFill>;
const CenaMapas = ({ s, t }) => (
  <AbsoluteFill style={{ background: C.navy }}>
    {s.paineis.map((pn, i) => (
      <div key={i} style={{ position: 'absolute', left: pn.x, top: pn.y ?? 0, width: pn.w, height: pn.h ?? 1080, overflow: 'hidden', borderRight: i < s.paineis.length - 1 ? `6px solid ${C.bp}` : 'none' }}>
        {pn.src ? <CenaFoto s={{ ...pn, t0: s.t0, t1: s.t1 }} t={t} /> : <Mapa s={{ ...pn, t0: s.t0 }} t={t} VW={pn.w} VH={pn.h ?? 1080} fx={0.5} />}
        <div style={{ position: 'absolute', left: 24, top: pn.ty ?? 24, background: pn.cor || C.coral, color: C.bp, fontFamily: ANTON, fontSize: pn.tsize || 70, padding: '2px 26px', letterSpacing: 3, opacity: cl((t - s.t0) / 0.5) }}>{pn.titulo}</div>
        {(pn.fichas || []).map((f, j) => <div key={j} style={{ position: 'absolute', left: 24, bottom: 24 + j * 96, background: 'rgba(251,248,241,.94)', color: C.navy, fontFamily: ANTON, fontSize: 56, padding: '2px 22px', borderLeft: `10px solid ${f.cor || C.am}`, opacity: cl((t - f.t) / 0.5) }}>{f.text}</div>)}
      </div>))}
  </AbsoluteFill>);

// ---------------------------------------------------------------- foto / Pacífico
const CenaFoto = ({ s, t }) => {
  const p = cl((t - s.t0) / Math.max(0.01, s.t1 - s.t0)); const z = s.z[0] + (s.z[1] - s.z[0]) * sm(p);
  const ox = (s.pan?.[0] ?? 0) * (p - 0.5), oy = (s.pan?.[1] ?? 0) * (p - 0.5);
  const W = s.w || 1920;
  return <AbsoluteFill style={{ background: '#000', overflow: 'hidden' }}><Img src={staticFile(s.src)} style={{ position: 'absolute', left: '50%', top: '50%', width: W, minHeight: s.minH ?? 1080, objectFit: 'cover', transform: `translate(calc(-50% + ${ox}px), calc(-50% + ${oy}px)) scale(${z})`, transformOrigin: s.ori || '50% 50%', filter: s.filter }} /></AbsoluteFill>;
};
const PW = 2400, PH = 680;   // painéis do Pacífico: 160°E–80°W, 17°S–17°N
const PX = (lon) => (lon - 160) / 120, PY = (lat) => (17 - lat) / 34;
const CenaPac = ({ s, t }) => {   // Pacífico em tela cheia com câmera: x0→x1 (fração da largura), z0→z1 (z=1: altura da imagem = 1080)
  const p = sm((t - s.t0) / Math.max(0.01, s.t1 - s.t0)); const z = s.z[0] + (s.z[1] - s.z[0]) * p, cx = s.x[0] + (s.x[1] - s.x[0]) * p;
  const hh = 1080 * z, ww = hh * PW / PH; const left = 960 - cx * ww, top = 540 - hh / 2;
  const o2 = s.para ? eo((t - s.para.t) / (s.para.dur || 2)) : 0;
  return (<AbsoluteFill style={{ background: '#0c2347', overflow: 'hidden' }}>
    <div style={{ position: 'absolute', left, top, width: ww, height: hh }}>
      <Img src={staticFile(`m11/${s.img || 'pac_como'}.jpg`)} style={{ position: 'absolute', width: ww, height: hh }} />
      {s.para && <Img src={staticFile(`m11/${s.para.img}.jpg`)} style={{ position: 'absolute', width: ww, height: hh, opacity: o2 }} />}
      {s.caixa && (() => { const a = fadeIO(t, s.caixa.t, 1e9, 0.8, 0.1); const pul = 0.6 + 0.4 * Math.sin((t - s.caixa.t) * 5);
        return <div style={{ position: 'absolute', left: PX(190) * ww, top: PY(5) * hh, width: (PX(240) - PX(190)) * ww, height: (PY(-5) - PY(5)) * hh, border: `${6 * z + 3}px solid rgba(251,248,241,${a})`, boxShadow: `0 0 ${50 * pul}px rgba(228,34,15,${0.9 * a})` }} />; })()}
      {s.faixa && (() => { const a = fadeIO(t, s.faixa.t, 1e9, 0.8, 0.1); return <div style={{ position: 'absolute', left: 0, top: 0, width: ww, height: hh, background: `rgba(255,138,30,${0.22 * a})`, borderTop: `6px dashed rgba(251,248,241,${a})`, borderBottom: `6px dashed rgba(251,248,241,${a})` }} />; })()}
    </div>
  </AbsoluteFill>);
};
const CenaPac2 = ({ s, t }) => {   // as duas leituras do mesmo dia: como é (em cima) × menos o piso dos trópicos (embaixo)
  const o2 = eo((t - s.tdesc) / 2.2);
  const painel = (y, nome, extra) => <div style={{ position: 'absolute', left: 0, top: y, width: 1920, height: 540, overflow: 'hidden' }}>
    <Img src={staticFile(`m11/${nome}.jpg`)} style={{ position: 'absolute', width: 1920, height: 544, left: 0, top: -2, transform: `scale(${1 + 0.04 * cl((t - s.t0) / 12)})` }} />{extra}</div>;
  return (<AbsoluteFill style={{ background: C.navy }}>
    {painel(0, 'pac_como')}
    {painel(540, 'pac_como', <Img src={staticFile('m11/pac_menos.jpg')} style={{ position: 'absolute', width: 1920, height: 544, left: 0, top: -2, opacity: o2, transform: `scale(${1 + 0.04 * cl((t - s.t0) / 12)})` }} />)}
    <div style={{ position: 'absolute', left: 0, top: 534, width: 1920, height: 12, background: C.bp }} />
    {s.rotulos.map((r, i) => <div key={i} style={{ position: 'absolute', left: 56, top: r.y, background: 'rgba(31,42,68,.9)', color: C.bp, fontFamily: ANTON, fontSize: 52, letterSpacing: 2, padding: '4px 24px', opacity: cl((t - r.t) / 0.5) }}>{r.text}</div>)}
  </AbsoluteFill>);
};

// ---------------------------------------------------------------- papel: réguas, barras, escada, empilhada, linhas, documentos, cartões
const Papel = ({ children }) => <AbsoluteFill style={{ background: `radial-gradient(ellipse at 30% 20%, ${C.bp} 0%, ${C.papel} 100%)` }}>{children}</AbsoluteFill>;
const Titulo = ({ s }) => s.titulo ? <div style={{ position: 'absolute', left: 90, top: 128, fontFamily: MONO, fontWeight: 700, fontSize: 32, color: C.navy, letterSpacing: 1.5 }}>{s.titulo}</div> : null;
// ASSINATURA 1: as duas réguas (ONI à esquerda, RONI à direita)
const RY = (v) => 930 - (v - 1) / 2 * 700;   // eixo de 1,0 a 3,0
const FAIXAS = [{ a: 1.0, b: 1.5, cor: 'rgba(255,210,63,.45)', lab: 'MODERADO' }, { a: 1.5, b: 2.0, cor: 'rgba(255,138,30,.45)', lab: 'FORTE' }, { a: 2.0, b: 3.0, cor: 'rgba(228,34,15,.38)', lab: 'MUITO FORTE' }];
const CenaReguas = ({ s, t }) => {
  const XL = s.dir ? 520 : 915, XR = 1400, vis = (side) => side === 'L' ? s.esq !== false : !!s.dir && t >= (s.dirT ?? 0);
  const regua = (x, side, tit) => {
    const a = side === 'L' ? 1 : eo((t - (s.dirT ?? 0)) / 0.7); const fx = s.faixas ? cl((t - s.faixas) / 0.6) : 0;
    return (<g key={side} opacity={a}>
      <text x={x + 45} y={196} fontFamily={MONO} fontWeight="700" fontSize={26} fill={C.navy} textAnchor="middle">{tit}</text>
      <rect x={x} y={RY(3)} width={90} height={700} fill="rgba(31,42,68,.10)" stroke={C.navy} strokeWidth={4} rx={6} />
      {FAIXAS.map((f, i) => <g key={i} opacity={fx}><rect x={x} y={RY(f.b)} width={90} height={RY(f.a) - RY(f.b)} fill={f.cor} /><text x={x + 100} y={(RY(f.a) + RY(f.b)) / 2 + 8} fontFamily={MONO} fontWeight="700" fontSize={20} fill={C.navy}>{f.lab}</text></g>)}
      {[1, 1.5, 2, 2.5, 3].map((v) => <g key={v}><line x1={x - (v % 1 === 0 ? 22 : 12)} x2={x} y1={RY(v)} y2={RY(v)} stroke={C.navy} strokeWidth={4} />{v % 1 === 0 && <text x={x - 30} y={RY(v) + 8} fontFamily={MONO} fontWeight="700" fontSize={22} fill={C.navy} textAnchor="end">{v}</text>}</g>)}
    </g>);
  };
  const ys = {};   // rótulos sem colisão: por lado, do topo para baixo, mínimo 46 px entre eles (posição estável, independe do tempo)
  ['L', 'R'].forEach((side) => { let prev = -1e9; (s.marks || []).map((m, i) => ({ m, i })).filter(({ m }) => m.side === side && m.lab).sort((a, b) => b.m.val - a.m.val).forEach(({ m, i }) => { const y = Math.max(RY(m.val), prev + (m.big ? 52 : 44)); ys[i] = y; prev = y; }); });
  const marks = (s.marks || []).map((m, i) => {
    const x = m.side === 'L' ? XL : XR; if (!vis(m.side)) return null; const pr = eo((t - m.t) / (m.dur || 1.2)); if (pr <= 0) return null; const y = RY(1 + (m.val - 1) * pr);
    const tc = m.cor || C.navy; const esq = m.side === 'L'; const ly = ys[i] !== undefined ? ys[i] : RY(m.val); const lyy = ly + (y - RY(m.val));
    return (<g key={i} opacity={cl((t - m.t) / 0.3) * (m.t1 ? cl((m.t1 - t) / 0.4) : 1)}>
      <line x1={x - (esq ? 130 : 0)} x2={x + 90 + (esq ? 0 : 130)} y1={y} y2={y} stroke={tc} strokeWidth={m.big ? 14 : 8} />
      {m.lab && <text x={esq ? x - 150 : x + 240} y={lyy + (m.big ? 16 : 11)} fontFamily={ANTON} fontSize={m.big ? 52 : 34} fill={tc} stroke={C.bp} strokeWidth={7} paintOrder="stroke" textAnchor={esq ? 'end' : 'start'}>{m.lab}</text>}
    </g>);
  });
  const seta = s.seta && (() => { const p = eo((t - s.seta.t) / 1.4); const y0 = RY(s.seta.v0), y1 = RY(s.seta.v1);
    return (<g opacity={cl((t - s.seta.t) / 0.4)}><path d={`M${XL + 100},${y0} C ${XL + 300},${y0} ${XR - 200},${y1} ${XR - 8},${y1}`} fill="none" stroke={C.coral} strokeWidth={10} strokeDasharray="22 14" strokeLinecap="round" strokeDashoffset={-t * 40} pathLength={1} style={{ clipPath: `inset(0 ${(1 - p) * 100}% 0 0)` }} /></g>); })();
  const hist = s.hist && (() => { const a = cl((t - s.hist) / 0.6); return (<g opacity={a}><line x1={XL - 250} x2={XR + 340} y1={RY(2.5)} y2={RY(2.5)} stroke={C.coral} strokeWidth={6} strokeDasharray="20 12" /><text x={XL - 250} y={RY(2.5) - 12} fontFamily={MONO} fontWeight="700" fontSize={24} fill={C.coral}>HISTÓRICO ≥ 2,5</text></g>); })();
  return (<Papel><Titulo s={s} /><svg width={1920} height={1080}>
    {s.esq !== false && regua(XL, 'L', 'ONI · RÉGUA TRADICIONAL')}{s.dir && regua(XR, 'R', 'RONI · RÉGUA OFICIAL')}{hist}{marks}{seta}
  </svg></Papel>);
};
const CenaBarras = ({ s, t }) => {
  const x0 = 560, S = 1100 / 250; const X = (v) => x0 + v * S;
  return (<Papel><Titulo s={s} />
    <svg width={1920} height={1080}>
      <line x1={x0} x2={x0} y1={210} y2={930} stroke={C.navy} strokeWidth={5} />
      <g opacity={cl((t - s.t0 - 0.8) / 0.6)}><line x1={X(100)} x2={X(100)} y1={190} y2={940} stroke={C.navy} strokeWidth={4} strokeDasharray="14 10" /><text x={X(100) + 10} y={196} fontFamily={MONO} fontWeight="700" fontSize={26} fill={C.navy}>NORMAL = 100%</text></g>
      {s.rows.map((r, ri) => <g key={ri}>
        <text x={x0 - 24} y={r.y + 100} fontFamily={ANTON} fontSize={44} fill={C.navy} textAnchor="end" opacity={cl((t - r.t) / 0.5)}>{r.lab}</text>
        {r.items.map((it, i) => { const pr = eo((t - it.t) / 0.9); if (pr <= 0) return null; const y = r.y + i * 64, w = it.val * S * pr;
          return (<g key={i}><rect x={x0} y={y} width={w} height={56} fill={it.cor} rx={4} /><text x={x0 + 14} y={y + 40} fontFamily={MONO} fontWeight="700" fontSize={30} fill={C.bp}>{it.ano}</text>
            <text x={x0 + w + 16} y={y + 44} fontFamily={ANTON} fontSize={50} fill={C.navy} stroke={C.bp} strokeWidth={7} paintOrder="stroke">{it.val}%</text></g>); })}
      </g>)}
    </svg>
    {(s.notas || []).map((n, i) => <div key={i} style={{ position: 'absolute', left: n.x, top: n.y, fontFamily: MONO, fontWeight: 700, fontSize: n.size || 28, color: C.navy, opacity: cl((t - n.t) / 0.5), maxWidth: n.maxw || 1200 }}>{n.text}</div>)}
  </Papel>);
};
const CenaEscada = ({ s, t }) => {
  const sc = 430, y0 = 930; const n = s.degraus.length, w = 250, gap = 40, x0 = (1920 - (n * w + (n - 1) * gap)) / 2;
  return (<Papel><Titulo s={s} /><svg width={1920} height={1080}>
    <line x1={x0 - 30} x2={x0 + n * (w + gap)} y1={y0} y2={y0} stroke={C.navy} strokeWidth={5} />
    {s.degraus.map((d, i) => { const pr = eo((t - d.t) / 0.9); if (pr <= 0) return null; const h = d.val * sc * pr, x = x0 + i * (w + gap);
      return (<g key={i}><rect x={x} y={y0 - h} width={w} height={h} fill={d.cor || C.cinza} rx={4} /><text x={x + w / 2} y={y0 - h - 16} fontFamily={ANTON} fontSize={64} fill={C.navy} textAnchor="middle" stroke={C.bp} strokeWidth={8} paintOrder="stroke">+{fmt(d.val, 2)}</text>
        <text x={x + w / 2} y={y0 + 52} fontFamily={ANTON} fontSize={50} fill={C.navy} textAnchor="middle">{d.lab}</text></g>); })}
  </svg>
    {(s.notas || []).map((n, i) => <div key={i} style={{ position: 'absolute', left: n.x, top: n.y, fontFamily: MONO, fontWeight: 700, fontSize: n.size || 28, color: C.navy, opacity: cl((t - n.t) / 0.5), maxWidth: n.maxw || 900 }}>{n.text}</div>)}
  </Papel>);
};
const CenaEmpilhada = ({ s, t }) => {
  const sc = 150, y0 = 940, w = 300;
  const col = (x, ano, piso, topo, t0, lab) => { const pr = eo((t - t0) / 1.2); if (pr <= 0.02) return <g key={ano}><text x={x + w / 2} y={y0 + 56} fontFamily={ANTON} fontSize={60} fill={C.navy} textAnchor="middle">{ano}</text></g>; const hp = piso * sc * pr, ht = (topo - piso) * sc * pr;
    return (<g key={ano}><rect x={x} y={y0 - hp} width={w} height={hp} fill={C.cinza} /><rect x={x} y={y0 - hp - ht} width={w} height={ht} fill={C.laranja} />
      <text x={x + w / 2} y={y0 + 56} fontFamily={ANTON} fontSize={60} fill={C.navy} textAnchor="middle">{ano}</text>
      <text x={x + w / 2} y={y0 - hp - ht - 16} fontFamily={ANTON} fontSize={60} fill={C.navy} textAnchor="middle" stroke={C.bp} strokeWidth={8} paintOrder="stroke">+{fmt(topo, 2)}</text>
      {pr > 0.9 && <text x={x + w + 20} y={y0 - hp / 2 + 10} fontFamily={MONO} fontWeight="700" fontSize={26} fill={C.navy}>{lab}</text>}</g>); };
  return (<Papel><Titulo s={s} /><svg width={1920} height={1080}>
    <line x1={380} x2={1620} y1={y0} y2={y0} stroke={C.navy} strokeWidth={5} />
    {col(520, '1982', 0.22, 2.76, s.t0 + 0.3, 'PISO +0,22')}{col(1060, '2026', 1.53, 3.80, s.t1a, 'PISO +1,53')}
    <g opacity={cl((t - s.t1a - 1.6) / 0.6)}><text x={1060 + 150} y={RYE(3.8, sc, y0) - 90} fontFamily={MONO} fontWeight="700" fontSize={26} fill={C.laranja} textAnchor="middle">EL NIÑO</text></g>
  </svg></Papel>);
};
const RYE = (v, sc, y0) => y0 - v * sc;
const CenaLinhas = ({ s, t }) => {   // anomalia relativa diária (conta nossa), 1º out → fim de fev
  const x0 = 260, W = 1380, y0 = 210, Hh = 640, ymax = 3.0; const X = (d) => x0 + W * d / 151, Y = (v) => y0 + Hh - Hh * v / ymax;
  const cores = { 1982: C.azul, 1997: C.cinza, 2015: C.agua, 2026: C.laranja };
  return (<Papel><Titulo s={s} /><svg width={1920} height={1080}>
    <line x1={x0} x2={x0 + W} y1={y0 + Hh} y2={y0 + Hh} stroke={C.navy} strokeWidth={4} /><line x1={x0} x2={x0} y1={y0} y2={y0 + Hh} stroke={C.navy} strokeWidth={4} />
    {[0, 0.5, 1, 1.5, 2, 2.5, 3].map((v) => <g key={v}><line x1={x0 - 10} x2={x0} y1={Y(v)} y2={Y(v)} stroke={C.navy} strokeWidth={3} /><text x={x0 - 18} y={Y(v) + 8} fontFamily={MONO} fontWeight="700" fontSize={22} fill={C.navy} textAnchor="end">{fmt(v, 1)}</text></g>)}
    {[['OUT', 0], ['NOV', 31], ['DEZ', 61], ['JAN', 92], ['FEV', 123]].map(([m, d]) => <text key={m} x={X(d)} y={y0 + Hh + 40} fontFamily={MONO} fontWeight="700" fontSize={24} fill={C.navy}>{m}</text>)}
    <line x1={x0} x2={x0 + W} y1={Y(2.5)} y2={Y(2.5)} stroke={C.coral} strokeWidth={4} strokeDasharray="16 10" /><text x={x0 + W + 12} y={Y(2.5) + 8} fontFamily={MONO} fontWeight="700" fontSize={22} fill={C.coral}>2,5</text>
    {s.series.map((a) => { const pts = serie[a.ano].filter(([d]) => d <= 151); const tt = eo((t - a.t) / (a.dur || 2.2)); if (tt <= 0) return null; const n = Math.max(2, Math.floor(pts.length * tt));
      const d = 'M' + pts.slice(0, n).map(([dd, v]) => `${X(dd)},${Y(v)}`).join(' L'); const last = pts[n - 1];
      return (<g key={a.ano} opacity={a.op ?? 1}><path d={d} fill="none" stroke={cores[a.ano]} strokeWidth={a.ano === '2026' ? 10 : 6} strokeLinejoin="round" /><text x={X(last[0]) + 14} y={Y(last[1]) - 10} fontFamily={ANTON} fontSize={44} fill={cores[a.ano]} stroke={C.bp} strokeWidth={7} paintOrder="stroke">{a.ano}</text></g>); })}
  </svg></Papel>);
};
const CenaDoc = ({ s, t }) => {   // documento real (imagem) com push-in e retângulos de destaque (coordenadas relativas à página)
  const p = sm((t - s.t0) / Math.max(0.01, s.t1 - s.t0)); const z = s.z[0] + (s.z[1] - s.z[0]) * p; const Wd = 1000, Hd = Wd * s.ratio;
  return (<Papel><AbsoluteFill style={{ overflow: 'hidden' }}>
    <div style={{ position: 'absolute', left: 960 - Wd / 2 + (s.dx ?? 0), top: 96 + (s.dy ?? 0), width: Wd, height: Hd, transformOrigin: s.ori || '50% 30%', transform: `scale(${z})`, boxShadow: '0 16px 50px rgba(0,0,0,.45)', background: '#fff' }}>
      <Img src={staticFile(s.src)} style={{ width: Wd, height: Hd, display: 'block' }} />
      {(s.hl || []).map((h, i) => <div key={i} style={{ position: 'absolute', left: `${h.x * 100}%`, top: `${h.y * 100}%`, width: `${h.w * 100}%`, height: `${h.h * 100}%`, border: `5px solid ${C.coral}`, background: 'rgba(232,80,91,.18)', opacity: cl((t - h.t) / 0.5) }} />)}
    </div></AbsoluteFill>{s.titulo && <div style={{ position: 'absolute', left: 0, right: 0, top: 0, height: 78, background: C.navy, color: C.bp, fontFamily: MONO, fontWeight: 700, fontSize: 28, letterSpacing: 1.5, display: 'flex', alignItems: 'center', paddingLeft: 56 }}>{s.titulo}</div>}</Papel>);
};
const CenaBoletim = ({ s, t }) => {   // trechos reais do boletim CPC (texto original em inglês), com realce por cor no momento da fala
  const lens = s.lupa ? cl((t - s.lupa) / 1.2) : 0;
  return (<Papel><Titulo s={s} />
    <div style={{ position: 'absolute', left: 210, top: 190, width: 1500, background: '#fff', border: `4px solid ${C.navy}`, boxShadow: '0 16px 50px rgba(0,0,0,.35)', padding: '34px 50px' }}>
      <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 24, color: C.navy, letterSpacing: 1.2 }}>ENSO DIAGNOSTIC DISCUSSION · CLIMATE PREDICTION CENTER / NCEP / NWS · 12 NOVEMBER 2026</div>
      <div style={{ height: 4, background: C.navy, margin: '14px 0 18px' }} />
      {s.trechos.map((tr, i) => (<div key={i} style={{ fontFamily: 'Georgia, serif', fontSize: 34, lineHeight: 1.45, color: C.tinta, marginBottom: 20, opacity: cl((t - tr.t) / 0.5) }}>
        {tr.partes.map((pt, j) => typeof pt === 'string' ? pt : <span key={j} style={{ background: pt.cor || 'rgba(232,80,91,.38)', padding: '0 4px', outline: t >= pt.t ? `3px solid ${pt.bor || C.coral}` : 'none', backgroundSize: '100% 100%', opacity: 1, ...(t < pt.t ? { background: 'transparent' } : {}) }}>{pt.txt}</span>)}</div>))}
    </div>
    {s.lupa && <div style={{ position: 'absolute', left: 1320, top: 870, opacity: lens, fontFamily: MONO, fontWeight: 700, fontSize: 34, color: C.navy, background: C.bp, border: `5px solid ${C.navy}`, padding: '14px 26px', borderRadius: 40 }}>🔍 “SUPER”: 0 RESULTADOS</div>}
  </Papel>);
};
// cartões livres (CTA, fichas de artigos, painel)
const CenaCartoes = ({ s, t }) => (
  <AbsoluteFill style={{ background: s.escuro ? `radial-gradient(ellipse at 30% 20%, #2c3d63 0%, ${C.navy} 100%)` : `radial-gradient(ellipse at 30% 20%, ${C.bp} 0%, ${C.papel} 100%)` }}>
    {s.titulo && <div style={{ position: 'absolute', left: 90, top: 128, fontFamily: MONO, fontWeight: 700, fontSize: 32, color: s.escuro ? C.bp : C.navy, letterSpacing: 1.5 }}>{s.titulo}</div>}
    {(s.itens || []).map((i, j) => {
      const a = eo((t - i.t) / 0.6); if (a <= 0) return null;
      const bg = i.fundo || (s.escuro ? 'rgba(251,248,241,.08)' : C.bp);
      return (<div key={j} style={{ position: 'absolute', left: i.x, top: i.y, width: i.w, minHeight: i.h, display: 'flex', flexDirection: 'column', justifyContent: 'center', transform: `translate(-50%,-50%) scale(${0.9 + 0.1 * a})`, opacity: a, background: bg, border: `6px ${i.tr ? 'dashed' : 'solid'} ${i.cor || C.navy}`, borderRadius: 14, padding: '18px 26px', textAlign: 'center', boxShadow: '0 8px 24px rgba(0,0,0,.2)', color: i.corTexto || (s.escuro ? C.bp : C.navy) }}>
        <div style={{ fontFamily: i.font === 'mono' ? MONO : ANTON, fontWeight: i.font === 'mono' ? 700 : 400, fontSize: i.size || 64, lineHeight: 1.05, whiteSpace: 'pre-line' }}>{i.text}</div>
        {i.sub && <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: i.subsize || 26, marginTop: 8, letterSpacing: 1, whiteSpace: 'pre-line' }}>{i.sub}</div>}
      </div>); })}
  </AbsoluteFill>);
const CartaoFinal = ({ s, t }) => (
  <AbsoluteFill style={{ background: `radial-gradient(ellipse at 30% 20%, #2c3d63 0%, ${C.navy} 100%)` }}>
    <Img src={staticFile('fotos/logo.png')} style={{ position: 'absolute', left: 150, top: 120, width: 300, borderRadius: 150, opacity: eo((t - s.t0) / 0.8) }} />
    <div style={{ position: 'absolute', left: 150, top: 450, fontFamily: ANTON, fontSize: 110, color: C.bp, opacity: eo((t - s.t0 - 0.3) / 0.8) }}>EM RELEVO</div>
    <div style={{ position: 'absolute', left: 150, top: 590, fontFamily: MONO, fontWeight: 700, fontSize: 32, color: C.am, letterSpacing: 2, opacity: eo((t - s.t0 - 0.6) / 0.8), maxWidth: 700 }}>O CLIMA DO BRASIL NO MAPA</div>
    {['card008', 'card010'].map((c, i) => (
      <div key={c} style={{ position: 'absolute', right: 120, top: 120 + i * 440, width: 700, border: `8px solid ${C.bp}`, boxShadow: '0 20px 50px rgba(0,0,0,.6)', opacity: eo((t - s.t0 - 0.4 - i * 0.4) / 0.8) }}>
        <Img src={staticFile(`fotos/${c}.jpg`)} style={{ width: '100%', display: 'block' }} />
      </div>))}
  </AbsoluteFill>);

const CENAS = { mapa: CenaMapa, mapas: CenaMapas, foto: CenaFoto, pac: CenaPac, pac2: CenaPac2, reguas: CenaReguas, barras: CenaBarras, escada: CenaEscada, empilhada: CenaEmpilhada, linhas: CenaLinhas, doc: CenaDoc, boletim: CenaBoletim, cartoes: CenaCartoes, final: CartaoFinal };

export const Video11 = () => {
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
