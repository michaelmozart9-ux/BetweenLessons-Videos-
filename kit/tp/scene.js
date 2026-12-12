// GROWTH: Types of piano students. Lineup -> 1 only plays page 1 (loops, pages 2-4 dusty) -> 2 speeds up (tempo counter rockets) -> 3 everything fortissimo (piano shakes, frame falls) -> 4 practises in their head (on the couch, thought bubble) -> lineup: which one are you?
import { THREE, T, B, DUR, $, clamp, lerp, ease, easeIO, back, pop, v3, M, box, add, label, emoji, sc, canvasPlane, person, pose, playArms, piano, keyFlash, playing, room, rr, caption, chip, flash, look, start } from "../ck/ck.js";
const ORDER = ["title", "one", "two", "three", "four", "ask"];
const beat = (t) => { let b = "title"; for (const k of ORDER) if (t >= B[k] - 0.01) b = k; return b; };
const KIDS = [["#3CB8A3", "#C68A5E", "#1C1410", { long: true }], ["#E2533A", "#E0A47A", "#3A2A1C", {}], ["#F2C66B", "#8D5A3B", "#151110", {}], ["#8E5CC4", "#F0C29A", "#C2602A", { long: true }]];
const mk = (i, x, y, z) => add(person(...KIDS[i].slice(0, 3), KIDS[i][3]), x, y, z);
// x=0 lineup
room(0, "#F5DCC8"); const line = KIDS.map((_, i) => mk(i, -1.43 + i * 0.95, 0, 0.3)); const cards = line.map((p, i) => add(label(String(i + 1), 0.6, 0.6, { w: 160, h: 160, font: "900 120px Inter", fg: "#FFFFFF", bg: ["#3CB8A3", "#E2533A", "#D9A43B", "#8E5CC4"][i] }), -1.43 + i * 0.95, 2.95, 0.4));
// x=30 type 1: page 1 only
room(30, "#D5EDD8"); const pi1 = piano(30, -1.2); const k1 = mk(0, 30, 0.25, 0.4); k1.rotation.y = Math.PI;
const page = canvasPlane(0.9, 1.2, 240, 320); add(page.mesh, 28.9, 2.6, -0.9); page.draw("p", (g, w, h) => { g.fillStyle = "#FFF"; g.fillRect(0, 0, w, h); g.fillStyle = "#3B2F25"; g.font = "900 46px Inter"; g.textAlign = "center"; g.fillText("Page 1", w / 2, 60); g.strokeStyle = "#555"; for (let s = 0; s < 4; s++) for (let i = 0; i < 5; i++) { g.beginPath(); g.moveTo(14, 100 + s * 55 + i * 7); g.lineTo(w - 14, 100 + s * 55 + i * 7); g.stroke(); } });
const stack = add(new THREE.Group(), 31.3, 1.7, -1.0); for (let i = 0; i < 4; i++) add(box(0.85, 0.04, 1.1, "#F5F0E4", 0), 0, i * 0.05, 0, stack); add(label("Pages 2–12", 1.0, 0.3, { w: 320, h: 96, font: "900 52px Inter", fg: "#3B2F25" }), 0, 0.35, 0.3, stack); add(emoji("🕸️", 0.55), 0.3, 0.5, 0.3, stack);
const loopE = add(emoji("🔁", 0.7), 0, -5, 0); const cnt = canvasPlane(1.4, 0.7, 320, 160); add(cnt.mesh, 30.9, 3.8, -0.6);
// x=60 type 2: speeds up
room(60, "#CFE0F5"); const pi2 = piano(60, -1.2); const k2 = mk(1, 60, 0.25, 0.4); k2.rotation.y = Math.PI; const tempo = canvasPlane(1.8, 0.9, 400, 200); add(tempo.mesh, 61.0, 3.8, -0.6); const car = add(emoji("🏎️", 0.8), 0, -5, 0);
const lines = Array.from({ length: 8 }, (_, i) => add(box(0.6 + (i % 3) * 0.3, 0.04, 0.04, "#FFFFFF", 0), 0, -5, 0));
// x=90 type 3: fortissimo
room(90, "#F0D4D4"); const pi3 = piano(90, -1.2); const k3 = mk(2, 90, 0.25, 0.4); k3.rotation.y = Math.PI;
const frame = add(new THREE.Group(), 88.4, 3.9, -3.75); add(box(1.1, 0.85, 0.06, "#8A5A3A", 0.02), 0, 0, 0, frame); add(box(0.9, 0.65, 0.02, "#9CC6E8", 0), 0, 0, 0.04, frame);
const fffs = Array.from({ length: 7 }, () => add(label("fff", 1.0, 0.5, { w: 256, h: 128, font: "italic 900 100px serif", fg: "#C8323C" }), 0, -5, 0)); const boomE = add(emoji("💥", 0.9), 0, -5, 0);
// x=120 type 4: in their head
room(120, "#E6D8EE"); const couch = add(new THREE.Group(), 120, 0, 0); add(box(2.8, 0.6, 1.1, "#5A6E9C", 0.1), 0, 0.45, 0, couch); add(box(2.8, 0.9, 0.3, "#4A5E8C", 0.1), 0, 0.95, -0.45, couch); for (const x of [-1.35, 1.35]) add(box(0.3, 0.8, 1.1, "#4A5E8C", 0.1), x, 0.75, 0, couch);
const k4 = mk(3, 121.1, 1.05, 0.15); k4.rotation.z = Math.PI / 2; const pi4 = piano(122.6, -2.4); pi4.g.rotation.y = -0.4; add(emoji("🕸️", 0.6), 122.6, 1.9, -1.6);
const bubble = add(new THREE.Group(), 119.6, 3.1, 0.4); add(new THREE.Mesh(new THREE.CircleGeometry(0.95, 28), new THREE.MeshBasicMaterial({ color: "#FFFFFF" })), 0, 0, 0, bubble);
for (const [x, y, r] of [[0.55, -1.05, 0.18], [0.85, -1.35, 0.1]]) add(new THREE.Mesh(new THREE.CircleGeometry(r, 18), new THREE.MeshBasicMaterial({ color: "#FFFFFF" })), x, y, 0, bubble);
const thought = canvasPlane(1.5, 1.5, 300, 300); add(thought.mesh, 0, 0, 0.01, bubble); const zz = add(emoji("💤", 0.55), 121.0, 2.0, 0.6);
start((t) => {
  const k = beat(t), kk = (a, b) => easeIO((t - a) / (b - a));
  // lineup (title + ask)
  line.forEach((p, i) => { pose(p, { aL: -0.2, aR: -0.2, base: 0, jump: k === "ask" ? Math.abs(Math.sin((t - B.ask) * 6 + i)) * 0.15 : 0 }); p.userData.head.rotation.y = 0.15 * Math.sin(t * 2 + i); });
  cards.forEach((c, i) => { sc(c, k === "title" ? pop(t, 0.3 + i * 0.3, 0.3) : k === "ask" ? back((t - B.ask - i * 0.1) / 0.3) : 0); c.position.y = 2.95 + (k === "ask" ? 0.08 * Math.sin(t * 7 + i) : 0); });
  // 1: loops page 1
  const e1 = T.keys.filter((e) => e.who === "zoe"); playArms(k1, playing(e1, t, 0.25), t, 11, 0.2); keyFlash(pi1, e1, t, "#3CB8A3");
  const loops = Math.max(0, Math.floor((t - B.one - 0.05) / (10 * 60 / 360 + 0.12))); cnt.draw("c" + loops, (g, w, h) => { rr(g, 0, 0, w, h, 40, "#14110E"); g.fillStyle = "#F5EEDC"; g.font = "900 96px Inter"; g.textAlign = "center"; g.fillText("×" + (loops + 1), w / 2, 118); });
  sc(cnt.mesh, k === "one" ? 1 : 0); const lp = ((t - B.one - 0.05) % (10 * 60 / 360 + 0.12)); loopE.position.set(30.4, 3.2 + lp * 0.3, 0.3); sc(loopE, k === "one" && t > B.one + 1.6 ? back(lp / 0.25) * (lp < 1.3 ? 1 : 0) : 0);
  // 2: speeds up
  const e2 = T.keys.filter((e) => e.who === "max"); const p2 = clamp((t - B.two) / (B.three - B.two)); playArms(k2, playing(e2, t, 0.2), t, 8 + p2 * 30, 0.2 + p2 * 0.2); keyFlash(pi2, e2, t, "#E2533A");
  const bpm = Math.round(80 * Math.pow(1.07, e2.filter((e) => e.t <= t).length)); tempo.draw("b" + bpm, (g, w, h) => { rr(g, 0, 0, w, h, 40, "#14110E"); g.fillStyle = bpm > 160 ? "#FF8A4A" : "#F5EEDC"; g.font = "900 100px Inter"; g.textAlign = "center"; g.fillText("♩ = " + bpm, w / 2, 135); });
  sc(tempo.mesh, k === "two" ? 1 + (bpm > 160 ? 0.05 * Math.sin(t * 30) : 0) : 0); car.position.set(lerp(58.5, 62, p2), 3.1, 0.4); sc(car, k === "two" && p2 > 0.45 ? 1 : 0);
  lines.forEach((l, i) => { const a = ((t * (2 + p2 * 6) + i * 0.37) % 1); l.position.set(61.5 - a * 3, 1.6 + (i % 4) * 0.35, 0.9); sc(l, k === "two" && p2 > 0.5 ? 1 : 0); });
  // 3: fortissimo
  const e3 = T.keys.filter((e) => e.who === "leo"); const hit = e3.filter((e) => t >= e.t && t < e.t + 0.18).length > 0;
  pose(k3, { aL: hit ? -1.9 : -2.7, aR: hit ? -1.9 : -2.7, aLz: 0.3, aRz: -0.3 }); keyFlash(pi3, e3, t, "#FF2A2A");
  pi3.g.position.set(90 + (hit ? 0.06 * Math.sin(t * 90) : 0), hit ? 0.04 : 0, -1.2);
  fffs.forEach((f, i) => { const e = e3[i]; const a = e ? t - e.t : -1; f.position.set(90 + [-1.2, 1.1, -0.9, 1.3, -1.3, 0.9, 0][i], 2.8 + a * 0.9, 0.3); sc(f, k === "three" && a > 0 && a < 0.8 ? back(a / 0.15) * (1 - clamp((a - 0.5) / 0.3)) : 0); });
  const fa = t - (B.three + 2.2); frame.position.set(88.4, fa > 0 ? Math.max(0.5, 3.9 - 9 * fa * fa) : 3.9 + (hit ? 0.03 * Math.sin(t * 70) : 0), -3.75); frame.rotation.z = fa > 0 ? Math.min(1.2, fa * 3) : hit ? 0.05 : 0;
  boomE.position.set(90, 3.2, 0.4); sc(boomE, k === "three" && t > B.three + 3.7 ? back((t - B.three - 3.7) / 0.2) : 0);
  // 4: in their head
  pose(k4, { aL: -2.9, aR: 0, head: 0 }); k4.userData.eyes.forEach((e) => (e.scale.y = 0.2)); sc(bubble, k === "four" ? back((t - B.four - 0.3) / 0.35) : 0); zz.position.y = 2.0 + 0.1 * Math.sin(t * 3); sc(zz, k === "four" ? 1 : 0);
  thought.draw("th" + Math.floor(t * 6) % 4, (g, w, h) => { g.fillStyle = "#FFFFFF"; g.fillRect(0, 0, w, h); g.fillStyle = "#14110E"; g.fillRect(40, 170, 220, 70); g.fillStyle = "#FFF"; for (let i = 0; i < 9; i++) g.fillRect(46 + i * 24, 176, 20, 58); const lit = Math.floor(t * 6) % 9; g.fillStyle = "#F2C66B"; g.fillRect(46 + lit * 24, 176, 20, 58);
    g.font = "90px sans-serif"; g.textAlign = "center"; g.fillText(["🎵", "🎶", "✨", "🎵"][Math.floor(t * 6) % 4], 150, 120); });
  // cameras
  if (k === "title" || k === "ask") look(v3(0, 2.4, lerp(9.0, 8.4, kk(k === "ask" ? B.ask : 0, k === "ask" ? DUR : B.one))), v3(0, 1.7, 0));
  else if (k === "one") look(v3(lerp(31.8, 31.4, kk(B.one, B.two)), 3.2, lerp(6.8, 6.2, kk(B.one, B.two))), v3(30.3, 2.3, -0.8));
  else if (k === "two") look(v3(lerp(61.8, 61.0, p2), 3.2, lerp(6.8, 5.4, p2)), v3(60.4, 2.4, -0.8), p2 > 0.6 ? 0.03 : 0, t);
  else if (k === "three") look(v3(91.6, 3.2, 6.6), v3(90.0, 2.3, -0.8), hit ? 0.09 : 0, t);
  else look(v3(lerp(120.6, 120.3, kk(B.four, B.ask)), 2.5, lerp(7.6, 7.0, kk(B.four, B.ask))), v3(120.3, 1.9, -0.4));
  const CH = { title: "TYPES OF <b>PIANO STUDENTS</b> 🎹", one: "<b>#1</b> ONLY PLAYS PAGE 1", two: "<b>#2</b> SPEEDS UP EVERY TIME", three: "<b>#3</b> EVERYTHING IS <b class='hot'>fff</b>", four: "<b>#4</b> PRACTISES IN THEIR HEAD", ask: "WHICH ONE <b class='gold'>ARE YOU?</b> 👇" };
  chip(t, CH[k], B[k]); caption(t, 1330);
  const pill = $("pill"); if (!pill.dataset.h) { pill.innerHTML = "Comment 1, 2, 3 or 4 👇<small>Which grade are you? · betweenlessons.org</small>"; pill.dataset.h = 1; }
  const uk = ease((t - B.ask - 0.2) / 0.35); pill.style.opacity = uk; pill.style.transform = `translateX(-50%) translateY(${lerp(40, 0, uk).toFixed(1)}px)`;
  flash(t, [B.one, B.two, B.three, B.four, B.ask]);
});
