// Entrada só do repost 12/12/2026: composições RepostA/B/C (1920×1080)
import React from 'react';
import { registerRoot, Composition } from 'remotion';
import { ThumbRepost } from './ThumbRepost.jsx';

const Root = () => (
  <>
    {['A', 'B', 'C'].map((v) => (
      <Composition key={v} id={`Repost${v}`} component={ThumbRepost} durationInFrames={1} fps={30} width={1920} height={1080} defaultProps={{ v }} />
    ))}
  </>
);
registerRoot(Root);
