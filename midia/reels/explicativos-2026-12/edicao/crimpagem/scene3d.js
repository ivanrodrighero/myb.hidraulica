// PEX tube, stainless cinch ring with its ear, brass elbow with ribs and the clamp tool, modelled after the customer's photos.
// One transparent WebGL canvas (1080 x 1100 px, 100 px = 1 unit) is drawn onto the whiteboard at each cell.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
export const VW = 1080, VH = 1100;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), ez = (t, a, b) => { const u = clamp((t - a) / (b - a)); return u * u * (3 - 2 * u); }, lerp = (a, b, u) => a + (b - a) * u;
const V2 = (x, y) => new THREE.Vector2(x, y), TAU = Math.PI * 2, PI = Math.PI;
const R = .75, r = .6, BORE = .42, INS = 1.4, RINGX = -.75;   // tube outer / inner radius, fitting bore, insert length, ring centre from the tube's end

function revolve(profile, cut) {                        // closed (axial, radius) profile about x; cut leaves the front-top quarter out
  const geos = [], len = cut ? TAU * .75 : TAU, n = profile.length;
  for (let i = 0; i < n; i++) { const [xa, ra] = profile[i], [xb, rb] = profile[(i + 1) % n]; geos.push(new THREE.LatheGeometry([V2(ra, xa), V2(rb, xb)], 96, 0, len).toNonIndexed()); }
  if (cut) for (const phi of [0, len]) {
    const g = new THREE.ShapeGeometry(new THREE.Shape(profile.map(([x, q]) => V2(q, x)))).toNonIndexed(), a = g.attributes.position, nn = g.attributes.normal, s = phi ? 1 : -1;
    for (let i = 0; i < a.count; i++) { const q = a.getX(i), x = a.getY(i); a.setXYZ(i, q * Math.sin(phi), x, q * Math.cos(phi)); nn.setXYZ(i, s * Math.cos(phi), 0, -s * Math.sin(phi)); }
    const v = k => new THREE.Vector3().fromBufferAttribute(a, k), N = new THREE.Vector3().fromBufferAttribute(nn, 0);
    if (v(1).sub(v(0)).cross(v(2).sub(v(0))).dot(N) < 0) for (let i = 0; i < a.count; i += 3) { const p = v(i + 1), q = v(i + 2); a.setXYZ(i + 1, q.x, q.y, q.z); a.setXYZ(i + 2, p.x, p.y, p.z); }
    geos.push(g);
  }
  const g = mergeGeometries(geos); g.rotateZ(-PI / 2); return g;
}
const DS = THREE.DoubleSide, std = o => new THREE.MeshPhysicalMaterial({ side: DS, ...o });
const M = {
  pex: std({ color: '#e3261c', roughness: .36, clearcoat: .4, clearcoatRoughness: .3 }), brass: std({ color: '#d9a441', metalness: .92, roughness: .3 }), steel: std({ color: '#c9ced4', metalness: .95, roughness: .24 }),
  slot: std({ color: '#2d3136', metalness: .4, roughness: .6 }), black: std({ color: '#24272c', metalness: .45, roughness: .42 }), bolt: std({ color: '#6b727b', metalness: .85, roughness: .35 }), grip: std({ color: '#e2231a', roughness: .42, clearcoat: .5 }),
  water: std({ color: '#2f8fe8', roughness: .12, transparent: true, opacity: .82, forceSinglePass: true }),
};
const mesh = (g, m) => { const o = new THREE.Mesh(g, m); o.castShadow = o.receiveShadow = true; return o; };
const group = (...a) => { const g = new THREE.Group(); g.add(...a); return g; };

