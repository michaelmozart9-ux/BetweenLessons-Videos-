import { setup, bg, text, glyph, rrect, brand, planCard, endCTA, ctx, G, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const g = 44, YB = 1120, X0 = 50, X1 = 1030, NX0 = 250, DX = 100;
const dia = (w) => +w.slice(-1) * 7 + "CDEFGAB".indexOf(w[0]);
const sOf = (w) => dia(w) - dia("E4"), yOf = (s) => YB - s * g / 2;
window.render = (t) => {
  bg();
  const N = T.q.length; let k = 0; while (k < N - 1 && t >= T.st[k + 1]) k++;
  const lt = t - T.st[k], q = T.q[k], lv = Math.floor(k / 3), shown = t >= q.rev;
  text("name the scale:\neasy → impossible", W / 2, 300, { size: 74, weight: 900 });
  const cp = k % 3 === 0 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 735); ctx.scale(cp, cp);
  rrect(-260, -46, 520, 92, 46, lv === 3 ? "#d9573f" : BLUE); text(`${T.levels[lv]} · ${T.lvd[lv]}s`, 0, 2, { size: 44, weight: 900, color: "#14110E" }); ctx.restore();
  ctx.save(); ctx.strokeStyle = INK; ctx.lineWidth = 3;
  for (let i = 0; i < 5; i++) { ctx.beginPath(); ctx.moveTo(X0, YB - i * g); ctx.lineTo(X1, YB - i * g); ctx.stroke(); } ctx.restore();
  glyph(G.gClef, X0 + 15, yOf(2), 4 * g);
  const pop = 0.6 + 0.4 * back(lt / 0.2);
  q.n.forEach((w, j) => {
    const x = NX0 + j * DX + (8 - q.n.length) * DX / 2, s = sOf(w), y = yOf(s), on = t >= q.on[j];
    const playing = on && (j === q.n.length - 1 ? true : t < q.on[j + 1] + 0.05);
    const col = shown ? BLUE : playing ? BLUE : on ? INK : "rgba(245,238,220,.55)";
    ctx.save(); ctx.strokeStyle = INK; ctx.lineWidth = 3;
    for (let l = -2; l >= s; l -= 2) { ctx.beginPath(); ctx.moveTo(x - 12, yOf(l)); ctx.lineTo(x + 64, yOf(l)); ctx.stroke(); }
    for (let l = 10; l <= s; l += 2) { ctx.beginPath(); ctx.moveTo(x - 12, yOf(l)); ctx.lineTo(x + 64, yOf(l)); ctx.stroke(); }
    ctx.restore();
    const sc = playing && !shown ? 1.12 : 1;
    ctx.save(); ctx.translate(x + 26, y); ctx.scale(sc * pop, sc * pop);
    glyph(G.black, -26, 0, 4 * g, { color: col });
    const acc = w.slice(1, -1);
    if (acc) glyph(acc === "#" ? G.sharp : G.flat, -26 - 0.95 * g, 0, 4 * g, { color: col });
    ctx.restore();
  });
  if (!shown) { const p = clamp(lt / (q.rev - T.st[k])); rrect(X0 + 70, 1290, (X1 - X0 - 140) * (1 - p), 14, 7, BLUE, 0.85); }
  else text(q.ans, W / 2, 1350, { size: q.ans.length > 12 ? 92 : 108, weight: 900, color: BLUE, alpha: ease((t - q.rev) / 0.12) });
  const ea = clamp((t - T.st[N]) / 0.25);
  if (ea > 0) text(`how many did you get? comment /${N} 👇`, W / 2, 1470, { size: 44, weight: 900, alpha: ease(ea) });
  else for (let j = 0; j < N; j++) { const x = W / 2 + (j - (N - 1) / 2) * 56; rrect(x - 12, 1470, 24, 24, 12, j < k || (j === k && shown) ? BLUE : "#3a3029"); }
  planCard(clamp((t - T.st[9]) / 0.4), 400, false);
  endCTA(clamp((t - (T.duration - 1.5)) / 0.3), 1680);
  if (t < T.duration - 1.5) brand();
};
window.__ready = true;
