// Turkish March speeds up 5% every bar (hidden). Tap the beat. Which bar did you notice? Reveal: bpm line 76 -> 112. No product in part 1; pitch after.
import { setup, text, rrect, ctx, W, H, clamp, ease, back } from "../bl/bl.js";
import { pitch } from "../pitch/pitch.js";
import { fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const NAVY = "#12233f", OR = "#ff7a1a", PINK = "#ff3d7f", N = T.bars.length;
function stage(t, k) { // k 0..1 warms up as it speeds
  const a = ["#3fd3a0", "#ffb03a", "#ff4f8b"], b = ["#4ab8ff", "#ff7ac8", "#7b4dff"]; const i = k < .45 ? 0 : k < .8 ? 1 : 2;
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, a[i]); g.addColorStop(0.5, b[i]); g.addColorStop(1, "#5fd3ff"); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.translate(W / 2, 780); ctx.rotate(t * (0.06 + k * .25)); ctx.fillStyle = "rgba(255,255,255,.12)";
  for (let j = 0; j < 12; j++) { ctx.rotate(Math.PI / 6); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(1500, -170); ctx.lineTo(1500, 170); ctx.fill(); } ctx.restore();
}
function out(s, x, y, size, fill = "#fff", stroke = NAVY, lw = 16) {
  ctx.save(); ctx.font = `900 ${size}px Inter, "Noto Color Emoji"`; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineJoin = "round";
  s.split("\n").forEach((l, i, a) => { const yy = y + (i - (a.length - 1) / 2) * size * 1.15; ctx.lineWidth = lw; ctx.strokeStyle = stroke; ctx.strokeText(l, x, yy); ctx.fillStyle = fill; ctx.fillText(l, x, yy); });
  ctx.restore();
}
window.render = (t) => {
  const peek = t < T.peek - 1e-6, rev = t >= T.rev; let r = 0; while (r < N - 1 && t >= T.bars[r + 1].st - 1e-6) r++;
  if (peek) r = N - 1; const L = T.bars[r], shift = peek ? -L.st : 0, s0 = peek ? 0 : L.st, q = L.beat, pos = (t - s0) / q;
  const lvl = rev || peek ? 3 : Math.min(3, Math.floor(r / 2.3)), k = rev || peek ? 1 : r / (N - 1);
  const notes = (rev ? T.fin : L.notes).map(([tt, m, d]) => ({ t: tt + (rev ? 0 : shift), m, d }));
  const beats = [s0, s0 + q];
  stage(t, k); fxBegin(t, lvl, beats, [s0]);
  out("Turkish March is speeding up\nwhich bar did you notice? 🤔", W / 2, 205, 66);
  out("tap the beat on a table ✊", W / 2, 350, 44, "#fff", NAVY, 10);
  const lp = !peek && !rev && t - L.st < 0.2 ? back((t - L.st) / 0.2) : 1; ctx.save(); ctx.translate(W / 2, 460); ctx.scale(lp, lp);
  rrect(-430, -52, 860, 104, 52, rev ? "#ffc93c" : peek ? PINK : OR); rrect(-430, -52, 860, 104, 52, null, 1, NAVY);
  text(peek ? `bar ${N} 👀 wait for it` : rev ? "+5% EVERY bar" : `bar ${r + 1} of ${N}`, 0, 2, { size: 50, weight: 900, color: rev ? NAVY : "#fff" }); ctx.restore();
  // panel
  const px = 70, py = 560, pw = 940, ph = 560; rrect(px, py, pw, ph, 48, "rgba(255,255,255,.88)"); rrect(px, py, pw, ph, 48, null, 1, NAVY);
  if (!rev) {
    const inB = pos >= 0 && pos < 2, fr = pos - Math.floor(pos), hit = inB ? Math.exp(-fr * q * 10) : 0;
    const y = py + 300 + 50 * hit; text("✊", px + 250, y, { size: 200 });
    ctx.save(); ctx.globalAlpha = .25; ctx.fillStyle = NAVY; ctx.beginPath(); ctx.ellipse(px + 250, py + 440, 140 * (1 + .2 * hit), 24, 0, 0, 7); ctx.fill(); ctx.restore();
    text("TAP", px + 250, py + 80, { size: 52, weight: 900, color: NAVY });
    text("speed", px + 690, py + 110, { size: 44, weight: 800, color: "#5b6676" });
    const wob = Math.sin(t * 23) * 6; text("???", px + 690 + wob, py + 270, { size: 170, weight: 900, color: PINK });
    text("bpm", px + 690, py + 420, { size: 52, weight: 900, color: NAVY });
  } else {
    const p = ease((t - T.rev) / 1.1), X0 = px + 110, X1 = px + pw - 70, Y0 = py + ph - 90, Y1 = py + 120, lo = 70, hi = 118;
    const xy = (i) => [X0 + i * (X1 - X0) / (N - 1), Y0 - (T.bars[i].bpm - lo) / (hi - lo) * (Y0 - Y1)];
    ctx.strokeStyle = "rgba(18,35,63,.2)"; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(X0, Y0); ctx.lineTo(X1, Y0); ctx.stroke();
    text("bpm", px + 60, py + 60, { size: 34, weight: 800, color: "#5b6676" });
    const m = p * (N - 1); ctx.strokeStyle = PINK; ctx.lineWidth = 14; ctx.lineCap = "round"; ctx.lineJoin = "round"; ctx.beginPath();
    for (let i = 0; i <= Math.floor(m); i++) { const [x, y] = xy(i); i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }
    if (m < N - 1) { const i = Math.floor(m), f = m - i, [a, b] = xy(i), [c, d] = xy(i + 1); ctx.lineTo(a + (c - a) * f, b + (d - b) * f); } ctx.stroke();
    for (let i = 0; i <= Math.floor(m); i++) { const [x, y] = xy(i); ctx.beginPath(); ctx.arc(x, y, 14, 0, 7); ctx.fillStyle = NAVY; ctx.fill(); text(`${i + 1}`, x, Y0 + 45, { size: 30, weight: 800, color: "#5b6676" }); }
    const [xa, ya] = xy(0); text(`${Math.round(T.bars[0].bpm)}`, xa, ya - 50, { size: 54, weight: 900, color: NAVY });
    if (p > .95) { const [xb, yb] = xy(N - 1); const z = back((t - T.rev - 1.05) / .3); ctx.save(); ctx.translate(xb - 30, yb + 80); ctx.scale(z, z); text(`${Math.round(T.bars[N - 1].bpm)}`, 0, 0, { size: 80, weight: 900, color: PINK, align: "right" }); ctx.restore(); }
  }
  // bar dots
  const X0 = 130, X1 = 950, by = 1215; rrect(70, by - 65, 940, 130, 40, "rgba(255,255,255,.85)"); rrect(70, by - 65, 940, 130, 40, null, 1, NAVY);
  for (let b = 0; b < N; b++) { const x = X0 + b * (X1 - X0) / (N - 1), past = rev || peek || b <= r, cur = !rev && !peek && b === r;
    ctx.beginPath(); ctx.arc(x, by, cur ? 34 : 26, 0, 7); ctx.fillStyle = past ? (cur ? PINK : OR) : "rgba(18,35,63,.2)"; ctx.fill();
    text(`${b + 1}`, x, by + 2, { size: cur ? 34 : 28, weight: 900, color: past ? "#fff" : NAVY }); }
  out(rev ? "Mozart, Rondo alla Turca · 1783" : "comment the bar you noticed 👇", W / 2, 1360, 48, "#fff", NAVY, 12);
  const xOf = keyboard(t, notes, 1560, lvl, { lo: 36, hi: 86, h: 170, x0: 40, x1: W - 40 });
  pulses(t, lvl, notes.filter((n) => t - n.t >= 0 && t - n.t < 0.5), xOf, 1545);
  if (rev) sparks(t, 3, [[T.rev, 540, 840]]); else sparks(t, lvl, [[s0, 250, 860]].filter((c) => c[0] <= t));
  fxEnd(t, lvl, [s0]);
  pitch(ctx, t, T.pitch);
};
window.__ready = true;
