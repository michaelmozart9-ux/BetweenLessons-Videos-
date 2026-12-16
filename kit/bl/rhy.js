// one-line rhythm notation for bl-style Shorts. notes=[{x,k,b}] k: "q","h","8","16","8." ; b = beam group id (null = none)
import { ctx, glyph, rect, text, INK } from "./bl.js";
const cp = (c) => String.fromCodePoint(c), GL = { half: cp(0xE0A3), black: cp(0xE0A4), f8: cp(0xE240), f16: cp(0xE242) };
export function rhythm(notes, y, g, { col = () => null, alpha = 1, line = null, trip = false } = {}) {
  ctx.save(); ctx.globalAlpha *= alpha;
  if (line) rect(line[0], y - 1.5, line[1] - line[0], 3, INK, 0.45 * alpha);
  const HW = 1.18 * g, top = y - 3.4 * g, sw = Math.max(3, g * 0.11), bh = g * 0.48, A = ctx.globalAlpha;
  const R = (x, yy, w, h, c) => rect(x, yy, w, h, c, A), sx = (n) => n.x + HW / 2 - sw;
  notes.forEach((n, j) => {
    const c = col(j) || INK; glyph(n.k === "h" ? GL.half : GL.black, n.x - HW / 2, y, 4 * g, { color: c, alpha: A });
    R(sx(n), top, sw, y - top - 0.15 * g, c);
    if (n.k.endsWith(".")) { ctx.fillStyle = c; ctx.beginPath(); ctx.arc(n.x + HW * 0.95, y - g * 0.45, g * 0.17, 0, 7); ctx.fill(); }
    if (n.b == null && n.k[0] === "8") glyph(GL.f8, sx(n), top, 4 * g, { color: c, alpha: A });
  });
  const gr = {}; notes.forEach((n, j) => { if (n.b != null) (gr[n.b] = gr[n.b] || []).push(j); });
  Object.values(gr).forEach((js) => {
    const a = notes[js[0]], z = notes[js[js.length - 1]], c = js.every((j) => col(j)) ? col(js[0]) : INK;
    R(sx(a), top, sx(z) + sw - sx(a), bh, c);
    js.forEach((j, i) => { // secondary beams
      if (notes[j].k !== "16") return; const nx = js[i + 1], pv = js[i - 1];
      if (nx != null && notes[nx].k === "16") R(sx(notes[j]), top + bh * 1.6, sx(notes[nx]) + sw - sx(notes[j]), bh, c);
      else if (pv == null || notes[pv].k !== "16") { const d = pv != null ? -1 : 1; R(d < 0 ? sx(notes[j]) - g * 0.8 : sx(notes[j]), top + bh * 1.6, g * 0.8 + sw, bh, c); }
    });
    if (trip) text("3", (sx(a) + sx(z)) / 2, top - g * 0.85, { size: g * 1.15, weight: 800, alpha: A });
  });
  ctx.restore();
}
