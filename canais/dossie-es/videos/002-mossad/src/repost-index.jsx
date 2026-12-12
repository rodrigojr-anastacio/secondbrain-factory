import React from 'react';
import { Composition, registerRoot } from 'remotion';
import { ThumbnailRepost } from './ThumbnailRepost.jsx';

const Root = () => (
  <Composition id="ThumbRepost" component={ThumbnailRepost} durationInFrames={1} fps={30} width={1280} height={720} defaultProps={{ variante: 'A' }} />
);
registerRoot(Root);
