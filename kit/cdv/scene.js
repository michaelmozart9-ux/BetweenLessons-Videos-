// Start Mon 4 Jan -> Clair de Lune by Valentine's Day (14 Feb). EXAMPLE 6-week plan (documented product example), real features only.
import { setup, bg, text, rrect, brand, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
import { snow, fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", PINK = "#e8798f", NW = T.weeks.length, FXL = [0, 0, 1, 1, 2, 3];
const nn = (a) => a.map(([t, m, d]) => ({ t, m, d }));
window.render = (t) => {
  bg(); snow(t, 0.08);
  const peek = t < T.peek, q = !peek && t < T.rv, on = t < T.end;
  let r = -1; T.weeks.forEach((w, i) => { if (t >= w.st - 1e-6) r = i; });
  if (peek) r = NW - 1;
  const Wk = T.weeks[Math.max(0, r)], lt = t - Wk.st, last = r === NW - 1 && !peek && !q;
  const notes = nn(peek ? T.peekNotes : q ? T.qNotes : Wk.notes), lvl = !on ? 0 : peek ? 2 : q ? 0 : FXL[r];
  const downs = notes.filter((n) => n.m >= 72).map((n) => n.t);
  fxBegin(t, lvl, notes.map((n) => n.t), downs);
  text("start monday 4 january 🎆", W / 2, 200, { size: 60, weight: 900 });
  text("play clair de lune by\nvalentine's day? ❤️", W / 2, 320, { size: 64, weight: 900, color: BLUE });
  // calendar card
  const x = 80, y = 470, w = 920;
  rrect(x, y, w, 700, 40, CARD, 1, "rgba(224,168,75,.5)");
  text("your 6-week plan", x + 40, y + 56, { size: 38, weight: 900, color: BLUE, align: "left" });
  text("example · grade 6 · 5 days · 30 min", x + w - 40, y + 56, { size: 24, weight: 800, color: GREY, align: "right" });
  T.weeks.forEach((k, i) => {
    const yy = y + 140 + i * 92, cur = !q && i === r, done = !peek && !q && i < r, a = peek ? (i === 5 ? 1 : 0.3) : cur ? 1 : done ? 0.8 : 0.35;
    if (cur || (peek && i === 5)) rrect(x + 20, yy - 42, w - 40, 84, 20, "#33281c");
    text(`W${k.wk}`, x + 44, yy - 10, { size: 32, weight: 900, color: cur ? BLUE : INK, align: "left", alpha: a });
    text(k.dates, x + 44, yy + 24, { size: 22, weight: 700, color: GREY, align: "left", alpha: a });
    text(k.ms, x + 190, yy, { size: 29, weight: 800, align: "left", alpha: a });
    const bx = x + 560, bw = 170, fill = cur ? ease(lt / 0.5) : done || (peek && i === 5) ? 1 : 0;
    rrect(bx, yy - 12, bw, 24, 12, "#3a2f24", a); if (fill) rrect(bx, yy - 12, bw * k.pct / 100 * fill, 24, 12, (cur && last) || (peek && i === 5) ? PINK : BLUE, a);
    text(`${k.pct}% · ${k.bpm}`, x + w - 36, yy, { size: 26, weight: 900, align: "right", alpha: a });
    if (done) text("✓", x + 160, yy - 10, { size: 30, weight: 900, color: "#7fc98a", alpha: 0.9 });
  });
  if (peek) { const p = back(clamp(t / 0.25)); ctx.save(); ctx.translate(W / 2, 1240); ctx.scale(p, p); rrect(-300, -50, 600, 100, 50, PINK); text("14 feb 👀", 0, 2, { size: 52, weight: 900, color: "#14110E" }); ctx.restore(); }
  else if (q && t < T.th) text("6 weeks. is that enough?", W / 2, 1240, { size: 50, weight: 900, alpha: ease((t - T.peek) / 0.3) });
  else if (q) { text("yes or no? 🤔", W / 2, 1225, { size: 60, weight: 900 }); const f = (t - T.th) / (T.rv - T.th); rrect(190, 1275, 700, 26, 13, "#3a2d1c"); rrect(190, 1275, Math.max(26, 700 * (1 - f)), 26, 13, f > 0.66 ? RED : BLUE); }
  else if (r <= 1) text("week 1 · day 1: left hand · 40% · 36 bpm", W / 2, 1240, { size: 38, weight: 800, color: GREY });
  else if (r <= 4) { const a = ease((t - T.weeks[2].st) / 0.3); text("missed a day? it just waits ⏸", W / 2, 1222, { size: 40, weight: 900, color: "#7fc98a", alpha: a }); text("too easy +5% · too hard −5%", W / 2, 1272, { size: 32, weight: 800, color: GREY, alpha: a }); }
  else if (on) text("one milestone every week ❤️", W / 2, 1240, { size: 46, weight: 900, color: PINK, alpha: ease(lt / 0.4) });
  const xOf = keyboard(t, notes, 1330, lvl, { lo: 48, hi: 84, h: 170, x0: 40, x1: W - 40 });
  pulses(t, lvl, notes.filter((n) => t - n.t >= 0 && t - n.t < 0.5), xOf, 1315);
  sparks(t, lvl, notes.filter((n) => n.t <= t && n.m >= 77).slice(-3).map((n) => [n.t, xOf(n.m), 1320]));
  fxEnd(t, lvl, downs);
  if (on) text("which week would you reach? 1–6 👇", W / 2, 1600, { size: 46, weight: 900 });
  endCTA(clamp((t - T.end) / 0.3), 1640);
  if (on) brand();
};
window.__ready = true;
