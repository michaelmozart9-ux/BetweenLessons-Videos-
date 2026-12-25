// A million monkeys -> a million computers -> Beethoven's Fifth. window.render(t) is a pure function of t.
import * as THREE from "three";
import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";
import { RoundedBoxGeometry } from "three/addons/geometries/RoundedBoxGeometry.js";
await Promise.all(["900 80px Inter", "700 30px Inter", "60px Bravura"].map((f) => document.fonts.load(f)));
const T = window.__TIMING__, $ = (i) => document.getElementById(i), { MORPH, STOP, HIT, FIN, VO, L } = T;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, k) => a + (b - a) * k, ease = (k) => 1 - Math.pow(1 - clamp(k), 3), io = (k) => { k = clamp(k); return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
const back = (k) => { k = clamp(k); const c = 2.2; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); }, h01 = (n) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const v3 = (...a) => new THREE.Vector3(...a), C = (c) => new THREE.Color(c);
const R = new THREE.WebGLRenderer({ canvas: $("gl"), antialias: true, preserveDrawingBuffer: true }); R.setSize(1080, 1920, false); R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.25; R.localClippingEnabled = true;
const S = new THREE.Scene(), cam = new THREE.PerspectiveCamera(50, 1080 / 1920, .05, 400); S.fog = new THREE.Fog("#8fd3ff", 14, 75); S.background = C("#8fd3ff");
S.environment = new THREE.PMREMGenerator(R).fromScene(new RoomEnvironment(), .04).texture; S.environmentIntensity = .55;
const amb = new THREE.AmbientLight("#fff", .8), sun = new THREE.DirectionalLight("#fff3d6", 2.4); sun.position.set(-6, 12, 9); S.add(amb, sun);
const M = (c, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: .65, ...o });
// ---------- world 1: the field
const F = new THREE.Group(); S.add(F);
const NX = 27, NZ = 40, SP = 1.75, N = NX * NZ, U = [];
for (let z = 0; z < NZ; z++) for (let x = 0; x < NX; x++) { const i = z * NX + x; U.push({ x: (x - (NX - 1) / 2) * SP + (z % 2 ? SP / 2 : 0) + (h01(i) - .5) * .2, z: -z * SP * .92, i, r: h01(i + 9), hero: z === 0 && x === (NX - 1) / 2 }); }
const ground = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), M("#6cc551", { roughness: 1 })); ground.rotation.x = -Math.PI / 2; ground.position.z = -60; F.add(ground);
const part = (geo, mat) => { const m = new THREE.InstancedMesh(geo, mat, N); m.frustumCulled = false; F.add(m); return m; };
const br = M("#7a4a28"), tan = M("#e8b98a"), blk = M("#1b1420", { roughness: .3 }), grey = M("#2f3b4a", { roughness: .4, metalness: .3 }), wht = M("#fbf7ea");
const sph = (r, a = 1, b = 1, c = 1) => new THREE.SphereGeometry(r, 16, 12).scale(a, b, c);
// monkey parts: [mesh, x, y, z]
const mk = [[part(sph(.36, 1, 1.15, .85), br), 0, .5, 0], [part(sph(.33), br), 0, 1.12, .04], [part(sph(.22, 1.15, .95, .7), tan), 0, 1.04, .26], [part(sph(.2, 1.2, .7, .5), tan), 0, 1.22, .22], [part(sph(.13, 1, 1, .5), tan), -.35, 1.14, 0], [part(sph(.13, 1, 1, .5), tan), .35, 1.14, 0],
  [part(sph(.055), blk), -.1, 1.22, .325], [part(sph(.055), blk), .1, 1.22, .325], [part(new RoundedBoxGeometry(.74, .22, .46, 2, .05), M("#d8433b", { roughness: .4 })), 0, .42, .62], [part(new THREE.BoxGeometry(.5, .42, .02), wht), 0, .68, .5]];
