import React from 'react';
import { AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame } from 'remotion';
import { C, F, clamp } from './tema.jsx';
import { Atmos } from './Atmos.jsx';

const EASE = Easing.bezier(0.16, 1, 0.3, 1);

// Fundo de pergaminho escuro (cartões e HUD)
export const FundoEscuro = ({ children, img }) => (
  <AbsoluteFill style={{ background: '#120d08' }}>
    {img
      ? <Img src={staticFile(`img/${img}.jpg`)} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', filter: 'brightness(.42) saturate(.85) blur(2px)' }} />
      : <Img src={staticFile('img/parchment.jpg')} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', filter: 'brightness(.26) sepia(.9) saturate(.9)' }} />}
    <AbsoluteFill style={{ background: 'radial-gradient(ellipse at center, rgba(20,13,6,.35) 25%, rgba(8,5,2,.88) 100%)' }} />
    {children}
  </AbsoluteFill>
);

const Moldura = ({ a = 1, h = 960 }) => (
  <svg width={1920} height={1080} style={{ position: 'absolute', inset: 0, opacity: a }}>
    <rect x={70} y={50} width={1780} height={h} fill="none" stroke={C.ouro} strokeWidth={3} opacity={0.75} />
    <rect x={86} y={66} width={1748} height={h - 32} fill="none" stroke={C.ouro} strokeWidth={1.2} opacity={0.55} />
    {[[70, 50], [1850, 50], [1850, 50 + h], [70, 50 + h]].map(([x, y], i) => (
      <g key={i} transform={`translate(${x} ${y}) rotate(${i * 90 - (i === 3 ? 0 : 0)})`}>
        <path d="M0 0 L46 0 M0 0 L0 46 M10 10 L36 10 M10 10 L10 36" stroke={C.ouro} strokeWidth={3} fill="none" />
        <circle cx={22} cy={22} r={5} fill={C.ouro} />
      </g>
    ))}
  </svg>
);

// ---------------------------------------------------------------- cartão de citação (letra medieval, máquina de escrever)
export const Citacao = ({ plano }) => {
  const f = useCurrentFrame();
  const [texto, obra] = plano.citacao;
  const d = plano.dur;
  const entra = interpolate(f, [2, 18], [0, 1], { ...clamp, easing: EASE });
  const digitaAte = Math.max(36, Math.min(d * 0.68, d - 30));
  const n = Math.floor(interpolate(f, [10, digitaAte], [0, texto.length], clamp));
  const feito = n >= texto.length;
  const obraA = interpolate(f, [digitaAte + 4, digitaAte + 22], [0, 1], { ...clamp, easing: EASE });
  const tam = texto.length < 60 ? 104 : texto.length < 100 ? 90 : 78;
  const visivel = texto.slice(0, n);
  const resto = texto.slice(n);
  const cursor = !feito || (f % 30 < 18);
  return (
    <FundoEscuro img={plano.img}>
      <Atmos tags="poeira na luz" seed={plano.id} img={null} dur={d} />
      <Moldura a={entra} />
      <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center', padding: '0 190px', paddingBottom: 40 }}>
        <div style={{ opacity: entra, transform: `translateY(${(1 - entra) * 18}px)`, textAlign: 'center', width: '100%' }}>
          <div style={{ fontFamily: F.citacao, fontSize: tam, lineHeight: 1.28, color: C.creme, textShadow: '0 3px 10px rgba(0,0,0,.8)', letterSpacing: 1 }}>
            <span>{visivel}</span>
            {cursor && <span style={{ display: 'inline-block', width: 4, height: tam * 0.8, background: C.ouro, marginLeft: 6, verticalAlign: 'middle', opacity: 0.9 }} />}
            <span style={{ visibility: 'hidden' }}>{resto}</span>
          </div>
          <div style={{ width: 360, height: 3, background: C.ouro, margin: '38px auto 22px', opacity: obraA, transform: `scaleX(${obraA})` }} />
          <div style={{ fontFamily: F.obra, fontStyle: 'italic', fontSize: 44, color: '#e0c98f', opacity: obraA, textShadow: '0 2px 8px rgba(0,0,0,.8)' }}>{obra}</div>
        </div>
      </AbsoluteFill>
    </FundoEscuro>
  );
};

// ---------------------------------------------------------------- HUD « LA MISSION » e afins
const Cruz = ({ at, size = 70 }) => {
  const f = useCurrentFrame();
  const t = interpolate(f, [at, at + 12], [0, 1], { ...clamp, easing: EASE });
  return (
    <svg width={size} height={size} viewBox="0 0 70 70">
      <path d="M12 12 L58 58" stroke={C.vermelho} strokeWidth={9} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - Math.min(1, t * 2)} />
      <path d="M58 12 L12 58" stroke={C.vermelho} strokeWidth={9} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - Math.max(0, t * 2 - 1)} />
    </svg>
  );
};
const Visto = ({ at, size = 70 }) => {
  const f = useCurrentFrame();
  const t = interpolate(f, [at, at + 14], [0, 1], { ...clamp, easing: EASE });
  return (
    <svg width={size} height={size} viewBox="0 0 70 70" style={{ filter: `drop-shadow(0 0 ${12 * t}px rgba(127,176,105,.9))` }}>
      <path d="M10 38 L28 56 L60 14" fill="none" stroke={C.verde} strokeWidth={10} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - t} />
    </svg>
  );
};
const Duvida = ({ at, size = 70 }) => {
  const f = useCurrentFrame();
  const a = interpolate(f, [at, at + 10], [0, 1], clamp) * (0.65 + 0.35 * Math.sin(f / 6));
  return <div style={{ width: size, height: size, textAlign: 'center', fontFamily: F.titulo, fontSize: size * 1.1, fontWeight: 700, color: '#d8a24a', opacity: a, lineHeight: `${size}px` }}>?</div>;
};
const Vazio = ({ at, size = 70 }) => {
  const f = useCurrentFrame();
  const a = interpolate(f, [at, at + 8], [0, 1], clamp) * (f % 30 < 15 ? 1 : 0.25);
  return <div style={{ width: size, height: 8, background: 'rgba(230,210,170,.7)', opacity: a, marginTop: size / 2 - 4 }} />;
};
const Celula = ({ s, at }) => (s === 'x' ? <Cruz at={at} /> : s === 'ok' ? <Visto at={at} /> : s === '?' ? <Duvida at={at} /> : s === '-' ? <Vazio at={at} /> : <div style={{ width: 70, height: 70 }} />);

