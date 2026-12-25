// Levels scene: 4 level cards (secs[i].label), keyboard, escalating effects per level, plan card in level 4, CTA on the final chord.
import { setup, bg, text, rrect, brand, planCard, endCTA, ctx, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
import { snow, fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const U = T.ui, S = T.secs, KY = 1130, RED = "#d9573f";
const SUB = ["the same finger for every note ☝️", "+ one bass note ✌️", "the real left hand 🎹", "octaves + 16ths 🔥"];
const secAt = (t) => { let k = -1; S.forEach((s, i) => { if (t >= s.st - 0.05) k = i; }); return k; };
window.render = (t) => {
  bg(); snow(t, 0.12);
  const k = secAt(t), peek = t < S[0].st - 0.05, fin = t >= T.end - 0.02, L = peek || fin ? 3 : Math.max(0, k);
  fxBegin(t, L, T.accents, T.downs);
  text(U.piece, W / 2, 220, { size: 76, weight: 900 });
  text(U.q, W / 2, 318, { size: 62, weight: 900, color: BLUE });
  S.forEach((s, i) => {
    const x = 60 + i * 245, y = 410, act = !peek && !fin && i === k, done = !peek && (i < k || fin);
    rrect(x, y, 225, 200, 28, act ? "#3a2d1c" : done ? "#2c2218" : "#241c14", 1, act ? BLUE : "#5a4830");
    text(s.letter, x + 112, y + 62, { size: 60, weight: 900, color: act ? BLUE : done ? INK : GREY });
    text(s.label, x + 112, y + 145, { size: 36, weight: 900, color: act ? INK : GREY });
  });
  if (peek) {
    const p = back(clamp(t / 0.25)); ctx.save(); ctx.translate(W / 2, 800); ctx.scale(p, p);
    rrect(-330, -70, 660, 140, 70, RED); text("Grade 8 👀 wait for it", 0, 2, { size: 52, weight: 900, color: "#fff" }); ctx.restore();
  } else if (fin) {
    const p = back(clamp((t - T.end) / 0.3)); ctx.save(); ctx.translate(W / 2, 790); ctx.scale(p, p);
    text("which level can you play? 👇", 0, 0, { size: 70, weight: 900, color: BLUE }); ctx.restore();
  } else {
    const s = S[k], lt = t - s.st, p = lt < 0.25 ? back(lt / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 800); ctx.scale(p, p);
    text(s.label, 0, 0, { size: 140, weight: 900, color: BLUE }); ctx.restore();
    text(SUB[k], W / 2, 960, { size: 46, weight: 800, color: GREY });
  }
  const xOf = keyboard(t, T.notes, KY, L);
  const recent = T.notes.filter((n) => t - n.t >= 0 && t - n.t < 0.7);
  pulses(t, L, recent, xOf, KY - 30);
  sparks(t, L, recent.filter((n, i) => i % 3 === 0).map((n) => [n.t, xOf(n.m), KY - 10]));
  fxEnd(t, L, T.downs);
  const pc = k === 3 && !fin ? clamp((t - S[3].st - 0.3) / 0.4) : 0;
  text("which level are you? comment 1–4 👇", W / 2, 1420, { size: 44, weight: 900, alpha: fin ? 0 : 1 - pc });
  planCard(pc, 1350, false);
  endCTA(clamp((t - T.end - 0.2) / 0.3), 1640);
  if (!fin) brand();
};
window.__ready = true;
