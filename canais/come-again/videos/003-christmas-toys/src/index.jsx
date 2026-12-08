import React from 'react';
import { Composition, registerRoot } from 'remotion';
import { Linha } from './Video.jsx';
import timeline from './timeline.json';
import gabaritoB2 from './timeline-B2.json';
import demo from './demo.json';
import demoAjustes from './demo-ajustes.json';

// Come Again? (canal come-again). Composições:
//   Video      = src/timeline.json (contrato do storyboard do vídeo; o roteiro.py/build do vídeo sobrescreve)
//   GabaritoB2 = src/timeline-B2.json (amostra B2 aprovada pelo Rodrigo em 29/11/2026: "é esse o padrão que quero"; NÃO editar)
//   Demo       = src/demo.json (1 plano de cada componente; tools/gerar_demo.py)
//   DemoAjustes = src/demo-ajustes.json (08/12/2026: StillParallax limpo em tela cheia, ObjetoAnimado sem giro, VideoCheio, zoom ≤ 1,3, Numero sobre foto;
//                 usa mídia do 002: ln -s ../../videos/002-vintage-candy/public/{img,clips} public/ só para o teste)
const C = ({ id, t }) => <Composition id={id} component={Linha} defaultProps={{ timeline: t }} durationInFrames={t.durationInFrames} fps={t.fps || 30} width={1920} height={1080} />;
const Root = () => (<>
  <C id="Video" t={timeline} />
  <C id="GabaritoB2" t={gabaritoB2} />
  <C id="Demo" t={demo} />
  <C id="DemoAjustes" t={demoAjustes} />
</>);
registerRoot(Root);
