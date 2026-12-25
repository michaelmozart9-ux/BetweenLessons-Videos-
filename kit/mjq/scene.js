// Guess the piece... in MAJOR: rounds[i] = {st, en (major ends), th (answer + real minor), rv}; think beat between en and th.
import { setup, bg, text, rrect, brand, planCard, endCTA, ctx, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
import { snow, fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const R = T.rounds, KY = 1130, RED = "#d9573f";
const rAt = (t) => { let k = -1; R.forEach((r, i) => { if (t >= r.st - 0.05) k = i; }); return k; };
window.render = (t) => {
  bg(); snow(t, 0.14);
  const peek = t < R[0].st - 0.05, k = rAt(t), fin = t >= T.end - 0.02, r = R[Math.max(0, k)];
  const L = peek || fin ? 3 : [0, 2, 3][Math.max(0, k)];
  fxBegin(t, L, T.accents, T.downs);
  text("guess the piece…", W / 2, 220, { size: 70, weight: 900 });
  text("…but it's in MAJOR 😇", W / 2, 315, { size: 66, weight: 900, color: BLUE });
  R.forEach((c, i) => {  // round chips
    const x = W / 2 - 330 + i * 230, y = 400, done = !peek && (t >= c.th - 0.02), act = !peek && i === k && !done;
    rrect(x, y, 200, 90, 45, done ? BLUE : act ? "#3a2d1c" : "#241c14", 1, act || done ? BLUE : "#5a4830");
    text(done ? "✓ " + (i + 1) : String(i + 1), x + 100, y + 47, { size: 44, weight: 900, color: done ? "#14110E" : act ? BLUE : GREY });
  });
  if (peek) {
    const p = back(clamp(t / 0.25)); ctx.save(); ctx.translate(W / 2, 760); ctx.scale(p, p);
    rrect(-340, -70, 680, 140, 70, RED); text("round 3 👀 the hardest", 0, 2, { size: 52, weight: 900, color: "#fff" }); ctx.restore();
  } else if (fin) {
    const p = back(clamp((t - T.end) / 0.3)); ctx.save(); ctx.translate(W / 2, 740); ctx.scale(p, p);
    text("major or minor? 👇", 0, 0, { size: 96, weight: 900, color: BLUE }); ctx.restore();
    text("how many did you get? /3", W / 2, 880, { size: 50, weight: 800, alpha: ease((t - T.end - 0.2) / 0.3) });
  } else if (t < r.en) {
    const lt = t - r.st, p = lt < 0.25 ? back(lt / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 760); ctx.scale(p, p);
    text("?", 0, 0, { size: 220, weight: 900, color: BLUE }); ctx.restore();
    text(["easy 🙂", "medium 😬", "hard 💀"][k] + " · listen 🎧", W / 2, 930, { size: 50, weight: 800, color: GREY });
  } else if (t < r.th) {
    const f = clamp((t - r.en) / (r.th - r.en)), p = back(clamp((t - r.en) / 0.2));
    ctx.save(); ctx.translate(W / 2, 720); ctx.scale(p, p); text("which piece? 🤔", 0, 0, { size: 90, weight: 900 }); ctx.restore();
    rrect(190, 820, 700, 34, 17, "#3a2d1c"); rrect(190, 820, Math.max(34, 700 * (1 - f)), 34, 17, f > 0.66 ? RED : BLUE);
    text("say it before the answer…", W / 2, 920, { size: 46, weight: 800, color: GREY });
  } else {
    const p = back(clamp((t - r.th) / 0.3)); ctx.save(); ctx.translate(W / 2, 700); ctx.scale(p, p);
    text(r.ans, 0, 0, { size: r.ans.includes("\n") ? 74 : 92, weight: 900, color: BLUE }); ctx.restore();
    text("the real one (minor) 😈", W / 2, 930, { size: 48, weight: 800, alpha: ease((t - r.th - 0.15) / 0.25) });
  }
  const xOf = keyboard(t, T.notes, KY, L);
  const recent = T.notes.filter((n) => t - n.t >= 0 && t - n.t < 0.7);
  pulses(t, L, recent, xOf, KY - 30);
  sparks(t, L, recent.filter((n, i) => i % 2 === 0).map((n) => [n.t, xOf(n.m), KY - 10]));
  fxEnd(t, L, T.downs);
  const pc = k === 2 && !fin ? clamp((t - R[2].st - 0.3) / 0.4) : 0;
  text("comment your score /3 👇", W / 2, 1420, { size: 46, weight: 900, alpha: fin ? 0 : 1 - pc });
  planCard(pc, 1350, false);
  endCTA(clamp((t - T.end - 0.25) / 0.3), 1640);
  if (!fin) brand();
};
window.__ready = true;
