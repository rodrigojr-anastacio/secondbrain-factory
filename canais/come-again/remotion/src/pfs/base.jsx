import React from 'react';
import { AbsoluteFill, Img, OffthreadVideo, Loop, staticFile, getStaticFiles, interpolate, useCurrentFrame, useVideoConfig, Easing, random } from 'remotion';
import { CARVAO, CARVAO2, MAGENTA, CIANO, AMARELO, ROXO, VERMELHO, BLUEPRINT, LINHA_BP, PAPEL, MONO, W, H, cor } from '../estilo.jsx';

// Peças comuns da biblioteca PFS: Midia (img/clip com placeholder desenhado se o arquivo não existir), Fundo (cenário ou preset),
// Cred (crédito "Source: …" no canto inferior direito), Vinheta, contorno de texto e easing.
export const cl = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' };
export const io = Easing.inOut(Easing.cubic);
export const lin = (f, a, b, v0 = 0, v1 = 1, easing) => interpolate(f, [a, b], [v0, v1], { ...cl, easing });
export const lerp = (a, b, k) => a + (b - a) * k;
// overshoot 0 → 1.15 → 1 em `d` quadros (rótulos, marcas, pinos)
export const pop = (f, t0, d = 9) => interpolate(f - t0, [0, d * 0.6, d], [0, 1.15, 1], { ...cl, easing: Easing.out(Easing.quad) });
// contorno de texto em 8 direções + sombra dura (adesivo de brinquedo)
export const contorno = (c = CARVAO, px = 4, sombra = 6) => {
  const s = [];
  for (let a = 0; a < 16; a++) s.push(`${(Math.cos(a * Math.PI / 8) * px).toFixed(1)}px ${(Math.sin(a * Math.PI / 8) * px).toFixed(1)}px 0 ${c}`);
  if (sombra) s.push(`${sombra}px ${sombra + 2}px 0 ${c}`);
  return s.join(', ');
};
export const borda = (px = 5) => ({ border: `${px}px solid ${CARVAO}`, boxShadow: `${px + 3}px ${px + 5}px 0 ${CARVAO}` });

let _arqs = null;
export const temArquivo = (rel) => {
  if (!_arqs) { try { _arqs = new Set(getStaticFiles().map((x) => x.name)); } catch (e) { _arqs = new Set(); } }
  return _arqs.has(rel);
};
const ehClipe = (arq) => /\.(mp4|webm|mov|mkv)$/i.test(arq || '');
export const caminho = (arq) => (ehClipe(arq) ? 'clips/' : 'img/') + arq;

export const Placeholder = ({ arq, style }) => (
  <div style={{ position: 'absolute', inset: 0, ...style, background: `repeating-linear-gradient(45deg, ${CARVAO2} 0 26px, #3a2d4d 26px 52px)`,
    display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
    <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 30, color: AMARELO, background: CARVAO, padding: '8px 16px', border: `3px dashed ${AMARELO}`, textAlign: 'center' }}>
      PLACEHOLDER: {arq || '(sem arquivo)'}</div>
  </div>
);

// Midia: <Midia arq="dardo.png" /> ou <Midia arq="x.mp4" clipDur={90} />. Ocupa o pai (position absolute, inset 0).
export const Midia = ({ arq, fit = 'cover', style = {}, clipDur, inicio = 0 }) => {
  if (!arq || !temArquivo(caminho(arq))) return <Placeholder arq={arq} />;
  const st = { position: 'absolute', left: 0, top: 0, width: '100%', height: '100%', objectFit: fit, maxWidth: 'none', ...style };
  const { fps } = useVideoConfig();
  if (ehClipe(arq)) {
    const v = <OffthreadVideo src={staticFile(caminho(arq))} muted startFrom={inicio} style={st} />;
    // clip_dur do storyboard vem em SEGUNDOS (09/12/2026: tratado como quadros o Loop congelava o clipe no 1º quadro); >= 20 = quadros
    const n = clipDur ? (clipDur < 20 ? Math.max(1, Math.round(clipDur * fps)) : Math.round(clipDur)) : 0;
    return n ? <Loop durationInFrames={n}>{v}</Loop> : v;
  }
  return <Img src={staticFile(caminho(arq))} style={st} />;
};

// Memphis anos 80 desenhado em código (placeholder de cenário e fundo padrão): formas que flutuam devagar.
const Memphis = ({ base = CARVAO, base2 = CARVAO2, seed = 'm' }) => {
  const f = useCurrentFrame();
  const cores = [MAGENTA, CIANO, AMARELO, ROXO, VERMELHO];
  const formas = Array.from({ length: 46 }, (_, i) => {
    const r = (k) => random(`${seed}${i}${k}`);
    const x = r('x') * W, y = r('y') * H, s = 24 + r('s') * 46, c = cores[Math.floor(r('c') * cores.length)];
    const dy = Math.sin(f / 28 + i) * 10, rot = r('r') * 360 + f * (r('v') - 0.5) * 1.2;
    const tipo = Math.floor(r('t') * 5);
    const g = `translate(${x} ${y + dy}) rotate(${rot})`;
    if (tipo === 0) return <circle key={i} transform={g} r={s / 2} fill={c} opacity={0.8} />;
    if (tipo === 1) return <polygon key={i} transform={g} points={`0,${-s / 2} ${s / 2},${s / 2} ${-s / 2},${s / 2}`} fill="none" stroke={c} strokeWidth={6} opacity={0.85} />;
    if (tipo === 2) return <path key={i} transform={g} d={`M${-s} 0 q${s / 4} ${-s / 2} ${s / 2} 0 t${s / 2} 0 t${s / 2} 0 t${s / 2} 0`} fill="none" stroke={c} strokeWidth={6} strokeLinecap="round" opacity={0.85} />;
    if (tipo === 3) return <circle key={i} transform={g} r={s / 2} fill="none" stroke={c} strokeWidth={6} opacity={0.75} />;
    return <rect key={i} transform={g} x={-s / 2} y={-s / 8} width={s} height={s / 4} fill={c} opacity={0.75} />;
  });
  return (
    <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 40%, ${base2} 0%, ${base} 80%)` }}>
      <svg width={W} height={H} style={{ position: 'absolute' }}>
        <defs><pattern id={`pt${seed}`} width="44" height="44" patternUnits="userSpaceOnUse"><circle cx="6" cy="6" r="3" fill="rgba(255,255,255,.07)" /></pattern></defs>
        <rect width={W} height={H} fill={`url(#pt${seed})`} />
        {formas}
      </svg>
    </AbsoluteFill>
  );
};