function label(text, w) {
  const cv = new OffscreenCanvas(1024, 256), g = cv.getContext('2d'); g.fillStyle = '#ffffff'; g.font = '700 170px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(text, 512, 128);
  const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8;
  const arc = w / 4 / R, q = new THREE.CylinderGeometry(R + .006, R + .006, w, 24, 1, true, -arc / 2, arc), uv = q.attributes.uv; for (let i = 0; i < uv.count; i++) { const u = uv.getX(i), v = uv.getY(i); uv.setXY(i, v, 1 - u); }
  q.rotateZ(-PI / 2); return new THREE.Mesh(q, new THREE.MeshStandardMaterial({ map: tx, transparent: true, roughness: .5, polygonOffset: true, polygonOffsetFactor: -1 }));
}
function tube(L, cut, text) {                           // right end at x = 0
  const g = group(mesh(revolve([[-L, r], [-.02, r], [0, r + .02], [0, R - .03], [-.03, R], [-L, R]], cut), M.pex));
  if (text) { const l = label('PEX', 1.9); l.position.x = -L * .62; l.rotation.x = cut ? .75 : -.3; g.add(l); } return g;
}
// ribbed insert: tip at x = -INS, shoulder at x = 0
const insert = () => { const p = [[-INS, BORE], [-INS, .53]]; for (let i = 0; i < 4; i++) { const x = -INS + .08 + i * .31; p.push([x, .53], [x + .21, .595], [x + .24, .595], [x + .24, .53]); } p.push([0, .53], [0, .84], [.06, .88], [.24, .88], [.3, .84], [.3, BORE]); return p; };
function elbow(cut) {
  const a = mesh(revolve(insert(), cut), M.brass), b = mesh(revolve(insert(), false), M.brass), t = mesh(new THREE.TorusGeometry(.85, .76, 32, 40, PI / 2), M.brass);
  t.position.set(.28, -.85, 0); b.rotation.z = PI / 2; b.position.set(1.13, -1.13, 0); return group(a, b, t);
}
// stainless ring: a band with a raised ear at the top (+y). k = 0 open … 1 crimped. Rebuilt whenever k changes
function bandGeo(k) {
  const Rr = lerp(.835, .77, k), g = lerp(.33, .09, k), w = lerp(.29, .17, k), h = lerp(.36, .33, k), th = .05, W = .33, a0 = Math.asin(g / Rr), p = [];
  for (let i = 0; i <= 72; i++) { const a = a0 + (TAU - 2 * a0) * i / 72; p.push([Rr * Math.sin(a), Rr * Math.cos(a)]); }
  const c = .06, ear = [[-lerp(g, w, .5), Rr + h * .5], [-w, Rr + h - c], [-w + c, Rr + h], [w - c, Rr + h], [w, Rr + h - c], [lerp(g, w, .5), Rr + h * .5]], dense = []; let q = p[p.length - 1];
  for (const e of [...ear, p[0]]) { for (let j = 1; j <= 4; j++) dense.push([lerp(q[0], e[0], j / 4), lerp(q[1], e[1], j / 4)]); q = e; }
  dense.pop(); const P = [...p, ...dense], n = P.length, pos = [], idx = [], N = P.map((_, i) => { const a = P[(i + n - 1) % n], b = P[(i + 1) % n], dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1; return [-dy / l, dx / l]; });
  const at = (i, o, x) => [x, P[i][1] + N[i][1] * o, P[i][0] + N[i][0] * o];
  const strip = f => { const s = pos.length / 3; for (let i = 0; i < n; i++) pos.push(...f(i, 0), ...f(i, 1)); for (let i = 0; i < n; i++) { const a = s + 2 * i, b = s + 2 * ((i + 1) % n); idx.push(a, a + 1, b, b, a + 1, b + 1); } };
  const A = .02, B = A + th; strip((i, s) => at(i, B, s ? W : -W)); strip((i, s) => at(i, A, s ? W : -W)); strip((i, s) => at(i, s ? B : A, W)); strip((i, s) => at(i, s ? B : A, -W));
  const o = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); o.setIndex(idx); o.computeVertexNormals(); o.userData.Rr = Rr; return o;
}
function ring() {
  const g = new THREE.Group(), band = mesh(bandGeo(0), M.steel), inner = mesh(revolve([[-.3, .81], [.3, .81], [.3, .83], [-.3, .83]], false), M.steel); g.add(band, inner); const slots = [];
  for (let i = 0; i < 3; i++) { const s = new THREE.Mesh(new THREE.BoxGeometry(.13, .1, .02), M.slot), h = group(s); s.position.z = .905; h.rotation.x = -.12 + i * .27; g.add(h); slots.push(s); }   // the locking windows
  let last = 0; g.crimp = k => { if (Math.abs(k - last) > 1e-4) { band.geometry.dispose(); band.geometry = bandGeo(k); last = k; } const q = lerp(.835, .77, k); inner.scale.set(1, q / .835, q / .835); for (const s of slots) s.position.z = q + .068; }; g.position.x = RINGX; return g;
}
function tool() {                                       // seen from the front: jaws at the left, handles to the right; origin at the ear
  const jaw = s => {
    const sh = new THREE.Shape([[-.66, .3], [.02, .3], [.09, .05], [2.35, .05], [2.5, .4], [2.15, 1.02], [.35, 1.08], [-.2, .92], [-.66, .58]].map(([x, y]) => V2(x, y * s)));
    const b = mesh(new THREE.ExtrudeGeometry(sh, { depth: .5, bevelSize: .04, bevelThickness: .05, bevelSegments: 3 }), M.black); b.position.z = -.25;
    const bolts = [[.75, .58], [1.75, .56]].map(([x, y]) => { const q = mesh(new THREE.CylinderGeometry(.2, .2, .16, 32).rotateX(PI / 2), M.bolt); q.position.set(x, y * s, .36); return q; });
    const g = group(b, ...bolts), piv = group(g); g.position.x = -2.35; piv.position.x = 2.35; return piv;
  };
  const arm = s => {
    const bar = mesh(new THREE.BoxGeometry(1.9, .5, .36), M.black), gr = mesh(new THREE.CapsuleGeometry(.36, 1.5, 10, 28).rotateZ(PI / 2), M.grip); bar.position.x = .95; gr.position.x = 2.4; gr.scale.z = .8;
    const g = group(bar, gr); g.position.set(2.4, .12 * s, -.12); return g;
  };
  const u = jaw(1), d = jaw(-1), hu = arm(1), hd = arm(-1), pin = mesh(new THREE.CylinderGeometry(.34, .34, .75, 40).rotateX(PI / 2), M.bolt); pin.position.x = 2.4;
  const g = group(u, d, hu, hd, pin); g.squeeze = k => { u.rotation.z = -lerp(.15, 0, k); d.rotation.z = lerp(.15, 0, k); hu.rotation.z = lerp(.86, .5, k); hd.rotation.z = -lerp(.86, .5, k); }; return g;
}
function joint(L, L2) {                                 // the finished corner of the first photo
  const a = tube(L, false, true), e = elbow(false), b = tube(L2, false), r1 = ring(), r2 = ring(), dn = group(b, r2); dn.rotation.z = PI / 2; dn.position.set(1.13, -1.13, 0);
  r1.rotation.x = .5; r2.rotation.x = .3; const g = group(a, e, dn, r1); g.crimp = k => { r1.crimp(k); r2.crimp(k); }; return g;
}

