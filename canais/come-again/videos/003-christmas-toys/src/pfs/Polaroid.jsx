import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig, spring } from 'remotion';
import { MAO, CARVAO, W, H } from '../estilo.jsx';
import { Fundo, Midia, Cred, Vinheta } from './base.jsx';
import { T } from './tempos.mjs';

/* Polaroid: 1–2 fotos com fita adesiva, entram girando (mola), legenda manuscrita (Permanent Marker), deriva lenta.
   props: fotos: [{ img, legenda, rot, cred }]  (1 ou 2)   — ou, atalho para 1 foto: img, legenda, rot, cred
          fundo (cenário; padrão "memphis"), t0 (quadro da 1ª, padrão 0), passo (entre fotos, padrão 12)
   SFX: 'whoosh' na entrada de cada foto.
   Exemplo: {"tipo":"Polaroid","fotos":[{"img":"foto-quintal-1970s.jpg","legenda":"BACKYARD FUN","rot":-5,"cred":"Illustration"},{"img":"foto-dardo.jpg","legenda":"STEEL TIP!","rot":4}],"fundo":"sala-retro.jpg"} */
export const Polaroid = ({ p }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const fotos = p.fotos || [{ img: p.img || p.clip, legenda: p.legenda, rot: p.rot, cred: p.cred }];
  const dupla = fotos.length > 1;
  const PW = dupla ? 760 : 980, IMGH = dupla ? 640 : 760, PAD = dupla ? 34 : 40;
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      <Fundo fundo={p.fundo} escurecer={p.escurecer ?? 0.25} />
      <Vinheta forca={0.45} />
      {fotos.map((ft, i) => {
        const t0 = T.polaroid(i, p);
        const s = spring({ frame: f - t0, fps, config: { damping: 13, mass: 0.8 } });
        if (f < t0) return null;
        const rot = ft.rot ?? (i % 2 ? 4 : -5);
        const cx = dupla ? (i ? 1390 : 530) : W / 2, cy = H / 2 + 40;
        const deriva = Math.sin(f / 40 + i * 2) * 1.2;
        const de = i % 2 ? 1 : -1;
        return (
          <div key={i} style={{ position: 'absolute', left: cx - PW / 2, top: cy - (IMGH + PAD + 150) / 2, width: PW,
            transform: `translate(${de * (1 - s) * 900}px, ${(1 - s) * 260}px) rotate(${rot + deriva + (1 - s) * de * 40}deg)`,
            background: '#FBF8F1', padding: `${PAD}px ${PAD}px 0`, boxShadow: `0 26px 50px rgba(0,0,0,.55), 0 4px 0 rgba(0,0,0,.2)` }}>
            <div style={{ position: 'relative', width: PW - 2 * PAD, height: IMGH, overflow: 'hidden', background: '#ddd' }}>
              <div style={{ position: 'absolute', inset: 0, transform: `scale(${1.04 + f / 900})` }}><Midia arq={ft.img} /></div>
              <div style={{ position: 'absolute', inset: 0, boxShadow: 'inset 0 0 60px rgba(0,0,0,.25)' }} />
            </div>
            <div style={{ height: 150, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: MAO, fontSize: dupla ? 62 : 72, color: CARVAO,
              transform: `rotate(${-rot * 0.3}deg)` }}>{ft.legenda}</div>
            {/* fita adesiva */}
            <div style={{ position: 'absolute', left: PW / 2 - 110, top: -30, width: 220, height: 64, background: 'rgba(255,236,170,.72)', transform: `rotate(${-rot * 1.4 + 3}deg)`,
              boxShadow: '0 2px 4px rgba(0,0,0,.18)', clipPath: 'polygon(3% 0, 97% 4%, 100% 50%, 96% 100%, 2% 96%, 0 48%)' }} />
          </div>
        );
      })}
      <Cred cred={fotos.map((x) => x.cred).filter(Boolean)} />
    </AbsoluteFill>
  );
};
