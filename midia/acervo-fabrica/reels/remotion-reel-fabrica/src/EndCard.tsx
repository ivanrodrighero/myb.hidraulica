import React from "react";
import {
  AbsoluteFill,
  Easing,
  Interactive,
  interpolate,
  useCurrentFrame,
} from "remotion";
import { LASER, NAVY } from "./parts";

const EASE_OUT = Easing.bezier(0.16, 1, 0.3, 1);

export const EndCard: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill
      style={{
        backgroundColor: NAVY,
        justifyContent: "center",
        paddingLeft: 110,
        paddingRight: 110,
        fontFamily: "Montserrat",
        color: "#ffffff",
      }}
    >
      <Interactive.Div
        name="Linha laser"
        style={{
          height: 8,
          width: 860,
          backgroundColor: LASER,
          boxShadow: `0 0 22px ${LASER}`,
          transformOrigin: "left center",
          scale: interpolate(frame, [0, 14], ["0 1", "1 1"], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
            easing: EASE_OUT,
          }),
        }}
      />
      <Interactive.Div
        name="Marca"
        style={{
          marginTop: 48,
          fontWeight: 900,
          fontSize: 112,
          lineHeight: 0.98,
          letterSpacing: "-0.03em",
          opacity: interpolate(frame, [4, 16], [0, 1], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
          }),
          translate: interpolate(frame, [4, 18], ["0px 40px", "0px 0px"], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
            easing: EASE_OUT,
          }),
        }}
      >
        MYB Soluções Hidráulicas
      </Interactive.Div>
      <Interactive.Div
        name="Proposta"
        style={{
          marginTop: 32,
          fontWeight: 600,
          fontSize: 48,
          lineHeight: 1.2,
          color: "#d9e4f2",
          opacity: interpolate(frame, [12, 24], [0, 1], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
          }),
        }}
      >
        Kits hidráulicos prontos para construtoras
      </Interactive.Div>
      <Interactive.Div
        name="Chamada"
        style={{
          marginTop: 64,
          alignSelf: "flex-start",
          backgroundColor: LASER,
          fontWeight: 800,
          fontSize: 50,
          padding: "24px 40px",
          opacity: interpolate(frame, [22, 30], [0, 1], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
          }),
          scale: interpolate(frame, [22, 34], [0.86, 1], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
            easing: Easing.spring({ damping: 12 }),
            output: "perceptual-scale",
          }),
        }}
      >
        Peça seu orçamento
      </Interactive.Div>
    </AbsoluteFill>
  );
};
