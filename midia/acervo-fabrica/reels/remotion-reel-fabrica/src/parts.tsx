import { loadFont } from "@remotion/fonts";
import { Video } from "@remotion/media";
import React from "react";
import {
  AbsoluteFill,
  Easing,
  Img,
  Interactive,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

loadFont({
  family: "Montserrat",
  url: staticFile("Montserrat.ttf"),
  weight: "100 900",
});

export const NAVY = "#0b2545";
export const LASER = "#ff2d3d";
const EASE_OUT = Easing.bezier(0.16, 1, 0.3, 1);

/** Photo with a slow push-in or pull-out (Ken Burns). */
export const PhotoShot: React.FC<{ src: string; zoomIn?: boolean }> = ({
  src,
  zoomIn = true,
}) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  return (
    <AbsoluteFill style={{ backgroundColor: NAVY, overflow: "hidden" }}>
      <Img
        name="Foto"
        src={staticFile(src)}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          scale: interpolate(
            frame,
            [0, durationInFrames],
            zoomIn ? [1.0, 1.1] : [1.1, 1.0],
            { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
          ),
        }}
      />
    </AbsoluteFill>
  );
};

/** Vertical footage filling the frame. */
export const TallVideo: React.FC<{
  src: string;
  trimBefore: number;
  volume?: number;
}> = ({ src, trimBefore, volume = 0 }) => (
  <AbsoluteFill style={{ backgroundColor: NAVY }}>
    <Video
      name="Vídeo vertical"
      src={staticFile(src)}
      trimBefore={trimBefore}
      volume={volume}
      muted={volume === 0}
      style={{ width: "100%", height: "100%", objectFit: "cover" }}
    />
  </AbsoluteFill>
);

/** Landscape footage recomposed for 9:16: blurred fill behind, sharp clip centred. */
export const WideVideo: React.FC<{
  src: string;
  background: string;
  trimBefore: number;
}> = ({ src, background, trimBefore }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  return (
    <AbsoluteFill style={{ backgroundColor: NAVY, overflow: "hidden" }}>
      <Img
        name="Fundo desfocado"
        src={staticFile(background)}
        style={{ width: "100%", height: "100%", objectFit: "cover" }}
      />
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center" }}>
        <Video
          name="Vídeo horizontal"
          src={staticFile(src)}
          trimBefore={trimBefore}
          muted
          style={{
            width: 1080,
            height: 760,
            objectFit: "cover",
            marginTop: 220,
            boxShadow: "0 30px 80px rgba(0,0,0,0.45)",
            scale: interpolate(frame, [0, durationInFrames], [1.0, 1.06], {
              extrapolateLeft: "clamp",
              extrapolateRight: "clamp",
            }),
          }}
        />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/**
 * Headline over a top scrim. Text rises out of a mask; a laser-red rule draws under it.
 * `instant` shows it fully on frame 0 (the hook is also the thumbnail).
 */
export const Headline: React.FC<{ children: React.ReactNode; instant?: boolean }> = ({
  children,
  instant = false,
}) => {
  const frame = useCurrentFrame();
  const start = instant ? -100 : 2;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(11,37,69,0.92) 0%, rgba(11,37,69,0.72) 26%, rgba(11,37,69,0) 52%)",
        }}
      />
      <div style={{ position: "absolute", left: 110, top: 300, width: 800 }}>
        <div style={{ overflow: "hidden", paddingBottom: 8 }}>
          <Interactive.Div
            name="Título"
            style={{
              fontFamily: "Montserrat",
              fontWeight: 900,
              fontSize: 88,
              lineHeight: 1.02,
              letterSpacing: "-0.025em",
              color: "#ffffff",
              textWrap: "balance",
              textShadow: "0 4px 24px rgba(0,0,0,0.35)",
              translate: interpolate(frame, [start, start + 12], ["0px 110%", "0px 0%"], {
                extrapolateLeft: "clamp",
                extrapolateRight: "clamp",
                easing: EASE_OUT,
              }),
            }}
          >
            {children}
          </Interactive.Div>
        </div>
        <Interactive.Div
          name="Linha laser"
          style={{
            marginTop: 22,
            height: 8,
            width: 180,
            backgroundColor: LASER,
            boxShadow: `0 0 18px ${LASER}`,
            transformOrigin: "left center",
            scale: interpolate(frame, [start + 6, start + 18], ["0 1", "1 1"], {
              extrapolateLeft: "clamp",
              extrapolateRight: "clamp",
              easing: EASE_OUT,
            }),
          }}
        />
      </div>
    </AbsoluteFill>
  );
};

/** Signature moment: a laser-level line sweeps the frame, echoing the laser in the site photo. */
export const LaserSweep: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <Interactive.Div
        name="Varredura laser"
        style={{
          position: "absolute",
          left: 0,
          width: 1080,
          height: 6,
          backgroundColor: LASER,
          boxShadow: `0 0 30px 6px ${LASER}`,
          top: interpolate(frame, [0, 14], [1920, 1478], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
            easing: EASE_OUT,
          }),
          opacity: interpolate(frame, [0, 2, 30, 44], [0, 1, 1, 0], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
          }),
        }}
      />
      <AbsoluteFill
        style={{
          backgroundColor: "#ffffff",
          opacity: interpolate(frame, [0, 2, 8], [0.0, 0.35, 0], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
          }),
        }}
      />
    </AbsoluteFill>
  );
};
