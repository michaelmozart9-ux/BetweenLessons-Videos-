import { fxBegin, fxEnd, sparks, snow } from "../bl/fx.js";
import { setup, bg, text, rect, rrect, brand, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", TAN = "#c98a5a", PX = 300, SXS = 560, ROW = { R: 790, L: 990 };
function pad(x, l, hand, ev, lt) {
  let c = -1; ev.forEach((e, j) => { if (e.h === hand && lt >= e.t - 1e-4) c = j; });
  const p = c >= 0 ? Math.exp(-(lt - ev[c].t) * 12) : 0;
  ctx.save(); ctx.translate(x, 1330); ctx.scale(1 + 0.1 * p, 1 + 0.1 * p);
  rrect(-200, -85, 400, 170, 40, p > 0.3 ? (hand === "R" ? BLUE : TAN) : CARD, 1, "#6b5738");
  text(l, 0, 2, { size: 46, weight: 900, color: p > 0.3 ? "#14110E" : INK }); ctx.restore();
}
window.render = (t) => {
  bg(); snow(t, 0.12, 26);
  const N = T.levels.length, peek = t < T.peek - 1e-6; let r = 0; while (r < N - 1 && t >= T.levels[r + 1].st - 1e-6) r++;
  if (peek) r = 3;
  const S = T.levels[r], abs = peek ? 0 : S.st, lt = t - abs, done = t >= T.end, lv = peek ? 3 : done ? 0 : r;
  const last = r === 3 && !peek, pay = last && lt > 1.0;
  const evs = S.ev.filter((e) => e.t <= S.len).map((e) => e.t + abs), downs = S.ev.filter((e) => e.h === "L").filter((e, i, a) => true).map((e) => e.t + abs).filter((x, i) => i % S.l === 0);
  fxBegin(t, lv, evs, downs);
  text(pay ? "chopin, fantaisie-impromptu (1834):\n4 against 3 for the whole fast part 🤯" : "two hands, two rhythms 🥁\ncan you tap this?", W / 2, 250,
    { size: pay ? 46 : 64, weight: 900, color: pay ? BLUE : INK });
  const cp = !peek && lt < 0.25 ? back(lt / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 455); ctx.scale(cp, cp);
  rrect(-340, -50, 680, 100, 50, r === 3 ? RED : BLUE); text(peek ? "level 4 👀 wait for it" : S.lab, 0, 2, { size: 46, weight: 900, color: "#14110E" }); ctx.restore();
  // lanes
  rrect(60, 560, 960, 590, 30, "#1d1712", 1, "#4a3c2a");
  text(`right ×${S.r}`, 90, 600, { size: 30, weight: 900, color: BLUE, align: "left" }); text(`left ×${S.l}`, 90, 1110, { size: 30, weight: 900, color: TAN, align: "left" });
  text(`${S.r} : ${S.l}`, 990, 600, { size: 40, weight: 900, color: INK, align: "right" });
  rect(80, 890, 920, 2, INK, 0.12);
  ctx.save(); ctx.beginPath(); ctx.rect(62, 562, 956, 586); ctx.clip();
  const pos = done ? S.len : Math.min(lt, S.len + 0.3);
  const ncyc = peek ? 2 : S.n;
  for (let k = 0; k <= ncyc; k++) { const x = PX + (k * S.cyc - pos) * SXS; if (x > 0 && x < 1060) rect(x - 2, 640, 4, 440, BLUE, 0.28); }
  for (let k = 0; k < ncyc; k++) {
    for (const [h, cnt] of [["R", S.r], ["L", S.l]]) for (let i = 0; i < cnt; i++) {
      const et = k * S.cyc + i * S.cyc / cnt, x = PX + (et - pos) * SXS; if (x < 20 || x > 1080) continue;
      const age = pos - et, hit = age >= 0 && age < 0.16 && !done;
      ctx.save(); ctx.globalAlpha = age > 0.16 ? 0.35 : 1; ctx.fillStyle = hit ? "#fff3d6" : h === "R" ? BLUE : TAN;
      ctx.beginPath(); ctx.arc(x, ROW[h], hit ? 44 : 34, 0, Math.PI * 2); ctx.fill(); ctx.restore();
    }
  }
  ctx.restore(); rect(PX - 3, 600, 6, 510, INK, 0.8);
  if (!last) {
    pad(300, "👈 left", "L", S.ev, lt); pad(780, "right 👉", "R", S.ev, lt);
    text("which level broke you? 1–4 👇", W / 2, 1510, { size: 54, weight: 900 });
  } else {
    pad(300, "👈 left", "L", S.ev, lt); pad(780, "right 👉", "R", S.ev, lt);
    const a = ease((lt - 0.5) / 0.4), x = 130, y = 1400 + (1 - a) * 60; ctx.save(); ctx.globalAlpha = a;
    rrect(x, y, 820, 300, 34, CARD, a, "rgba(224,168,75,.5)");
    text("your plan · 4 against 3", x + 40, y + 50, { size: 36, weight: 900, color: BLUE, align: "left", alpha: a });
    text("example", x + 780, y + 50, { size: 24, weight: 800, color: GREY, align: "right", alpha: a });
    ["warm-up: tap 3 against 2", "main work: hands separate", "run-through"].forEach((s, i) => { rrect(x + 40, y + 92 + i * 50, 24, 24, 7, i === 1 ? BLUE : "#4a3f33", a);
      text(s, x + 82, y + 104 + i * 50, { size: 32, weight: i === 1 ? 900 : 700, align: "left", alpha: a }); });
    rrect(x + 40, y + 252, 400, 28, 14, "#3a2f24", a); rrect(x + 40, y + 252, 400 * 0.4 * clamp((lt - 0.9) / 0.6, 0.12), 28, 14, BLUE, a);
    text("tempo 40%", x + 780, y + 266, { size: 36, weight: 900, align: "right", alpha: a }); ctx.restore();
  }
  sparks(t, lv, S.ev.filter((e) => e.t <= lt).slice(-4).map((e) => [e.t + abs, PX, ROW[e.h]]));
  fxEnd(t, lv, downs);
  if (done) { rrect(60, 1420, 960, 360, 30, "#14110E", clamp((t - T.end) / 0.3)); }
  endCTA(clamp((t - T.end) / 0.3), 1560);
  if (!done) brand();
};
window.__ready = true;
