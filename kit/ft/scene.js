import { setup, bg, text, glyph, rect, rrect, brand, planCard, endCTA, ctx, G, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const g = 40, YB = 1250, X0 = 70, X1 = 1010;
const yOf = (s) => YB - s * g / 2;
const NOTES = [["E5", ""], ["D5", "#"], ["E5", ""], ["D5", "#"], ["E5", ""], ["B4", ""], ["D5", ""], ["C5", ""], ["A4", ""]];
const dia = (w) => +w.slice(-1) * 7 + "CDEFGAB".indexOf(w[0]);
const LAB = { 40: "week 1 · where your plan starts", 100: "full speed", 150: "show-off", 200: "impossible?", 250: "😵" };
window.render = (t) => {
  bg();
  const N = T.pct.length; let i = 0; while (i < N - 1 && t >= T.st[i + 1]) i++;
  const lt = t - T.st[i], p = T.pct[i], ons = T.on[i];
  text("für elise at 8 speeds.\nwhere do you drop out?", W / 2, 300, { size: 70, weight: 900 });
  const sc = 0.7 + 0.3 * back(lt / 0.25);
  ctx.save(); const cp = clamp((t - T.st[N - 1]) / 0.4); ctx.translate(W / 2 - 200 * ease(cp), 700); ctx.scale(sc, sc);
  text(`${p}%`, 0, 0, { size: 230, weight: 900, color: p > 100 ? "#d9573f" : BLUE }); ctx.restore();
  text(LAB[p] || "", W / 2, 850, { size: 46, weight: 800, color: GREY });
  // staff
  ctx.save(); ctx.strokeStyle = INK; ctx.lineWidth = 3;
  for (let k = 0; k < 5; k++) { ctx.beginPath(); ctx.moveTo(X0, YB - k * g); ctx.lineTo(X1, YB - k * g); ctx.stroke(); } ctx.restore();
  glyph(G.gClef, X0 + 15, yOf(2), 4 * g);
  let cur = -1; ons.forEach((o, j) => { if (t >= o) cur = j; });
  const xs = NOTES.map((_, j) => 230 + j * 92), stemTop = yOf(13);
  NOTES.forEach(([w, a], j) => {
    const s = dia(w) - 30, y = yOf(s), col = j === cur ? BLUE : INK, x = xs[j];
    if (a) glyph(G.sharp, x - 1.9 * g, y, 4 * g, { color: col });
    glyph(G.black, x - 0.59 * g, y, 4 * g, { color: col });
    rect(x + 0.59 * g - 4, stemTop, 4, y - stemTop - 6, col);
  });
  rect(xs[0] + 0.59 * g - 4, stemTop, xs[5] - xs[0] + 4, 14, INK); rect(xs[0] + 0.59 * g - 4, stemTop + 24, xs[5] - xs[0] + 4, 14, INK);
  rect(xs[6] + 0.59 * g - 4, stemTop, xs[7] - xs[6] + 4, 14, INK); rect(xs[6] + 0.59 * g - 4, stemTop + 24, xs[7] - xs[6] + 4, 14, INK);
  // speed ladder
  T.pct.forEach((q, j) => { const x = W / 2 + (j - (N - 1) / 2) * 112; rrect(x - 48, 1400, 96, 56, 28, j <= i ? (q > 100 ? "#d9573f" : BLUE) : "#3a3029");
    text(`${q}`, x, 1429, { size: 30, weight: 900, color: j <= i ? "#14110E" : GREY }); });
  planCard(cp, 400, false);
  endCTA(clamp((t - (T.duration - 1.5)) / 0.3), 1660);
  if (t < T.duration - 1.5) brand();
};
window.__ready = true;
