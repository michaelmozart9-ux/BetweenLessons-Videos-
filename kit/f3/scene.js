// Falling-notes keyboard engine. window.render(t) must be a pure function of t (no clocks, no Math.random).
import * as THREE from "three";
import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";
import { RoundedBoxGeometry } from "three/addons/geometries/RoundedBoxGeometry.js";
import { planPhone } from "../plan.js";
await Promise.all(["900 80px Inter", "800 40px Inter", "700 30px Inter", "700 30px Cormorant"].map((f) => document.fonts.load(f)));
const T = window.__TIMING__, UI = T.ui, NOTES = T.notes, SECS = T.secs, SEC = Object.fromEntries(T.secs.map((s) => [s.id, s]));
const $ = (id) => document.getElementById(id);
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, k) => a + (b - a) * k, ease = (k) => 1 - Math.pow(1 - clamp(k), 3);
const easeIO = (k) => { k = clamp(k); return k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
const v3 = (x, y, z) => new THREE.Vector3(x, y, z);
let seed = 5; const rnd = () => (seed = (seed * 9301 + 49297) % 233280) / 233280;
const CHORD = UI.chord, DUR = T.duration;
const secAt = (t) => { let r = SECS[0]; for (const s of SECS) if (t >= s.start) r = s; return r; };

// ---------- renderer / scene
const renderer = new THREE.WebGLRenderer({ canvas: $("gl"), antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(1080, 1920, false);
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.5; renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.localClippingEnabled = true;
const scene = new THREE.Scene(); scene.background = new THREE.Color("#120A2E"); scene.fog = new THREE.FogExp2("#1B1040", 0.012);
const camera = new THREE.PerspectiveCamera(51, 1080 / 1920, 0.05, 120);
scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture; scene.environmentIntensity = 0.5;
scene.add(new THREE.AmbientLight("#FFE9C9", 0.9));
const keyL = new THREE.DirectionalLight("#FFE2B0", 2.4); keyL.position.set(-3, 9, 8); scene.add(keyL);
const rimL = new THREE.DirectionalLight("#E0A84B", 1.4); rimL.position.set(4, 4, -6); scene.add(rimL);
const glowL = new THREE.PointLight("#E0A84B", 0, 6, 1.5); glowL.position.set(0, 0.8, 0.6); scene.add(glowL);

// ---------- keyboard: 29 white keys, C2..C6 (MIDI 36..84)
const NW = 29, KW = 0.235, KL = 1.5, X0 = -((NW - 1) * KW) / 2, HIT = 0.16, NZ = -0.86, V = 5.2;
const DEG = { 0: 0, 2: 1, 4: 2, 5: 3, 7: 4, 9: 5, 11: 6 };
const isWhite = (m) => DEG[(m - 36) % 12] !== undefined;
const wIdx = (m) => Math.floor((m - 36) / 12) * 7 + DEG[(m - 36) % 12];
const laneX = (m) => (isWhite(m) ? X0 + wIdx(m) * KW : X0 + wIdx(m - 1) * KW + KW / 2);
const keys = {};
for (let m = 36; m <= 84; m++) {
  const w = isWhite(m), mat = new THREE.MeshStandardMaterial({ color: w ? "#F1E9D6" : "#15100C", roughness: w ? 0.28 : 0.22, metalness: w ? 0 : 0.15, emissive: "#FFFFFF", emissiveIntensity: 0 });
  const k = new THREE.Mesh(new THREE.BoxGeometry(w ? KW - 0.014 : 0.135, 0.12, w ? KL : 0.95), mat); k.position.set(laneX(m), w ? 0.06 : 0.17, w ? 0 : -0.275); k.userData.c = mat.color.clone(); scene.add(k); keys[m] = { k, y0: k.position.y };
}
const W = NW * KW + 0.6;
const body = new THREE.Mesh(new THREE.BoxGeometry(W, 0.5, 2.4), new THREE.MeshStandardMaterial({ color: "#1B1238", roughness: 0.4, metalness: 0.3 })); body.position.set(0, -0.25, -0.3); scene.add(body);
const hitM = new THREE.MeshStandardMaterial({ color: "#E0A84B", emissive: "#F2B84B", emissiveIntensity: 1, metalness: 0.5, roughness: 0.3 });
const hitLine = new THREE.Mesh(new THREE.BoxGeometry(W - 0.2, 0.035, 0.035), hitM); hitLine.position.set(0, HIT, NZ + 0.07); scene.add(hitLine);
{ // runway backdrop with octave guide lines
  const c = document.createElement("canvas"); c.width = 1024; c.height = 2048; const g = c.getContext("2d");
  const gr = g.createLinearGradient(0, 0, 0, 2048); gr.addColorStop(0, "rgba(30,24,18,0)"); gr.addColorStop(0.5, "rgba(10,6,30,.16)"); gr.addColorStop(1, "rgba(10,6,30,.34)"); g.fillStyle = gr; g.fillRect(0, 0, 1024, 2048);
  for (let m = 36; m <= 84; m += 12) { const x = ((laneX(m) - KW / 2 + W / 2) / W) * 1024; const lg = g.createLinearGradient(0, 0, 0, 2048); lg.addColorStop(0, "rgba(224,168,75,0)"); lg.addColorStop(1, "rgba(255,255,255,.20)"); g.fillStyle = lg; g.fillRect(x - 1.5, 0, 3, 2048); }
  const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace;
  const p = new THREE.Mesh(new THREE.PlaneGeometry(W, 14), new THREE.MeshBasicMaterial({ map: tx, transparent: true, depthWrite: false })); p.position.set(0, 7, NZ - 0.25); scene.add(p);
}
// ---------- notes (R gold, L violet, X red = wrong note)
const COL = Object.fromEntries(Object.entries(UI.colors).map(([k, c]) => [k, new THREE.Color(c)]));
const clip = new THREE.Plane(new THREE.Vector3(0, 1, 0), -HIT), geoCache = {};
const noteObjs = NOTES.map((n) => {
  const w = isWhite(n.m) ? 0.2 : 0.13, len = Math.max(0.12, n.d * V - 0.04), key = `${w}|${len.toFixed(3)}`;
  geoCache[key] = geoCache[key] || new RoundedBoxGeometry(w, len, 0.12, 2, Math.min(0.045, len / 2 - 0.005));
  const mesh = new THREE.Mesh(geoCache[key], new THREE.MeshStandardMaterial({ color: COL[n.h].clone().multiplyScalar(0.3), emissive: COL[n.h], emissiveIntensity: 0.72, roughness: 0.4, clippingPlanes: [clip], toneMapped: false, fog: false }));
  mesh.visible = false; scene.add(mesh); return { n, mesh, len, x: laneX(n.m), z: NZ + (isWhite(n.m) ? 0 : 0.04) };
});
const active = (n, t) => { const s = SEC[n.sec]; return s && t >= s.start && t < s.end; };
// ---------- stage: colour sky (blends per section), moving light beams, big moon-disc behind the keys
const skyM = new THREE.ShaderMaterial({ depthWrite: false, fog: false, uniforms: { a: { value: new THREE.Color() }, b: { value: new THREE.Color() }, e: { value: 0 }, t: { value: 0 } },
  vertexShader: "varying vec2 u; void main(){ u=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }",
  fragmentShader: "varying vec2 u; uniform vec3 a,b; uniform float e,t; float h(vec2 p){return fract(sin(dot(p,vec2(12.9,78.2)))*43758.5);} void main(){ float y=smoothstep(.30,.85,u.y); vec3 c=mix(b,a,y); float d=length((u-vec2(.5,.47))*vec2(1.0,1.25)); c+=b*(.55+.5*e)*smoothstep(.34,.0,d); float an=atan(u.x-.5,u.y-.40); float r=pow(.5+.5*sin(an*16.+t*.5),6.)*smoothstep(.75,.1,d); c+=b*r*(.18+.35*e); vec2 q=floor(u*vec2(520.,470.)); float s=step(.9985,h(q))*(.5+.5*sin(t*2.+h(q+3.)*6.3)); c+=s*.35*y; c*=mix(.45,1.,smoothstep(.16,.42,u.y)); gl_FragColor=vec4(c,1.); }" });
const sky = new THREE.Mesh(new THREE.PlaneGeometry(48, 60), skyM); sky.position.set(0, 3, -12); sky.renderOrder = -10; scene.add(sky);
const rgb = (h) => { const c = new THREE.Color(); c.setStyle(h, THREE.LinearSRGBColorSpace); return c; };
// ---------- particles
const dotTex = (() => { const c = document.createElement("canvas"); c.width = c.height = 64; const g = c.getContext("2d"); const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, "rgba(255,255,255,1)"); gr.addColorStop(0.3, "rgba(255,255,255,.55)"); gr.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
function pool(n, size) { const pos = new Float32Array(n * 3), col = new Float32Array(n * 3), geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(pos, 3)); geo.setAttribute("color", new THREE.BufferAttribute(col, 3)); const pts = new THREE.Points(geo, new THREE.PointsMaterial({ map: dotTex, size, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); pts.frustumCulled = false; scene.add(pts); return { pos, col, geo }; }
const SPK = 10, sparks = pool(NOTES.length * SPK, 0.09), glows = pool(NOTES.length, 1.25);
const sparkSeed = NOTES.map(() => Array.from({ length: SPK }, () => [(rnd() - 0.5) * 1.6, 1.4 + rnd() * 2.6, rnd() * 0.9, 0.35 + rnd() * 0.5]));
const NP = 260, dustP = new Float32Array(NP * 3), dustS = Array.from({ length: NP }, () => [(rnd() - 0.5) * 12, rnd() * 13, (rnd() - 0.5) * 10 - 1, 0.05 + rnd() * 0.12, rnd() * 6.28]);
const dustG = new THREE.BufferGeometry(); dustG.setAttribute("position", new THREE.BufferAttribute(dustP, 3));
scene.add(new THREE.Points(dustG, new THREE.PointsMaterial({ map: dotTex, size: 0.06, transparent: true, opacity: 0.55, depthWrite: false, blending: THREE.AdditiveBlending, color: "#FFE2A8" })));

// ---------- 3D gloves: one per colour, glide between that hand's notes, dip on each hit
const HANDS = UI.hands === false ? [] : Object.keys(COL).filter((h) => !(UI.noglove || []).includes(h)).map((h, hi) => {
  const g = new THREE.Group(), m = new THREE.MeshStandardMaterial({ color: COL[h].clone().multiplyScalar(0.75), emissive: COL[h], emissiveIntensity: 0.28, roughness: 0.55, toneMapped: false, fog: false });
  const add = (geo, x, y, z, rx = 0, ry = 0) => { const q = new THREE.Mesh(geo, m); q.position.set(x, y, z); q.rotation.set(rx, ry, 0); g.add(q); };
  add(new RoundedBoxGeometry(0.62, 0.24, 0.6, 4, 0.11), 0, 0.1, 0.42);
  [-0.23, -0.08, 0.08, 0.23].forEach((x, i) => { const L = [0.42, 0.52, 0.49, 0.36][i]; add(new THREE.CapsuleGeometry(0.06, L, 4, 10), x, 0.07, 0.0 - L * 0.22, Math.PI / 2 - 0.32, 0); });
  add(new THREE.CapsuleGeometry(0.07, 0.22, 4, 10), -0.38, 0.05, 0.3, Math.PI / 2, 0.0); add(new RoundedBoxGeometry(0.5, 0.2, 0.22, 3, 0.09), 0, 0.12, 0.8);
  g.visible = false; scene.add(g);
  const ev = {}; for (const n of NOTES) if (n.h === h) { const a = (ev[n.sec] ??= []); const p = a[a.length - 1]; if (p && Math.abs(p.t - n.t) < 0.03) { p.xs.push(laneX(n.m)); p.x = p.xs.reduce((q, w) => q + w, 0) / p.xs.length; } else a.push({ t: n.t, x: laneX(n.m), xs: [laneX(n.m)] }); }
  for (const k in ev) ev[k].sort((p, q) => p.t - q.t);
  return { g, ev, hi, m };
});
function hands(t) {
  const S = secAt(t), si = SECS.indexOf(S);
  for (const { g, ev, hi } of HANDS) {
    const L = ev[S.id]; if (!L) { g.visible = false; continue; }
    let i = -1; for (let j = 0; j < L.length; j++) if (L[j].t <= t + 1e-6) i = j; else break;
    const p = L[Math.max(0, i)], q = L[Math.min(L.length - 1, i + 1)], had = si > 0 && ev[SECS[si - 1].id], inn = (had && L[0].t - S.start < 0.5) || si === 0 ? 1 : ease((t - L[0].t + 0.3) / 0.3);
    g.visible = inn > 0.01; const k = i < 0 ? 0 : easeIO((t - (q.t - Math.min(0.2, (q.t - p.t) * 0.8))) / Math.min(0.2, Math.max(0.03, (q.t - p.t) * 0.8)));
    const dip = i >= 0 ? Math.exp(-(t - p.t) * 14) : 0, zr = HANDS.length > 4 ? (hi % 3) * 0.2 : 0;
    g.position.set(lerp(p.x, q.x, clamp(k)), 0.30 - 0.1 * dip + (1 - inn) * 3 + 0.05 * Math.sin(Math.PI * clamp(k)) + zr * 0.25, 0.32 + zr); g.rotation.x = 0.1 * dip; g.rotation.z = 0.05 * Math.sin(t * 3 + hi);
  }
}
// ---------- camera: each section says where to stand ([x,y,z,lookY] from -> to), punch on cuts and accents
function cam(t) {
  const S = secAt(t), k = easeIO((t - S.start) / (S.end - S.start)), A = S.cam[0], B = S.cam[1] || A, L = (i) => lerp(A[i], B[i], k);
  const p = v3(L(0), L(1), L(2)), l = v3(L(0) * (S.pan ?? 1), L(3), -0.6);
  for (const [c, a0] of UI.punch) if (t > c && t < c + 0.6) { const a = a0 * Math.exp(-(t - c) * 8); p.x += a * Math.sin(t * 95); p.y += a * Math.cos(t * 81); p.z -= a * 3; }
  camera.position.copy(p); camera.lookAt(l);
}
function stage(t, best) {
  const S = secAt(t), i = SECS.indexOf(S), P = i > 0 ? SECS[i - 1] : S, k = ease((t - S.start) / 0.5);
  skyM.uniforms.a.value.copy(rgb(P.sky[0])).lerp(rgb(S.sky[0]), k); skyM.uniforms.b.value.copy(rgb(P.sky[1])).lerp(rgb(S.sky[1]), k);
  let e = 0; for (const [c, a0] of UI.punch) if (t >= c) e = Math.max(e, Math.min(1, a0 * 8) * Math.exp(-(t - c) * 3.5));
  skyM.uniforms.e.value = 0.25 * best + e; skyM.uniforms.t.value = t; scene.fog.color.copy(rgb(S.sky[1])).multiplyScalar(0.5);
}
// ---------- overlay: one headline, one big number, one line. Nothing else.
const PL = UI.plan, plan = PL ? planPhone(PL) : null;
const cue = (list, t) => { let r = null; for (const c of list) if (t >= c.t) r = c; return r; };
function put(id, c, t, pop = 1.35) { const el = $(id); if (!c || !c.html) { el.style.opacity = 0; return; } if (el.dataset.h !== c.html) { el.dataset.h = c.html; el.innerHTML = c.html; } el.style.color = c.color || "";
  const a = t - c.t; el.style.opacity = c.t <= 0 ? 1 : clamp(a / 0.08).toFixed(3); el.style.transform = `scale(${lerp(c.t <= 0 ? 1.06 : pop, 1, ease(a / 0.24)).toFixed(3)})`; }
function ui(t) {
  put("head", cue(UI.head, t), t, 1.18); put("num", cue(UI.num, t), t, 1.8); put("line", cue(UI.line, t), t, 1.15);
  let fl = 0; for (const [c, a0] of UI.flash) if (t >= c && t < c + 0.25) fl = Math.max(fl, a0 * (1 - (t - c) / 0.25)); $("flash").style.opacity = fl.toFixed(3);
  const ek = ease((t - CHORD - 0.1) / 0.25); $("cta").style.opacity = ek.toFixed(3); $("cta").style.transform = `scale(${lerp(0.85, 1, ek).toFixed(3)})`; $("dim").style.opacity = (0.32 * ek).toFixed(3);
  if (plan) plan(t);
  // optional UI.flip = [[t0, dur], ...]: the whole 3D stage spins 360° (used for "flip the piano upside down")
  let fr = 0, fs = 1; for (const [c, d] of UI.flip || []) if (t >= c && t < c + d) { const k = easeIO((t - c) / d); fr = 360 * k; fs = 1 - 0.28 * Math.sin(Math.PI * k); }
  $("gl").style.transform = fr ? `rotate(${fr.toFixed(2)}deg) scale(${fs.toFixed(3)})` : "";
}
// ---------- per-frame
window.render = (t) => core(t);
function core(t) {
  cam(t);
  const keyLv = {}, keyCol = {}; let si = 0, gi = 0, best = 0, bestX = 0;
  for (let i = 0; i < noteObjs.length; i++) {
    const o = noteObjs[i], n = o.n, on = active(n, t), bottom = HIT + (n.t - t) * V;
    o.mesh.visible = on && bottom < 14 && bottom + o.len > HIT;
    if (o.mesh.visible) { o.mesh.position.set(o.x, bottom + o.len / 2, o.z); o.mesh.material.emissiveIntensity = t >= n.t && t < n.t + n.d ? 1.15 : 0.72; }
    const a = t - n.t;
    if (on && a >= 0) {
      const lv = a < n.d ? 1 : Math.exp(-(a - n.d) / 0.18);
      if (lv > (keyLv[n.m] || 0)) { keyLv[n.m] = lv; keyCol[n.m] = n.h; }
      if (lv > best) { best = lv; bestX = o.x; }
      const gl = lv * (a < 0.12 ? 1.5 - a * 4 : 1) * 0.85 * (0.6 + 0.4 * n.v);
      if (gl > 0.02) { glows.pos.set([o.x, HIT + 0.08, o.z + 0.12], gi * 3); const c = COL[n.h]; glows.col.set([c.r * gl, c.g * gl, c.b * gl], gi * 3); gi++; }
      if (a < 0.9) for (const [vx, vy, vz, life] of sparkSeed[i]) { if (a > life) continue; const f = (1 - a / life) * (0.5 + 0.5 * n.v), c = COL[n.h]; sparks.pos.set([o.x + vx * a, HIT + vy * a - 4.2 * a * a, o.z + 0.1 + vz * a], si * 3); sparks.col.set([c.r * f + 0.25 * f, c.g * f + 0.2 * f, c.b * f + 0.1 * f], si * 3); si++; }
    }
  }
  for (const [pl, cnt] of [[sparks, si], [glows, gi]]) { pl.geo.setDrawRange(0, cnt); pl.geo.attributes.position.needsUpdate = true; pl.geo.attributes.color.needsUpdate = true; }
  hands(t);
  if (t >= CHORD) { const a = t - CHORD; for (const m in keys) { const d = Math.abs(+m - 60) * 0.018, l = a > d ? Math.exp(-(a - d) * 1.3) * (0.75 + 0.25 * Math.sin(a * 9 - m * 0.5)) : 0; if (l > (keyLv[m] || 0)) { keyLv[m] = l; const ks = Object.keys(COL); keyCol[m] = ks[Math.floor((m - 36) / 49 * ks.length)]; } } }
  for (const m in keys) { const { k, y0 } = keys[m], lv = keyLv[m] || 0; k.material.emissive.copy(COL[keyCol[m] || Object.keys(COL)[0]]); k.material.emissiveIntensity = 0.55 * lv; k.material.color.copy(k.userData.c).lerp(COL[keyCol[m] || Object.keys(COL)[0]], 0.85 * lv); k.position.y = y0 - 0.04 * lv; }
  glowL.intensity = 10 * best; glowL.position.x = bestX; hitM.emissiveIntensity = 0.9 + 0.8 * best;
  for (let i = 0; i < NP; i++) { const [x0, y0, z0, sp, ph] = dustS[i]; dustP[i * 3] = x0 + 0.2 * Math.sin(t * 0.5 + ph); dustP[i * 3 + 1] = (y0 + sp * t) % 13; dustP[i * 3 + 2] = z0; }
  dustG.attributes.position.needsUpdate = true;
  stage(t, best);
  renderer.render(scene, camera); ui(t);
}
window.__ready = (async () => { window.render(0); return true; })();
