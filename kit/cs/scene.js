import { setup, bg, text, glyph, rect, rrect, brand, planCard, endCTA, ctx, G, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const g = 50, YB = 1230, X0 = 70, X1 = 1010, RED = "#d9573f";
const yOf = (s) => YB - s * g / 2;
const NOTES = [4, 3, 4, 2], XS = [530, 690, 775, 900];   // Bb4 A4 Bb4 G4 (staff steps from E4)
const LAB = { 40: "week 1 · where a plan starts", 60: "getting there", 80: "nearly", 100: "full speed", 130: "show-off", 170: "impossible?", 250: "😵" };
window.render = (t) => {
  bg();
  const N = T.pct.length; let i = 0; while (i < N - 1 && t >= T.st[i + 1]) i++;
  const lt = t - T.st[i], p = T.pct[i], ons = T.on[i], done = t >= T.end;
  text("carol of the bells at 7 speeds.\nwhere do you drop out? 🔔", W / 2, 300, { size: 62, weight: 900 });
  const sc = 0.7 + 0.3 * back(lt / 0.25), cp = clamp((t - T.st[4]) / 0.4);
  ctx.save(); ctx.translate(W / 2 - 235 * ease(cp), 700); ctx.scale(sc, sc);
  text(`${p}%`, 0, 0, { size: 220 - 45 * ease(cp), weight: 900, color: p > 100 ? RED : BLUE }); ctx.restore();
  text(LAB[p], W / 2 - 235 * ease(cp), 850, { size: 46, weight: 800, color: GREY });
  ctx.save(); ctx.strokeStyle = INK; ctx.lineWidth = 3;
  for (let k = 0; k < 5; k++) { ctx.beginPath(); ctx.moveTo(X0, YB - k * g); ctx.lineTo(X1, YB - k * g); ctx.stroke(); } ctx.restore();
  glyph(G.gClef, X0 + 15, yOf(2), 4 * g);
  glyph(G.flat, X0 + 165, yOf(4), 4 * g); glyph(G.flat, X0 + 215, yOf(7), 4 * g);
  glyph("", X0 + 285, yOf(6), 4 * g); glyph("", X0 + 285, yOf(2), 4 * g);
  rect(X1 - 4, yOf(8), 4, 4 * g, INK);
  let cur = -1; if (!done) ons.forEach((o, j) => { if (t >= o) cur = j % 4; });
  const top = yOf(11);
  NOTES.forEach((s, j) => {
    const x = XS[j], y = yOf(s), col = done || j === cur ? BLUE : INK;
    glyph(G.black, x - 0.59 * g, y, 4 * g, { color: col }); rect(x + 0.59 * g - 5, top, 5, y - top - 7, col);
  });
  rect(XS[1] + 0.59 * g - 5, top, XS[2] - XS[1] + 5, 24, INK);
  T.pct.forEach((q, j) => { const x = W / 2 + (j - (N - 1) / 2) * 126; rrect(x - 54, 1400, 108, 60, 30, j <= i ? (q > 100 ? RED : BLUE) : "#3a3029");
    text(`${q}`, x, 1431, { size: 34, weight: 900, color: j <= i ? "#14110E" : GREY }); });
  planCard(cp, 560, false);
  endCTA(clamp((t - T.end) / 0.3), 1640);
  if (!done) brand();
};
window.__ready = true;
