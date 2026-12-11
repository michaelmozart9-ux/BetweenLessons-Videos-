// AWARENESS ad cartoon. Every beat acts out the voiceover line: confused Zoe -> types piece on phone -> 6 week blocks -> warm-up / main work / run-through -> gift opens with the 3 bundle items + price -> Day 1 free.
import { THREE, T, B, DUR, $, clamp, lerp, ease, easeIO, back, pop, win, v3, scene, camera, M, box, add, label, emoji, sc, canvasPlane, imagePlane, person, pose, playArms, piano, keyFlash, playing, room, gift, phone, rr, caption, chip, flash, look, start } from "../ck/ck.js";
const ORDER = ["hook", "type", "plan", "warm", "main", "run", "sale", "price", "end"];
const beat = (t) => { let b = "hook"; for (const k of ORDER) if (t >= B[k] - 0.01) b = k; return b; };
// ---- room x=0: Zoe at the piano
room(0, "#D5EDD8"); const pi = piano(0, -1.2);
const zoe = add(person("#3CB8A3", "#C68A5E", "#1C1410", { long: true }), 0, 0.25, 0.4);
const qs = [0, 1, 2].map(() => add(emoji("❓", 0.7), 0, 3, 0.9));
const music = canvasPlane(0.95, 0.65, 256, 176); add(music.mesh, 0, 1.96, 0.28, pi.g); music.mesh.rotation.x = -0.25;
music.draw("m", (g, w, h) => { g.fillStyle = "#FFF"; g.fillRect(0, 0, w, h); g.strokeStyle = "#333"; g.lineWidth = 2; for (let s = 0; s < 2; s++) for (let i = 0; i < 5; i++) { const y = 30 + s * 80 + i * 10; g.beginPath(); g.moveTo(10, y); g.lineTo(w - 10, y); g.stroke(); } g.fillStyle = "#111"; for (let i = 0; i < 14; i++) { g.beginPath(); g.ellipse(22 + i * 16, 30 + ((i * 37) % 40) + (i > 6 ? 80 : 0) - (i > 6 ? 70 : 0), 6, 4.5, -0.4, 0, 7); g.fill(); } });
// three step boards above the piano
const STEPS = [["Warm-up", "#E0A84B"], ["Main work", "#3CB8A3"], ["Run-through", "#F08A4B"]];
const boards = STEPS.map(([s, c], i) => { const on = label(s, 1.9, 0.62, { w: 420, h: 136, font: "900 62px Inter", fg: "#FFFFFF", bg: c }), off = label(s, 1.9, 0.62, { w: 420, h: 136, font: "900 62px Inter", fg: "#9A8C7C", bg: "#2A2420" });
  const g = new THREE.Group(); g.add(on, off); add(g, 0, 3.75, -0.6); return { g, on, off }; });
