// The solid parts of the lesson: PPR pipe, coupling, fusion tool and polymer chains, as real 3D in quarter-cutaway.
// One transparent WebGL canvas (1080 x 1100 px, 100 px = 1 unit) is drawn onto the whiteboard at each cell.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
export const VW = 1080, VH = 1100;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), ez = (t, a, b) => { const u = clamp((t - a) / (b - a)); return u * u * (3 - 2 * u); }, lerp = (a, b, u) => a + (b - a) * u;
const R = .75, r = .52, OUT = 1.16, SOCK = 1.1, TAU = Math.PI * 2;
const PIPE = '#4fc587', FIT = '#0f8a4a', ONE = '#1fa35f';

// revolve a closed (axial, radius) profile about x. cut = true leaves the front-top quarter out and closes the two faces; 'quarter' is that missing piece
function revolve(profile, cut) {
  const geos = [], q4 = cut === 'quarter', st = q4 ? TAU * .75 : 0, len = q4 ? TAU / 4 : cut ? TAU * .75 : TAU, n = profile.length;
  for (let i = 0; i < n; i++) {
    const [xa, ra] = profile[i], [xb, rb] = profile[(i + 1) % n], m = Math.max(1, Math.ceil(Math.abs(xb - xa) / .15)), p = [];
    for (let k = 0; k <= m; k++) p.push(new THREE.Vector2(lerp(ra, rb, k / m), lerp(xa, xb, k / m)));
    geos.push(new THREE.LatheGeometry(p, q4 ? 28 : 96, st, len).toNonIndexed());
  }
  if (cut) for (const phi of [st, st + len]) {
    const g = new THREE.ShapeGeometry(new THREE.Shape(profile.map(([x, q]) => new THREE.Vector2(q, x)))).toNonIndexed(), a = g.attributes.position, nn = g.attributes.normal, s = phi !== st ? 1 : -1;
    for (let i = 0; i < a.count; i++) { const q = a.getX(i), x = a.getY(i); a.setXYZ(i, q * Math.sin(phi), x, q * Math.cos(phi)); nn.setXYZ(i, s * Math.cos(phi), 0, -s * Math.sin(phi)); }
    const v = k => new THREE.Vector3().fromBufferAttribute(a, k), N = new THREE.Vector3().fromBufferAttribute(nn, 0);   // winding must agree with the normal
    if (v(1).sub(v(0)).cross(v(2).sub(v(0))).dot(N) < 0) for (let i = 0; i < a.count; i += 3) { const p = v(i + 1), q = v(i + 2); a.setXYZ(i + 1, q.x, q.y, q.z); a.setXYZ(i + 2, p.x, p.y, p.z); }
    geos.push(g);
  }
  const g = mergeGeometries(geos); g.rotateZ(-Math.PI / 2); return g;
}
const c = .03;                                          // small chamfers catch the light
const pipeProfile = L => [[-L, r], [-c, r], [0, r + c], [0, R - c], [-c, R], [-L, R]];
const fitProfile = () => { const L = 2 * SOCK + .3; return [[0, R + c], [c, R], [SOCK, R], [SOCK, r], [SOCK + .3, r], [SOCK + .3, R], [L - c, R], [L, R + c], [L, OUT - .06], [L - .06, OUT], [L - .3, OUT], [L - .34, OUT - .07], [.34, OUT - .07], [.3, OUT], [.06, OUT], [0, OUT - .06]]; };

