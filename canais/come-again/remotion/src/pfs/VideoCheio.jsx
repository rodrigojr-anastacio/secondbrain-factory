import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { COND, BRANCO, CIANO, CARVAO, PAPEL, W, H } from '../estilo.jsx';
import { Midia, Cred, Vinheta, lin, lerp, io } from './base.jsx';

/* VideoCheio (08/12/2026, pedido do Rodrigo: "as imagens e os vídeos ficam num tamanho muito pequeno"): vídeo real em TELA CHEIA,
   sem moldura. É o padrão para vídeo real; TVRetro/Polaroid viram exceção pontual (bíblia visual.md §Tamanho).
   Clipe 4:3 é recortado para 16:9 (object-fit cover) preservando `foco` [x,y] (0–1; padrão [0.5, 0.4]: rosto/objeto costuma estar no terço de cima).
   Movimento: deriva lenta de `de` → `para` (zoom 1,0–1,08; teto 1,15). Sem blur, sem moldura borrada nas laterais.
   moldura: true = trecho de TERCEIRO (fair use, biblia/fair-use.md): o clipe fica numa moldura fina de papel com 1780×1001 px (86% da tela),
   sobre fundo carvão; liberado/domínio público vai sem moldura (padrão).
   props: clip (public/clips), inicio (quadro do clipe), clip_dur (loop opcional), foco [x,y], de/para (zoom), cred (obrigatório), rotulo (opcional), pb, moldura.
   Exemplo: {"tipo":"VideoCheio","clip":"rv_lab.mp4","inicio":120,"foco":[0.5,0.35],"cred":"Source: USDA, 1964 (public domain)"} */
export const VideoCheio = ({ p }) => {
  const f = useCurrentFrame();
  const k = io(lin(f, 0, p.dur || 90));
  const z = Math.min(1.15, Math.max(1, lerp(p.de ?? 1.0, p.para ?? 1.06, k)));
  const fo = p.foco || [0.5, 0.4];
  const MW = 1780, MH = 1001;
  const caixa = p.moldura ? { position: 'absolute', left: (W - MW) / 2, top: (H - MH) / 2 + 20, width: MW, height: MH, overflow: 'hidden',
    border: `6px solid ${PAPEL}`, borderRadius: 10, boxShadow: `0 0 0 4px ${CARVAO}, 0 24px 60px rgba(0,0,0,.6)` } : { position: 'absolute', inset: 0, overflow: 'hidden' };
  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: p.moldura ? CARVAO : '#000' }}>
      <div style={caixa}>
        <AbsoluteFill style={{ transform: `scale(${z})`, transformOrigin: `${fo[0] * 100}% ${fo[1] * 100}%`, filter: p.pb ? 'grayscale(1)' : undefined }}>
          <Midia arq={p.clip || p.img} clipDur={p.clip_dur} inicio={p.inicio || 0} style={{ objectPosition: `${fo[0] * 100}% ${fo[1] * 100}%` }} />
        </AbsoluteFill>
      </div>
      <Vinheta forca={0.3} />
      {p.rotulo ? <div style={{ position: 'absolute', right: 32, top: 92, display: 'flex', alignItems: 'center', background: 'rgba(21,18,28,.86)', padding: '6px 14px 4px', borderRadius: 6,
        fontFamily: COND, fontWeight: 700, fontSize: 26, letterSpacing: 2.5, color: BRANCO }}>
        <span style={{ width: 12, height: 12, borderRadius: 6, background: CIANO, marginRight: 10, display: 'inline-block' }} />{p.rotulo}</div> : null}
      <Cred cred={p.cred} />
    </AbsoluteFill>
  );
};
