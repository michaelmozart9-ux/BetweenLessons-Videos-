// ESCALATING EFFECTS + keyboard for bl-style Shorts. L = effect level 0..3 (by position in the video, never by answer).
import { ctx, W, H, BLUE, INK, rrect, clamp } from "./bl.js";
const rnd = (i) => { const x = Math.sin(i * 12.9898 + 78.233) * 43758.5453; return x - Math.floor(x); };
// subtle falling snow (festive), deterministic
export function snow(t, alpha = 0.22, n = 38) {
  ctx.save(); ctx.fillStyle = "#fff";
  for (let i = 0; i < n; i++) {
    const sp = 40 + rnd(i) * 70, x = (rnd(i + 100) * W + Math.sin(t * 0.8 + i) * 18) % W, y = ((rnd(i + 200) * H + t * sp) % (H + 40)) - 20, r = 1.5 + rnd(i + 300) * 3;
    ctx.globalAlpha = alpha * (0.4 + rnd(i + 400) * 0.6); ctx.beginPath(); ctx.arc(x, y, r, 0, 6.283); ctx.fill();
  }
  ctx.restore();
}
// recent accent strength (0..1) from a list of times
const recent = (times, t, len) => { let s = 0; for (const a of times) { const d = t - a; if (d >= 0 && d < len) s = Math.max(s, 1 - d / len); } return s; };
// camera: gentle shake on accents (L>=2), zoom punch on downbeats (L>=3). Call fxBegin before drawing, fxEnd after.
export function fxBegin(t, L, accents = [], downs = []) {
  ctx.save();
  if (L >= 2) { const a = recent(accents, t, 0.18) * (L >= 3 ? 7 : 4); ctx.translate(Math.sin(t * 91) * a, Math.cos(t * 77) * a); }
  if (L >= 3) { const z = 1 + 0.022 * recent(downs, t, 0.22); ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-W / 2, -H / 2); }
}
export function fxEnd(t, L, downs = []) {
  ctx.restore();
  if (L >= 3) { const f = recent(downs, t, 0.2) * 0.13; if (f > 0) { ctx.save(); ctx.globalAlpha = f; ctx.fillStyle = BLUE; ctx.fillRect(0, 0, W, H); ctx.restore(); } }
}
// sparkle particles rising from (x,y) points spawned at times (L>=2; more at L3)
export function sparks(t, L, spawns) {
  if (L < 2) return; const per = L >= 3 ? 9 : 4; ctx.save();
  spawns.forEach(([t0, x, y], s) => {
    const d = t - t0; if (d < 0 || d > 0.7) return;
    for (let i = 0; i < per; i++) {
      const k = s * 13 + i, ang = -Math.PI / 2 + (rnd(k) - 0.5) * 2.2, sp = 160 + rnd(k + 7) * 260;
      const px = x + Math.cos(ang) * sp * d, py = y + Math.sin(ang) * sp * d + 160 * d * d, r = (2 + rnd(k + 3) * 4) * (1 - d / 0.7);
      ctx.globalAlpha = 0.85 * (1 - d / 0.7); ctx.fillStyle = i % 3 ? BLUE : "#fff6dc"; ctx.beginPath(); ctx.arc(px, py, r, 0, 6.283); ctx.fill();
    }
  });
  ctx.restore();
}
// piano keyboard MIDI lo..hi at y; notes = [{m,t,d}] (absolute times); returns x of a midi note
const isB = (m) => [1, 3, 6, 8, 10].includes(m % 12);
export function keyboard(t, notes, y, L, { lo = 36, hi = 96, h = 190, x0 = 30, x1 = W - 30 } = {}) {
  const whites = []; for (let m = lo; m <= hi; m++) if (!isB(m)) whites.push(m);
  const ww = (x1 - x0) / whites.length, X = {}; whites.forEach((m, i) => (X[m] = x0 + i * ww));
  for (let m = lo; m <= hi; m++) if (isB(m)) X[m] = X[m - 1] + ww * 0.68;
  const on = {}; for (const n of notes) { const d = t - n.t; if (d >= 0 && d < Math.max(0.12, n.d)) on[n.m] = Math.max(on[n.m] || 0, 1 - d / Math.max(0.3, n.d * 1.5)); }
  ctx.save();
  whites.forEach((m) => {
    const a = on[m] || 0; ctx.fillStyle = a ? BLUE : "#efe6d2"; ctx.globalAlpha = 1;
    if (a && L >= 1) { ctx.shadowColor = BLUE; ctx.shadowBlur = 14 + 22 * L * a; }
    ctx.fillRect(X[m] + 1, y, ww - 2, h); ctx.shadowBlur = 0;
  });
  for (let m = lo; m <= hi; m++) if (isB(m)) {
    const a = on[m] || 0; ctx.fillStyle = a ? "#f2c66b" : "#1a1510";
    if (a && L >= 1) { ctx.shadowColor = BLUE; ctx.shadowBlur = 14 + 22 * L * a; }
    ctx.fillRect(X[m], y, ww * 0.64, h * 0.62); ctx.shadowBlur = 0;
  }
  ctx.restore();
  return (m) => (X[m] !== undefined ? X[m] + ww / 2 : W / 2);
}
// note pulse ring above key (L>=1)
export function pulses(t, L, notes, xOf, y) {
  if (L < 1) return; ctx.save();
  for (const n of notes) { const d = t - n.t; if (d < 0 || d > 0.35) continue; const p = d / 0.35;
    ctx.globalAlpha = (1 - p) * (0.35 + 0.15 * L); ctx.strokeStyle = BLUE; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(xOf(n.m), y, 10 + p * (24 + 10 * L), 0, 6.283); ctx.stroke(); }
  ctx.restore();
}
