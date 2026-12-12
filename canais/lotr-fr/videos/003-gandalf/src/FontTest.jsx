import React from 'react';
import { AbsoluteFill } from 'remotion';
import { loadFont as a } from '@remotion/google-fonts/IMFellEnglish';
import { loadFont as b } from '@remotion/google-fonts/UncialAntiqua';
import { loadFont as c } from '@remotion/google-fonts/MedievalSharp';
import { loadFont as d } from '@remotion/google-fonts/Almendra';
import { loadFont as e } from '@remotion/google-fonts/IMFellFrenchCanon';
import { loadFont as g } from '@remotion/google-fonts/CormorantGaramond';
const L = [
  ['IM Fell English', a('italic', { subsets: ['latin'] }).fontFamily],
  ['Uncial Antiqua', b('normal', { subsets: ['latin'] }).fontFamily],
  ['MedievalSharp', c('normal', { subsets: ['latin'] }).fontFamily],
  ['Almendra', d('normal', { subsets: ['latin'] }).fontFamily],
  ['IM Fell French Canon', e('italic', { subsets: ['latin'] }).fontFamily],
];
const Q = "« Un seul resta fidèle… Radagast, le quatrième, s'éprit des bêtes et des oiseaux, et délaissa Elfes et Hommes. »";
export const FontTest = () => (
  <AbsoluteFill style={{ background: '#1a130c', padding: 30, gap: 14 }}>
    {L.map(([n, f]) => (
      <div key={n} style={{ borderBottom: '1px solid #5a4630', paddingBottom: 8 }}>
        <div style={{ color: '#8a7550', fontSize: 22, fontFamily: 'sans-serif' }}>{n}</div>
        <div style={{ color: '#f1e3c0', fontFamily: f, fontSize: 52, lineHeight: 1.25 }}><span style={{ color: '#d9a94a', fontSize: 84 }}>«</span>{Q.slice(2)}</div>
      </div>
    ))}
  </AbsoluteFill>
);
