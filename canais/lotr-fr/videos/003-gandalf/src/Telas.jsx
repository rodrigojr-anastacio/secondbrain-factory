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

// Tabela: colunas (null = coluna única) e linhas {nome, cells:[estado], at:[quadro]}
const COL_X = [980, 1480];
const Quadro = ({ cfg, plano }) => {
  const f = useCurrentFrame();
  const d = plano.dur;
  const split = cfg.split ? interpolate(f, [4, 26], [0, 1], { ...clamp, easing: EASE }) : 1;
  const cols = cfg.cols;
  const linhas = cfg.rows;
  const yBase = linhas.length > 2 ? 400 : 480, passo = linhas.length > 2 ? 140 : 160;
  const glow = cfg.glow ? interpolate(f, [cfg.glow, cfg.glow + 10], [0, 1], clamp) * (0.7 + 0.3 * Math.sin(f / 5)) : 0;
  return (
    <FundoEscuro>
      <Moldura a={0.8} h={830} />
      <Titulo texto="LA MISSION" sub={cfg.sub} />
      {cols && cols.map((c, i) => (
        <div key={c} style={{ position: 'absolute', left: COL_X[i] - 220, width: 440, top: linhas.length > 2 ? 300 : 370, textAlign: 'center', fontFamily: F.titulo, fontWeight: 700, fontSize: 50, letterSpacing: 6,
          color: i === 0 ? C.azul : C.verde, opacity: split, transform: `translateX(${(1 - split) * (i === 0 ? 300 : -300)}px)`, textShadow: '0 2px 8px rgba(0,0,0,.8)' }}>{c}</div>
      ))}
      {linhas.map((l, r) => {
        const y = yBase + r * passo;
        const at = l.rowAt ?? 8 + r * 10;
        const sty = l.dim ? 0.45 : 1;
        return (
          <div key={l.nome}>
            <div style={{ position: 'absolute', left: 170, top: y, opacity: sty }}><Nome at={at} cor={l.nome === 'RADAGAST' ? C.ouro : C.creme}>{l.nome}</Nome></div>
            <div style={{ position: 'absolute', left: 160, right: 160, top: y + 78, height: 2, background: 'rgba(217,169,74,.35)' }} />
            {(cols ? cols : ['']).map((_, i) => (
              <div key={i} style={{ position: 'absolute', left: (cols ? COL_X[i] : 1500) - 35, top: y - 6, opacity: split }}>
                <Celula s={l.cells?.[i]} at={l.at?.[i] ?? 30} />
              </div>
            ))}
            {l.rotulo && <div style={{ position: 'absolute', left: COL_X[1] + 60, top: y + 4, fontFamily: F.corpo, fontStyle: 'italic', fontWeight: 700, fontSize: 44, color: '#e8d2a0', opacity: interpolate(f, [l.rotulo.at, l.rotulo.at + 12], [0, 1], clamp) }}>{l.rotulo.t}</div>}
          </div>
        );
      })}
      {cfg.glow && <div style={{ position: 'absolute', left: COL_X[0] - 300, width: COL_X[1] - COL_X[0] + 600, top: yBase + (linhas.length - 1) * passo - 50, height: 170, borderRadius: 30, opacity: glow * 0.55,
        background: `radial-gradient(ellipse, rgba(255,225,150,.8) 0%, rgba(255,225,150,0) 70%)`, mixBlendMode: 'screen' }} />}
      {cfg.stamp && <Carimbo at={cfg.stamp.at} texto={cfg.stamp.t} pos={cols ? { left: COL_X[0] - 150, top: yBase + 78 } : { right: 150, top: yBase - 70 }} />}
    </FundoEscuro>
  );
};

