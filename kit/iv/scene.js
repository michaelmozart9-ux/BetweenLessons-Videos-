import { setup, bg, text, glyph, rect, rrect, brand, planCard, endCTA, ctx, G, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const g = 56, YB = 1090, X0 = 160, X1 = 920;
const dia = (w) => +w.slice(-1) * 7 + "CDEFGAB".indexOf(w[0]);
const yOf = (s) => YB - s * g / 2;
window.render = (t) => {
  bg();
  const N = T.q.length; let k = 0; while (k < N - 1 && t >= T.st[k + 1]) k++;
  const lt = t - T.st[k], q = T.q[k], lv = Math.floor(k / 3), REV = 0.7 * T.lvd[lv];
  const shown = lt >= REV || t >= T.st[N];
  text("name the interval:\neasy → impossible", W / 2, 300, { size: 74, weight: 900 });
  const cp = k % 3 === 0 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 735); ctx.scale(cp, cp);
  rrect(-250, -46, 500, 92, 46, lv === 4 ? "#d9573f" : BLUE); text(`${T.levels[lv]} · ${T.lvd[lv]}s`, 0, 2, { size: 44, weight: 900, color: "#14110E" }); ctx.restore();
  ctx.save(); ctx.strokeStyle = INK; ctx.lineWidth = 3;
  for (let i = 0; i < 5; i++) { ctx.beginPath(); ctx.moveTo(X0, YB - i * g); ctx.lineTo(X1, YB - i * g); ctx.stroke(); } ctx.restore();
  glyph(G.gClef, X0 + 30, yOf(2), 4 * g);
  const col = shown ? BLUE : INK;
  [470, 720].forEach((NX, j) => {
    const w = q.n[j], acc = w.length === 3 ? w[1] : "", s = dia(w) - 30, y = yOf(s);
    const app = j === 0 ? back(lt / 0.2) : back((lt - REV * 0.45) / 0.2); if (app <= 0.01) return;
    ctx.save(); ctx.translate(NX, 0); ctx.globalAlpha = clamp(app); ctx.strokeStyle = INK; ctx.lineWidth = 3;
    for (let e = -2; e >= s; e -= 2) { ctx.beginPath(); ctx.moveTo(-1.4 * g, yOf(e)); ctx.lineTo(1.4 * g, yOf(e)); ctx.stroke(); }
    for (let e = 10; e <= s; e += 2) { ctx.beginPath(); ctx.moveTo(-1.4 * g, yOf(e)); ctx.lineTo(1.4 * g, yOf(e)); ctx.stroke(); }
    if (acc) glyph(acc === "#" ? G.sharp : G.flat, -2.3 * g, y, 4 * g, { color: col });
    glyph(G.whole, -0.84 * g, y, 4 * g, { color: col });
    ctx.restore();
  });
  if (!shown) { rrect(X0, 1255, (X1 - X0) * (1 - lt / REV), 14, 7, BLUE, 0.85); }
  else text(q.ans, W / 2, 1320, { size: q.ans.length > 11 ? 84 : 104, weight: 900, color: BLUE, alpha: ease((lt - REV) / 0.12) });
  const ea = clamp((t - T.st[N]) / 0.25);
  if (ea > 0) text("how many did you get? comment /15 👇", W / 2, 1450, { size: 44, weight: 900, alpha: ease(ea) });
  else for (let j = 0; j < N; j++) { const x = W / 2 + (j - (N - 1) / 2) * 52; rrect(x - 12, 1460, 24, 24, 12, j < k || (j === k && shown) ? BLUE : "#3a3029"); }
  planCard(clamp((t - T.st[12]) / 0.4), 400, false);
  endCTA(clamp((t - (T.duration - 1.5)) / 0.3), 1660);
  if (t < T.duration - 1.5) brand();
};
window.__ready = true;
