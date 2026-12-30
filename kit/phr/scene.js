// Pat your head, rub your tummy to Auld Lang Syne: two hand panels (PAT / RUB), switches, countdown 8 -> 1, fireworks, plan card in level 4.
import { setup, text, rrect, ctx, W, H, clamp, ease, back } from "../bl/bl.js";
import { pitch } from "../pitch/pitch.js";
import { fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const NAVY = "#12233f", OR = "#ff7a1a", BL = "#2f7bff", PINK = "#ff3d7f", GOLD = "#ffc93c", N = T.levels.length, B = T.beat;
function stage(t, hot) {
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, hot ? "#ff4f8b" : "#ffb03a"); g.addColorStop(0.5, hot ? "#7b4dff" : "#ff7ac8"); g.addColorStop(1, "#5fd3ff");
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.translate(W / 2, 780); ctx.rotate(-t * 0.08); ctx.fillStyle = "rgba(255,255,255,.12)";
  for (let i = 0; i < 12; i++) { ctx.rotate(Math.PI / 6); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(1500, -170); ctx.lineTo(1500, 170); ctx.fill(); } ctx.restore();
}
function out(s, x, y, size, fill = "#fff", stroke = NAVY, lw = 16) {
  ctx.save(); ctx.font = `900 ${size}px Inter, "Noto Color Emoji"`; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineJoin = "round";
  s.split("\n").forEach((l, i, a) => { const yy = y + (i - (a.length - 1) / 2) * size * 1.15; ctx.lineWidth = lw; ctx.strokeStyle = stroke; ctx.strokeText(l, x, yy); ctx.fillStyle = fill; ctx.fillText(l, x, yy); });
  ctx.restore();
}
const rnd = (i) => { const x = Math.sin(i * 12.9898 + 78.233) * 43758.5453; return x - Math.floor(x); };
function fireworks(t0, t) {
  for (let k = 0; k < 6; k++) { const st = t0 + k * .22, a = t - st; if (a < 0 || a > 1.4) continue;
    const cx = 160 + rnd(k) * 760, cy = 520 + rnd(k + 9) * 500, col = ["#fff36b", "#ff5fa2", "#6bf2ff", "#9dff6b", "#ffffff", "#ffb13b"][k];
    ctx.save(); ctx.globalAlpha = clamp(1.3 - a, 0, 1); ctx.fillStyle = col;
    for (let j = 0; j < 22; j++) { const an = j / 22 * 6.283, r = 230 * ease(a / .9); ctx.beginPath(); ctx.arc(cx + Math.cos(an) * r, cy + Math.sin(an) * r + a * a * 60, 9 * (1 - a / 1.6), 0, 7); ctx.fill(); }
    ctx.restore(); }
}
function panel(x, side, job, t, b0, last, hot) {
  const w = 470, y = 500, h = 520, pat = job === "PAT", rub = job === "RUB";
  rrect(x, y, w, h, 44, pat ? OR : rub ? BL : "rgba(255,255,255,.45)"); rrect(x, y, w, h, 44, null, 1, NAVY);
  text(side === "L" ? "LEFT hand" : "RIGHT hand", x + w / 2, y + 52, { size: 36, weight: 900, color: pat || rub ? "#fff" : NAVY });
  const cx = x + w / 2, cy = y + 290;
  if (pat) { const ph = ((t - b0) / B) % 1, d = ph < .18 ? ph / .18 : 1 - (ph - .18) / .82, yy = cy - 45 + 100 * (ph < .18 ? ph / .18 : Math.max(0, 1 - (ph - .18) / .3));
    ctx.save(); ctx.fillStyle = "rgba(255,255,255,.35)"; ctx.beginPath(); ctx.ellipse(cx, cy + 90, 150, 26, 0, 0, 7); ctx.fill(); ctx.restore();
    text("✋", cx, yy, { size: 170, weight: 900 }); text("PAT your head", cx, y + h - 60, { size: 46, weight: 900, color: "#fff" }); }
  else if (rub) { const an = (t - b0) / (2 * B) * 6.283; ctx.save(); ctx.strokeStyle = "rgba(255,255,255,.55)"; ctx.lineWidth = 10; ctx.setLineDash([22, 18]); ctx.beginPath(); ctx.arc(cx, cy, 120, 0, 7); ctx.stroke(); ctx.restore();
    text("✋", cx + Math.cos(an) * 120, cy + Math.sin(an) * 120, { size: 130, weight: 900 }); text("RUB your tummy 🔄", cx, y + h - 60, { size: 42, weight: 900, color: "#fff" }); }
  else { text("😌", cx, cy, { size: 140, weight: 900, alpha: .8 }); text("rest", cx, y + h - 60, { size: 46, weight: 900, color: NAVY, alpha: .7 }); }
}
window.render = (t) => {
  const peek = t < T.peek - 1e-6; let r = 0; while (r < N - 1 && t >= T.levels[r + 1].st - 1e-6) r++;
  if (peek) r = N - 1;
  const L = T.levels[r], done = t >= T.end, lvl = done ? 3 : peek ? 3 : r;
  stage(t, (r === 3 && !done) || peek);
  const ev = peek ? T.peekev : L.ev, mel = done ? T.fin : peek ? T.peekmel : L.mel;
  const acc = ev.map((e) => e.t), downs = acc.filter((_, j) => j % 4 === 0);
  fxBegin(t, done ? 0 : lvl, acc, downs);
  out("pat your head, rub your tummy", W / 2, 165, 60);
  out("to Auld Lang Syne 🎆 make it to midnight?", W / 2, 258, 44, "#fff", NAVY, 12);
  const b0 = peek ? 0 : L.b0;
  let cur = null; ev.forEach((e) => { if (t >= e.t - 1e-3) cur = e; });
  const cp = !peek && t - L.st < 0.25 ? back((t - L.st) / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 390); ctx.scale(cp, cp);
  rrect(-480, -52, 960, 104, 52, r === 3 || peek ? PINK : NAVY);
  text(peek ? "level 4 👀 wait for it" : done ? "HAPPY 2027 🎆" : `${r + 1}/4 · ${L.lab}`, 0, 2, { size: 38, weight: 900, color: "#fff" }); ctx.restore();
  if (!done) {
    const who = cur ? cur.who : "L";
    const jobL = who === "L" ? "PAT" : (L.rub ? "RUB" : "rest"), jobR = who === "L" ? (L.rub ? "RUB" : "rest") : "PAT";
    panel(50, "L", jobL, t, b0, r === 3, r === 3); panel(560, "R", jobR, t, b0, r === 3, r === 3);
    if (cur && cur.sw && t - cur.t < .4) { const a = Math.min(1, 1.6 * (1 - (t - cur.t) / .4)); ctx.save(); ctx.globalAlpha = a; ctx.translate(W / 2, 760); ctx.scale(1 + .3 * (1 - a), 1 + .3 * (1 - a)); rrect(-330, -75, 660, 150, 75, NAVY); out("SWITCH! 🔁", 0, 0, 96, GOLD, NAVY, 18); ctx.restore(); }
    // beat dots
    rrect(50, 1045, W - 100, 110, 40, "rgba(18,35,63,.82)");
    ev.forEach((e, k) => { const x = 130 + k * 117, on = t >= e.t - 1e-3, now = cur === e;
      ctx.beginPath(); ctx.arc(x, 1100, now ? 34 : 24, 0, 7); ctx.fillStyle = now ? (e.who === "L" ? OR : BL) : on ? "rgba(255,255,255,.55)" : "rgba(255,255,255,.2)"; ctx.fill();
      if (e.sw) text("🔁", x, 1100, { size: 30, weight: 900 }); });
  } else {
    fireworks(T.end, t); out("HAPPY\n2027 🎆", W / 2, 760, 150, GOLD, NAVY, 24);
  }
  const last = r === 3 && !peek && !done;
  if ((last || peek) && cur && cur.cd) { const a = (t - cur.t) / B, s = 1 + .35 * Math.exp(-a * 6); ctx.save(); ctx.translate(250, 1300); ctx.scale(s, s); out(`${cur.cd}`, 0, 0, 190, GOLD, NAVY, 22); ctx.restore(); }
  if (!done && !last && !peek) out("do it with me 👆\nwhich level broke you? 1–4 👇", W / 2, 1270, 44, "#fff", NAVY, 12);
  if (done) out("made it to midnight? comment 1–4 👇", W / 2, 1230, 46, "#fff", NAVY, 12);
  const notes = mel.map((e) => ({ t: e.t, m: e.m, d: e.d }));
  const xOf = keyboard(t, notes, 1520, done ? 3 : lvl, { lo: 41, hi: 79, h: 240, x0: 40, x1: W - 40 });
  pulses(t, lvl, notes.filter((n) => t - n.t >= 0 && t - n.t < 0.5), xOf, 1500);
  if (!done) sparks(t, lvl, ev.filter((e) => e.t <= t).slice(-2).map((e) => [e.t, e.who === "L" ? 285 : 795, 760]));
  fxEnd(t, done ? 0 : lvl, downs);
  const ap = last ? ease((t - L.st - 0.4) / 0.4) : 0;
  if (ap > 0) { const x = W - 40 - 600 + (1 - ap) * 640, yy = 1200; ctx.save(); ctx.globalAlpha = ap;
    rrect(x, yy, 600, 230, 30, "#fffdf6", ap); rrect(x, yy, 600, 230, 30, null, ap, NAVY);
    text("your plan · hands together", x + 28, yy + 40, { size: 26, weight: 900, color: "#b07a1c", align: "left", alpha: ap });
    text("example", x + 572, yy + 40, { size: 21, weight: 800, color: "#98a0ad", align: "right", alpha: ap });
    ["warm-up · each hand alone", "main work · hands together, slow", "too hard = next session −5%"].forEach((q, i) => { rrect(x + 28, yy + 74 + i * 46, 22, 22, 7, i === 0 ? "#22a559" : "#cfd8e3", ap);
      text(q, x + 64, yy + 85 + i * 46, { size: 26, weight: i === 0 ? 900 : 700, color: NAVY, align: "left", alpha: ap }); }); ctx.restore(); }
  if (!done) text("between lessons", W / 2, H - 120, { size: 32, weight: 800, color: NAVY, alpha: .7 });
  pitch(ctx, t, T.pitch);
};
window.__ready = true;
