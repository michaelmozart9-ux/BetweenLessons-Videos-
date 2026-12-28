// Can-Can: can you clap BETWEEN the beats? 4 clap lanes over a beat grid, plan card in line 4.
import { setup, bg, text, rect, rrect, brand, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
import { pitch } from "../pitch/pitch.js";
import { fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", X0 = 150, LW = 840, Y0 = 640, DY = 150, N = T.levels.length;
const nn = (a) => a.map(([t, m, d]) => ({ t, m, d }));
function clapIcon(p, x, y, s0 = 1) { ctx.save(); ctx.translate(x, y); const s = s0 * (1 + 0.35 * p); ctx.scale(s, s); ctx.globalAlpha = 0.4 + 0.6 * p;
  text("👏", 0, 0, { size: 120 }); ctx.restore(); }
window.render = (t) => {
  bg();
  const peek = t < T.peek - 1e-6; let r = 0; while (r < N - 1 && t >= T.levels[r + 1].st - 1e-6) r++;
  if (peek) r = N - 1;
  const L = T.levels[r], lt = peek ? t : t - L.st, done = t >= T.end, B = L.beat, pos = lt / B;
  const lvl = done ? 0 : peek ? 2 : r;
  const notes = done ? nn(T.fin) : peek ? nn(L.notes).map((n) => ({ ...n, t: n.t - L.st })) : nn(L.notes);
  const clapT = L.claps.map((c) => (peek ? 0 : L.st) + c * B), downs = [0, 2, 4, 6].map((b) => (peek ? 0 : L.st) + b * B);
  fxBegin(t, lvl, clapT, downs);
  text("can-can 💃", W / 2, 190, { size: 64, weight: 900 });
  text("can you clap BETWEEN the beats?", W / 2, 285, { size: 52, weight: 900, color: BLUE });
  const cp = !peek && lt < 0.25 ? back(lt / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 430); ctx.scale(cp, cp);
  rrect(-400, -52, 800, 104, 52, r === N - 1 ? RED : BLUE);
  text(peek ? "line 4 👀 wait for it" : done ? "you made it? 👇" : `${r + 1}/4 · ${L.lab} · ${L.bpm} bpm`, 0, 2, { size: 44, weight: 900, color: "#14110E" }); ctx.restore();
  for (let i = 0; i < N; i++) {
    const y = Y0 + i * DY, Li = T.levels[i], act = i === r && !done, past = !peek && (i < r || done), a = act || past ? 1 : peek ? 0.18 : 0.4;
    if (act) rrect(60, y - 70, W - 120, 120, 24, "rgba(224,168,75,.13)");
    text(`${i + 1}`, 100, y - 10, { size: 44, weight: 900, color: act ? (i === 3 ? RED : BLUE) : GREY, alpha: a });
    rect(X0, y + 10, LW, 3, INK, 0.35 * a);
    for (let b = 0; b < 8; b++) { const x = X0 + 30 + b * (LW - 60) / 7.75; rect(x - 2, y - 14, 4, 34, GREY, 0.7 * a);
      text(`${(b % 2) + 1}`, x, y + 40, { size: 22, weight: 800, color: GREY, alpha: 0.8 * a }); }
    Li.claps.forEach((c) => { const x = X0 + 30 + c * (LW - 60) / 7.75, hit = past || (act && pos >= c - 1e-3);
      ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = hit ? (i === 3 ? RED : BLUE) : "#5a4c3c"; ctx.beginPath(); ctx.arc(x, y - 30, 15, 0, 6.283); ctx.fill(); ctx.restore(); });
    if (act) rect(X0 + 30 + Math.min(pos, 8) * (LW - 60) / 7.75 - 2, y - 62, 4, 100, INK, 0.8);
  }
  text("● = clap   | = beat", W / 2, Y0 + 4 * DY - 70, { size: 30, weight: 800, color: GREY });
  // clap pulse
  let p = 0; if (!done) { let c = -1; L.claps.forEach((o, j) => { if (pos >= o - 1e-4) c = j; }); if (c >= 0) p = Math.exp(-(lt - L.claps[c] * B) * 12); }
  else p = Math.exp(-(t - T.end) * 5);
  const plan = r === 3 && !peek && !done;
  clapIcon(p, plan ? 230 : W / 2, 1385);
  const xOf = keyboard(t, notes.map((n) => ({ ...n, t: n.t + (peek ? 0 : 0) })), 1560, lvl, { lo: 43, hi: 84, h: 150, x0: 40, x1: W - 40 });
  pulses(t, lvl, notes.filter((n) => t - n.t >= 0 && t - n.t < 0.5), xOf, 1545);
  sparks(t, lvl, clapT.filter((c) => c <= t).slice(-3).map((c) => [c, plan ? 230 : W / 2, 1385]));
  fxEnd(t, lvl, downs);
  // plan card during line 4
  const ap = plan ? ease((lt - 0.4) / 0.4) : 0;
  if (ap > 0) { const x = W - 30 - 560 + (1 - ap) * 590, y = 1300; ctx.save(); ctx.globalAlpha = ap;
    rrect(x, y, 560, 240, 28, CARD, ap, "rgba(224,168,75,.5)");
    text("your plan · can-can", x + 26, y + 40, { size: 26, weight: 900, color: BLUE, align: "left", alpha: ap });
    text("example", x + 536, y + 40, { size: 20, weight: 800, color: GREY, align: "right", alpha: ap });
    ["warm-up · clap the off-beats", "main work · built-in metronome", "run-through"].forEach((s, i) => { rrect(x + 26, y + 72 + i * 44, 20, 20, 6, i === 1 ? BLUE : "#4a3f33", ap);
      text(s, x + 58, y + 82 + i * 44, { size: 25, weight: i === 1 ? 900 : 700, align: "left", alpha: ap }); });
    text("tempo target 40% · too easy = +5%", x + 26, y + 214, { size: 23, weight: 800, color: GREY, align: "left", alpha: ap }); ctx.restore(); }
  if (!done) text("which line breaks you? 1–4 👇", W / 2, 1255, { size: 44, weight: 900 });
  if (!done) brand();
  pitch(ctx, t, T.pitch);
};
window.__ready = true;
