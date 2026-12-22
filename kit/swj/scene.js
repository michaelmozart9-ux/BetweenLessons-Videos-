import { setup, bg, text, glyph, rect, rrect, brand, planCard, endCTA, ctx, G, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
import { snow, fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const g = 40, YB = 1010, X0 = 50, X1 = 1030, RED = "#d9573f", KY = 1330;
const yOf = (s) => YB - s * g / 2;
const STEP = { 60: -2, 61: -2, 62: -1, 63.5: 0, 64: 0, 67: 2, 79: 9 };
const xs = T.mel.map((_, j) => 210 + j * 76);
const N = T.rounds.length;
const downs = T.notes.filter((n) => n.s === 3 && T.mel[n.j] && T.mel[n.j][1] % 4 === 0).map((n) => n.t).concat([T.end]);
window.render = (t) => {
  bg(); snow(t, 0.16);
  const peek = t < T.t0 - 0.05, fin = t >= T.end - 0.02;
  const r = peek ? 3 : Math.min(N - 1, Math.max(0, Math.floor((t - T.t0) / T.rl))), lt = peek ? t : t - T.t0 - r * T.rl, R = T.rounds[r];
  const playing = peek || (lt < T.play && !fin), guessing = !peek && !fin && lt >= T.play && lt < T.play + T.guess, reveal = !peek && !fin && lt >= T.play + T.guess;
  const L = fin ? 3 : r;
  fxBegin(t, L, T.accents, downs);
  text("spot the wrong note:", W / 2, 220, { size: 66, weight: 900 });
  text("Jingle Bells 🔔", W / 2, 320, { size: 84, weight: 900, color: BLUE });
  // round pill
  if (!fin) {
    const cp = lt < 0.3 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 480); ctx.scale(cp, cp);
    const hard = R.lab === "impossible", wpill = 640;
    rrect(-wpill / 2, -50, wpill, 100, 50, hard ? RED : BLUE);
    text(peek ? "round 4 👀 impossible" : `round ${r + 1}/4 · ${R.lab}`, 0, 2, { size: 46, weight: 900, color: hard ? "#fff" : "#14110E" }); ctx.restore();
  } else {
    text("how many did you get? /4 👇", W / 2, 480, { size: 58, weight: 900, color: BLUE, alpha: ease((t - T.end) / 0.25) });
  }
  // staff
  ctx.save(); ctx.strokeStyle = INK; ctx.lineWidth = 3;
  for (let k = 0; k < 5; k++) { ctx.beginPath(); ctx.moveTo(X0, YB - k * g); ctx.lineTo(X1, YB - k * g); ctx.stroke(); } ctx.restore();
  glyph(G.gClef, X0 + 12, yOf(2), 4 * g);
  const now = T.notes.filter((n) => n.s === (peek ? -1 : r) && t >= n.t && t < n.t + Math.max(0.16, n.d)).map((n) => n.j);
  const spawns = [];
  T.mel.forEach(([m, s8, l8], j) => {
    const x = xs[j], s = STEP[m], y = yOf(s), isW = reveal && j === R.i, on = now.includes(j);
    const col = on ? BLUE : INK;
    if (s <= -2) { ctx.save(); ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x - 36, yOf(-2)); ctx.lineTo(x + 36, yOf(-2)); ctx.stroke(); ctx.restore(); }
    const ga = isW ? 0.28 : 1;
    glyph(l8 >= 2 ? G.half : G.black, x - 0.59 * g, y, 4 * g, { color: col, alpha: ga });
    rect(x + 0.59 * g - 4, y - 3.4 * g, 4, 3.4 * g - 6, col, ga);
    text(`${j + 1}`, x, YB + 120, { size: 38, weight: 900, color: isW ? BLUE : GREY });
    if (isW) {
      const a = ease((lt - T.play - T.guess) / 0.2), ws = STEP[R.w], wy = yOf(ws), wx = x;
      if (ws <= -2) { ctx.save(); ctx.globalAlpha = a; ctx.strokeStyle = RED; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(wx - 30, yOf(-2)); ctx.lineTo(wx + 30, yOf(-2)); ctx.stroke(); ctx.restore(); }
      if (R.w === 61) glyph(G.sharp, wx - 1.7 * g, wy, 4 * g, { color: RED, alpha: a });
      glyph(G.black, wx - 0.59 * g, wy, 4 * g, { color: RED, alpha: a }); rect(wx + 0.59 * g - 4, wy - 3.4 * g, 4, 3.4 * g - 6, RED, a);
      if (R.w === 63.5) text("¼ tone ↓", wx, wy + 58, { size: 36, weight: 900, color: RED, alpha: a });
      ctx.save(); ctx.globalAlpha = a; ctx.strokeStyle = BLUE; ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(x, YB - 2 * g, 2.9 * g + (ws > 8 ? 60 : 0), 0, 7); ctx.stroke(); ctx.restore();
      if (r >= 1) spawns.push([T.t0 + r * T.rl + T.play + T.guess, x + 20, YB - 2 * g]);
    }
    if (on && r >= 2 && !peek) spawns.push([T.notes.find((n) => n.s === r && n.j === j).t, x, y]);
  });
  sparks(t, L, spawns);
  // keyboard
  const kn = T.notes.map((n) => ({ ...n, m: Math.round(n.m) === n.m ? n.m : -1 }));
  const xOf = keyboard(t, kn, KY, L, { lo: 48, hi: 84, h: 170, x0: 40, x1: W - 40 });
  pulses(t, L, kn.filter((n) => n.m > 0 && t - n.t >= 0 && t - n.t < 0.5), xOf, KY - 28);
  if (reveal && R.w === 63.5) { // the note between D# and E
    const a = ease((lt - T.play - T.guess) / 0.2), bx = (xOf(63) + xOf(64)) / 2 + 6;
    ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = RED; ctx.beginPath(); ctx.moveTo(bx, KY - 8); ctx.lineTo(bx - 18, KY - 40); ctx.lineTo(bx + 18, KY - 40); ctx.fill(); ctx.fillRect(bx - 3, KY, 6, 120); ctx.restore();
  }
  fxEnd(t, L, downs);
  // prompts
  if (playing) text("listen… 🎧", W / 2, 1240, { size: 46, weight: 800, color: GREY });
  if (guessing) { text("which number was wrong? 🤔", W / 2, 1210, { size: 52, weight: 900 }); rrect(X0 + 120, 1258, (X1 - X0 - 240) * (1 - (lt - T.play) / T.guess), 14, 7, BLUE); }
  if (reveal) {
    const a = ease((lt - T.play - T.guess) / 0.15);
    text(`note ${R.i + 1}: ${R.ex}`, W / 2, 1225, { size: 46, weight: 900, color: R.w === 63.5 ? RED : BLUE, alpha: a });
  }
  const pc = !peek && r === 3 && !fin ? clamp((lt - 0.3) / 0.4) : 0;
  planCard(pc, 1560, false);
  endCTA(clamp((t - T.end - 0.15) / 0.3), 1660);
  if (!fin && pc === 0) brand();
};
window.__ready = true;
