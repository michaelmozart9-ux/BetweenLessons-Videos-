import { setup, bg, text, glyph, rect, rrect, brand, planCard, endCTA, ctx, G, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const g = 44, YB = 1130, X0 = 70, X1 = 1010, RED = "#d9573f";
const dia = (w) => +w.slice(-1) * 7 + "CDEFGAB".indexOf(w[0]);
const yOf = (s) => YB - s * g / 2;
const FL = ["", "", ""];
function line(x0, x1, y) { ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(x1, y); ctx.stroke(); }
window.render = (t) => {
  bg();
  const N = T.rounds.length; let r = 0; while (r < N - 1 && t >= T.rounds[r + 1].st) r++;
  const R = T.rounds[r], lt = t - R.st, playing = lt < R.play, guessing = lt >= R.play && lt < R.play + T.guess, reveal = lt >= R.play + T.guess;
  text("guess the piece from\nthe sheet music 🎼", W / 2, 300, { size: 70, weight: 900 });
  const cp = lt < 0.3 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 760); ctx.scale(cp, cp);
  rrect(-270, -46, 540, 92, 46, R.lab === "impossible" ? RED : BLUE); text(`${r + 1}/5 · ${R.lab}`, 0, 2, { size: 44, weight: 900, color: "#14110E" }); ctx.restore();
  ctx.save(); ctx.strokeStyle = INK; ctx.lineWidth = 3; for (let k = 0; k < 5; k++) line(X0, X1, YB - k * g); ctx.restore();
  glyph(G.gClef, X0 + 15, yOf(2), 4 * g);
  const n = R.n.length, xs = R.n.map((_, j) => (n > 8 ? 230 : 250) + j * ((n > 8 ? 760 : 700) / Math.max(1, n - 1)) * (n > 7 ? 1 : 0.85));
  let cur = -1; if (playing) { for (let j = 0; j < R.on.length; j++) if (lt >= R.on[j]) cur = j % n; }
  const ys = R.n.map(([w]) => yOf(dia(w) - 30));
  // stem tops: beamed groups share a flat beam
  const top = ys.map((y) => y - 3.3 * g);
  const groups = {}; R.n.forEach(([, , gr], j) => { if (gr !== null) (groups[gr] ||= []).push(j); });
  Object.values(groups).forEach((js) => { const m = Math.min(...js.map((j) => top[j])); js.forEach((j) => (top[j] = m)); });
  const app = (j) => clamp((lt - j * 0.06) / 0.2);
  R.n.forEach(([w, b, gr, fl], j) => {
    const x = xs[j], y = ys[j], s = dia(w) - 30, a = app(j); if (a <= 0) return;
    const col = j === cur ? BLUE : reveal ? BLUE : INK;
    ctx.save(); ctx.globalAlpha = a; ctx.strokeStyle = INK; ctx.lineWidth = 3;
    for (let e = -2; e >= s; e -= 2) line(x - 36, x + 36, yOf(e));
    for (let e = 10; e <= s; e += 2) line(x - 36, x + 36, yOf(e));
    ctx.restore();
    if (w.length === 3) glyph(w[1] === "#" ? G.sharp : G.flat, x - 1.38 * g, y, 3.6 * g, { color: col, alpha: a });
    glyph(G.black, x - 0.59 * g, y, 4 * g, { color: col, alpha: a });
    rect(x + 0.59 * g - 4, top[j], 4, y - top[j] - 6, col, a);
    if (gr === null && fl > 0) glyph(FL[fl], x + 0.59 * g - 4, top[j], 4 * g, { color: col, alpha: a });
    if (b >= 1.5) glyph("", x + 0.9 * g, y, 4 * g, { color: col, alpha: a }); // augmentation dot
  });
  Object.values(groups).forEach((js) => {
    const x0 = xs[js[0]] + 0.59 * g - 4, x1 = xs[js[js.length - 1]] + 0.59 * g, y = top[js[0]], a = Math.min(...js.map(app));
    const col = reveal ? BLUE : INK; rect(x0, y, x1 - x0, 0.45 * g, col, a);
    if (R.n[js[0]][3] === 2) rect(x0, y + 0.75 * g, x1 - x0, 0.45 * g, col, a);
  });
  if (playing) text("listen + read… 🎧", W / 2, 1400, { size: 46, weight: 800, color: GREY });
  if (guessing) { text("name the piece!", W / 2, 1400, { size: 54, weight: 900 }); rrect(X0 + 100, 1460, (X1 - X0 - 200) * (1 - (lt - R.play) / T.guess), 14, 7, BLUE); }
  if (reveal) { const a = ease((lt - R.play - T.guess) / 0.15);
    text(R.ans, W / 2, 1385, { size: R.ans.length > 20 ? 56 : 86, weight: 900, color: BLUE, alpha: a });
    text(R.by, W / 2, 1475, { size: 46, weight: 800, color: GREY, alpha: a }); }
  if (r === N - 1 && reveal) text("how many did you get? comment /5 👇", W / 2, 1555, { size: 42, weight: 900, alpha: ease((lt - R.play - T.guess - 0.2) / 0.2) });
  planCard(clamp((t - T.rounds[N - 1].st) / 0.4), 400, false);
  endCTA(clamp((t - (T.duration - 1.5)) / 0.3), 1700);
  if (t < T.duration - 1.5) brand();
};
window.__ready = true;
