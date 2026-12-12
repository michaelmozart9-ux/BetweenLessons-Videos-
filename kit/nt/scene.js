// SALES ad for busy adults: Dad buried in work (clock spinning) -> picks 20-min sessions and his days on the phone -> timer + metronome at the piano -> printer prints the plan PDF -> price tag -> Day 1 free.
import { THREE, T, B, DUR, $, clamp, lerp, ease, easeIO, back, pop, v3, M, box, add, label, emoji, sc, canvasPlane, person, pose, playArms, piano, keyFlash, playing, room, gift, phone, rr, caption, chip, flash, look, start } from "../ck/ck.js";
const ORDER = ["hook", "pick", "tm", "pdf", "price", "off", "try"];
const beat = (t) => { let b = "hook"; for (const k of ORDER) if (t >= B[k] - 0.01) b = k; return b; };
const DAD = ["#4E6EC4", "#E0A47A", "#5A3A28", { beard: true, pants: "#2F3A55" }];
// x=0 office: desk, laptop, papers, spinning clock, dusty piano behind
room(0, "#E8DCC8"); add(box(2.6, 0.12, 1.2, "#8A5A3A", 0.02), 0.3, 1.2, 0.3); for (const x of [-0.85, 1.45]) add(box(0.1, 1.2, 1.0, "#6B4A32", 0), x, 0.6, 0.3);
const lap = add(box(1.0, 0.65, 0.06, "#2A2A2E", 0.03), 0.3, 1.6, 0.0); lap.rotation.x = -0.2; add(box(0.9, 0.55, 0.01, "#7FB2E8", 0), 0, 0, 0.035, lap);
const papers = Array.from({ length: 6 }, (_, i) => { const p = add(box(0.5, 0.02, 0.65, "#FFFFFF", 0), -0.4 + (i % 3) * 0.3, 1.28 + i * 0.03, 0.5 + (i % 2) * 0.1); p.rotation.y = i * 0.4; return p; });
const dad = add(person(...DAD.slice(0, 3), DAD[3]), 0.3, 0, 1.3); dad.rotation.y = Math.PI;
const clock = canvasPlane(1.2, 1.2, 300, 300); add(clock.mesh, 0.7, 3.8, -3.7); const pid = piano(-2.4, -2.6); pid.g.rotation.y = 0.3;
const dust = add(emoji("🕸️", 0.6), -2.2, 2.2, -1.9); const tired = add(emoji("😩", 0.7), 0.3, 3.2, 1.3);
// x=60 phone: session length + days
room(60, "#DCE8E0"); const ph = add(phone(1.5), 60, 2.4, 0); const finger = add(box(0.11, 0.34, 0.11, "#E0A47A", 0.05), 60, 1.6, 0.3);
// x=30 piano with timer + metronome
room(30, "#CFE0F5"); const pi = piano(30, -1.2); const dad2 = add(person(...DAD.slice(0, 3), DAD[3]), 30, 0.25, 0.4); dad2.rotation.y = Math.PI;
const timer = canvasPlane(1.4, 0.66, 420, 200); add(timer.mesh, 29.35, 3.75, -0.6);
const met = add(new THREE.Group(), 30.95, 1.62, -1.25); const mb = add(new THREE.Mesh(new THREE.ConeGeometry(0.28, 0.65, 4), M("#8A5A3A")), 0, 0.32, 0, met); mb.rotation.y = Math.PI / 4;
const arm = add(new THREE.Group(), 0, 0.1, 0.16, met); add(box(0.04, 0.62, 0.03, "#E6E1D6", 0.01), 0, 0.31, 0, arm); add(box(0.1, 0.08, 0.05, "#F2C66B", 0.02), 0, 0.42, 0, arm);
const tlab = add(label("⏱️ timer", 1.0, 0.3, { w: 320, h: 96, font: "900 58px Inter", fg: "#FFFFFF", bg: "#3CB8A3" }), 29.35, 4.3, -0.6), mlab = add(label("metronome", 1.3, 0.36, { w: 340, h: 96, font: "900 54px Inter", fg: "#FFFFFF", bg: "#F08A4B" }), 30.85, 2.75, -1.0);
// x=90 printer + PDF
room(90, "#F0E2C4"); add(box(1.8, 0.9, 1.2, "#E6E1D6", 0.08), 90, 0.9, -0.2); add(box(1.9, 0.5, 0.2, "#CFC8B8", 0.04), 90, 0.25, -0.2); add(box(1.2, 0.05, 0.3, "#2A2A2E", 0), 90, 1.38, 0.3);
const sheets = Array.from({ length: 4 }, (_, i) => { const c = canvasPlane(1.1, 1.5, 300, 410); c.draw("s", (g, w, h) => { g.fillStyle = "#FFFFFF"; g.fillRect(0, 0, w, h); g.fillStyle = "#C8323C"; g.fillRect(0, 0, w, 54); g.fillStyle = "#FFF"; g.font = "900 34px Inter"; g.textAlign = "center"; g.fillText(i === 0 ? "YOUR PLAN · PDF" : `WEEK ${i * 2 - 1}–${i * 2}`, w / 2, 38);
  g.fillStyle = "#3B2F25"; g.font = "800 26px Inter"; g.textAlign = "left"; for (let r = 0; r < 7; r++) { g.fillText(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][r], 20, 100 + r * 44); g.fillStyle = "#E8E1D4"; g.fillRect(90, 80 + r * 44, w - 110, 26); g.fillStyle = "#3B2F25"; } }); add(c.mesh, 90, -5, 0); c.mesh.material.side = THREE.DoubleSide; return c.mesh; });
