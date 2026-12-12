import React from 'react';
import { Composition, registerRoot } from 'remotion';
import { ThumbnailRepost } from './ThumbnailRepost.jsx';

// Rodada 2 (12/12/2026): letra final → composição. A final = óculos (base C), B final = Eichmann (base A), C final = Damasco (base B).
const MAPA = { A: 'C', B: 'A', C: 'B' };
const Root = () => (
  <>
    <Composition id="ThumbRepost" component={ThumbnailRepost} durationInFrames={1} fps={30} width={1280} height={720} defaultProps={{ variante: 'A' }} />
    {Object.entries(MAPA).map(([final, comp]) => (
      <Composition key={final} id={`ThumbRepostFinal${final}`} component={ThumbnailRepost} durationInFrames={1} fps={30} width={1280} height={720}
        defaultProps={{ variante: comp }} />
    ))}
  </>
);
registerRoot(Root);
