import { setup, bg, text, rrect, brand, planCard, endCTA, ctx, W, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
import { curIdx } from "../bl/mel.js"; import { rhythm } from "../bl/rhy.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f";
window.render = (t) => {
  bg();
  const N = T.rounds.length; let r = 0; while (r < N - 1 && t >= T.rounds[r + 1].st - 1e-6) r++;
  const R = T.rounds[r], lt = t - R.st, last = r === N - 1, rev = lt >= R.rev, rev2 = last && lt >= R.rev2;
  text("guess the piece from\nONLY the rhythm 👏", W / 2, 290, { size: 82, weight: 900 });
  const cp = lt < 0.3 && t > 0.3 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(last ? 300 : W / 2, 530); ctx.scale(cp, cp);
  rrect(-230, -50, 460, 100, 50, last ? RED : BLUE); text(`${r + 1}/4 · ${R.lab}`, 0, 2, { size: 48, weight: 900, color: "#14110E" }); ctx.restore();
  // rhythm, spaced by note length
  const wt = (d, j) => Math.sqrt(d) * (r === 2 && j % 3 === 2 && j < 8 ? 1.25 : 1) + 0.35, tot = R.n.slice(0, -1).reduce((a, n, j) => a + wt(n[0], j), 0), w = r === 0 || last ? 600 : r === 1 ? 760 : 800, x0 = (W - w) / 2 - 10; let b = 0;
  const g = r === 2 ? 44 : 62, ns = R.n.map(([d, k, bm], j) => { const x = x0 + (b / tot) * w; b += wt(d, j); return { x, k, b: bm }; });
  const on = rev2 ? R.ron2 : rev ? R.ron : R.on, cur = curIdx(on, lt);
  rhythm(ns, 940, g, { line: [90, 990], col: (j) => (j <= cur ? BLUE : null) });
  if (!rev && lt >= R.play) { const p = clamp((lt - R.play) / (R.rev - R.play)); rrect(200, 1035, 680 * (1 - p), 12, 6, BLUE); }
  if (!last) {
    const a = rev ? ease((lt - R.rev) / 0.2) : 0;
    rrect(110, 1100, 860, 190, 34, a ? BLUE : "#2a2119", 1, "#6b5738");
    text(a ? R.ans : lt < R.play ? "👏👏👏" : "guess! 🤔", W / 2, 1197, { size: a ? 68 : 60, weight: 900, color: a ? "#14110E" : GREY });
  } else {
    const card = (x, l, s, hit, when) => { const a = hit ? back((lt - when) / 0.25) : 1; ctx.save(); ctx.translate(x + 220, 1200); ctx.scale(0.94 + 0.06 * a, 0.94 + 0.06 * a);
      rrect(-220, -120, 440, 240, 34, hit ? BLUE : "#2a2119", 1, "#6b5738"); text(l, 0, -45, { size: 56, weight: 900, color: hit ? "#14110E" : INK }); text(s, 0, 42, { size: 34, weight: 800, color: hit ? "#14110E" : GREY, lh: 1.15 }); ctx.restore(); };
    card(80, "wedding 💒", rev ? "Wagner\nBridal Chorus" : "A", rev, R.rev); card(560, "funeral 🖤", rev2 ? "Chopin\nFuneral March" : "B", rev2, R.rev2);
    if (rev) text(rev2 ? "BOTH. same rhythm 🤯" : "correct… wait for it", W / 2, 1420, { size: rev2 ? 76 : 52, weight: 900, color: rev2 ? BLUE : GREY });
    else text("wedding or funeral? 🤔", W / 2, 1420, { size: 56, weight: 900 });
  }
  if (!last) text("comment your score /4 👇", W / 2, 1440, { size: 52, weight: 900 });
  planCard(clamp((lt - 0.15) / 0.4) * (last ? 1 : 0), 420, false);
  endCTA(clamp((t - T.end) / 0.3), 1640);
  if (t < T.end) brand();
};
window.__ready = true;
