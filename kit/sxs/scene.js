import { setup, bg, text, rrect, brand, planCard, endCTA, ctx, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
import { melStaff, curIdx } from "../bl/mel.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", SC = ["C5", "B4", "A4", "G4", "F4", "E4", "D4", "C4"], L2 = ["G4", "A4", "A4", "B4", "B4", "C5"];
const bars = (d, y, c, done, a = 1) => {            // length of each note = the only thing that changes
  const tot = d.reduce((x, z) => x + z, 0), w = 920; let x = 80;
  d.forEach((z, j) => { const ww = (w * z) / tot; rrect(x + 4, y, ww - 8, 64, 14, done || j === c ? BLUE : j < c ? "#8a6a38" : "#3a3029", a); x += ww; });
};
window.render = (t) => {
  bg();
  const N = T.steps.length, peek = t < T.peek - 1e-6; let r = 0; while (r < N - 1 && t >= T.steps[r + 1].st - 1e-6) r++;
  const S = T.steps[r], lt = t - S.st, fin = r === N - 1 && !peek, done = t >= T.end;
  if (peek || fin) { const g = ctx.createRadialGradient(W / 2, 950, 50, W / 2, 950, 1100), k = .25 + .25 * Math.exp(-(peek ? t : done ? t - T.end : lt) * 3); g.addColorStop(0, `rgba(224,168,75,${k})`); g.addColorStop(1, "rgba(224,168,75,0)"); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
  text("this scale is secretly\na Christmas song 🎄", W / 2, 285, { size: 84, weight: 900 });
  const c = peek ? -1 : curIdx(S.on, lt), cp = !peek && lt < .3 ? back(lt / .3) : 1;
  if (!fin) {
    ctx.save(); ctx.translate(W / 2, 520); ctx.scale(cp, cp); rrect(-330, -52, 660, 104, 52, peek ? RED : BLUE); text(peek ? "step 5 👀" : `${r + 1}/5 · ${S.lab}`, 0, 2, { size: 50, weight: 900, color: "#14110E" }); ctx.restore();
    text(peek ? "wait for this one" : r === 0 ? "C major, going down" : "same 8 notes, only the timing changes", W / 2, 655, { size: 46, weight: 800, color: GREY });
  } else { ctx.save(); ctx.translate(W / 2, 560); ctx.scale(.7 + .3 * cp, .7 + .3 * cp); text("Joy to the World", 0, 0, { size: 112, weight: 900, color: BLUE }); ctx.restore();
    text("5/5 · the first 8 notes are just a scale", W / 2, 680, { size: 44, weight: 800, color: GREY }); }
  const second = fin && (c >= 8 || done), ns = second ? L2 : SC, cc = second ? (done ? 5 : c - 8) : c;
  melStaff(["B4", ...ns], { YB: 1060, g: 50, slot: 9, col: (j) => (j === 0 ? "hide" : j - 1 === cc ? BLUE : null) });
  const d = peek ? T.steps[0].d : second ? [...S.d.slice(8), 8] : S.d.slice(0, 8);
  bars(d, 1235, cc, false, peek ? .5 : 1); text("how long each note lasts", W / 2, 1345, { size: 34, weight: 800, color: GREY });
  planCard(fin ? clamp((lt - .5) / .4) * clamp(1 - (t - T.end) / .12) : 0, 1400, false);
  if (fin && !done) text("know the scale?\nyou know the tune", 300, 1530, { size: 48, weight: 900 });
  if (!fin) { for (let j = 0; j < N; j++) rrect(W / 2 + (j - (N - 1) / 2) * 100 - 40, 1430, 80, 16, 8, peek ? "#3a3029" : j < r ? BLUE : j === r ? "#c08f42" : "#3a3029");
    text("at which step did you\nhear it? 1–5 👇", W / 2, 1560, { size: 60, weight: 900 }); }
  endCTA(clamp((t - T.end) / .3), 1560);
  if (!done) brand();
};
window.__ready = true;
