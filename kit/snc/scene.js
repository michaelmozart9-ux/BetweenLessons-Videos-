import { setup, bg, text, rrect, brand, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
import { melStaff, curIdx } from "../bl/mel.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f";
window.render = (t) => {
  bg();
  const N = T.levels.length; let r = 0; while (r < N - 1 && t >= T.levels[r + 1].st - 1e-6) r++;
  const L = T.levels[r], lt = t - L.st, last = r === N - 1;
  text("can you learn silent night\nbefore christmas? 🎄", W / 2, 270, { size: 70, weight: 900 });
  text(last ? "christmas day" : `${9 - [0, 3, 6][r]} days to go`, W / 2, 420, { size: 44, weight: 800, color: GREY });
  const cp = lt < 0.3 && t > 0.3 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 560); ctx.scale(cp, cp);
  rrect(-330, -52, 660, 104, 52, last ? RED : BLUE); text(`${L.lab} · ${L.pct}%`, 0, 2, { size: 50, weight: 900, color: "#14110E" }); ctx.restore();
  // plan card (real UI facts: main work, tempo % and bpm)
  const cx = 140, cy = 650; rrect(cx, cy, 800, 210, 30, CARD, 1, "rgba(224,168,75,.45)");
  text(`your plan · silent night · ${last ? "christmas" : L.lab}`, cx + 36, cy + 46, { size: 32, weight: 800, color: BLUE, align: "left" });
  text("main work: bars 1–4", cx + 36, cy + 100, { size: 34, weight: 700, align: "left" });
  const pv = L.pct / 100; rrect(cx + 36, cy + 140, 440, 34, 17, "#3a2f24"); rrect(cx + 36, cy + 140, 440 * pv * Math.min(1, 0.6 + lt), 34, 17, BLUE);
  text(`${L.pct}% · ${Math.round(158 * pv)} bpm`, cx + 760, cy + 157, { size: 34, weight: 900, align: "right" });
  text("example", cx + 760, cy + 46, { size: 26, weight: 800, color: GREY, align: "right" });
  const cur = t >= T.end ? -1 : curIdx(L.on, lt);
  melStaff(L.notes, { YB: 1120, slot: 8, col: (j) => (j === cur ? BLUE : null) });
  text("too easy? next session +5% ⏩", W / 2, 1250, { size: 44, weight: 800, color: GREY, alpha: last ? 0.0 : 1 });
  text("could you do it in 9 days?\nwhich grade are you? 👇", W / 2, 1420, { size: 52, weight: 900, alpha: t < T.end ? 1 : 1 - ease((t - T.end) / 0.3) });
  endCTA(clamp((t - T.end) / 0.3), 1690);
  if (t < T.end) brand();
};
window.__ready = true;
