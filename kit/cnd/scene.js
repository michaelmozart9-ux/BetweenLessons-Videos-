// Can you CONDUCT this? Beat-pattern diagram (2 / 3 / 4 / 5 beats), a ☝️ that traces it on every beat, keyboard below. No product in part 1; pitch after.
import { setup, text, rrect, ctx, W, H, clamp, ease, back } from "../bl/bl.js";
import { pitch } from "../pitch/pitch.js";
import { fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const NAVY = "#12233f", COL = ["#2f7bff", "#22b866", "#ff7a1a", "#ff3d7f"], N = T.levels.length;
const PAT = { 2: [[0, 1], [0, -0.05]], 3: [[0, 1], [0.85, 0.55], [0.15, -0.05]], 4: [[0, 1], [-0.85, 0.55], [0.85, 0.55], [0.1, -0.05]],
  5: [[0, 1], [-0.7, 0.6], [-1, 0.25], [0.85, 0.55], [0.1, -0.05]] };
const CX = W / 2, CY = 790, SX = 340, SY = 330; const at = (p) => [CX + p[0] * SX, CY - SY + p[1] * SY * 2 * 0.62 + 170];
function stage(t, r) {
  const tops = ["#ffb03a", "#3fd3a0", "#ff9b3d", "#ff4f8b"], mids = ["#ff7ac8", "#4ab8ff", "#ff5fa2", "#7b4dff"];
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, tops[r]); g.addColorStop(0.5, mids[r]); g.addColorStop(1, "#5fd3ff");
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.translate(W / 2, 780); ctx.rotate(-t * 0.08); ctx.fillStyle = "rgba(255,255,255,.12)";
  for (let i = 0; i < 12; i++) { ctx.rotate(Math.PI / 6); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(1500, -170); ctx.lineTo(1500, 170); ctx.fill(); } ctx.restore();
}
function out(s, x, y, size, fill = "#fff", stroke = NAVY, lw = 16) {
  ctx.save(); ctx.font = `900 ${size}px Inter, "Noto Color Emoji"`; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineJoin = "round";
  s.split("\n").forEach((l, i, a) => { const yy = y + (i - (a.length - 1) / 2) * size * 1.15; ctx.lineWidth = lw; ctx.strokeStyle = stroke; ctx.strokeText(l, x, yy); ctx.fillStyle = fill; ctx.fillText(l, x, yy); });
  ctx.restore();
}
window.render = (t) => {
  const peek = t < T.peek - 1e-6; let r = 0; while (r < N - 1 && t >= T.levels[r + 1].st - 1e-6) r++;
  if (peek) r = N - 1;
  const L = T.levels[r], done = t >= T.end, b0 = peek ? 0 : L.b0, B = L.beat, per = L.per, pos = (t - b0) / B;
  const lvl = done ? 3 : peek ? 3 : r, col = COL[r];
  const shift = peek ? -L.st : 0; const notes = (done ? T.fin : L.notes).map(([tt, m, d]) => ({ t: tt + (done ? 0 : shift), m, d }));
  const beats = []; for (let k = 0; k < L.nb; k++) beats.push(b0 + k * B); const downs = beats.filter((_, k) => k % per === 0);
  stage(t, done ? 3 : r); fxBegin(t, lvl, beats, downs);
  out("Can you CONDUCT this? ☝️", W / 2, 175, 74);
  out("draw it in the air with one finger", W / 2, 268, 40, "#fff", NAVY, 10);
  // level pill
  const lp = !peek && t - L.st < 0.25 ? back((t - L.st) / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 372); ctx.scale(lp, lp);
  rrect(-430, -50, 860, 100, 50, done ? "#ffc93c" : col); rrect(-430, -50, 860, 100, 50, null, 1, NAVY);
  text(peek ? "level 4 👀 wait for it" : done ? "5 beats a bar = Holst, Mars (1914)" : `level ${r + 1} · ${L.lab} · ${L.piece}`, 0, 2, { size: done ? 38 : 44, weight: 900, color: "#fff" }); ctx.restore();
  // pattern card
  rrect(110, 440, 860, 720, 54, "rgba(255,255,255,.88)"); rrect(110, 440, 860, 720, 54, null, 1, NAVY);
  const pts = PAT[per].map(at);
  ctx.save(); ctx.strokeStyle = col; ctx.globalAlpha = .35; ctx.lineWidth = 14; ctx.lineCap = "round"; ctx.setLineDash([2, 26]);
  ctx.beginPath(); pts.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]))); ctx.lineTo(pts[0][0], pts[0][1]); ctx.stroke(); ctx.restore();
  const k = Math.floor(pos), fr = pos - k, cur = pos < 0 ? per - 1 : ((k % per) + per) % per;
  pts.forEach((p, i) => { const hit = !done && pos >= 0 && i === cur ? Math.exp(-fr * B * 6) : 0;
    ctx.save(); ctx.translate(p[0], p[1]); ctx.scale(1 + .45 * hit, 1 + .45 * hit); ctx.beginPath(); ctx.arc(0, 0, 46, 0, 7); ctx.fillStyle = i === cur && !done ? col : "#fff"; ctx.fill(); ctx.lineWidth = 6; ctx.strokeStyle = NAVY; ctx.stroke(); ctx.restore();
    text(`${i + 1}`, p[0], p[1] + 2, { size: 50, weight: 900, color: i === cur && !done ? "#fff" : NAVY }); });
  // moving finger
  let fx, fy;
  if (done || pos < 0 || pos >= L.nb) { const p = done ? pts[0] : pts[per - 1]; fx = p[0]; fy = p[1]; }
  else { const a = pts[cur], b = pts[(cur + 1) % per], e = fr < .12 ? 0 : ease((fr - .12) / .88); fx = a[0] + (b[0] - a[0]) * e; fy = a[1] + (b[1] - a[1]) * e - Math.sin(Math.PI * Math.min(1, fr / .9)) * 60; }
  ctx.save(); ctx.globalAlpha = .55; ctx.fillStyle = "#fff"; ctx.beginPath(); ctx.arc(fx, fy, 40, 0, 7); ctx.fill(); ctx.restore();
  text("☝️", fx + 6, fy - 58, { size: 120 });
  // big count
  if (!done) { const n = pos < 0 ? "…" : `${cur + 1}`, z = pos >= 0 ? 1 + .35 * Math.exp(-fr * B * 7) : 1; ctx.save(); ctx.translate(875, 545); ctx.scale(z, z); out(n, 0, 0, 96, col, NAVY, 12); ctx.restore(); }
  else out("😵", 875, 545, 96);
  // level dots
  for (let i = 0; i < N; i++) { const x = W / 2 + (i - 1.5) * 120, a = peek ? i === 3 : i <= r || done; rrect(x - 44, 1185, 88, 60, 30, a ? COL[i] : "rgba(255,255,255,.5)"); text(`${i + 2}`, x, 1216, { size: 34, weight: 900, color: a ? "#fff" : NAVY }); }
  out(done ? "how far did you get? 👇" : "which level breaks you? 1–4 👇", W / 2, 1320, 50, "#fff", NAVY, 12);
  const xOf = keyboard(t, notes, 1560, lvl, { lo: 31, hi: 84, h: 170, x0: 40, x1: W - 40 });
  pulses(t, lvl, notes.filter((n) => t - n.t >= 0 && t - n.t < 0.5), xOf, 1545);
  sparks(t, lvl, beats.filter((c) => c <= t).slice(-3).map((c) => { const i = Math.round((c - b0) / B) % per; return [c, pts[i][0], pts[i][1]]; }));
  fxEnd(t, lvl, downs);
  pitch(ctx, t, T.pitch);
};
window.__ready = true;
