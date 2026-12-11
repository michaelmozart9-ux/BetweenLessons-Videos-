// Shared cartoon engine (Dec 2026): low-poly Max/Zoe/parents, props, captions synced to voiceover lines in timing.json.
import * as THREE from "three";
import { RoundedBoxGeometry } from "three/addons/geometries/RoundedBoxGeometry.js";
export { THREE };
await Promise.all(["900 80px Inter", "800 40px Inter", "700 30px Inter"].map((f) => document.fonts.load(f)));
export const T = window.__TIMING__, B = T.beats, DUR = T.duration;
export const $ = (id) => document.getElementById(id);
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, k) => a + (b - a) * k, ease = (k) => 1 - Math.pow(1 - clamp(k), 3);
export const easeIO = (k) => { k = clamp(k); return k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
export const back = (k) => { k = clamp(k); const c = 1.9; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); };
export const pop = (t, t0, d = 0.35) => (t < t0 ? 0 : back((t - t0) / d));
export const win = (t, a, b, f = 0.2) => clamp((t - a) / f) * (1 - clamp((t - b) / f));
export const v3 = (x, y, z) => new THREE.Vector3(x, y, z);
export const renderer = new THREE.WebGLRenderer({ canvas: $("gl"), antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(720, 1280, false);
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.15; renderer.outputColorSpace = THREE.SRGBColorSpace;
export const scene = new THREE.Scene(); scene.background = new THREE.Color("#F2E6D4");
export const camera = new THREE.PerspectiveCamera(46, 1080 / 1920, 0.05, 200);
scene.add(new THREE.HemisphereLight("#FFF6E8", "#B89A7A", 1.6));
const sun = new THREE.DirectionalLight("#FFFFFF", 2.2); sun.position.set(-6, 12, 9); scene.add(sun);
const fill = new THREE.DirectionalLight("#CFE3FF", 0.7); fill.position.set(8, 5, -4); scene.add(fill);
const MC = new Map();
export const M = (c, o = {}) => { const k = c + JSON.stringify(o); if (!MC.has(k)) MC.set(k, new THREE.MeshStandardMaterial({ color: c, roughness: 0.75, metalness: 0, flatShading: true, ...o })); return MC.get(k); };
export const box = (w, h, d, c, r = 0.06) => new THREE.Mesh(r ? new RoundedBoxGeometry(w, h, d, 2, r) : new THREE.BoxGeometry(w, h, d), typeof c === "string" ? M(c) : c);
export const add = (o, x, y, z, parent = scene) => { o.position.set(x, y, z); parent.add(o); return o; };
export function textTex(txt, { w = 256, h = 128, font = "800 64px Inter", fg = "#3B2F25", bg = null } = {}) {
  const c = document.createElement("canvas"); c.width = w; c.height = h; const g = c.getContext("2d");
  if (bg) { g.fillStyle = bg; g.beginPath(); g.roundRect(0, 0, w, h, Math.min(w, h) * 0.2); g.fill(); }
  g.fillStyle = fg; g.font = font; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, w / 2, h / 2 + 4);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}
export const label = (txt, w, h, opts) => new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: textTex(txt, opts), transparent: true, depthWrite: false, toneMapped: false }));
export const emoji = (e, s = 0.8) => label(e, s, s, { w: 128, h: 128, font: "100px sans-serif" });
export const shadow = (r) => { const m = new THREE.Mesh(new THREE.CircleGeometry(r, 24), new THREE.MeshBasicMaterial({ color: "#000", transparent: true, opacity: 0.16, depthWrite: false })); m.rotation.x = -Math.PI / 2; return m; };
export const sc = (o, s) => { o.visible = s > 0.001; o.scale.setScalar(Math.max(0.001, s)); };
// canvas plane that can be redrawn every frame (phone screens, calendars, price tags)
export function canvasPlane(w, h, cw, ch) {
  const c = document.createElement("canvas"); c.width = cw; c.height = ch; const g = c.getContext("2d");
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex, toneMapped: false, transparent: true }));
  let last = null;
  return { mesh, g, draw(key, fn) { if (key === last) return; last = key; g.clearRect(0, 0, cw, ch); fn(g, cw, ch); tex.needsUpdate = true; } };
}
export function imagePlane(url, w, h) {
  const t = new THREE.TextureLoader().load(url); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  return new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, toneMapped: false, transparent: true, side: THREE.DoubleSide }));
}
// ---------- characters
export function person(shirt = "#3E8E6E", skin = "#E0A47A", hair = "#2B211B", { s = 1, long = false, beard = false, pants = "#3B4A6B" } = {}) {
  const g = new THREE.Group();
  add(box(0.62, 0.7, 0.36, pants), 0, 0.35, 0, g);
  const body = add(box(0.8, 0.85, 0.5, shirt), 0, 1.12, 0, g);
  const head = add(box(0.82, 0.78, 0.74, skin, 0.1), 0, 1.98, 0, g);
  add(box(0.88, 0.26, 0.8, hair, 0.08), 0, 0.32, -0.02, head);
  if (long) add(box(0.9, 0.75, 0.25, hair, 0.08), 0, -0.1, -0.33, head);
  if (beard) add(box(0.6, 0.22, 0.1, hair, 0.05), 0, -0.3, 0.36, head);
  const eyes = [-0.17, 0.17].map((x) => add(box(0.09, 0.13, 0.04, "#1C1410", 0.02), x, 0.02, 0.38, head));
  const mouth = add(box(0.22, 0.05, 0.04, "#7A3B2A", 0.01), 0, -0.18, 0.38, head);
  const sh = (x) => { const p = new THREE.Group(); p.position.set(x, 1.45, 0); g.add(p); add(box(0.22, 0.72, 0.26, shirt), 0, -0.34, 0, p); return p; };
  const aL = sh(-0.52), aR = sh(0.52);
  add(shadow(0.6), 0, 0.01, 0, g); g.scale.setScalar(s);
  g.userData = { head, body, aL, aR, mouth, eyes }; return g;
}
export function pose(p, { aL = 0, aR = 0, aLz = 0, aRz = 0, head = 0, headY = 0, jump = 0, base = null } = {}) {
  const u = p.userData; u.aL.rotation.set(aL, 0, aLz); u.aR.rotation.set(aR, 0, aRz); u.head.rotation.set(head, headY, 0);
  if (base !== null) p.position.y = base + jump;
}
export function playArms(p, on, t, speed = 10, amp = 0.3) {
  const u = p.userData; u.aL.rotation.set(on ? -1.25 + amp * Math.sin(t * speed) : -1.1, 0, 0); u.aR.rotation.set(on ? -1.25 + amp * Math.sin(t * speed + 1.7) : -1.1, 0, 0); u.head.rotation.set(0.15, 0, 0);
}
export function piano(x, z, parent = scene) {
  const g = new THREE.Group(); add(box(2.6, 1.6, 0.7, "#3A2418", 0.05), 0, 0.8, 0, g); add(box(2.7, 0.08, 0.8, "#2A1A12", 0.02), 0, 1.62, 0, g);
  add(box(2.6, 0.14, 0.55, "#2A1A12", 0.02), 0, 0.86, 0.6, g); const keys = [];
  for (let i = 0; i < 15; i++) keys.push({ m: add(box(0.155, 0.06, 0.42, "#F7F3EA", 0.015), -1.12 + i * 0.16, 0.95, 0.66, g), black: false });
  for (let i = 0; i < 14; i++) if (![2, 6, 9, 13].includes(i)) keys.push({ m: add(box(0.09, 0.07, 0.26, "#151110", 0.01), -1.04 + i * 0.16, 1.0, 0.56, g), black: true });
  for (const xx of [-1.2, 1.2]) add(box(0.12, 0.86, 0.12, "#2A1A12", 0), xx, 0.43, 0.75, g);
  add(box(1.4, 0.5, 0.5, "#5A3A28", 0.05), 0, 0.25, 1.55, g); add(shadow(1.8), 0, 0.01, 0.4, g); add(g, x, 0, z, parent);
  const stand = add(box(1.0, 0.7, 0.04, "#F7F3EA", 0.01), 0, 1.95, 0.25, g); stand.rotation.x = -0.25;
  return { g, keys, stand };
}
export function keyFlash(pi, events, t, col = "#3CB8A3") {
  pi.keys.forEach((kk) => { kk.m.material = kk.black ? M("#151110") : M("#F7F3EA"); kk.m.position.y = kk.black ? 1.0 : 0.95; });
  for (const e of events) if (t >= e.t && t < e.t + 0.16) { const kk = pi.keys[((e.m * 7) % pi.keys.length + pi.keys.length) % pi.keys.length]; kk.m.material = M(e.x ? "#FF2A2A" : col); kk.m.position.y -= 0.03; }
}
export const playing = (events, t, a = 0.35) => events.some((e) => t >= e.t && t < e.t + a);
export function room(x, wall = "#CFE0F5", w = 16) { add(box(w, 10, 0.3, wall, 0), x, 5, -4); add(box(w, 0.3, 0.1, "#FFFFFF", 0), x, 0.15, -3.8); }
add(new THREE.Mesh(new THREE.PlaneGeometry(400, 80), M("#E3C9A6")), 60, 0, 0).rotation.x = -Math.PI / 2;
// gift box with lid
export function gift(col = "#C8323C", rib = "#F2C66B") {
  const g = new THREE.Group(); add(box(1.4, 1.0, 1.4, col, 0.04), 0, 0.5, 0, g);
  add(box(0.22, 1.02, 1.42, rib, 0.02), 0, 0.5, 0, g); add(box(1.42, 1.02, 0.22, rib, 0.02), 0, 0.5, 0, g);
  const lid = new THREE.Group(); add(box(1.55, 0.28, 1.55, col, 0.04), 0, 0, 0, lid); add(box(0.24, 0.3, 1.57, rib, 0.02), 0, 0, 0, lid); add(box(1.57, 0.3, 0.24, rib, 0.02), 0, 0, 0, lid);
  for (const r of [0.6, -0.6]) { const b = add(box(0.5, 0.3, 0.14, rib, 0.06), r * 0.45, 0.25, 0, lid); b.rotation.z = r; }
  add(lid, 0, 1.08, 0, g); add(shadow(1.0), 0, 0.01, 0, g); g.userData.lid = lid; return g;
}
// phone prop with live screen
export function phone(w = 1.0) {
  const g = new THREE.Group(); add(box(w, w * 2, 0.12, "#1E1B19", w * 0.1), 0, 0, 0, g);
  const scr = canvasPlane(w * 0.9, w * 1.84, 540, 1104); add(scr.mesh, 0, 0, 0.065, g); g.userData.scr = scr; return g;
}
export function rr(g, x, y, w, h, r, fill) { g.fillStyle = fill; g.beginPath(); g.roundRect(x, y, w, h, r); g.fill(); }
// ---------- captions: each line's words reveal across its spoken duration
let lastCap = "";
export function caption(t, top = 1250) {
  const c = T.caps.filter((x) => t >= x.t && t < x.t + x.d + 0.6).pop(), cap = $("cap");
  if (!c) { cap.style.opacity = 0; return; }
  const words = c.text.split(" "), n = Math.min(words.length, Math.floor((t - c.t) / (c.d / words.length)) + 1), key = c.t + ":" + n;
  if (key !== lastCap) { cap.innerHTML = words.map((w, i) => `<span style="opacity:${i < n ? 1 : 0}" class="${i === n - 1 ? "cur" : ""}">${w}</span>`).join(" "); lastCap = key; }
  cap.style.opacity = 1; cap.style.top = top + "px";
}
export function chip(t, html, t0) { const ch = $("chip"); if (ch.dataset.h !== html) { ch.innerHTML = html; ch.dataset.h = html; } ch.style.opacity = html ? 1 : 0; ch.style.transform = `translateX(-50%) scale(${lerp(0.7, 1, ease((t - t0) / 0.22)).toFixed(3)})`; }
export function flash(t, cuts) { let fl = 0; for (const b of cuts) if (t >= b && t < b + 0.15) fl = Math.max(fl, 0.45 * (1 - (t - b) / 0.15)); if (t > DUR - 0.25) fl = Math.max(fl, (t - (DUR - 0.25)) / 0.25); $("flash").style.opacity = fl.toFixed(3); }
export function look(p, l, shake = 0, t = 0) { camera.position.copy(p); if (shake) { camera.position.x += shake * Math.sin(t * 53); camera.position.y += shake * Math.sin(t * 41); } camera.lookAt(l); }
export function start(render) { window.render = (t) => { render(t); renderer.render(scene, camera); }; window.__ready = (async () => { await new Promise((r) => setTimeout(r, 400)); window.render(0.5); return true; })(); }
