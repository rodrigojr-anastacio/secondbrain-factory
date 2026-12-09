import React from 'react';
import { Composition } from 'remotion';
import { Video11 } from './Video11';
import cues from '../../shared/cues11.json';

const dur = Math.ceil(cues.duracao * cues.fps);
export const Root = () => (
  <>
    <Composition id="Video11" component={Video11} durationInFrames={dur} fps={cues.fps} width={1920} height={1080} />
  </>
);
