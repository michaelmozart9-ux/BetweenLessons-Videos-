import { setup, bg, text, glyph, rect, rrect, brand, planCard, endCTA, ctx, G, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const g = 44, YB = 1130, X0 = 70, X1 = 1010, RED = "#d9573f";
const yOf = (s) => YB - s * g / 2;
const MEL = [0, 0, 1, 2, 2, 1, 0, -1]; // staff steps from E4
const mToS = { 72: 5, 69: 3, 65: 1, 63: 0 };
const xs = MEL.map((_, j) => 250 + j * 98);
window.render = (t) => {
  bg();
  const N = T.rounds.length, r = Math.min(N - 1, Math.floor(t / T.rl)), lt = t - r * T.rl, R = T.rounds[r];
  const playing = lt < T.play && t < N * T.rl, guessing = lt >= T.play && lt < T.play + T.guess, reveal = lt >= T.play + T.guess || t >= N * T.rl;
  text("spot the wrong note:\node to joy", W / 2, 300, { size: 74, weight: 900 });
  const cp = lt < 0.3 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 760); ctx.scale(cp, cp);
  rrect(-260, -46, 520, 92, 46, R.lab === "impossible" ? RED : BLUE); text(`round ${r + 1} · ${R.lab}`, 0, 2, { size: 44, weight: 900, color: "#14110E" }); ctx.restore();
  ctx.save(); ctx.strokeStyle = INK; ctx.lineWidth = 3;
  for (let k = 0; k < 5; k++) { ctx.beginPath(); ctx.moveTo(X0, YB - k * g); ctx.lineTo(X1, YB - k * g); ctx.stroke(); } ctx.restore();
  glyph(G.gClef, X0 + 15, yOf(2), 4 * g);
  const cur = playing ? Math.floor(lt / T.note) : -1;
  MEL.forEach((s, j) => {
    const x = xs[j], y = yOf(s), isW = reveal && j === R.i;
    const col = j === cur ? BLUE : isW ? BLUE : INK;
    if (s <= -2) { ctx.save(); ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x - 40, yOf(-2)); ctx.lineTo(x + 40, yOf(-2)); ctx.stroke(); ctx.restore(); }
    glyph(G.black, x - 0.59 * g, y, 4 * g, { color: col });
    rect(x + 0.59 * g - 4, y - 3.4 * g, 4, 3.4 * g - 6, col);
    text(`${j + 1}`, x, YB + 110, { size: 40, weight: 900, color: isW ? BLUE : GREY });
    if (isW) {
      const ws = mToS[R.w], wy = yOf(ws), a = ease((lt - T.play - T.guess) / 0.2);
      if (ws === 0 && R.w === 63) glyph(G.flat, x - 1.9 * g + 60, wy, 4 * g, { color: RED, alpha: a });
      glyph(G.black, x - 0.59 * g + 60, wy, 4 * g, { color: RED, alpha: a * 0.9 });
      ctx.save(); ctx.globalAlpha = a; ctx.strokeStyle = BLUE; ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(x, YB - 2 * g, 2.6 * g, 0, 7); ctx.stroke(); ctx.restore();
    }
  });
  if (guessing) { text("which number was wrong?", W / 2, 1400, { size: 50, weight: 900 }); rrect(X0 + 100, 1450, (X1 - X0 - 200) * (1 - (lt - T.play) / T.guess), 14, 7, BLUE); }
  if (reveal && t < N * T.rl) text(`note ${R.i + 1}! (red = what you heard)`, W / 2, 1400, { size: 46, weight: 900, color: BLUE, alpha: ease((lt - T.play - T.guess) / 0.15) });
  if (t >= N * T.rl) text("how many did you get? comment /4 👇", W / 2, 1400, { size: 46, weight: 900 });
  if (playing) text("listen… 🎧", W / 2, 1400, { size: 46, weight: 800, color: GREY });
  planCard(clamp((t - (N - 1) * T.rl) / 0.4), 400, false);
  endCTA(clamp((t - (T.duration - 1.5)) / 0.3), 1660);
  if (t < T.duration - 1.5) brand();
};
window.__ready = true;
