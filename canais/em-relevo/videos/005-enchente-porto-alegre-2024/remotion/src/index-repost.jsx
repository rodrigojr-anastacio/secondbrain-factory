import React from 'react';
import { registerRoot, Composition } from 'remotion';
import { ThumbRepost } from './ThumbRepost';
const RootRepost = () => (
  <>
    {['A', 'B', 'C'].map((v) => (
      <Composition key={v} id={`Repost${v}`} component={ThumbRepost} defaultProps={{ v }} durationInFrames={1} fps={30} width={1920} height={1080} />
    ))}
  </>
);
registerRoot(RootRepost);
