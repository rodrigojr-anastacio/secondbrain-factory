import React from 'react';
import { AbsoluteFill, Sequence, useCurrentFrame, useVideoConfig } from 'remotion';
import { fadeIO, lin, CREME, SERIF } from './estilo.js';
import { Parallax } from './componentes/Parallax.jsx';
import { KenBurns } from './componentes/KenBurns.jsx';
import { VideoReal, FotoReal } from './componentes/Reais.jsx';
import { Cartela, Legenda } from './componentes/Texto.jsx';
import { Chuva, Poeira, Nevoa } from './componentes/Atmosfera.jsx';
import { PintaAquarela } from './componentes/PintaAquarela.jsx';
import tl from './timeline.json';
import reais from './reais.json';

const FPS = tl.fps;
const PLANOS = tl.planos;
const fr = (s) => Math.round(s * FPS);

const Dissolve = ({ dur, entra, children }) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ opacity: entra ? lin(f, 0, entra) : 1 }}>{children}</AbsoluteFill>;
};

// variações calmas e determinísticas do Ken Burns
const VAR = [
  { zoomDe: 1.0, zoomAte: 1.07, derivaX: [0, -28], origem: '42% 45%' },
  { zoomDe: 1.07, zoomAte: 1.0, derivaX: [-24, 0], origem: '55% 50%' },
  { zoomDe: 1.0, zoomAte: 1.06, derivaX: [-20, 14], derivaY: [0, -10], origem: '50% 55%' },
  { zoomDe: 1.06, zoomAte: 1.01, derivaX: [16, -16], origem: '45% 40%' },
];

const Cena = ({ p, i }) => {
  const img = `img/${p.id}.jpg`;
  const v = VAR[i % VAR.length];
  switch (p.tipo) {
    case 'cartela':
      return <Cartela rotulo={p.rotulo} frase={p.frase} />;
    case 'parallax':
      return (
        <Parallax fundo={`img/${p.id}.jpg`} zoomDe={1.03} zoomAte={1.1} panX={[0, -40]} origem="50% 50%"
          camadas={[{ src: `img/${p.mira_id}.png`, x: -71, y: -40, altura: 1160, fator: 1.12, estilo: { filter: 'brightness(0.74) saturate(0.9) contrast(0.97)' } }]}>
          {p.mov === 'parallax' && i < 20 ? <Chuva n={45} opacidade={[0.06, 0.2]} /> : null}
        </Parallax>
      );
    case 'foto': {
      const r = reais[p.arquivo.split('/').pop()] || {};
      if (p.id === 'S26') return <FotoReal src={`img/${p.arquivo.split('/').pop()}`} zoomDe={1.8} zoomAte={1.9} origem="62% 20%" grade={{ brilho: r.brilho ?? 0.8, contraste: 0.82 }} />;
      return <FotoReal src={`img/${p.arquivo.split('/').pop()}`} zoomDe={1.03} zoomAte={1.08} origem="45% 45%" grade={{ brilho: r.brilho ?? 0.8, contraste: 0.82 }} />;
    }
    case 'video': {
      const nome = p.arquivo.split('/').pop();
      const r = reais[nome] || { dur: 10, brilho: 0.9 };
      const precisa = p.d + 1.5;
      const inicio = Math.max(0, Math.floor(((r.dur - precisa) / 2) * FPS));
      return <VideoReal src={`img/${nome}`} inicio={inicio} grade={{ brilho: r.brilho, contraste: 0.85 }} />;
    }
    case 'aquarela_':
      return null;
    default: {
      // ia | reuso
      if (p.mov === 'aquarela') {
        return (
          <PintaAquarela src={img} quadros={66} forcaPigmento={0.32} pigmento="60,46,34" zoomDe={1.0} zoomAte={1.05} derivaX={[0, -20]} />
        );
      }
      if (p.mov === 'pan') return <KenBurns src={img} zoomDe={1.1} zoomAte={1.1} derivaX={i % 2 ? [60, -60] : [-60, 60]} origem="50% 50%" />;
      if (p.mov === 'nevoa') return (
        <KenBurns src={img} {...v}><Nevoa opacidade={0.45} velocidade={1.0} entrada={30} /></KenBurns>
      );
      if (p.mov === 'chuva') return (
        <KenBurns src={img} {...v}><Chuva n={40} opacidade={[0.05, 0.16]} seed={`c${i}`} /></KenBurns>
      );
      if (p.mov === 'kb+part' || p.mov === 'kb+luz') return (
        <KenBurns src={img} {...v}><Poeira cx={960} cy={440} rx={560} ry={340} n={50} opacidade={0.4} seed={`p${i}`} /></KenBurns>
      );
      return <KenBurns src={img} {...v} />;
    }
  }
};

const Fonte = ({ de, ate, texto }) => {
  const f = useCurrentFrame();
  const a = fr(de), b = fr(ate);
  if (f < a || f >= b) return null;
  const op = Math.min(lin(f, a, a + 12), lin(f, b - 12, b, 1, 0)) * 0.82;
  return (
    <AbsoluteFill style={{ justifyContent: 'flex-end', alignItems: 'flex-start', padding: '0 0 168px 72px', pointerEvents: 'none' }}>
      <div style={{ opacity: op, fontFamily: SERIF, fontSize: 28, fontWeight: 500, color: CREME, textShadow: '0 1px 2px rgba(0,0,0,0.9), 0 0 16px rgba(0,0,0,0.8)' }}>{texto}</div>
    </AbsoluteFill>
  );
};

const FimPreto = () => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  return <AbsoluteFill style={{ background: '#05070c', opacity: lin(f, durationInFrames - 45, durationInFrames) }} />;
};

export const Video = () => {
  const N = tl.durationInFrames;
  return (
    <AbsoluteFill style={{ background: '#0b0e15' }}>
      {PLANOS.map((p, i) => {
        const de = fr(p.t);
        const prox = PLANOS[i + 1];
        const fim = prox ? fr(prox.t) : N;
        const entraProx = prox ? (prox.mov === 'aquarela' ? 72 : (prox.tipo === 'cartela' || p.tipo === 'cartela' ? 18 : (prox.t < 150 ? 12 : 18))) : 0;
        const dur = Math.min(fim - de + entraProx, N - de);
        if (dur <= 0) return null;
        const entra = i === 0 ? 10 : (p.mov === 'aquarela' ? 0 : (p.tipo === 'cartela' ? 18 : (p.t < 150 ? 12 : 18)));
        return (
          <Sequence key={i} from={de} durationInFrames={dur}>
            <Dissolve dur={dur} entra={entra}><Cena p={p} i={i} /></Dissolve>
          </Sequence>
        );
      })}
      {tl.fontes.map((x, i) => <Fonte key={i} {...x} />)}
      <AbsoluteFill style={{ top: 'auto', height: 300, background: 'linear-gradient(to bottom, rgba(5,7,12,0) 0%, rgba(5,7,12,0.5) 100%)', pointerEvents: 'none' }} />
      <Legenda falas={tl.falas} />
      <Sequence from={N - 45} durationInFrames={45}><FimPreto /></Sequence>
    </AbsoluteFill>
  );
};
