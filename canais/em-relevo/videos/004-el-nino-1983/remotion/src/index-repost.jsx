// Repost 12/12/2026: 3 thumbs novas (A/B/C) do 004 (El Niño 1983). Arquivo novo; não mexe no Root.jsx do vídeo.
import React from 'react';
import { registerRoot, Composition } from 'remotion';
import { ThumbRepost } from './ThumbRepost';
const Root = () => (
  <>
    {['A', 'B', 'C', 'B2', 'C3', 'B3'].map((v) => (
      <Composition key={v} id={`Repost${v}`} component={ThumbRepost} defaultProps={{ v }} width={1920} height={1080} fps={30} durationInFrames={1} />
    ))}
  </>
);
registerRoot(Root);