const armL = part(new THREE.CapsuleGeometry(.075, .34, 4, 8), br), armR = part(new THREE.CapsuleGeometry(.075, .34, 4, 8), br);
// computer parts
const pc = [[part(new RoundedBoxGeometry(1.0, .78, .1, 2, .04), grey), 0, 1.02, 0], [part(new THREE.BoxGeometry(.14, .32, .1), grey), 0, .52, -.02], [part(new RoundedBoxGeometry(.5, .06, .34, 2, .02), grey), 0, .36, 0], [part(new RoundedBoxGeometry(1.16, .12, .4, 2, .03), blk), 0, .36, .55], [part(new THREE.BoxGeometry(1.08, .06, .32), wht), 0, .43, .57]];
const bk = Array.from({ length: 5 }, (_, k) => [part(new THREE.BoxGeometry(.09, .06, .18), blk), [-.36, -.18, .08, .24, .4][k], .48, .5]);
const scrM = new THREE.MeshBasicMaterial({ toneMapped: false }), scr = part(new THREE.PlaneGeometry(.88, .66), scrM); const eyeM = new THREE.MeshBasicMaterial({ color: "#fff", toneMapped: false }), eyeL = part(new THREE.CircleGeometry(.07, 14), eyeM), eyeR = part(new THREE.CircleGeometry(.07, 14), eyeM), mouth = part(new THREE.PlaneGeometry(.2, .05), eyeM);
const desk = part(new RoundedBoxGeometry(1.36, .3, 1.05, 2, .04), M("#c98b4f")); 
const HUE = ["#ff4d6d", "#ff9f1c", "#ffd23f", "#2ec4b6", "#4cc3ff", "#9b5de5", "#ff5fa2", "#7dff9b"].map(C), O = new THREE.Object3D(), tc = C("#000"), GOLD = C("#FFC21A");
const setI = (m, i, x, y, z, s, rx = 0, rz = 0) => { O.position.set(x, y, z); O.rotation.set(rx, 0, rz); O.scale.setScalar(Math.max(1e-4, s)); O.updateMatrix(); m.setMatrixAt(i, O.matrix); };
const all = [...mk.map((q) => q[0]), armL, armR, ...pc.map((q) => q[0]), ...bk.map((q) => q[0]), scr, eyeL, eyeR, mouth, desk];
// flying letters + flying notes
const letTex = [..."ASDFGHJKLQWERTYUIO?!&"].map((c) => { const k = document.createElement("canvas"); k.width = k.height = 128; const g = k.getContext("2d"); g.font = "900 100px Inter"; g.textAlign = "center"; g.textBaseline = "middle"; g.lineWidth = 14; g.strokeStyle = "#0B0620"; g.lineJoin = "round"; g.strokeText(c, 64, 68); g.fillStyle = "#fff"; g.fillText(c, 64, 68); const t = new THREE.CanvasTexture(k); t.colorSpace = THREE.SRGBColorSpace; return t; });
const lets = Array.from({ length: 90 }, (_, i) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: letTex[i % letTex.length], transparent: true, depthWrite: false, fog: false })); F.add(s); const z = 2 + Math.floor(h01(i + 40) * 8); return { s, x: (h01(i) - .5) * (4 + z * 1.6), z: -z * SP * .92 + .5, p: h01(i + 7), v: 1.4 + h01(i + 3) }; });
const NB = 420, barM = new THREE.InstancedMesh(new RoundedBoxGeometry(.12, .42, .08, 2, .03), new THREE.MeshBasicMaterial({ toneMapped: false }), NB); barM.frustumCulled = false; F.add(barM); const bars = Array.from({ length: NB }, (_, i) => { const u = U[Math.floor(Math.pow(h01(i * 3), 1.5) * N * .5)]; barM.setColorAt(i, HUE[i % 8]); return { x: u.x + (h01(i + 1) - .5) * .9, z: u.z + .5, p: h01(i + 2), v: 2.4 + h01(i + 5) * 2 }; });
// ---------- piano builder (falling notes land on it)
const DEG = { 0: 0, 2: 1, 4: 2, 5: 3, 7: 4, 9: 5, 11: 6 }, isW = (m) => DEG[m % 12] !== undefined, NM = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 }, P = (n) => 12 * (+n.slice(-1) + 1) + NM[n[0]] + (n[1] === "b" ? -1 : 0);
function piano(lo, hi, kw) { const g = new THREE.Group(), K = {}, wi = (m) => Math.floor(m / 12) * 7 + DEG[m % 12], n = wi(hi) - wi(lo) + 1, X = (m) => (isW(m) ? wi(m) - wi(lo) : wi(m - 1) - wi(lo) + .5) * kw - (n - 1) * kw / 2;
  for (let m = lo; m <= hi; m++) { const w = isW(m), k = new THREE.Mesh(new RoundedBoxGeometry(w ? kw * .94 : kw * .58, kw * .5, w ? kw * 6 : kw * 3.8, 2, kw * .05), M(w ? "#fffaf0" : "#17111f", { roughness: .28, emissive: "#fff", emissiveIntensity: 0 })); k.position.set(X(m), w ? 0 : kw * .42, w ? 0 : -kw * 1.1); g.add(k); K[m] = { k, y: k.position.y, c: k.material.color.clone() }; }
  const b = new THREE.Mesh(new RoundedBoxGeometry(n * kw + kw, kw * 1.2, kw * 7.4, 3, kw * .2), M("#241640", { roughness: .35 })); b.position.set(0, -kw * .75, -kw * .3); g.add(b); return { g, K, X, kw }; }