export async function create(T) {
  const renderer = new THREE.WebGLRenderer({ alpha: true, antialias: true, preserveDrawingBuffer: true }); renderer.setSize(VW, VH); renderer.setClearColor(0, 0);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.12;
  const env = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), .04).texture;
  const D = 17, cam = new THREE.PerspectiveCamera(2 * Math.atan(VH / 200 / D) * 180 / PI, VW / VH, 1, 60); cam.position.set(0, 0, D);
  const stage = () => {
    const s = new THREE.Scene(); s.environment = env; s.environmentIntensity = .85;
    const l = new THREE.DirectionalLight('#fff6ea', 2.3); l.position.set(-3, 6.5, 13); l.castShadow = true; l.shadow.mapSize.set(1024, 1024); Object.assign(l.shadow.camera, { left: -7, right: 7, top: 7, bottom: -7, near: 1, far: 30 }); l.shadow.radius = 9; l.shadow.bias = -.0006; l.shadow.normalBias = .02; s.add(l);
    const b = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), new THREE.ShadowMaterial({ opacity: .12 })); b.position.z = -1.6; b.receiveShadow = true; s.add(b); return s;
  };
  const cells = [], pivot = (s, x, y, k = 1, tilt = .42) => { const a = new THREE.Group(), b = new THREE.Group(); a.position.set(x, y, 0); a.rotation.x = tilt; a.scale.setScalar(k); a.add(b); s.add(a); return b; };
  const drops = (parent, n, m = M.water) => Array.from({ length: n }, () => { const d = mesh(new THREE.SphereGeometry(.1, 20, 16), m); parent.add(d); return d; });

  { // 1 · the corner leaks while the ring is loose; in the last view it holds
    const s = stage(), G = pivot(s, .25, 1.2, 1.08, .3), j = joint(3, 2), dr = drops(s, 7); G.add(j);
    cells.push({ s, at: t => { G.rotation.y = -.34 + .14 * Math.sin(t * .9); const done = ez(t, 28.75, 29.1); j.crimp(done); dr.forEach((d, i) => { const u = (t * 1.15 + i / 7) % 1; d.visible = done < .1 && u < .97; d.position.set(.05 + .16 * Math.sin(i * 5), .25 - 3.1 * u * u, .75); const q = Math.min(1, u * 6) * 1.1; d.scale.set(q, q * (1 + u * .7), q); }); } });
  }
  { // 2 · square cut, then the ring goes on first
    const s = stage(), G = pivot(s, 0, 1.4), p = tube(4.7, false, true), q = tube(1.7, false), rg = ring(); p.position.x = 1; q.position.x = 2.7; G.add(p, q, rg); G.rotation.y = -.34;
    const blade = group(mesh(new THREE.CylinderGeometry(1.25, 1.25, .05, 72).rotateZ(PI / 2), M.steel), mesh(new THREE.CylinderGeometry(.3, .3, .22, 32).rotateZ(PI / 2), M.black)); blade.position.x = 1; G.add(blade);
    cells.push({ s, at: t => { const u = ez(t, T.cut - .5, T.cut), v = ez(t, T.cut + .05, T.cut + .4), f = ez(t, T.cut, T.cut + .45), g = ez(t, T.ring, T.ring + .75);
      blade.position.y = lerp(2.2, .15, u) + 2.2 * v; blade.rotation.x = t * 14; blade.scale.setScalar(Math.max(.001, ez(t, T.cut - .55, T.cut - .38) * (1 - ez(t, T.cut + .22, T.cut + .4))));
      q.position.set(2.7 + 1.6 * f, -5.5 * f * f, 0); q.rotation.z = -.9 * f; q.visible = f < .99; rg.visible = t > T.ring - .15; rg.position.set(lerp(4.4, .25, g), 0, 0); rg.rotation.x = lerp(1.6, .5, g); } });
  }
  { // 3 · the insert goes in up to its shoulder
    const s = stage(), G = pivot(s, -.35, 1.95, 1.36), p = tube(2.6, true), e = elbow(true), rg = ring(); G.add(p, e, rg); rg.rotation.x = -.95;
    cells.push({ s, at: t => { e.position.x = lerp(2.3, 0, ez(t, T.push, T.push + .85)); G.rotation.y = lerp(.3, -.22, ez(t, 9.3, 13.6)); } });
  }
  { // 4 · end-on: the jaws squeeze the ear, the ring gets smaller and presses the tube
    const s = stage(), G = pivot(s, -2.45, 1.3, 1.75, .1), A = new THREE.Group(), rg = ring(), tl = tool(); rg.position.x = -.42; const p = tube(2.2, false), e = mesh(revolve(insert().slice(0, -5).concat([[-.02, .53], [-.02, BORE]]), false), M.brass); A.add(p, e, rg); rg.rotation.x = -PI / 2; A.rotation.y = -PI / 2; G.add(A); tl.position.set(-.13, 1.3, -.35); s.add(tl);
    cells.push({ s, at: t => { const k = ez(t, T.crimp, T.crimp + 1.25), i = ez(t, 13.75, 14.55), o = ez(t, T.crimp + 1.6, T.crimp + 2.1) * .0; rg.crimp(k); p.scale.set(1, 1 - .03 * k, 1 - .03 * k); tl.squeeze(k); tl.position.x = lerp(6, -.13 - .11 * k, i) + o; G.rotation.y = lerp(.42, .3, ez(t, 13.6, 17)); } });
  }
  { // 5 · inside the wall, magnified: ribs, tube, ring, water
    const s = stage(); s.children[1].visible = false; const G = new THREE.Group(); G.position.y = .7; G.rotation.set(.16, -.2, 0); s.add(G);
    const X0 = -5.4, X1 = 5.4, TIP = -3.1, n = 170, xs = Array.from({ length: n + 1 }, (_, i) => lerp(X0, X1, i / n)), rib = x => { if (x < TIP) return -1.9; const u = ((x - TIP) / 1.15) % 1, q = u < .78 ? u / .78 : 0; return -.75 + .6 * (u > .78 && u < .84 ? 1 - (u - .78) / .06 : q); };
    const win = x => ez(x, -2.35, -1.75) * (1 - ez(x, 1.75, 2.35)), low = (x, k) => lerp(-.13, Math.min(-.13, rib(x)) - .01, k * win(x)), up = (x, k) => 1.05 - .42 * k * win(x);
    const slab = (top, bot, m, z, d) => { const o = mesh(new THREE.BufferGeometry(), m); o.position.z = z; o.build = (k, a = X0, b = X1) => { const q = xs.filter(x => x >= a && x <= b), sh = new THREE.Shape([...q.map(x => V2(x, top(x, k))), ...q.reverse().map(x => V2(x, bot(x, k)))]); o.geometry.dispose(); o.geometry = new THREE.ExtrudeGeometry(sh, { depth: d, bevelEnabled: false }); }; G.add(o); return o; };
    const br = slab(x => rib(x), () => -2.0, M.brass, -1, 2), px = slab(up, low, M.pex, -1, 2), wm = M.water.clone(), wl = M.water.clone(), w1 = slab(low, x => x < TIP ? -5.2 : Math.min(rib(x), -.13), wm, -1, 1.94), w2 = slab(low, x => Math.min(rib(x), -.13), wl, -1, 1.94), w3 = slab(() => -2.02, () => -5.2, wm, -1, 1.94); br.build(0, TIP, X1); w3.build(0, TIP, X1);
    const st = mesh(new THREE.BoxGeometry(3.4, .36, 2.1), M.steel); G.add(st); const am = std({ color: '#e8743b', roughness: .45 }), arrows = [-1.05, 0, 1.05].map(x => { const c = mesh(new THREE.ConeGeometry(.24, .42, 28).rotateX(PI), am), b = mesh(new THREE.CylinderGeometry(.09, .09, .55, 20), am); b.position.y = .45; const g = group(c, b); g.position.set(x, 2.2, .3); G.add(g); return g; });
    const dr = drops(G, 9);
    cells.push({ s, at: t => { const k = ez(t, T.press, T.press + 1.5); px.build(k); w1.build(k, X0, -1.95); w2.build(k, -1.95, X1); wl.opacity = .82 * (1 - ez(t, T.press + .5, T.press + 1.5)); w2.visible = wl.opacity > .02; st.position.y = up(0, k) + .19; const b = .16 * Math.sin(t * 7) * (1 - k); arrows.forEach(a => { a.position.y = up(0, k) + .72 + b + .12 * (1 - k); });
      dr.forEach((d, i) => { const u = (t * .38 + i / 9) % 1, x = lerp(-3, 5.2, u), stop = -2.1 - .75 * ((i * .37) % 1); const xx = k > .5 ? Math.min(x, stop) : x; d.visible = k < .6 || x < stop; d.position.set(xx, Math.max(rib(xx), -.62) * .5 + low(xx, k) * .5 - .02, .98); d.scale.setScalar(clamp((low(xx, k) - rib(xx)) * 1.5, .15, .9)); }); }, clipLabels: true });
  }
  { // 6 · done
    const s = stage(), G = pivot(s, .1, 1.95, 1.28, .3), j = joint(3, 2); G.add(j); j.crimp(1);
    cells.push({ s, at: t => { G.rotation.y = lerp(-.62, .3, ez(t, 23.8, 28.4)); } });
  }
  const cache = cells.map(() => { const c = new OffscreenCanvas(VW, VH); return { c, g: c.getContext('2d'), t: -1 }; });
  return (i, t) => { const k = cache[i]; if (k.t !== t) { cells[i].at(t); renderer.render(cells[i].s, cam); k.g.clearRect(0, 0, VW, VH); k.g.drawImage(renderer.domElement, 0, 0); k.t = t; } return k.c; };
}
