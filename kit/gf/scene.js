// SALES ad cartoon. Dad with unused piano books (X) -> Max opens gift: phone with today's session -> Max stuck, taps Too hard -> next session 5% slower -> calendar missed day, plan waits -> price tag -> Dad thumbs up, Max plays.
import { THREE, T, B, DUR, $, clamp, lerp, ease, easeIO, back, pop, win, v3, scene, camera, M, box, add, label, emoji, sc, canvasPlane, person, pose, playArms, piano, keyFlash, playing, room, gift, phone, rr, caption, chip, flash, look, start } from "../ck/ck.js";
const ORDER = ["hook", "nobook", "gift", "hard", "tap", "slow", "missed", "waits", "price", "off", "mb", "try"];
const beat = (t) => { let b = "hook"; for (const k of ORDER) if (t >= B[k] - 0.01) b = k; return b; };
const sec = (k) => ({ hook: "hook", nobook: "hook", gift: "gift", hard: "hard", tap: "hard", slow: "hard", missed: "missed", waits: "missed", price: "price", off: "price", mb: "price", try: "try" }[k]);
const DAD = ["#4E6EC4", "#E0A47A", "#5A3A28", { beard: true, pants: "#2F3A55" }], MAX = ["#E2533A", "#E0A47A", "#3A2A1C", {}];
// ---- x=0 living room: Dad, book, dusty shelf
room(0, "#E8DCC8"); const shelf = add(new THREE.Group(), -1.2, 0, -3.3);
add(box(3.2, 0.12, 0.6, "#6B4A32", 0.02), 0, 1.6, 0, shelf); add(box(3.2, 0.12, 0.6, "#6B4A32", 0.02), 0, 2.7, 0, shelf);
for (let r = 0; r < 2; r++) for (let i = 0; i < 6; i++) { const b = add(box(0.3, 0.85, 0.5, ["#C8323C", "#2F6FB0", "#3E8E6E", "#D9A43B", "#7A5CC4", "#E2733A"][(i + r * 2) % 6], 0.02), -1.2 + i * 0.42, 2.12 + r * 1.1, 0, shelf); b.rotation.z = i === 5 ? 0.3 : 0; }
const cob = [add(emoji("🕸️", 0.7), 0.5, 3.6, 0.35, shelf), add(emoji("💤", 0.5), -0.9, 3.55, 0.4, shelf)];
const dad = add(person(...DAD.slice(0, 3), DAD[3]), 0.6, 0, 0.4); dad.rotation.y = -0.25;
const book = add(new THREE.Group(), 0, 0, 0); add(box(0.9, 1.15, 0.18, "#2F6FB0", 0.03), 0, 0, 0, book); add(label("PIANO", 0.8, 0.3, { w: 256, h: 96, font: "900 60px Inter", fg: "#FFFFFF" }), 0, 0.25, 0.1, book); add(label("BOOK 7", 0.8, 0.3, { w: 256, h: 96, font: "900 60px Inter", fg: "#F2C66B" }), 0, -0.1, 0.1, book);
const bigX = add(emoji("❌", 1.3), 0.55, 1.35, 1.3);
// ---- x=30 gift room: Max opens gift, phone with today's session
room(30, "#D5EDD8"); const gb = add(gift(), 30, 0, 0.2); const max1 = add(person(...MAX.slice(0, 3), MAX[3]), 28.6, 0, 0.9); max1.rotation.y = 0.45;
const gphone = add(phone(1.0), 30, 1, 0.4);
gphone.userData.scr.draw("g", (g, w, h) => { g.fillStyle = "#14110E"; g.fillRect(0, 0, w, h); g.textAlign = "center"; g.fillStyle = "#E0A84B"; g.font = "800 40px Inter"; g.fillText("TODAY · WEEK 1 · DAY 1", w / 2, 120); g.fillStyle = "#F5EEDC"; g.font = "900 66px Inter"; g.fillText("Für Elise", w / 2, 220);
  [["Warm-up", "5 min", "#E0A84B"], ["Main work", "10 min", "#3CB8A3"], ["Run-through", "5 min", "#F08A4B"]].forEach(([s, m, c], i) => { const y = 300 + i * 150; rr(g, 30, y, w - 60, 120, 24, "#2A2420"); g.fillStyle = c; g.fillRect(30, y, 14, 120); g.textAlign = "left"; g.fillStyle = "#F5EEDC"; g.font = "800 48px Inter"; g.fillText(s, 70, y + 76); g.textAlign = "right"; g.fillStyle = "#B9A78E"; g.font = "700 40px Inter"; g.fillText(m, w - 60, y + 76); });
  g.textAlign = "center"; g.fillStyle = "#B9A78E"; g.font = "800 38px Inter"; g.fillText("Tempo target", w / 2, 830); g.fillStyle = "#F2C66B"; g.font = "900 120px Inter"; g.fillText("40%", w / 2, 960); });
