import React from 'react';
import { Composition } from 'remotion';
import { Video9 } from './Video9';
import cues from '../../shared/cues9.json';

const dur = Math.ceil(cues.duracao * cues.fps);
export const Root = () => (
  <>
    <Composition id="Video9" component={Video9} durationInFrames={dur} fps={cues.fps} width={1920} height={1080} />
  </>
);
