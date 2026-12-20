import { setup, bg, text, rrect, rect, brand, planCard, endCTA, ctx, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
import { fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const LV = [0, 0, 1, 2, 2, 3], N = T.levels.length, CX = W / 2, CY = 1010;
window.render = (t0) => {
  bg();
  const peek = t0 < T.t0 - 0.05, fin = t0 >= T.end - 0.02;
  let i = 0; for (let k = 0; k < N; k++) if (t0 >= T.levels[k].start - 1e-3) i = k;
  if (peek) i = N - 1;
  const lv = T.levels[i], L = fin ? 3 : LV[i];
  fxBegin(t0, L, T.accents, T.downs);
  text("how fast can your\nfinger tap? 👆", W / 2, 300, { size: 76, weight: 900 });
  text("tap along on your screen", W / 2, 470, { size: 40, weight: 700, color: GREY });
  // level chip + rate
  const bee = i === N - 1;
  const lab = peek ? "level 6 👀" : `level ${i + 1} / 6`;
  ctx.save(); const pp = peek ? back(clamp(t0 / 0.25)) : 1; ctx.translate(W / 2, 600); ctx.scale(pp, pp);
  rrect(-230, -50, 460, 100, 50, peek ? "#d9573f" : (bee ? BLUE : "#3a2f24")); text(lab, 0, 2, { size: 48, weight: 900, color: peek ? "#fff" : (bee ? "#14110E" : INK) }); ctx.restore();
  const rateTxt = bee ? `${T.bee_rate.toFixed(1)} notes/sec` : `${lv.rate} taps/sec`;
  text(rateTxt, W / 2, 730, { size: bee ? 84 : 78, weight: 900, color: bee ? BLUE : INK });
  if (bee && !peek) text("🐝 flight of the bumblebee", W / 2, 798, { size: 42, weight: 800, color: BLUE });
  // tap target pulses on each tap
  let hit = 0, cnt = 0; for (const tp of lv.taps) { const d = t0 - tp; if (d >= 0) { cnt++; if (d < 0.18) hit = Math.max(hit, 1 - d / 0.18); } }
  if (peek) { hit = 0; for (const tp of lv.taps) { const d = t0 - (tp - lv.start); if (d >= 0 && d < 0.18) hit = Math.max(hit, 1 - d / 0.18); } }
  const r = 150 + 26 * hit;
  ctx.save(); if (L >= 1 && hit) { ctx.shadowColor = BLUE; ctx.shadowBlur = 20 + 30 * L * hit; }
  ctx.globalAlpha = 0.18 + 0.5 * hit; ctx.fillStyle = BLUE; ctx.beginPath(); ctx.arc(CX, CY, r, 0, 6.283); ctx.fill();
  ctx.globalAlpha = 1; ctx.lineWidth = 8; ctx.strokeStyle = BLUE; ctx.beginPath(); ctx.arc(CX, CY, r, 0, 6.283); ctx.stroke(); ctx.restore();
  text("👆", CX, CY + 6, { size: 120, weight: 900 });
  // keyboard
  const nt = peek ? T.notes.filter((n) => n.t < T.t0).map((n) => n) : T.notes;
  const xOf = keyboard(t0, nt, 1290, L, { lo: 48, hi: 84, h: 210 });
  pulses(t0, L, nt, xOf, 1270);
  const sp = []; if (!peek && L >= 2) lv.taps.forEach((tp, k) => { if (k % 2 === 0) sp.push([tp, CX, CY - r]); });
  sparks(t0, L, sp);
  fxEnd(t0, L, T.downs);
  planCard(bee && !peek && !fin ? clamp((t0 - lv.start - 0.3) / 0.4) : 0, 1540, true);
  if (fin) {
    const a = ease(clamp((t0 - T.end) / 0.25)); ctx.save(); ctx.globalAlpha = a;
    rrect(90, 1440, W - 180, 110, 30, "#241c14", 1, "rgba(224,168,75,.6)");
    text("how many levels did you keep up with? 1–6 👇", W / 2, 1497, { size: 33, weight: 900 }); ctx.restore();
  }
  endCTA(clamp((t0 - (T.end + 0.1)) / 0.3), 1690);
  if (!fin && !(bee && !peek)) brand();
};
window.__ready = true;
