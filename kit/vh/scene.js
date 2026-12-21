import { setup, bg, text, rrect, brand, planCard, endCTA, ctx, W, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
import { snow, fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const S = T.levels, N = S.length, RED = "#d9573f", KY = 1140, yB = 1015, yT = 480, X0 = 90;
const ly = (m) => yB - ((m - 60) / 29) * (yB - yT);
window.render = (t) => {
  bg(); snow(t, 0.12);
  const peek = t < T.peek - 0.02, fin = t >= T.end - 0.02; let i = 0; while (i < N - 1 && t >= S[i + 1].st - 1e-6) i++;
  const s = S[i], L = peek ? 3 : [0, 1, 1, 2, 2, 3][i];
  fxBegin(t, L, T.accents, T.downs);
  text("how high can you sing? 🎤", W / 2, 230, { size: 76, weight: 900 });
  text(peek ? "level 6 👀" : fin ? "how many levels did you get?" : "sing it out loud. hold until the bar is full", W / 2, 325, { size: peek ? 60 : 44, weight: 900, color: peek ? RED : BLUE });
  // ladder: one rung per level, height = real pitch height
  S.forEach((q, j) => {
    const act = !peek && !fin && j === i, sing = t >= q.s0, done = !peek && (j < i || fin), y = ly(q.m), a = act ? (t < q.st + 0.25 ? back((t - q.st) / 0.25) : 1) : 1;
    const hidden = !done && !act && !(peek && j === 5), h = act ? 84 : 58;
    if (act && L >= 1) { ctx.save(); ctx.shadowColor = BLUE; ctx.shadowBlur = 14 * L; }
    rrect(X0, y - h / 2, 900, h, h / 2, act ? "#3a2d1c" : "#1f1812", hidden ? 0.75 : 1, act || (peek && j === 5) ? BLUE : "#4a3b28");
    if (act && L >= 1) ctx.restore();
    if (act && sing) { const p = clamp((t - q.s0) / q.hold); ctx.save(); ctx.beginPath(); ctx.roundRect(X0, y - h / 2, 900, h, h / 2); ctx.clip(); ctx.globalAlpha = 0.9; ctx.fillStyle = "#8f6526"; ctx.fillRect(X0, y - h / 2, 900 * p, h); ctx.restore(); }
    const col = done ? BLUE : act ? INK : GREY;
    text(`${j + 1}`, X0 + 45, y + 2, { size: act ? 48 : 36, weight: 900, color: col });
    text(hidden ? "?" : q.n, X0 + 140, y + 2, { size: act ? 56 * a : 38, weight: 900, color: act ? BLUE : col });
    if (!hidden && !peek) text(q.lab, X0 + 225, y + 2, { size: act ? 42 : 32, weight: 800, color: col, align: "left" });
    if (!hidden && !peek) text(`${q.hz} Hz`, X0 + 865, y + 2, { size: act ? 34 : 28, weight: 700, color: act ? INK : GREY, align: "right" });
  });
  if (!peek && !fin && t >= s.s0) { const p = 1 + 0.05 * Math.sin((t - s.s0) * 14); text("aaah", W / 2, i === 5 ? 400 : 402, { size: 60 * p, weight: 900, color: INK }); }
  const xOf = keyboard(t, T.notes, KY, L, { lo: 36, hi: 96, h: 180 });
  const rec = T.notes.filter((n) => t - n.t >= 0 && t - n.t < 0.7);
  pulses(t, L, rec, xOf, KY - 26); sparks(t, L, rec.map((n) => [n.t, xOf(n.m), KY - 10]));
  fxEnd(t, L, T.downs);
  const pc = i === 5 && !fin && !peek ? clamp((t - s.s0) / 0.4) : 0;
  text("comment your level 1–6 👇", W / 2, 1420, { size: 54, weight: 900, alpha: pc > 0 || fin ? 0 : 1 });
  if (i === 5 && !peek) text("top note of Mozart's\nQueen of the Night aria", 320, 1455, { size: 40, weight: 900, color: BLUE, alpha: fin ? 0 : ease(pc) });
  planCard(pc, 1370, false);
  endCTA(fin ? clamp((t - T.end) / 0.3) : 0, 1530);
  if (!fin) brand();
};
window.__ready = true;
