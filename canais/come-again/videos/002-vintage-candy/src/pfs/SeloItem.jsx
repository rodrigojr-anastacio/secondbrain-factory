import React from 'react';
import { useCurrentFrame } from 'remotion';
import { DISPLAY, COND, CARVAO, AMARELO, BRANCO } from '../estilo.jsx';
import { pop, lin } from './base.jsx';
import { ALT_LETREIRO } from './Letreiro.jsx';

/* SeloItem (overlay): selo fixo do item no canto superior esquerdo: etiqueta "No. 8" + nome ("LAWN DARTS").
   timeline.overlays.selo = [{ de, ate, num, nome }]  (vários trechos; um por item). Gancho de SFX 'whoosh' em `de`. */
export const SeloItem = ({ lista, letreiro = true }) => {
  const fg = useCurrentFrame();
  const o = (lista || []).find((s) => fg >= s.de && fg < s.ate);
  if (!o) return null;
  const f = fg - o.de;
  const s = Math.min(pop(f, 0, 10), lin(fg, o.ate - 6, o.ate, 1, 0));
  return (
    <div style={{ position: 'absolute', left: 34, top: (letreiro ? ALT_LETREIRO : 0) + 22, display: 'flex', alignItems: 'stretch', transform: `scale(${s})`, transformOrigin: 'left center', zIndex: 49,
      filter: `drop-shadow(5px 6px 0 ${CARVAO})` }}>
      {o.mostrar_num && o.num != null ? <div style={{ background: AMARELO, clipPath: 'polygon(14px 0, 100% 0, 100% 100%, 14px 100%, 0 50%)', padding: '2px 16px 0 26px', fontFamily: DISPLAY, fontSize: 40, color: CARVAO, letterSpacing: 1 }}>
        No. {o.num}</div> : null}
      <div style={{ background: CARVAO, padding: '7px 18px 0', fontFamily: COND, fontWeight: 700, fontSize: 32, color: BRANCO, letterSpacing: 2.5, border: `3px solid ${AMARELO}`, borderLeft: o.mostrar_num && o.num != null ? 'none' : `3px solid ${AMARELO}` }}>
        {String(o.nome).toUpperCase()}</div>
    </div>
  );
};
