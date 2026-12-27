// Guess the piece from ONLY the left hand: rounds[i] = {st, en (left hand ends), th (answer + right hand joins), rv}; think beat between en and th.
import { setup, bg, text, rrect, brand, endCTA, ctx, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
import { snow, fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const R = T.rounds, KY = 1130, RED = "#d9573f";
const rAt = (t) => { let k = -1; R.forEach((r, i) => { if (t >= r.st - 0.05) k = i; }); return k; };
function lhCard(p, y) {
  if (p <= 0) return; const a = ease(p), x = W - 40 - 470 + (1 - a) * 520; ctx.save(); ctx.globalAlpha = a;
  ctx.shadowColor = "rgba(0,0,0,.5)"; ctx.shadowBlur = 30; rrect(x, y, 470, 250, 28, "#241c14", 1, "rgba(224,168,75,.45)"); ctx.shadowBlur = 0;
  text("your plan · week 1 · day 1", x + 30, y + 44, { size: 26, weight: 800, color: BLUE, align: "left" });
  ["warm-up", "main work: left hand alone", "run-through"].forEach((s, i) => {
    rrect(x + 30, y + 78 + i * 46, 20, 20, 6, i === 1 ? BLUE : "#4a3f33");
    text(s, x + 64, y + 88 + i * 46, { size: 27, weight: 700, align: "left" });
  });
  text("tempo target 40% (example)", x + 30, y + 222, { size: 25, weight: 700, color: GREY, align: "left" });
  ctx.restore();
}
window.render = (t) => {
  bg(); snow(t, 0.14);
  const peek = t < R[0].st - 0.05, k = rAt(t), fin = t >= T.end - 0.02, r = R[Math.max(0, k)];
  const L = peek || fin ? 3 : [0, 2, 3][Math.max(0, k)];
  fxBegin(t, L, T.accents, T.downs);
  text("guess the piece…", W / 2, 220, { size: 70, weight: 900 });
  text("…from ONLY the left hand 🖐️", W / 2, 315, { size: 62, weight: 900, color: BLUE });
  R.forEach((c, i) => {  // round chips
    const x = W / 2 - 330 + i * 230, y = 400, done = !peek && (t >= c.th - 0.02), act = !peek && i === k && !done;
    rrect(x, y, 200, 90, 45, done ? BLUE : act ? "#3a2d1c" : "#241c14", 1, act || done ? BLUE : "#5a4830");
    text(done ? "✓ " + (i + 1) : String(i + 1), x + 100, y + 47, { size: 44, weight: 900, color: done ? "#14110E" : act ? BLUE : GREY });
  });
  if (peek) {
    const p = back(clamp(t / 0.25)); ctx.save(); ctx.translate(W / 2, 760); ctx.scale(p, p);
    rrect(-360, -70, 720, 140, 70, RED); text("round 3 👀 the hardest", 0, 2, { size: 52, weight: 900, color: "#fff" }); ctx.restore();
  } else if (fin) {
    const p = back(clamp((t - T.end) / 0.3)); ctx.save(); ctx.translate(W / 2, 740); ctx.scale(p, p);
    text("the left hand is half the piece 🖐️", 0, 0, { size: 60, weight: 900, color: BLUE }); ctx.restore();
    text("how many did you get? /3", W / 2, 880, { size: 50, weight: 800, alpha: ease((t - T.end - 0.2) / 0.3) });
  } else if (t < r.en) {
    const lt = t - r.st, p = lt < 0.25 ? back(lt / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 760); ctx.scale(p, p);
    text("?", 0, 0, { size: 220, weight: 900, color: BLUE }); ctx.restore();
    text(["easy 🙂", "medium 😬", "hard 💀"][k] + " · left hand only 🎧", W / 2, 930, { size: 50, weight: 800, color: GREY });
  } else if (t < r.th) {
    const f = clamp((t - r.en) / (r.th - r.en)), p = back(clamp((t - r.en) / 0.2));
    ctx.save(); ctx.translate(W / 2, 720); ctx.scale(p, p); text("which piece? 🤔", 0, 0, { size: 90, weight: 900 }); ctx.restore();
    rrect(190, 820, 700, 34, 17, "#3a2d1c"); rrect(190, 820, Math.max(34, 700 * (1 - f)), 34, 17, f > 0.66 ? RED : BLUE);
    text("say it before the answer…", W / 2, 920, { size: 46, weight: 800, color: GREY });
  } else {
    const p = back(clamp((t - r.th) / 0.3)); ctx.save(); ctx.translate(W / 2, 700); ctx.scale(p, p);
    text(r.ans, 0, 0, { size: r.ans.includes("\n") ? 74 : 92, weight: 900, color: BLUE }); ctx.restore();
    text("+ the right hand 🎹", W / 2, 930, { size: 48, weight: 800, alpha: ease((t - r.th - 0.15) / 0.25) });
  }
  const xOf = keyboard(t, T.notes, KY, L, { lo: 28, hi: 86 });
  // L/R labels on the keyboard halves
  text("left hand", 250, KY - 60, { size: 34, weight: 800, color: GREY }); text("right hand", W - 250, KY - 60, { size: 34, weight: 800, color: t >= r.th && !peek ? BLUE : "#4a3f33" });
  const recent = T.notes.filter((n) => t - n.t >= 0 && t - n.t < 0.7);
  pulses(t, L, recent, xOf, KY - 30);
  sparks(t, L, recent.filter((n, i) => i % 2 === 0).map((n) => [n.t, xOf(n.m), KY - 10]));
  fxEnd(t, L, T.downs);
  const pc = k === 2 && !fin ? clamp((t - R[2].st - 0.3) / 0.4) : 0;
  text("comment your score /3 👇", W / 2, 1420, { size: 46, weight: 900, alpha: fin ? 0 : 1 - pc });
  lhCard(pc, 1330);
  endCTA(clamp((t - T.end - 0.25) / 0.3), 1640);
  if (!fin) brand();
};
window.__ready = true;
