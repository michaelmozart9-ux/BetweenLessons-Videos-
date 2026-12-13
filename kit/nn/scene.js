import { setup, bg, text, glyph, rect, rrect, brand, planCard, endCTA, ctx, G, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const g = 56, YB = 1090, X0 = 160, X1 = 920, NX = 640;
const BOT = { g: 30, f: 18, c: 24 }, CL = { g: [G.gClef, 2], f: [G.fClef, 6], c: [G.cClef, 4] };
const dia = (w) => +w.slice(-1) * 7 + "CDEFGAB".indexOf(w[0]);
const yOf = (s) => YB - s * g / 2;
window.render = (t) => {
  bg();
  const N = T.q.length; let k = 0; while (k < N - 1 && t >= T.st[k + 1]) k++;
  const lt = t - T.st[k], q = T.q[k], lv = Math.floor(k / 3), REV = 0.7 * T.lvd[lv];
  const shown = lt >= REV || t >= T.st[N];
  text("name the note:\neasy → impossible", W / 2, 300, { size: 74, weight: 900 });
  // level chip
  const cp = k % 3 === 0 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 735); ctx.scale(cp, cp);
  rrect(-250, -46, 500, 92, 46, lv === 4 ? "#d9573f" : BLUE); text(`${T.levels[lv]} · ${T.lvd[lv]}s`, 0, 2, { size: 44, weight: 900, color: "#14110E" }); ctx.restore();
  // staff + clef
  rect(0, 0, 0, 0, INK); ctx.save(); ctx.strokeStyle = INK; ctx.lineWidth = 3;
  for (let i = 0; i < 5; i++) { ctx.beginPath(); ctx.moveTo(X0, YB - i * g); ctx.lineTo(X1, YB - i * g); ctx.stroke(); } ctx.restore();
  const [cg, cs] = CL[q.clef]; glyph(cg, X0 + 30, yOf(cs), 4 * g);
  // note
  const s = dia(q.w) - BOT[q.clef], y = yOf(s), col = shown ? BLUE : INK, sc = 0.6 + 0.4 * back(lt / 0.22);
  ctx.save(); ctx.translate(NX, y); ctx.scale(sc, sc);
  ctx.strokeStyle = INK; ctx.lineWidth = 3;
  for (let e = -2; e >= s; e -= 2) { const yy = yOf(e) - y; ctx.beginPath(); ctx.moveTo(-1.4 * g, yy); ctx.lineTo(1.4 * g, yy); ctx.stroke(); }
  for (let e = 10; e <= s; e += 2) { const yy = yOf(e) - y; ctx.beginPath(); ctx.moveTo(-1.4 * g, yy); ctx.lineTo(1.4 * g, yy); ctx.stroke(); }
  if (q.acc) glyph(q.acc === "#" ? G.sharp : G.flat, -2.3 * g, 0, 4 * g, { color: col });
  glyph(G.whole, -0.84 * g, 0, 4 * g, { color: col }); ctx.restore();
  // timer
  if (!shown) { rrect(X0, 1255, (X1 - X0) * (1 - lt / REV), 14, 7, BLUE, 0.85); }
  else text(q.ans, W / 2, 1320, { size: q.ans.length > 2 ? 96 : 150, weight: 900, color: BLUE, alpha: ease((lt - REV) / 0.12) });
  // progress dots
  const ea = clamp((t - T.st[N]) / 0.25);
  if (ea > 0) text("how many did you get? comment /15 👇", W / 2, 1450, { size: 44, weight: 900, alpha: ease(ea) });
  else for (let j = 0; j < N; j++) { const x = W / 2 + (j - (N - 1) / 2) * 52; rrect(x - 12, 1460, 24, 24, 12, j < k || (j === k && shown) ? BLUE : "#3a3029"); }
  planCard(clamp((t - T.st[12]) / 0.4), 400, false);
  endCTA(clamp((t - (T.duration - 1.5)) / 0.3), 1660);
  if (t < T.duration - 1.5) brand();
};
window.__ready = true;
