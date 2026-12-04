// Teste de parallax 2.5D (Le Gardien de Valinor, 04/12/2026).
// A = Ken Burns 2D (controle); B = camadas por profundidade + atmosfera gerada no código.
import React from 'react';
import { AbsoluteFill, Img, Sequence, staticFile, useCurrentFrame, interpolate, Easing, random } from 'remotion';

const FPS = 30;
const DUR = 210; // 7 s por plano
const XF = 15; // dissolve de 0,5 s
export const DUR_TOTAL = 3 * DUR - 2 * XF; // 600 = 20 s
const W = 1920, H = 1080;
const BASE = 1.08; // sobra de borda: nenhuma camada mostra a beirada

// Câmera de cada plano. zoom/pan/tilt = deslocamento final da camada mais próxima (f = 1).
const PLANOS = [
  {
    id: 'p1', img: '1.jpg', origem: '55% 55%', zoom: 0.035, pan: -46, tilt: -6,
    camadas: [{ src: 'p1_L0.jpg', f: 0 }, { src: 'p1_L1.png', f: 0.45 }, { src: 'p1_L2.png', f: 1 }],
    atmos: 'folhas',
  },
  {
    id: 'p2', img: '2.jpg', origem: '35% 58%', zoom: 0.07, pan: 14, tilt: -4,
    camadas: [{ src: 'p2_L0.jpg', f: 0 }, { src: 'p2_L1.png', f: 0.3 }, { src: 'p2_L2.png', f: 0.55 }, { src: 'p2_L3.png', f: 1, sujeito: 'radagast' }],
    atmos: 'nevoa',
  },
  {
    id: 'p4', img: '4.jpg', origem: '62% 45%', zoom: 0.05, pan: 38, tilt: 8,
    camadas: [{ src: 'p4_L0.jpg', f: 0 }, { src: 'p4_L1.png', f: 0.3 }, { src: 'p4_L2.png', f: 0.72 }, { src: 'p4_L3.png', f: 1, sujeito: 'gwaihir' }],
    atmos: 'isengard',
  },
];

const ease = Easing.bezier(0.33, 0, 0.67, 1);
const prog = (fr) => interpolate(fr, [0, DUR], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease });

const cam = (p, e, f) => {
  const k = 0.2 + 0.8 * f; // camada do fundo anda 20% do que anda a da frente
  return { s: BASE + p.zoom * e * k, x: p.pan * e * k, y: p.tilt * e * k };
};

const Camada = ({ src, t, origem, extra = '' }) => (
  <AbsoluteFill style={{ transformOrigin: origem, transform: `translate(${t.x}px, ${t.y}px) scale(${t.s}) ${extra}` }}>
    <Img src={staticFile(src)} style={{ width: W, height: H }} />
  </AbsoluteFill>
);

// ---------- atmosfera (tudo vetorial, determinístico) ----------
const Folhas = ({ fr, n, seed, frente }) => {
  const t = fr / FPS;
  const cores = ['#8a4b22', '#a5622a', '#6e3b1c', '#b97a3a', '#7d5a2a'];
  return (
    <AbsoluteFill style={{ filter: frente ? 'blur(1.6px)' : undefined }}>
      <svg width={W} height={H}>
        {Array.from({ length: n }).map((_, i) => {
          const r = (k) => random(`${seed}-${i}-${k}`);
          const size = frente ? 16 + r(1) * 12 : 7 + r(1) * 7;
          const vel = (frente ? 95 : 55) + r(2) * 45;
          const x0 = r(3) * (W + 300) - 150;
          const y = ((r(4) * (H + 200) + vel * t) % (H + 200)) - 100;
          const x = x0 + Math.sin(t * (0.6 + r(5) * 0.7) * 2 * Math.PI * 0.5 + r(6) * 6) * (25 + r(7) * 35) - t * 18;
          const rot = r(8) * 360 + t * (40 + r(9) * 90) * (r(10) > 0.5 ? 1 : -1);
          const flip = Math.cos(t * (1.2 + r(11) * 1.5) + r(12) * 6);
          return (
            <g key={i} transform={`translate(${x},${y}) rotate(${rot}) scale(${size * Math.max(0.25, Math.abs(flip))},${size})`} opacity={frente ? 0.85 : 0.75}>
              <path d="M0,-1 C0.7,-0.55 0.65,0.55 0,1 C-0.65,0.55 -0.7,-0.55 0,-1 Z" fill={cores[i % cores.length]} />
              <path d="M0,-0.9 L0,0.95" stroke="#3e2410" strokeWidth={0.06} />
            </g>
          );
        })}
      </svg>
    </AbsoluteFill>
  );
};