// ---- x=60 practice room: Max stuck, taps Too hard
room(60, "#CFE0F5"); const pi = piano(60, -1.2); const max2 = add(person(...MAX.slice(0, 3), MAX[3]), 60, 0.25, 0.4); max2.rotation.y = Math.PI;
const xs = [0, 1].map(() => add(emoji("❌", 0.6), 60, -5, 0)); const sweat = add(emoji("😣", 0.7), 59, -5, 0.6); const happy = add(emoji("🙂", 0.7), 59, -5, 0.6);
const hphone = add(phone(0.9), 61.95, 2.35, 0.6); hphone.rotation.y = -0.3;
function drawHard(t) { const st = t < B.tap ? 0 : t < B.tap + 0.45 ? 1 : 2;
  hphone.userData.scr.draw("h" + st, (g, w, h) => { g.fillStyle = "#14110E"; g.fillRect(0, 0, w, h); g.textAlign = "center"; g.fillStyle = "#F5EEDC"; g.font = "900 58px Inter"; g.fillText("How was it?", w / 2, 170);
    if (st < 2) { rr(g, 40, 260, w - 80, 170, 34, "#2A2420"); g.fillStyle = "#F5EEDC"; g.font = "900 60px Inter"; g.fillText("😎 Too easy", w / 2, 368);
      rr(g, 40, 480, w - 80, 170, 34, st === 1 ? "#FF7A4A" : "#3A2E28"); if (st === 1) { g.strokeStyle = "#FFFFFF"; g.lineWidth = 8; g.beginPath(); g.roundRect(40, 480, w - 80, 170, 34); g.stroke(); } g.fillStyle = "#FFFFFF"; g.fillText("😣 Too hard", w / 2, 588); }
    else { g.fillStyle = "#B9A78E"; g.font = "800 46px Inter"; g.fillText("Next session", w / 2, 330); g.fillStyle = "#5FD3C0"; g.font = "900 150px Inter"; g.fillText("−5%", w / 2, 520); g.fillStyle = "#F5EEDC"; g.font = "900 64px Inter"; g.fillText("slower 🐢", w / 2, 640); }
  }); }
const finger = add(box(0.1, 0.3, 0.1, "#E0A47A", 0.04), 62, -5, 0.8);
// ---- x=90 calendar: missed Tuesday, plan waits
room(90, "#F0E2C4"); const cal = canvasPlane(3.2, 2.3, 800, 576); add(cal.mesh, 89.4, 3.7, -3.7); const max3 = add(person(...MAX.slice(0, 3), MAX[3]), 91.3, 0, 0.4); max3.rotation.y = -0.4;
const wphone = add(phone(0.75), 90.1, 1.75, 0.9); wphone.rotation.y = 0.15; const zz = add(emoji("😴", 0.7), 91.6, 3.0, 0.6);
function drawCal(t) { const st = t < B.missed + 0.35 ? 0 : 1;
  cal.draw("c" + st, (g, w, h) => { rr(g, 0, 0, w, h, 30, "#FFFFFF"); rr(g, 0, 0, w, 110, 30, "#C8323C"); g.fillRect(0, 60, w, 50); g.fillStyle = "#FFF"; g.font = "900 64px Inter"; g.textAlign = "center"; g.fillText("THIS WEEK", w / 2, 82);
    ["Mon", "Tue", "Wed", "Thu", "Fri"].forEach((d, i) => { const x = 25 + i * 152; rr(g, x, 150, 140, 390, 20, i === 1 && st ? "#FFE3E0" : "#F5EEDC"); g.fillStyle = "#3B2F25"; g.font = "900 46px Inter"; g.fillText(d, x + 70, 215);
      g.font = "100px sans-serif"; if (i === 0) g.fillText("✅", x + 70, 380); if (i === 1 && st) g.fillText("❌", x + 70, 380); }); }); }
