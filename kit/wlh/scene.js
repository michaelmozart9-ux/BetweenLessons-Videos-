import { setup, bg, text, rrect, rect, brand, planCard, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
import { snow, fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", N = T.rounds.length, XL = 150, XR = 1000, DX = (XR - XL) / 26, YR = 690, YL = 890;
const HN = { L: "LEFT", R: "RIGHT" };
window.render = (t) => {
  bg(); snow(t, 0.12);
  const peek = t < T.t0 - 0.05, fin = t >= T.end - 0.02;
  const r = peek ? 2 : Math.min(N - 1, Math.max(0, Math.floor((t - T.t0) / T.rl))), lt = peek ? t : t - T.t0 - r * T.rl, R = T.rounds[r];
  const playing = peek || (lt < T.play && !fin), think = !peek && !fin && lt >= T.play && lt < T.play + T.think, reveal = !peek && !fin && lt >= T.play + T.think;
  const L = fin ? 3 : peek ? 2 : r + 1, sec = peek ? -1 : r;
  const ns = T.notes.filter((n) => n.s === sec && n.x >= 0);
  const downs = ns.filter((n) => n.h === "L" && [8, 14, 20, 0, 6, 12].includes(n.x)).map((n) => n.t).concat([T.end]);
  fxBegin(t, L, ns.filter((n) => n.x % 6 === 0).map((n) => n.t), downs);
  text("which hand is late? 🎧", W / 2, 215, { size: 72, weight: 900 });
  text("Für Elise", W / 2, 315, { size: 84, weight: 900, color: BLUE });
  if (!fin) {
    const cp = lt < 0.3 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 455); ctx.scale(cp, cp);
    const hard = R.lab === "impossible"; rrect(-330, -50, 660, 100, 50, hard ? RED : BLUE);
    text(peek ? "round 3 👀 impossible" : `round ${r + 1}/3 · ${R.lab}`, 0, 2, { size: 46, weight: 900, color: hard ? "#fff" : "#14110E" }); ctx.restore();
  } else text("how many did you get? /3 👇", W / 2, 455, { size: 58, weight: 900, color: BLUE, alpha: ease((t - T.end) / 0.25) });
  // lanes
  rrect(60, 590, W - 120, 400, 36, CARD, 1, "rgba(224,168,75,.35)");
  for (const [h, y] of [["R", YR], ["L", YL]]) {
    text(h, 105, y + 2, { size: 54, weight: 900, color: GREY });
    rect(XL - 10, y - 2, XR - XL + 20, 4, "#4a3f33");
  }
  // beat guides where both hands should land together
  const ra = reveal ? ease((lt - T.play - T.think) / 0.25) : 0;
  for (const x of [8, 14, 20]) { const gx = XL + x * DX; ctx.save(); ctx.setLineDash([10, 10]); ctx.strokeStyle = reveal ? RED : "rgba(185,167,142,.35)"; ctx.globalAlpha = reveal ? 0.4 + 0.6 * ra : 1; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(gx, YR - 60); ctx.lineTo(gx, YL + 60); ctx.stroke(); ctx.restore(); }
  const spawns = [];
  ns.forEach((n) => {
    const lateH = n.h === R.h, shift = lateH ? (reveal ? ra * Math.min(110, Math.max(30, R.ms * 0.7)) : 0) : 0;
    const x = XL + n.x * DX + shift, y = n.h === "R" ? YR : YL, on = t >= n.t && t < n.t + 0.2, done = t >= n.t;
    const col = reveal && lateH ? RED : on ? "#fff" : done ? BLUE : "#5a4d3e";
    ctx.save(); ctx.fillStyle = col; ctx.beginPath(); ctx.arc(x, y, on ? 20 : 15, 0, 7); ctx.fill(); ctx.restore();
    if (on && r >= 1 && [8, 14, 20].includes(n.x)) spawns.push([n.t, x, y]);
  });
  sparks(t, L, spawns);
  // prompts
  if (playing) text("listen… 🎧 one hand is late", W / 2, 1110, { size: 46, weight: 800, color: GREY });
  if (think) { text("LEFT or RIGHT? 🤔", W / 2, 1090, { size: 64, weight: 900 }); rrect(160, 1150, 760 * (1 - (lt - T.play) / T.think), 16, 8, BLUE); }
  if (reveal) text(`${HN[R.h]} hand · ${R.ms} ms late`, W / 2, 1110, { size: 60, weight: 900, color: R.lab === "impossible" ? RED : BLUE, alpha: ra });
  const xOf = keyboard(t, T.notes.filter((n) => n.s === sec || (fin && n.s === 3)), 1290, L, { lo: 40, hi: 80, h: 170, x0: 40, x1: W - 40 });
  pulses(t, L, T.notes.filter((n) => (n.s === sec || n.s === 3) && t - n.t >= 0 && t - n.t < 0.5), xOf, 1275);
  fxEnd(t, L, downs);
  const pc = !peek && r === 2 && !fin ? clamp((lt - 0.4) / 0.4) : 0;
  if (pc > 0) text("fix: hands separate first →", 300, 1640, { size: 34, weight: 800, color: GREY, alpha: ease(pc) });
  planCard(pc, 1515, false);
  endCTA(clamp((t - T.end - 0.1) / 0.3), 1660);
  if (!fin && pc === 0) brand();
};
window.__ready = true;
