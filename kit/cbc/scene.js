import { setup, bg, text, rect, rrect, brand, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
import { rhythm } from "../bl/rhy.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", X0 = 200, BW = 132, Y0 = 760, DY = 180, g = 26;
// build note positions for the first 2 bars of each level
const NOTES = T.levels.map((L) => { const ns = []; let b = 0, grp = 0;
  L.bars.slice(0, 2).forEach((bar) => bar.forEach(([d, k]) => { const beat = Math.floor(b + 1e-6);
    ns.push({ x: X0 + 20 + b * BW, k, at: b, b: k === "q" ? null : beat }); b += d; })); return ns; });
function clapIcon(p, x, y) { ctx.save(); ctx.translate(x, y); const s = 1 + 0.35 * p; ctx.scale(s, s); ctx.globalAlpha = 0.35 + 0.65 * p;
  text("👏", 0, 0, { size: 120 }); ctx.restore(); }
window.render = (t) => {
  bg();
  const N = T.levels.length, peek = t < T.peek - 1e-6; let r = 0; while (r < N - 1 && t >= T.levels[r + 1].st - 1e-6) r++;
  if (peek) r = N - 1;
  const L = T.levels[r], lt = peek ? t : t - L.st, done = t >= T.end, B = L.beat;
  text("carol of the bells 🔔\nclap along. which line breaks you?", W / 2, 250, { size: 60, weight: 900 });
  const cp = !peek && lt < 0.25 ? back(lt / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 470); ctx.scale(cp, cp);
  rrect(-330, -52, 660, 104, 52, r === N - 1 ? RED : BLUE);
  text(peek ? "level 4 👀 wait for it" : done ? "you made it? 👇" : `${r + 1}/4 · ${L.lab} · ${L.bpm} bpm`, 0, 2, { size: 48, weight: 900, color: "#14110E" }); ctx.restore();
  const pos = (lt / B) % 6, rep = Math.floor(lt / B / 6);
  for (let i = 0; i < N; i++) {
    const y = Y0 + i * DY, act = i === r && !done, past = !peek && (i < r || done);
    if (act) rrect(70, y - 120, W - 140, 160, 24, "rgba(224,168,75,.13)");
    text(`${i + 1}`, 120, y - 30, { size: 46, weight: 900, color: act ? (i === 3 ? RED : BLUE) : GREY });
    if (i === 3) text("×2", 1000, y - 30, { size: 34, weight: 900, color: GREY });
    rect(X0 + 3 * BW - 2, y - 75, 3, 75, INK, 0.35);
    rhythm(NOTES[i], y, g, { line: [X0, X0 + 6 * BW + 30], alpha: act || past ? 1 : (peek ? 0.18 : 0.4),
      col: (j) => (past || (act && NOTES[i][j].at <= pos + 1e-3 && (i < 3 || rep >= 0)) ? BLUE : null) });
    if (act) rect(X0 + 20 + pos * BW - 2, y - 110, 4, 135, BLUE, 0.75);
  }
  // clap pulse
  let p = 0; if (!done) { const on = L.on; let c = -1; on.forEach((o, j) => { if (lt >= o - 1e-4) c = j; }); if (c >= 0) p = Math.exp(-(lt - on[c]) * 12); }
  else p = Math.exp(-(t - T.end) * 5);
  clapIcon(p, r === 3 && !peek || done ? 250 : W / 2, 1440);
  // plan card during level 4
  const a = r === 3 && !peek ? ease((lt - 0.4) / 0.4) : 0;
  if (a > 0) { const x = W - 30 - 510 + (1 - a) * 540, y = 1358; ctx.save(); ctx.globalAlpha = a;
    rrect(x, y, 510, 230, 28, CARD, a, "rgba(224,168,75,.5)");
    text("your plan · carol of the bells", x + 26, y + 40, { size: 25, weight: 900, color: BLUE, align: "left", alpha: a });
    text("example", x + 486, y + 206, { size: 20, weight: 800, color: GREY, align: "right", alpha: a });
    ["warm-up", "main work · built-in metronome", "run-through"].forEach((s, i) => { rrect(x + 26, y + 72 + i * 44, 20, 20, 6, i === 1 ? BLUE : "#4a3f33", a);
      text(s, x + 58, y + 82 + i * 44, { size: 26, weight: i === 1 ? 900 : 700, align: "left", alpha: a }); });
    text("tempo target 40% → 100%", x + 26, y + 206, { size: 24, weight: 800, color: GREY, align: "left", alpha: a }); ctx.restore(); }
  endCTA(clamp((t - T.end) / 0.3), 1705);
  if (!done) brand();
};
window.__ready = true;
