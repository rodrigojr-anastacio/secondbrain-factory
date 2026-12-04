import React from 'react';
import { AbsoluteFill, Easing, Img, Sequence, interpolate, staticFile, useCurrentFrame } from 'remotion';
import timeline from './timeline.json';
import { C, F, clamp } from './tema.jsx';
import { Atmos } from './Atmos.jsx';
import { Appels, Citacao, FundoEscuro, HUD, SetaMissao, TabelaIstari } from './Telas.jsx';
import { MapBase } from './MapBase.jsx';
import { HUDS, MAPAS } from './config.jsx';

const XF = 10;
const SOFT = Easing.bezier(0.45, 0, 0.55, 1);
const EASE = Easing.bezier(0.16, 1, 0.3, 1);
const FONTS = { title: F.titulo, body: F.corpo };

// foco (fração x,y da imagem) dos reenquadramentos/close, olhados no contact sheet
const FOCO = { I001: [0.3, 0.72], I006: [0.55, 0.74], I008: [0.72, 0.68], I009: [0.72, 0.38], I010: [0.55, 0.7], I012: [0.5, 0.84], I013: [0.3, 0.7], I004: [0.74, 0.18], I014: [0.3, 0.7], I004b: [0.74, 0.18] };

const camera = (p, idx) => {
  const m = (p.movimento || '').toLowerCase();
  const [fx0, fy0] = FOCO[p.img] || [0.5, 0.55];
  const par = idx % 2 === 0 ? 1 : -1;
  if (m.includes('reenquadrado')) {
    if (m.includes('aberto')) return { z: [1.14, 1.02], fx: [0.5, 0.5], fy: [0.5, 0.5] };
    if (m.includes('zoom-out')) return { z: [1.3, 1.0], fx: [fx0, 0.5], fy: [fy0, 0.5] };
    return { z: [1.5, 1.65], fx: [fx0, fx0], fy: [fy0, fy0] };
  }
  if (m.includes('push-in') || m.includes('zoom-in')) return { z: [1.02, 1.22], fx: [0.5, fx0], fy: [0.5, FOCO[p.img] ? fy0 : 0.52] };
  if (m.includes('zoom-out')) return { z: [1.2, 1.02], fx: [fx0, 0.5], fy: [FOCO[p.img] ? fy0 : 0.52, 0.5] };
  if (m.includes('tilt-up')) return { z: [1.16, 1.16], fx: [0.5, 0.5], fy: [0.9, 0.1] };
  if (m.includes('tilt-down')) return { z: [1.16, 1.16], fx: [0.5, 0.5], fy: [0.1, 0.9] };
  if (m.includes('travelling') || m.includes('pan lateral')) return { z: [1.16, 1.16], fx: par > 0 ? [0.12, 0.88] : [0.88, 0.12], fy: [0.5, 0.5] };
  if (m.includes('águia')) return { z: [1.12, 1.2], fx: par > 0 ? [0.3, 0.7] : [0.7, 0.3], fy: [0.35, 0.3] };
  return { z: [1.02, 1.13], fx: [0.45, 0.55], fy: [0.5, 0.5] }; // Ken Burns lento
};

const Pintura = ({ plano, idx }) => {
  const f = useCurrentFrame();
  const t = interpolate(f, [0, plano.dur + XF], [0, 1], { ...clamp, easing: SOFT });
  const k = camera(plano, idx);
  const z = k.z[0] + (k.z[1] - k.z[0]) * t;
  const fx = k.fx[0] + (k.fx[1] - k.fx[0]) * t, fy = k.fy[0] + (k.fy[1] - k.fy[0]) * t;
  // ponto-foco da imagem fica no centro quanto o zoom permite
  const maxX = ((z - 1) / 2) * 1920, maxY = ((z - 1) / 2) * 1080;
  const tx = Math.max(-maxX, Math.min(maxX, (0.5 - fx) * 1920 * z)), ty = Math.max(-maxY, Math.min(maxY, (0.5 - fy) * 1080 * z));
  return (
    <AbsoluteFill style={{ background: C.escuro, overflow: 'hidden' }}>
      <Img src={staticFile(`img/${plano.img}.jpg`)} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover',
        transform: `translate(${tx}px, ${ty}px) scale(${z})`, filter: 'sepia(0.1) saturate(0.97) contrast(1.04)' }} />
      <Atmos tags={plano.atmosfera} seed={plano.id} img={plano.img} dur={plano.dur} />
      <AbsoluteFill style={{ background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 58%, rgba(0,0,0,.5) 100%)' }} />
      <AbsoluteFill style={{ background: 'linear-gradient(180deg, rgba(0,0,0,0) 66%, rgba(0,0,0,.55) 100%)' }} />
    </AbsoluteFill>
  );
};

const Palavra = ({ plano }) => {
  const f = useCurrentFrame();
  const a = interpolate(f, [8, 24], [0, 1], { ...clamp, easing: EASE }) * interpolate(f, [plano.dur - 12, plano.dur + 2], [1, 0], clamp);
  return (
    <div style={{ position: 'absolute', top: 70, left: 90, opacity: a, transform: `translateY(${(1 - a) * -16}px)` }}>
      <div style={{ fontFamily: F.titulo, fontWeight: 700, fontSize: 64, letterSpacing: 10, color: C.ouro, textShadow: '0 3px 10px rgba(0,0,0,.9), 0 0 28px rgba(0,0,0,.7)' }}>{plano.texto_tela}</div>
      <div style={{ width: 200 * a, height: 3, background: C.ouro, marginTop: 10, opacity: 0.8 }} />
    </div>
  );
};

