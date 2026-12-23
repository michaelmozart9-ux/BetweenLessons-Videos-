import { setup, bg, text, rrect, brand, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
import { fxBegin, fxEnd, sparks, snow, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", N = T.levels.length, HX = 230, LY = 1010;
function lane(taps, lt, lvl, col) {
  let g = 9; for (let k = 1; k < taps.length; k++) g = Math.min(g, taps[k] - taps[k - 1]); const SPD = Math.max(520, 96 / g), R = Math.min(44, g * SPD * 0.42);
  rrect(40, LY - 90, W - 80, 180, 90, "#211a13", 1, "#4d3b27");
  // hit ring
  let hit = 0; for (const x of taps) { const d = lt - x; if (d >= 0 && d < 0.3) hit = Math.max(hit, 1 - d / 0.3); }
  ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = 8 + 6 * hit; ctx.beginPath(); ctx.arc(HX, LY, 62 + 14 * hit, 0, 6.283); ctx.stroke(); ctx.restore();
  for (const x of taps) { const px = HX + (x - lt) * SPD; if (px < HX - 10 || px > W + 60) continue; const near = clamp(1 - (px - HX) / 500);
    ctx.save(); ctx.beginPath(); ctx.arc(px, LY, R, 0, 6.283); ctx.fillStyle = near > 0.9 ? col : "#E9C98A"; ctx.globalAlpha = 0.55 + 0.45 * near; ctx.fill(); ctx.restore(); }
  if (hit > 0) { ctx.save(); ctx.globalAlpha = hit; ctx.beginPath(); ctx.arc(HX, LY, 50, 0, 6.283); ctx.fillStyle = col; ctx.fill(); ctx.restore(); }
  text("☝️", HX, LY + 4 + (hit > 0.7 ? 8 : 0), { size: 70 });
  return hit;
}
window.render = (t) => {
  bg();
  const peek = t < T.peek - 1e-6, done = t >= T.end; let r = 0; while (r < N - 1 && t >= T.levels[r + 1].st - 1e-6) r++;
  if (peek) r = N - 1;
  const L = T.levels[r], lt = peek ? t : t - L.t0, last = r === N - 1 && !peek, lvl = done ? 1 : peek ? 3 : r;
  const taps = peek ? T.peekTaps : L.taps, notes = peek ? T.peekNotes : L.notes, abs = taps.map((x) => (peek ? x : x + L.t0)), downs = abs.filter((_, k) => k % 4 === 0);
  fxBegin(t, lvl, abs, downs);
  snow(t, 0.12, 26);
  text("tap along with one finger ☝️", W / 2, 205, { size: 62, weight: 900 });
  text("your level = your 2027 piece 🎆", W / 2, 290, { size: 62, weight: 900, color: BLUE });
  const cp = !peek && t - L.st < 0.25 ? back((t - L.st) / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 430); ctx.scale(cp, cp);
  const col = r === N - 1 ? RED : BLUE; rrect(-330, -50, 660, 100, 50, col);
  text(peek ? "level 4 👀 wait for it" : done ? "which one is yours? 👇" : `level ${r + 1}/4 · ${L.lab}`, 0, 2, { size: 48, weight: 900, color: "#14110E" }); ctx.restore();
  // piece name
  const np = peek ? 1 : back(clamp((t - L.st) / 0.3)); ctx.save(); ctx.translate(W / 2, 620); ctx.scale(np, np);
  text(done ? "Turkish March" : L.name, 0, 0, { size: L.name.length > 18 && !done ? 74 : 92, weight: 900, color: "#ffd98a" });
  text(`${done ? "Mozart" : L.who}`, 0, 90, { size: 44, weight: 800, color: GREY }); ctx.restore();
  const hit = done ? 0 : lane(taps, lt, lvl, col);
  // progress dots
  for (let j = 0; j < N; j++) rrect(W / 2 + (j - (N - 1) / 2) * 110 - 45, 1150, 90, 16, 8, !peek && (j <= r || done) ? (j === N - 1 ? RED : BLUE) : "#3a3029");
  const xOf = keyboard(done ? 99 : t, done ? [] : notes.map((n) => ({ ...n })), 1230, lvl, { lo: 55, hi: 86, h: 200 });
  if (done) { /* final chord lit */ const f = keyboard(0, [57, 60, 64, 69, 72, 76, 81].map((m) => ({ m, t: 0, d: 9 })), 1230, 1, { lo: 55, hi: 86, h: 200 }); }
  pulses(t, lvl, notes, xOf, 1210);
  sparks(t, lvl, notes.filter((n) => n.t <= t).slice(-4).map((n) => [n.t, xOf(n.m), 1220]));
  const pl = last ? clamp((t - L.t0 - 0.8) / 0.35) : 0;
  if (!done && !pl) { text("which level could you keep up? 1–4 👇", W / 2, 1530, { size: 48, weight: 900 }); text("tap your phone, a table, or your knee", W / 2, 1600, { size: 36, weight: 800, color: GREY }); }
  if (pl > 0 && !done) { const a = ease(pl), x = 90 + (1 - a) * 300, y = 1470; ctx.save(); ctx.globalAlpha = a; rrect(x, y, 900, 200, 30, CARD, a, "rgba(224,168,75,.5)");
    text("your 2027 piece? your plan", x + 36, y + 48, { size: 36, weight: 900, color: BLUE, align: "left", alpha: a }); text("example", x + 864, y + 48, { size: 26, weight: 800, color: GREY, align: "right", alpha: a });
    text("week 1: right hand · tempo 40%", x + 36, y + 108, { size: 38, weight: 900, align: "left", alpha: a });
    text("one milestone a week · 6 weeks", x + 36, y + 162, { size: 32, weight: 800, color: GREY, align: "left", alpha: a }); ctx.restore(); }
  fxEnd(t, lvl, downs);
  endCTA(clamp((t - T.end) / 0.3), 1640);
  if (!done) brand();
};
window.__ready = true;
