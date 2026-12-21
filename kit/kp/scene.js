import { setup, bg, text, rrect, brand, planCard, endCTA, ctx, W, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
import { fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const R = T.rounds, RED = "#d9573f", KY = 1165, BX = 70, BY = 545, BW = 940, BH = 460;
const GRID = { 1: [1, 1], 2: [2, 1], 10: [5, 2], 100: [20, 5], 1000: [50, 20] }, LOUD = { 1: "1×", 2: "1.2×", 10: "2×", 100: "4×", 1000: "8×" };
const rnd = (i) => { const x = Math.sin(i * 12.9898 + 78.233) * 43758.5453; return x - Math.floor(x); };
function piano(cx, cy, w, h, a) {                   // tiny upright piano icon, a = how freshly it was struck
  const c = `rgb(${120 + 120 * a | 0},${84 + 110 * a | 0},${44 + 50 * a | 0})`;
  if (w < 22) { ctx.fillStyle = c; ctx.fillRect(cx - w / 2, cy - h / 2, w, h * 0.62); ctx.fillStyle = a > 0.3 ? "#fff6dc" : "#cfc2a8"; ctx.fillRect(cx - w / 2, cy + h * 0.12, w, h * 0.38); return; }
  rrect(cx - w / 2, cy - h / 2, w, h, w * 0.05, c); rrect(cx - w * 0.44, cy + h * 0.05, w * 0.88, h * 0.28, w * 0.02, "#efe6d2");
  ctx.fillStyle = "#1a1510"; for (let k = 1; k < 10; k++) if (k !== 3 && k !== 7) ctx.fillRect(cx - w * 0.44 + (w * 0.88 * k) / 10 - w * 0.02, cy + h * 0.05, w * 0.04, h * 0.17);
}
window.render = (t) => {
  bg();
  const peek = t < T.peek - 0.02, fin = t >= T.end - 0.02; let i = 0; while (i < 4 && t >= R[i + 1].st - 1e-6) i++;
  if (peek) i = 4; const N = R[i].n, lt = peek ? t : t - R[i].st, L = [0, 1, 1, 2, 3][i];
  fxBegin(t, L, T.accents, T.downs);
  text("Beethoven's 5th", W / 2, 215, { size: 92, weight: 900 });
  text("on 1 → 1,000 pianos", W / 2, 312, { size: 64, weight: 900, color: BLUE });
  { const p = lt < 0.25 && t > 0.3 ? back(lt / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 440); ctx.scale(p, p);
    rrect(-300, -56, 600, 112, 56, peek ? RED : BLUE); text(peek ? "wait for 1,000 👀" : `${N.toLocaleString("en-US")} piano${N > 1 ? "s" : ""}`, 0, 3, { size: peek ? 58 : 70, weight: 900, color: peek ? "#fff" : "#14110E" }); ctx.restore(); }
  // the orchestra of pianos: each one flashes at its own tiny delay
  const [cols, rows] = GRID[N], cw = Math.min(BW / cols, 420), ch = Math.min(BH / rows, cw * 1.0 > BH / rows ? BH / rows : cw * 0.92), gx = W / 2 - (cw * cols) / 2, gy = BY + BH / 2 - (ch * rows) / 2;
  const ns = T.notes.filter((n) => n.r === (peek ? -1 : i) && t - n.t > -0.1 && t - n.t < 0.6), sp = 0.006 + 0.014 * Math.log10(N);
  for (let k = 0; k < N; k++) {
    const c = k % cols, r = (k / cols) | 0, born = clamp((lt - rnd(k) * 0.12) / 0.1); if (!born && !peek) continue;
    let a = 0; for (const n of ns) { const d = t - n.t - (rnd(k * 3 + 1) - 0.5) * 4 * sp; if (d >= 0) a = Math.max(a, Math.exp(-d * 6)); }
    const s = (0.82 + 0.12 * a) * (peek ? 1 : born); piano(gx + (c + 0.5) * cw, gy + (r + 0.5) * ch, cw * s, ch * s, a);
  }
  if (!peek) { const show = ease((lt - (i === 4 ? 1.0 : 0.3)) / 0.25);
    text(i === 4 ? "sounds only 8× as loud 🤯" : `sounds ${LOUD[N]} as loud`, W / 2, 1052, { size: i === 4 ? 72 : 56, weight: 900, color: i === 4 ? BLUE : INK, alpha: show });
    if (i === 4) text("+30 dB. every +10 dB sounds about twice as loud", W / 2, 1112, { size: 34, weight: 700, color: GREY, alpha: show }); }
  const xOf = keyboard(t, T.notes, KY, L, { lo: 36, hi: 84, h: 170 });
  const rec = T.notes.filter((n) => t - n.t >= 0 && t - n.t < 0.7);
  pulses(t, L, rec, xOf, KY - 26); sparks(t, L, rec.map((n) => [n.t, xOf(n.m), KY - 10]));
  fxEnd(t, L, T.downs);
  const pc = i === 4 && !peek && !fin ? clamp((lt - 0.2) / 0.4) : 0;
  text("how much louder are 1,000 pianos?\ncomment your guess 👇", W / 2, 1450, { size: 50, weight: 900, alpha: fin || pc > 0 ? 0 : 1 });
  text("first played in Vienna\n22 December 1808 🎂", 315, 1490, { size: 40, weight: 900, color: BLUE, alpha: fin ? 0 : ease(pc) });
  planCard(pc, 1375, false);
  endCTA(fin ? clamp((t - T.end) / 0.3) : 0, 1530);
  text("simulation · volume squeezed to save your phone 😅", W / 2, 1688, { size: 30, weight: 700, color: GREY });
  if (!fin) brand();
};
window.__ready = true;
