import { setup, bg, text, rrect, brand, planCard, endCTA, ctx, W, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
import { melStaff, curIdx } from "../bl/mel.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", LV = ["easy", "medium", "hard", "impossible"];
window.render = (t) => {
  bg();
  const peek = t < T.peek, N = T.rounds.length;
  let r = 0; while (r < N - 1 && t >= T.rounds[r + 1].st - 1e-6) r++;
  const R = peek ? null : T.rounds[r], ri = peek ? N - 1 : r;
  text("guess the carol\nplayed BACKWARDS ⏪", W / 2, 290, { size: 80, weight: 900 });
  // round pill
  const lt = peek ? t : t - R.st, cp = lt < 0.3 && !peek && t > T.peek + 0.05 ? back(lt / 0.3) : 1;
  ctx.save(); ctx.translate(W / 2, 540); ctx.scale(cp, cp);
  rrect(-260, -50, 520, 100, 50, ri === 3 ? RED : BLUE);
  text(peek ? "round 4 👀" : `round ${r + 1} · ${LV[r]}`, 0, 2, { size: 48, weight: 900, color: "#14110E" }); ctx.restore();
  const phase = peek ? "back" : t < R.rev - 0.6 ? "back" : t < R.rev ? "guess" : "fwd";
  if (phase === "back" || phase === "guess") {
    const notes = peek ? T.peekBack : R.back, on = peek ? T.peekOn : R.bon, c = curIdx(on, t);
    melStaff(notes, { YB: 1010, g: 42, col: (j) => (phase === "back" && j === c ? BLUE : null) });
    text("⏪ backwards", W / 2, 1120, { size: 44, weight: 800, color: GREY });
    if (phase === "guess") { const p = clamp((t - (R.rev - 0.6)) / 0.6); text("guess! 🤔", W / 2, 1260, { size: 64, weight: 900 }); rrect(200, 1320, 680 * (1 - p), 12, 6, BLUE); }
  } else {
    const c = curIdx(R.fon, t), a = ease((t - R.rev) / 0.25);
    melStaff(R.fwd, { YB: 1010, g: 42, col: (j) => (j === c && t < T.end ? BLUE : null), alpha: a });
    text("▶ forwards", W / 2, 1120, { size: 44, weight: 800, color: GREY, alpha: a });
    ctx.save(); ctx.translate(W / 2, 1290); const s = 0.6 + 0.4 * back((t - R.rev) / 0.3); ctx.scale(s, s);
    rrect(-400, -95, 800, 190, 40, BLUE); text(R.name + " ✅", 0, 0, { size: R.name.includes("\n") ? 56 : 66, weight: 900, color: "#14110E" }); ctx.restore();
  }
  // score dots
  for (let k = 0; k < N; k++) { const x = W / 2 + (k - 1.5) * 90, done = !peek && (k < r || (k === r && t >= R.rev)); rrect(x - 30, 1460, 60, 24, 12, done ? BLUE : "#3a3029"); }
  if (t < T.end) text("how many did you get? /4 👇", W / 2, 1560, { size: 46, weight: 900, alpha: peek ? 0 : 1 });
  planCard(peek ? 0 : clamp((t - T.rounds[3].st - 0.2) / 0.4), 608, false);
  endCTA(clamp((t - T.end) / 0.3), 1640);
  if (t < T.end) brand();
};
window.__ready = true;
