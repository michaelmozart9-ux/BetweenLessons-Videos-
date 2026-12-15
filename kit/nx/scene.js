import { setup, bg, text, glyph, rect, rrect, brand, planCard, endCTA, ctx, G, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const g = 46, YB = 1090, X0 = 60, X1 = 1020, RED = "#d9573f";
const dia = (w) => +w.slice(-1) * 7 + "CDEFGAB".indexOf(w[0]);
const yOf = (s) => YB - s * g / 2;
window.render = (t) => {
  bg();
  const N = T.rounds.length; let r = 0; while (r < N - 1 && t >= T.rounds[r + 1].st - 1e-6) r++;
  const R = T.rounds[r], lt = t - R.st, playing = lt < R.play, reveal = lt >= R.play + T.guess, ra = ease((lt - R.play - T.guess) / 0.15);
  text("what note comes next?\neasy → impossible 🎹", W / 2, 300, { size: 74, weight: 900 });
  const cp = lt < 0.3 && t > 0.3 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 735); ctx.scale(cp, cp);
  rrect(-270, -46, 540, 92, 46, R.lab === "impossible" ? RED : BLUE); text(`${r + 1}/5 · ${R.lab}`, 0, 2, { size: 44, weight: 900, color: "#14110E" }); ctx.restore();
  ctx.save(); ctx.strokeStyle = INK; ctx.lineWidth = 3;
  for (let k = 0; k < 5; k++) { ctx.beginPath(); ctx.moveTo(X0, YB - k * g); ctx.lineTo(X1, YB - k * g); ctx.stroke(); } ctx.restore();
  glyph(G.gClef, X0 + 12, yOf(2), 4 * g);
  const n = R.n.length, wt = R.n.map(([w], j) => (j === 0 ? 0 : w.length === 3 ? 1.35 : 1)), tot = wt.reduce((x, y) => x + y, 0);
  const sp = Math.min(120, (950 - (R.n[0][0].length === 3 ? 268 : 226)) / tot); let acc = 950 - tot * sp; const xs = wt.map((v) => (acc += v * sp));
  let cur = -1; if (playing) R.on.forEach((o, j) => { if (lt >= o - 1e-4) cur = j; });
  R.n.forEach(([w], j) => {
    const x = xs[j], y = yOf(dia(w) - 30), miss = j === n - 1;
    if (miss && !reveal) { const p = playing ? 0 : 0.5 + 0.5 * Math.cos((lt - R.play) / T.guess * 6 * Math.PI);
      rrect(x - 46, YB - 5.2 * g, 92, 6.4 * g, 22, "#3a2c18", 1, BLUE); text("?", x, YB - 2 * g, { size: 92 + 16 * p, weight: 900, color: BLUE }); return; }
    if (miss) rrect(x - 56, YB - 5.2 * g, 102, 6.4 * g, 22, BLUE, 0.2 * ra);
    const col = miss || j === cur ? BLUE : INK;
    if (w.length === 3) glyph(w[1] === "#" ? G.sharp : G.flat, x - 1.36 * g, y, 3.4 * g, { color: col });
    glyph(G.black, x - 0.59 * g, y, 4 * g, { color: col });
  });
  R.op.forEach((o, j) => {
    const x = W / 2 + (j - 1) * 300, ok = reveal && j === R.ok;
    rrect(x - 130, 1220, 260, 130, 30, ok ? BLUE : "#2a2119", reveal && !ok ? 0.4 : 1, ok ? BLUE : "#6b5738");
    text(o, x, 1288, { size: 76, weight: 900, color: ok ? "#14110E" : INK, alpha: reveal && !ok ? 0.4 : 1 });
  });
  if (playing) text("listen… 🎧", W / 2, 1430, { size: 48, weight: 800, color: GREY });
  else if (!reveal) { text("sing it in your head!", W / 2, 1420, { size: 50, weight: 900 }); rrect(X0 + 130, 1470, (X1 - X0 - 260) * (1 - (lt - R.play) / T.guess), 14, 7, BLUE); }
  else { text(`${R.ans} · ${R.by}`, W / 2, 1425, { size: 50, weight: 900, color: BLUE, alpha: ra });
    if (r === N - 1) text("how many did you get? comment /5 👇", W / 2, 1500, { size: 44, weight: 900, alpha: ease((lt - R.play - T.guess - 0.1) / 0.2) }); }
  planCard(clamp((t - T.rounds[N - 1].st) / 0.4), 410, false);
  endCTA(clamp((t - (T.duration - 1.45)) / 0.3), 1670);
  if (t < T.duration - 1.45) brand();
};
window.__ready = true;
