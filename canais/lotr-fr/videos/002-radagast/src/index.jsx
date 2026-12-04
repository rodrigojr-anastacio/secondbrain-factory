import React from 'react';
import { Composition, registerRoot } from 'remotion';
import { Radagast } from './Video.jsx';
import { FontTest } from './FontTest.jsx';
import { Thumbnail } from './Thumbnail.jsx';
import timeline from './timeline.json';

const Root = () => (
  <>
    <Composition id="Radagast" component={Radagast} durationInFrames={timeline.frames} fps={30} width={1920} height={1080} />
    <Composition id="Thumbnail" component={Thumbnail} durationInFrames={1} fps={30} width={1280} height={720} defaultProps={{ variante: 'A' }} />
    <Composition id="FontTest" component={FontTest} durationInFrames={1} fps={30} width={1920} height={1080} />
  </>
);
registerRoot(Root);