const dad3 = add(person(...DAD.slice(0, 3), DAD[3]), 91.9, 0, 0.6); dad3.rotation.y = -0.6;
// x=120 family room
room(120, "#E8DCC8"); const pi2 = piano(119.3, -1.6); const dad4 = add(person(...DAD.slice(0, 3), DAD[3]), 119.3, 0.25, 0.0); dad4.rotation.y = Math.PI; const gb = add(gift(), 121.3, 0, 0.9); gb.scale.setScalar(0.75);
const thumb = add(emoji("👍", 0.8), 120.6, 3.4, 0.4);
start((t) => {
  const k = beat(t), kk = (a, b) => easeIO((t - a) / (b - a));
  // hook: typing hard, clock spinning, papers jitter
  playArms(dad, true, t, 26, 0.12); dad.userData.head.rotation.set(0.25, 0, 0);
  papers.forEach((p, i) => (p.position.y = 1.28 + i * 0.03 + 0.03 * Math.abs(Math.sin(t * 13 + i))));
  clock.draw("c" + Math.floor(t * 20), (g, w, h) => { g.fillStyle = "#FFFFFF"; g.beginPath(); g.arc(w / 2, h / 2, 140, 0, 7); g.fill(); g.lineWidth = 12; g.strokeStyle = "#3B2F25"; g.stroke(); g.lineCap = "round";
    const a1 = t * 9, a2 = t * 0.75; g.lineWidth = 10; g.beginPath(); g.moveTo(w / 2, h / 2); g.lineTo(w / 2 + 105 * Math.sin(a1), h / 2 - 105 * Math.cos(a1)); g.stroke(); g.lineWidth = 14; g.beginPath(); g.moveTo(w / 2, h / 2); g.lineTo(w / 2 + 70 * Math.sin(a2), h / 2 - 70 * Math.cos(a2)); g.stroke(); });
  tired.position.y = 3.2 + 0.06 * Math.sin(t * 4); sc(tired, t > 0.6 ? back((t - 0.6) / 0.3) : 0);
  // phone: session length then days
  const a = t - B.pick, len = a > 0.85 ? 1 : -1, days = [1.65, 2.05, 2.45, 2.85].filter((d) => a > d).length;
  ph.userData.scr.draw(`p${len}:${days}`, (g, w, h) => { g.fillStyle = "#14110E"; g.fillRect(0, 0, w, h); g.textAlign = "center"; g.fillStyle = "#E0A84B"; g.font = "800 40px Inter"; g.fillText("SESSION LENGTH", w / 2, 120);
    [20, 30, 45, 60].forEach((m, i) => { const x = 40 + (i % 2) * 240, y = 160 + Math.floor(i / 2) * 150; rr(g, x, y, 220, 120, 26, i === 0 && len > 0 ? "#3CB8A3" : "#2A2420"); g.fillStyle = "#FFFFFF"; g.font = "900 56px Inter"; g.fillText(m + " min", x + 110, y + 80); });
    g.fillStyle = "#E0A84B"; g.font = "800 40px Inter"; g.fillText("YOUR DAYS", w / 2, 560); const pick = [0, 2, 4, 5];
    "MTWTFSS".split("").forEach((d, i) => { const x = 28 + i * 70, on = pick.indexOf(i) > -1 && pick.indexOf(i) < days; rr(g, x, 600, 60, 90, 16, on ? "#F08A4B" : "#2A2420"); g.fillStyle = "#FFF"; g.font = "900 44px Inter"; g.fillText(d, x + 30, 662); });
    if (days >= 4) { g.fillStyle = "#F5EEDC"; g.font = "900 54px Inter"; g.fillText("4 days · 20 min ✓", w / 2, 820); } });
  const tgt = a < 0.85 ? [59.62, 2.78] : [[59.6, 1.63], [59.84, 1.63], [60.07, 1.63], [60.17, 1.63]][Math.max(0, days - 1)] || [59.6, 1.63];
  const fx = a < 0.6 ? 60.45 : tgt[0] - 0.0, fy = a < 0.6 ? 2.6 : tgt[1] - 0.3 + 0.05 * Math.abs(Math.sin(a * 9));
  finger.position.set(fx, fy, 0.3);
  // timer + metronome
  const ev = T.keys.filter((e) => e.who === "dad"); playArms(dad2, playing(ev, t, 0.3), t, 9, 0.2); keyFlash(pi, ev, t, "#3CB8A3");
  const el = clamp(t - B.tm, 0, 9), left = Math.max(0, 1200 - Math.floor(el * 90)); timer.draw("t" + left, (g, w, h) => { rr(g, 0, 0, w, h, 40, "#14110E"); g.fillStyle = "#F5EEDC"; g.font = "900 140px Inter"; g.textAlign = "center"; g.fillText(`${Math.floor(left / 60)}:${String(left % 60).padStart(2, "0")}`, w / 2, 150); });
  sc(timer.mesh, k === "tm" ? back((t - B.tm - 0.2) / 0.3) : k === "pdf" ? 0 : 1); sc(tlab, k === "tm" ? back((t - B.tm - 0.3) / 0.3) : 0); sc(mlab, k === "tm" ? back((t - B.tm - 1.3) / 0.3) : 0);
  arm.rotation.z = 0.5 * Math.sin(((t - B.tm - 0.1) * 190 / 60) * Math.PI); sc(met, k === "tm" ? back((t - B.tm - 1.1) / 0.3) : 1);
  // printer: sheets slide out and fly to Dad
  sheets.forEach((s, i) => { const u = t - B.pdf - 0.3 - i * 0.45; if (u < 0) { s.position.set(90, -5, 0); return; } const o = ease(u / 0.4), f = ease((u - 0.5) / 0.5);
    s.position.set(lerp(90, 91.4 - i * 0.05, f), lerp(1.3, 2.4 + i * 0.03, o) + (f > 0 ? 0.4 * Math.sin(f * Math.PI) : 0), lerp(0.3 + o * 0.4, 1.0 + i * 0.02, f)); s.rotation.set(lerp(-1.3, 0, o), lerp(0, -0.5, f), lerp(0, (i - 1.5) * 0.08, f)); });
  pose(dad3, { aL: -1.4, aR: -1.4, aLz: 0.3, aRz: -0.3, base: 0 });
  // price + try
  const ev2 = T.keys.filter((e) => e.who === "dad2"); playArms(dad4, playing(ev2, t, 0.3), t, 10, 0.22); keyFlash(pi2, ev2, t, "#F2C66B");
  thumb.position.y = 3.4 + 0.06 * Math.sin(t * 6); sc(thumb, k === "try" ? back((t - B.try - 0.3) / 0.3) : 0);
  const pk = t - B.price, tag = $("tag"), inP = k === "price" || k === "off"; const html = `<span class="old">€17</span><span class="new">€13.60</span>` + (t > B.off ? `<span class="row">20% off · till 20 Dec 🎁</span><span class="row">7-day money-back ✅</span>` : "");
  if (tag.dataset.h !== html) { tag.innerHTML = html; tag.dataset.h = html; } tag.style.top = "260px";
  tag.style.opacity = (inP ? ease(pk / 0.15) : k === "try" ? 1 - ease((t - B.try) / 0.3) : 0).toFixed(3); tag.style.transform = `translateX(-50%) scale(${lerp(1.6, 1, back(pk / 0.3)).toFixed(3)}) rotate(${lerp(-8, -2, ease(pk / 0.3)).toFixed(2)}deg)`;
  // cameras
  if (k === "hook") look(v3(lerp(1.6, 1.2, kk(0, B.pick)), 3.0, lerp(7.2, 6.6, kk(0, B.pick))), v3(-0.2, 2.1, -0.8), 0.01, t);
  else if (k === "pick") look(v3(60, 2.2, lerp(5.6, 5.0, kk(B.pick, B.tm))), v3(60, 2.1, 0));
  else if (k === "tm") look(v3(lerp(31.6, 31.2, kk(B.tm, B.pdf)), 3.3, lerp(7.0, 6.4, kk(B.tm, B.pdf))), v3(30, 2.6, -0.8));
  else if (k === "pdf") look(v3(90.6, 2.3, lerp(6.6, 6.0, kk(B.pdf, B.price))), v3(90.6, 1.7, 0));
  else look(v3(lerp(120.4, 120.1, kk(B.price, DUR)), 2.9, lerp(8.2, 7.4, kk(B.price, DUR))), v3(120.1, 1.9, -0.4));
  const CH = { hook: "NO TIME <b class='hot'>TO PRACTISE?</b> 😩", pick: "PICK <b>20 MIN</b> + YOUR DAYS", tm: "<b>TIMER</b> + <b class='hot'>METRONOME</b> BUILT IN", pdf: "PRINT IT AS A <b>PDF</b> 🖨️", price: "", off: "", try: "<b class='gold'>DAY 1 FREE</b>, NO CARD" };
  chip(t, CH[k], B[k]); caption(t, k === "pick" ? 1480 : k === "price" || k === "off" ? 1460 : 1330);
  const uk = ease((t - B.try - 0.4) / 0.35); $("pill").style.opacity = uk; $("pill").style.transform = `translateX(-50%) translateY(${lerp(40, 0, uk).toFixed(1)}px)`;
  flash(t, [B.pick, B.tm, B.pdf, B.price, B.try]);
});
