import React from 'react';
import { AbsoluteFill, useCurrentFrame, Easing } from 'remotion';
import { DISPLAY, COND, MONO, LINHA_BP, AMARELO, VERMELHO, BRANCO, CARVAO, W, H } from '../estilo.jsx';
import { GradeBlueprint, lin, pop, io } from './base.jsx';
import { T } from './tempos.mjs';

/* Blueprint: diagrama técnico em azul blueprint com grade; as linhas se TRAÇAM (stroke-dashoffset). 3 modos:
   "arco": trajetória parabólica de um dardo genérico (lançamento → ápice → queda com a ponta para baixo). cotas[0] = texto da cota
      vertical do ápice (ex. "LOBBED HIGH" ou "~20 FT"), cotas[1] = etiqueta final (padrão "FALLS TIP-FIRST"). t_pouso (52).
   "estilhaco": 2 esferas num cordão (clackers genéricos). prop fase:
      "batida"    = as esferas batem em cima e embaixo sem parar (meio = 15 quadros entre batidas); cotas [em cima, embaixo] (ex. ["TOP","BOTTOM"]).
      "estilhaco" = batem (t_impacto 24), racham (cotas[0], ex. "CRACK") e estilhaçam soltando fragmentos (cotas[1], ex. "SHATTERS").
   "teste": peso cai repetidas vezes sobre uma esfera presa num suporte, com cota de altura e contador de quedas; cotas[0] (ex. "5 LB · 10 DROPS").
   props comuns: modo, fase, cotas [..], notas (linhas do carimbo técnico, opcional), fig (título do carimbo, ex. "FIG. 1 · LAWN DART").
   `rotulos` (rótulos que pulam) funcionam como em qualquer plano (sobreposição do Video.jsx).
   SFX: arco → 'whoosh' em 8, 'stamp' no pouso, 'pop' na etiqueta; batida → 'stamp' a cada batida; estilhaco → 'stamp' no impacto,
        'pop' no CRACK, 'stamp' no estilhaço; teste → 'stamp' a cada queda.
   Exemplos: {"tipo":"Blueprint","modo":"arco","cotas":["LOBBED HIGH","FALLS TIP-FIRST"]}
             {"tipo":"Blueprint","modo":"estilhaco","fase":"batida","cotas":["TOP","BOTTOM"]}
             {"tipo":"Blueprint","modo":"teste","cotas":["5 LB · 10 DROPS"]} */
