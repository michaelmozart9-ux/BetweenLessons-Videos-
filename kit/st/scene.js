// AWARENESS ad: Max stuck on Moonlight for months (calendar flipping, wrong notes) -> types the piece -> climbs a 6-step staircase of weekly milestones -> tempo dial 40% rising -> 100% full speed -> Day 1 free.
import { THREE, T, B, DUR, $, clamp, lerp, ease, easeIO, back, pop, v3, M, box, add, label, emoji, sc, canvasPlane, person, pose, playArms, piano, keyFlash, playing, room, phone, rr, caption, chip, flash, look, start } from "../ck/ck.js";
const ORDER = ["stuck", "type", "weeks", "tempo", "full", "end"];
const beat = (t) => { let b = "stuck"; for (const k of ORDER) if (t >= B[k] - 0.01) b = k; return b; };
const MAX = ["#E2533A", "#E0A47A", "#3A2A1C"];
// x=0 practice room
room(0, "#CFE0F5"); const pi = piano(0, -1.2); const max = add(person(...MAX), 0, 0.25, 0.4); max.rotation.y = Math.PI;
const cal = canvasPlane(1.7, 1.5, 400, 352); add(cal.mesh, -2.1, 3.7, -3.75);
const MONTHS = ["SEP", "OCT", "NOV", "DEC"];
const xs = [0, 1, 2].map(() => add(emoji("❌", 0.55), 0, -5, 0)); const sad = add(emoji("😩", 0.75), 0, -5, 0); const web = add(emoji("🕸️", 0.6), 1.15, 1.85, -0.5);
// tempo dial
const dial = canvasPlane(1.9, 1.9, 520, 520); add(dial.mesh, 0.75, 3.9, -0.6);
const fireE = add(emoji("🔥", 0.8), 0, -5, 0); const conf = Array.from({ length: 16 }, (_, i) => add(emoji(["🎉", "✨", "🎵"][i % 3], 0.45), 0, -5, 0));
// x=60 phone typing
room(60, "#DCE8E0"); const ph = add(phone(1.5), 60, 2.4, 0); const finger = add(box(0.11, 0.34, 0.11, "#E0A47A", 0.05), 60, 1.6, 0.3);
const PIECE = "Moonlight Sonata";
// x=30 staircase of 6 weeks
room(30, "#F5DCC8"); const COLS = ["#E0A84B", "#3CB8A3", "#F08A4B", "#4E6EC4", "#C4508A", "#F2C66B"];
const steps = COLS.map((c, i) => { const h = 0.3 + i * 0.36, g = new THREE.Group(); add(box(0.6, h, 0.9, c, 0.05), 0, h / 2, 0, g); add(label(`W${i + 1}`, 0.55, 0.3, { w: 192, h: 96, font: "900 70px Inter", fg: "#FFFFFF" }), 0, h - 0.25, 0.56, g); add(g, 30 - 1.55 + i * 0.62, 0, -0.4); g.userData.h = h; return g; });
const flags = steps.map((s, i) => add(emoji("🚩", 0.35), 30 - 1.55 + i * 0.62 + 0.18, s.userData.h + 0.25, -0.3));
const climber = add(person(...MAX, { s: 0.45 }), 30 - 2.2, 0, 0.0);
const trophy = add(emoji("🏆", 0.6), 30 + 1.55, 3.4, -0.3);
// x=90 end
room(90, "#E6D8EE"); const max2 = add(person(...MAX), 90, 0, 0.6); const ephone = add(phone(0.42), 90.78, 2.05, 0.9);
ephone.userData.scr.draw("e", (g, w, h) => { g.fillStyle = "#14110E"; g.fillRect(0, 0, w, h); g.textAlign = "center"; g.fillStyle = "#E0A84B"; g.font = "900 60px Inter"; g.fillText("DAY 1", w / 2, 420); g.fillStyle = "#F5EEDC"; g.font = "900 110px Inter"; g.fillText("FREE", w / 2, 560); });
start((t) => {
  const k = beat(t), kk = (a, b) => easeIO((t - a) / (b - a));
  // stuck: calendar months flip fast, wrong notes
  const mi = Math.min(3, Math.floor(t / 0.75)); cal.draw("m" + mi, (g, w, h) => { rr(g, 0, 0, w, h, 26, "#FFFFFF"); rr(g, 0, 0, w, 90, 26, "#C8323C"); g.fillRect(0, 50, w, 40); g.fillStyle = "#FFF"; g.font = "900 56px Inter"; g.textAlign = "center"; g.fillText(MONTHS[mi], w / 2, 70); g.fillStyle = "#3B2F25"; g.font = "900 120px Inter"; g.fillText(["1", "2", "3", "4"][mi], w / 2, 240); g.font = "800 40px Inter"; g.fillText(mi ? "months stuck" : "month stuck", w / 2, 310); });
  cal.mesh.visible = k === "stuck"; cal.mesh.rotation.x = k === "stuck" ? 0.25 * Math.max(0, Math.sin((t % 0.75) / 0.75 * Math.PI)) : 0;
  const ev = T.keys.filter((e) => e.who === "max");
  playArms(max, playing(ev, t, 0.2), t, k === "full" ? 24 : k === "tempo" ? 10 + (t - B.tempo) * 3 : 9, k === "full" ? 0.35 : 0.2); keyFlash(pi, ev, t, k === "full" ? "#F08A4B" : "#3CB8A3");
  T.wrong.forEach((w, i) => { if (i < 3) { const a = t - w; xs[i].position.set(0.9 + 0.3 * i, 2.5 + a * 0.4, 0.6); sc(xs[i], a > 0 && a < 0.7 ? back(a / 0.2) * (1 - clamp((a - 0.45) / 0.25)) : 0); } });
  sad.position.set(-0.9, 3.15 + 0.05 * Math.sin(t * 4), 0.5); sc(sad, k === "stuck" && t > 0.8 ? back((t - 0.8) / 0.3) : 0); sc(web, k === "stuck" ? 1 : 0);
  // tempo dial 40 -> 100
  const pct = k === "tempo" ? (t < B.tempo + 1.25 ? 40 : t < B.tempo + 2.5 ? 60 : 80) : 100, showDial = k === "tempo" || k === "full";
  dial.draw("d" + pct, (g, w, h) => { const cx = w / 2, cy = h / 2 + 40, r = 210; g.lineCap = "round"; g.lineWidth = 46; g.strokeStyle = "#2A2420"; g.beginPath(); g.arc(cx, cy, r, Math.PI, 2 * Math.PI); g.stroke();
    g.strokeStyle = pct >= 100 ? "#F08A4B" : "#3CB8A3"; g.beginPath(); g.arc(cx, cy, r, Math.PI, Math.PI + Math.PI * pct / 100); g.stroke();
    g.fillStyle = "#14110E"; g.font = "900 150px Inter"; g.textAlign = "center"; g.fillText(pct + "%", cx, cy + 10); g.font = "800 40px Inter"; g.fillStyle = "#5A4C40"; g.fillText("TEMPO TARGET", cx, cy + 75); });
  sc(dial.mesh, showDial ? back((t - B.tempo) / 0.3) * (k === "full" ? 1 + 0.06 * Math.sin(t * 18) : 1) : 0);
  fireE.position.set(2.5, 4.8 + 0.1 * Math.sin(t * 9), -0.4); sc(fireE, k === "full" ? back((t - B.full) / 0.3) : 0);
  conf.forEach((c, i) => { const a = t - B.full - 0.1 - (i % 6) * 0.1, an = i * 2.3; c.position.set(Math.cos(an) * (0.5 + a * 2), 2.2 + a * 3 - a * a * 2.2, 0.6 + Math.sin(an) * 0.5); sc(c, k === "full" && a > 0 && a < 1.3 ? 1 - a / 1.3 : 0); });
  // phone typing
  const a = t - B.type, n = clamp(Math.floor((a - 0.1) / 0.06), 0, PIECE.length), pressed = a > 1.2;
  ph.userData.scr.draw(n + ":" + pressed + ":" + (Math.floor(t * 3) % 2), (g, w, h) => { g.fillStyle = "#14110E"; g.fillRect(0, 0, w, h); g.fillStyle = "#E0A84B"; g.font = "800 38px Inter"; g.textAlign = "center"; g.fillText("Between Lessons", w / 2, 110);
    g.fillStyle = "#F5EEDC"; g.font = "900 56px Inter"; g.fillText("What are you", w / 2, 260); g.fillText("learning?", w / 2, 330); rr(g, 40, 400, w - 80, 120, 26, "#2A2420"); g.strokeStyle = "#E0A84B"; g.lineWidth = 5; g.beginPath(); g.roundRect(40, 400, w - 80, 120, 26); g.stroke();
    g.textAlign = "left"; g.fillStyle = "#FFFFFF"; g.font = "800 50px Inter"; g.fillText(PIECE.slice(0, n) + (Math.floor(t * 3) % 2 ? "|" : ""), 64, 478);
    rr(g, 40, 620, w - 80, 130, 65, pressed ? "#F2C66B" : n >= PIECE.length ? "#E0A84B" : "#4A4038"); g.textAlign = "center"; g.fillStyle = "#14110E"; g.font = "900 50px Inter"; g.fillText("Make my plan →", w / 2, 702); });
  finger.position.set(60 + (a > 1.0 ? 0 : 0.45 + 0.12 * Math.sin(a * 23)), a > 1.0 ? 1.58 : 2.48 + 0.06 * Math.abs(Math.sin(a * 35)), 0.3);
  // staircase: steps pop, climber hops one step per 0.45 s
  steps.forEach((s, i) => sc(s, pop(t, B.weeks + 0.05 + i * 0.12, 0.3))); flags.forEach((f, i) => sc(f, t > B.weeks + 0.4 + i * 0.45 ? back((t - B.weeks - 0.4 - i * 0.45) / 0.25) : 0));
  const sp = (t - B.weeks - 0.4) / 0.45, si = clamp(Math.floor(sp), -1, 5), fr = sp - Math.floor(sp);
  const xOf = (i) => (i < 0 ? 30 - 2.2 : 30 - 1.55 + i * 0.62), yOf = (i) => (i < 0 ? 0 : steps[i].userData.h), zOf = (i) => (i < 0 ? 0 : -0.4);
  if (sp < 0) climber.position.set(xOf(-1), 0, 0); else if (sp >= 6) climber.position.set(xOf(5), yOf(5), -0.4);
  else { const from = si - 1, to = si, u = ease(fr / 0.7); climber.position.set(lerp(xOf(from), xOf(to), u), lerp(yOf(from), yOf(to), u) + 0.45 * Math.sin(clamp(fr / 0.7) * Math.PI), lerp(zOf(from), zOf(to), u)); }
  pose(climber, { aL: -2.6, aR: -2.6, aLz: 0.4, aRz: -0.4 }); climber.rotation.y = 0.3; sc(trophy, sp > 5.6 ? back((sp - 5.6) / 0.6) : 0);
  // end
  pose(max2, { aR: -1.3, aL: -2.8, aLz: 0.6 + 0.35 * Math.sin(t * 9), base: 0 });
  // cameras
  if (k === "stuck") look(v3(lerp(2.4, 2.0, kk(0, B.type)), 3.0, lerp(7.0, 6.4, kk(0, B.type))), v3(-0.4, 2.3, -1.2));
  else if (k === "type") look(v3(60, 2.2, lerp(5.6, 5.0, kk(B.type, B.weeks))), v3(60, 2.1, 0));
  else if (k === "weeks") look(v3(30, 2.4, lerp(8.4, 7.8, kk(B.weeks, B.tempo))), v3(30, 1.6, -0.4));
  else if (k === "tempo" || k === "full") look(v3(lerp(2.6, 2.0, kk(B.tempo, B.end)), 3.5, lerp(7.4, 6.6, kk(B.tempo, B.end))), v3(0.4, 2.7, -0.8), k === "full" ? 0.03 : 0, t);
  else look(v3(90.2, 2.3, lerp(6.8, 6.2, kk(B.end, DUR))), v3(90.2, 1.85, 0));
  const CH = { stuck: "STUCK FOR <b class='hot'>MONTHS?</b> 😩", type: "TYPE IN <b>YOUR PIECE</b> ⌨️", weeks: "<b>6 WEEKS</b> · 1 MILESTONE A WEEK", tempo: "TEMPO GOES UP <b>BIT BY BIT</b>", full: "<b class='hot'>FULL SPEED</b> 🔥", end: "" };
  chip(t, CH[k], B[k]); caption(t, k === "type" ? 1480 : 1330);
  const uk = ease((t - B.end - 0.3) / 0.35); $("pill").style.opacity = uk; $("pill").style.transform = `translateX(-50%) translateY(${lerp(40, 0, uk).toFixed(1)}px)`;
  flash(t, [B.type, B.weeks, B.tempo, B.full, B.end]);
});