// plastic that can glow near the interface: axial fall-off from x0 to x1, strongest around the pipe's outer radius
function plastic(color, x0, x1) {
  const m = new THREE.MeshPhysicalMaterial({ color, roughness: .38, clearcoat: .35, clearcoatRoughness: .3, side: THREE.DoubleSide, envMapIntensity: .75 });
  m.userData = { heat: { value: 0 }, x0: { value: x0 }, x1: { value: x1 } };
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, { uHeat: m.userData.heat, uX0: m.userData.x0, uX1: m.userData.x1 });
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vP;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvP = position;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vP; uniform float uHeat, uX0, uX1;')
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
        float ax = 1. - smoothstep(0., 1., (vP.x - uX0) / (uX1 - uX0)), rd = (length(vP.yz) - ${R.toFixed(2)}) / .3, h = uHeat * ax * exp(-rd * rd);
        diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.95, .13, .01), h); totalEmissiveRadiance += vec3(1., .1, .0) * h * .42;`);
  };
  return m;
}
const mesh = (g, m) => { const o = new THREE.Mesh(g, m); o.castShadow = o.receiveShadow = true; return o; };
function label(text, w) {                               // printing on the pipe
  const cv = new OffscreenCanvas(1024, 256), g = cv.getContext('2d'); g.fillStyle = '#063d20'; g.font = '700 190px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(text, 512, 128);
  const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8;
  const arc = w / 4 / R, q = new THREE.CylinderGeometry(R + .006, R + .006, w, 24, 1, true, -arc / 2, arc); // seen from +z after the turn
  const uv = q.attributes.uv; for (let i = 0; i < uv.count; i++) { const u = uv.getX(i), v = uv.getY(i); uv.setXY(i, v, 1 - u); }
  q.rotateZ(-Math.PI / 2); const m = new THREE.Mesh(q, new THREE.MeshStandardMaterial({ map: tx, transparent: true, roughness: .5, polygonOffset: true, polygonOffsetFactor: -1 })); return m;
}
function pipe(L, cut, text) { const g = new THREE.Group(), m = plastic(PIPE, 0, -SOCK - .5); g.add(mesh(revolve(pipeProfile(L), cut), m)); g.mat = m; if (text) { const l = label(text, 2.2); l.position.x = -L / 2; l.rotation.x = cut ? .75 : -.3; g.add(l); } return g; }
function fitting(cut) { const g = new THREE.Group(), m = plastic(FIT, 0, SOCK + .5); g.add(mesh(revolve(fitProfile(), cut), m)); g.mat = m; return g; }

function heater() {                                     // plate, coated bushes, handle, pilot light
  const g = new THREE.Group(), steel = new THREE.MeshStandardMaterial({ color: '#aeb6c0', metalness: .85, roughness: .32 }), coat = new THREE.MeshStandardMaterial({ color: '#3a4350', metalness: .35, roughness: .42, side: THREE.DoubleSide }), grip = new THREE.MeshStandardMaterial({ color: '#23262c', roughness: .6 });
  const s = new THREE.Shape(), w = 1.35, h = 1.6, q = .35; s.moveTo(-w + q, -h); s.lineTo(w - q, -h); s.quadraticCurveTo(w, -h, w, -h + q); s.lineTo(w, h - q); s.quadraticCurveTo(w, h, w - q, h); s.lineTo(-w + q, h); s.quadraticCurveTo(-w, h, -w, h - q); s.lineTo(-w, -h + q); s.quadraticCurveTo(-w, -h, -w + q, -h);
  const pg = new THREE.ExtrudeGeometry(s, { depth: .44, bevelSize: .05, bevelThickness: .05, bevelSegments: 3, curveSegments: 10 }); pg.translate(0, 0, -.22); pg.rotateY(Math.PI / 2); g.add(mesh(pg, steel));
  g.add(mesh(revolve([[-1.4, R + .02], [-.27, R + .02], [-.27, 1.08], [-1.34, 1.08], [-1.4, 1.02]], true), coat));                   // female side: heats the outside of the pipe
  g.add(mesh(revolve([[.27, .34], [1.34, .34], [1.34, R - .07], [1.29, R - .02], [.27, R - .02]], false), coat));                    // male side: heats the inside of the fitting
  const neck = mesh(new THREE.CylinderGeometry(.13, .13, .5, 24), steel); neck.position.y = -1.85; g.add(neck);
  const hd = mesh(new THREE.CapsuleGeometry(.27, .75, 8, 24), grip); hd.position.y = -2.6; g.add(hd);
  const led = new THREE.Mesh(new THREE.SphereGeometry(.07, 16, 12), new THREE.MeshStandardMaterial({ color: '#ff5a1e', emissive: '#ff4a10', emissiveIntensity: 1.6 })); led.position.set(0, -2.4, .27); g.add(led);
  g.coat = coat; return g;
}
const bead = (m, st = 0, len = TAU * .75) => { const g = new THREE.Group(); for (const d of [.09, .24]) { const q = new THREE.TorusGeometry(R + d, .1, 16, 72, len); q.rotateZ(st); q.rotateX(Math.PI); q.rotateY(-Math.PI / 2); g.add(mesh(q, m)); } return g; }; // the squeezed-out ring

export async function create(T) {
  const renderer = new THREE.WebGLRenderer({ alpha: true, antialias: true, preserveDrawingBuffer: true }); renderer.setSize(VW, VH); renderer.setClearColor(0, 0);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.12;
  const pm = new THREE.PMREMGenerator(renderer), env = pm.fromScene(new RoomEnvironment(), .04).texture;
  const D = 17, cam = new THREE.PerspectiveCamera(2 * Math.atan(VH / 200 / D) * 180 / Math.PI, VW / VH, 1, 60); cam.position.set(0, 0, D);
  const stage = () => {                                 // every cell has the same light and the board behind it
    const s = new THREE.Scene(); s.environment = env; s.environmentIntensity = .7;
    const l = new THREE.DirectionalLight('#fff6ea', 2.3); l.position.set(-3, 6.5, 13); l.castShadow = true; l.shadow.mapSize.set(768, 768); Object.assign(l.shadow.camera, { left: -7, right: 7, top: 7, bottom: -7, near: 1, far: 30 }); l.shadow.radius = 9; l.shadow.bias = -.0006; l.shadow.normalBias = .02; s.add(l);
    const b = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), new THREE.ShadowMaterial({ opacity: .11 })); b.position.z = -1.45; b.receiveShadow = true; s.add(b); return s;
  };
  const TILT = .42, cells = [];                         // tilt: we look slightly down into the cut
  const pivot = (s, y, k = 1) => { const a = new THREE.Group(), b = new THREE.Group(); a.position.y = y; a.rotation.x = TILT; a.scale.setScalar(k); a.add(b); s.add(a); return b; };

  { // 1 · two separate parts, turning to show their mouths
    const s = stage(), A = pivot(s, 1.3), B = pivot(s, 1.3), p = pipe(2.9, false, 'PPR'), f = fitting(false); p.position.x = 1.45; f.position.x = -1.25; A.add(p); B.add(f); A.parent.position.x = -2.35; B.parent.position.x = 2.45;
    cells.push({ s, at: t => { const q = ez(t, .15, .6); A.rotation.y = -.62 + .16 * Math.sin(t * 1.1); B.rotation.y = .72 - .16 * Math.sin(t * 1.1 + .4) + 1.6 * (1 - q); B.parent.position.y = 1.3 + 1.2 * (1 - q); A.parent.position.y = 1.3 + .05 * Math.sin(t * 1.7); } });
  }
  { // 2 · a square cut, clean parts
    const s = stage(), A = pivot(s, 1.4), p = pipe(4.6, false, 'PPR'), q = pipe(2.1, false), f = fitting(false), F = pivot(s, -2.5); A.rotation.y = -.34; p.position.x = 1.1; q.position.x = 3.2; A.add(p, q); f.position.x = -1.25; F.add(f);
    const blade = new THREE.Group(), st = new THREE.MeshStandardMaterial({ color: '#cfd6de', metalness: .9, roughness: .22 }), disc = mesh(new THREE.CylinderGeometry(1.25, 1.25, .05, 72).rotateZ(Math.PI / 2), st), hub = mesh(new THREE.CylinderGeometry(.3, .3, .22, 32).rotateZ(Math.PI / 2), new THREE.MeshStandardMaterial({ color: '#d97757', roughness: .5 })); blade.add(disc, hub); blade.position.x = 1.1; A.add(blade);
    cells.push({ s, at: t => { const d = ez(t, T.cut, T.cut + .5), u = ez(t, T.cut - .55, T.cut), v = ez(t, T.cut + .05, T.cut + .5); blade.position.y = lerp(2.3, .15, u) + 2.3 * v; blade.scale.setScalar(Math.max(.001, ez(t, T.cut - .6, T.cut - .4) * (1 - ez(t, T.cut + .3, T.cut + .5)))); blade.rotation.x = t * 14; blade.visible = t > T.cut - .6 && t < T.cut + .5; q.position.x = 3.2 + .75 * d; q.position.y = -.35 * d * d; q.rotation.z = -.16 * d; F.rotation.y = .75 + .9 * ez(t, T.clean, T.clean + 1.2); } });
  }
  { // 3 · both parts on the fusion tool
    const s = stage(), G = pivot(s, 1.3), h = heater(), p = pipe(2.7, true, 'PPR'), f = fitting(true); G.add(h, p, f);
    cells.push({ s, at: t => { const d = ez(t, T.slide, T.slide + .6), k = ez(t, 12, 15.4) * .35 + ez(t, 15.3, 16.7) * .65, q = ez(t, 9.7, 10.35); h.position.y = -7 * (1 - q); p.position.x = -.3 - 1.75 * (1 - d); f.position.x = .3 + 1.35 * (1 - d); p.mat.userData.heat.value = f.mat.userData.heat.value = k; h.coat.emissive.set('#ff4a10'); h.coat.emissiveIntensity = .1 * ez(t, 11.6, 14); G.rotation.y = lerp(-.36, .3, ez(t, 9.6, 17)); } });
  }
  { // 4 · straight in, ring of plastic at the mouth
    const s = stage(), G = pivot(s, 1.3), p = pipe(2.7, true, 'PPR'), f = fitting(true), bm = plastic(PIPE, 0, 9), b = bead(bm); G.add(p, f, b); f.position.x = b.position.x = 0; b.position.x = -.08; bm.userData.x0.value = 5; bm.userData.x1.value = 6;
    cells.push({ s, at: t => { const d = ez(t, T.join, T.join + .55), k = lerp(1, .75, ez(t, T.join + .6, 21)); p.position.x = lerp(-1.5, SOCK - .02, d); p.mat.userData.heat.value = f.mat.userData.heat.value = bm.userData.heat.value = k; b.scale.setScalar(Math.max(.001, ez(t, T.join + .4, T.join + .75))); b.visible = t > T.join + .4; G.rotation.y = lerp(.34, -.3, ez(t, 17, 21)); G.position.x = -.2 - .5 * d; } });
  }
  { // 5 · polymer chains creep (reptate) across the interface
    const s = stage(); s.children[1].visible = false; let n = 977; const rnd = () => (n = (n * 16807) % 2147483647) / 2147483647, chains = [];
    const mats = [PIPE, FIT].map(c => new THREE.MeshPhysicalMaterial({ color: c, roughness: .35, clearcoat: .5 }));
    for (let i = 0; i < 26; i++) { const side = i % 2 ? 1 : -1, y0 = -3.1 + 6.2 * ((i >> 1) + .5) / 13, z0 = (rnd() - .5) * 2.6, ph = [rnd() * 9, rnd() * 9, rnd() * 9, rnd() * 9], m = new THREE.Mesh(new THREE.BufferGeometry(), mats[i % 2]); m.castShadow = m.receiveShadow = true; s.add(m); chains.push({ side, y0, z0, ph, m, d: .55 + rnd() * .45, l: 2.9 + rnd() * .5 }); }
    cells.push({ s, at: t => { const k = ez(t, T.mix, 23.7); for (const c of chains) {
      const x0 = -.32 - c.l + k * 3.1 * c.d, pts = []; for (let i = 0; i <= 22; i++) { const a = x0 + c.l * i / 22, w = .35 + .65 * ez(a, -1.2, 1.4), j = .05 * (1 + k); pts.push(new THREE.Vector3(-c.side * a + .1 * Math.sin(a * 7 + c.ph[0]), .7 + c.y0 * (1 - .12 * k) + .3 * Math.sin(a * 3.4 + c.ph[1]) * (1 + w) + j * Math.sin(t * 6 + i + c.ph[2]), c.z0 + .5 * Math.sin(a * 2.9 + c.ph[3]) + j * Math.cos(t * 5 + i * 1.3 + c.ph[0]))); }
      c.m.geometry.dispose(); c.m.geometry = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 110, .105, 10, false); } } });
  }
  { // 6 · the line between the parts goes, the glow goes, and it turns round as one body
    const s = stage(), G = pivot(s, 1.15, 1.45), p = pipe(2.7, true), f = fitting(true), bm = plastic(PIPE, 5, 6), b = bead(bm); G.add(p, f, b); p.position.x = SOCK - .02; b.position.x = -.08; G.parent.position.x = 0; for (const o of [p, f, b]) o.position.x -= .45;
    const dark = new THREE.MeshBasicMaterial({ color: '#06351c' }), seams = [[0, .012, R], [0, R, .012]].map(([, y, z]) => { const g = new THREE.BoxGeometry(SOCK, .03, .03); g.translate(SOCK / 2, 0, 0); const m = new THREE.Mesh(g, dark); m.position.set(-.45, y, z); G.add(m); return m; }), ends = [[.012, (R + r) / 2, .03, R - r], [(R + r) / 2, .012, R - r, .03]].map(([y, z, h, d]) => { const m = new THREE.Mesh(new THREE.BoxGeometry(.03, h, d), dark); m.position.set(SOCK - .45, y, z); G.add(m); return m; });
    ends[0].position.set(SOCK - .45, .012, (R + r) / 2); ends[0].scale.set(1, 1, 1); ends[1].position.set(SOCK - .45, (R + r) / 2, .012);
    const qm = plastic(ONE, 5, 6), Q = new THREE.Group(); qm.transparent = true; qm.forceSinglePass = true; const qp = mesh(revolve(pipeProfile(2.7), 'quarter'), qm), qf = mesh(revolve(fitProfile(), 'quarter'), qm), qb = bead(qm, TAU * .75, TAU / 4); qp.position.x = SOCK - .47; qf.position.x = -.45; qb.position.x = -.53; Q.add(qp, qf, qb); G.add(Q);
    const W1 = new THREE.Group(), wm = plastic(ONE, 5, 6), wp = mesh(revolve(pipeProfile(2.7), false), wm), wf = mesh(revolve(fitProfile(), false), wm), wb = bead(wm, 0, TAU); wp.position.x = qp.position.x; wf.position.x = qf.position.x; wb.position.x = qb.position.x; W1.add(wp, wf, wb); G.add(W1);   // once closed: a single uncut body, no line anywhere
    const cp = new THREE.Color(PIPE), cf = new THREE.Color(FIT), c1 = new THREE.Color(ONE);
    cells.push({ s, at: t => { const h = 1 - ez(t, 24.1, 25.4), k = ez(t, T.seam, T.seam + .9); for (const o of [p.mat, f.mat, bm]) o.userData.heat.value = h; p.mat.color.lerpColors(cp, c1, k); bm.color.copy(p.mat.color); f.mat.color.lerpColors(cf, c1, k);
      for (const m of seams) { m.scale.x = Math.max(.001, 1 - k); m.visible = k < .99; m.position.x = -.45 + SOCK * k; } for (const m of ends) m.visible = k < .97; G.rotation.y = lerp(-.3, .3, ez(t, 24, 28)); const w = ez(t, T.turn, T.turn + .7); const whole = w > .995; W1.visible = whole; for (const o of [p, f, b]) o.visible = !whole; Q.visible = w > .01 && !whole; qm.opacity = clamp(w * 2.5); qm.depthWrite = w > .4; Q.position.set(0, 1.1 * (1 - w), 1.5 * (1 - w)); G.rotation.x = -.25 * ez(t, T.turn + .5, T.turn + 1.4); } });
  }
  const cache = cells.map(() => { const c = new OffscreenCanvas(VW, VH); return { c, g: c.getContext('2d'), t: -1 }; });
  return (i, t) => {                                    // the picture of cell i at time t
    const k = cache[i]; if (k.t !== t) { cells[i].at(t); renderer.render(cells[i].s, cam); k.g.clearRect(0, 0, VW, VH); k.g.drawImage(renderer.domElement, 0, 0); k.t = t; } return k.c;
  };
}
