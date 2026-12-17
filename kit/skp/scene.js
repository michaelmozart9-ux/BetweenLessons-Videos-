import { setup, bg, text, rrect, brand, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
import { melStaff } from "../bl/mel.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", M = ["F#5","E5","D5","C#5","B4","A4","B4","C#5","D5"], ICON = ["🎄", "🎁", "🍗"];
const on = [...T.ev, T.end], dayOf = (i) => (i < 4 ? i : i + 3);   // cell index for note i (3 skipped cells)
window.render = (t) => {
  bg();
  let n = -1; on.forEach((o, i) => { if (t >= o - 1e-4) n = i; });
  const ph = t < T.skip ? 0 : t < T.restart ? 1 : t < T.go ? 2 : 3, sk = ph === 0 ? 0 : ph === 1 ? Math.min(3, Math.floor((t - T.skip) / T.sd) + 1) : 3;
  text("what happens if you skip\npiano over christmas? 🎄", W / 2, 280, { size: 76, weight: 900 });
  const st = [0, T.skip, T.restart, T.go][ph], lt = t - st, cp = lt < 0.3 && t > 0.3 ? back(lt / 0.3) : 1;
  ctx.save(); ctx.translate(W / 2, 480); ctx.scale(cp, cp); rrect(-400, -52, 800, 104, 52, ph === 1 || ph === 2 ? RED : BLUE);
  text(["one chord of canon a day", `skipped: ${sk} day${sk > 1 ? "s" : ""}`, "back to the start? 😩", "your plan just waited"][ph], 0, 2, { size: 52, weight: 900, color: "#14110E" }); ctx.restore();
  // calendar 20-31 dec
  const cw = 148, gx = 12, x0 = (W - (6 * cw + 5 * gx)) / 2, y0 = 580, ch = 130;
  for (let c = 0; c < 12; c++) { const x = x0 + (c % 6) * (cw + gx), y = y0 + Math.floor(c / 6) * (ch + gx), isS = c >= 4 && c < 7, note = c < 4 ? c : c - 3;
    const done = isS ? c - 4 < sk : n >= note, now = isS ? ph === 1 && c - 4 === sk - 1 : n === note && ph !== 1 && ph !== 2;
    const born = isS ? T.skip + (c - 4) * T.sd : on[note], s = done ? 1 + 0.1 * Math.exp(-(t - born) * 7) : 1;
    ctx.save(); ctx.translate(x + cw / 2, y + ch / 2); ctx.scale(s, s);
    rrect(-cw / 2, -ch / 2, cw, ch, 22, done ? (isS ? "#4a2a22" : BLUE) : CARD, 1, now ? INK : "rgba(224,168,75,.25)");
    text(`${20 + c} dec`, 0, -34, { size: 28, weight: 800, color: done && !isS ? "#14110E" : GREY });
    if (done) text(isS ? ICON[c - 4] : "♪", 0, 22, { size: 54, weight: 900, color: "#14110E" }); ctx.restore(); }
  // the tune so far
  const YB = 1130, upto = n, rs = ph === 2, ri = rs ? (t - T.restart < 0.5 ? 0 : 1) : -1, shake = rs && lt > 0.86 ? Math.sin(t * 90) * 12 * (1 - clamp((lt - 0.86) / 0.4)) : 0;
  ctx.save(); ctx.translate(shake, 0);
  const xs = melStaff(M, { YB, g: 40, slot: 9, col: (j) => (rs ? (lt > 0.86 ? (j < 4 ? RED : "hide") : j === ri ? RED : j < 4 ? INK : "hide") : j > upto ? "hide" : j === upto && ph !== 1 ? BLUE : INK) });
  ctx.restore();
  if (ph === 1 || ph === 2) { const a = 0.45 + 0.4 * Math.abs(Math.sin(t * 5)); text("?", xs[4], YB - 70, { size: 110, weight: 900, color: BLUE, alpha: a }); }
  if (ph === 2 && lt > 0.86) text("❌", W / 2, 1270, { size: 90 });
  if (ph === 1) text("the tune is stuck here…", W / 2, 1270, { size: 46, weight: 800, color: GREY });
  if (ph === 0) text("pachelbel · canon in D", W / 2, 1270, { size: 40, weight: 800, color: GREY });
  if (ph === 3) { const a = ease((lt - 0.1) / 0.35), x = 110, y = 1205 + (1 - a) * 60; ctx.save(); ctx.globalAlpha = a;
    rrect(x, y, 860, 262, 34, CARD, a, "rgba(224,168,75,.5)");
    text("your plan · canon in D · next session", x + 36, y + 50, { size: 36, weight: 900, color: BLUE, align: "left", alpha: a }); 
    text("main work: right where you stopped", x + 36, y + 112, { size: 35, weight: 900, align: "left", alpha: a });
    text("missed days don't pile up. no cramming.", x + 36, y + 166, { size: 33, weight: 700, color: GREY, align: "left", alpha: a });
    rrect(x + 36, y + 206, 440, 28, 14, "#3a2f24", a); rrect(x + 36, y + 206, 440 * 0.4 * clamp((lt - 0.4) / 0.6, 0.12), 28, 14, BLUE, a);
    text("tempo 40%", x + 500, y + 221, { size: 34, weight: 900, align: "left", alpha: a }); text("example", x + 824, y + 221, { size: 26, weight: 800, color: GREY, align: "right", alpha: a }); ctx.restore(); }
  if (t < T.end) text("how many days will you skip?\nbe honest 👇", W / 2, 1580, { size: 54, weight: 900 });
  endCTA(clamp((t - T.end) / 0.3), 1640);
  if (t < T.end) brand();
};
window.__ready = true;