const Carimbo = ({ at, texto, pos }) => {
  const f = useCurrentFrame();
  const t = interpolate(f, [at, at + 7], [0, 1], { ...clamp, easing: Easing.in(Easing.quad) });
  const quica = f > at + 7 ? Math.max(0, Math.sin((f - at - 7) / 2.2)) * Math.max(0, 1 - (f - at - 7) / 14) * 7 : 0;
  return (
    <div style={{ position: 'absolute', ...pos, transform: `rotate(-8deg) scale(${3 - 2 * t}) translateY(${-quica}px)`, opacity: t,
      border: `9px solid ${C.vermelho}`, color: C.vermelho, fontFamily: F.titulo, fontWeight: 700, fontSize: 80, letterSpacing: 8, padding: '4px 34px', borderRadius: 8, background: 'rgba(30,8,4,.35)' }}>{texto}</div>
  );
};

const Titulo = ({ texto, sub }) => {
  const f = useCurrentFrame();
  const a = interpolate(f, [3, 20], [0, 1], { ...clamp, easing: EASE });
  return (
    <div style={{ position: 'absolute', top: 100, left: 0, right: 0, textAlign: 'center', opacity: a }}>
      <div style={{ fontFamily: F.titulo, fontSize: 64, letterSpacing: 16, color: C.ouro, fontWeight: 700 }}>{texto}</div>
      <div style={{ width: 420, height: 3, background: C.ouro, margin: '16px auto 0', opacity: 0.7 }} />
      {sub && <div style={{ fontFamily: F.corpo, fontStyle: 'italic', fontSize: 40, color: '#e8d2a0', marginTop: 14 }}>{sub}</div>}
    </div>
  );
};

const Nome = ({ children, cor = C.creme, at = 0, tam = 54 }) => {
  const f = useCurrentFrame();
  const a = interpolate(f, [at, at + 14], [0, 1], { ...clamp, easing: EASE });
  return <div style={{ fontFamily: F.titulo, fontWeight: 700, fontSize: tam, letterSpacing: 5, color: cor, opacity: a, transform: `translateX(${(1 - a) * -40}px)`, textShadow: '0 2px 8px rgba(0,0,0,.8)' }}>{children}</div>;
};