wphone.userData.scr.draw("w", (g, w, h) => { g.fillStyle = "#14110E"; g.fillRect(0, 0, w, h); g.textAlign = "center"; g.fillStyle = "#E0A84B"; g.font = "800 46px Inter"; g.fillText("WEEK 1", w / 2, 200); g.fillStyle = "#F5EEDC"; g.font = "900 120px Inter"; g.fillText("Day 2", w / 2, 380); g.font = "900 56px Inter"; g.fillText("is waiting", w / 2, 500); g.fillText("for you", w / 2, 570); g.font = "160px sans-serif"; g.fillText("⏸️", w / 2, 820); });
// ---- x=120 family room: gift, Dad thumbs up, Max plays
room(120, "#E8DCC8"); const pi2 = piano(119.2, -1.6); const max4 = add(person(...MAX.slice(0, 3), MAX[3]), 119.2, 0.25, 0.0); max4.rotation.y = Math.PI;
const dad2 = add(person(...DAD.slice(0, 3), DAD[3]), 120.9, 0, 0.9); dad2.rotation.y = -0.5; const gb2 = add(gift(), 118.4, 0, 1.6); gb2.scale.setScalar(0.7);
const thumb = add(emoji("👍", 0.8), 121.9, 3.05, 0.9);
// ---- render
start((t) => {
  const k = beat(t), s = sec(k), kk = (a, b) => easeIO((t - a) / (b - a));
  // hook: Dad holds book up, then X stamps and he tosses it
  const nb = t - B.nobook;
  pose(dad, { aL: -1.1, aR: -1.1, aLz: 0.25, aRz: -0.25, head: nb > 0 ? 0.1 : -0.1, headY: nb > 0 ? 0.4 * Math.sin(nb * 8) * Math.exp(-nb * 2) : 0 });
  const toss = ease((nb - 0.55) / 0.5); book.position.set(lerp(0.6, -1.4, toss), lerp(1.3, 0.15, toss) + 0.9 * Math.sin(toss * Math.PI), lerp(1.05, -1.6, toss)); book.rotation.set(0.1, -0.25, toss * 3.5);
  sc(bigX, nb > 0 && nb < 0.7 ? back(nb / 0.18) : 0); cob.forEach((c, i) => (c.position.y = 3.6 + 0.05 * Math.sin(t * 3 + i)));
  // gift: lid, phone rises to camera
  const go = t - B.gift - 0.25, lid = gb.userData.lid;
  lid.position.set(go > 0 ? 0.9 * ease(go / 0.45) : 0, 1.08 + (go > 0 ? 1.4 * Math.sin(clamp(go / 0.6) * Math.PI * 0.8) : 0), 0); lid.rotation.z = go > 0 ? -1.6 * ease(go / 0.5) : 0;
  const ru = ease((go - 0.2) / 0.8); gphone.position.set(30, lerp(0.8, 2.45, ru), lerp(0.2, 1.6, ru)); sc(gphone, go > 0.15 ? Math.max(0.3, ru) : 0); gphone.rotation.y = 0.05 * Math.sin(t * 2);
  pose(max1, { aL: -2.6, aR: -2.6, aLz: 0.5, aRz: -0.5, base: 0, jump: go > 0 && go < 1.2 ? Math.abs(Math.sin(go * 8)) * 0.25 : 0 });
  // hard: wrong notes, sweat, Too hard tap, then calm slower play
  playArms(max2, playing(T.keys.filter((e) => e.who === "max"), t), t, k === "slow" ? 8 : 16, 0.3); keyFlash(pi, T.keys.filter((e) => e.who === "max"), t, "#3CB8A3");
  T.wrong.forEach((w, i) => { const a = t - w; xs[i].position.set(60.9, 2.4 + a * 0.3, 0.6); sc(xs[i], a > 0 && a < 0.8 ? back(a / 0.2) * (1 - clamp((a - 0.55) / 0.25)) : 0); });
  sweat.position.set(59.2, 3.1 + 0.05 * Math.sin(t * 5), 0.6); sc(sweat, t > T.wrong[0] && t < B.slow ? 1 : 0);
  happy.position.set(59.2, 3.1 + 0.05 * Math.sin(t * 5), 0.6); sc(happy, t > B.slow + 0.6 && s === "hard" ? back((t - B.slow - 0.6) / 0.3) : 0);
  drawHard(t); sc(hphone, s === "hard" && t > B.tap - 0.75 ? back((t - B.tap + 0.75) / 0.3) : 0);
  const fa = t - B.tap; sc(finger, fa > -0.5 && fa < 0.4 ? 1 : 0); finger.position.set(61.95, 2.12 - (fa > -0.1 ? 0.1 : 0), 0.95);
  if (fa > -0.6 && fa < 0.4) { const u = max2.userData; u.aR.rotation.set(-1.6, 0.6, -0.6); }
  // missed: calendar X, phone waits
  drawCal(t); sc(wphone, t > B.waits ? back((t - B.waits) / 0.3) : 0); sc(zz, k === "missed" ? 1 : 0); zz.position.y = 3.0 + 0.1 * Math.sin(t * 3);
  pose(max3, k === "waits" ? { aR: -1.5, aRz: -0.3, head: 0.1, base: 0 } : { aL: -0.1, aR: -0.1, head: 0.3, headY: 0.2 * Math.sin(t * 2), base: 0 });
  // price + try: Dad thumbs up, Max plays
  playArms(max4, playing(T.keys.filter((e) => e.who === "max2"), t), t, 12, 0.25); keyFlash(pi2, T.keys.filter((e) => e.who === "max2"), t, "#F2C66B");
  pose(dad2, s === "try" ? { aL: -2.9, aLz: 0.2, aR: -0.2, base: 0 } : { aL: -0.4, aR: -0.4, aLz: 0.3, aRz: -0.3, base: 0 });
  thumb.position.set(121.35, 3.15 + 0.06 * Math.sin(t * 6), 0.95); sc(thumb, s === "try" ? back((t - B.try - 0.2) / 0.3) : 0);
  const pk = t - B.price, tag = $("tag"), rows = (t > B.off ? `<span class="row">20% off · till 20 Dec 🎁</span>` : "") + (t > B.mb ? `<span class="row">7-day money-back ✅</span>` : "");
  const html = `<span class="old">€17</span><span class="new">€13.60</span>${rows}`; if (tag.dataset.h !== html) { tag.innerHTML = html; tag.dataset.h = html; }
  tag.style.opacity = (s === "price" ? ease(pk / 0.15) : s === "try" ? 1 - ease((t - B.try) / 0.3) : 0).toFixed(3); tag.style.top = "260px";
  tag.style.transform = `translateX(-50%) scale(${(lerp(1.6, 1, back(pk / 0.3)) * (s === "try" ? lerp(1, 0.6, ease((t - B.try) / 0.3)) : 1)).toFixed(3)}) rotate(${lerp(-8, -2, ease(pk / 0.3)).toFixed(2)}deg)`;
  // cameras
  if (s === "hook") look(v3(lerp(1.4, 1.0, kk(0, B.gift)), 2.4, lerp(6.6, 5.6, kk(0, B.gift))), v3(-0.1, 1.9, -0.6), nb > 0 && nb < 0.3 ? 0.06 : 0, t);
  else if (s === "gift") look(v3(30, lerp(2.6, 2.5, kk(B.gift, B.hard)), lerp(7.5, 5.0, kk(B.gift + 0.6, B.hard))), v3(30, lerp(1.6, 2.4, kk(B.gift, B.gift + 1.4)), 0.4));
  else if (s === "hard") look(v3(lerp(2.4, 2.0, kk(B.hard, B.missed)) + 60.3, 3.2, lerp(6.4, 6.0, kk(B.hard, B.missed))), v3(60.6, 2.0, -0.5), t > T.wrong[0] && t < T.wrong[1] + 0.3 ? 0.03 : 0, t);
  else if (s === "missed") look(v3(90, 2.8, lerp(8.0, 7.4, kk(B.missed, B.price))), v3(90, 2.6, -1));
  else look(v3(lerp(120.6, 120.3, kk(B.price, DUR)), 2.9, lerp(8.4, 7.6, kk(B.price, DUR))), v3(120.3, 1.9, -0.4));
  const CH = { hook: "BUYING A <b class='gold'>PIANO GIFT?</b> 🎁", gift: "IT TELLS THEM <b>WHAT TO PRACTISE</b>", hard: "TOO HARD? <b>5% SLOWER</b> 🐢", missed: "MISSED A DAY? <b>IT WAITS</b> ⏸️", price: "", try: "<b class='gold'>DAY 1 FREE</b>, NO CARD" };
  chip(t, CH[s], B[{ hook: "hook", gift: "gift", hard: "hard", missed: "missed", price: "price", try: "try" }[s]]); caption(t, s === "price" ? 1460 : s === "gift" ? 1560 : 1330);
  const uk = ease((t - B.try - 0.4) / 0.35); $("pill").style.opacity = uk; $("pill").style.transform = `translateX(-50%) translateY(${lerp(40, 0, uk).toFixed(1)}px)`;
  flash(t, [B.gift, B.hard, B.missed, B.price, B.try]);
});
