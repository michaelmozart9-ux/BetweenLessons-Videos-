// Prelude in C: keep missing the same note? EXAMPLE plan: tempo target per session, too easy = +5% next session.
import { setup, bg, text, rect, rrect, brand, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
import { pitch } from "../pitch/pitch.js";
import { fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", GREEN = "#7fc98a", NS = T.ses.length;
const nn = (a) => a.map(([t, m, d]) => ({ t, m, d }));
window.render = (t) => {
  bg();
  const peek = t < T.peek, s0 = !peek && t < T.th, q = t >= T.th && t < T.rv, on = t < T.end;
  let r = -1; T.ses.forEach((s, i) => { if (t >= s.st - 1e-6) r = i; });
  const ses = r >= 0 ? T.ses[r] : null, lvl = !on ? 0 : peek ? 2 : r < 0 ? 0 : [0, 1, 2, 3][r];
  const notes = !on ? nn(T.fin) : peek ? nn(T.peekNotes) : r >= 0 ? nn(ses.notes) : nn(T.n0);
  const downs = notes.filter((n, i) => i % 8 === 0).map((n) => n.t);
  fxBegin(t, lvl, notes.map((n) => n.t), downs);
  text("prelude in c (bach) 🎹", W / 2, 190, { size: 58, weight: 900 });
  text("keep missing the SAME note?", W / 2, 285, { size: 58, weight: 900, color: BLUE });
  // status pill
  const pill = peek ? ["session 11 👀", BLUE] : s0 ? ["you · 100% speed", RED] : q ? ["what's the fix? 🤔", BLUE] : r >= 0 ? [`session ${ses.s} · ${ses.pct}%`, r === NS - 1 ? GREEN : BLUE] : ["the fix 👇", BLUE];
  ctx.save(); ctx.translate(W / 2, 420); const pp = back(clamp((t - (r >= 0 ? ses.st : s0 ? T.s0 : q ? T.th : 0)) / 0.25)); ctx.scale(pp, pp);
  rrect(-340, -50, 680, 100, 50, pill[1]); text(pill[0], 0, 2, { size: 44, weight: 900, color: "#14110E" }); ctx.restore();
  // big tempo number
  const pct = peek ? 100 : s0 ? 100 : r >= 0 ? ses.pct : 60;
  if (!q) { text(`${pct}%`, W / 2, 610, { size: 170, weight: 900, color: s0 ? RED : r === NS - 1 || peek ? GREEN : INK });
    rrect(190, 720, 700, 26, 13, "#3a2f24"); rrect(190, 720, 700 * pct / 100, 26, 13, s0 ? RED : BLUE); text("tempo", W / 2, 790, { size: 30, weight: 800, color: GREY }); }
  if (s0 && t >= T.wt) { const a = ease((t - T.wt) / 0.15); text("✗ wrong note… again", W / 2, 880, { size: 54, weight: 900, color: RED, alpha: a }); }
  if (q) { text("A · practise it more at 100%", W / 2, 560, { size: 50, weight: 900 }); text("B · slow it down first", W / 2, 660, { size: 50, weight: 900 });
    const f = (t - T.th) / (T.rv - T.th); rrect(190, 760, 700, 26, 13, "#3a2d1c"); rrect(190, 760, Math.max(26, 700 * (1 - f)), 26, 13, f > 0.66 ? RED : BLUE);
    text("A or B? 👇", W / 2, 870, { size: 52, weight: 900, color: BLUE }); }
  // plan card (after reveal)
  if (t >= T.rv) { const a = ease((t - T.rv) / 0.35), x = 110, y = 880 + (1 - a) * 40, w = 860; ctx.save(); ctx.globalAlpha = a;
    rrect(x, y, w, 420, 36, CARD, a, "rgba(224,168,75,.5)");
    text("B ✓ your plan · prelude in c", x + 36, y + 52, { size: 32, weight: 900, color: BLUE, align: "left", alpha: a });
    text("example", x + w - 36, y + 52, { size: 22, weight: 800, color: GREY, align: "right", alpha: a });
    ["warm-up", "main work · bars 1–4 · tempo target", "run-through"].forEach((s, i) => { rrect(x + 36, y + 100 + i * 54, 24, 24, 7, i === 1 ? BLUE : "#4a3f33", a);
      text(s, x + 76, y + 112 + i * 54, { size: 30, weight: i === 1 ? 900 : 700, align: "left", alpha: a }); });
    const cur = r >= 0 ? ses : T.ses[0];
    text(`today: ${cur.pct}%${r === NS - 1 ? " 🎯" : ""}`, x + 36, y + 300, { size: 40, weight: 900, color: r === NS - 1 ? GREEN : INK, align: "left", alpha: a });
    // buttons: too hard / too easy; "too easy" taps before each step up
    const nx = r + 1 < NS ? T.ses[r + 1].st : 1e9, tap = r >= 0 && r < NS - 1 && t > nx - 0.45 && t < nx;
    rrect(x + 36, y + 335, 360, 62, 31, "#3a2f24", a); text("too hard −5%", x + 216, y + 367, { size: 28, weight: 800, color: GREY, alpha: a });
    rrect(x + 430, y + 335, 390, 62, 31, tap ? GREEN : "#3a2f24", a); text("too easy +5% next time", x + 625, y + 367, { size: 28, weight: 900, color: tap ? "#14110E" : INK, alpha: a });
    ctx.restore(); }
  const xOf = keyboard(t, notes, 1400, lvl, { lo: 48, hi: 79, h: 200, x0: 40, x1: W - 40 });
  if (s0 && t >= T.wt) { const a = 0.5 + 0.5 * Math.sin((t - T.wt) * 20); ctx.save(); ctx.globalAlpha = a; ctx.strokeStyle = RED; ctx.lineWidth = 8; ctx.beginPath(); ctx.arc(xOf(T.wrong), 1460, 34, 0, 6.283); ctx.stroke(); ctx.restore();
    text("F♯ ✗", xOf(T.wrong) + 40, 1660, { size: 38, weight: 900, color: RED }); text("✓ F", xOf(T.right) - 50, 1660, { size: 38, weight: 900, color: GREEN }); }
  pulses(t, lvl, notes.filter((n) => t - n.t >= 0 && t - n.t < 0.5), xOf, 1385);
  sparks(t, lvl, notes.filter((n, i) => n.t <= t && i % 8 === 0).slice(-2).map((n) => [n.t, xOf(n.m), 1390]));
  fxEnd(t, lvl, downs);
  if (r >= 0 && on) text("which tempo are you at? comment 👇", W / 2, 1700, { size: 40, weight: 900 });
  if (on) brand();
  pitch(ctx, t, T.pitch);
};
window.__ready = true;
