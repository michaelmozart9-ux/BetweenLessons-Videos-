import { setup, bg, text, glyph, rect, rrect, brand, planCard, endCTA, ctx, G, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const g = 60, YB = 1195, X0 = 130, X1 = 950, NX = 600;
const yOf = (s) => YB - s * g / 2;
// where each symbol sits: [glyph, x offset from the note (in g, centred), staff step]
const SYM = { sharp: ["", -1.35, 5], rest: ["", 0, 4], stacc: ["", 0, 6.6], ferm: ["", 0, 9.2], ped: ["", 0, -4.6], trill: ["", 0, 9.4],
  turn: ["", 0, 9.6], segno: ["", 0, 9.2, 2.7], dflat: ["", -1.6, 4], mord: ["", 0, 9.6], "15ma": ["", 0.4, 9.2, 3.4] };
window.render = (t) => {
  bg();
  const N = T.q.length; let k = 0; while (k < N - 1 && t >= T.st[k + 1]) k++;
  const lt = t - T.st[k], q = T.q[k], lv = Math.floor(k / 3), shown = t >= T.rev[k];
  text("name the symbol:\neasy → impossible", W / 2, 270, { size: 74, weight: 900 });
  const cp = k % 3 === 0 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 712); ctx.scale(cp, cp);
  rrect(-260, -46, 520, 92, 46, lv === 3 ? "#d9573f" : BLUE); text(`${T.levels[lv]} · ${k + 1}/${N}`, 0, 2, { size: 44, weight: 900, color: "#14110E" }); ctx.restore();
  ctx.save(); ctx.strokeStyle = INK; ctx.lineWidth = 3;
  for (let i = 0; i < 5; i++) { ctx.beginPath(); ctx.moveTo(X0, YB - i * g); ctx.lineTo(X1, YB - i * g); ctx.stroke(); } ctx.restore();
  const pop = 0.55 + 0.45 * back(lt / 0.22);
  if (q.id === "clef") { ctx.save(); ctx.translate(W / 2, yOf(2)); ctx.scale(pop, pop); glyph(G.gClef, 0, 0, 4 * g, { color: BLUE, align: "center" }); ctx.restore(); }
  else glyph(G.gClef, X0 + 25, yOf(2), 4 * g);
  if (q.s !== null) {
    const y = yOf(q.s), up = q.s < 4; glyph(G.black, NX - 0.59 * g, y, 4 * g);
    if (up) rect(NX + 0.59 * g - 6, yOf(q.s + 7), 6, 3.5 * g - 8, INK); else rect(NX - 0.59 * g, y + 8, 6, 3.5 * g - 8, INK);
  }
  const m = SYM[q.id]; if (m) { ctx.save(); ctx.translate(NX + m[1] * g, yOf(m[2])); ctx.scale(pop, pop); glyph(m[0], 0, 0, (m[3] || 4) * g, { color: BLUE, align: "center" }); ctx.restore(); }
  if (!shown) rrect(X0, 1410, (X1 - X0) * (1 - clamp(lt / (T.rev[k] - T.st[k]))), 14, 7, BLUE, 0.85);
  else { const a = ease((t - T.rev[k]) / 0.1); text(q.ans, W / 2, 1410, { size: 104, weight: 900, color: BLUE, alpha: a }); text(q.mean, W / 2, 1490, { size: 46, weight: 800, color: INK, alpha: a }); }
  const ea = clamp((t - T.st[N]) / 0.2);
  if (ea <= 0) for (let j = 0; j < N; j++) { const x = W / 2 + (j - (N - 1) / 2) * 56; rrect(x - 12, 1562, 24, 24, 12, j < k || (j === k && shown) ? BLUE : "#3a3029"); }
  else text(`your score /${N}? comment 👇`, W / 2, 1562, { size: 46, weight: 900, alpha: ease(ea) });
  planCard(clamp((t - T.st[9]) / 0.4), 380, false);
  endCTA(clamp((t - T.st[N]) / 0.3), 1722);
  if (ea <= 0) brand();
};
window.__ready = true;
