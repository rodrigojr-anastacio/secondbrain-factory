import React from 'react';
import { Composition, registerRoot } from 'remotion';
import { ThumbRepost } from './ThumbRepost.jsx';

// Entrada só das thumbs do repost de 12/12/2026 (não carrega a timeline do vídeo).
const Root = () => (
  <Composition id="ThumbRepost" component={ThumbRepost} durationInFrames={1} fps={30} width={1280} height={720}
    defaultProps={{ variante: 'A' }} />
);
registerRoot(Root);
