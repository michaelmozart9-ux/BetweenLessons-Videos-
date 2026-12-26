import { setup, bg, text, rrect, rect, brand, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
import { snow, fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", GREEN = "#7fc98a";
const notes = T.notes.map(([t, m, d]) => ({ t, m, d }));
const DAYS = [22, 23, 24, 25, 26, 27];
function calendar(t, y, all) {
  rrect(60, y, W - 120, 250, 32, CARD, 1, "rgba(224,168,75,.35)");
  text("december 🎄", 100, y + 48, { size: 34, weight: 900, color: BLUE, align: "left" });
  DAYS.forEach((d, i) => {
    const x = 110 + i * 147, yy = y + 95, w = 125, h = 130;
    const today = i === 5, shown = all || (today ? t >= T.today : t >= T.skip[i]);
    const a = all ? 1 : today ? ease((t - T.today) / 0.25) : ease((t - T.skip[i]) / 0.2);
    rrect(x, yy, w, h, 20, today ? "#3a2f1f" : "#2c241b", 1, today && shown ? BLUE : null);
    text(String(d), x + w / 2, yy + 34, { size: 32, weight: 800, color: GREY });
    if (shown) {
      if (today) text("today", x + w / 2, yy + 92, { size: 30, weight: 900, color: BLUE, alpha: a });
      else { const ok = i < 2; ctx.save(); ctx.translate(x + w / 2, yy + 90); const s = back(clamp((t - T.skip[i]) / 0.25)); ctx.scale(all ? 1 : s, all ? 1 : s);
        text(ok ? "✓" : "✗", 0, 0, { size: 62, weight: 900, color: ok ? GREEN : RED }); ctx.restore(); }
    }
  });
  if (all || t >= T.skip[2]) text("2 practised · 3 skipped", W / 2, y + 290, { size: 38, weight: 800, color: GREY, alpha: all ? 1 : ease((t - T.skip[4]) / 0.3) });
}
function planB(a, y, t, glow) {
  if (a <= 0) return; ctx.save(); ctx.globalAlpha = a;
  rrect(90, y, W - 180, 520, 40, CARD, 1, glow ? BLUE : "rgba(224,168,75,.45)");
  text("B · between lessons", 140, y + 60, { size: 38, weight: 900, color: BLUE, align: "left" });
  text("today: week 1 · day 3", 140, y + 130, { size: 54, weight: 900, align: "left" });
  text("missed days just wait ⏸", 140, y + 190, { size: 36, weight: 800, color: GREEN, align: "left" });
  ["warm-up", "main work", "run-through"].forEach((s, i) => {
    const on = t >= T.rv + 0.9 + i * 0.7; rrect(140, y + 250 + i * 62, 34, 34, 9, on ? BLUE : "#4a3f33");
    if (on) text("✓", 157, y + 268 + i * 62, { size: 30, weight: 900, color: "#14110E" });
    text(s, 196, y + 268 + i * 62, { size: 38, weight: 700, align: "left" });
  });
  text("tempo target 40% 🎯", 140, y + 462, { size: 36, weight: 800, color: GREY, align: "left" });
  text("too hard? −5% next time", W - 140, y + 462, { size: 30, weight: 800, color: GREY, align: "right" });
  ctx.restore();
}
window.render = (t) => {
  bg(); snow(t, 0.14);
  const peek = t < T.peek, fin = t >= T.end - 0.02, L = peek ? 2 : t < T.rv ? 0 : fin ? 3 : 1;
  const downs = notes.filter((n) => n.m < 40).map((n) => n.t);
  fxBegin(t, L, [], downs);
  text("skipped piano over christmas? 🎄", W / 2, 200, { size: 56, weight: 900 });
  text("what happens to your plan?", W / 2, 290, { size: 56, weight: 900, color: BLUE });
  if (peek) {
    text("wait for this 👀", W / 2, 420, { size: 50, weight: 900, color: RED });
    planB(1, 520, 99, true);
  } else {
    calendar(t, 380, t >= T.rv);
    // A: fixed calendar plan (illustration)
    if (t >= T.lc && t < T.rv) {
      const a = ease((t - T.lc) / 0.3), behind = Math.min(3, Math.floor((t - T.lc - 0.4) / 0.5) + 1);
      ctx.save(); ctx.globalAlpha = a; rrect(90, 740, W - 180, 330, 40, "#2a1a14", 1, RED);
      text("A · a fixed calendar plan", 140, 800, { size: 38, weight: 900, color: RED, align: "left" });
      text("illustration", W - 140, 800, { size: 26, weight: 800, color: GREY, align: "right" });
      text("today: day 6 of 42", 140, 880, { size: 52, weight: 900, align: "left" });
      if (behind > 0) text(`${behind} session${behind > 1 ? "s" : ""} behind 😬`, 140, 960, { size: 52, weight: 900, color: RED, align: "left" });
      text("catch up or skip ahead?", 140, 1030, { size: 34, weight: 800, color: GREY, align: "left" }); ctx.restore();
      if (t < T.th) rrect(90, 1110, W - 180, 150, 40, CARD, 0.6, "rgba(224,168,75,.3)"), text("B · ?", W / 2, 1185, { size: 54, weight: 900, color: GREY });
    }
    if (t >= T.th && t < T.rv) { text("which plan do you want? A or B 🤔", W / 2, 1190, { size: 52, weight: 900 }); rrect(160, 1240, 760 * (1 - (t - T.th) / (T.rv - T.th)), 16, 8, BLUE); }
    if (t >= T.rv) { const a = ease((t - T.rv) / 0.3); ctx.save(); ctx.translate(0, (1 - a) * 80); planB(a, 740, t, true); ctx.restore();
      if (t > T.rv + 0.3) sparks(t, 1, [[T.rv, W / 2, 760]]); }
    if (fin) text("nothing to catch up. just play. 🎹", W / 2, 1325, { size: 50, weight: 900, color: BLUE, alpha: ease((t - T.end) / 0.25) });
    else if (t >= T.rv + 3.2) text("pick up where you stopped", W / 2, 1325, { size: 46, weight: 800, color: GREY, alpha: ease((t - T.rv - 3.2) / 0.3) });
  }
  const xOf = keyboard(t, notes, 1400, L, { lo: 30, hi: 72, h: 150, x0: 40, x1: W - 40 });
  pulses(t, L, notes.filter((n) => t - n.t >= 0 && t - n.t < 0.4), xOf, 1385);
  fxEnd(t, L, downs);
  endCTA(clamp((t - T.end - 0.1) / 0.3), 1700);
  if (!fin) brand();
};
window.__ready = true;
