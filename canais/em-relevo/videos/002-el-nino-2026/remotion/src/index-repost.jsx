// Entrada só das thumbs do repost de 12/12/2026 (não mexe no Root.jsx do vídeo).
import React from 'react';
import { Composition, registerRoot } from 'remotion';
import { ThumbRepost } from './ThumbRepost';

const RootRepost = () => (
  <>
    {['A', 'B', 'C'].map((v) => (
      <Composition key={v} id={`Repost${v}`} component={ThumbRepost} durationInFrames={1} fps={30} width={1920} height={1080} defaultProps={{ v }} />
    ))}
  </>
);
registerRoot(RootRepost);
