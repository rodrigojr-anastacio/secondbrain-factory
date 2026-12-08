import React from 'react';
import { AbsoluteFill, useCurrentFrame, Easing } from 'remotion';
import { CARVAO, AMARELO, CIANO, VERMELHO, BRANCO, MAGENTA, W, H } from '../estilo.jsx';
import { Fundo, Midia, Cred, Vinheta, lin, temArquivo, caminho } from './base.jsx';
import { T } from './tempos.mjs';

/* Cenario + ObjetoAnimado: fundo de cenário com parallax de 2–3 camadas e um objeto com keyframes predefinidos.
   props: camadas [{ img, prof }] (prof 0 = longe/parado … 1 = perto/mexe mais; ordem = de trás para frente; PNG com alfa nas da frente)
            — sem camadas, usa `fundo` (img ou preset, padrão "memphis")
          pan (deslocamento total da câmera em px, padrão 140), objeto (ver abaixo), cred
   objeto: { img? (PNG recortado com alfa, ponta para CIMA) | svg?: "dardo" | "clackers", anim: "cair-cravar" | "balancar" | "girar" | "pulsar",
             x, y (0–1: ponto de apoio/impacto no quadro), escala (1 = ~700 px de altura), t (início, 0), queda (quadros até cravar, 20), rot_final (graus, 180 = ponta para baixo) }
     cair-cravar: cai girando e crava (ponta para baixo) com tremida da cena e torrões; 'balancar': pêndulo pelo topo (clackers);
     'flutuar' (= 'girar' desde 08/12/2026; antes girava 180°/s e borrava): sobe/desce com balanço ±5°; 'pulsar': escala 1 ± 6%.
   Tipo de plano "ObjetoAnimado" (forma do storyboard): {fundo:"C01.png", objeto:"O01.png", anim} → vira Cenario com objeto
     (sem o PNG, desenha o objeto genérico em SVG pelo nome: O01/dardo = dardo, O02/clackers = clackers).
   SFX: 'cair-cravar' → 'whoosh' em t e 'stamp' no impacto.
   Exemplo: {"tipo":"Cenario","camadas":[{"img":"camada-ceu.jpg","prof":0},{"img":"camada-cerca.png","prof":0.4},{"img":"camada-gramado.png","prof":1}],
             "objeto":{"img":"dardo.png","anim":"cair-cravar","x":0.5,"y":0.84,"escala":0.8},"rotulos":[{"t":26,"txt":"1/2 POUND","x":0.25,"y":0.3}]} */
export const SvgObjeto = ({ tipo, f }) => {
  if (tipo === 'clackers') {
    const a = Math.sin(f / 6) * 32;
    return <svg viewBox="0 0 400 700" width="100%" height="100%" style={{ overflow: 'visible' }}>
      <rect x={170} y={0} width={60} height={50} rx={14} fill={MAGENTA} stroke={CARVAO} strokeWidth={8} />
      {[-1, 1].map((s) => <g key={s} transform={`rotate(${s * a} 200 40)`}>
        <line x1={200} y1={40} x2={200} y2={560} stroke={CARVAO} strokeWidth={8} />
        <circle cx={200} cy={600} r={80} fill={s < 0 ? CIANO : AMARELO} stroke={CARVAO} strokeWidth={9} />
        <circle cx={175} cy={572} r={20} fill="rgba(255,255,255,.6)" />
      </g>)}
    </svg>;
  }
  // dardo genérico, ponta para cima
  return <svg viewBox="0 0 240 800" width="100%" height="100%" style={{ overflow: 'visible' }}>
    <polygon points="120,0 145,190 95,190" fill="#D6DAE2" stroke={CARVAO} strokeWidth={7} />
    <rect x={88} y={185} width={64} height={60} fill="#7E8592" stroke={CARVAO} strokeWidth={7} />
    <rect x={102} y={240} width={36} height={400} fill={AMARELO} stroke={CARVAO} strokeWidth={7} />
    {[300, 380, 460, 540].map((y) => <rect key={y} x={102} y={y} width={36} height={24} fill={VERMELHO} />)}
    <polygon points="102,560 0,790 102,720" fill={CIANO} stroke={CARVAO} strokeWidth={7} />
    <polygon points="138,560 240,790 138,720" fill={CIANO} stroke={CARVAO} strokeWidth={7} />
  </svg>;
};

