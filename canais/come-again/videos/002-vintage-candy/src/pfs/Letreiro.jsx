import React from 'react';
import { useCurrentFrame } from 'remotion';
import { DISPLAY, CARVAO, AMARELO, MAGENTA, BRANCO, W } from '../estilo.jsx';
import { lin } from './base.jsx';

/* Letreiro (overlay global): faixa no topo com o texto correndo em loop.
   timeline.overlays.letreiro = { texto: "80s TOYS · PULLED FROM SHELVES · ", de, ate, vel?: px/quadro (padrão 3) }
   As partes separadas por "·" alternam amarelo/branco. Some/entra com deslize de 8 quadros. */
export const ALT_LETREIRO = 62;
export const Letreiro = ({ o, f0 = 0 }) => {
  const fg = useCurrentFrame();
  if (!o || fg < o.de || fg >= o.ate) return null;
  const f = fg - o.de;
  const dy = Math.min(lin(f, 0, 8, -ALT_LETREIRO, 0), lin(fg, o.ate - 8, o.ate, 0, -ALT_LETREIRO));
  const partes = String(o.texto || '').split('·').map((s) => s.trim()).filter(Boolean);
  const sep = <span style={{ display: 'inline-block', width: 16, height: 16, background: MAGENTA, transform: 'rotate(45deg)', margin: '0 30px', verticalAlign: 'middle', position: 'relative', top: -4 }} />;
  // rolagem contínua sem "volta": blocos suficientes para a duração inteira (≈ 22 px por caractere de Anton 38 px, por baixo)
  const unidade = Math.max(300, partes.join('').length * 15 + partes.length * 76);
  const total = (o.ate - o.de) * (o.vel ?? 3) + W;
  const reps = Math.ceil(total / unidade) + 2;
  const x = -f * (o.vel ?? 3);
  return (
    <div style={{ position: 'absolute', left: 0, top: dy, width: W, height: ALT_LETREIRO, background: CARVAO, borderBottom: `5px solid ${MAGENTA}`, overflow: 'hidden', zIndex: 50 }}>
      <div style={{ position: 'absolute', left: x, top: 7, whiteSpace: 'nowrap', fontFamily: DISPLAY, fontSize: 38, letterSpacing: 2 }}>
        {Array.from({ length: reps }, (_, i) => partes.map((p, j) => <span key={`${i}-${j}`} style={{ color: j % 2 ? BRANCO : AMARELO }}>{p}{sep}</span>))}
      </div>
    </div>
  );
};