function dropNotes(pn, list, mul, col, off, V) { return list.flatMap((n) => off.map((o) => { const m = P(n.n) + o, len = Math.max(.1, n.d * V * .92), k = new THREE.Mesh(new RoundedBoxGeometry(pn.kw * (isW(m) ? .8 : .56), len, pn.kw * .5, 2, Math.min(pn.kw * .16, len / 2.1)), new THREE.MeshStandardMaterial({ color: C(col).multiplyScalar(.35), emissive: col, emissiveIntensity: .8, toneMapped: false, fog: false })); pn.g.add(k); return { n, m, k, len, V }; })); }
function playPiano(pn, list, t, col) { const lv = {}; for (const q of list) { const y = (q.n.t - t) * q.V, b = pn.kw * .35, z = -pn.kw * 3.05; const top = b + y + q.len, bot = Math.max(b, b + y); q.k.visible = top > b + .02 && y < 14; if (q.k.visible) { const h = top - bot; q.k.scale.y = h / q.len; q.k.position.set(pn.X(q.m), bot + h / 2, z); } const a = t - q.n.t; if (a >= 0) lv[q.m] = Math.max(lv[q.m] || 0, a < q.n.d ? 1 : Math.exp(-(a - q.n.d) * 7)); }
  for (const m in pn.K) { const { k, y, c } = pn.K[m], l = lv[m] || 0; k.position.y = y - pn.kw * .14 * l; k.material.color.copy(c).lerp(C(col), .9 * l); k.material.emissive.set(col); k.material.emissiveIntensity = .7 * l; } return Math.max(0, ...Object.values(lv)); }
