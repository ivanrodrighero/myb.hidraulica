import { Audio } from "@remotion/media";
import React from "react";
import { AbsoluteFill, interpolate, Sequence, Series, staticFile } from "remotion";
import { EndCard } from "./EndCard";
import { Headline, LaserSweep, PhotoShot, TallVideo, WideVideo } from "./parts";

// 30 fps, 120 BPM: one beat = 15 frames. Every cut sits on a beat.
// Cut frames: 90 165 285 375 465 525 585 645 | 705 (signature) | 795 (end card)
const CUTS = [90, 165, 285, 375, 465, 525, 585, 645];
const HEADLINE_FRAMES = [90, 165, 285, 375, 465, 525, 585, 645, 705];

export const REEL_DURATION = 930;

export const Reel: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b2545" }}>
      <Series>
        <Series.Sequence name="Gancho: fábrica" durationInFrames={90}>
          <PhotoShot src="media/linha_montagem_vista_aerea.jpg" />
          <Headline instant>Kit hidráulico pronto de fábrica</Headline>
        </Series.Sequence>
        <Series.Sequence name="Peças em série" durationInFrames={75}>
          <TallVideo src="media/conexoes.mp4" trimBefore={330} />
          <Headline>Peças preparadas em série</Headline>
        </Series.Sequence>
        <Series.Sequence name="Montagem" durationInFrames={120}>
          <TallVideo src="media/montagem_pex.mp4" trimBefore={300} volume={0.55} />
          <Headline>Montado peça por peça</Headline>
        </Series.Sequence>
        <Series.Sequence name="Quadro" durationInFrames={90}>
          <WideVideo src="media/ppr_quadro.mp4" background="media/ppr_quadro_bg.jpg" trimBefore={60} />
          <Headline>Fixado no quadro metálico</Headline>
        </Series.Sequence>
        <Series.Sequence name="Kit pronto" durationInFrames={90}>
          <WideVideo src="media/ppr_pronto.mp4" background="media/ppr_pronto_bg.jpg" trimBefore={90} />
          <Headline>Conferido antes de sair</Headline>
        </Series.Sequence>
        <Series.Sequence name="Escala" durationInFrames={60}>
          <PhotoShot src="media/kits_ppr_verde_02.jpg" zoomIn={false} />
          <Headline>Produção em escala</Headline>
        </Series.Sequence>
        <Series.Sequence name="Estoque" durationInFrames={60}>
          <PhotoShot src="media/kits_registros_estoque_01.jpg" />
          <Headline>Lotes padronizados por obra</Headline>
        </Series.Sequence>
        <Series.Sequence name="Caminhão" durationInFrames={60}>
          <PhotoShot src="media/carga_caminhao_kits_azuis_placa_borrada.jpg" zoomIn={false} />
          <Headline>Direto para o canteiro</Headline>
        </Series.Sequence>
        <Series.Sequence name="Quadros" durationInFrames={60}>
          <PhotoShot src="media/carga_quadros_galvanizados.jpg" />
          <Headline>Quadros galvanizados</Headline>
        </Series.Sequence>
        <Series.Sequence name="Na obra" durationInFrames={90}>
          <PhotoShot src="media/kit_instalado_obra_laser.jpg" />
          <Headline>Na obra: encaixa e nivela</Headline>
          <LaserSweep />
        </Series.Sequence>
        <Series.Sequence name="Encerramento" durationInFrames={135}>
          <EndCard />
        </Series.Sequence>
      </Series>

      {/* ---------- Som ---------- */}
      <Audio
        name="Trilha"
        src={staticFile("music.wav")}
        volume={(f) =>
          interpolate(f, [0, 6, 885, 930], [0.0, 0.34, 0.34, 0.0], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
          })
        }
      />

      {/* Gancho: impacto metálico + sub no frame 0 */}
      <Audio name="Impacto gancho" src={staticFile("metal_hit.wav")} volume={0.55} />
      <Audio name="Sub gancho" src={staticFile("sub_boom.wav")} volume={0.45} />

      {/* Whoosh centrado em cada corte (o pico cai no corte) */}
      {CUTS.map((cut) => (
        <Sequence key={`w${cut}`} name={`Whoosh ${cut}`} from={cut - 6} durationInFrames={14}>
          <Audio src={staticFile("whoosh.wav")} volume={0.28} />
        </Sequence>
      ))}

      {/* Tique metálico quando cada título encaixa */}
      {HEADLINE_FRAMES.map((at) => (
        <Sequence key={`t${at}`} name={`Tique ${at}`} from={at + 10} durationInFrames={10}>
          <Audio src={staticFile("metal_tick.wav")} volume={0.16} />
        </Sequence>
      ))}

      {/* Momento assinatura: subida + whoosh grande + impacto na obra */}
      <Sequence name="Subida" from={660} durationInFrames={45}>
        <Audio src={staticFile("riser.wav")} volume={0.32} />
      </Sequence>
      <Sequence name="Whoosh grande" from={695} durationInFrames={21}>
        <Audio src={staticFile("whoosh_big.wav")} volume={0.45} />
      </Sequence>
      <Sequence name="Impacto obra" from={705} durationInFrames={48}>
        <Audio src={staticFile("plate_hit.wav")} volume={0.6} />
        <Audio src={staticFile("sub_boom.wav")} volume={0.4} />
      </Sequence>

      {/* Encerramento: batida final e clique na chamada */}
      <Sequence name="Impacto final" from={795} durationInFrames={48}>
        <Audio src={staticFile("metal_hit.wav")} volume={0.6} />
        <Audio src={staticFile("sub_boom.wav")} volume={0.55} />
      </Sequence>
      <Sequence name="Clique chamada" from={817} durationInFrames={6}>
        <Audio src={staticFile("text_click.wav")} volume={0.5} />
      </Sequence>
    </AbsoluteFill>
  );
};