// ---------------------------------------------------------------- HUD « VICTOIRES PAR LA FORCE / LE PRIX » (003-gandalf)
// cfg: { sub, contador:[de, ate, quadroIni, quadroFim] | null, vazio, linhas:[{nome, ok: quadro|null, prix: string|null, prixAt, pisca}], quarta, seta:{at,t}, rotulo:{at,t}, glow }
const LINHAS = ['UTUMNO', 'COLÈRE', 'NÚMENOR'];
const COL_V = 640, COL_P = 1010;
const Placar = ({ cfg, plano }) => {
  const f = useCurrentFrame();
  const aparece = interpolate(f, [4, 24], [0, 1], { ...clamp, easing: EASE });
  const lin = cfg.linhas;
  const y0 = 365, passo = cfg.quarta ? 128 : 150;
  const nOk = lin.filter((l) => l.ok != null && f >= l.ok).length;
  const ct = cfg.contador;
  const cont = ct ? Math.round(interpolate(f, [ct[2], ct[3]], [ct[0], ct[1]], { ...clamp, easing: EASE })) : nOk;
  const todos = cfg.glow != null ? interpolate(f, [cfg.glow, cfg.glow + 12], [0, 1], clamp) : 0;
  return (
    <FundoEscuro>
      <Moldura a={0.8} h={830} />
      <Titulo texto="VICTOIRES PAR LA FORCE" sub={cfg.sub} />
      <div style={{ position: 'absolute', left: 150, top: 292, width: 400, fontFamily: F.titulo, fontWeight: 700, fontSize: 40, letterSpacing: 6, color: C.ouro, opacity: aparece }}>VICTOIRE</div>
      <div style={{ position: 'absolute', left: COL_P, top: 292, fontFamily: F.titulo, fontWeight: 700, fontSize: 40, letterSpacing: 6, color: C.vermelho, opacity: aparece }}>LE PRIX</div>
      <div style={{ position: 'absolute', right: 150, top: 228, textAlign: 'right', opacity: aparece, fontFamily: F.titulo, fontWeight: 700, fontSize: 96, color: cont === 3 ? C.ouro : C.creme,
        textShadow: cont === 3 ? '0 0 34px rgba(255,210,120,.8)' : '0 4px 14px rgba(0,0,0,.8)' }}>{cont}<span style={{ color: '#8a7550' }}> / 3</span></div>
      {lin.map((l, r) => {
        const y = y0 + r * passo;
        const at = 8 + r * 9;
        const a = interpolate(f, [at, at + 14], [0, 1], { ...clamp, easing: EASE });
        const on = l.ok != null && f >= l.ok;
        const pisca = l.pisca != null && f >= l.pisca ? 0.55 + 0.45 * Math.abs(Math.sin((f - l.pisca) / 5)) : 1;
        const pa = l.prix ? interpolate(f, [l.prixAt ?? l.ok + 8, (l.prixAt ?? l.ok + 8) + 16], [0, 1], { ...clamp, easing: EASE }) : 0;
        return (
          <div key={l.nome} style={{ opacity: pisca }}>
            <div style={{ position: 'absolute', left: 150, top: y, opacity: a, transform: `translateX(${(1 - a) * -40}px)`, fontFamily: F.titulo, fontWeight: 700, fontSize: 56, letterSpacing: 5, color: on ? C.creme : '#8f7d58', textShadow: '0 2px 8px rgba(0,0,0,.8)' }}>{l.nome}</div>
            <div style={{ position: 'absolute', left: COL_V - 40, top: y - 8, opacity: a }}>
              {on ? <Visto at={l.ok} size={82} /> : <div style={{ width: 70, height: 70, marginTop: 4, border: '4px dashed rgba(217,169,74,.45)', borderRadius: 10 }} />}
            </div>
            <div style={{ position: 'absolute', left: COL_P, top: y + 6, opacity: a }}>
              {l.prix ? <div style={{ fontFamily: F.corpo, fontStyle: 'italic', fontWeight: 700, fontSize: l.prix === '?' ? 72 : 46, lineHeight: l.prix === '?' ? '46px' : undefined, color: '#e8d2a0', opacity: pa, transform: `translateY(${(1 - pa) * 14}px)` }}>{l.prix}</div>
                : <div style={{ width: 760, height: 0, borderTop: '3px dashed rgba(217,169,74,.35)', marginTop: 32 }} />}
              {l.prix === '?' && null}
            </div>
            <div style={{ position: 'absolute', left: 150, right: 150, top: y + 86, height: 2, background: 'rgba(217,169,74,.3)', opacity: a }} />
          </div>
        );
      })}
      {cfg.quarta && (() => {
        const y = y0 + lin.length * passo;
        const a = interpolate(f, [cfg.quarta.at, cfg.quarta.at + 16], [0, 1], { ...clamp, easing: EASE });
        const bl = 0.55 + 0.45 * Math.sin(f / 6);
        return (
          <div style={{ opacity: a }}>
            <div style={{ position: 'absolute', left: 150, top: y, fontFamily: F.titulo, fontWeight: 700, fontSize: 56, letterSpacing: 5, color: C.ouro }}>GANDALF</div>
            <div style={{ position: 'absolute', left: COL_V - 40, top: y + 30, width: 80, height: 10, background: 'rgba(230,210,170,.75)', opacity: bl }} />
            <div style={{ position: 'absolute', left: COL_P, top: y + 36, fontFamily: F.corpo, fontStyle: 'italic', fontWeight: 700, fontSize: 46, color: '#e8d2a0' }}>{cfg.quarta.t}</div>
          </div>
        );
      })()}
      {cfg.seta && (() => {
        const t = interpolate(f, [cfg.seta.at, cfg.seta.at + 40], [0, 1], { ...clamp, easing: EASE });
        const ta = interpolate(f, [cfg.seta.at + 30, cfg.seta.at + 48], [0, 1], { ...clamp, easing: EASE });
        return (
          <>
            <svg style={{ position: 'absolute', left: 1770, top: 420, width: 110, height: 400 }} viewBox="0 0 120 400">
              <path d="M60 0 L60 350 M20 310 L60 360 L100 310" stroke={C.vermelho} strokeWidth={12} fill="none" strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - t} />
            </svg>
            <div style={{ position: 'absolute', left: 0, right: 0, top: 770, textAlign: 'center', opacity: ta, fontFamily: F.titulo, fontWeight: 700, fontSize: 66, letterSpacing: 10, color: C.vermelho, textShadow: '0 3px 10px rgba(0,0,0,.85)' }}>{cfg.seta.t}</div>
          </>
        );
      })()}
      {cfg.rotulo && (() => {
        const ta = interpolate(f, [cfg.rotulo.at, cfg.rotulo.at + 16], [0, 1], { ...clamp, easing: EASE });
        return <div style={{ position: 'absolute', left: 0, right: 0, top: 770, textAlign: 'center', opacity: ta, transform: `translateY(${(1 - ta) * 20}px)`, fontFamily: F.titulo, fontWeight: 700, fontSize: 62, letterSpacing: 8, color: C.ouro, textShadow: '0 3px 10px rgba(0,0,0,.85)' }}>{cfg.rotulo.t}</div>;
      })()}
      {todos > 0 && <div style={{ position: 'absolute', left: 120, right: 120, top: y0 - 30, height: passo * lin.length + 30, borderRadius: 30, opacity: todos * 0.2 * (0.7 + 0.3 * Math.sin(f / 5)), background: 'radial-gradient(ellipse, rgba(255,225,150,.8) 0%, rgba(255,225,150,0) 70%)', mixBlendMode: 'screen' }} />}
    </FundoEscuro>
  );
};

