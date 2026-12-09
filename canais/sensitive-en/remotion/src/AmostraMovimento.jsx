import React from 'react';
import { AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { fadeIO, lin } from './estilo.js';
import { Parallax } from './componentes/Parallax.jsx';
import { KenBurns } from './componentes/KenBurns.jsx';
import { VideoReal, FotoReal } from './componentes/Reais.jsx';
import { Cartela, Legenda } from './componentes/Texto.jsx';
import { Chuva, LuzRespira, Poeira, Nevoa } from './componentes/Atmosfera.jsx';
import { PintaAquarela } from './componentes/PintaAquarela.jsx';

/* AmostraMovimento (09/12/2026): ~25 s, um exemplo de cada técnica de movimento do canal, para o Rodrigo escolher.
   0–5,6 s Parallax 2.5D (P01 + Mira recortada) com Chuva e LuzRespira | 4,8–10,4 s VideoReal (Pexels, gradado) |
   10–13,4 s Cartela silenciosa | 13–18,6 s KenBurns S03 + Poeira | 18–23,2 s FotoReal (Pexels, gradada) |
   20,8–25 s PintaAquarela → S04 + Nevoa. Legenda o tempo todo (pausa na cartela). Áudio: só piano (tools/piano.py), sem SFX. */

// Trecho: Sequence com dissolve de entrada (a anterior continua por baixo até o fim do dissolve) e saída opcional.
const Trecho = ({ de, dur, entra = 18, sai = 0, children }) => (
  <Sequence from={de} durationInFrames={dur}>
    <Dissolve dur={dur} entra={entra} sai={sai}>{children}</Dissolve>
  </Sequence>
);
const Dissolve = ({ dur, entra, sai, children }) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ opacity: fadeIO(f, dur, entra, sai) }}>{children}</AbsoluteFill>;
};

// Vidros da janela do P01 (px no quadro 1920x1080; a moldura fica sem chuva)
const VIDROS = [
  { x: 645, y: 38, w: 173, h: 534 },
  { x: 858, y: 38, w: 694, h: 534 },
  { x: 1595, y: 38, w: 163, h: 534 },
];

export const FALAS = [
  { de: 0.5, ate: 2.9, texto: 'Your friend says, “I’m fine.”' },
  { de: 3.1, ate: 4.9, texto: 'The words are right.' },
  { de: 5.1, ate: 6.7, texto: 'But her voice dropped' },
  { de: 6.8, ate: 8.1, texto: 'half a note.' },
  { de: 8.3, ate: 9.9, texto: 'Nobody else caught it.' },
  { de: 13.6, ate: 15.0, texto: 'You did.' },
  { de: 15.2, ate: 17.0, texto: 'You always do.' },
  { de: 17.4, ate: 18.9, texto: 'It’s not a gift.' },
  { de: 19.0, ate: 20.6, texto: 'It’s not a flaw.' },
  { de: 21.0, ate: 22.6, texto: 'It’s a brain built' },
  { de: 22.7, ate: 24.4, texto: 'to go deeper.' },
];

const FimPreto = () => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  return <AbsoluteFill style={{ background: '#05070c', opacity: lin(f, durationInFrames - 15, durationInFrames) }} />;
};

export const AmostraMovimento = () => (
  <AbsoluteFill style={{ background: '#0b0e15' }}>
    <Trecho de={0} dur={168} entra={12}>
      <Parallax fundo="img/P01-fundo.jpg" zoomDe={1.03} zoomAte={1.1} panX={[0, -40]} origem="45% 50%"
        camadas={[{ src: 'img/P01-mira.png', x: -428, y: -50, altura: 1160, fator: 1.15,
          estilo: { filter: 'brightness(0.56) saturate(0.82) contrast(0.95)' } }]}>
        <Chuva areas={VIDROS} n={70} />
        <LuzRespira x={143} y={420} raio={300} periodo={5} min={0.3} max={0.62} />
      </Parallax>
    </Trecho>

    <Trecho de={144} dur={168} entra={24}>
      <VideoReal src="img/video-15161525.mp4" inicio={45} grade={{ brilho: 1.1, contraste: 0.85 }} />
    </Trecho>

    <Trecho de={300} dur={102} entra={12}>
      <Cartela rotulo="SIGN 1" frase="You hear what isn’t said." />
    </Trecho>

    <Trecho de={390} dur={168} entra={18}>
      <KenBurns src="img/S03-solidao.jpg" zoomDe={1.0} zoomAte={1.08} derivaX={[0, -34]} origem="40% 40%">
        <Poeira cx={760} cy={430} rx={330} ry={300} n={70} />
        <LuzRespira x={755} y={190} raio={240} periodo={6} min={0.15} max={0.32} cor="255,200,130" />
      </KenBurns>
    </Trecho>

    <Trecho de={540} dur={156} entra={18}>
      <FotoReal src="img/foto-9768137.jpg" zoomDe={1.03} zoomAte={1.1} origem="40% 45%" grade={{ brilho: 0.62, contraste: 0.8 }} />
    </Trecho>

    <Sequence from={624} durationInFrames={126}>
      <PintaAquarela src="img/S04-paz.jpg" quadros={66} forcaPigmento={0.32} pigmento="70,52,36" zoomDe={1.0} zoomAte={1.05} derivaX={[0, -20]}>
        <Nevoa inicio={50} entrada={36} opacidade={0.7} velocidade={1.1} topo={-70}
          mascara="linear-gradient(to right, transparent 30%, #000 58%)" />
      </PintaAquarela>
    </Sequence>

    <Sequence from={735} durationInFrames={15}><FimPreto /></Sequence>
    <Legenda falas={FALAS} />
    <Audio src={staticFile('audio/piano.wav')} />
  </AbsoluteFill>
);
