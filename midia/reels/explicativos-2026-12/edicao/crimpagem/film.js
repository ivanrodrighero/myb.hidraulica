// O anel que segura a água: união PEX por crimpagem. One board, six regions read in Z order, then the whole lesson at once.
import * as W from './engine/wb.js';
import { create, VW, VH } from './scene3d.js';
const { INK } = W, K = INK.black, B = INK.blue, O = INK.orange;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, u) => a + (b - a) * u;
const ez = (t, a, b) => { const u = clamp((t - a) / (b - a)); return u * u * (3 - 2 * u); };
const DUR = 30;
// narration start times; words inside a line are located by their share of the letters
const VO = { l1: .4, l2: 3.75, l3: 6.85, l4: 9.85, l5: 14.05, l6: 17.6, l7: 21.45, l8: 24.6 };
const cell = (c, r) => [660 + c * 1080, 1000 + r * 1500];
const C = [cell(0, 0), cell(1, 0), cell(0, 1), cell(1, 1), cell(0, 2), cell(1, 2)];

// ───────── put a picture on the board at world x, y
function place(ctx, c, x, y, s, lift) {
  const [sx, sy] = W.toScreen(c, x, y), z = c.z * s * (1 + lift * .05);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.translate(sx, sy - lift * 26 * c.z); ctx.scale(z, z);
}
export async function build() {
  await W.loadFont('tech', 'fonts/EMSTech.json');
  const lines = await (await fetch('lines.json')).json(), durs = await (await fetch('voz/dur.json')).json();
  const at = (id, word) => { const T = lines.find(l => l.id === id).text, i = T.indexOf(word); if (i < 0) throw Error(id + ' ' + word); return VO[id] + durs[id] * i / T.length; };
  const tl = new W.Timeline(), k = new W.Pen('black', K), b = new W.Pen('blue', B, { park: [1500, 1250] }), o = new W.Pen('orange', O, { park: [1450, 1750] });
  const T = (s, x, y, h, a = 'center', ex = {}) => W.text(s, x, y, { h, align: a, ...ex });
  const head = (n, s, x, y, t, by) => {                 // numbered step title
    tl.draw(b, [W.circle(x - 395, y - 682, 60, { w: 10 }), T(n, x - 395, y - 647, 70)], t, { by: t + .5 });
    tl.draw(k, T(s, x - 305, y - 648, 68, 'left'), t + .3, { by });
  };
  const board = new W.Board(tl, { W: 2400, H: 5000, ghosts: ghosts() }), obj = f => board.objs.push({ draw: f });
  const D3 = await create({ cut: at('l3', 'reto'), ring: at('l3', 'passe') + .05, push: at('l4', 'Encaixe') + .1, crimp: at('l5', 'esmaga'), press: at('l6', 'aperta') - .1 });
  let now = 0;                                          // one 3D picture per film frame, shared by the motion-blur samples
  const solid = (i, clip, over) => obj((g, t, c) => {
    const [x, y] = C[i], v = 540 / c.z; if (t < [0, 6.1, 9.1, 13.2, 16.8, 23.6][i] || Math.abs(c.x - x) > v + 560 || Math.abs(c.y - y + 200) > 960 / c.z + 560) return;
    place(g, c, x, y - 200, 1, 0); if (clip) clip(g); g.drawImage(D3(i, now), -VW / 2, -VH / 2); if (over) over(g, t);
  });
  const mag = (t, big = 1) => tl.cue(t, 'magnet', { big });

  // 1 ── the question: a corner that drips
  { const [x, y] = C[0];
    solid(0); mag(.05);
    tl.draw(k, T('um anel de aço', x, y - 665, 78), .15, { by: 1.6 });
    tl.draw(b, T('segura a água?', x, y - 535, 84), 1.7, { by: 3.1 });
    tl.draw(o, T('CRIMPAGEM', x, y + 235, 100), at('l2', 'crimpagem') - .45, { by: 5.35 });
    tl.draw(k, T('no tubo PEX', x, y + 375, 80), 5.35, { by: 6.2 });
    for (let i = 0; i < 5; i++) tl.cue(.75 + i * .87, 'drip', { k: i });
  }
  // 2 ── square cut, ring first
  { const [x, y] = C[1];
    head('1', 'cortar + anel', x, y, 6.55, 7.4);
    solid(1); tl.cue(at('l3', 'reto'), 'snap');
    const t1 = at('l3', 'passe') + .05; tl.cue(t1, 'slide', { dur: .7 }); mag(t1 + .75, 0);
    tl.draw(b, T('corte reto', x, y + 130, 84), 7.45, { by: 8.2 });
    tl.draw(o, T('anel antes', x, y + 270, 84), t1, { by: 9.0 });
    tl.draw(o, T('da conexão', x, y + 390, 84), 9.0, { by: 9.45 });
  }
  // 3 ── push the fitting home
  { const [x, y] = C[2], s0 = at('l4', 'Encaixe') + .1;
    head('2', 'encaixar', x, y, 9.75, 10.45);
    solid(2); tl.cue(s0, 'slide', { dur: .8 }); mag(s0 + .85, 1);
    tl.draw(b, T('até o fim', x - 225, y + 70, 76), at('l4', 'até o fim') - .1, { by: 12.0 });
    tl.draw(o, W.arrow(x + 130, y + 165, x - 60, y - 235, { w: 11, head: 30 }), 12.02, { by: 12.02 + .01 + .35 });
    tl.draw(o, T('3 a 6 mm', x - 120, y + 290, 104), 12.4, { by: 13.15 });
    tl.draw(k, T('do anel até a ponta', x, y + 400, 58), 12.4, { by: 13.3 });
  }
  // 4 ── the tool closes the ear
  { const [x, y] = C[3], c0 = at('l5', 'esmaga');
    head('3', 'crimpar', x, y, 13.75, 14.5);
    solid(3); for (let i = 0; i < 7; i++) tl.cue(c0 + .05 + i * .17, 'ratchet', { k: i }); mag(c0 + 1.27, 1);
    tl.draw(b, [T('orelha', x - 215, y - 510, 66, 'left'), W.arrow(x - 60, y - 490, x - 52, y - 415, { w: 9, head: 24 })], 14.5, { by: 15.2 });
    tl.draw(o, T('esmaga a orelha', x, y + 170, 86), c0, { by: 16.1 });
    tl.draw(k, T('o anel encolhe', x, y + 310, 86), 16.0, { by: 16.85 });
  }
  // 5 ── inside the wall
  { const [x, y] = C[4], oy = y - 270, r = 400, AD = '700 46px AD';
    tl.draw(k, [W.circle(x, oy, r, { w: 14, lap: .15 }), W.line(x + 290, oy + 290, x + 425, oy + 425, { w: 30 })], 17.15, { by: 17.85 });
    solid(4, g => { g.beginPath(); g.arc(0, -70, r - 6, 0, 7); g.clip(); g.fillStyle = '#f7f9fb'; g.fill(); }, (g, t) => {
      g.globalAlpha = ez(t, 17.7, 18.1); g.font = AD; g.textAlign = 'center'; g.textBaseline = 'middle';
      const k = ez(t, at('l6', 'aperta') - .1, at('l6', 'aperta') + 1.4), w = (s, px, py, f) => { g.fillStyle = f; g.fillText(s, px, py); };
      w('anel', 0, lerp(-197, -155, k), '#23262c'); w('tubo', -5, lerp(-122, -92, k), '#ffffff'); w('conexão', 40, 58, '#3a2705'); w('água', 0, 215, '#ffffff'); g.globalAlpha = 1;
    });
    tl.cue(at('l6', 'aperta') - .1, 'press', { dur: 1.4 });
    tl.draw(o, T('aperta nas ranhuras', x, y + 270, 70), at('l6', 'tubo contra') - .1, { by: 20.9 });
    tl.draw(b, T('sem folga!', x, y + 400, 100), at('l7', 'Sem folga'), { by: 22.6 }); tl.cue(at('l7', 'não passa'), 'melt', { dur: .9 });
  }
  // 6 ── done
  { const [x, y] = C[5];
    solid(5);
    tl.draw(k, T('firme e', x, y + 170, 100), at('l8', 'firme') - .15, { by: 26.0 });
    tl.draw(b, T('ESTANQUE', x, y + 325, 118), at('l8', 'estanque') - .1, { by: 27.15 });
    tl.draw(o, [W.curve([[x - 400, y + 385], [x, y + 370], [x + 400, y + 387]], { w: 15 }), W.curve([[x + 380, y + 418], [x, y + 403], [x - 380, y + 421]], { w: 15 })], 27.15, { by: 27.65 });
  }
  // the first question gets its answer in the full-board view: the drip stops, the ring is tight
  { const [x, y] = C[0]; tl.draw(o, W.poly([[x - 420, y - 45], [x - 355, y + 30], [x - 215, y - 150]], { w: 34, smooth: 0 }), 29.0, { by: 29.35 }); }
  tl.end();

  const go = (i, z = 1) => [C[i][0], C[i][1], z], K6 = [6.3, 9.45, 13.4, 16.95, 23.8], keys = [[0, ...go(0)]];
  K6.forEach((t, i) => keys.push([t, ...go(i, 1.02)], [t + .55, ...go(i + 1)])); keys.push([27.75, ...go(5, 1.02)], [28.7, 1200, 2370, .418], [30, 1200, 2370, .418]);
  const cam = new W.Camera(keys); for (const t of [...K6, 27.75]) tl.cue(t, 'move', { dur: t > 27 ? 1 : .55 });
  for (const p of [k, b, o]) board.objs.push({ draw: (g, t, c) => W.drawMarker(g, p, W.penPose(p, t, cam), c, t) });

  // ───────── subtitles: whole clauses
  const subs = [], split = { l4: ['Encaixe a conexão até o fim,', 'com o anel perto da ponta.'] };
  for (const l of lines) for (const p of split[l.id] || [l.text]) {
    const j = l.text.indexOf(p), n = l.text.length; if (j < 0) throw Error('subtitle ' + p);
    subs.push({ t0: VO[l.id] + durs[l.id] * j / n - .06, t1: VO[l.id] + durs[l.id] * (j + p.length) / n + .6, text: p.replace('péks', 'PEX') });   // spelled for the voice, printed as the trade writes it
  }
  subs.forEach((s, i) => { if (subs[i + 1]) s.t1 = Math.min(s.t1, subs[i + 1].t0 - .04); });
  board.overlays.push({ draw: (g, t) => {
    const s = subs.find(s => t >= s.t0 && t < s.t1); if (!s) return;
    const a = Math.min(1, (t - s.t0) / .1, (s.t1 - t) / .1), wd = r => g.measureText(r).width;
    g.font = '56px AD'; let rows = [s.text];
    if (wd(s.text) > 860) {                             // two balanced lines
      const ws = s.text.split(' '); let best = 1, bd = 1e9;
      for (let i = 1; i < ws.length; i++) { const d = Math.abs(wd(ws.slice(0, i).join(' ')) - wd(ws.slice(i).join(' '))); if (d < bd) { bd = d; best = i; } }
      rows = [ws.slice(0, best).join(' '), ws.slice(best).join(' ')];
    }
    const w = Math.max(...rows.map(wd)) + 80, h = 92 + (rows.length - 1) * 68, y0 = 1540 - h / 2;
    g.globalAlpha = a * .95; g.fillStyle = '#fdfcf8'; g.shadowColor = 'rgba(30,30,40,.22)'; g.shadowBlur = 20; g.shadowOffsetY = 5; g.beginPath(); g.roundRect(540 - w / 2, y0, w, h, 18); g.fill();
    g.shadowColor = 'transparent'; g.globalAlpha = a; g.fillStyle = O; g.fillRect(540 - w / 2 + 26, y0 + h - 13, 44, 5);
    g.fillStyle = K; g.textAlign = 'center'; g.textBaseline = 'middle'; rows.forEach((r, i) => g.fillText(r, 540, y0 + 47 + i * 68));
  } });

  // ───────── frame: motion blur only on the camera moves
  const off = new OffscreenCanvas(1080, 1920), oc = off.getContext('2d');
  function render(ctx, t) {
    now = t; const dt = 1 / 24, p = cam.at(t), q = cam.at(Math.max(0, t - dt)), sp = Math.hypot((p.x - q.x) * p.z, (p.y - q.y) * p.z) + Math.abs(Math.log(p.z / q.z)) * 900;
    const N = sp > 14 ? Math.min(14, Math.ceil(sp * .5 / 5)) : 1; ctx.globalAlpha = 1;
    if (N < 2) { board.render(ctx, t, cam); return; }
    const ov = board.overlays; board.overlays = [];
    for (let i = 0; i < N; i++) { board.render(oc, t - dt * .5 * i / (N - 1), cam); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1 / (i + 1); ctx.drawImage(off, 0, 0); }
    ctx.globalAlpha = 1; board.overlays = ov; for (const v of ov) { ctx.save(); v.draw(ctx, t); ctx.restore(); }
  }
  const ev = [...tl.ev, ...Object.entries(VO).map(([id, t]) => ({ t, type: 'vo', id }))].sort((a, b) => a.t - b.t);
  for (const e of ev) if (e.x != null) { const c = cam.at(e.t), [px] = W.toScreen(c, e.x, e.y); e.pan = +clamp((px - 540) / 900, -.6, .6).toFixed(2); e.z = +c.z.toFixed(2); }
  return { dur: DUR, render, ev, subs };
}
function ghosts() {                                     // old lessons, hardly there
  const col = '#8d97a5', g = (s, x, y, h) => W.text(s, x, y, { h, alpha: .06, w: h * .14, color: col });
  return [...g('solda?', 380, 1560, 90), ...g('1/2"', 1960, 1530, 90), ...g('rosca', 1420, 3100, 90), ...g('cola?', 420, 3080, 100), W.circle(2050, 4560, 130, { color: col, alpha: .06, w: 9 })];
}
