// Oom-pah-pah: tap a table, FIST = bass on beat 1, 2 FINGERS = chord on beats 2 + 3. Beat lane (12 beats), two pads, keyboard. No product in part 1; pitch after.
import { setup, text, rrect, ctx, W, H, clamp, ease, back } from "../bl/bl.js";
import { pitch } from "../pitch/pitch.js";
import { fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const NAVY = "#12233f", OR = "#ff7a1a", BL = "#2f7bff", PINK = "#ff3d7f", N = T.levels.length, COL = ["#22b866", BL, "#ff9b1a", PINK];
function stage(t, r) {
  const tops = ["#3fd3a0", "#ffb03a", "#ff9b3d", "#ff4f8b"], mids = ["#4ab8ff", "#ff7ac8", "#ff5fa2", "#7b4dff"];
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, tops[r]); g.addColorStop(0.5, mids[r]); g.addColorStop(1, "#5fd3ff");
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.translate(W / 2, 780); ctx.rotate(t * 0.08); ctx.fillStyle = "rgba(255,255,255,.12)";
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
  const L = T.levels[r], done = t >= T.end, s0 = peek ? 0 : L.st, B = L.beat, pos = (t - s0) / B, lvl = done || peek ? 3 : r;
  const shift = peek ? -L.st : 0, notes = (done ? T.fin : L.notes).map(([tt, m, d]) => ({ t: tt + (done ? 0 : shift), m, d }));
  const beats = []; for (let k = 0; k < 12; k++) beats.push(s0 + k * B); const downs = beats.filter((_, k) => k % 3 === 0);
  stage(t, done ? 3 : r); fxBegin(t, lvl, L.mode >= 2 ? beats : downs, downs);
  out("Oom-pah-pah 🎻\ncan your LEFT hand waltz?", W / 2, 210, 70);
  out("tap a table: ✊ = oom · ✌️ = pah", W / 2, 360, 42, "#fff", NAVY, 10);
  const lp = !peek && t - L.st < 0.25 ? back((t - L.st) / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 465); ctx.scale(lp, lp);
  rrect(-430, -50, 860, 100, 50, done ? "#ffc93c" : COL[r]); rrect(-430, -50, 860, 100, 50, null, 1, NAVY);
  text(peek ? "level 4 👀 wait for it" : done ? "every waltz left hand does this" : `level ${r + 1} · ${L.lab} · ${L.bpm} bpm`, 0, 2, { size: 42, weight: 900, color: "#fff" }); ctx.restore();
  // which beat
  const k = Math.floor(pos), fr = pos - k, inL = !done && pos >= 0 && pos < 12, b3 = inL ? k % 3 : -1, hit = inL ? Math.exp(-fr * B * 9) : 0;
  const oomOn = b3 === 0, pahOn = (b3 === 1 || b3 === 2) && L.mode >= 2, bar = inL ? Math.floor(k / 3) : 0, jump = L.mode === 4 && bar % 2 === 1;
  // pads
  const py = 560, ph = 520;
  const pad = (x, w, on, emoji, lab, sub, colr, dx = 0) => { const z = 1 + (on ? .06 * hit : 0); ctx.save(); ctx.translate(x + w / 2, py + ph / 2); ctx.scale(z, z); ctx.translate(-x - w / 2, -py - ph / 2);
    rrect(x, py, w, ph, 44, on ? colr : "rgba(255,255,255,.55)"); rrect(x, py, w, ph, 44, null, 1, NAVY);
    text(lab, x + w / 2, py + 62, { size: 50, weight: 900, color: on ? "#fff" : NAVY });
    const yy = py + 270 + (on ? 40 * hit : -20); text(emoji, x + w / 2 + dx, yy, { size: 170 });
    ctx.save(); ctx.globalAlpha = .3; ctx.fillStyle = NAVY; ctx.beginPath(); ctx.ellipse(x + w / 2 + dx, py + 400, 120, 20, 0, 0, 7); ctx.fill(); ctx.restore();
    text(sub, x + w / 2, py + ph - 50, { size: 34, weight: 800, color: on ? "#fff" : NAVY }); ctx.restore(); };
  pad(60, 470, oomOn, "✊", "OOM", L.mode === 4 ? (jump ? "bass jumps → 5th" : "bass: root") : "beat 1", OR, L.mode === 4 ? (jump ? 90 : -90) : 0);
  const pahDim = L.mode === 1 && !done;
  pad(550, 470, pahOn, "✌️", pahDim ? "pah pah" : "PAH PAH", pahDim ? "not yet 🤫" : "beats 2 + 3", BL);
  // lane
  const X0 = 110, X1 = 970, ly = 1200; rrect(70, ly - 70, 940, 140, 40, "rgba(255,255,255,.85)"); rrect(70, ly - 70, 940, 140, 40, null, 1, NAVY);
  for (let b = 0; b < 12; b++) { const x = X0 + b * (X1 - X0) / 11, big = b % 3 === 0, on = big || L.mode >= 2, past = done || (pos >= b - 1e-3 && !peek) || (peek && pos >= b);
    ctx.beginPath(); ctx.arc(x, ly, big ? 30 : 18, 0, 7); ctx.fillStyle = !on ? "rgba(18,35,63,.12)" : past ? (big ? OR : BL) : "rgba(18,35,63,.35)"; ctx.fill(); }
  if (inL) { const x = X0 + Math.min(pos, 11) * (X1 - X0) / 11; rrect(x - 4, ly - 60, 8, 120, 4, NAVY); }
  out(done ? "the Blue Danube · Strauss, 1866" : "which level breaks you? 1–4 👇", W / 2, 1345, 48, "#fff", NAVY, 12);
  const xOf = keyboard(t, notes, 1560, lvl, { lo: 38, hi: 86, h: 170, x0: 40, x1: W - 40 });
  pulses(t, lvl, notes.filter((n) => t - n.t >= 0 && t - n.t < 0.5), xOf, 1545);
  sparks(t, lvl, downs.filter((c) => c <= t).slice(-2).map((c) => [c, 295, 830]));
  fxEnd(t, lvl, downs);
  pitch(ctx, t, T.pitch);
};
window.__ready = true;
