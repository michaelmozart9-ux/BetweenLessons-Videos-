// The talking piano: a character whose mouth is the keyboard. window.render(t) is a pure function of t.
import * as THREE from "three";
import { RoundedBoxGeometry } from "three/addons/geometries/RoundedBoxGeometry.js";
const T = await (await fetch("timing.json")).json(), M = T.marks;
await Promise.all(["900 80px Inter", "800 40px Inter", "700 30px Inter"].map((f) => document.fonts.load(f)));
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, k) => a + (b - a) * k, ease = (k) => 1 - Math.pow(1 - clamp(k), 3), sm = (k) => { k = clamp(k); return k * k * (3 - 2 * k); };
const back = (k) => { k = clamp(k); const c = 1.9; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); };
const hsh = (n) => { const s = Math.sin(n * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s); };
const secAt = (t) => { let r = T.secs[0]; for (const s of T.secs) if (t >= s.start) r = s; return r; };
const W = 1920, H = 1080, C = document.getElementById("c"), g = C.getContext("2d");
const glc = document.createElement("canvas"); glc.width = W; glc.height = H;
const R = new THREE.WebGLRenderer({ canvas: glc, antialias: true, preserveDrawingBuffer: true }); R.setPixelRatio(1); R.setSize(W, H, false); R.outputColorSpace = THREE.SRGBColorSpace;
const sc = new THREE.Scene(), cam = new THREE.PerspectiveCamera(36, W / H, 0.1, 100);
sc.add(new THREE.HemisphereLight("#FFFFFF", "#6A4FB0", 1.7)); const kl = new THREE.DirectionalLight("#FFF1D6", 2.2); kl.position.set(-5, 9, 10); sc.add(kl); const rl = new THREE.DirectionalLight("#9FC8FF", 0.9); rl.position.set(8, 3, 6); sc.add(rl);
// stage colours per section
const SKY = { hook: ["#3B1FA8", "#FF7A5C"], game: ["#0E6BA8", "#52D6C9"], k1: ["#2A2F78", "#6C7BE8"], k5: ["#46208C", "#B05CF0"], k10: ["#7A1F7E", "#FF6FB0"], k18: ["#9A2150", "#FF9A5A"], how: ["#0B5C78", "#4FD2B4"], slice: ["#0B4C78", "#48B4E8"], k23: ["#8A1F3E", "#FFB04A"], k88: ["#5A1090", "#FF4F78"], reveal: ["#8E1030", "#FF6A3D"], twist: ["#1D2C86", "#7AA0FF"], brain: ["#3A1C86", "#E07AE8"], abl: ["#5B3A1C", "#E8B060"], pitch: ["#0C6A5C", "#8BE07A"], auld: ["#101A56", "#C4569A"], hny: ["#1A0E4E", "#FFB43C"] };
const lin = (h) => new THREE.Color(h);
const skyM = new THREE.ShaderMaterial({ depthWrite: false, uniforms: { a: { value: lin("#000") }, b: { value: lin("#000") }, e: { value: 0 }, t: { value: 0 } }, vertexShader: "varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,.999,1.);}",
  fragmentShader: "varying vec2 u;uniform vec3 a,b;uniform float e,t;void main(){vec2 p=(u-vec2(.5,.52))*vec2(1.78,1.);float d=length(p);vec3 c=mix(b,a,smoothstep(.05,.95,d));float an=atan(p.x,p.y);float r=smoothstep(-.12,.12,sin(an*14.+t*.22));c=mix(c,c*1.17+b*.05,r*smoothstep(.1,.6,d));c+=b*e*.5*smoothstep(.8,.0,d);gl_FragColor=vec4(c,1.);\n#include <colorspace_fragment>\n}" });