// Contador de anos (2063 → 2850, 2851 → 2941)
export const Anos = ({ cfg, plano }) => {
  const f = useCurrentFrame();
  const d = plano.dur;
  const aparece = interpolate(f, [4, 24], [0, 1], { ...clamp, easing: EASE });
  const t = interpolate(f, [12, d - 20], [0, 1], { ...clamp, easing: Easing.bezier(0.3, 0.1, 0.2, 1) });
  const ano = Math.round(cfg.de + (cfg.ate - cfg.de) * t);
  const fin = interpolate(f, [d - 26, d - 12], [0, 1], clamp);
  const larg = 1500 * (cfg.ate - cfg.de) / (cfg.ate - cfg.de) * t;
  return (
    <FundoEscuro>
      <Moldura a={0.8} h={830} />
      <Titulo texto={cfg.titulo} sub={cfg.sub} />
      <div style={{ position: 'absolute', top: 330, left: 0, right: 0, textAlign: 'center', opacity: aparece, fontFamily: F.titulo, fontWeight: 700, fontSize: 250, letterSpacing: 10,
        color: C.creme, textShadow: `0 0 ${30 * fin}px rgba(255,210,120,${0.8 * fin}), 0 5px 18px rgba(0,0,0,.85)` }}>{ano}</div>
      <div style={{ position: 'absolute', left: 210, top: 690, width: 1500, height: 8, background: 'rgba(217,169,74,.25)', borderRadius: 4 }} />
      <div style={{ position: 'absolute', left: 210, top: 690, width: larg, height: 8, background: C.ouro, borderRadius: 4 }} />
      <div style={{ position: 'absolute', left: 210 + larg - 14, top: 674, width: 36, height: 36, borderRadius: '50%', background: C.ouro, boxShadow: '0 0 22px rgba(255,210,120,.9)' }} />
      <div style={{ position: 'absolute', left: 150, top: 735, fontFamily: F.corpo, fontStyle: 'italic', fontWeight: 700, fontSize: 44, color: '#e8d2a0', opacity: aparece }}>{cfg.a}</div>
      <div style={{ position: 'absolute', right: 150, top: 735, textAlign: 'right', fontFamily: F.corpo, fontStyle: 'italic', fontWeight: 700, fontSize: 44, color: C.ouro, opacity: fin }}>{cfg.b}</div>
    </FundoEscuro>
  );
};

export { Placar };
export const HUD = { Placar, Anos };
