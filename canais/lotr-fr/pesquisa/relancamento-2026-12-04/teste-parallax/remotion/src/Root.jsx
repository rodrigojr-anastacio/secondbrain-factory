import React from 'react';
import { Composition } from 'remotion';
import { Trecho, DUR_TOTAL } from './Trecho';

export const Root = () => (
  <>
    <Composition id="A" component={Trecho} defaultProps={{ versao: 'A' }} durationInFrames={DUR_TOTAL} fps={30} width={1920} height={1080} />
    <Composition id="B" component={Trecho} defaultProps={{ versao: 'B' }} durationInFrames={DUR_TOTAL} fps={30} width={1920} height={1080} />
  </>
);
