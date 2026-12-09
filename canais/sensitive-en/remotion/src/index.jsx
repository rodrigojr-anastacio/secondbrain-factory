import React from 'react';
import { Composition, registerRoot } from 'remotion';
import './estilo.js';
import { AmostraMovimento } from './AmostraMovimento.jsx';

// sensitive-en: projeto Remotion base do canal. Composições:
//   AmostraMovimento = 1 exemplo de cada técnica de movimento (09/12/2026), 25 s, 1920x1080, 30 fps.
const Root = () => (
  <>
    <Composition id="AmostraMovimento" component={AmostraMovimento} durationInFrames={750} fps={30} width={1920} height={1080} />
  </>
);
registerRoot(Root);
