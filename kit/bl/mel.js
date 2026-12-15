// treble-staff melody strip for bl-style Shorts: notes = ["G4","F#4",...]; col(j) -> colour or null; hide(j) -> true to skip
import { ctx, glyph, text, rrect, G, INK, BLUE } from "./bl.js";
export const dia = (w) => +w.slice(-1) * 7 + "CDEFGAB".indexOf(w[0]);
export function melStaff(notes, opts = {}) {
  const { YB = 1090, g = 46, X0 = 60, X1 = 1020, col = () => null, slot = null, alpha = 1 } = opts;
  ctx.save(); ctx.globalAlpha = alpha; ctx.strokeStyle = INK; ctx.lineWidth = 3;
  for (let k = 0; k < 5; k++) { ctx.beginPath(); ctx.moveTo(X0, YB - k * g); ctx.lineTo(X1, YB - k * g); ctx.stroke(); } ctx.restore();
  glyph(G.gClef, X0 + 12, YB - g, 4 * g, { alpha });
  const n = slot || notes.length, x0 = X0 + 180, wt = (j) => (j === 0 ? 0 : (opts.wts ? opts.wts[j] : 1));
  let tot = 0; for (let j = 1; j < n; j++) tot += wt(j); const sp = Math.min(130, (X1 - 50 - x0) / Math.max(1, tot));
  const xs = []; let acc = 0; for (let j = 0; j < n; j++) { acc += wt(j); xs.push(x0 + (n === 1 ? (X1 - 50 - x0) / 2 : acc * sp)); }
  notes.forEach((w, j) => {
    const c = col(j); if (c === "hide") return; const x = xs[j], s = dia(w) - 30, y = YB - s * g / 2, cc = c || INK;
    ctx.save(); ctx.globalAlpha = alpha; ctx.strokeStyle = INK; ctx.lineWidth = 3;
    for (let L = -2; L >= s; L -= 2) { ctx.beginPath(); ctx.moveTo(x - 0.95 * g, YB - L * g / 2); ctx.lineTo(x + 0.95 * g, YB - L * g / 2); ctx.stroke(); }
    for (let L = 10; L <= s; L += 2) { ctx.beginPath(); ctx.moveTo(x - 0.95 * g, YB - L * g / 2); ctx.lineTo(x + 0.95 * g, YB - L * g / 2); ctx.stroke(); }
    ctx.restore();
    if (w.length === 3) glyph(w[1] === "#" ? G.sharp : G.flat, x - 1.25 * g, y, 3.2 * g, { color: cc, alpha });
    glyph(G.black, x - 0.59 * g, y, 4 * g, { color: cc, alpha });
  });
  return xs;
}
export const curIdx = (on, lt) => { let c = -1; on.forEach((o, j) => { if (lt >= o - 1e-4) c = j; }); return c; };
