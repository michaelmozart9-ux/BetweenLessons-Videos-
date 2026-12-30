// Ball-in-a-ring-of-88-keys scene. window.render(t) is a pure function of t. Physics comes from timing.json (bal/sim.py).
import * as THREE from "three";
import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";
import { RoundedBoxGeometry } from "three/addons/geometries/RoundedBoxGeometry.js";
await Promise.all(["900 80px Inter", "800 40px Inter", "700 30px Inter"].map((f) => document.fonts.load(f)));
const T = window.__TIMING__, UI = T.ui, TR = T.traj, HITS = T.hits, DUR = T.duration, OM = UI.omega, ESC = UI.esc;
const $ = (id) => document.getElementById(id);
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, k) => a + (b - a) * k, ease = (k) => 1 - Math.pow(1 - clamp(k), 3);
let seed = 7; const rnd = () => (seed = (seed * 9301 + 49297) % 233280) / 233280;
const simT = (t) => { for (let i = UI.map.length - 1; i >= 0; i--) { const [a, b, s0, s1] = UI.map[i]; if (t >= a) return { s: s0 + (Math.min(t, b) - a) / (b - a) * (s1 - s0) + Math.max(0, t - b), seg: i }; } return { s: UI.map[0][2], seg: 0 }; };
const renderer = new THREE.WebGLRenderer({ canvas: $("gl"), antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(1080, 1920, false); renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.4; renderer.outputColorSpace = THREE.SRGBColorSpace;
const scene = new THREE.Scene(); const camera = new THREE.PerspectiveCamera(50, 1080 / 1920, 0.05, 100);
scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture; scene.environmentIntensity = 0.6;
scene.add(new THREE.AmbientLight("#FFE9C9", 0.8));
const kl = new THREE.DirectionalLight("#FFE2B0", 2.2); kl.position.set(-2, 4, 6); scene.add(kl);
const rl = new THREE.DirectionalLight("#9AD0FF", 1.2); rl.position.set(3, -2, 4); scene.add(rl);
const bl = new THREE.PointLight("#FFD23F", 6, 3, 1.5); scene.add(bl);
// sky
const skyM = new THREE.ShaderMaterial({ depthWrite: false, uniforms: { a: { value: new THREE.Color() }, b: { value: new THREE.Color() }, e: { value: 0 }, t: { value: 0 } },
  vertexShader: "varying vec2 u; void main(){ u=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }",
  fragmentShader: "varying vec2 u; uniform vec3 a,b; uniform float e,t; float h(vec2 p){return fract(sin(dot(p,vec2(12.9,78.2)))*43758.5);} void main(){ vec3 c=mix(b,a,smoothstep(.2,.9,u.y)); float d=length((u-vec2(.5,.5))*vec2(1.,1.4)); c+=b*(.5+.6*e)*smoothstep(.45,.0,d); float an=atan(u.x-.5,u.y-.5); c+=b*pow(.5+.5*sin(an*14.+t*.6),6.)*smoothstep(.8,.1,d)*(.2+.4*e); vec2 q=floor(u*vec2(500.,450.)); c+=step(.9985,h(q))*(.5+.5*sin(t*2.+h(q+3.)*6.3))*.4; gl_FragColor=vec4(c,1.); }" });
const sky = new THREE.Mesh(new THREE.PlaneGeometry(40, 50), skyM); sky.position.set(0, 0, -8); scene.add(sky);
// ring of 88 keys (A0..C8), inner face = the wall
const W = (2 * Math.PI) / 88, R = 1.0, BLK = [1, 3, 6, 8, 10];
const keys = [];
const gW = new RoundedBoxGeometry(0.33, 0.064, 0.16, 2, 0.015), gB = new RoundedBoxGeometry(0.22, 0.05, 0.2, 2, 0.012);
for (let i = 0; i < 88; i++) {
  const blk = BLK.includes((21 + i) % 12), mat = new THREE.MeshStandardMaterial({ color: blk ? "#17110D" : "#F3EBD8", roughness: blk ? 0.25 : 0.3, metalness: blk ? 0.2 : 0, emissive: "#FF4060", emissiveIntensity: 0 });
  const g = new THREE.Group(), m = new THREE.Mesh(blk ? gB : gW, mat); m.position.x = blk ? R + 0.11 : R + 0.165; m.position.z = blk ? 0.05 : 0; g.add(m); scene.add(g);
  const hit = HITS.find((h) => h.k === i); keys.push({ g, m, mat, blk, hit, spin: [rnd() - .5, rnd() - .5, rnd() - .5], kick: 0.6 + rnd() * 0.8 });
}
const rim = new THREE.Mesh(new THREE.TorusGeometry(R + 0.36, 0.025, 12, 160), new THREE.MeshStandardMaterial({ color: "#E0A84B", emissive: "#F2B84B", emissiveIntensity: 0.8, metalness: 0.6, roughness: 0.3 })); scene.add(rim);
// ball + trail
const ball = new THREE.Mesh(new THREE.SphereGeometry(UI.rb, 32, 24), new THREE.MeshStandardMaterial({ color: "#FFE680", emissive: "#FFC21F", emissiveIntensity: 1.4, toneMapped: false })); scene.add(ball);
const dotTex = (() => { const c = document.createElement("canvas"); c.width = c.height = 64; const g = c.getContext("2d"); const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, "rgba(255,255,255,1)"); gr.addColorStop(0.3, "rgba(255,255,255,.5)"); gr.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
function pool(n, size) { const pos = new Float32Array(n * 3), col = new Float32Array(n * 3), geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(pos, 3)); geo.setAttribute("color", new THREE.BufferAttribute(col, 3)); const p = new THREE.Points(geo, new THREE.PointsMaterial({ map: dotTex, size, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); p.frustumCulled = false; scene.add(p); return { pos, col, geo }; }
const trail = pool(40, 0.11), sparks = pool(HITS.length * 14 + 200, 0.05), halo = pool(1, 0.6);
const SP = HITS.map(() => Array.from({ length: 14 }, () => [rnd() * 2 - 1, rnd() * 2 - 1, rnd() * 0.6, 0.3 + rnd() * 0.5]));
const FW = Array.from({ length: 200 }, () => [rnd() * 6.283, 0.6 + rnd() * 1.8, 0.8 + rnd() * 0.9, rnd()]);
function pos(s) {
  const last = TR[TR.length - 1];
  if (s <= last[0]) { let lo = 0, hi = TR.length - 1; while (hi - lo > 1) { const md = (lo + hi) >> 1; if (TR[md][0] <= s) lo = md; else hi = md; } const a = TR[lo], b = TR[hi], k = clamp((s - a[0]) / Math.max(1e-6, b[0] - a[0])); return [lerp(a[1], b[1], k), lerp(a[2], b[2], k)]; }
  const p = TR[TR.length - 2], dt = last[0] - p[0], vx = (last[1] - p[1]) / dt, vy = (last[2] - p[2]) / dt, u = s - last[0]; return [last[1] + vx * u, last[2] + vy * u - 3 * u * u];
}
const cue = (list, t) => { let r = null; for (const c of list) if (t >= c.t) r = c; return r; };
function put(id, c, t, pop = 1.3) { const el = $(id); if (!c || !c.html) { el.style.opacity = 0; return; } if (el.dataset.h !== c.html) { el.dataset.h = c.html; el.innerHTML = c.html; } el.style.color = c.color || ""; const a = t - c.t; el.style.opacity = c.t <= 0 ? 1 : clamp(a / 0.08).toFixed(3); el.style.transform = `scale(${lerp(c.t <= 0 ? 1.06 : pop, 1, ease(a / 0.22)).toFixed(3)})`; }
const SKY = [["#0B1A4A", "#3FA9FF"], ["#2A0650", "#8A4BE0"], ["#3A0630", "#E8264E"], ["#2A1A04", "#C8820E"]];
const C = (h) => { const c = new THREE.Color(); c.setStyle(h, THREE.LinearSRGBColorSpace); return c; };
window.render = (t) => {
  const { s, seg } = simT(t), prog = clamp(s / ESC), escaped = s >= ESC - 0.1 && seg >= 2;
  const ang = OM * s;
  let lastHit = null; for (const h of HITS) if (h.s <= s) lastHit = h;
  for (let i = 0; i < 88; i++) {
    const K = keys[i], a0 = (i + 0.5) * W + ang; K.g.rotation.set(0, 0, a0); K.g.position.set(0, 0, 0); K.m.rotation.set(0, 0, 0); K.m.material.opacity = 1;
    const hs = K.hit ? K.hit.s : 1e9, u = s - hs;
    K.mat.emissiveIntensity = u >= 0 && u < 0.25 ? 1.2 * (1 - u / 0.25) : 0;
    if (u >= 0) { // broken: flies outward, falls, spins
      const ca = Math.cos(K.hit.a), sa = Math.sin(K.hit.a), uu = Math.min(u, 2.5);
      K.g.rotation.set(0, 0, K.hit.a); K.g.position.set(ca * K.kick * uu, sa * K.kick * uu - 2.2 * uu * uu, 0.4 * uu);
      K.m.rotation.set(K.spin[0] * 9 * uu, K.spin[1] * 9 * uu, K.spin[2] * 9 * uu); K.g.visible = uu < 2.4;
    } else K.g.visible = true;
  }
  const [x, y] = pos(s); ball.position.set(x, y, 0.02); bl.position.set(x, y, 0.4); bl.intensity = 4 + (lastHit && s - lastHit.s < 0.15 ? 10 : 0);
  for (let j = 0; j < 40; j++) { const q = pos(Math.max(0, s - j * 0.012)), f = (1 - j / 40) * 0.9; trail.pos.set([q[0], q[1], 0], j * 3); trail.col.set([f, f * 0.8, f * 0.25], j * 3); }
  let n = 0;
  for (const h of HITS) { const u = s - h.s; if (u < 0 || u > 0.8) continue; const ca = Math.cos(h.a) * R, sa = Math.sin(h.a) * R;
    for (const [vx, vy, vz, life] of SP[h.i]) { if (u > life) continue; const f = 1 - u / life; sparks.pos.set([ca + vx * u * 1.2, sa + vy * u * 1.2 - 2 * u * u, vz * u], n * 3); sparks.col.set([f, f * 0.6, f * 0.3], n * 3); n++; } }
  if (escaped) { const [EX, EY] = pos(ESC - 0.05); const u = t - (UI.map[2][1] - 0.4); if (u >= 0) for (const [a, sp, life, hue] of FW) { if (u > life * 2) continue; const f = Math.max(0, 1 - u / (life * 2)); sparks.pos.set([EX + Math.cos(a) * sp * u, EY + Math.sin(a) * sp * u - 0.6 * u * u, 0.3], n * 3); sparks.col.set(hue < .5 ? [f, f * .8, f * .2] : [f * .5, f * .8, f], n * 3); n++; } }
  for (const p of [trail, sparks]) { p.geo.attributes.position.needsUpdate = true; p.geo.attributes.color.needsUpdate = true; } sparks.geo.setDrawRange(0, n);
  halo.pos.set([x, y, 0]); halo.col.set([0.9, 0.7, 0.2]); halo.geo.attributes.position.needsUpdate = true; halo.geo.attributes.color.needsUpdate = true;
  // camera: slow orbit, shake on hits grows with progress, zoom in during slow motion, pull back on escape
  let cx = 0.2 * Math.sin(t * 0.3), cy = 0.0, cz = 6.5 - 0.4 * prog;
  if (seg === 2) { const k = ease((t - UI.map[2][0]) / 0.6); cz = lerp(cz, 4.6, k); cx = lerp(cx, x * 0.5, k); cy = lerp(cy, y * 0.5, k); }
  if (seg === 3) { const k = ease((t - UI.map[3][0]) / 0.8); const [ex, ey] = pos(ESC); cz = lerp(4.6, 6.6, k); cx = lerp(ex * 0.5, 0, k); cy = lerp(ey * 0.5, 0, k); }
  if (lastHit && seg === 1) { const u = s - lastHit.s, a = (0.01 + 0.04 * prog) * Math.exp(-u * 18); cx += a * Math.sin(t * 90); cy += a * Math.cos(t * 77); }
  for (const [c, a0] of UI.punch) if (t > c && t < c + 0.6) { const a = a0 * Math.exp(-(t - c) * 8); cx += a * Math.sin(t * 95); cz -= a * 2; }
  camera.position.set(cx, cy, cz); camera.lookAt(cx * 0.6, cy * 0.6 + 0.36, 0);
  const si = seg === 0 ? 2 : seg === 3 || escaped ? 3 : prog < 0.45 ? 0 : prog < 0.8 ? 1 : 2, pi = Math.max(0, si - 1);
  skyM.uniforms.a.value.copy(C(SKY[si][0])); skyM.uniforms.b.value.copy(C(SKY[si][1])); skyM.uniforms.t.value = t; skyM.uniforms.e.value = escaped ? 0.3 : 0.15 + 0.4 * prog;
  renderer.render(scene, camera);
  put("head", cue(UI.head, t), t, 1.15); const nc = cue(UI.num, t); put("num", nc ? { ...nc, html: `${nc.html}<span style="font-size:60px;letter-spacing:0"> keys left</span>` } : null, t, 1.25); put("line", cue(UI.line, t), t, 1.1);
  let fl = 0; for (const [c, a0] of UI.flash) if (t >= c && t < c + 0.25) fl = Math.max(fl, a0 * (1 - (t - c) / 0.25)); $("flash").style.opacity = fl.toFixed(3);
  const ek = ease((t - UI.chord) / 0.25); $("cta").style.opacity = ek.toFixed(3); $("cta").style.transform = `scale(${lerp(0.85, 1, ek).toFixed(3)})`; $("dim").style.opacity = (0.25 * ek).toFixed(3);
};
window.__ready = (async () => { window.render(0); return true; })();
