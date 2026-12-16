import { setup, bg, text, rrect, brand, planCard, endCTA, wave, ctx, W, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", KW = 960 / 52, X0 = 60, Y0 = 1090, KH = 230, isB = (m) => [1, 3, 6, 8, 10].includes(m % 12);
const pos = {}; { let w = 0; for (let m = 21; m <= 108; m++) { if (isB(m)) pos[m] = X0 + w * KW - KW * 0.3; else { pos[m] = X0 + w * KW; w++; } } }
function kb(lit) {           // lit(m) -> 0..1
  rrect(X0 - 14, Y0 - 16, 988, KH + 30, 18, "#3a2c1d");
  for (const b of [false, true]) for (let m = 21; m <= 108; m++) { if (isB(m) !== b) continue; const a = lit(m);
    if (!b) { rrect(pos[m] + 0.8, Y0, KW - 1.6, KH, 4, a ? "#FFB84A" : "#EFE6D4"); } else rrect(pos[m], Y0, KW * 0.6, KH * 0.62, 3, a ? "#E5892B" : "#1b1510"); }
}
window.render = (t) => {
  bg();
  const N = T.rounds.length; let r = 0; while (r < N - 1 && t >= T.rounds[r + 1].st - 1e-6) r++;
  const R = T.rounds[r], lt = t - R.st, last = r === N - 1, k = R.n.length, rev = lt >= R.rev - 1e-6;
  text("how many notes\ndo you hear? 🎧", W / 2, 300, { size: 92, weight: 900 });
  if (!(last && rev)) { const cp = lt < 0.3 && t > 0.3 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(last ? 290 : W / 2, 520); ctx.scale(cp, cp);
  rrect(-220, -48, 440, 96, 48, r >= 4 ? RED : BLUE); text(`${r + 1}/6 · ${R.lab}`, 0, 2, { size: 46, weight: 900, color: "#14110E" }); ctx.restore(); }
  const px = last ? 290 : W / 2;
  if (!rev) {
    const s = 1 + 0.06 * Math.exp(-lt * 6); ctx.save(); ctx.translate(px, 760); ctx.scale(s, s); text("?", 0, 0, { size: 300, weight: 900, color: GREY }); ctx.restore();
    wave(T.env, T.fps, t, W / 2, 985, 900, 110, r >= 4 ? RED : BLUE);
    const p = clamp(lt / R.rev); rrect(200, 1365, 680 * (1 - p), 12, 6, BLUE);
  } else {
    const a = back((lt - R.rev) / 0.25); ctx.save(); ctx.translate(W / 2, last ? 730 : 760); ctx.scale(0.6 + 0.4 * a, 0.6 + 0.4 * a);
    text(`${k}`, 0, 0, { size: last ? 400 : 320, weight: 900, color: BLUE }); ctx.restore();
    text(last ? "every key on the piano 🤯" : ["", "same note, an octave apart 😏", "", "", "one for each finger"][r], W / 2, last ? 1000 : 985, { size: last ? 60 : 50, weight: 900 });
  }
  const sweep = last ? (lt - (R.rev - 0.42)) / 0.42 : 0;
  kb((m) => (last ? (m - 21) / 88 <= sweep && sweep > 0 : rev && lt - R.rev >= R.n.indexOf(m) * 0.045 && R.n.includes(m)));
  for (let j = 0; j < N; j++) rrect(W / 2 + (j - (N - 1) / 2) * 90 - 36, 1425, 72, 16, 8, j < r || (j === r && rev) ? BLUE : j === r ? "#8a6a38" : "#3a3029");
  if (t < T.end) text("comment your score /6 👇", W / 2, 1520, { size: 54, weight: 900 });
  planCard(last && !rev ? clamp((lt - 0.2) / 0.4) : last ? clamp(1 - (lt - R.rev) / 0.12) : 0, 600, false);
  endCTA(clamp((t - T.end) / 0.3), 1600);
  if (t < T.end) brand();
};
window.__ready = true;
