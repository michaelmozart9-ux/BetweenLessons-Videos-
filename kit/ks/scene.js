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
  text("name the key:\neasy → impossible", W / 2, 300, { size: 74, weight: 900 });
  // level chip
  const cp = k % 3 === 0 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 735); ctx.scale(cp, cp);
  rrect(-250, -46, 500, 92, 46, lv === 4 ? "#d9573f" : BLUE); text(`${T.levels[lv]} · ${T.lvd[lv]}s`, 0, 2, { size: 44, weight: 900, color: "#14110E" }); ctx.restore();
  // staff + clef
  rect(0, 0, 0, 0, INK); ctx.save(); ctx.strokeStyle = INK; ctx.lineWidth = 3;
  for (let i = 0; i < 5; i++) { ctx.beginPath(); ctx.moveTo(X0, YB - i * g); ctx.lineTo(X1, YB - i * g); ctx.stroke(); } ctx.restore();
  glyph(G.gClef, X0 + 30, yOf(2), 4 * g);
  const SH = [8, 5, 9, 6, 3, 7, 4], FL = [4, 7, 3, 6, 2, 5, 1], n = Math.abs(q.k), pos = q.k > 0 ? SH : FL;
  const sc = 0.6 + 0.4 * back(lt / 0.22), col = shown ? BLUE : INK;
  ctx.save(); ctx.translate(X0 + 230, 0); ctx.scale(sc, 1);
  for (let i = 0; i < n; i++) glyph(q.k > 0 ? G.sharp : G.flat, i * (q.k > 0 ? 1.15 : 1.0) * g, yOf(pos[i]), 4 * g, { color: col });
  if (n === 0) text("no sharps, no flats", 3.2 * g, yOf(4), { size: 40, weight: 800, color: GREY });
  ctx.restore();
  // timer
  if (!shown) { rrect(X0, 1255, (X1 - X0) * (1 - lt / REV), 14, 7, BLUE, 0.85); }
  else text(q.ans, W / 2, 1320, { size: 110, weight: 900, color: BLUE, alpha: ease((lt - REV) / 0.12) });
  // progress dots
  const ea = clamp((t - T.st[N]) / 0.25);
  if (ea > 0) text("how many did you get? comment /15 👇", W / 2, 1450, { size: 44, weight: 900, alpha: ease(ea) });
  else for (let j = 0; j < N; j++) { const x = W / 2 + (j - (N - 1) / 2) * 52; rrect(x - 12, 1460, 24, 24, 12, j < k || (j === k && shown) ? BLUE : "#3a3029"); }
  planCard(clamp((t - T.st[12]) / 0.4), 400, false);
  endCTA(clamp((t - (T.duration - 1.5)) / 0.3), 1660);
  if (t < T.duration - 1.5) brand();
};
window.__ready = true;
