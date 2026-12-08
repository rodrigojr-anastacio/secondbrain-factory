import React from 'react';
import { Composition } from 'remotion';
import { Take } from './Take';
import en from './tempos-en.json';
import es from './tempos-es.json';
export const Root = () => (
  <>
    <Composition id="en" component={Take} defaultProps={{ lang: 'en' }} durationInFrames={Math.ceil(en.dur * 30)} fps={30} width={1920} height={1080} />
    <Composition id="es" component={Take} defaultProps={{ lang: 'es' }} durationInFrames={Math.ceil(es.dur * 30)} fps={30} width={1920} height={1080} />
  </>
);
