import { setup, bg, text, rrect, brand, planCard, endCTA, ctx, W, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
import { melStaff, curIdx } from "../bl/mel.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", OPT = [["A", "Jingle Bells"], ["B", "O Christmas Tree"], ["C", "Hark! The Herald\nAngels Sing"], ["D", "We Wish You a\nMerry Christmas"]];
window.render = (t) => {
  bg();
  const N = T.rounds.length; let r = 0; while (r < N - 1 && t >= T.rounds[r + 1].st - 1e-6) r++;
  const R = T.rounds[r], lt = t - R.st, rev = !!R.reveal, ra = rev ? ease(lt / 0.25) : 0;
  text("guess the carol 🎄\n1 note → 5 notes", W / 2, 290, { size: 80, weight: 900 });
  const lab = rev ? "answer 🎁" : `${R.k} note${R.k > 1 ? "s" : ""}`;
  const cp = lt < 0.3 && t > 0.3 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 560); ctx.scale(cp, cp);
  rrect(-220, -50, 440, 100, 50, rev ? BLUE : R.k === 5 ? RED : BLUE); text(lab, 0, 2, { size: 50, weight: 900, color: "#14110E" }); ctx.restore();
  const cur = curIdx(R.on, lt), playing = lt < R.play;
  melStaff(T.notes, { YB: 880, slot: 8, col: (j) => (j >= R.k ? "hide" : j === cur && playing && t < T.end ? BLUE : null) });
  if (!rev && !playing) { const p = clamp((lt - R.play) / T.guess); text("guess! 🤔", W / 2, 990, { size: 48, weight: 900, color: GREY }); rrect(200, 1030, 680 * (1 - p), 12, 6, BLUE); }
  OPT.forEach(([l, s], i) => {
    const x = 70 + (i % 2) * 480, y = 1090 + Math.floor(i / 2) * 200, ok = i === 3 && rev;
    rrect(x, y, 460, 180, 30, ok ? BLUE : "#2a2119", rev && !ok ? 0.35 + 0.65 * (1 - ra) : 1, ok ? BLUE : "#6b5738");
    text(l, x + 50, y + 90, { size: 60, weight: 900, color: ok ? "#14110E" : BLUE, alpha: rev && !ok ? 0.4 : 1 });
    text(s, x + 260, y + 90, { size: 40, weight: 800, color: ok ? "#14110E" : INK, alpha: rev && !ok ? 0.4 : 1 });
  });
  text("how many notes did you need? 👇", W / 2, 1530, { size: 48, weight: 900, alpha: t < T.end ? 1 : 1 - ease((t - T.end) / 0.3) });
  planCard(clamp((t - T.rounds[4].st - 0.2) / 0.4) * (1 - clamp((t - T.rounds[5].st) / 0.25)), 640, false);
  endCTA(clamp((t - T.end) / 0.3), 1690);
  if (t < T.end) brand();
};
window.__ready = true;
