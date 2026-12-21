// Scene for festive guess-the-grade / levels Shorts: title, 4 cards, keyboard, escalating effects, reveal, plan card, CTA.
import { setup, bg, text, rrect, brand, planCard, endCTA, ctx, W, H, BLUE, INK, GREY, clamp, ease, back } from "./bl.js";
import { snow, fxBegin, fxEnd, sparks, keyboard, pulses } from "./fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const U = T.ui, S = T.secs, KY = 1130;
const secAt = (t) => { let k = -1; S.forEach((s, i) => { if (t >= s.st - 0.05) k = i; }); return k; };
window.render = (t) => {
  bg(); snow(t, 0.16);
  const k = secAt(t), peek = t < S[0].st - 0.05, rev = t >= T.end - 0.02, L = peek ? 3 : Math.max(0, k);
  fxBegin(t, rev ? 3 : L, T.accents, T.downs);
  text(U.piece, W / 2, 230, { size: U.size || 74, weight: 900 });
  text(U.q || "guess the grade 🎹", W / 2, 330, { size: 62, weight: 900, color: BLUE });
  // cards
  S.forEach((s, i) => {
    const x = 60 + i * 245, y = 430, act = !peek && i === k && !rev, done = !peek && i < k;
    const a = rev ? ease((t - T.end - i * 0.08) / 0.25) : 0, ans = rev && a > 0;
    rrect(x, y, 225, 230, 28, ans ? BLUE : act ? "#3a2d1c" : "#241c14", 1, act || ans ? BLUE : "#5a4830");
    text(s.letter, x + 112, y + 70, { size: 70, weight: 900, color: ans ? "#14110E" : act ? BLUE : done ? INK : GREY });
    const lab = U.mode === "levels" ? s.label : ans ? `grade ${s.grade}` : "grade ?";
    text(lab, x + 112, y + 165, { size: U.mode === "levels" ? 32 : 40, weight: 900, color: ans ? "#14110E" : INK });
  });
  // big centre label
  if (peek) {
    const p = back(clamp(t / 0.25)); ctx.save(); ctx.translate(W / 2, 820); ctx.scale(p, p);
    rrect(-330, -70, 660, 140, 70, "#d9573f"); text(U.peek || "wait for this one 👀", 0, 2, { size: 52, weight: 900, color: "#fff" }); ctx.restore();
  } else if (!rev) {
    const s = S[k], lt = t - s.st, p = lt < 0.25 ? back(lt / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 830); ctx.scale(p, p);
    text(U.mode === "levels" ? s.label : s.letter, 0, 0, { size: U.mode === "levels" ? 110 : 190, weight: 900, color: BLUE }); ctx.restore();
    text(U.mode === "levels" ? `level ${k + 1}/4` : "which grade? 🤔", W / 2, 990, { size: 46, weight: 800, color: GREY });
  } else {
    text(U.revealText || "answers 🎁", W / 2, 840, { size: 96, weight: 900, color: BLUE, alpha: ease((t - T.end) / 0.25) });
  }
  const xOf = keyboard(t, T.notes, KY, rev ? 3 : L);
  const recentNotes = T.notes.filter((n) => t - n.t >= 0 && t - n.t < 0.7);
  pulses(t, rev ? 3 : L, recentNotes, xOf, KY - 30);
  sparks(t, rev ? 3 : L, recentNotes.filter((n, i) => i % 2 === 0).map((n) => [n.t, xOf(n.m), KY - 10]));
  fxEnd(t, rev ? 3 : L, T.downs);
  const pc = k === 3 && !rev ? clamp((t - S[3].st - 0.3) / 0.4) : 0;
  text(U.ask || "comment your guess A, B, C, D 👇", W / 2, 1420, { size: 46, weight: 900, alpha: rev ? 0 : 1 - pc });
  planCard(pc, 1350, false);
  endCTA(clamp((t - T.end - 0.15) / 0.3), 1640);
  if (!rev) brand();
};
window.__ready = true;
