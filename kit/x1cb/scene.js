import { setup, bg, text, glyph, rect, rrect, brand, planCard, endCTA, ctx, G, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
import { snow, fxBegin, fxEnd, sparks } from "../bl/fx.js";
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
const LV = [0, 0, 1, 2, 2, 3];
window.render = (t0) => {
  bg(); snow(t0, 0.16);
  const peek = t0 < T.t0 - 0.05, N = T.lines.length, bar = 4 * T.beat;
  const t = peek ? T.t0 + 5 * bar + t0 : t0;  // during the peek, show line 6 being played
  const tt = t - T.t0, i = peek ? 5 : Math.max(0, Math.min(N - 1, Math.floor(tt / bar))), fin = t0 >= T.end - 0.02, L = fin ? 3 : LV[i];
  fxBegin(t0, L, T.accents, T.downs);
  text("carol of the bells 🔔\nclap along. which line\nbreaks you?", W / 2, 360, { size: 66, weight: 900 });
  if (peek) { const p = back(clamp(t0 / 0.25)); ctx.save(); ctx.translate(W / 2, 600); ctx.scale(p, p); rrect(-250, -55, 500, 110, 55, "#d9573f"); text("line 6 👀", 0, 2, { size: 52, weight: 900, color: "#fff" }); ctx.restore(); }
  for (let r = 0; r < N; r++) {
    const y = Y0 + r * DY + 40, on = (j) => T.t0 + 0 + (T.on[r][j] - T.t0);
    row(r, y, r === i && !fin, (j) => peek ? (r === 5 && t0 >= (T.on[5][j] - T.on[5][0])) : (r < i || (r === i && t0 >= T.on[r][j]) || fin));
  }
  if (!fin) { const x = X0 + 30 + ((tt - i * bar) / T.beat) * BW * 0.92; rect(x - 2, Y0 + i * DY - 60 + 40, 4, 120, BLUE, 0.7); }
  const sp = []; if (!peek) T.on.forEach((rw, r) => rw.forEach((o, j) => { if (t0 - o >= 0 && t0 - o < 0.7) sp.push([o, X0 + 30 + (o - T.t0 - r * bar) / T.beat * BW * 0.92, Y0 + r * DY - 30]); }));
  sparks(t0, L, sp);
  fxEnd(t0, L, T.downs);
  planCard(peek ? 0 : clamp((tt - (N - 1) * bar) / 0.4), 470, false);
  endCTA(clamp((t0 - (T.end + 0.1)) / 0.3), 1690);
  if (!fin) brand();
};
window.__ready = true;
