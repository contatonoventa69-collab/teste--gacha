import React from 'react';
import {Composition} from 'remotion';
import {Morro} from './Morro';
export const RemotionRoot: React.FC = () => (<>
  <Composition id="Morro" component={Morro} durationInFrames={150} fps={30} width={1080} height={1920} />
</>);
