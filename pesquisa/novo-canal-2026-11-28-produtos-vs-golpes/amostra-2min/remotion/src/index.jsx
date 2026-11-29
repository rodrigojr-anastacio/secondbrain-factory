import React from 'react';
import { Composition, registerRoot } from 'remotion';
import { Linha } from './Video.jsx';
import timeline from './timeline.json';
import timelineA from './timeline-A.json';
import timelineB from './timeline-B.json';
import timelineB2 from './timeline-B2.json';
import demo from './demo.json';

// Composições: Video = src/timeline.json (contrato do storyboard); VideoA/VideoB = timeline-A/B.json (amostra com clipe IA × com still);
// VideoB2 = B com trechos de vídeo real (tools/b2.py); Demo = 1 plano de cada componente (src/demo.json).
const C = ({ id, t }) => <Composition id={id} component={Linha} defaultProps={{ timeline: t }} durationInFrames={t.durationInFrames} fps={t.fps || 30} width={1920} height={1080} />;
const Root = () => (<>
  <C id="Video" t={timeline} />
  <C id="VideoA" t={timelineA} />
  <C id="VideoB" t={timelineB} />
  <C id="VideoB2" t={timelineB2} />
  <C id="Demo" t={demo} />
</>);
registerRoot(Root);
