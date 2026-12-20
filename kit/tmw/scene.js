import { setup, bg, text, rrect, brand, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
import { fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", NW = T.weeks.length;
const MS = ["right hand · bars 1–2", "right hand · steady", "hands together · slow", "hands together", "almost there", "full tempo 🎯"];
const FXL = [0, 0, 1, 1, 2, 3];
window.render = (t) => {
  bg();
  const peek = t < T.peek - 1e-6; let r = 0; while (r < NW - 1 && t >= T.weeks[r + 1].st - 1e-6) r++;
  if (peek) r = NW - 1;
  const Wk = T.weeks[r], lt = peek ? 9 : t - Wk.st, last = r === NW - 1 && !peek, on = t < T.end;
  const notes = (peek ? T.peekNotes : Wk.notes).map(([tt, m, d]) => ({ t: tt, m, d })), lvl = on ? (peek ? 2 : FXL[r]) : 0;
  const downs = notes.filter((n) => n.m >= 69).filter((_, k) => k % 4 === 0).map((n) => n.t);
  fxBegin(t, lvl, notes.map((n) => n.t), downs);
  text("turkish march too fast? 🎹\nwhich week are you?", W / 2, 250, { size: 70, weight: 900 });
  const cp = !peek && lt < 0.3 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 455); ctx.scale(cp, cp);
  rrect(-330, -50, 660, 100, 50, last || peek ? RED : BLUE); text(peek ? "week 6 👀" : `week ${Wk.wk} · ${Wk.pct}%`, 0, 2, { size: 54, weight: 900, color: "#14110E" }); ctx.restore();
  // plan screen: 6 weeks with tempo bars
  const x = 90, y = 545, w = 900; rrect(x, y, w, 690, 40, CARD, 1, "rgba(224,168,75,.5)");
  text("your 6-week plan", x + 40, y + 56, { size: 40, weight: 900, color: BLUE, align: "left" }); text("example", x + w - 40, y + 56, { size: 28, weight: 800, color: GREY, align: "right" });
  T.weeks.forEach((q, i) => {
    const yy = y + 135 + i * 92, cur = i === r, done = !peek && i < r, a = cur ? 1 : done ? 0.75 : 0.35;
    if (cur) rrect(x + 20, yy - 42, w - 40, 84, 20, "#33281c");
    text(`W${q.wk}`, x + 48, yy - 12, { size: 34, weight: 900, color: cur ? BLUE : INK, align: "left", alpha: a });
    text(MS[i], x + 48, yy + 22, { size: 24, weight: 700, color: GREY, align: "left", alpha: a });
    const bx = x + 400, bw = 250, fill = cur ? (peek ? 1 : ease(lt / 0.5)) : done ? 1 : 0;
    rrect(bx, yy - 14, bw, 28, 14, "#3a2f24", a); if (fill) rrect(bx, yy - 14, bw * q.pct / 100 * fill, 28, 14, cur && (last || peek) ? RED : BLUE, a);
    text(`${q.pct}% · ${q.bpm}`, x + w - 40, yy, { size: 30, weight: 900, align: "right", alpha: a });
  });
  // tempo rule chips (real feature) from week 3
  if (!peek && r >= 2 && r <= 4) { const a = ease((t - T.weeks[2].st - 0.3) / 0.4); ctx.save(); ctx.globalAlpha = a;
    rrect(90, 1258, 440, 96, 24, "#3a2016", a, RED); text("too hard? next session −5%", 310, 1306, { size: 28, weight: 900, alpha: a });
    rrect(550, 1258, 440, 96, 24, "#2f2816", a, BLUE); text("too easy? next session +5%", 770, 1306, { size: 28, weight: 900, alpha: a }); ctx.restore(); }
  else if (!peek && r < 2) text("hands separate first ✋", W / 2, 1306, { size: 38, weight: 800, color: GREY });
  else if (last) text("one milestone every week", W / 2, 1306, { size: 38, weight: 800, color: BLUE, alpha: ease(lt / 0.4) });
  const xOf = keyboard(t, notes, 1390, lvl, { lo: 57, hi: 84, h: 170, x0: 40, x1: W - 40 });
  pulses(t, lvl, notes, xOf, 1375);
  sparks(t, lvl, notes.filter((n) => n.t <= t && n.m >= 81).slice(-4).map((n) => [n.t, xOf(n.m), 1380]));
  fxEnd(t, lvl, downs);
  if (on) text("which week can you play? 1–6 👇", W / 2, 1650, { size: 52, weight: 900 });
  endCTA(clamp((t - T.end) / 0.3), 1640);
  if (on) brand();
};
window.__ready = true;