const sky = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), skyM); sky.frustumCulled = false; sky.renderOrder = -10; sc.add(sky);
// keyboard: all 88 keys, A0..C8
const DEG = [0, 0.5, 1, 1.5, 2, 3, 3.5, 4, 4.5, 5, 5.5, 6], BLK = [1, 3, 6, 8, 10], KW = 0.23, NW = 52, X0 = -((NW - 1) * KW) / 2;
const blk = (m) => BLK.includes(m % 12), wi = (m) => (Math.floor(m / 12) - 1) * 7 + DEG[m % 12] - 5, kx = (m) => X0 + wi(m) * KW;
const hue = (m) => (0.52 + 0.62 * (m - 21) / 87) % 1, kcol = (m, l = 0.6) => new THREE.Color().setHSL(hue(m), 0.95, l);
const keys = {}; const wg = new RoundedBoxGeometry(KW - 0.016, 0.2, 1.35, 2, 0.03), bg = new RoundedBoxGeometry(0.135, 0.2, 0.84, 2, 0.03);
for (let m = 21; m <= 108; m++) { const b = blk(m), mt = new THREE.MeshLambertMaterial({ color: b ? "#1B1430" : "#FFFDF6", emissive: "#000" }), k = new THREE.Mesh(b ? bg : wg, mt); const y0 = b ? 0.14 : 0, z = b ? -0.25 : 0; k.position.set(kx(m), y0, z); sc.add(k); keys[m] = { k, y0, base: mt.color.clone(), c: kcol(m) }; }
// body + face
const face = new THREE.Group(); sc.add(face); const BW = NW * KW + 0.9, bodyC = "#E8413C";
const bm = new THREE.MeshLambertMaterial({ color: bodyC }), bd = new THREE.MeshLambertMaterial({ color: "#A8222E" });
const rb = (w, h, d, r, m, x, y, z, p = sc) => { const q = new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 4, r), m); q.position.set(x, y, z); p.add(q); return q; };
rb(BW, 5.4, 1.4, 0.5, bm, 0, 2.4, -1.75); rb(BW + 0.5, 0.42, 1.9, 0.18, bd, 0, 5.15, -1.7); const mouth = rb(BW - 0.62, 1, 0.12, 0.05, new THREE.MeshBasicMaterial({ color: "#2B0A34" }), 0, 0.9, -1.03); rb(BW, 0.5, 2.2, 0.2, bd, 0, -0.4, -0.1); rb(0.46, 0.7, 2.1, 0.18, bm, -BW / 2 + 0.2, 0, -0.1); rb(0.46, 0.7, 2.1, 0.18, bm, BW / 2 - 0.2, 0, -0.1); rb(BW - 0.7, 0.16, 0.3, 0.07, bd, 0, 0.3, -0.95);
const eyeW = new THREE.MeshLambertMaterial({ color: "#FFFFFF", emissive: "#444" }), blackM = new THREE.MeshBasicMaterial({ color: "#150C26" }), whiteM = new THREE.MeshBasicMaterial({ color: "#FFFFFF" });
const EY = 3.12, eyes = [-1, 1].map((s) => { const G = new THREE.Group(); G.position.set(s * 1.55, EY, -1.02); face.add(G);
  const w = new THREE.Mesh(new THREE.SphereGeometry(1.0, 40, 28), eyeW); w.scale.set(1, 1.12, 0.45); G.add(w);
  const p = new THREE.Group(); const p1 = new THREE.Mesh(new THREE.CircleGeometry(0.44, 40), blackM), p2 = new THREE.Mesh(new THREE.CircleGeometry(0.15, 24), whiteM), p3 = new THREE.Mesh(new THREE.CircleGeometry(0.07, 20), whiteM); p2.position.set(-0.14, 0.17, 0.01); p3.position.set(0.15, -0.14, 0.01); p.add(p1, p2, p3); p.position.z = 0.5; G.add(p);
  const lid = (up) => { const L = new THREE.Mesh(new THREE.SphereGeometry(1.07, 40, 20, 0, Math.PI * 2, 0, Math.PI / 2), bm); const Q = new THREE.Group(); Q.scale.set(1, 1.12, 0.56); Q.add(L); G.add(Q); return L; };
  const brow = rb(1.5, 0.3, 0.3, 0.14, new THREE.MeshLambertMaterial({ color: "#3A0A1E" }), 0, 1.5, 0.5, G); return { G, p, up: lid(true), dn: lid(false), brow, s }; });