// Tabela dos Istari (P019)
export const TabelaIstari = ({ plano }) => {
  const f = useCurrentFrame();
  const d = plano.dur;
  const L = [['GANDALF', 'MANWË & VARDA', 0.08], ['SAROUMANE', 'AULË', 0.3], ['LES MAGES BLEUS', 'OROMË', 0.52], ['RADAGAST', 'YAVANNA', 0.8]];
  return (
    <FundoEscuro>
      <Moldura a={0.8} h={830} />
      <Titulo texto="TABLE DES ISTARI" />
      {L.map(([m, v, fr], i) => {
        const at = Math.floor(d * fr);
        const a = interpolate(f, [at, at + 16], [0, 1], { ...clamp, easing: EASE });
        const rad = m === 'RADAGAST';
        const brilho = rad ? interpolate(f, [at + 12, at + 30], [0, 1], clamp) * (0.75 + 0.25 * Math.sin(f / 6)) : 0;
        const y = 300 + i * 150;
        return (
          <div key={m} style={{ position: 'absolute', left: 180, right: 180, top: y, height: 110, opacity: a, transform: `translateX(${(1 - a) * -60}px)` }}>
            {rad && <div style={{ position: 'absolute', inset: -14, borderRadius: 24, background: 'radial-gradient(ellipse, rgba(255,225,150,.55) 0%, rgba(255,225,150,0) 72%)', opacity: brilho, mixBlendMode: 'screen' }} />}
            <div style={{ position: 'absolute', left: 0, top: 18, fontFamily: F.titulo, fontWeight: 700, fontSize: 56, letterSpacing: 4, color: rad ? C.ouro : C.creme }}>{m}</div>
            <svg style={{ position: 'absolute', left: 740, top: 38, width: 160, height: 40 }} viewBox="0 0 160 40"><path d="M0 20 L130 20 M112 6 L132 20 L112 34" stroke={C.ouro} strokeWidth={5} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>
            <div style={{ position: 'absolute', left: 940, top: 18, fontFamily: F.titulo, fontWeight: 700, fontSize: 56, letterSpacing: 4, color: rad ? C.verde : '#d9c9a0' }}>{v}</div>
            <div style={{ position: 'absolute', left: 0, right: 0, bottom: 0, height: 2, background: 'rgba(217,169,74,.35)' }} />
          </div>
        );
      })}
    </FundoEscuro>
  );
};