const small = piano(60, 72, .2); small.g.position.set(0, .62, 1.0); F.add(small.g); const nA = dropNotes(small, T.notes.filter((n) => n.g === "a"), 1, "#FFC21A", [0], 3.2), nB = dropNotes(small, T.notes.filter((n) => n.g === "b"), 1, "#7dff9b", [0], 3.2);
// hero face screen
const fc = document.createElement("canvas"); fc.width = 512; fc.height = 384; const fg = fc.getContext("2d"), ft = new THREE.CanvasTexture(fc); ft.colorSpace = THREE.SRGBColorSpace; let fk = "";
function face(kind) { if (kind === fk) return; fk = kind; fg.fillStyle = kind === "old" ? "#3c5a3a" : "#FFC21A"; fg.fillRect(0, 0, 512, 384); fg.fillStyle = "#1b1420"; const e = (x) => { fg.beginPath(); if (kind === "wow") fg.arc(x, 150, 44, 0, 7); else if (kind === "old") fg.rect(x - 46, 150, 92, 16); else fg.arc(x, 150, 30, 0, 7); fg.fill(); }; e(150); e(362); if (kind === "wow") { fg.fillStyle = "#fff"; [165, 377].forEach((x) => { fg.beginPath(); fg.arc(x, 136, 14, 0, 7); fg.fill(); }); fg.fillStyle = "#1b1420"; } fg.beginPath(); if (kind === "wow") fg.ellipse(256, 280, 46, 58, 0, 0, 7); else if (kind === "old") fg.rect(196, 280, 120, 14); fg.fill(); ft.needsUpdate = true; }
const hs = new THREE.Mesh(new THREE.PlaneGeometry(.88, .66), new THREE.MeshBasicMaterial({ map: ft, toneMapped: false })); hs.position.set(0, 1.02, .062); F.add(hs);
const spot = new THREE.PointLight("#ffd36b", 0, 9, 1.4); spot.position.set(0, 3, 2.4); F.add(spot);
const sunS = new THREE.Mesh(new THREE.SphereGeometry(2.4, 24, 16), new THREE.MeshBasicMaterial({ color: "#fff2b0", fog: false, toneMapped: false })); F.add(sunS);
// ---------- world 2: planet + stars
const W2 = new THREE.Group(); S.add(W2); W2.position.set(0, 0, 300);
const pcv = document.createElement("canvas"); pcv.width = 1024; pcv.height = 512; { const g = pcv.getContext("2d"); g.fillStyle = "#1d6fd8"; g.fillRect(0, 0, 1024, 512); for (let i = 0; i < 16; i++) { g.fillStyle = ["#4fbf5a", "#3fa34d", "#86c25a", "#d9c07a"][i % 4]; const x = h01(i + 60) * 1024, y = 110 + h01(i + 70) * 290; for (let j = 0; j < 22; j++) { for (const dx of [-1024, 0, 1024]) { g.beginPath(); g.ellipse(x + dx + (h01(i * 31 + j) - .5) * 190, y + (h01(i * 17 + j) - .5) * 110, 16 + 36 * h01(i + j * 3), 12 + 24 * h01(i + j * 5), 0, 0, 7); g.fill(); } } } g.fillStyle = "#eef7ff"; g.fillRect(0, 0, 1024, 34); g.fillRect(0, 484, 1024, 28); }
const ptx = new THREE.CanvasTexture(pcv); ptx.colorSpace = THREE.SRGBColorSpace; ptx.wrapS = THREE.RepeatWrapping; const plM = new THREE.MeshStandardMaterial({ map: ptx, roughness: .8, fog: false, emissive: "#ff4a12", emissiveIntensity: 0 }), planet = new THREE.Mesh(new THREE.SphereGeometry(3, 64, 48), plM); W2.add(planet);
const atm = new THREE.Mesh(new THREE.SphereGeometry(3.18, 48, 32), new THREE.MeshBasicMaterial({ color: "#6fc3ff", transparent: true, opacity: .22, side: THREE.BackSide, fog: false })); W2.add(atm);
const NS = 1600, sp = new Float32Array(NS * 3), sc = new Float32Array(NS * 3), sd = []; for (let i = 0; i < NS; i++) { const a = h01(i) * 6.283, y = h01(i + 5000) * 2 - 1, r = 60 + 40 * h01(i + 900), q = Math.sqrt(1 - y * y); sp.set([Math.cos(a) * q * r, y * r, -Math.abs(Math.sin(a) * q * r)], i * 3); sd.push(h01(i + 77)); }
const sg = new THREE.BufferGeometry(); sg.setAttribute("position", new THREE.BufferAttribute(sp, 3)); sg.setAttribute("color", new THREE.BufferAttribute(sc, 3)); W2.add(new THREE.Points(sg, new THREE.PointsMaterial({ size: .75, vertexColors: true, fog: false, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })));
// ---------- world 3: manuscript + finale piano
const W3 = new THREE.Group(); S.add(W3); W3.position.set(0, 0, -300);
const ms = document.createElement("canvas"); ms.width = 1200; ms.height = 760; { const g = ms.getContext("2d"); g.fillStyle = "#e9d3a2"; g.fillRect(0, 0, 1200, 760); for (let i = 0; i < 500; i++) { g.fillStyle = `rgba(110,70,20,${.05 * h01(i)})`; g.beginPath(); g.arc(h01(i + 1) * 1200, h01(i + 2) * 760, 4 + 40 * h01(i + 3), 0, 7); g.fill(); } g.strokeStyle = g.fillStyle = "#2a1a0c"; g.lineWidth = 4; const Y = 470, G = 40; for (let i = 0; i < 5; i++) { g.beginPath(); g.moveTo(60, Y - i * G); g.lineTo(1140, Y - i * G); g.stroke(); } g.font = "160px Bravura"; g.fillText("\uE050", 80, Y - G); [["\uE260", 200, Y - 2 * G], ["\uE260", 240, Y - 3.5 * G], ["\uE260", 280, Y - 1.5 * G]].forEach(([s, x, y]) => g.fillText(s, x, y)); g.fillText("\uE4E6", 370, Y - 2 * G);
  [480, 580, 680].forEach((x) => { g.fillText("\uE0A4", x, Y - G); g.fillRect(x + 42, Y - G - 145, 5, 142); }); g.fillRect(522, Y - G - 148, 205, 18); g.fillRect(800, Y - 4 * G, 5, 4 * G); g.fillText("\uE0A3", 920, Y); g.fillRect(962, Y - 142, 5, 140); g.fillText("\uE4C0", 912, Y - 5 * G); g.font = "150px Bravura"; g.fillText("\uE52F", 455, Y + 135); }
