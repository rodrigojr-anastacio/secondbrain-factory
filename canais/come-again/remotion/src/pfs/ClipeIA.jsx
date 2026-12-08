import React from 'react';
import { AbsoluteFill, useCurrentFrame, interpolate } from 'remotion';
import { COND, CARVAO, PAPEL, BRANCO, CIANO, AMARELO, W, H } from '../estilo.jsx';
import { Fundo, Midia, Cred, Vinheta, lin, lerp, io } from './base.jsx';

/* ClipeIA: clipe de vídeo gerado por IA (5 s) em moldura limpa, com rótulo pequeno FIXO "AI RECREATION" no canto superior direito
   (legível, discreto; o rótulo é obrigatório e não sai). props: clip, clip_dur (loop opcional), rotulo (padrão "AI RECREATION"),
   cred, fundo (atrás da moldura; padrão "carvao"), cheio (true = tela cheia sem moldura).
   Exemplo: {"tipo":"ClipeIA","clip":"teste-clipe-ia.mp4","dur":150,"fundo":"memphis"}

   StillParallax (08/12/2026): Ken Burns limpo em TELA CHEIA (cheio=false = moldura, exceção), zoom ≤ 1,3×, sem blur; parallax só com
   camada própria `frente` (PNG com alfa, sem desfoque). props: img, de [cx,cy,z], para [cx,cy,z], frente, rotulo/rotulo_ia ("ILLUSTRATION"), cred, fundo, cheio.
   Exemplo: {"tipo":"StillParallax","img":"quintal.jpg","de":[0.4,0.5,1.05],"para":[0.6,0.55,1.25],"frente":"camada-gramado.png","rotulo":"ILLUSTRATION"} */
const MW = 1504, MH = 846;
const Moldura = ({ cheio, children, rotulo, f }) => {
  const box = cheio ? { left: 0, top: 0, width: W, height: H } : { left: (W - MW) / 2, top: (H - MH) / 2 + 50, width: MW, height: MH };
  return (
    <div style={{ position: 'absolute', ...box, overflow: 'hidden', borderRadius: cheio ? 0 : 14, border: cheio ? 'none' : `6px solid ${PAPEL}`,
      boxShadow: cheio ? 'none' : `0 30px 70px rgba(0,0,0,.6), 0 0 0 4px ${CARVAO}` }}>
      {children}
      {rotulo ? <div style={{ position: 'absolute', right: 22, top: 20, display: 'flex', alignItems: 'center', background: 'rgba(21,18,28,.86)', padding: '6px 14px 4px', borderRadius: 6,
        fontFamily: COND, fontWeight: 700, fontSize: 26, letterSpacing: 2.5, color: BRANCO }}>
        <span style={{ width: 12, height: 12, borderRadius: 6, background: CIANO, marginRight: 10, display: 'inline-block' }} />{rotulo}</div> : null}
    </div>
  );
};

export const ClipeIA = ({ p }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      {!p.cheio && <Fundo fundo={p.fundo || 'carvao'} escurecer={p.escurecer ?? 0.3} />}
      <Moldura cheio={p.cheio} rotulo={p.rotulo === undefined ? 'AI RECREATION' : p.rotulo || 'AI RECREATION'} f={f}>
        <div style={{ position: 'absolute', inset: 0, transform: `scale(${1 + f / 2000})` }}><Midia arq={p.clip} clipDur={p.clip_dur} inicio={p.inicio || 0} /></div>
      </Moldura>
      <Cred cred={p.cred} />
    </AbsoluteFill>
  );
};

// 08/12/2026 (Rodrigo: "numa tentativa de colocar animação nas imagens, fica com um borrão"): saiu a cópia desfocada e ampliada
// (blur 5 px, z×1,18) na faixa de baixo, que era o borrão. Agora: Ken Burns limpo, TELA CHEIA por padrão (cheio=false só como exceção),
// zoom da câmera limitado a 1,3× (ZMAX) e parallax só com camada `frente` própria (PNG com alfa), sem blur, andando no máx. 1,15× o fundo.
const ZMAX = 1.3;
export const StillParallax = ({ p }) => {
  const f = useCurrentFrame();
  const k = io(lin(f, 0, p.dur || 150));
  const de = p.de || [0.47, 0.5, 1.0], para = p.para || [0.53, 0.5, 1.12];
  const cx = lerp(de[0], para[0], k), cy = lerp(de[1], para[1], k), z = Math.min(ZMAX, Math.max(1, lerp(de[2], para[2], k)));
  const cheio = p.cheio !== false;
  const bw = cheio ? W : MW, bh = cheio ? H : MH;
  const tx = Math.max(-(z - 1) * bw / 2, Math.min((z - 1) * bw / 2, (0.5 - cx) * bw * z));
  const ty = Math.max(-(z - 1) * bh / 2, Math.min((z - 1) * bh / 2, (0.5 - cy) * bh * z));
  const z2 = Math.min(ZMAX, z * 1.04), tx2 = tx * 1.15;
  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: CARVAO }}>
      {!cheio && <Fundo fundo={p.fundo || 'carvao'} escurecer={p.escurecer ?? 0.3} />}
      <Moldura cheio={cheio} rotulo={p.rotulo || p.rotulo_ia} f={f}>
        <div style={{ position: 'absolute', inset: 0, transform: `translate(${tx}px, ${ty}px) scale(${z})` }}><Midia arq={p.img} /></div>
        {p.frente ? <div style={{ position: 'absolute', inset: 0, transform: `translate(${tx2}px, ${ty}px) scale(${z2})` }}><Midia arq={p.frente} /></div> : null}
        <Vinheta forca={0.25} />
      </Moldura>
      <Cred cred={p.cred} />
    </AbsoluteFill>
  );
};
