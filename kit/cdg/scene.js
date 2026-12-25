// Guess the grade with THINK BEATS; T.rr false = all answers on the final chord (gx.py timing: secs[i].st / en / th).
import { setup, bg, text, rrect, brand, planCard, endCTA, ctx, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
import { snow, fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const U = T.ui, S = T.secs, KY = 1130, RED = "#d9573f";
const secAt = (t) => { let k = -1; S.forEach((s, i) => { if (t >= s.st - 0.05) k = i; }); return k; };
window.render = (t) => {
  bg(); snow(t, 0.16);
  const peek = t < S[0].st - 0.05, k = secAt(t), fin = t >= T.end - 0.02;
  const s = S[Math.max(0, k)], thinking = !peek && !fin && t >= s.en && t < s.th, revealed = (i) => !peek && (T.rr ? t >= S[i].th - 0.02 : t >= T.end + i * 0.12 - 0.02), RT = (i) => T.rr ? S[i].th : T.end + i * 0.12;
  const L = peek ? 3 : fin ? 3 : Math.max(0, k);
  fxBegin(t, L, T.accents, T.downs);
  text(U.piece, W / 2, 230, { size: U.size || 74, weight: 900 });
  text(U.q || "guess the grade 🎹", W / 2, 330, { size: 62, weight: 900, color: BLUE });
  S.forEach((c, i) => {
    const x = 60 + i * 245, y = 430, act = !peek && !fin && i === k && !revealed(i), ans = revealed(i);
    const a = ans ? back(clamp((t - RT(i)) / 0.3)) : 1;
    ctx.save(); ctx.translate(x + 112, y + 115); ctx.scale(a, a); ctx.translate(-(x + 112), -(y + 115));
    rrect(x, y, 225, 230, 28, ans ? BLUE : act ? "#3a2d1c" : "#241c14", 1, act || ans ? BLUE : "#5a4830");
    text(c.letter, x + 112, y + 70, { size: 70, weight: 900, color: ans ? "#14110E" : act ? BLUE : GREY });
    text(ans ? `grade ${c.grade}` : "grade ?", x + 112, y + 165, { size: 40, weight: 900, color: ans ? "#14110E" : INK });
    ctx.restore();
  });
  if (peek) {
    const p = back(clamp(t / 0.25)); ctx.save(); ctx.translate(W / 2, 820); ctx.scale(p, p);
    rrect(-330, -70, 660, 140, 70, RED); text("hardest one 👀 wait for it", 0, 2, { size: 50, weight: 900, color: "#fff" }); ctx.restore();
  } else if (fin) {
    const p = back(clamp((t - T.end) / 0.3)); ctx.save(); ctx.translate(W / 2, 820); ctx.scale(p, p);
    text(T.rr ? `${s.letter} = grade ${s.grade}!` : "answers 👆", 0, 0, { size: 120, weight: 900, color: BLUE }); ctx.restore();
    text("how many did you get? /4", W / 2, 990, { size: 50, weight: 800, color: INK, alpha: ease((t - T.end - 0.2) / 0.3) });
  } else if (thinking) {
    const f = clamp((t - s.en) / (s.th - s.en)), p = back(clamp((t - s.en) / 0.2));
    ctx.save(); ctx.translate(W / 2, 800); ctx.scale(p, p);
    text(`${s.letter}: which grade? 🤔`, 0, 0, { size: 84, weight: 900, color: INK }); ctx.restore();
    rrect(190, 900, 700, 34, 17, "#3a2d1c");
    rrect(190, 900, Math.max(34, 700 * (1 - f)), 34, 17, f > 0.66 ? RED : BLUE);
    text(T.rr ? "pick now… 1 to 8" : "remember your answer… 1 to 8", W / 2, 1000, { size: 46, weight: 800, color: GREY });
  } else if (T.rr && k > 0 && t < s.st + 0.6) {  // just after a reveal, the next round starts: show last answer briefly
    const pv = S[k - 1]; text(`${pv.letter} = grade ${pv.grade} ✅`, W / 2, 820, { size: 96, weight: 900, color: BLUE, alpha: 1 - clamp((t - s.st - 0.3) / 0.3) });
    text("next: " + s.letter, W / 2, 990, { size: 46, weight: 800, color: GREY, alpha: 1 - clamp((t - s.st - 0.3) / 0.3) });
  } else if (k >= 0 && t < s.en) {
    const lt = t - s.st, p = lt < 0.25 ? back(lt / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 830); ctx.scale(p, p);
    text(s.letter, 0, 0, { size: 190, weight: 900, color: BLUE }); ctx.restore();
    text("listen… 🎧", W / 2, 990, { size: 46, weight: 800, color: GREY });
  } else if (k >= 0 && T.rr) { // between reveal and next start (gap)
    text(`${s.letter} = grade ${s.grade} ✅`, W / 2, 820, { size: 96, weight: 900, color: BLUE });
  }
  const xOf = keyboard(t, T.notes, KY, L);
  const recentNotes = T.notes.filter((n) => t - n.t >= 0 && t - n.t < 0.7);
  pulses(t, L, recentNotes, xOf, KY - 30);
  sparks(t, L, recentNotes.filter((n, i) => i % 2 === 0).map((n) => [n.t, xOf(n.m), KY - 10]));
  fxEnd(t, L, T.downs);
  const pc = k === 3 && !fin ? clamp((t - S[3].st - 0.3) / 0.4) : 0;
  text("comment your score /4 👇", W / 2, 1420, { size: 46, weight: 900, alpha: fin ? 0 : 1 - pc });
  planCard(pc, 1350, false);
  endCTA(clamp((t - T.end - 0.25) / 0.3), 1640);
  if (!fin) brand();
};
window.__ready = true;