const turtle = emoji("🐢 ", 0.7), fire = emoji("✅", 0.7), stretch = emoji("🙌", 0.7);
add(turtle, 1.5, 2.7, 0.2); add(fire, 1.5, 2.7, 0.2); add(stretch, 1.5, 2.7, 0.2);
// ---- phone close-up x=60
room(60, "#DCE8E0"); const ph = add(phone(1.5), 60, 2.4, 0); const finger = add(box(0.11, 0.34, 0.11, "#C68A5E", 0.05), 60, 1.6, 0.45);
const PIECE = "Für Elise";
function drawPhone(t) {
  const a = t - B.type, n = clamp(Math.floor((a - 0.15) / 0.09), 0, PIECE.length), pressed = a > 1.05;
  ph.userData.scr.draw(n + ":" + pressed + ":" + Math.floor(t * 2) % 2, (g, w, h) => {
    g.fillStyle = "#14110E"; g.fillRect(0, 0, w, h);
    g.fillStyle = "#E0A84B"; g.font = "800 38px Inter"; g.textAlign = "center"; g.fillText("Between Lessons", w / 2, 110);
    g.fillStyle = "#F5EEDC"; g.font = "900 56px Inter"; g.fillText("What are you", w / 2, 260); g.fillText("learning?", w / 2, 330);
    rr(g, 40, 400, w - 80, 120, 26, "#2A2420"); g.strokeStyle = "#E0A84B"; g.lineWidth = 5; g.beginPath(); g.roundRect(40, 400, w - 80, 120, 26); g.stroke();
    g.textAlign = "left"; g.fillStyle = "#FFFFFF"; g.font = "800 56px Inter"; const s = PIECE.slice(0, n); g.fillText(s + (Math.floor(t * 3) % 2 ? "|" : ""), 70, 480);
    rr(g, 40, 620, w - 80, 130, 65, pressed ? "#F2C66B" : n >= PIECE.length ? "#E0A84B" : "#4A4038");
    g.textAlign = "center"; g.fillStyle = "#14110E"; g.font = "900 50px Inter"; g.fillText("Make my plan →", w / 2, 702);
    g.fillStyle = "#B9A78E"; g.font = "700 34px Inter"; g.fillText("Day 1 free, no card", w / 2, 840);
  });
}
// ---- plan x=30: six week blocks pop above Zoe
room(30, "#F5DCC8"); const zoe2 = add(person("#3CB8A3", "#C68A5E", "#1C1410", { long: true }), 30, 0, 0.6);
const weeks = Array.from({ length: 6 }, (_, i) => { const g = new THREE.Group(); add(box(1.05, 0.8, 0.4, ["#E0A84B", "#3CB8A3", "#F08A4B", "#4E6EC4", "#C4508A", "#F2C66B"][i], 0.08), 0, 0, 0, g);
  add(label(`Week ${i + 1}`, 0.95, 0.4, { w: 256, h: 108, font: "900 58px Inter", fg: "#FFFFFF" }), 0, 0, 0.21, g); add(g, 30 + (i % 3 - 1) * 1.2, 4.55 - Math.floor(i / 3) * 0.95, 0.4); return g; });
const flag = add(emoji("🏁", 0.6), 31.55, 3.25, 0.7);
const endPhone = add(phone(0.42), 30.78, 2.05, 0.9);
// ---- sale x=90: gift opens, bundle items fly out
room(90, "#F0D4D4"); const gb = add(gift(), 90, 0, 0.4); const zoe3 = add(person("#3CB8A3", "#C68A5E", "#1C1410", { long: true }), 91.7, 0, -0.9); zoe3.rotation.y = -0.4;
const items = [add(phone(0.62), 90, 1, 0.4), add(imagePlane("../ck/christmas-wall-chart-preview.png", 1.15, 1.62), 90, 1, 0.4), add(imagePlane("../ck/christmas-cheat-sheet-preview.png", 1.15, 1.62), 90, 1, 0.4)];
items[0].userData.scr.draw("p", (g, w, h) => { g.fillStyle = "#14110E"; g.fillRect(0, 0, w, h); g.fillStyle = "#E0A84B"; g.font = "800 40px Inter"; g.textAlign = "center"; g.fillText("WEEK 1 · DAY 1", w / 2, 150); g.fillStyle = "#F5EEDC"; g.font = "900 64px Inter"; g.fillText("Für Elise", w / 2, 250);
  ["Warm-up", "Main work", "Run-through"].forEach((s, i) => { rr(g, 40, 330 + i * 140, w - 80, 110, 24, "#2A2420"); g.fillStyle = "#F5EEDC"; g.font = "800 46px Inter"; g.fillText(s, w / 2, 400 + i * 140); }); g.fillStyle = "#F2C66B"; g.font = "900 110px Inter"; g.fillText("40%", w / 2, 900); });