// what the piano says: bars rise out of the keys (the shape of the voice)
const NB = 1700, inst = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 0.1), new THREE.MeshBasicMaterial({ transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }), NB); inst.frustumCulled = false; inst.setColorAt(0, new THREE.Color()); sc.add(inst);
const KC = {}; for (let m = 21; m <= 108; m++) KC[m] = kcol(m, 0.55);
// merge touching slices of one key into longer bars
const EV = []; { const last = {}; for (const [t, m, v] of T.ev) { const L = last[m]; if (L && t - (L.t + L.d) < 0.006 && Math.abs(L.v - v) < 0.22 && L.d < 0.16) { L.d += 0.03; } else { const o = { t, m, v, d: 0.03 }; EV.push(o); last[m] = o; } } EV.sort((a, b) => a.t - b.t); }
const NT = T.notes.map(([t, m, d, v]) => ({ t, m, v: 1, d: Math.min(d, 1.2), song: 1 })); const ALL = [...EV, ...NT].sort((a, b) => a.t - b.t);
const rods = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.05, 0.05, 1.5, 10), new THREE.MeshLambertMaterial({ color: "#D9DEE8" }), 88), tips = new THREE.InstancedMesh(new THREE.SphereGeometry(0.085, 14, 10), new THREE.MeshLambertMaterial({ color: "#FFCF5A" }), 88); rods.frustumCulled = tips.frustumCulled = false; sc.add(rods, tips); const bar = rb(BW - 0.4, 0.4, 0.5, 0.12, new THREE.MeshLambertMaterial({ color: "#59627A" }), 0, 2.1, 0.35);
const m4 = new THREE.Matrix4(), q0 = new THREE.Quaternion(), vp = new THREE.Vector3(), vs = new THREE.Vector3(), col = new THREE.Color();
// moods: brow tilt (+ = angry), brow lift, upper lid (0 open..1 shut), lower lid, gaze x,y
const S0 = (id) => T.secs.find((s) => s.id === id).start, PL = T.plays;
const MOOD = [[0, 0, .25, 0, 0, 0, -.1], [PL[1].t - .15, .42, -.12, .3, .1, 0, -.1], [PL[1].t + PL[1].d + .5, .2, 0, .25, 0, -.4, .1], [M.game, -.2, .15, .12, .12, 0, 0], [M.ai, .1, .1, .3, .05, .5, .1], [S0("k1"), 0, .1, .1, 0, 0, -.2], [M.ai1, .3, 0, .4, .1, 0, -.2], [S0("k5"), 0, .15, .1, 0, 0, -.2], [S0("k10"), -.1, .2, 0, 0, 0, -.2], [M.ai10, .1, .1, .35, .1, .55, .15], [S0("k18"), 0, .2, 0, 0, 0, -.2], [M.ai18, .25, .05, .35, .15, .5, .1], [M.how, -.25, .25, 0, 0, -.35, .3], [M.ee, 0, .25, 0, .15, 0, -.2], [M.slice, -.1, .2, .05, 0, 0, .35], [M.back, .15, .1, .15, 0, 0, -.1], [M.ai23, -.1, .2, .1, .1, .5, .1], [S0("k88"), 0, .3, 0, 0, 0, -.1], [M.think, .1, .3, .05, .1, 0, -.05], [M.reveal, .55, -.2, .32, .16, 0, -.1], [M.twist, -.1, .15, .1, 0, 0, 0], [M.brain, -.3, .3, 0, 0, 0, .3], [M.abl, 0, .3, 0, 0, 0, .35], [M.pitch, .45, -.1, .28, .1, 0, -.1], [M.phone, -.1, .1, .12, .12, .6, 0], [M.auld, -.35, .2, .3, .2, 0, 0], [M.auld + 3, -.4, .2, .85, .1, 0, 0], [M.hny, -.35, .3, 0, .25, 0, 0]];
function mood(t) { let i = 0; while (i + 1 < MOOD.length && t >= MOOD[i + 1][0]) i++; const a = MOOD[Math.max(0, i - 1)], b = MOOD[i], k = ease((t - b[0]) / 0.25); return b.map((v, j) => (j ? lerp(a[j], v, k) : v)); }
const CAMS = { hook: [[0, 2.6, 10.6, 1.9], [0, 2.8, 13.2, 1.9]], game: [[2.2, 3.0, 15.799999999999999, 2.75], [1.6, 3.0, 15.6, 2.8]], k1: [[-1.0, 3.1, 16.4, 2.75], [0.0, 2.9, 15.6, 2.8]], k5: [[1.4, 3.2, 16.4, 2.75], [0.0, 2.9, 15.6, 2.8]], k10: [[-1.6, 3.2, 16.4, 2.75], [0.0, 2.9, 15.6, 2.8]], k18: [[1.6, 3.2, 16.4, 2.75], [0.0, 2.9, 15.299999999999999, 2.8]], how: [[0, 3.6, 15.6, 1.6], [0, 3.1, 14.4, 1.6]], slice: [[-0.6, 4.6, 19.5, 4.15], [0.6, 4.6, 19, 4.1]], k23: [[-1.4, 3.1, 16.2, 2.75], [0.0, 2.8, 15.1, 2.8]], k88: [[0.0, 3.6, 17.599999999999998, 2.75], [0.0, 2.7, 14.799999999999999, 2.8]], reveal: [[0, 2.5, 11.4, 1.8], [0, 2.6, 12.2, 1.8]], twist: [[-2.0, 3.2, 16.4, 2.75], [0.0, 2.9, 15.4, 2.8]], brain: [[0, 2.9, 14.6, 2.7], [0, 2.9, 13.2, 2.8]], abl: [[-3.4, 4, 15.6, 2.5], [2.4, 3.4, 15, 2.5]], pitch: [[0, 2.6, 11.6, 1.8], [3.0, 2.9, 14.6, 1.7]], auld: [[-2.6, 3.8, 15.6, 1.9], [0, 3.1, 14.4, 1.9]], hny: [[0, 2.7, 12.6, 1.9], [0, 3.2, 15, 2.0]] };
const HIT = [0, M.game, ...["k1", "k5", "k10", "k18", "k23", "k88", "reveal", "twist"].map(S0), M.hnytxt, M.chord];
const TOP = 0.34, V = 2.2, LIFE = 0.72, MH = 1.5;
function mouthOpen(t) { let o = 0; for (const p of PL) { const e = p.t + p.d; if (t > p.t - 0.12 && t < e + 0.55) o = Math.max(o, t < p.t ? ease((t - p.t + 0.12) / 0.12) : t < e ? 1 : 1 - sm((t - e - 0.1) / 0.45)); } const a0 = T.notes[0][0]; if (t > a0 - 0.2 && t < T.marks.hny) o = Math.max(o, ease((t - a0 + 0.2) / 0.3)); if (t > M.chord) o = 1; return o; }
const playing = (t) => PL.find((p) => t >= p.t - 0.02 && t < p.t + p.d + 0.1);
function world(t) {
  const S = secAt(t), i = T.secs.indexOf(S), Pv = T.secs[Math.max(0, i - 1)], k = ease((t - S.start) / 0.4);
  skyM.uniforms.a.value.copy(lin(SKY[Pv.id][0])).lerp(lin(SKY[S.id][0]), k); skyM.uniforms.b.value.copy(lin(SKY[Pv.id][1])).lerp(lin(SKY[S.id][1]), k); skyM.uniforms.t.value = t;
  let h = 0; for (const x of HIT) if (t >= x) h = Math.max(h, Math.exp(-(t - x) * 5)); skyM.uniforms.e.value = h * 0.7;
  const [A, B] = CAMS[S.id], ck = sm((t - S.start) / Math.max(1, S.end - S.start)), L = (j) => lerp(A[j], B[j], ck); let sx = 0, sy = 0; for (const x of HIT) if (x > 0.1 && t >= x && t < x + 0.5) { const a = 0.09 * Math.exp(-(t - x) * 9); sx += a * Math.sin(t * 90); sy += a * Math.cos(t * 77); }
  cam.position.set(L(0) + sx, L(1) + sy, L(2)); cam.lookAt(L(0) * 0.25 + (S.id === "pitch" ? 2.6 * sm((t - M.phone) / 0.6) : 0), L(3), -0.6);
  // key levels
  const lv = {}; let n = 0, e = 0;
  for (const o of ALL) { const a = t - o.t; if (a < 0) break; const life = o.song ? 2.0 : LIFE; if (a > life + o.d) continue;
    if (a < o.d + 0.08) { const q = (a < o.d ? 1 : 1 - (a - o.d) / 0.08) * (0.35 + 0.65 * o.v); if (q > (lv[o.m] || 0)) lv[o.m] = q; if (!o.song) e = Math.max(e, o.v); }
    if (n < NB) { const v = o.song ? 0.75 : V, bot = Math.max(0, a - o.d) * v, top = a * v, f = Math.pow(clamp(1 - (top / (life * v))), 0.7); if (f <= 0) continue; const wd = o.song ? 0.27 : blk(o.m) ? 0.13 : 0.19; vp.set(kx(o.m), TOP + (bot + top) / 2, -0.78); vs.set(wd, Math.max(0.02, top - bot - 0.015), 1); inst.setMatrixAt(n, m4.compose(vp, q0, vs)); inst.setColorAt(n, col.copy(o.song ? KC[o.m] : KC[o.m]).multiplyScalar((o.song ? 0.95 : 0.2 + 0.85 * o.v) * f)); n++; } }
  inst.count = n; inst.instanceMatrix.needsUpdate = true; inst.instanceColor.needsUpdate = true;
  const lim = S.n && S.n < 88 ? (S.n === 1 ? [60] : T.ks[S.n]) : null, on = ease((t - S.start) / 0.3);
  for (let m = 21; m <= 108; m++) { const K = keys[m], q = lv[m] || 0, mt = K.k.material, ok = !lim || lim.includes(m); mt.color.copy(K.base); if (!ok) mt.color.lerp(col.set("#4A3A66"), 0.86 * on); else if (lim) mt.color.lerp(K.c, 0.55 * on); mt.color.lerp(K.c, 0.9 * q); mt.emissive.copy(K.c).multiplyScalar(0.55 * q); let press = 0.09 * q; if (S.id === "abl") press = Math.max(press, 0.08 * rod(m, t)); K.k.position.y = K.y0 - press + (lim && ok ? 0.05 * on : 0); }
  const mo = mouthOpen(t), mh = 0.1 + MH * mo * (0.86 + 0.14 * e); mouth.scale.y = mh; mouth.position.y = 0.36 + mh / 2;
  // face
  const [, bt, bl, ul, dl, gx, gy] = mood(t), bk = Math.floor(t / 3.1), bt0 = bk * 3.1 + 0.6 + 1.6 * hsh(bk), bd_ = t - bt0, blink = bd_ > 0 && bd_ < 0.16 ? Math.sin(Math.PI * bd_ / 0.16) : 0, talk = playing(t) && !S.n ? e : 0;
  face.position.y = 0.05 * Math.sin(t * 1.7) + 0.1 * talk;
  for (const E of eyes) { E.p.position.x = gx * 0.42 - E.s * 0.07; E.p.position.y = gy * 0.45; E.p.position.z = 0.5; const U = clamp(Math.max(ul, blink)); E.up.rotation.x = lerp(-1.5, 1.45, U); E.dn.rotation.x = Math.PI + lerp(1.5, -1.45, clamp(dl)); E.up.visible = U > 0.03; E.dn.visible = dl > 0.03; E.brow.rotation.z = -E.s * -bt; E.brow.position.y = 1.42 + bl + 0.12 * talk; E.brow.position.x = -E.s * 0.08; }
  const ro = S.id === "abl"; rods.visible = tips.visible = bar.visible = ro; if (ro) { const dr = (1 - back((t - S.start) / 0.7)) * 4; for (let m = 21; m <= 108; m++) { const p = rod(m, t), y = (blk(m) ? 1.18 : 1.02) + 0.22 * (1 - p) + dr, z = blk(m) ? 0.0 : 0.38; vs.set(1, 1, 1); rods.setMatrixAt(m - 21, m4.compose(vp.set(kx(m), y, z), q0, vs)); tips.setMatrixAt(m - 21, m4.compose(vp.set(kx(m), y - 0.77, z), q0, vs)); } bar.position.y = 2.1 + dr; rods.instanceMatrix.needsUpdate = tips.instanceMatrix.needsUpdate = true; }
  R.render(sc, cam);
}
const rod = (m, t) => { const w = Math.sin(t * 7 + m * 0.55) * 0.5 + Math.sin(t * 11.3 - m * 0.9) * 0.5; return clamp((w - 0.25) * 2.2); };
// ---------- 2D layer
const rr = (x, y, w, h, r) => { g.beginPath(); g.roundRect(x, y, w, h, r); };
function txt(s, x, y, size, { c = "#FFF", al = "center", sw = size * 0.2, wt = 900, k = 1, a = 1, st = "#1A0B2E" } = {}) { if (a <= 0) return; g.save(); g.globalAlpha *= clamp(a); g.translate(x, y); g.scale(k, k); g.font = `${wt} ${size}px Inter`; g.textAlign = al; g.textBaseline = "alphabetic"; g.lineJoin = "round"; if (sw) { g.lineWidth = sw; g.strokeStyle = st; g.strokeText(s, 0, 0); } g.fillStyle = c; g.fillText(s, 0, 0); g.restore(); }
function wid(s, size, wt = 900) { g.font = `${wt} ${size}px Inter`; return g.measureText(s).width; }
function captions(t) {
  const pc = T.pcap.find((p) => t >= p.s && t < p.e);
  if (pc) { const ws = pc.w.map((w, i) => (i ? "" : "“") + w[1] + (i === pc.w.length - 1 ? "”" : "")), z = 104, sp = 28, tw = ws.reduce((a, w) => a + wid(w, z) + sp, -sp); let x = W / 2 - tw / 2; ws.forEach((w, i) => { const a = t - pc.w[i][0], ww = wid(w, z); if (a >= -0.03) txt(w, x + ww / 2, 1010, z, { c: "#FFD93D", k: lerp(1.18, 1, ease((a + 0.03) / 0.14)), a: (a + 0.05) / 0.06 }); x += ww + sp; }); return; }
  const c = T.cap.find((q) => t >= q[0] && t < q[1]); if (c && !(t > M.phone && t < M.auld)) txt(c[2], W / 2, 1012, 72, { k: lerp(1.1, 1, ease((t - c[0]) / 0.12)) }); else if (c) { const s = c[2]; txt(s, 640, 1012, wid(s, 66) > 1080 ? 54 : 66, { k: lerp(1.1, 1, ease((t - c[0]) / 0.12)) }); }
}
const PLN = PL.filter((p) => p.txt.startsWith("Why"));
function counter(t) {
  const S = secAt(t); if (!S.n) return; const a = t - S.start, n = S.n, i = [1, 5, 10, 18, 23, 88].indexOf(n), pr = S.id === "twist" ? 88 : [0, 1, 5, 10, 18, 23][i]; const v = Math.round(lerp(pr, n, ease((a - 0.05) / 0.4))), k = lerp(1.7, 1, ease(a / 0.28));
  txt(String(v), 70, 186, 190, { al: "left", c: "#FFD93D", k }); const w = wid(String(v), 190); txt("/ 88 keys", 92 + w, 182, 66, { al: "left", a: (a - 0.15) / 0.15 });
  const p = playing(t); if (p && p.txt.startsWith("Why") && S.id !== "twist") txt("What is it saying?", W / 2, 1012, 84, { c: "#7DF9FF", k: 1 + 0.025 * Math.sin((t - p.t) * 12) });
  if (p && S.id === "twist") txt("Same sound as before", W / 2, 1012, 84, { c: "#7DF9FF" });
}
function robot(x, y, s, happy) { g.save(); g.translate(x, y); g.scale(s, s); g.fillStyle = "#C9D3E8"; rr(-46, -38, 92, 76, 20); g.fill(); g.fillStyle = "#26304A"; rr(-34, -24, 68, 44, 14); g.fill(); g.fillStyle = happy ? "#7DFF9B" : "#7DF9FF"; for (const q of [-15, 15]) { g.beginPath(); if (happy) { g.lineWidth = 6; g.strokeStyle = "#7DFF9B"; g.arc(q, 2, 8, Math.PI, 0); g.stroke(); } else { g.arc(q, -2, 7, 0, 7); g.fill(); } } g.fillStyle = "#C9D3E8"; g.fillRect(-4, -58, 8, 22); g.beginPath(); g.arc(0, -62, 9, 0, 7); g.fillStyle = "#FF5F7A"; g.fill(); g.restore(); }
function aiCard(t) {
  const L = [["ai1", "bagpipes?", 0], ["ai10", "“music”", 0], ["ai18", "“music”", 0], ["ai23", "GOT IT", 1]]; for (const [m, s, ok] of L) { const a = t - M[m], S = secAt(M[m]); if (a < 0 || t >= S.end) continue; const k = back(a / 0.35); g.save(); g.translate(1640, 112); g.scale(k * 0.88, k * 0.88); g.fillStyle = ok ? "#0F5A3A" : "#241448"; rr(-250, -92, 500, 184, 40); g.fill(); g.lineWidth = 8; g.strokeStyle = ok ? "#7DFF9B" : "#FFF"; g.stroke(); robot(-165, 14, 1.15, ok); txt("AI heard", 60, -22, 36, { sw: 0, c: "#C9C2E8", wt: 800 }); txt(s, 60, 42, ok ? 62 : 58, { sw: 0, c: ok ? "#7DFF9B" : "#FFF" }); g.restore(); }
  const a = t - M.ai, e = S0("k1"); if (a >= 0 && t < e) { const k = back(a / 0.4); g.save(); g.translate(W / 2, 110); g.scale(k * 0.85, k * 0.85); g.fillStyle = "#241448"; rr(-330, -100, 660, 200, 46); g.fill(); g.lineWidth = 8; g.strokeStyle = "#FFF"; g.stroke(); txt("YOU", -205, 28, 82, { sw: 0, c: "#FFD93D" }); txt("vs", 0, 20, 52, { sw: 0, c: "#C9C2E8" }); robot(195, 14, 1.35, 0); g.restore(); }
}
function think(t) { const a = t - M.think; if (a < 0 || t >= M.reveal) return; const k = clamp(a / (M.reveal - M.think)); g.fillStyle = "rgba(26,11,46,.55)"; rr(460, 1004, 1000, 56, 28); g.fill(); g.fillStyle = "#FFD93D"; if (k < 0.97) { rr(468, 1012, Math.max(40, 984 * (1 - k)), 40, 20); g.fill(); } txt("Say it out loud!", W / 2, 976, 84, { c: "#FFF", k: 1 + 0.04 * Math.abs(Math.sin(a * Math.PI * 2)) }); }
// real spectrogram of the sentence, cut into slices; slices drop onto the keys
const SP = T.spec, spc = document.createElement("canvas"); spc.width = SP.length; spc.height = SP[0].length; { const q = spc.getContext("2d"), im = q.createImageData(spc.width, spc.height); SP.forEach((r, x) => r.forEach((v, y) => { const j = ((spc.height - 1 - y) * spc.width + x) * 4, c = new THREE.Color().setHSL(0.72 - 0.6 * v, 0.95, 0.08 + 0.55 * v); im.data.set([Math.pow(c.r, 1 / 2.2) * 255, Math.pow(c.g, 1 / 2.2) * 255, Math.pow(c.b, 1 / 2.2) * 255, 255], j); })); q.putImageData(im, 0, 0); }
function slices(t) {
  const a = t - M.slice, S = secAt(t); if (S.id !== "slice") return; const k = back(a / 0.4), n = SP.length, X = 300, Y = 118, WW = 1320, HH = 400, cut = sm((a - 0.7) / 1.3), g2 = 0.42 * cut, cw = WW / n;
  g.save(); g.translate(W / 2, 290); g.scale(k, k); g.translate(-W / 2, -290); g.fillStyle = "rgba(16,8,40,.82)"; rr(X - 40, Y - 88, WW + 80, HH + 122, 44); g.fill(); g.lineWidth = 6; g.strokeStyle = "rgba(255,255,255,.9)"; g.stroke(); g.imageSmoothingEnabled = false;
  const act = t > M.ask ? Math.floor(((t - M.ask) * 11) % n) : -1; for (let i = 0; i < n; i++) { const up = i === act ? -14 : 0; g.globalAlpha = act < 0 || i === act ? 1 : 0.55; g.drawImage(spc, i, 0, 1, spc.height, X + i * cw + cw * g2 / 2, Y + up, cw * (1 - g2) + (cut < 0.02 ? 1 : 0), HH - up * 2); if (i === act) { g.globalAlpha = 1; g.lineWidth = 5; g.strokeStyle = "#FFF"; g.strokeRect(X + i * cw - 2, Y + up - 2, cw + 4, HH - up * 2 + 4); } } g.globalAlpha = 1; g.restore(); g.imageSmoothingEnabled = true;
  txt(cut < 0.5 ? "a real voice" : `cut into slices`, W / 2, 92, 50, { a: a / 0.3, sw: 0 });
  if (act >= 0) return SP[act]; return null;
}
function phone(t) {
  const a = t - M.phone; if (a < 0 || t >= M.auld) return; const k = back(a / 0.5), y0 = 60 + (1 - k) * 1100, x0 = 1290; g.save(); g.translate(x0, y0); g.fillStyle = "#0E0B1C"; rr(0, 0, 480, 930, 64); g.fill(); g.lineWidth = 8; g.strokeStyle = "#FFF"; g.stroke(); g.fillStyle = "#17122B"; rr(20, 20, 440, 890, 48); g.fill();
  const T1 = (s, x, y, z, c, wt = 800, al = "left") => txt(s, x, y, z, { al, c, sw: 0, wt }); T1("Between Lessons", 50, 86, 28, "#FFD93D"); T1("Example plan", 430, 86, 20, "#A79CC8", 700, "right"); T1("Week 1 · Day 1", 50, 146, 26, "#A79CC8"); T1("Clair de Lune", 50, 200, 46, "#FFF", 900); T1("Debussy · Grade 6 · 30 min", 50, 240, 24, "#A79CC8", 700);
  [["Warm-up", "#FFD93D"], ["Main work", "#5CE0C0"], ["Run-through", "#FF8E5C"]].forEach(([s, c], i) => { const q = ease((a - 0.4 - i * 0.22) / 0.25); g.save(); g.globalAlpha = 0.2 + 0.8 * q; g.translate((1 - q) * 50, 0); g.fillStyle = "#272043"; rr(44, 276 + i * 92, 392, 78, 20); g.fill(); g.fillStyle = c; rr(62, 292 + i * 92, 12, 46, 6); g.fill(); T1(s, 94, 326 + i * 92, 31, "#FFF"); g.restore(); });
  const q = ease((a - 1.2) / 0.3); g.save(); g.globalAlpha = 0.2 + 0.8 * q; g.fillStyle = "#3A2F14"; rr(44, 566, 392, 124, 24); g.fill(); g.lineWidth = 4; g.strokeStyle = "#FFD93D"; g.stroke(); T1("Tempo: 40%", 240, 625, 46, "#FFD93D", 900, "center"); T1("36 BPM · left hand only", 240, 666, 25, "#E8DDB8", 700, "center"); g.restore();
  g.save(); g.globalAlpha = 0.2 + 0.8 * ease((a - 1.7) / 0.3); g.fillStyle = "#143A34"; rr(44, 712, 392, 112, 24); g.fill(); T1("THIS WEEK", 68, 752, 20, "#5CE0C0"); T1("Opening theme, steady", 68, 792, 28, "#FFF"); g.restore(); g.restore();
  const free = T.cap.find((c) => c[2].startsWith("Day one is free")); if (free && t >= free[0]) { const b = back((t - free[0]) / 0.35); g.save(); g.translate(640, 190); g.scale(b, b); g.fillStyle = "#FFD93D"; rr(-430, -90, 860, 180, 50); g.fill(); txt("Day 1 FREE · no card", 0, -4, 66, { sw: 0, c: "#1A0B2E" }); txt("Link in the description", 0, 58, 40, { sw: 0, c: "#4A3A10", wt: 800 }); g.restore(); }
}
function extras(t) {
  const S = secAt(t); if (S.id === "how" && t >= M.ee - 0.3) { const o = t >= M.oo - 0.2; txt(o ? "ooo" : "eee", W / 2, 190, 170, { c: o ? "#FF9AD5" : "#7DF9FF", k: back((t - (o ? M.oo - 0.2 : M.ee - 0.3)) / 0.3) }); }
  if (S.id === "abl" && t > M.abl + 1.4 && t < S.end - 3.6) txt("Peter Ablinger, 2009", W / 2, 130, 84, { k: back((t - M.abl - 1.4) / 0.3), c: "#FFD93D" });
  if (S.id === "brain" && t < M.brain + 2.6) txt("Same sound. New brain.", W / 2, 120, 92, { c: "#FFD93D", k: back((t - M.brain) / 0.3) });
  if (S.id === "auld") { txt("Auld Lang Syne", W / 2, 110, 64, { a: (t - M.auld - 3) / 0.5 }); }
  if (S.id === "hny" && t < M.hnytxt) txt("No captions. You know this one.", W / 2, 1012, 76, { c: "#7DF9FF" });
  if (t >= M.chord) { const a = t - M.chord, k = back(a / 0.4); g.fillStyle = `rgba(20,8,50,${0.35 * clamp(a / 0.4)})`; g.fillRect(0, 0, W, H); txt("Happy New Year!", W / 2, 470, 190, { c: "#FFD93D", k }); txt("How many keys did YOU need? Comment it", W / 2, 610, 66, { a: (a - 0.5) / 0.3 }); }
  if (t >= M.hnytxt) for (let b = 0; b < 7; b++) { const t0 = M.hnytxt + b * 0.55 + 0.1 * hsh(b), a = t - t0; if (a < 0 || a > 1.6) continue; const x = 200 + 1520 * hsh(b + 3), y = 130 + 330 * hsh(b + 9); for (let i = 0; i < 34; i++) { const an = i / 34 * 6.283, s = 190 + 130 * hsh(i + b * 40), r = s * (1 - Math.exp(-a * 2.4)); g.fillStyle = `hsla(${(b * 67 + i * 4) % 360},100%,70%,${clamp(1.25 - a / 1.3)})`; g.beginPath(); g.arc(x + r * Math.cos(an), y + r * Math.sin(an) + 90 * a * a, 7 * (1 - a / 2), 0, 7); g.fill(); } }
}
window.render = (t) => { t = Math.min(t, T.duration - 1e-3); world(t); g.globalAlpha = 1; g.drawImage(glc, 0, 0); const v = g.createLinearGradient(0, 820, 0, 1080); v.addColorStop(0, "rgba(16,6,36,0)"); v.addColorStop(1, "rgba(16,6,36,.62)"); g.fillStyle = v; g.fillRect(0, 820, W, 260); slices(t); counter(t); aiCard(t); extras(t); phone(t); captions(t); think(t); };
window.render(0); window.__ready = true;