// Contador « LES APPELS n/3 »
const NOS = ['FINGON', 'BEREN', 'RADAGAST'];
export const Appels = ({ cfg, plano }) => {
  const f = useCurrentFrame();
  const d = plano.dur;
  const acende = cfg.acende; // quadros em que cada chamado acende (null = apagado)
  const n = acende.filter((x) => x != null && f >= x).length;
  const aparece = interpolate(f, [4, 24], [0, 1], { ...clamp, easing: EASE });
  return (
    <FundoEscuro>
      <Moldura a={0.8} h={830} />
      <Titulo texto="LES APPELS" sub={cfg.sub} />
      <div style={{ position: 'absolute', top: 290, left: 0, right: 0, textAlign: 'center', fontFamily: F.titulo, fontWeight: 700, fontSize: 190, color: n === 3 ? C.ouro : C.creme, opacity: aparece,
        textShadow: n === 3 ? '0 0 40px rgba(255,210,120,.8)' : '0 4px 14px rgba(0,0,0,.8)' }}>{n} <span style={{ color: '#8a7550' }}>/</span> 3</div>
      <div style={{ position: 'absolute', top: cfg.cadeia ? 560 : 610, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 150 }}>
        {NOS.map((nm, i) => {
          const at = acende[i];
          const on = at != null && f >= at;
          const t = at == null ? 0 : interpolate(f, [at, at + 14], [0, 1], { ...clamp, easing: EASE });
          return (
            <div key={nm} style={{ textAlign: 'center', width: 330, opacity: aparece }}>
              <div style={{ width: 120, height: 120, borderRadius: '50%', margin: '0 auto', border: `6px solid ${on ? C.ouro : '#6c5a3a'}`, background: on ? `rgba(217,169,74,${0.25 + 0.35 * t})` : 'rgba(20,14,8,.5)',
                boxShadow: on ? `0 0 ${40 * t}px rgba(255,210,120,.8)` : 'none', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                {on ? <Visto at={at} size={78} /> : <span style={{ fontFamily: F.titulo, fontSize: 56, color: '#6c5a3a' }}>{i + 1}</span>}
              </div>
              <div style={{ fontFamily: F.titulo, fontWeight: 700, fontSize: 40, letterSpacing: 4, marginTop: 18, color: on ? C.creme : '#6c5a3a' }}>{cfg.rotulos ? nm : (on ? nm : ['1er appel', '2e appel', '3e appel'][i])}</div>
            </div>
          );
        })}
      </div>
      {cfg.cadeia && (
        <div style={{ position: 'absolute', top: 790, left: 0, right: 0, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 38 }}>
          {['BÊTES', 'OISEAUX', 'AIGLES'].map((nm, i) => {
            const at = 10 + i * Math.floor(d * 0.2);
            const a = interpolate(f, [at, at + 14], [0, 1], { ...clamp, easing: EASE });
            return (
              <React.Fragment key={nm}>
                {i > 0 && <svg width={110} height={40} viewBox="0 0 110 40" style={{ opacity: a }}><path d="M0 20 L90 20 M72 6 L92 20 L72 34" stroke={C.ouro} strokeWidth={6} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>}
                <div style={{ fontFamily: F.titulo, fontWeight: 700, fontSize: 54, letterSpacing: 5, color: i === 2 ? C.ouro : C.creme, opacity: a, transform: `translateY(${(1 - a) * 22}px)` }}>{nm}</div>
              </React.Fragment>
            );
          })}
        </div>
      )}
    </FundoEscuro>
  );
};

// Seta « YAVANNA appelle → MANWË sauvé » (P071)
export const SetaMissao = ({ plano }) => {
  const f = useCurrentFrame();
  const a1 = interpolate(f, [6, 24], [0, 1], { ...clamp, easing: EASE });
  const seta = interpolate(f, [26, 64], [0, 1], { ...clamp, easing: EASE });
  const a2 = interpolate(f, [60, 80], [0, 1], { ...clamp, easing: EASE });
  return (
    <FundoEscuro>
      <Moldura a={0.8} h={830} />
      <Titulo texto="LA MISSION" sub="le jour où les deux colonnes se rejoignent" />
      <div style={{ position: 'absolute', left: 190, top: 430, width: 520, textAlign: 'center', opacity: a1, transform: `scale(${0.9 + 0.1 * a1})` }}>
        <div style={{ fontFamily: F.titulo, fontWeight: 700, fontSize: 84, letterSpacing: 6, color: C.verde }}>YAVANNA</div>
        <div style={{ fontFamily: F.corpo, fontStyle: 'italic', fontWeight: 700, fontSize: 48, color: '#e8d2a0', marginTop: 14 }}>son serviteur appelle</div>
      </div>
      <svg style={{ position: 'absolute', left: 730, top: 470, width: 460, height: 120 }} viewBox="0 0 460 120">
        <path d="M0 60 L400 60 M360 20 L420 60 L360 100" stroke={C.ouro} strokeWidth={10} fill="none" strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - seta} />
      </svg>
      <div style={{ position: 'absolute', left: 1210, top: 430, width: 520, textAlign: 'center', opacity: a2, transform: `scale(${0.9 + 0.1 * a2})` }}>
        <div style={{ fontFamily: F.titulo, fontWeight: 700, fontSize: 84, letterSpacing: 6, color: C.azul }}>MANWË</div>
        <div style={{ fontFamily: F.corpo, fontStyle: 'italic', fontWeight: 700, fontSize: 48, color: '#e8d2a0', marginTop: 14 }}>son serviteur est sauvé</div>
      </div>
    </FundoEscuro>
  );
};

export const HUD = { Quadro };