const ITEM_X = [-0.95, 0, 0.95], ITEM_Y = [2.15, 2.35, 2.15];
const sparkle = Array.from({ length: 14 }, (_, i) => add(emoji("✨", 0.4), 90, -5, 0));
// ---- render
start((t) => {
  const k = beat(t);
  // hook: confused Zoe turned to camera, scratching head, ❓ pop
  zoe.rotation.y = k === "hook" ? 0.55 : Math.PI;
  if (k === "hook") { pose(zoe, { aR: -2.6 + 0.25 * Math.sin(t * 14), aRz: -0.3, aL: -0.2, head: 0.1, headY: 0.25 * Math.sin(t * 3) }); }
  else if (k === "warm") { const s = Math.sin((t - B.warm) * 7); pose(zoe, { aL: -2.8, aR: -2.8, aLz: 0.5 + 0.3 * s, aRz: -0.5 - 0.3 * s, head: -0.15 }); }
  else playArms(zoe, playing(T.keys, t), t, k === "run" ? 22 : 9, k === "run" ? 0.35 : 0.2);
  qs.forEach((q, i) => { const a = t - 0.15 - i * 0.28; q.position.set(-0.5 + i * 0.55, 3.0 + 0.15 * Math.sin(t * 4 + i) + i * 0.15, 0.9); sc(q, k === "hook" ? back(a / 0.3) : 0); });
  keyFlash(pi, T.keys, t, k === "main" ? "#3CB8A3" : "#F08A4B");
  const si = { warm: 0, main: 1, run: 2 }[k];
  boards.forEach((b, i) => { const on = si === i; b.on.visible = true; b.off.visible = false; sc(b.g, on ? 1.15 * back((t - B[k]) / 0.3) : 0); });
  sc(stretch, k === "warm" ? back((t - B.warm - 0.2) / 0.3) : 0); sc(turtle, k === "main" ? back((t - B.main - 0.2) / 0.3) : 0); sc(fire, k === "run" && t > B.sale - 0.55 ? back((t - B.sale + 0.55) / 0.25) : 0);
  // phone typing
  drawPhone(t); const a = t - B.type, typing = a > 0.1 && a < 1.0, pressing = a > 0.95 && a < 1.2;
  finger.position.set(60 + (pressing || a > 1.2 ? 0 : 0.45 + 0.12 * Math.sin(a * 23)), (a > 0.9 ? 1.58 : 2.48) + (typing ? 0.06 * Math.abs(Math.sin(a * 35)) : 0), 0.3);
  // plan: week blocks pop one by one, Zoe arms up
  weeks.forEach((w, i) => sc(w, k === "end" ? 0 : pop(t, B.plan + 0.15 + i * 0.27, 0.3)));
  sc(flag, k === "plan" ? pop(t, B.plan + 1.85, 0.3) : 0);
  const pj = Math.max(0, Math.sin(clamp((t - B.plan - 1.7) / 0.35) * Math.PI)) * 0.35;
  if (k === "plan") pose(zoe2, { aL: -2.7, aR: -2.7, aLz: 0.4, aRz: -0.4, head: -0.25, jump: pj, base: 0 });
  else { const w = k === "end" ? Math.sin(t * 9) : 0; pose(zoe2, { aR: -1.3, aL: -2.8 + 0.0, aLz: 0.6 + 0.35 * w, base: 0, jump: 0 }); }
  sc(endPhone, k === "end" ? 1 : 0); endPhone.rotation.y = -0.2; endPhone.userData.scr.draw("e", (g, w, h) => { g.fillStyle = "#14110E"; g.fillRect(0, 0, w, h); g.fillStyle = "#E0A84B"; g.font = "900 60px Inter"; g.textAlign = "center"; g.fillText("DAY 1", w / 2, 420); g.fillStyle = "#F5EEDC"; g.font = "900 110px Inter"; g.fillText("FREE", w / 2, 560); });
  // sale: lid flies, items rise and fan out
  const o = t - B.sale - 0.35, lid = gb.userData.lid;
  lid.position.set(o > 0 ? 0.9 * ease(o / 0.5) : 0, 1.08 + (o > 0 ? 1.6 * Math.sin(clamp(o / 0.7) * Math.PI * 0.8) : 0), 0); lid.rotation.z = o > 0 ? -1.6 * ease(o / 0.6) : 0;
  gb.position.y = o < 0 && k === "sale" ? 0.06 * Math.abs(Math.sin(t * 30)) : 0;
  items.forEach((it, i) => { const u = ease((o - 0.15 - i * 0.18) / 0.55); it.position.set(90 + ITEM_X[i] * u, lerp(0.7, ITEM_Y[i], u) + 0.06 * Math.sin(t * 3 + i), lerp(0.4, 0.8, u)); it.rotation.y = lerp(0, [0.25, 0, -0.25][i], u); sc(it, o > 0.1 + i * 0.18 ? Math.max(0.2, u) * 0.72 : 0); });
  sparkle.forEach((s, i) => { const a2 = o - 0.1 - (i % 5) * 0.08, an = i * 2.4; s.position.set(90 + Math.cos(an) * (0.4 + a2 * 2.2), 1.3 + a2 * 2.6 - a2 * a2 * 2, 0.6 + Math.sin(an) * 0.6); sc(s, a2 > 0 && a2 < 1 ? 1 - a2 : 0); });
  pose(zoe3, { aL: -2.8, aR: -2.8, aLz: 0.5, aRz: -0.5, base: 0, jump: o > 0 ? Math.abs(Math.sin(o * 7)) * 0.3 : 0 });
  // price tag (DOM): €17 crossed -> €13.60, then the rows
  const pk = t - B.price, tag = $("tag");
  tag.innerHTML = `<span class="old">€17</span><span class="new">€13.60</span><span class="row">20% off · till 20 Dec 🎁</span>`;
  tag.style.opacity = (k === "price" ? ease(pk / 0.2) : 0).toFixed(3); tag.style.transform = `translateX(-50%) scale(${lerp(1.5, 1, back(pk / 0.35)).toFixed(3)})`; tag.style.top = "190px";
  // cameras
  const kk = (a, b) => easeIO((t - a) / (b - a));
  if (k === "hook") look(v3(2.2, 2.7, 6.2 - 0.7 * kk(0, B.type)), v3(0, 1.9, -0.2));
  else if (k === "type") look(v3(60, 2.2, lerp(5.6, 5.0, kk(B.type, B.plan))), v3(60, 2.1, 0));
  else if (k === "plan") look(v3(30, 3.0, lerp(8.6, 8.0, kk(B.plan, B.warm))), v3(30, 2.75, 0));
  else if (k === "warm" || k === "main" || k === "run") look(v3(lerp(3.0, 2.2, kk(B.warm, B.sale)), 3.3, lerp(6.3, 5.6, kk(B.warm, B.sale))), v3(0, 2.2, -0.8), k === "run" ? 0.03 : 0, t);
  else if (k === "sale" || k === "price") look(v3(90, 2.7, lerp(7.6, 8.4, kk(B.sale, B.end))), v3(90, 2.0, 0));
  else look(v3(30.2, 2.3, lerp(6.8, 6.2, kk(B.end, DUR))), v3(30.2, 1.85, 0));
  const CH = { hook: "", type: "TYPE IN <b>YOUR PIECE</b> ⌨️", plan: "YOUR <b>6-WEEK PLAN</b> 📅", warm: "EVERY <b>DAY</b>", main: "EVERY <b>DAY</b>", run: "EVERY <b>DAY</b>", sale: "<b class='gold'>CHRISTMAS BUNDLE</b> 🎁", price: "", end: "" };
  chip(t, CH[k], B[k]); caption(t, k === "type" ? 1480 : k === "sale" || k === "price" ? 1430 : 1330);
  const uk = ease((t - B.end - 0.3) / 0.35); $("pill").style.opacity = uk; $("pill").style.transform = `translateX(-50%) translateY(${lerp(40, 0, uk).toFixed(1)}px)`;
  flash(t, [B.type, B.plan, B.warm, B.sale, B.end]);
});
