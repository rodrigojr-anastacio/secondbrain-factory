import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { W, H } from '../estilo.jsx';
import { Midia, Cred, Vinheta, lin, lerp, io } from './base.jsx';

/* KenBurns (adaptado do lugares-guerra-en/006): foto em tela cheia com câmera de `de` para `para`.
   props: img, de [cx, cy, zoom], para [cx, cy, zoom] (cx,cy = ponto da imagem no centro, 0–1; zoom ≥ 1), cred
   Simplificação: a imagem cobre o quadro (object-fit: cover), então não precisa de iw/ih; a câmera é limitada para não mostrar borda.
   foco [x,y] (0–1, opcional): ponto preservado no recorte cover (foto 4:3/retrato em tela 16:9).
   Exemplo: {"tipo":"KenBurns","img":"quintal.jpg","de":[0.5,0.5,1.0],"para":[0.75,0.6,1.35],"cred":"Illustration"} */
export const KenBurns = ({ p }) => {
  const f = useCurrentFrame();
  const k = io(lin(f, 0, p.dur || 90));
  const a = p.de || [0.5, 0.5, 1.0], b = p.para || [0.5, 0.5, 1.15];
  // 08/12/2026: zoom da câmera limitado a 1,3× (acima disso a foto amolece; bíblia visual.md §Movimento)
  const z = Math.min(1.3, Math.max(1, lerp(a[2], b[2], k))), cx = lerp(a[0], b[0], k), cy = lerp(a[1], b[1], k);
  const tx = Math.max(-(z - 1) * W / 2, Math.min((z - 1) * W / 2, (0.5 - cx) * W * z));
  const ty = Math.max(-(z - 1) * H / 2, Math.min((z - 1) * H / 2, (0.5 - cy) * H * z));
  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#000' }}>
      <AbsoluteFill style={{ transform: `translate(${tx}px, ${ty}px) scale(${z})` }}><Midia arq={p.img} style={p.foco ? { objectPosition: `${p.foco[0] * 100}% ${p.foco[1] * 100}%` } : {}} /></AbsoluteFill>
      <Vinheta forca={0.35} />
      <Cred cred={p.cred} />
    </AbsoluteFill>
  );
};
