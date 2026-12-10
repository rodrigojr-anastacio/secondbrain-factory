import React from 'react';
import { AbsoluteFill, Img, random, staticFile, useCurrentFrame } from 'remotion';
import { W, H } from '../estilo.js';

/* Chuva: riscos finos semitransparentes caindo, desenhados em SVG (sem vídeo), recortados em retângulos (vidros da janela).
   Props: areas [{x,y,w,h}] (px no espaço 1920x1080 da imagem; use os vidros, não a moldura), n (90 por área),
          angulo (graus a partir da vertical, 8), velocidade (px/quadro, 26), comprimento [min,max] (18–46 px),
          opacidade [min,max] (0.10–0.32), cor ('#cfd9e8'), seed. Determinístico (random do Remotion). */
export const Chuva = ({ areas = [{ x: 0, y: 0, w: W, h: H }], n = 90, angulo = 8, velocidade = 26, comprimento = [18, 46], opacidade = [0.1, 0.32], cor = '#cfd9e8', seed = 'chuva' }) => {
  const f = useCurrentFrame();
  const rad = (angulo * Math.PI) / 180;
  return (
    <svg width={W} height={H} style={{ position: 'absolute', left: 0, top: 0 }}>
      <defs>
        <clipPath id={`clip-${seed}`}>
          {areas.map((a, i) => <rect key={i} x={a.x} y={a.y} width={a.w} height={a.h} />)}
        </clipPath>
      </defs>
      <g clipPath={`url(#clip-${seed})`}>
        {areas.flatMap((a, ai) => Array.from({ length: n }, (_, i) => {
          const r = (k) => random(`${seed}-${ai}-${i}-${k}`);
          const len = comprimento[0] + r('l') * (comprimento[1] - comprimento[0]);
          const v = velocidade * (0.75 + r('v') * 0.5);
          const ciclo = a.h + len + 60;
          const y = ((r('y') * ciclo + f * v) % ciclo) - len - 30 + a.y;
          const x = a.x + r('x') * (a.w + 80) - 40 - (y - a.y) * Math.tan(rad);
          const dx = Math.sin(rad) * len, dy = Math.cos(rad) * len;
          const op = opacidade[0] + r('o') * (opacidade[1] - opacidade[0]);
          return <line key={`${ai}-${i}`} x1={x} y1={y} x2={x - dx} y2={y + dy} stroke={cor} strokeOpacity={op} strokeWidth={0.8 + r('w') * 0.9} strokeLinecap="round" />;
        }))}
      </g>
    </svg>
  );
};

/* LuzRespira: brilho radial de uma fonte de luz (abajur, lâmpada, lanterna) pulsando bem devagar.
   Props: x, y (centro em px), raio (px, 260), cor ('255,190,110' em RGB), periodo (s, 5), min/max (opacidade 0.35–0.6),
          fps (30). Blend "screen": só clareia, nunca cria borda. */
export const LuzRespira = ({ x, y, raio = 260, cor = '255,190,110', periodo = 5, min = 0.35, max = 0.6, fps = 30, fase = 0 }) => {
  const f = useCurrentFrame();
  const k = 0.5 - 0.5 * Math.cos((2 * Math.PI * f) / (periodo * fps) + fase);
  const op = min + (max - min) * k;
  return (
    <div style={{ position: 'absolute', left: x - raio, top: y - raio, width: raio * 2, height: raio * 2, borderRadius: '50%', opacity: op, mixBlendMode: 'screen',
      background: `radial-gradient(circle, rgba(${cor},0.55) 0%, rgba(${cor},0.22) 35%, rgba(${cor},0) 70%)` }} />
  );
};

/* Poeira: partículas de poeira flutuando num cone/elipse de luz (lâmpada, janela). Cada partícula deriva devagar
   (seno + subida lenta), cintila e fica mais visível perto do centro da luz.
   Props: cx, cy (centro da elipse em px), rx, ry (raios), n (70), tamanho [min,max] px (1.5–4.5), cor ('255,226,170'),
          opacidade (0.55), seed. */
export const Poeira = ({ cx, cy, rx = 300, ry = 280, n = 70, tamanho = [1.5, 4.5], cor = '255,226,170', opacidade = 0.55, seed = 'poeira' }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ mixBlendMode: 'screen', pointerEvents: 'none' }}>
      {Array.from({ length: n }, (_, i) => {
        const r = (k) => random(`${seed}-${i}-${k}`);
        const ang = r('a') * Math.PI * 2, dist = Math.sqrt(r('d'));
        let px = cx + Math.cos(ang) * rx * dist + Math.sin(f / (70 + r('p') * 60) + r('q') * 6) * 22;
        let py = cy + Math.sin(ang) * ry * dist - ((f * (0.12 + r('s') * 0.25)) % (ry * 0.6)) + Math.cos(f / (90 + r('t') * 50) + r('u') * 6) * 14;
        const dd = Math.min(1, Math.hypot((px - cx) / rx, (py - cy) / ry));
        const brilho = (1 - dd) ** 1.2 * (0.55 + 0.45 * Math.sin(f / (18 + r('c') * 30) + r('e') * 6));
        const t = tamanho[0] + r('z') * (tamanho[1] - tamanho[0]);
        return <div key={i} style={{ position: 'absolute', left: px - t, top: py - t, width: t * 2, height: t * 2, borderRadius: '50%',
          opacity: Math.max(0, brilho) * opacidade, background: `radial-gradient(circle, rgba(${cor},1) 0%, rgba(${cor},0.5) 40%, rgba(${cor},0) 70%)` }} />;
      })}
    </AbsoluteFill>
  );
};

/* Nevoa: duas camadas de névoa (public/tex/nevoa-a/b.png, 3840x1080, de tools/texturas.py) deslizando devagar em
   velocidades diferentes. Props: opacidade (0.55), velocidade (px/quadro da camada da frente, 0.9), entrada (quadros de fade-in, 0),
   inicio (quadro local em que começa a aparecer, 0), topo (deslocamento vertical px, 0),
   mascara (CSS mask-image em gradiente, ex. 'linear-gradient(to right, transparent 25%, #000 55%)' para não cobrir o personagem;
   gradiente CSS é síncrono, pode usar à vontade; não use url() de imagem aqui). */
export const Nevoa = ({ opacidade = 0.55, velocidade = 0.9, entrada = 0, inicio = 0, topo = 0, mascara }) => {
  const f = useCurrentFrame();
  const op = entrada ? Math.max(0, Math.min(1, (f - inicio) / entrada)) : 1;
  const camada = (arq, v, op2, dy) => {
    const x = -((f * v) % 3840); // a textura emenda nas pontas: 2 cópias lado a lado, período 3840
    const st = { position: 'absolute', top: topo + dy, width: 3840, height: 1080, maxWidth: 'none', opacity: op2 };
    return <>
      <Img src={staticFile(arq)} style={{ ...st, left: x }} />
      {x < -1920 ? <Img src={staticFile(arq)} style={{ ...st, left: x + 3840 }} /> : null}
    </>;
  };
  return (
    <AbsoluteFill style={{ opacity: opacidade * op, pointerEvents: 'none', ...(mascara ? { maskImage: mascara, WebkitMaskImage: mascara } : {}) }}>
      {camada('tex/nevoa-b.png', velocidade * 0.55, 0.7, -40)}
      {camada('tex/nevoa-a.png', velocidade, 1, 30)}
    </AbsoluteFill>
  );
};