const traco = (k, L = 4000) => ({ strokeDasharray: L, strokeDashoffset: L * (1 - k) });
const Dardo = ({ x, y, ang, esc = 1 }) => (   // ponta em (0,0) apontando para +x
  <g transform={`translate(${x} ${y}) rotate(${ang}) scale(${esc})`}>
    <line x1={-150} y1={0} x2={-26} y2={0} stroke={BRANCO} strokeWidth={9} />
    <polygon points="0,0 -34,-12 -34,12" fill={AMARELO} stroke={BRANCO} strokeWidth={3} />
    <polygon points="-120,0 -160,-34 -150,0" fill="none" stroke={BRANCO} strokeWidth={5} />
    <polygon points="-120,0 -160,34 -150,0" fill="none" stroke={BRANCO} strokeWidth={5} />
  </g>
);
const Seta = ({ x1, y1, x2, y2, k = 1, cor = LINHA_BP }) => {
  const a = Math.atan2(y2 - y1, x2 - x1) * 180 / Math.PI;
  return <g opacity={k}>
    <line x1={x1} y1={y1} x2={x2} y2={y2} stroke={cor} strokeWidth={4} />
    <polygon points="0,0 -20,-9 -20,9" fill={cor} transform={`translate(${x2} ${y2}) rotate(${a})`} />
  </g>;
};
const Etiqueta = ({ x, y, txt, s, rot = -3, cor = AMARELO }) => (
  <div style={{ position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) rotate(${rot}deg) scale(${s})`, background: cor, border: `6px solid ${CARVAO}`, boxShadow: `9px 11px 0 ${CARVAO}`,
    padding: '6px 26px 0', fontFamily: DISPLAY, fontSize: 70, color: cor === AMARELO ? CARVAO : BRANCO, whiteSpace: 'nowrap', letterSpacing: 2 }}>{txt}</div>
);
const Carimbo = ({ fig, notas, f }) => (
  <div style={{ position: 'absolute', right: 40, bottom: 30, width: 420, border: `3px solid ${LINHA_BP}`, fontFamily: MONO, color: LINHA_BP, opacity: lin(f, 2, 10) }}>
    <div style={{ padding: '8px 14px', fontSize: 24, fontWeight: 700, borderBottom: `2px solid ${LINHA_BP}` }}>{fig || 'FIG. 1'}</div>
    {(notas || []).map((n) => <div key={n} style={{ padding: '4px 14px', fontSize: 20, borderBottom: `1px solid rgba(207,232,255,.4)` }}>· {n}</div>)}
    <div style={{ padding: '6px 14px', fontSize: 18, opacity: 0.8 }}>SCHEMATIC · NOT TO SCALE</div>
  </div>
);

const Arco = ({ p, f }) => {
  const tm = T.blueprint(p);
  const G = 820, xa = 250, xb = 1480, xm = (xa + xb) / 2, yTop = 250;
  const yAt = (x) => G - (G - 20 - yTop) * (1 - Math.pow((x - xm) / (xm - xa), 2)) - 20;   // parábola; sai 20 px acima do chão
  const d = Array.from({ length: 61 }, (_, i) => { const x = xa + (xb - 30 - xa) * i / 60; return `${i ? 'L' : 'M'}${x.toFixed(1)},${yAt(x).toFixed(1)}`; }).join('');
  const k = lin(f, tm.traco, tm.pouso, 0, 1, Easing.inOut(Easing.sin));
  const x = xa + (xb - 30 - xa) * k, y = yAt(x);
  const dydx = (2 * (G - 20 - yTop) * (x - xm)) / Math.pow(xm - xa, 2);
  let ang = Math.atan2(dydx, 1) * 180 / Math.PI;
  const pousou = f >= tm.pouso;
  if (pousou) ang = 78;   // cravado, ponta para baixo
  const tremor = pousou && f < tm.pouso + 8 ? Math.sin((f - tm.pouso) * 3) * (8 - (f - tm.pouso)) * 0.8 : 0;
  const kc = lin(f, 4, 26);
  return <>
    <svg width={W} height={H} style={{ position: 'absolute' }}>
      <line x1={100} y1={G} x2={W - 100} y2={G} stroke={LINHA_BP} strokeWidth={5} style={traco(lin(f, 0, 12), 1800)} />
      {Array.from({ length: 34 }, (_, i) => <line key={i} x1={130 + i * 50} y1={G} x2={110 + i * 50} y2={G + 22} stroke={LINHA_BP} strokeWidth={3} opacity={lin(f, 0, 12) * 0.6} />)}
      <path d={d} fill="none" stroke={LINHA_BP} strokeWidth={5} strokeDasharray="18 14" opacity={0.95} style={{ strokeDashoffset: 0 }} clipPath="url(#cpArco)" />
      <defs><clipPath id="cpArco"><rect x={0} y={0} width={x + 4} height={H} /></clipPath></defs>
      {/* cota vertical: chão → ápice */}
      <g opacity={kc}>
        <line x1={xm} y1={G} x2={xm} y2={G - (G - yTop + 20) * kc} stroke={AMARELO} strokeWidth={4} />
        <polygon points={`${xm},${yTop - 10} ${xm - 12},${yTop + 16} ${xm + 12},${yTop + 16}`} fill={AMARELO} opacity={kc >= 1 ? 1 : 0} />
        <polygon points={`${xm},${G} ${xm - 12},${G - 26} ${xm + 12},${G - 26}`} fill={AMARELO} />
        <line x1={xm - 40} y1={yTop - 10} x2={xm + 40} y2={yTop - 10} stroke={AMARELO} strokeWidth={4} />
        <text x={xm - 30} y={(G + yTop) / 2 + 10} fill={AMARELO} fontFamily={DISPLAY} fontSize={72} letterSpacing={2} textAnchor="end">{(p.cotas || [])[0] || '~20 FT'}</text>
      </g>
      <Seta x1={xa + 30} y1={G - 60} x2={xa + 190} y2={yAt(xa + 190) - 40} k={lin(f, 6, 14)} />
      <text x={xa - 30} y={G + 70} fill={LINHA_BP} fontFamily={COND} fontWeight={700} fontSize={36} letterSpacing={3} opacity={lin(f, 6, 14)}>LAUNCH</text>
      <text x={xm - 70} y={yTop - 34} fill={LINHA_BP} fontFamily={COND} fontWeight={700} fontSize={36} letterSpacing={3} opacity={lin(f, 20, 30)}>APEX</text>
      <Dardo x={pousou ? xb - 30 + tremor : x} y={pousou ? G + 30 : y} ang={ang} esc={1.15} />
      {pousou ? <g opacity={lin(f, tm.pouso, tm.pouso + 6)}>
        {[-1, 1].map((s) => <path key={s} d={`M${xb - 30 + s * 20},${G} q${s * 30},-30 ${s * 60},-10`} fill="none" stroke={AMARELO} strokeWidth={5} />)}
        <circle cx={xb - 30} cy={G} r={18 + (f - tm.pouso) * 3} fill="none" stroke={BRANCO} strokeWidth={4} opacity={Math.max(0, 1 - (f - tm.pouso) / 14)} />
      </g> : null}
    </svg>
    <Etiqueta x={1560} y={300} txt={(p.cotas || [])[1] || 'FALLS TIP-FIRST'} s={pop(f, tm.rotulo, 10)} cor={VERMELHO} />
  </>;
};

const Esfera = ({ x, y, r = 60, op = 1, rachas = 0 }) => (
  <g opacity={op}>
    <circle cx={x} cy={y} r={r} fill="rgba(207,232,255,.18)" stroke={BRANCO} strokeWidth={6} />
    <circle cx={x - r * 0.3} cy={y - r * 0.3} r={r * 0.2} fill="rgba(255,255,255,.5)" />
    {rachas > 0 ? [[0, 0, 40, -30, 55, -10], [0, 0, -30, 35, -20, 55], [0, 0, 25, 40, 50, 45], [0, 0, -45, -20, -58, -5]].map((q, i) => {
      const k = Math.min(1, Math.max(0, rachas * 4 - i));
      return <polyline key={i} points={`${x + q[0]},${y + q[1]} ${x + q[2] * k},${y + q[3] * k} ${x + q[4] * k},${y + q[5] * k}`} fill="none" stroke={AMARELO} strokeWidth={5} strokeLinejoin="round" />;
    }) : null}
  </g>
);
const Estouro = ({ x, y, k, cor = AMARELO, r0 = 30, r1 = 150 }) => (k <= 0 || k >= 1 ? null : <g>
  <circle cx={x} cy={y} r={r0 + (r1 - r0) * k} fill="none" stroke={cor} strokeWidth={6} opacity={1 - k} />
  {Array.from({ length: 8 }, (_, i) => { const a = i / 8 * 6.283; return <line key={i} x1={x + Math.cos(a) * (r0 + 20 * k)} y1={y + Math.sin(a) * (r0 + 20 * k)} x2={x + Math.cos(a) * (r0 + 90 * k)} y2={y + Math.sin(a) * (r0 + 90 * k)} stroke={BRANCO} strokeWidth={5} opacity={1 - k} />; })}
</g>);

// fase "batida": cordão preso no meio (nó na mão), esferas sobem e batem em cima, descem e batem embaixo
const Batida = ({ p, f }) => {
  const tm = T.blueprint(p);
  const cx = W / 2 - 120, cy = H / 2 + 10, L = 330, r = 58;
  const fmax = Math.acos(r / L) * 180 / Math.PI;   // ângulo em que as esferas se tocam
  let v;
  if (f < tm.primeiro) v = lin(f, 0, tm.primeiro, 0, 1, Easing.in(Easing.quad));
  else { const k = (f - tm.primeiro) / tm.meio, n = Math.floor(k), fr = k - n, e = Easing.in(Easing.quad)(fr < 0.5 ? fr * 2 : (1 - fr) * 2); v = n % 2 === 0 ? 1 - 2 * Easing.in(Easing.quad)(fr) : -1 + 2 * Easing.in(Easing.quad)(fr); void e; }
  const phi = fmax * v * Math.PI / 180;
  const rx = cx + Math.cos(phi) * L, ry = cy - Math.sin(phi) * L, lx = cx - Math.cos(phi) * L;
  const bat = T.batidas(p, 100000).filter((t) => t <= f);
  const ult = bat.length ? bat[bat.length - 1] : -99;
  const emCima = bat.length % 2 === 1;
  const kb = lin(f, ult, ult + 10);
  const c = p.cotas || [];
  return <>
    <svg width={W} height={H} style={{ position: 'absolute' }}>
      <circle cx={cx} cy={cy} r={L} fill="none" stroke={LINHA_BP} strokeOpacity=".35" strokeWidth={3} strokeDasharray="10 12" />
      <line x1={cx} y1={cy} x2={cx} y2={cy + 220} stroke={LINHA_BP} strokeWidth={5} style={traco(lin(f, 0, 8), 300)} />
      <text x={cx + 20} y={cy + 250} fill={LINHA_BP} fontFamily={COND} fontWeight={700} fontSize={32} letterSpacing={3}>HAND</text>
      <line x1={cx} y1={cy} x2={rx} y2={ry} stroke={BRANCO} strokeWidth={4} />
      <line x1={cx} y1={cy} x2={lx} y2={ry} stroke={BRANCO} strokeWidth={4} />
      <circle cx={cx} cy={cy} r={12} fill={AMARELO} />
      <Esfera x={rx} y={ry} r={r} />
      <Esfera x={lx} y={ry} r={r} />
      {ult >= 0 ? <Estouro x={cx} y={emCima ? cy - L * Math.sin(fmax * Math.PI / 180) : cy + L * Math.sin(fmax * Math.PI / 180)} k={kb} /> : null}
    </svg>
    <Etiqueta x={cx + 560} y={cy - L + 30} txt={c[0] || 'TOP'} s={bat.length >= 1 ? pop(f, bat[0], 10) : 0} cor={emCima && kb < 1 ? VERMELHO : AMARELO} rot={-4} />
    <Etiqueta x={cx + 560} y={cy + L - 30} txt={c[1] || 'BOTTOM'} s={bat.length >= 2 ? pop(f, bat[1], 10) : 0} cor={!emCima && kb < 1 ? VERMELHO : AMARELO} rot={3} />
  </>;
};

// fase "estilhaco": batem, racham e estilhaçam
const Estilhaco = ({ p, f }) => {
  const tm = T.blueprint(p);
  const ti = tm.impacto;
  const px = W / 2 - 100, py = 150, L = 560, r = 66;
  const ang0 = 50;
  const a = f < ti ? ang0 * (1 - io(lin(f, 2, ti))) : 0;
  const ex = (s) => px + Math.sin(s * a * Math.PI / 180) * L - s * r;
  const ey = py + Math.cos(a * Math.PI / 180) * L;
  const rach = lin(f, tm.racha, tm.estilhaca - 2);
  const est = f >= tm.estilhaca;
  const kf = io(lin(f, tm.estilhaca, tm.estilhaca + 22));
  const cy = py + L;
  const c = p.cotas || [];
  return <>
    <svg width={W} height={H} style={{ position: 'absolute' }}>
      <line x1={px - 120} y1={py} x2={px + 120} y2={py} stroke={LINHA_BP} strokeWidth={6} style={traco(lin(f, 0, 8), 300)} />
      <circle cx={px} cy={py} r={14} fill={AMARELO} />
      {[-1, 1].map((s) => {
        const bx = f >= ti ? px - s * r : ex(-s);
        const tremor = f >= ti && f < ti + 6 ? Math.sin(f * 4) * 4 : 0;
        return <g key={s}>
          <line x1={px} y1={py} x2={bx} y2={ey} stroke={BRANCO} strokeWidth={4} style={traco(lin(f, 0, 10), 700)} opacity={est ? 1 - kf : 1} />
          <Esfera x={bx + tremor} y={ey} r={r} op={est ? Math.max(0, 1 - kf * 2) : 1} rachas={rach} />
        </g>;
      })}
      {f < ti ? [-1, 1].map((s) => <Seta key={s} x1={ex(-s) + s * 10} y1={ey - 110} x2={ex(-s) + s * 120} y2={ey - 70} k={lin(f, 4, 10)} cor={AMARELO} />) : null}
      <Estouro x={px} y={cy} k={lin(f, ti, ti + 12)} />
      {est ? Array.from({ length: 18 }, (_, i) => {
        const an = (i / 18) * Math.PI * 2 + (i % 3) * 0.2, r0 = 30, r1 = 180 + (i % 4) * 70, rr = r0 + (r1 - r0) * kf;
        const x2 = px + Math.cos(an) * rr, y2 = cy + Math.sin(an) * rr + 120 * kf * kf;
        return <g key={i}>
          <line x1={px + Math.cos(an) * r0} y1={cy + Math.sin(an) * r0} x2={x2} y2={y2} stroke={LINHA_BP} strokeWidth={3} strokeDasharray="12 10" opacity={0.8} />
          <polygon points="0,-16 18,8 -14,12" fill={i % 3 ? BRANCO : AMARELO} transform={`translate(${x2} ${y2}) rotate(${i * 40 + f * 7})`} />
        </g>;
      }) : null}
    </svg>
    <Etiqueta x={px - 500} y={cy - 190} txt={c[0] || 'CRACK'} s={pop(f, tm.racha, 10)} cor={AMARELO} rot={-4} />
    <Etiqueta x={px - 500} y={cy + 90} txt={c[1] || 'SHATTERS'} s={pop(f, tm.rotulo, 10)} cor={VERMELHO} rot={4} />
  </>;
};

// modo "teste": peso cai sobre a esfera presa num suporte, várias vezes
const Teste = ({ p, f }) => {
  const tm = T.blueprint(p);
  const cx = W / 2 - 160, chao = 900, r = 70, ey = chao - 150 - r, topoPeso = 230, PW = 220, PH = 130;
  const quedas = T.batidas(p, 100000);
  const n = quedas.filter((t) => t <= f).length;
  // posição do peso: sobe (14 q) e cai (até a próxima queda)
  let yb;
  const prox = quedas.find((t) => t > f) ?? quedas[0];
  const ant = n ? quedas[n - 1] : null;
  const ciclo = tm.ciclo;
  const yTopo = topoPeso, yBaixo = ey - r - PH;
  if (ant == null) yb = lin(f, 0, tm.primeiro, yTopo, yBaixo, Easing.in(Easing.quad)) ;
  else { const lf = f - ant; yb = lf < 4 ? yBaixo - lf * 6 : lf < ciclo - 8 ? lin(lf, 4, ciclo - 10, yBaixo - 24, yTopo, Easing.out(Easing.quad)) : lin(lf, ciclo - 8, ciclo, yTopo, yBaixo, Easing.in(Easing.quad)); }
  if (ant == null && f < 6) yb = yTopo;
  const kb = ant != null ? lin(f, ant, ant + 10) : 0;
  const c = p.cotas || [];
  return <>
    <svg width={W} height={H} style={{ position: 'absolute' }}>
      <line x1={260} y1={chao} x2={W - 260} y2={chao} stroke={LINHA_BP} strokeWidth={5} style={traco(lin(f, 0, 10), 1500)} />
      {/* suporte */}
      <rect x={cx - 160} y={chao - 40} width={320} height={40} fill="none" stroke={BRANCO} strokeWidth={5} />
      <rect x={cx - 40} y={chao - 150} width={80} height={110} fill="none" stroke={BRANCO} strokeWidth={5} />
      <path d={`M${cx - 70} ${chao - 150} Q${cx} ${chao - 115} ${cx + 70} ${chao - 150}`} fill="none" stroke={AMARELO} strokeWidth={5} />
      {/* guias do peso */}
      {[-1, 1].map((s) => <line key={s} x1={cx + s * (PW / 2 + 30)} y1={chao - 40} x2={cx + s * (PW / 2 + 30)} y2={topoPeso - 40} stroke={LINHA_BP} strokeWidth={4} strokeDasharray="14 10" style={traco(lin(f, 0, 14), 900)} />)}
      <Esfera x={cx} y={ey} r={r} rachas={Math.min(1, n / 6)} />
      <Estouro x={cx} y={ey - r} k={kb} r0={20} r1={120} />
      <g transform={`translate(${cx - PW / 2} ${yb})`}>
        <rect width={PW} height={PH} fill="rgba(207,232,255,.15)" stroke={BRANCO} strokeWidth={6} />
        <line x1={PW / 2} y1={0} x2={PW / 2} y2={-60} stroke={BRANCO} strokeWidth={5} />
        <text x={PW / 2} y={PH / 2 + 22} textAnchor="middle" fill={AMARELO} fontFamily={DISPLAY} fontSize={62}>WEIGHT</text>
      </g>
      {/* cota de altura */}
      <g opacity={lin(f, 4, 14)}>
        <line x1={cx + 300} y1={topoPeso + PH} x2={cx + 300} y2={ey - r} stroke={AMARELO} strokeWidth={4} />
        <polygon points={`${cx + 300},${topoPeso + PH} ${cx + 288},${topoPeso + PH + 24} ${cx + 312},${topoPeso + PH + 24}`} fill={AMARELO} />
        <polygon points={`${cx + 300},${ey - r} ${cx + 288},${ey - r - 24} ${cx + 312},${ey - r - 24}`} fill={AMARELO} />
        <line x1={cx + 260} y1={topoPeso + PH} x2={cx + 340} y2={topoPeso + PH} stroke={AMARELO} strokeWidth={4} />
        <line x1={cx + 260} y1={ey - r} x2={cx + 340} y2={ey - r} stroke={AMARELO} strokeWidth={4} />
        <text x={cx + 330} y={(topoPeso + PH + ey - r) / 2 + 20} fill={AMARELO} fontFamily={COND} fontWeight={700} fontSize={44} letterSpacing={3}>DROP HEIGHT</text>
      </g>
    </svg>
    <div style={{ position: 'absolute', left: 120, top: 150, fontFamily: MONO, fontWeight: 700, fontSize: 40, color: LINHA_BP, border: `3px solid ${LINHA_BP}`, padding: '8px 18px', opacity: lin(f, 2, 10) }}>
      DROP <span style={{ color: AMARELO }}>{String(n).padStart(2, '0')}</span></div>
    <Etiqueta x={cx + 640} y={360} txt={c[0] || 'DROP TEST'} s={pop(f, 6, 10)} cor={AMARELO} rot={-3} />
  </>;
};

export const Blueprint = ({ p }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      <GradeBlueprint />
      {p.modo === 'estilhaco' ? ((p.fase || 'estilhaco') === 'batida' ? <Batida p={p} f={f} /> : <Estilhaco p={p} f={f} />)
        : p.modo === 'teste' ? <Teste p={p} f={f} /> : <Arco p={p} f={f} />}
      <Carimbo fig={p.fig || ({ arco: 'FIG. 1 · TRAJECTORY', estilhaco: 'FIG. 2 · IMPACT', teste: 'FIG. 3 · DROP TEST' }[p.modo || 'arco'])} notas={p.notas} f={f} />
    </AbsoluteFill>
  );
};
