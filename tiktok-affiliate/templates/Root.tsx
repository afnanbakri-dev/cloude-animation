import React from 'react';
import {Composition} from 'remotion';
import {ClipOverlay, calculateClipOverlay} from './ClipOverlay';
import {ProblemSolution, calculateProblemSolution} from './ProblemSolution';
import {ProductShowcase, calculateProductShowcase} from './ProductShowcase';
import {STORY_SECONDS, StoryHorror, calculateStoryHorror} from './StoryHorror';
import {FPS, HEIGHT, WIDTH} from './shared/theme';
import type {TemplateProps} from './shared/types';

// Tukar produk lalai di Studio di sini, atau guna: npm run render -- <Template> <folder-produk>
const defaultProps: TemplateProps = {product: 'contoh-botol-air', showSafeZone: false};

export const RemotionRoot: React.FC = () => (
  <>
    <Composition
      id="ProductShowcase"
      component={ProductShowcase}
      width={WIDTH}
      height={HEIGHT}
      fps={FPS}
      durationInFrames={18 * FPS}
      defaultProps={defaultProps}
      calculateMetadata={calculateProductShowcase}
    />
    <Composition
      id="ProblemSolution"
      component={ProblemSolution}
      width={WIDTH}
      height={HEIGHT}
      fps={FPS}
      durationInFrames={18 * FPS}
      defaultProps={defaultProps}
      calculateMetadata={calculateProblemSolution}
    />
    <Composition
      id="ClipOverlay"
      component={ClipOverlay}
      width={WIDTH}
      height={HEIGHT}
      fps={FPS}
      durationInFrames={15 * FPS}
      defaultProps={defaultProps}
      calculateMetadata={calculateClipOverlay}
    />
    <Composition
      id="StoryHorror"
      component={StoryHorror}
      width={WIDTH}
      height={HEIGHT}
      fps={FPS}
      durationInFrames={Math.round(STORY_SECONDS * FPS)}
      defaultProps={{...defaultProps, product: 'clearlab-sulfur-lotion'}}
      calculateMetadata={calculateStoryHorror}
    />
  </>
);
