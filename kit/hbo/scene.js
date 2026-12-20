import { setup, bg, text, rrect, brand, planCard, endCTA, ctx, W, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
import { snow, fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const LV = T.levels, RED = "#d9573f", KY = 1150, E = 0.175, BX = 90, BW = 900, BY = 560, BH = 420;
window.render = (t) => {
  bg(); snow(t, 0.14);
  let i = 0; while (i < LV.length - 1 && t >= LV[i + 1].st - 1e-6) i++;
  const Lv = LV[i], lt = t - Lv.st, last = i === 4, fxL = [0, 1, 2, 2, 3][i], fin = t >= T.end - 4 * E - 0.02;
  fxBegin(t, fxL, T.accents, T.downs);
  text("Happy Birthday 🎂", W / 2, 220, { size: 80, weight: 900 });
  text("but every note is in the wrong octave", W / 2, 318, { size: 48, weight: 900, color: BLUE });
  // level pill
  { const cp = lt < 0.25 && t > 0.2 ? back(lt / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 450); ctx.scale(cp, cp);
    rrect(-250, -46, 500, 92, 46, i < 2 ? RED : BLUE); text(`level ${i + 1}/5 · ${Lv.lab}`, 0, 2, { size: 44, weight: 900, color: i < 2 ? "#fff" : "#14110E" }); ctx.restore(); }
  // pitch box: where each note sits (low..high)
  rrect(BX, BY, BW, BH, 26, "#1d1712", 1, "#4a3b28");
  text("high", BX + 20, BY + 34, { size: 26, weight: 700, color: GREY, align: "left" }); text("low", BX + 20, BY + BH - 22, { size: 26, weight: 700, color: GREY, align: "left" });
  const span = last ? 24 : 12, px = (b) => BX + 90 + (b / span) * (BW - 130), py = (m) => BY + BH - 30 - ((m - 21) / 87) * (BH - 60);
  const ns = T.notes.filter((n) => n.s === i && t >= n.t - 1e-6), evs = Lv.ev.slice(0, ns.length);
  ctx.save(); ctx.strokeStyle = last ? BLUE : "rgba(224,168,75,.55)"; ctx.lineWidth = last ? 6 : 4; ctx.beginPath();
  evs.forEach(([m, b], k) => (k ? ctx.lineTo(px(b), py(m)) : ctx.moveTo(px(b), py(m)))); ctx.stroke(); ctx.restore();
  evs.forEach(([m, b], k) => { const d = t - ns[k].t, r = 13 + 12 * Math.exp(-d * 8); ctx.save(); ctx.fillStyle = last ? BLUE : k === evs.length - 1 ? "#fff6dc" : BLUE; ctx.shadowColor = BLUE; ctx.shadowBlur = fxL >= 1 ? 18 : 0;
    ctx.beginPath(); ctx.arc(px(b), py(m), r, 0, 6.283); ctx.fill(); ctx.restore(); });
  // middle line
  if (!last) text("can you hear it yet? 🤔", W / 2, 1060, { size: 56, weight: 900 });
  else { const a = ease((lt - 0.1) / 0.3); text("SAME notes. right octaves 🤯", W / 2, 1045, { size: 58, weight: 900, color: BLUE, alpha: a });
    text("a real effect: the 'mysterious melody' (Diana Deutsch)", W / 2, 1098, { size: 30, weight: 700, color: GREY, alpha: a }); }
  const xOf = keyboard(t, T.notes, KY, fxL, { lo: 21, hi: 108, h: 180 });
  const rec = T.notes.filter((n) => t - n.t >= 0 && t - n.t < 0.7);
  pulses(t, fxL, rec, xOf, KY - 26);
  sparks(t, fxL, rec.map((n) => [n.t, xOf(n.m), KY - 10]));
  fxEnd(t, fxL, T.downs);
  for (let j = 0; j < 5; j++) rrect(W / 2 + (j - 2) * 90 - 36, 1370, 72, 16, 8, j <= i ? BLUE : "#3a3029");
  const pc = last && !fin ? clamp((lt - 0.5) / 0.4) : 0;
  text("at which level did you hear it? 1–5 👇", W / 2, 1460, { size: 46, weight: 900, alpha: last ? 1 - clamp((lt - 0.3) / 0.3) : 1 });
  planCard(pc, 1400, false);
  endCTA(fin ? clamp((t - (T.end - 4 * E)) / 0.3) : 0, 1620);
  if (!fin) brand();
};
window.__ready = true;
