import React from 'react';
import { Composition } from 'remotion';
import { Video10 } from './Video10';
import cues from '../../shared/cues10.json';

const dur = Math.ceil(cues.duracao * cues.fps);
export const Root = () => (
  <>
    <Composition id="Video10" component={Video10} durationInFrames={dur} fps={cues.fps} width={1920} height={1080} />
  </>
);
