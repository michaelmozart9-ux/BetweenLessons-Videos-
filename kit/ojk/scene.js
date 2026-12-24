// Ode to Joy with 5 -> 3 -> 1 keys: allowed keys marked on the keyboard, others dimmed.
import { setup, bg, text, rrect, brand, planCard, endCTA, ctx, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
import { snow, fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const U = T.ui, S = T.secs, KY = 1130, RED = "#d9573f";
const NAME = { 62: "D", 64: "E", 66: "F#", 67: "G", 69: "A" };
const SUB = ["the real tune", "only D, F#, A", "only D… still Ode to Joy?"];
const secAt = (t) => { let k = -1; S.forEach((s, i) => { if (t >= s.st - 0.05) k = i; }); return k; };
window.render = (t) => {
  bg(); snow(t, 0.14);
  const peek = t < S[0].st - 0.05, k = secAt(t), fin = t >= T.end - 0.02;
  const lv = peek ? 2 : Math.max(0, k), L = peek ? 3 : fin ? 3 : [0, 2, 3][lv];
  fxBegin(t, L, T.accents, T.downs);
  text(U.piece, W / 2, 230, { size: 80, weight: 900 });
  text("with fewer and fewer keys", W / 2, 330, { size: 58, weight: 900, color: BLUE });
  S.forEach((c, i) => {
    const x = 75 + i * 320, y = 430, act = !peek && i === k && !fin, done = !peek && (i < k || fin);
    rrect(x, y, 290, 200, 28, act ? "#3a2d1c" : "#241c14", 1, act ? BLUE : "#5a4830");
    text(`level ${i + 1}`, x + 145, y + 62, { size: 38, weight: 800, color: act ? BLUE : done ? INK : GREY });
    text(c.label, x + 145, y + 140, { size: 54, weight: 900, color: act ? INK : done ? INK : GREY });
  });
  if (peek) {
    const p = back(clamp(t / 0.25)); ctx.save(); ctx.translate(W / 2, 820); ctx.scale(p, p);
    rrect(-330, -70, 660, 140, 70, RED); text("1 key 👀 wait for it", 0, 2, { size: 54, weight: 900, color: "#fff" }); ctx.restore();
  } else if (fin) {
    const p = back(clamp((t - T.end) / 0.3)); ctx.save(); ctx.translate(W / 2, 800); ctx.scale(p, p);
    text("it only needs 5 keys 🤯", 0, 0, { size: 84, weight: 900, color: BLUE }); ctx.restore();
    text("where did it break? comment 1–3", W / 2, 960, { size: 46, weight: 800, color: INK, alpha: ease((t - T.end - 0.2) / 0.3) });
  } else {
    const s = S[k], lt = t - s.st, p = lt < 0.25 ? back(lt / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 810); ctx.scale(p, p);
    text(s.label, 0, 0, { size: 150, weight: 900, color: BLUE }); ctx.restore();
    text(SUB[k], W / 2, 975, { size: 50, weight: 800, color: k === 2 ? INK : GREY });
  }
  // dim keys that are not allowed in this level (drawn after the keyboard)
  const xOf = keyboard(t, T.notes, KY, L);
  const allowed = fin ? U.keys[0] : U.keys[lv];
  ctx.save(); ctx.fillStyle = "#14110E"; ctx.globalAlpha = 0.62; ctx.fillRect(30, KY, W - 60, 190); ctx.restore();
  // re-highlight the allowed keys area with gold outlines + names
  const ww = (W - 60) / 36, isB = (m) => [1, 3, 6, 8, 10].includes(m % 12), cx = (m) => isB(m) ? xOf(m) - 0.18 * ww : xOf(m);
  const kw = (m) => isB(m) ? ww * 0.64 : ww - 2, kh = (m) => isB(m) ? 118 : 190;
  allowed.forEach((m) => {
    const x = cx(m); ctx.save(); ctx.fillStyle = isB(m) ? "#3a2d1c" : "#efe6d2"; ctx.fillRect(x - kw(m) / 2, KY, kw(m), kh(m));
    ctx.strokeStyle = BLUE; ctx.lineWidth = 4; ctx.strokeRect(x - kw(m) / 2, KY, kw(m), kh(m)); ctx.restore();
    text(NAME[m], x, KY + (isB(m) ? -40 : 240), { size: 30, weight: 900, color: BLUE });
  });
  const on = T.notes.filter((n) => t - n.t >= 0 && t - n.t < Math.max(0.15, n.d));
  on.forEach((n) => { const x = cx(n.m); ctx.save(); ctx.globalAlpha = 0.95; ctx.fillStyle = BLUE; ctx.shadowColor = BLUE; ctx.shadowBlur = 20 + 10 * L; ctx.fillRect(x - kw(n.m) / 2, KY, kw(n.m), kh(n.m)); ctx.restore(); });
  const recentNotes = T.notes.filter((n) => t - n.t >= 0 && t - n.t < 0.7);
  pulses(t, L, recentNotes, xOf, KY - 30);
  sparks(t, L, recentNotes.map((n) => [n.t, xOf(n.m), KY - 10]));
  fxEnd(t, L, T.downs);
  const pc = k === 2 && !fin ? clamp((t - S[2].st - 0.4) / 0.4) : 0;
  text("got a keyboard for Christmas? 🎄", W / 2, 1470, { size: 44, weight: 900, alpha: fin ? 0 : 1 - pc });
  planCard(pc, 1400, false);
  endCTA(clamp((t - T.end - 0.25) / 0.3), 1640);
  if (!fin) brand();
};
window.__ready = true;