export const GradeBlueprint = ({ deriva = true }) => {
  const f = useCurrentFrame();
  const o = deriva ? (f * 0.4) % 120 : 0;
  return (
    <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 45%, #2a62c0 0%, ${BLUEPRINT} 55%, #143a7d 100%)` }}>
      <svg width={W + 240} height={H + 240} style={{ position: 'absolute', left: -120 + o * 0.2, top: -120 + o * 0.1 }}>
        <defs>
          <pattern id="bpm" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke={LINHA_BP} strokeOpacity=".12" strokeWidth="1" /></pattern>
          <pattern id="bpM" width="120" height="120" patternUnits="userSpaceOnUse"><rect width="120" height="120" fill="url(#bpm)" /><path d="M120 0H0V120" fill="none" stroke={LINHA_BP} strokeOpacity=".28" strokeWidth="2" /></pattern>
        </defs>
        <rect width={W + 240} height={H + 240} fill="url(#bpM)" />
      </svg>
    </AbsoluteFill>
  );
};

// Fundo: fundo="quintal.jpg" (cenário; zoom lento) | "memphis" (padrão) | "memphis-roxo" | "listras" | "blueprint" | "papel" | "carvao" | CSS ("#..", "linear-gradient(...)")
// 08/12/2026: `desfoque` foi desligado (nada de blur no canal; o parâmetro é aceito e ignorado).
export const Fundo = ({ fundo = 'memphis', escurecer = 0, desfoque = 0, zoom = [1.04, 1.12] }) => {
  const f = useCurrentFrame();
  let el;
  if (/\.(jpe?g|png|webp|mp4|webm)$/i.test(fundo)) {
    const z = lerp(zoom[0], zoom[1], f / 300);
    el = <AbsoluteFill style={{ transform: `scale(${z}) translateX(${Math.sin(f / 90) * 8}px)`, }}><Midia arq={fundo} /></AbsoluteFill>;
  } else if (fundo === 'memphis') el = <Memphis />;
  else if (fundo === 'memphis-roxo') el = <Memphis base="#2b1a5c" base2={ROXO} seed="r" />;
  else if (fundo === 'memphis-magenta') el = <Memphis base="#5c0f33" base2={MAGENTA} seed="g" />;
  else if (fundo === 'listras') el = <AbsoluteFill style={{ background: `repeating-linear-gradient(-30deg, ${MAGENTA} 0 70px, #e0307a 70px 140px)`, backgroundPosition: `${f * 2}px 0` }} />;
  else if (fundo === 'blueprint') el = <GradeBlueprint />;
  else if (fundo === 'papel') el = <AbsoluteFill style={{ background: `radial-gradient(ellipse at center, ${PAPEL} 0%, #e2d5bf 100%)` }} />;
  else if (fundo === 'carvao') el = <AbsoluteFill style={{ background: `radial-gradient(ellipse at center, ${CARVAO2} 0%, ${CARVAO} 80%)` }} />;
  else el = <AbsoluteFill style={{ background: fundo }} />;
  return <>{el}{escurecer ? <AbsoluteFill style={{ background: `rgba(10,8,14,${escurecer})` }} /> : null}</>;
};

export const Vinheta = ({ forca = 0.4 }) => <AbsoluteFill style={{ background: `radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,${forca}) 100%)`, pointerEvents: 'none' }} />;

// Crédito da fonte ("Source: dono, ano"): tarja escura no canto inferior direito, durante todo o plano, com filete amarelo à esquerda
// (padrão dos modelos, arte nossa; 29/11/2026: maior e mais legível que a 1ª versão). Aceita string ou lista.
export const Cred = ({ cred, baixo = 28, direita = 32 }) => {
  const f = useCurrentFrame();
  if (!cred) return null;
  const l = Array.isArray(cred) ? cred : [cred];
  return <div style={{ position: 'absolute', right: direita, bottom: baixo, textAlign: 'right', opacity: lin(f, 2, 8), zIndex: 60 }}>
    {l.map((x) => <div key={x} style={{ fontFamily: MONO, fontWeight: 700, fontSize: 25, letterSpacing: 0.5, color: PAPEL, background: 'rgba(14,12,20,.88)',
      padding: '6px 14px 5px', marginTop: 6, display: 'inline-block', marginLeft: 8, borderLeft: `6px solid ${AMARELO}` }}>{/^source|^photo|^footage|^illustration/i.test(x) ? x : 'Source: ' + x}</div>)}
  </div>;
};

export { cor };
