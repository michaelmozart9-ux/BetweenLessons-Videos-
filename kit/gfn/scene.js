import { setup, bg, text, rrect, brand, planCard, endCTA, ctx, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
import { snow, fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RS = T.rounds, KY = 1180, RED = "#d9573f";
window.render = (t) => {
  bg();
  const NR = RS.length, LAST = NR - 1; const peek = t < RS[0].st - 0.05; let k = 0; RS.forEach((r, i) => { if (t >= r.st - 0.05) k = i; });
  const R = RS[k], fin = t >= T.end - 0.02, L = peek ? 3 : fin ? 3 : [0, 1, 1, 2, 2, 3][k];
    snow(t, 0.14);
  fxBegin(t, L, T.accents, T.downs);
  text("guess the carol 🎄", W / 2, 220, { size: 78, weight: 900 });
  text("…from FEWER and FEWER notes 😈", W / 2, 315, { size: 54, weight: 900, color: BLUE });
  if (peek) {
    const p = back(clamp(t / 0.25)); ctx.save(); ctx.translate(W / 2, 470); ctx.scale(p, p);
    rrect(-360, -65, 720, 130, 65, RED); text("round 6 · 2 notes 👀", 0, 2, { size: 56, weight: 900, color: "#fff" }); ctx.restore();
  } else {
    const lt = t - R.st, p = lt < 0.25 ? back(lt / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 470); ctx.scale(p, p);
    rrect(-330, -60, 660, 120, 60, k === LAST ? RED : BLUE); text(`round ${k + 1}/6 · ${R.n} notes`, 0, 2, { size: 54, weight: 900, color: k === LAST ? "#fff" : "#14110E" }); ctx.restore();
  }
  const rv = !peek && t >= R.rev - 0.02, ra = rv ? ease((t - R.rev) / 0.22) : 0;
  const opts = (peek ? RS[LAST] : R).opts;
  opts.forEach((s, i) => {
    const x = 60 + (i % 2) * 490, y = 590 + Math.floor(i / 2) * 200, ok = rv && s === R.ans;
    rrect(x, y, 470, 180, 30, ok ? BLUE : "#2a2119", rv && !ok ? 1 - 0.6 * ra : 1, ok ? BLUE : "#6b5738");
    text("ABCD"[i], x + 50, y + 90, { size: 58, weight: 900, color: ok ? "#14110E" : BLUE, alpha: rv && !ok ? 1 - 0.6 * ra : 1 });
    text(s, x + 265, y + 90, { size: 38, weight: 800, color: ok ? "#14110E" : INK, alpha: rv && !ok ? 1 - 0.6 * ra : 1 });
  });
  const xOf = keyboard(t, T.notes, KY, L, { lo: 36, hi: 84 });
  const rec = T.notes.filter((n) => t - n.t >= 0 && t - n.t < 0.7);
  pulses(t, L, rec, xOf, KY - 30);
  sparks(t, L, rec.filter((n, i) => i % 2 === 0).map((n) => [n.t, xOf(n.m), KY - 10]));
  fxEnd(t, L, T.downs);
  // darker each round: vignette
  const dark = 0; if (dark > 0) { const g = ctx.createRadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 1100); g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(1, `rgba(0,0,0,${dark})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
  const pc = k >= LAST - 1 && !peek && !fin ? clamp((t - RS[LAST - 1].st - 0.2) / 0.4) : 0;
  text("how many did you get? /6 👇", W / 2, 1470, { size: 46, weight: 900, alpha: fin ? 0 : 1 - pc });
  planCard(pc, 1400, false);
  endCTA(clamp((t - T.end - 0.15) / 0.3), 1660);
  if (!fin) brand();
};
window.__ready = true;