export const ObjetoAnimado = ({ o, f }) => {
  const t = o.t ?? 0, lf = f - t;
  const esc = o.escala ?? 1;
  const usaImg = o.img && temArquivo(caminho(o.img));
  const svg = o.svg || (/O02|clacker/i.test(o.img || '') ? 'clackers' : 'dardo');
  const OH = 700 * esc, OW = OH * (usaImg ? (o.aspecto || 0.36) : svg === 'clackers' ? 0.57 : 0.3);
  const x = (o.x ?? 0.5) * W, y = (o.y ?? 0.8) * H;
  let tx = 0, ty = 0, rot = 0, sc = 1, origem = 'center center', vis = lf >= 0 || o.anim !== 'cair-cravar';
  if (o.anim === 'cair-cravar') {
    const q = o.queda ?? 20;
    const k = lin(lf, 0, q, 0, 1, Easing.in(Easing.quad));
    const rf = o.rot_final ?? 180;
    ty = -(y + OH) * (1 - k);
    rot = lf < q ? rf - 540 * (1 - k) : rf + (lf < q + 10 ? Math.sin((lf - q) * 2.2) * (q + 10 - lf) * 0.9 : 0);
    origem = 'center top';   // o pivô da rotação é a ponta (topo do desenho)
    tx = -OW / 2;
  } else if (o.anim === 'balancar') {
    rot = Math.sin(lf / 9) * (svg === 'clackers' && !usaImg ? 8 : 22); origem = 'center top'; tx = -OW / 2;
  } else if (o.anim === 'girar' || o.anim === 'flutuar') {
    // 08/12/2026: 'girar' era rotação contínua de 6°/quadro (180°/s): a ponta andava ~57 px por quadro e virava borrão/rastro no vídeo.
    // Agora 'girar' = 'flutuar': sobe e desce devagar com balanço de ±5° (sem rastro). Não volte a girar rápido.
    rot = Math.sin(lf / 22) * 5; ty = -OH / 2 + Math.sin(lf / 18) * 10; tx = -OW / 2;
  } else if (o.anim === 'pulsar') {
    sc = 1 + 0.06 * Math.sin(lf / 5); tx = -OW / 2; ty = -OH / 2;
  } else { tx = -OW / 2; ty = -OH / 2; }
  if (!vis) return null;
  const cravou = o.anim === 'cair-cravar' && lf >= (o.queda ?? 20);
  // em cair-cravar o objeto fica de cabeça para baixo com a ponta no ponto (x,y): ancorado no topo do desenho
  const top = o.anim === 'cair-cravar' || o.anim === 'balancar' ? y : y;
  return <>
    <div style={{ position: 'absolute', left: x, top, width: OW, height: OH, transform: `translate(${tx}px, ${ty}px) rotate(${rot}deg) scale(${sc})`, transformOrigin: origem,
      filter: `drop-shadow(10px 14px 0 rgba(21,18,28,.55))` }}>
      {usaImg ? <Midia arq={o.img} fit="contain" /> : <SvgObjeto tipo={svg} f={lf} />}
    </div>
    {cravou ? <svg width={W} height={H} style={{ position: 'absolute', left: 0, top: 0 }}>
      {Array.from({ length: 9 }, (_, i) => {
        const k2 = lin(lf - (o.queda ?? 20), 0, 14, 0, 1, Easing.out(Easing.quad)), an = Math.PI + (i / 8) * Math.PI;
        return <circle key={i} cx={x + Math.cos(an) * 120 * k2} cy={y - 10 + Math.sin(an) * 90 * k2 + 60 * k2 * k2} r={9 - i % 3 * 2} fill="#6B4A2B" opacity={1 - k2 * 0.7} />;
      })}
      <ellipse cx={x} cy={y + 4} rx={60} ry={14} fill="rgba(60,40,20,.55)" />
    </svg> : null}
  </>;
};

export const Cenario = ({ p }) => {
  const f = useCurrentFrame();
  const pan = p.pan ?? 140;
  const k = lin(f, 0, p.dur || 120);
  const o = p.objeto;
  let shake = [0, 0];
  if (o && o.anim === 'cair-cravar') {
    const ti = T.objeto(o).impacto;
    if (f >= ti && f < ti + 8) { const a = (ti + 8 - f) * 2.2; shake = [Math.sin(f * 7) * a, Math.cos(f * 5) * a]; }
  }
  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: CARVAO }}>
      <AbsoluteFill style={{ transform: `translate(${shake[0]}px, ${shake[1]}px)` }}>
        {p.camadas && p.camadas.length ? p.camadas.map((c, i) => {
          const pr = c.prof ?? i / Math.max(1, p.camadas.length - 1);
          const dx = (0.5 - k) * pan * (0.15 + pr);
          return <AbsoluteFill key={i} style={{ transform: `translateX(${dx}px) scale(${1.06 + pr * 0.1})` }}><Midia arq={c.img} /></AbsoluteFill>;
        }) : <Fundo fundo={p.fundo} />}
        {o ? <ObjetoAnimado o={o} f={f} /> : null}
      </AbsoluteFill>
      <Vinheta forca={0.35} />
      <Cred cred={p.cred} />
    </AbsoluteFill>
  );
};
