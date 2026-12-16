import { setup, bg, text, rect, rrect, brand, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
import { curIdx } from "../bl/mel.js"; import { rhythm } from "../bl/rhy.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", X0 = 130, BW = 215, YR = 800, YL = 1060, g = 44;
const LN = [], RN = [];
for (let b = 0; b < 4; b++) { for (let k = 0; k < 3; k++) LN.push({ x: X0 + (b + k / 3) * BW, k: "8", b, at: b + k / 3 });
  if (b % 2 === 0) RN.push({ x: X0 + b * BW, k: "8.", b, at: b }, { x: X0 + (b + 0.75) * BW, k: "16", b, at: b + 0.75 }); else RN.push({ x: X0 + b * BW, k: "q", b: null, at: b }); }
const pad = (x, l, on, lt, act) => { const c = act ? curIdx(on, lt) : -1, dt = c >= 0 ? lt - on[c] : 9, p = act ? Math.exp(-dt * 9) : 0;
  ctx.save(); ctx.globalAlpha = act ? 1 : 0.28; ctx.translate(x, 1330); ctx.scale(1 + 0.1 * p, 1 + 0.1 * p);
  rrect(-200, -85, 400, 170, 40, p > 0.25 ? BLUE : CARD, ctx.globalAlpha, "#6b5738"); text(l, 0, 2, { size: 46, weight: 900, color: p > 0.25 ? "#14110E" : INK, alpha: act ? 1 : 0.28 }); ctx.restore(); };
window.render = (t) => {
  bg();
  const N = T.segs.length; let r = 0; while (r < N - 1 && t >= T.segs[r + 1].st - 1e-6) r++;
  const S = T.segs[r], lt = t - S.st, real = r === 3, B = T.beat, aL = r !== 1, aR = r !== 0;
  text(real ? "in the real piece your\nRIGHT hand plays both 💀" : "moonlight sonata 🌙\ntap it. can your hands do this?", W / 2, 280, { size: real ? 74 : 64, weight: 900, color: real ? BLUE : INK });
  const cp = lt < 0.3 && t > 0.3 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 480); ctx.scale(cp, cp);
  rrect(-270, -50, 540, 100, 50, r === 2 ? RED : BLUE); text(S.lab, 0, 2, { size: 50, weight: 900, color: "#14110E" }); ctx.restore();
  if (!real) {
    const pos = lt / B;
    rhythm(RN, YR, 38, { line: [80, 1000], alpha: aR ? 1 : 0.22, col: (j) => (aR && RN[j].at <= pos + 1e-3 ? BLUE : null) });
    rhythm(LN, YL, g, { line: [80, 1000], alpha: aL ? 1 : 0.22, trip: true, col: (j) => (aL && LN[j].at <= pos + 1e-3 ? BLUE : null) });
    rect(X0 + pos * BW - 2, YR - 190, 4, YL - YR + 230, BLUE, 0.6);
    pad(300, "👈 left", S.l, lt, aL); pad(780, "right 👉", S.r, lt, aR);
    text("which step broke you? 1, 2 or 3 👇", W / 2, 1510, { size: 52, weight: 900 });
  } else {
    // falling view of the real right hand: gold melody over grey triplets, moving past a playhead
    const PX = 400, rt = Math.min(lt, T.end - S.st - 0.02), SX = 230, y0 = 640; rrect(60, y0 - 40, 960, 330, 30, "#1d1712", 1, "#4a3c2a");
    ctx.save(); ctx.beginPath(); ctx.rect(262, y0 - 38, 756, 326); ctx.clip();
    const bar = (o, d, y, c, h) => { const x = PX + ((o - rt) / B) * SX; if (x > 1060 || x + d * SX < 40) return; const hit = rt >= o && rt < o + d * B; rrect(x, y, d * SX - 8, h, 12, hit ? BLUE : c); };
    const md = [0.75, 0.25, 3, 0.75, 0.25, 2, 2]; S.r.forEach((o, j) => bar(o, md[j], y0 + (j === 5 ? 0 : 22), "#8a6a35", 46));
    S.l.forEach((o, j) => bar(o, 1 / 3, y0 + 210 - (j % 3) * 55, "#5a4c3c", 34)); rect(PX - 2, y0 - 38, 4, 326, INK, 0.7); ctx.restore();
    text("melody", 90, y0 + 44, { size: 30, weight: 800, color: GREY, align: "left" }); text("triplets", 90, y0 + 170, { size: 30, weight: 800, color: GREY, align: "left" });
    const a = ease((lt - 0.5) / 0.4), x = 110, y = 980 + (1 - a) * 60; ctx.save(); ctx.globalAlpha = a;
    rrect(x, y, 860, 400, 34, CARD, a, "rgba(224,168,75,.5)");
    text("your plan · moonlight sonata", x + 40, y + 56, { size: 38, weight: 900, color: BLUE, align: "left", alpha: a }); text("example", x + 820, y + 56, { size: 26, weight: 800, color: GREY, align: "right", alpha: a });
    ["warm-up", "main work: bars 5–8, hands separate", "run-through"].forEach((s, i) => { rrect(x + 40, y + 112 + i * 62, 26, 26, 7, i === 1 ? BLUE : "#4a3f33", a); text(s, x + 88, y + 126 + i * 62, { size: 36, weight: i === 1 ? 900 : 700, align: "left", alpha: a }); });
    rrect(x + 40, y + 318, 420, 34, 17, "#3a2f24", a); rrect(x + 40, y + 318, 420 * 0.4 * clamp((lt - 0.8) / 0.6, 0.12), 34, 17, BLUE, a); text("tempo 40%", x + 820, y + 335, { size: 40, weight: 900, align: "right", alpha: a }); ctx.restore();
    text("which step broke you? 1, 2 or 3 👇", W / 2, 1490, { size: 52, weight: 900, alpha: 1 - ease((t - T.end) / 0.3) });
  }
  endCTA(clamp((t - T.end) / 0.3), 1640);
  if (t < T.end) brand();
};
window.__ready = true;
