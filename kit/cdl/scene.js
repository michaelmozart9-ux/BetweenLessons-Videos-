import { setup, bg, text, rrect, rect, brand, endCTA, wave, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", S = Object.fromEntries(T.segs.map((s) => [s.k, s.st]));
const LAB = { peek: "the goal 👀", warm: "1 · warm-up", main: "2 · main work", run: "3 · run-through", goal: "the goal 🌙" };
const ROWS = [["warm-up", "D-flat major scale"], ["main work", "opening theme · left hand"], ["run-through", "opening theme · both hands"]];
const mmss = (s) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, "0")}`;
window.render = (t) => {
  bg();
  const ph = t < T.peek ? "peek" : t < S.main ? "warm" : t < S.run ? "main" : t < S.goal ? "run" : "goal";
  const st = ph === "peek" ? 0 : S[ph], lt = t - st, act = { warm: 0, main: 1, run: 2 }[ph] ?? -1, goal = ph === "peek" || ph === "goal";
  text("only 20 min a day? ⏱️\nclair de lune 🌙", W / 2, 260, { size: 82, weight: 900 });
  const cp = lt < 0.3 && ph !== "peek" ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 470); ctx.scale(cp, cp);
  rrect(-300, -50, 600, 100, 50, goal ? RED : BLUE); text(LAB[ph], 0, 2, { size: 52, weight: 900, color: "#14110E" }); ctx.restore();
  // plan screen
  const x = 110, y = 570, w = 860; rrect(x, y, w, 720, 40, CARD, 1, "rgba(224,168,75,.5)");
  text("your plan · day 1", x + 44, y + 60, { size: 40, weight: 900, color: BLUE, align: "left" }); text("example", x + w - 44, y + 60, { size: 28, weight: 800, color: GREY, align: "right" });
  text("20-min session", x + 44, y + 112, { size: 32, weight: 700, color: GREY, align: "left" });
  let rem = 1200; if (ph === "warm") rem = 1200 - 240 * clamp(lt / (S.main - S.warm)); else if (ph === "main") rem = 960 - 600 * clamp(lt / (S.run - S.main)); else if (ph === "run") rem = 360 - 360 * clamp(lt / (S.goal - S.run)); else if (ph === "goal") rem = 0;
  text(goal ? "✓" : mmss(rem), x + w - 44, y + 150, { size: 84, weight: 900, color: goal ? BLUE : INK, align: "right" });
  ROWS.forEach(([a, b], i) => {
    const yy = y + 250 + i * 120, on = i === act, done = goal || i < act;
    if (on) rrect(x + 24, yy - 52, w - 48, 104, 24, "#33281c");
    rrect(x + 50, yy - 18, 36, 36, 10, on ? BLUE : done ? "#8a6a38" : "#4a3f33"); if (done) text("✓", x + 68, yy + 1, { size: 28, weight: 900, color: "#14110E" });
    text(a, x + 110, yy - 16, { size: 42, weight: on ? 900 : 700, align: "left", alpha: on || goal ? 1 : 0.6 });
    text(b, x + 110, yy + 26, { size: 30, weight: 700, color: GREY, align: "left", alpha: on || goal ? 1 : 0.6 });
  });
  // tempo row
  const ty = y + 640, tp = ph === "main" ? 0.4 : null;
  if (tp) { rrect(x + 44, ty - 17, 360, 34, 17, "#3a2f24"); rrect(x + 44, ty - 17, 360 * tp * clamp(lt / 0.5, 0.1), 34, 17, BLUE);
    text("tempo 40% · 36 bpm", x + w - 44, ty, { size: 38, weight: 900, align: "right" });
    const tick = Math.exp(-((lt / T.mainB) % 1) * 8); ctx.save(); ctx.globalAlpha = tick; ctx.fillStyle = BLUE; ctx.beginPath(); ctx.arc(x + w - 400, ty - 70, 14, 0, 7); ctx.fill(); ctx.restore(); }
  else text(goal ? "one milestone every week" : "tempo target every session", x + 44, ty, { size: 34, weight: 800, color: GREY, align: "left" });
  // too hard / too easy (main work)
  if (ph === "main") { const a = ease((lt - 0.8) / 0.4); ctx.save(); ctx.globalAlpha = a;
    rrect(110, 1330, 420, 120, 28, "#3a2016", a, RED); text("too hard?\nnext session −5%", 320, 1390, { size: 34, weight: 900, alpha: a });
    rrect(550, 1330, 420, 120, 28, "#2f2816", a, BLUE); text("too easy?\nnext session +5%", 760, 1390, { size: 34, weight: 900, alpha: a }); ctx.restore(); }
  else wave(T.env, T.fps, t, W / 2, 1390, 860, 110, goal ? BLUE : "#8a6a38");
  if (t < T.end) text("how many minutes do you\npractise a day? 👇", W / 2, 1570, { size: 52, weight: 900 });
  endCTA(clamp((t - T.end) / 0.3), 1650);
  if (t < T.end) brand();
};
window.__ready = true;
