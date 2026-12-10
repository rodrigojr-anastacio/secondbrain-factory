import React from 'react';
import { Composition, registerRoot } from 'remotion';
import './estilo.js';
import { Video } from './Video.jsx';
import tl from './timeline.json';

// sensitive-en/001-notice-everything: composição do vídeo (timeline.json gerado por tools/build.py)
const Root = () => (
  <Composition id="Video" component={Video} durationInFrames={tl.durationInFrames} fps={tl.fps} width={1920} height={1080} />
);
registerRoot(Root);