// Mancha macia (névoa, nuvem, vapor) com gradiente radial: sem blur caro.
const Mancha = ({ x, y, w, h, cor, op }) => (
  <div style={{ position: 'absolute', left: x - w / 2, top: y - h / 2, width: w, height: h, opacity: op, borderRadius: '50%',
    background: `radial-gradient(ellipse at center, ${cor} 0%, ${cor.replace(/[\d.]+\)$/, '0.45)')} 35%, rgba(0,0,0,0) 70%)` }} />
);

const NevoaVale = ({ fr }) => {
  const t = fr / FPS;
  return (
    <AbsoluteFill style={{ mixBlendMode: 'screen' }}>
      {[0, 1, 2, 3].map((i) => (
        <Mancha key={i} x={((i * 300 + t * (10 + i * 4)) % 1300) - 50} y={760 + i * 22} w={700} h={120} cor="rgba(230,215,200,0.9)" op={0.16} />
      ))}
      <Mancha x={190} y={400} w={620 + Math.sin(t * 0.9) * 30} h={520} cor="rgba(255,205,140,0.9)" op={0.16 + 0.03 * Math.sin(t * 0.7)} />
    </AbsoluteFill>
  );
};

const NevoaMirkwood = ({ fr, camada }) => {
  const t = fr / FPS;
  if (camada === 'tunel') {
    return (
      <AbsoluteFill style={{ mixBlendMode: 'screen' }}>
        {[0, 1, 2, 3, 4].map((i) => (
          <Mancha key={i} x={1130 + Math.sin(t * 0.25 + i * 1.7) * 140 + i * 30 - 60} y={430 + i * 45 + Math.cos(t * 0.2 + i) * 20}
            w={420} h={200} cor="rgba(150,175,150,0.9)" op={0.14 + 0.05 * Math.sin(t * 0.5 + i)} />
        ))}
      </AbsoluteFill>
    );
  }
  // névoa baixa rente ao chão + poeira na luz da esquerda
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ mixBlendMode: 'screen' }}>
        {[0, 1, 2, 3, 4, 5].map((i) => (
          <Mancha key={i} x={((i * 420 - t * (14 + i * 3)) % 2400 + 2400) % 2400 - 240} y={930 + (i % 3) * 45}
            w={900} h={190} cor="rgba(190,195,185,0.9)" op={0.17} />
        ))}
      </AbsoluteFill>
      <svg width={W} height={H} style={{ position: 'absolute' }}>
        {Array.from({ length: 34 }).map((_, i) => {
          const r = (k) => random(`p-${i}-${k}`);
          const x = r(1) * 620 + Math.sin(t * 0.4 + r(2) * 6) * 25 + t * 6;
          const y = 150 + r(3) * 700 - t * (4 + r(4) * 8) + Math.cos(t * 0.5 + r(5) * 6) * 12;
          const op = 0.25 + 0.45 * (0.5 + 0.5 * Math.sin(t * (1 + r(6) * 2) + r(7) * 6));
          return <circle key={i} cx={x} cy={y} r={1 + r(8) * 1.6} fill="#fff4d8" opacity={op} />;
        })}
      </svg>
    </AbsoluteFill>
  );
};

