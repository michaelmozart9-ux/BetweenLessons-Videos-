import { setup, bg, text, glyph, rect, rrect, brand, planCard, endCTA, ctx, G, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const X0 = 170, X1 = 1000, BW = (X1 - X0) / 4, Y0 = 720, DY = 150, g = 26, HW = 1.18 * g;
const FLAG = "";
function row(i, y, active, played) {
  const L = T.lines[i]; let b = 0; const notes = [];
  L.forEach(([d, k], j) => { notes.push({ x: X0 + 30 + b * BW * 0.92, d, k, j }); b += d; });
  if (active) rrect(60, y - 95, W - 100, 135, 22, "rgba(224,168,75,.13)");
  text(`${i + 1}`, 95, y - 20, { size: 44, weight: 900, color: active ? BLUE : GREY });
  rect(X0, y, X1 - X0, 3, INK, 0.5);
  const top = y - 3.3 * g;
  notes.forEach((n) => {
    const col = played(n.j) ? BLUE : INK, hx = n.x - HW / 2;
    glyph(G.black, hx, y, 4 * g, { color: col });
    rect(hx + HW - 3, top, 3, y - top - 4, col);
    if (n.k === "q.") rrect(hx + HW + 10, y - 6, 10, 10, 5, col);
    if (n.k === "8f") glyph(FLAG, hx + HW - 3, top, 4 * g, { color: col });
  });
  // beams: group consecutive 8/16 within each beat
  let bt = 0; const groups = {};
  L.forEach(([d, k], j) => { if (k === "8" || k === "16") { const key = Math.floor(bt + 1e-6); (groups[key] = groups[key] || []).push(j); } bt += d; });
  Object.values(groups).forEach((js) => {
    if (js.length < 2) return; const a = notes[js[0]], z = notes[js[js.length - 1]];
    const x1 = a.x - HW / 2 + HW - 3, x2 = z.x - HW / 2 + HW, c = played(js[0]) ? BLUE : INK;
    rect(x1, top, x2 - x1, 10, c); if (L[js[0]][1] === "16") rect(x1, top + 17, x2 - x1, 10, c);
  });
}
window.render = (t) => {
  bg();
  const N = T.lines.length, bar = 4 * T.beat, i = Math.min(N - 1, Math.floor(t / bar));
  text("clap along.\nwhich line breaks you?", W / 2, 300, { size: 72, weight: 900 });
  for (let r = 0; r < N; r++) {
    const y = Y0 + r * DY + 40;
    row(r, y, r === i && t < N * bar, (j) => r < i || (r === i && t >= T.on[r][j]) || t >= N * bar);
  }
  if (t < N * bar) { const x = X0 + 30 + ((t - i * bar) / T.beat) * BW * 0.92; rect(x - 2, Y0 + i * DY - 60, 4, 120, BLUE, 0.7); }
  planCard(clamp((t - (N - 1) * bar) / 0.4), 400, false);
  endCTA(clamp((t - (T.duration - 1.5)) / 0.3), 1660);
  if (t < T.duration - 1.5) brand();
};
window.__ready = true;
