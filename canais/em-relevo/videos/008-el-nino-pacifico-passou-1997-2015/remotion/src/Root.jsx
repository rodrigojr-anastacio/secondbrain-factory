import React from 'react';
import { Composition } from 'remotion';
import { Video8 } from './Video8';
import { Thumb } from './Thumb';
import cues from '../../shared/cues8.json';

const dur = Math.ceil(cues.duracao * cues.fps);
export const Root = () => (
  <>
    <Composition id="Video8" component={Video8} durationInFrames={dur} fps={cues.fps} width={1920} height={1080} />
    {['A', 'B', 'C'].map((v) => <Composition key={v} id={`Thumb${v}`} component={Thumb} durationInFrames={1} fps={30} width={1920} height={1080} defaultProps={{ v }} />)}
  </>
);
