import { setup, bg, text, rrect, brand, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
import { melStaff, curIdx } from "../bl/mel.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f";
const WTS = ["E5","D#5","E5","D#5","E5","B4","D5","C5","A4","C4","E4","A4","B4"].map((w) => (w.length === 3 ? 1.5 : 1));
window.render = (t) => {
  bg();
  const N = T.segs.length; let r = 0; while (r < N - 1 && t >= T.segs[r + 1].st - 1e-6) r++;
  const S = T.segs[r], lt = t - S.st;
  text("playing piano for family\nat christmas 🎄", W / 2, 270, { size: 72, weight: 900 });
  const col = r === 1 ? RED : r === 0 ? BLUE : r === 2 ? "#8fb7a0" : BLUE;
  const cp = lt < 0.3 && t > 0.3 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 500); ctx.scale(cp, cp);
  rrect(-300, -52, 600, 104, 52, col); text(S.lab, 0, 2, { size: 50, weight: 900, color: "#14110E" }); ctx.restore();
  let cur = -1, bad = -1, shake = 0;
  if (r === 1) {
    const second = lt >= S.on2[0] - 1e-4, on = second ? S.on2 : S.on, w = second ? S.w2 : S.w1, notes = second ? S.notes2 : S.notes;
    cur = curIdx(on, lt); const hit = lt >= w - 1e-4; if (hit) { bad = notes.length - 1; shake = Math.max(0, 1 - (lt - w) / 0.35); }
    ctx.save(); ctx.translate(Math.sin(t * 90) * 14 * shake, 0);
    melStaff(notes.slice(0, Math.max(1, cur + 1)), { YB: 1000, slot: 13, wts: WTS, col: (j) => (j === bad ? RED : j === cur && !hit ? BLUE : null) });
    ctx.restore();
    if (bad >= 0) text(second ? "…again 😭" : "uh oh ❌", W / 2, 1150, { size: 64, weight: 900, color: RED });
  } else {
    cur = t >= T.end ? -1 : curIdx(S.on, lt);
    melStaff(S.notes, { YB: 1000, slot: r === 2 ? 4 : 13, wts: r === 2 ? null : WTS, col: (j) => (j === cur ? BLUE : null) });
  }
  if (r === 2) { const a = ease(lt / 0.3), x = 140, y = 1110 + (1 - a) * 40; ctx.save(); ctx.globalAlpha = a;
    rrect(x, y, 800, 240, 30, CARD, 1, "rgba(224,168,75,.45)");
    text("your plan · today", x + 36, y + 46, { size: 32, weight: 800, color: BLUE, align: "left" });
    text("main work: bar 2 only", x + 36, y + 104, { size: 40, weight: 800, align: "left" });
    text("right hand only · tempo 40%", x + 36, y + 164, { size: 36, weight: 700, color: GREY, align: "left" });
    text("then hands together, faster each session", x + 36, y + 210, { size: 28, weight: 700, color: GREY, align: "left" }); ctx.restore(); }
  if (r === 3) text("👏👏👏", W / 2, 1180, { size: 90, alpha: ease((t - T.end + 0.3) / 0.3) });
  if (r === 0) text("A", W / 2, 1180, { size: 90, weight: 900, color: BLUE });
  if (r === 1 && bad < 0) text("B", W / 2, 1180, { size: 90, weight: 900, color: RED });
  text("be honest: are you A or B? 😅👇", W / 2, 1500, { size: 52, weight: 900, alpha: t < T.end ? 1 : 1 - ease((t - T.end) / 0.3) });
  endCTA(clamp((t - T.end) / 0.3), 1690);
  if (t < T.end) brand();
};
window.__ready = true;