const mt = new THREE.CanvasTexture(ms); mt.colorSpace = THREE.SRGBColorSpace; mt.anisotropy = 8; const sheet = new THREE.Mesh(new THREE.PlaneGeometry(4.6, 2.91), new THREE.MeshBasicMaterial({ map: mt, fog: false, transparent: true, toneMapped: false })); W3.add(sheet); 
const skyM = new THREE.ShaderMaterial({ depthWrite: false, fog: false, uniforms: { e: { value: 0 }, t: { value: 0 } }, vertexShader: "varying vec2 u; void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}", fragmentShader: "varying vec2 u;uniform float e,t;void main(){vec3 a=vec3(.16,.01,.22),b=vec3(.95,.12,.25);float d=length((u-vec2(.5,.45))*vec2(1.,1.2));vec3 c=mix(b,a,smoothstep(.0,.5,d));float an=atan(u.x-.5,u.y-.40);c+=vec3(1.,.6,.15)*pow(.5+.5*sin(an*18.+t*.7),6.)*smoothstep(.7,.05,d)*(.35+.6*e);c+=vec3(1.,.8,.4)*smoothstep(.22,.0,d)*e;gl_FragColor=vec4(c,1.);}" });
const sky = new THREE.Mesh(new THREE.PlaneGeometry(60, 70), skyM); sky.position.set(0, 4, -14); W3.add(sky); const big = piano(36, 84, .235); W3.add(big.g); const nF = dropNotes(big, T.notes.filter((n) => n.g === "f"), 1, "#FFD23F", [0, -12, 12, -24], 6.5).filter((q) => q.m >= 36 || (q.k.visible = false)); const dots = new THREE.InstancedMesh(new THREE.BoxGeometry(.09, .16, .02), new THREE.MeshBasicMaterial({ toneMapped: false, fog: false }), 260); dots.frustumCulled = false; W3.add(dots); for (let i = 0; i < 260; i++) dots.setColorAt(i, HUE[i % 8]);