const Capitulo = ({ plano }) => {
  const f = useCurrentFrame();
  const a = interpolate(f, [6, 26], [0, 1], { ...clamp, easing: EASE }) * interpolate(f, [plano.dur - 14, plano.dur], [1, 0.0], clamp);
  const linha = interpolate(f, [12, 44], [0, 1], { ...clamp, easing: EASE });
  return (
    <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center', flexDirection: 'column', background: `radial-gradient(ellipse at center, rgba(0,0,0,${0.5 * a}) 0%, rgba(0,0,0,0) 70%)`, paddingBottom: 90 }}>
      <div style={{ fontFamily: F.titulo, fontWeight: 700, fontSize: 112, letterSpacing: 14, color: C.creme, opacity: a, transform: `translateY(${(1 - a) * 26}px)`, textShadow: '0 4px 16px rgba(0,0,0,.9), 0 0 40px rgba(0,0,0,.7)', textAlign: 'center', padding: '0 120px' }}>{plano.texto_tela}</div>
      <div style={{ width: 640 * linha, height: 4, background: C.ouro, margin: '24px 0' }} />
    </AbsoluteFill>
  );
};

const Mapa = ({ plano }) => {
  const f = useCurrentFrame();
  const cfg = MAPAS[plano.id];
  const a = interpolate(f, [6, 22], [0, 1], { ...clamp, easing: EASE });
  return (
    <AbsoluteFill style={{ background: '#e6d6b2' }}>
      <Img src={staticFile('img/parchment.jpg')} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%' }} />
      <MapBase shot={{ ...cfg, dur: plano.dur }} fonts={FONTS} />
      <AbsoluteFill style={{ background: 'radial-gradient(ellipse at center, rgba(60,40,15,0) 55%, rgba(60,40,15,.35) 100%)' }} />
      <div style={{ position: 'absolute', top: 54, left: 0, right: 0, textAlign: 'center', opacity: a }}>
        <span style={{ fontFamily: F.titulo, fontWeight: 700, fontSize: 56, letterSpacing: 12, color: '#2f2416', background: 'rgba(238,226,196,.82)', padding: '6px 34px', border: '3px solid #8a6a2a' }}>{plano.texto_tela}</span>
      </div>
      <div style={{ position: 'absolute', left: 36, bottom: 18, fontFamily: F.corpo, fontStyle: 'italic', fontSize: 26, color: '#4d3b22' }}>Carte schématique originale · pas à l’échelle</div>
    </AbsoluteFill>
  );
};

const Numero = ({ plano }) => {
  const h = HUDS[plano.id];
  if (!h) throw new Error(`sem HUD configurado para ${plano.id}`);
  if (h.kind === 'istari') return <TabelaIstari plano={plano} />;
  if (h.kind === 'seta') return <SetaMissao plano={plano} />;
  if (h.kind === 'appels') {
    const ac = h.cfg.acende.map((x) => (x == null ? null : x < 1 ? Math.floor(x * plano.dur) : x));
    return <Appels cfg={{ ...h.cfg, acende: ac }} plano={plano} />;
  }
  return <HUD.Quadro cfg={h.cfg} plano={plano} />;
};

const Plano = ({ plano, idx }) => {
  if (plano.tipo === 'citacao') return <Citacao plano={plano} />;
  if (plano.tipo === 'mapa') return <Mapa plano={plano} />;
  if (plano.tipo === 'numero') return <Numero plano={plano} />;
  return (
    <AbsoluteFill>
      <Pintura plano={plano} idx={idx} />
      {plano.tipo === 'capitulo' ? <Capitulo plano={plano} /> : plano.texto_tela ? <Palavra plano={plano} /> : null}
    </AbsoluteFill>
  );
};

const Legenda = () => {
  const f = useCurrentFrame();
  const atual = timeline.planos.find((p) => f >= p.from && f < p.from + p.dur);
  if (atual && atual.tipo === 'citacao') return null;
  const c = timeline.captions.find((x) => f >= x.from && f < x.to);
  if (!c) return null;
  const a = interpolate(f, [c.from, c.from + 4, c.to - 3, c.to], [0, 1, 1, 0], clamp);
  return (
    <div style={{ position: 'absolute', left: 0, right: 0, bottom: 62, textAlign: 'center', opacity: a }}>
      <span style={{ fontFamily: F.corpo, fontWeight: 700, fontSize: 56, lineHeight: 1.18, color: '#fff7e6', textShadow: '0 2px 5px rgba(0,0,0,.95), 0 0 18px rgba(0,0,0,.8)',
        padding: '0 120px', display: 'inline-block', maxWidth: 1700, whiteSpace: 'pre-wrap' }}>{c.text}</span>
    </div>
  );
};

const Fim = () => {
  const f = useCurrentFrame();
  const a = interpolate(f, [0, 40], [0, 1], clamp);
  return <AbsoluteFill style={{ background: '#000', opacity: a }} />;
};

export const Radagast = () => (
  <AbsoluteFill style={{ background: '#000' }}>
    {timeline.planos.map((p, i) => {
      const xf = i ? XF : 0;
      return (
        <Sequence key={p.id} from={p.from - xf} durationInFrames={p.dur + xf} layout="none">
          <FadeIn xf={xf}><Plano plano={{ ...p, dur: p.dur + xf }} idx={i} /></FadeIn>
        </Sequence>
      );
    })}
    <Legenda />
    <Sequence from={timeline.frames - 60} layout="none"><Fim /></Sequence>
  </AbsoluteFill>
);

const FadeIn = ({ xf, children }) => {
  const f = useCurrentFrame();
  const o = xf ? interpolate(f, [0, xf], [0, 1], clamp) : 1;
  return <AbsoluteFill style={{ opacity: o }}>{children}</AbsoluteFill>;
};
