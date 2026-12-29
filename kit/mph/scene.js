// Mirror vs parallel: can your hands do this? 10 finger pads (L 5..1 | R 1..5), scrolling finger numbers, keyboard, plan card in level 4.
import { setup, text, rrect, ctx, W, H, clamp, ease, back } from "../bl/bl.js";
import { pitch } from "../pitch/pitch.js";
import { fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const NAVY = "#12233f", OR = "#ff8a1f", BL = "#2f7bff", PINK = "#ff4d8d", N = T.levels.length;
const rnd = (i) => { const x = Math.sin(i * 12.9898 + 78.233) * 43758.5453; return x - Math.floor(x); };
function stage(t, hot) {
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, hot ? "#ff5f6d" : "#ff9a3c"); g.addColorStop(0.5, hot ? "#c86bff" : "#ffcf5a"); g.addColorStop(1, "#6fd6ff");
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.translate(W / 2, 800); ctx.rotate(-t * 0.08); ctx.fillStyle = "rgba(255,255,255,.11)";
  for (let i = 0; i < 12; i++) { ctx.rotate(Math.PI / 6); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(1500, -170); ctx.lineTo(1500, 170); ctx.fill(); } ctx.restore();
}
function out(s, x, y, size, fill = "#fff", stroke = NAVY, lw = 16) {
  ctx.save(); ctx.font = `900 ${size}px Inter, "Noto Color Emoji"`; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineJoin = "round";
  s.split("\n").forEach((l, i, a) => { const yy = y + (i - (a.length - 1) / 2) * size * 1.15; ctx.lineWidth = lw; ctx.strokeStyle = stroke; ctx.strokeText(l, x, yy); ctx.fillStyle = fill; ctx.fillText(l, x, yy); });
  ctx.restore();
}
const padX = (h, f) => h === "L" ? 120 + (5 - f) * 96 : 576 + (f - 1) * 96;
window.render = (t) => {
  const peek = t < T.peek - 1e-6; let r = 0; while (r < N - 1 && t >= T.levels[r + 1].st - 1e-6) r++;
  if (peek) r = N - 1;
  const L = T.levels[r], done = t >= T.end, lvl = done ? 0 : peek ? 3 : r;
  stage(t, r === 3 && !done);
  const ev = done ? T.fin : peek ? T.peekev : L.ev;
  const acc = ev.filter((e) => e.h === "L").map((e) => e.t), downs = acc.filter((_, j) => j % 4 === 0);
  fxBegin(t, lvl, acc, downs);
  out("mirror vs parallel 🖐️", W / 2, 170, 70);
  out("can your hands do this?", W / 2, 270, 56, "#fff", NAVY, 14);
  const cp = !peek && t - L.st < 0.25 ? back((t - L.st) / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 400); ctx.scale(cp, cp);
  rrect(-440, -52, 880, 104, 52, r === 3 ? PINK : NAVY);
  text(peek ? "level 4 👀 wait for it" : done ? "which level broke you? 👇" : `${r + 1}/4 · ${L.lab}`, 0, 2, { size: 40, weight: 900, color: "#fff" }); ctx.restore();
  // finger pads
  rrect(50, 500, W - 100, 300, 40, "rgba(255,255,255,.6)");
  text("left hand", 312, 540, { size: 30, weight: 900, color: OR }); text("right hand", 768, 540, { size: 30, weight: 900, color: BL });
  for (const h of ["L", "R"]) for (let f = 1; f <= 5; f++) {
    let p = 0; ev.forEach((e) => { if (e.h === h && e.f === f && t >= e.t - 1e-3) p = Math.max(p, Math.exp(-(t - e.t) * 7)); });
    const x = padX(h, f), y = 660, s = 1 + .25 * p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    ctx.fillStyle = p > .25 ? (h === "L" ? OR : BL) : "#fff"; ctx.strokeStyle = NAVY; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(-38, -70, 76, 130, 38); ctx.fill(); ctx.stroke();
    text(`${f}`, 0, -4, { size: 50, weight: 900, color: p > .25 ? "#fff" : NAVY }); ctx.restore();
  }
  // direction arrows
  const par = r >= 1; text(par ? "→ → →" : "← ← ←", 312, 770, { size: 34, weight: 900, color: NAVY, alpha: .8 }); text("→ → →", 768, 770, { size: 34, weight: 900, color: NAVY, alpha: .8 });
  // scrolling finger numbers
  if (!done) {
    rrect(50, 830, W - 100, 250, 40, "rgba(18,35,63,.82)");
    const st = peek ? 0 : L.st, k = Math.floor((t - st) / L.dt + 1e-3), fr = (t - st) / L.dt - k;
    text("L", 100, 900, { size: 36, weight: 900, color: OR }); text("R", 100, 1010, { size: 36, weight: 900, color: BL });
    for (let j = -2; j <= 6; j++) { const n = k + j, x = 425 + (j - fr) * 130; if (x < 150 || x > 1000) continue;
      const lf = L.Lf[n], ri = n - L.lag, rf = ri >= 0 ? L.Rf[ri] : null, cur = j === 0, a = j < 0 ? .3 : 1;
      if (lf !== undefined) text(`${lf}`, x, 900, { size: cur ? 76 : 56, weight: 900, color: cur ? OR : "#fff", alpha: a });
      if (n < L.Lf.length) text(rf === null || rf === undefined ? "·" : `${rf}`, x, 1010, { size: cur ? 76 : 56, weight: 900, color: cur ? BL : "#fff", alpha: a }); }
    ctx.save(); ctx.strokeStyle = "#fff"; ctx.lineWidth = 4; ctx.globalAlpha = .7; ctx.beginPath(); ctx.roundRect(305, 845, 110, 220, 24); ctx.stroke(); ctx.restore();
  }
  const last = r === 3 && !peek && !done;
  if (!done && !last) out("tap your fingers on a table 👆\nwhich level broke you? 1–4 👇", W / 2, 1200, 44, "#fff", NAVY, 12);
  if (last) out("level 4 = a canon:\nsame tune, one hand behind 🤯", W / 2, 1180, 48, "#fff", PINK, 12);
  if (done) out("which level broke you? 1–4 👇", W / 2, 1180, 52, "#fff", NAVY, 14);
  const notes = ev.map((e) => ({ t: e.t, m: e.m, d: (L.dt || .5) * 1.1 }));
  const xOf = keyboard(t, notes, 1520, lvl, { lo: 43, hi: 72, h: 240, x0: 40, x1: W - 40 });
  pulses(t, lvl, notes.filter((n) => t - n.t >= 0 && t - n.t < 0.5), xOf, 1500);
  sparks(t, lvl, ev.filter((e) => e.t <= t && e.h !== "X").slice(-3).map((e) => [e.t, padX(e.h, e.f), 640]));
  fxEnd(t, lvl, downs);
  const ap = last ? ease((t - L.st - 0.5) / 0.4) : 0;
  if (ap > 0) { const x = W - 40 - 600 + (1 - ap) * 640, yy = 1270; ctx.save(); ctx.globalAlpha = ap;
    rrect(x, yy, 600, 230, 30, "#fffdf6", ap); rrect(x, yy, 600, 230, 30, null, ap, NAVY);
    text("your plan · five-finger pattern", x + 28, yy + 40, { size: 26, weight: 900, color: "#b07a1c", align: "left", alpha: ap });
    text("example", x + 572, yy + 40, { size: 21, weight: 800, color: "#98a0ad", align: "right", alpha: ap });
    ["warm-up · hands separate", "main work · hands together", "tempo target 40% · too easy = +5%"].forEach((q, i) => { rrect(x + 28, yy + 74 + i * 46, 22, 22, 7, i === 0 ? "#22a559" : "#cfd8e3", ap);
      text(q, x + 64, yy + 85 + i * 46, { size: 26, weight: i === 0 ? 900 : 700, color: NAVY, align: "left", alpha: ap }); }); ctx.restore(); }
  if (!done) text("between lessons", W / 2, H - 120, { size: 32, weight: 800, color: NAVY, alpha: .7 });
  pitch(ctx, t, T.pitch);
};
window.__ready = true;
