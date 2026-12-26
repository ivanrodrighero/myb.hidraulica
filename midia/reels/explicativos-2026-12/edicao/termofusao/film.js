// Uma peça só: como funciona a termofusão. One board, six regions read in Z order, then the whole lesson at once.
import * as W from './engine/wb.js';
import { create, VW, VH } from './scene3d.js';
const { INK } = W, K = INK.black, B = INK.blue, O = INK.orange;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, u) => a + (b - a) * u;
const ez = (t, a, b) => { const u = clamp((t - a) / (b - a)); return u * u * (3 - 2 * u); };
const DUR = 30;
// narration start times; words inside a line are located by their share of the letters
const VO = { l1: .45, l2: 4.25, l3: 6.65, l4: 9.75, l5: 14.2, l6: 17.75, l7: 20.75, l8: 24.6 };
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
  const D3 = await create({ cut: at('l3', 'reto') + .3, clean: at('l3', 'limpe'), slide: at('l4', 'tubo') + .4, join: at('l6', 'encaixe'), mix: at('l7', 'plástico') - .1, seam: at('l8', 'emenda'), turn: at('l8', 'Agora') });
  let now = 0;                                          // one 3D picture per film frame, shared by the motion-blur samples
  const solid = (i, clip) => obj((g, t, c) => {
    const [x, y] = C[i], v = 540 / c.z; if (t < [0, 5.8, 9, 16.8, 20, 23.7][i] || Math.abs(c.x - x) > v + 560 || Math.abs(c.y - y + 200) > 960 / c.z + 560) return;
    place(g, c, x, y - 200, 1, 0); if (clip) clip(g); g.drawImage(D3(i, now), -VW / 2, -VH / 2);
  });
  const mag = (t, big = 1) => tl.cue(t, 'magnet', { big });

  // 1 ── the question
  { const [x, y] = C[0];
    tl.draw(k, [T('2 peças', x - 440, y - 600, 90, 'left')], .12, { by: 1.35 });
    tl.draw(b, W.arrow(x + 105, y - 640, x + 215, y - 640, { w: 11 }), 1.5, { by: 1.85 });
    tl.draw(o, T('1 ?', x + 250, y - 575, 132, 'left'), 2.0, { by: 2.75 });
    tl.draw(k, T('sem cola?', x, y - 70, 92), at('l1', 'sem cola') - .15, { by: 4.0 });
    tl.draw(o, T('com calor', x, y + 105, 92), at('l2', 'Com calor') - .02, { by: 4.75 });
    tl.draw(k, T('TERMOFUSÃO', x, y + 310, 90, 'center'), 4.75, { by: 5.75 });
    tl.draw(b, W.curve([[x - 430, y + 385], [x, y + 372], [x + 430, y + 388]], { w: 13 }), 5.6, { by: 5.9 });
    mag(.05); mag(.62);
    solid(0);
  }
  // 2 ── cut square, clean
  { const [x, y] = C[1], tc = at('l3', 'reto'), cx = x + 110;
    head('1', 'cortar e limpar', x, y, 6.35, 7.5);
    tl.draw(b, [W.line(x + 100, y - 505, x + 100, y - 455, { w: 8, bow: 0 }), W.line(x + 100, y - 505, x + 150, y - 505, { w: 8, bow: 0 }), T('90°', x + 180, y - 455, 72, 'left')], tc - .35, { by: at('l3', 'limpe') - .1 });
    const off = tc + .3; tl.cue(off, 'snap');
    solid(1);
    const sp = (px, py, r) => { const p = []; for (let i = 0; i <= 8; i++) { const a = i * Math.PI / 4 - Math.PI / 2, q = i % 2 ? r * .24 : r; p.push([px + Math.cos(a) * q, py + Math.sin(a) * q]); } return W.poly(p, { w: 8 }); };
    tl.draw(b, [sp(x - 260, y - 20, 52), sp(x - 340, y + 95, 34), sp(x + 235, y - 30, 44), sp(x + 300, y + 90, 56)], at('l3', 'limpe'), { by: 9.0 });
    tl.draw(k, T('tubo e conexão', x, y + 330, 74), at('l3', 'limpe') - .1, { by: 9.05 });
  }
  // 3 ── heat both
  { const [x, y] = C[2], ay = y - 330, tt = at('l4', 'tubo');
    head('2', 'aquecer', x, y, 9.4, 10.0);
    mag(10.3, 1);
    tl.draw(b, T('termofusor', x + 75, ay + 290, 50, 'left'), 11.0, { by: 11.6 });
    const s0 = tt + .4, s1 = s0 + .55; tl.cue(s0, 'slide', { dur: .55 }); mag(s1, 0);
    solid(2);
    tl.draw(o, T('260 °C', x, y + 130, 150), at('l4', 'duzentos') - .1, { by: 13.75 });
    // 20 mm: 5 s, on an honest dial (five seconds is one twelfth of the turn)
    const cx = x + 75, cy = y + 300, r = 92, ts = at('l5', 'cinco');
    tl.draw(k, [W.circle(cx, cy, r, { w: 9 }), W.line(cx, cy - r + 8, cx, cy - r + 26, { w: 7 })], 14.15, { by: 14.75 });
    tl.draw(k, T('tubo 20 mm', x - 455, y + 322, 46, 'left'), 14.85, { by: at('l5', 'cinco') });
    tl.draw(b, T('5 s', x + 210, y + 350, 112, 'left'), ts - .05, { by: ts + .8 });
    for (let i = 0; i < 5; i++) tl.cue(ts + i * .2, 'tick', { k: i });
    obj((g, t, c) => {
      if (t < 14.75) return;
      const a = clamp((t - ts) / .9) * Math.PI / 6; place(g, c, cx, cy, 1, 0);
      g.fillStyle = 'rgba(42,92,179,.35)'; g.beginPath(); g.moveTo(0, 0); g.arc(0, 0, r - 10, -Math.PI / 2, -Math.PI / 2 + a); g.fill();
      g.rotate(a); g.strokeStyle = B; g.lineCap = 'round'; g.lineWidth = 9; g.beginPath(); g.moveTo(0, 0); g.lineTo(0, -r + 20); g.stroke();
    });
  }
  // 4 ── join, no twist
  { const [x, y] = C[3], ay = y - 330, s0 = at('l6', 'encaixe'), s1 = s0 + .55, tg = at('l6', 'não gire'), px = x - 5;
    head('3', 'encaixar', x, y, 17.35, 18.15);
    tl.cue(s0, 'slide', { dur: .5 }); mag(s1, 1);
    solid(3);
    tl.draw(b, [W.arrow(x - 330, y - 130, x + 10, y - 130, { w: 11 }), T('reto', x + 130, y - 104, 72)], at('l6', 'reto') - .25, { by: at('l6', 'reto') + .4 });
    const ry = y + 110, ar = W.arc(x - 215, ry, 105, -2.7, 2.0, { w: 11 }), [ex, ey] = ar.end;
    tl.draw(k, [ar, W.line(ex + 30, ey - 40, ex, ey, { w: 11, bow: 0 }), W.line(ex, ey, ex + 44, ey + 26, { w: 11, bow: 0 })], tg - .35, { by: tg + .2 });
    tl.draw(o, [W.line(x - 325, ry - 115, x - 105, ry + 115, { w: 16 }), W.line(x - 105, ry - 115, x - 325, ry + 115, { w: 16 }), T('não gire', x + 185, ry + 38, 96)], tg + .2, { by: tg + .95 });
  }
  // 5 ── inside: the chains (black = pipe, blue = fitting)
  { const [x, y] = C[4], oy = y - 270, r = 390;
    tl.draw(b, [W.circle(x, oy, r, { w: 14, lap: .15 }), W.line(x + 285, oy + 285, x + 425, oy + 425, { w: 30 })], 20.25, { by: 20.95 });
    solid(4, g => { g.beginPath(); g.arc(0, -70, r - 6, 0, 7); g.clip(); const w = g.createRadialGradient(-60, -150, 40, 0, -70, r); w.addColorStop(0, '#ffffff'); w.addColorStop(1, '#dfeee5'); g.fillStyle = w; g.fill(); });
    tl.draw(o, T('moléculas', x, y + 260, 92), at('l7', 'moléculas'), { by: 22.55 });
    tl.draw(o, T('entrelaçadas', x, y + 390, 92), at('l7', 'entrelaçam') - .3, { by: 23.7 });
  }
  // 6 ── one piece
  { const [x, y] = C[5];
    tl.cue(at('l8', 'emenda'), 'melt', { dur: .9 }); tl.cue(24.2, 'cool', { dur: 1 });
    solid(5);
    tl.draw(b, T('esfriou', x, y + 10, 72), 24.45, { by: 25.15 });
    tl.draw(k, T('uma peça só', x, y + 190, 100), at('l8', 'uma peça') - .3, { by: 27.35 });
    tl.draw(o, [W.curve([[x - 420, y + 262], [x, y + 246], [x + 420, y + 264]], { w: 15 }), W.curve([[x + 400, y + 296], [x, y + 280], [x - 400, y + 300]], { w: 15 })], 27.35, { by: 27.85 });
  }
  // the first question gets its answer in the full-board view
  { const [x, y] = C[0]; tl.draw(o, W.poly([[x + 335, y - 125], [x + 378, y - 72], [x + 478, y - 190]], { w: 26, smooth: 0 }), 28.95, { by: 29.3 }); }
  tl.end();

  const go = (i, z = 1) => [C[i][0], C[i][1], z], cam = new W.Camera([[0, C[0][0], C[0][1] - 20, 1.05], [5.9, ...go(0)], [6.55, ...go(1)], [9.1, ...go(1, 1.02)], [9.65, ...go(2)], [16.95, ...go(2, 1.02)], [17.6, ...go(3)], [20.0, ...go(3, 1.02)],
    [20.6, ...go(4)], [23.8, ...go(4, 1.02)], [24.4, ...go(5)], [27.8, ...go(5, 1.02)], [28.8, 1200, 2370, .418], [30, 1200, 2370, .418]]);
  for (const t of [5.9, 9.1, 16.95, 20.0, 23.8, 27.8]) tl.cue(t, 'move', { dur: t > 27 ? 1 : .6 });
  for (const p of [k, b, o]) board.objs.push({ draw: (g, t, c) => W.drawMarker(g, p, W.penPose(p, t, cam), c, t) });

  // ───────── subtitles: whole clauses
  const subs = [], split = { l4: ['Depois, aqueça o tubo e a conexão juntos,', 'a duzentos e sessenta graus.'], l8: ['Esfriou? A emenda sumiu.', 'Agora é uma peça só.'] };
  for (const l of lines) for (const p of split[l.id] || [l.text]) {
    const j = l.text.indexOf(p), n = l.text.length; if (j < 0) throw Error('subtitle ' + p);
    subs.push({ t0: VO[l.id] + durs[l.id] * j / n - .06, t1: VO[l.id] + durs[l.id] * (j + p.length) / n + .6, text: p });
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
  return [...g('PVC = cola', 330, 1560, 90), ...g('d = 20', 1900, 1530, 80), ...g('T (°C)', 1420, 3100, 90), ...g('rosca?', 420, 3080, 100), W.circle(2050, 4560, 130, { color: col, alpha: .06, w: 9 })];
}
