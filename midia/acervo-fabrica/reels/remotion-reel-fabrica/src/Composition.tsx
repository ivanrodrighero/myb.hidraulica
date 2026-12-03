import { Composition } from "remotion";
import { EndCard } from "./EndCard";
import { Reel, REEL_DURATION } from "./Reel";

export const MyComposition = () => {
  return (
    <>
      <Composition
        id="ReelFabricaMYB"
        component={Reel}
        durationInFrames={REEL_DURATION}
        fps={30}
        width={1080}
        height={1920}
      />
      <Composition
        id="Encerramento"
        component={EndCard}
        durationInFrames={135}
        fps={30}
        width={1080}
        height={1920}
      />
    </>
  );
};
