import React from 'react';
import { useCurrentFrame } from 'remotion';
import { DISPLAY, CARVAO, W, H, cor, textoSobre } from '../estilo.jsx';
import { pop, lin, contorno } from './base.jsx';
import { T } from './tempos.mjs';

/* Rotulo (rótulo que pula): caixa colorida inclinada com 2–4 palavras; entra com overshoot (0 → 1.15 → 1) e balança de leve.
   Uso como sobreposição em QUALQUER plano: prop `rotulos` do plano (o Video.jsx desenha por cima do componente).
   rotulos: [{ t, txt, x, y, cor, rot, tam, ate }]
     t   quadro (relativo ao plano) em que entra; gancho de SFX 'pop' nesse quadro
     txt texto (2–4 palavras; quebra de linha com \n)
     x,y centro do rótulo, normalizado 0–1 no quadro (padrão 0.5, 0.2)
     cor nome da paleta (magenta, ciano, amarelo, roxo, vermelho, verde, papel, carvao) ou hex; padrão magenta
     rot inclinação em graus (padrão alterna −4/+3); tam fonte em px (padrão 72); ate quadro em que some (opcional)
   Exemplo: "rotulos":[{"t":10,"txt":"1/2 POUND","x":0.25,"y":0.25,"cor":"amarelo","rot":-5},{"t":24,"txt":"STEEL TIP","x":0.72,"y":0.7,"cor":"vermelho"}] */
export const Rotulo = ({ r, i = 0 }) => {
  const f = useCurrentFrame();
  const t0 = T.rotulo(r);
  if (f < t0) return null;
  let s = pop(f, t0, 9);
  if (r.ate != null) s *= lin(f, r.ate - 5, r.ate, 1, 0);
  if (s <= 0) return null;
  const c = cor(r.cor, '#FF3D8B');
  const rot0 = r.rot ?? (i % 2 ? 3 : -4);
  const bal = Math.sin((f - t0) / 9) * 1.2 * Math.exp(-(f - t0) / 60) + Math.sin(f / 23 + i) * 0.5;
  const tam = r.tam ?? 72;
  return (
    <div style={{ position: 'absolute', left: (r.x ?? 0.5) * W, top: (r.y ?? 0.2) * H, transform: `translate(-50%,-50%) rotate(${rot0 + bal}deg) scale(${s})` }}>
      <div style={{ background: c, border: `6px solid ${CARVAO}`, outline: `5px solid #fff`, outlineOffset: -14, boxShadow: `10px 12px 0 ${CARVAO}`,
        padding: `${tam * 0.16}px ${tam * 0.42}px ${tam * 0.1}px`, fontFamily: DISPLAY, fontSize: tam, lineHeight: 1.08, color: textoSobre(c), whiteSpace: 'pre', textAlign: 'center',
        letterSpacing: 1.5, textShadow: textoSobre(c) === '#FFFFFF' ? contorno(CARVAO, 2.5, 4) : 'none' }}>{r.txt}</div>
    </div>
  );
};

export const Rotulos = ({ lista }) => (!lista || !lista.length ? null : <>{lista.map((r, i) => <Rotulo key={i} r={r} i={i} />)}</>);