const Nuvens = ({ fr }) => {
  const t = fr / FPS;
  return (
    <AbsoluteFill>
      {[0, 1, 2, 3, 4, 5].map((i) => {
        const r = (k) => random(`n-${i}-${k}`);
        const x = ((r(1) * 2600 + t * (28 + r(2) * 22)) % 2600) - 350;
        return <Mancha key={i} x={x} y={60 + r(3) * 380} w={700 + r(4) * 400} h={200 + r(5) * 120} cor="rgba(20,26,40,0.9)" op={0.3} />;
      })}
      <AbsoluteFill style={{ mixBlendMode: 'screen' }}>
        <Mancha x={1600} y={30} w={380 + 20 * Math.sin(t * 0.8)} h={380 + 20 * Math.sin(t * 0.8)} cor="rgba(220,230,255,0.9)" op={0.22} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const Vapor = ({ fr }) => {
  const t = fr / FPS;
  const fontes = [[300, 900], [480, 860], [640, 790], [790, 760], [560, 950], [1000, 840], [420, 780]];
  return (
    <AbsoluteFill>
      {Array.from({ length: 42 }).map((_, i) => {
        const r = (k) => random(`v-${i}-${k}`);
        const [fx, fy] = fontes[i % fontes.length];
        const vida = 5 + r(1) * 3;
        const a = ((t + r(2) * vida) % vida) / vida; // 0..1 ao longo da vida
        const x = fx + (r(3) - 0.5) * 80 + a * (30 + r(4) * 40);
        const y = fy - a * (140 + r(5) * 120);
        const w = 70 + a * 220;
        const op = Math.sin(a * Math.PI) * 0.2;
        const verde = fx === 790 && r(6) > 0.4;
        return <Mancha key={i} x={x} y={y} w={w} h={w * 0.7} cor={verde ? 'rgba(150,200,150,0.9)' : 'rgba(170,170,175,0.9)'} op={op} />;
      })}
    </AbsoluteFill>
  );
};

const Vinheta = () => (
  <AbsoluteFill style={{ background: 'radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.38) 100%)' }} />
);

// ---------- planos ----------
const PlanoA = ({ p }) => {
  const fr = useCurrentFrame();
  const e = prog(fr);
  const t = { s: BASE + p.zoom * e * 0.6, x: p.pan * e * 0.6, y: p.tilt * e * 0.6 };
  return (
    <AbsoluteFill style={{ backgroundColor: 'black' }}>
      <Camada src={p.img} t={t} origem={p.origem} />
      <Vinheta />
    </AbsoluteFill>
  );
};

const PlanoB = ({ p }) => {
  const fr = useCurrentFrame();
  const e = prog(fr);
  const s = fr / FPS;
  const atmos = (depoisDe) => {
    if (p.atmos === 'folhas') {
      if (depoisDe === 0) return <NevoaVale fr={fr} />;
      if (depoisDe === 1) return <Folhas fr={fr} n={20} seed="f1" />;
      if (depoisDe === 2) return <Folhas fr={fr} n={6} seed="f2" frente />;
    }
    if (p.atmos === 'nevoa') {
      if (depoisDe === 0) return <NevoaMirkwood fr={fr} camada="tunel" />;
      if (depoisDe === 2) return <NevoaMirkwood fr={fr} camada="chao" />;
    }
    if (p.atmos === 'isengard') {
      if (depoisDe === 0) return <Nuvens fr={fr} />;
      if (depoisDe === 1) return <Vapor fr={fr} />;
      if (depoisDe === 2) {
        // sombra da asa de Gwaihir passando sobre o alto da torre (acompanha o bater lento)
        const ox = Math.sin((s / 3.2) * 2 * Math.PI) * 30;
        return (
          <AbsoluteFill style={{ mixBlendMode: 'multiply' }}>
            <Mancha x={1180 + ox + e * 60} y={330} w={520} h={260} cor="rgba(10,12,20,0.9)" op={0.32} />
          </AbsoluteFill>
        );
      }
    }
    return null;
  };
  return (
    <AbsoluteFill style={{ backgroundColor: 'black' }}>
      {p.camadas.map((c, i) => {
        const t = cam(p, e, c.f);
        let extra = '';
        if (c.sujeito === 'radagast') {
          // respiração: microdeslocamento do sujeito
          extra = `translateY(${Math.sin(s * 1.2) * 1.6}px) rotate(${Math.sin(s * 0.8) * 0.12}deg)`;
        }
        if (c.sujeito === 'gwaihir') {
          const ph = (s / 3.2) * 2 * Math.PI; // planar lento
          t.x += Math.cos(ph) * 3 + e * 10;
          extra = `translateY(${Math.sin(ph) * 5}px) rotate(${Math.sin(ph) * 0.35}deg)`;
        }
        return (
          <React.Fragment key={c.src}>
            <Camada src={c.src} t={t} origem={p.origem} extra={extra} />
            {atmos(i)}
          </React.Fragment>
        );
      })}
      <Vinheta />
    </AbsoluteFill>
  );
};

export const Trecho = ({ versao }) => {
  const fr = useCurrentFrame();
  return (
    <AbsoluteFill style={{ backgroundColor: 'black' }}>
      {PLANOS.map((p, i) => {
        const ini = i * (DUR - XF);
        const op = i === 0 ? 1 : interpolate(fr - ini, [0, XF], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
        return (
          <Sequence key={p.id} from={ini} durationInFrames={DUR}>
            <AbsoluteFill style={{ opacity: op }}>{versao === 'A' ? <PlanoA p={p} /> : <PlanoB p={p} />}</AbsoluteFill>
          </Sequence>
        );
      })}
      {/* fade de entrada e saída */}
      <AbsoluteFill style={{ backgroundColor: 'black', opacity: interpolate(fr, [0, 12, DUR_TOTAL - 15, DUR_TOTAL], [1, 0, 0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }) }} />
    </AbsoluteFill>
  );
};
