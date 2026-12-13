import { setup, bg, text, glyph, rect, wave, brand, planCard, endCTA, ctx, G, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const g = 46, HW = 1.18 * g, SW = 0.12 * g;
function note(level, cx, cy, sc) {
  ctx.save(); ctx.translate(cx, cy); ctx.scale(sc, sc);
  if (level === 0) { glyph(G.whole, -1.35 * g, 0.4 * g, 6.4 * g); ctx.restore(); return; }
  const nb = Math.max(0, level - 2), pair = level >= 3;
  const beamH = 0.5 * g, beamGap = 0.75 * g, stemLen = 3.5 * g + Math.max(0, nb - 2) * beamGap;
  const xs = pair ? [-1.6 * g, 1.6 * g] : [0];
  const tops = [];
  xs.forEach((x) => {
    const hx = x - HW / 2; glyph(level === 1 ? G.half : G.black, hx, 0, 4 * g);
    const sx = hx + HW - SW; rect(sx, -stemLen, SW, stemLen - 0.15 * g, INK); tops.push(sx);
  });
  if (pair) for (let b = 0; b < nb; b++) rect(tops[0], -stemLen + b * beamGap, tops[1] - tops[0] + SW, beamH, b === nb - 1 ? BLUE : INK);
  ctx.restore();
}
window.render = (t) => {
  bg();
  const L = T.levels, i = Math.min(L - 1, Math.floor(t / T.bar)), lt = t - i * T.bar, n = 2 ** i;
  const fin = t >= (L - 1) * T.bar + 0.6;
  text("what happens if you keep\nhalving a note?", W / 2, 330, { size: 70, weight: 800 });
  text("÷2", W / 2, 520, { size: 54, weight: 900, color: BLUE, alpha: i > 0 ? clamp(1 - lt / 0.6) : 0 });
  const cp = clamp((t - (L - 1) * T.bar) / 0.4);
  note(i, W / 2 + 150 * ease(cp), 1010, 0.6 + 0.4 * back(lt / 0.28));
  const rate = n / T.bar, r = rate < 10 ? rate.toFixed(1).replace(".0", "") : Math.round(rate);
  text(i === 0 ? "1 whole note" : T.names[i], W / 2, 1200, { size: 62, weight: 900, color: BLUE });
  if (!fin) text(i === 0 ? `${r} notes a second` : `${n} in one bar · ${r} a second`, W / 2, 1280, { size: 44, weight: 700, color: GREY });
  else text("683 a second.\nit's not a rhythm anymore.\nit's a pitch.", W / 2, 1300, { size: 48, weight: 800, alpha: ease((t - (L - 1) * T.bar - 0.6) / 0.3) });
  wave(T.env, T.fps, t, W / 2, 1440, 760, 120, BLUE, 0.9);
  planCard(cp, 640, true);
  endCTA(clamp((t - (T.duration - 1.5)) / 0.3), 1660);
  if (t < T.duration - 1.5) brand();
};
window.__ready = true;