function field(t) {
  const off = ease((t - STOP) / .12), old = clamp((t - VO[6]) / 1.5), dim = lerp(1, .16, off) * 1;
  for (const u of U) { const i = u.i, w = MORPH + Math.min(.9, Math.hypot(u.x, u.z) * .022), k = (t - w) / .34, sm = k < 0 ? 1 : 1 - ease(k * 2.2), sp = k < .3 ? 0 : back((k - .3) / .7), b = Math.floor(t * 9 + u.r * 9), hop = sm > .05 ? .05 * Math.abs(Math.sin(t * 13 + u.r * 20)) : 0;
    for (const [m, x, y, z] of mk) setI(m, i, u.x + x * sm, (y + (y > .9 ? hop : 0)) * sm, u.z + z * sm, sm, 0, 0);
    const a = Math.sin(t * 24 + u.r * 30); setI(armL, i, u.x - .3 * sm, (.62 + .05 * a) * sm, u.z + .32 * sm, sm, 1.15 + .25 * a, .25); setI(armR, i, u.x + .3 * sm, (.62 - .05 * a) * sm, u.z + .32 * sm, sm, 1.15 - .25 * a, -.25);
    const run = t < STOP, jig = run ? .03 * Math.sin(t * 30 + u.r * 40) : 0, s = sp; for (const [m, x, y, z] of pc) setI(m, i, u.x + x * s, y * s + jig * s, u.z + z * s, s); for (const [m, x, y, z] of bk) setI(m, i, u.x + x * s, y * s + jig * s, u.z + z * s, s);
    const hs0 = u.hero && t > STOP ? 0 : s; setI(scr, i, u.x, 1.02 * s + jig * s, u.z + .055 * s, hs0); const bl = h01(b + i) > .1 ? 1 : .15; setI(eyeL, i, u.x - .18 * s, 1.08 * s + jig, u.z + .062 * s, hs0 * bl); setI(eyeR, i, u.x + .18 * s, 1.08 * s + jig, u.z + .062 * s, hs0 * bl); setI(mouth, i, u.x, .88 * s + jig, u.z + .062 * s, hs0 * (run ? .6 + .8 * h01(b * 3 + i) : 1)); setI(desk, i, u.x, .16, u.z + .3, 1);
    tc.copy(HUE[Math.floor(h01(b * 7 + i) * 8)]).multiplyScalar(dim * lerp(1, .7, u.r * .4)); if (off > .5) tc.lerp(C("#1b2b3a"), .7); scr.setColorAt(i, tc); }
  for (const m of all) m.instanceMatrix.needsUpdate = true; scr.instanceColor.needsUpdate = true;
  lets.forEach((q) => { const c = (t * q.v * .55 + q.p) % 1, v = t < MORPH + .2 ? 1 : 0; q.s.visible = v > 0; q.s.position.set(q.x + Math.sin(c * 6 + q.p * 9) * .25, .9 + c * 3.4, q.z); q.s.scale.setScalar(.42 * Math.sin(Math.PI * c)); });
  const on = clamp((t - MORPH - .3) / .5) * (1 - clamp((t - STOP) / .1)); bars.forEach((q, i) => { const c = (t * q.v * .33 + q.p) % 1; setI(barM, i, q.x, .8 + c * 6.5, q.z, on * Math.sin(Math.PI * Math.min(1, c * 1.3 + .05)) * 1.1); }); barM.instanceMatrix.needsUpdate = true;
  // light
  const day = t > VO[6] - .1 ? .5 + .5 * Math.cos((t - VO[6] + .1) * 2 * Math.PI / .62) : 1, sk = C("#8fd3ff").lerp(C("#7a5cff"), clamp((t - MORPH) / 4) * .85); if (off) sk.lerp(C("#0d1026"), off * .95); if (t > VO[5]) { const q = clamp((t - VO[5]) / .5); sk.lerp(C("#23355e").lerp(C("#ffb27a"), day), q * .9); }
  S.background.copy(sk); S.fog.color.copy(sk); ground.material.color.copy(C("#6cc551")).lerp(C("#20304f"), off * .8).lerp(C("#7a8a3a"), old * .6); amb.intensity = lerp(.8, .22, off) + old * .25; sun.intensity = lerp(2.4, .25, off) + old * day * 1.2; spot.intensity = 30 * off * (1 - .5 * old);
  const g2 = M; grey.color.copy(C("#2f3b4a")).lerp(C("#5c6b32"), old); wht.color.copy(C("#fbf7ea")).lerp(C("#b9b07a"), old * .8);
  const sa = (t - VO[6]) * Math.PI / .62 ; sunS.visible = t > VO[5] + .3; sunS.position.set(-Math.cos(sa % Math.PI) * 16, 6 + Math.sin(sa % Math.PI) * 13, -48);
  const up = back((t - STOP - .05) / .3); small.g.visible = hs.visible = t > STOP; small.g.scale.setScalar(Math.max(.001, up)); hs.scale.setScalar(1); face(t < VO[5] ? "wow" : t > VO[6] + .8 ? "old" : "wow"); playPiano(small, nA, t, "#FFC21A"); if (t > 12.9) { nA.forEach((q) => (q.k.visible = false)); playPiano(small, nB, t, "#7dff9b"); } else nB.forEach((q) => (q.k.visible = false));
}
function camera(t) {
  let p, l; const sh = (c, a) => (t > c && t < c + .6 ? a * Math.exp(-(t - c) * 7) : 0);
  if (t < MORPH) { const k = io(t / MORPH); p = v3(lerp(.5, 0, k), lerp(1.9, 3.7, k), lerp(3.7, 6.6, k)); l = v3(0, lerp(1.25, 1.5, k), lerp(-1, -6, k)); }
  else if (t < STOP) { const k = (t - MORPH) / (STOP - MORPH), a = Math.sin(k * 2.4) * 2.4; p = v3(a * .6, lerp(3.7, 5.4, io(k)), lerp(6.6, 7.6, k)); l = v3(0, lerp(1.5, 1.9, k), lerp(-6, -9, k)); }
  else if (t < 15.35) { const k = io((t - STOP) / .32), d = (t - STOP) / 4.6; p = v3(1.44 * (1 - k) + Math.sin(d * 1.1) * .9 * k, lerp(5.4, 2.35, k), lerp(7.6, 5.2 - d * .5, k)); l = v3(0, lerp(1.9, 1.55, k), lerp(-9, .4, k)); }
  if (p) { const s = sh(HIT + .6, .16) + sh(MORPH + .1, .1) + sh(HIT, .05); p.x += s * Math.sin(t * 95); p.y += s * Math.cos(t * 83); cam.position.copy(p); cam.lookAt(l); return; }
  if (t < VO[10] - .2) { const k = clamp((t - 15.35) / 4.8); cam.position.set(0, .4, 300 + lerp(9.5, 19, io(k))); cam.lookAt(0, .3 + 0.5 * k, 300); return; }
  if (t < FIN) { const k = (t - VO[10] + .2) / (FIN - VO[10] + .2); cam.position.set(0, 0, -300 + lerp(10.6, 9.6, k)); cam.lookAt(0, .1, -300); return; }
  const a = t - FIN, s = [0, .21, .42, .63].reduce((q, c, i) => q + (a > c ? (i === 3 ? .34 : .13) * Math.exp(-(a - c) * 7) : 0), 0), k = ease(a / 2.2); cam.position.set(s * Math.sin(t * 97), lerp(3.9, 5.0, k) + s * Math.cos(t * 81), -300 + lerp(9.4, 12.6, k)); cam.lookAt(0, lerp(1.9, 2.6, k), -300.6);
}
const cue = (t) => { let r = null; for (const c of T.cap) if (t >= c.t) r = c; return r; };
function pop(id, html, a, s = 1.3) { const e = $(id); if (!html) { e.style.opacity = 0; return; } if (e.dataset.h !== html) { e.dataset.h = html; e.innerHTML = html; } e.style.opacity = clamp(a / .06 + (a >= 0 && T._0 ? 1 : 0)); e.style.transform = `scale(${lerp(s, 1, ease(a / .2)).toFixed(3)})`; }
const fmt = (n) => Math.round(n).toLocaleString("en-US");
function ui(t) {
  const c = cue(t) || T.cap[0]; pop("cap", t > FIN ? "" : c.html, Math.max(t - c.t, t < .1 ? .1 : 0), 1.22);
  let n = "", u = "", a = 0; if (t > MORPH + .35 && t < VO[2] + .2) { n = "1,000,000"; u = "computers"; a = t - MORPH - .35; }
  if (t >= VO[4] && t < VO[5]) { n = "6"; u = "seconds"; a = t - VO[4]; } if (t >= VO[6] && t < VO[7]) { const k = ease((t - VO[6]) / 1.2); n = fmt(11 * k); u = "years"; a = t - VO[6]; } if (t >= VO[8] && t < VO[9]) { const k = Math.pow(clamp((t - VO[8]) / 1.7), 2.2); n = fmt(683e6 * k); u = "years"; a = t - VO[8]; }
  $("num").style.fontSize = n.length > 9 ? "150px" : "180px"; pop("num", n, a, 1.6); pop("unit", u, a, 1.3); $("cap").style.display = n && !(t < VO[2]) ? "none" : ""; if (n && t < VO[2]) { $("num").style.top = "360px"; $("unit").style.top = "545px"; } else { $("num").style.top = "230px"; $("unit").style.top = "415px"; }
  $("note").style.opacity = t > VO[2] && t < VO[9] - .1 ? .85 : 0; const cta = t - FIN - .9; $("cta").style.opacity = clamp(cta / .1); $("cta").style.transform = `scale(${lerp(1.3, 1, ease(cta / .25))})`;
  let f = 0; for (const [x, v] of [[MORPH, .5], [15.35, .45], [FIN, .25], [FIN + .63, .6]]) if (t >= x && t < x + .3) f = Math.max(f, v * (1 - (t - x) / .3)); $("flash").style.opacity = f; $("black").style.opacity = t > 19.7 && t < FIN ? (t < VO[10] - .2 ? clamp((t - 19.7) / .4) : 1 - clamp((t - VO[10] + .2) / .25)) : 0;
}
window.render = (t) => {
  const w = t < 15.35 ? 1 : t < VO[10] - .2 ? 2 : 3; F.visible = w === 1; W2.visible = w === 2; W3.visible = w === 3;
  if (w === 1) field(t);
  if (w === 2) { S.background.set("#05040f"); amb.intensity = .35; sun.intensity = 2.6; const k = clamp((t - VO[8]) / 1.8), e = clamp((t - VO[9]) / 1.7); planet.rotation.y = .4 + (t - 15.35) * 1.5; plM.color.copy(C("#fff")).lerp(C("#b5652e"), k).lerp(C("#1a0f0c"), e); plM.emissiveIntensity = .35 * k * (1 - e); atm.material.opacity = .22 * (1 - k); atm.material.color.copy(C("#6fc3ff")).lerp(C("#ff7a3c"), k); sun.intensity *= 1 - e;
    for (let i = 0; i < NS; i++) { const l = clamp((sd[i] - e * 1.15 + .12) / .12) * (.45 + .55 * h01(i + 3)) * (e > 0 && Math.abs(sd[i] - e * 1.15 + .06) < .05 ? 2 : 1); sc.set([l, l * .93, l * .82], i * 3); } sg.attributes.color.needsUpdate = true; }
  if (w === 3) { const fin = t >= FIN; S.background.set("#120a06"); sheet.visible = !fin; sky.visible = big.g.visible = dots.visible = fin; amb.intensity = .9; sun.intensity = 2.2; sheet.rotation.set(-.12, .1 * Math.sin(t), .03);
    if (fin) { const a = t - FIN - .63, l = playPiano(big, nF, t, "#FFD23F"); skyM.uniforms.t.value = t; skyM.uniforms.e.value = a > 0 ? Math.exp(-a * 1.6) : l * .35; for (let i = 0; i < 260; i++) { const b = Math.max(0, a), th = h01(i) * 6.283, v = 2 + 5 * h01(i + 9), dr = (1 - Math.exp(-1.6 * b)) / 1.6; O.position.set(Math.cos(th) * v * dr, .5 + (4 + 7 * h01(i + 4)) * dr - 2.2 * b * b, -1 + Math.sin(th) * v * .5 * dr); O.rotation.set(t * 5 + i, t * 4 + i * 2, i); O.scale.setScalar(a > 0 ? 1 : 1e-4); O.updateMatrix(); dots.setMatrixAt(i, O.matrix); } dots.instanceMatrix.needsUpdate = true; } }
  camera(t); R.render(S, cam); ui(t);
};
window.__ready = (async () => { window.render(0); return true; })();
