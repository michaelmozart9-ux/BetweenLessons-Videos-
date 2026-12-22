import { fxBegin, fxEnd, sparks, snow } from "../bl/fx.js";
import { setup, bg, text, rect, rrect, brand, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", TAN = "#c98a5a", PX = 330, SX = 100;
const MIDI = (n) => { const m = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 }[n[0]]; const sh = n[1] === "#" ? 1 : 0; return 12 * (+n.slice(1 + sh) + 1) + m + sh; };
const LANE = { R: { y0: 640, y1: 860, lo: 62, hi: 76 }, L: { y0: 900, y1: 1110, lo: 41, hi: 60 } };
const yOf = (h, n) => { const L = LANE[h], f = (MIDI(n) - L.lo) / (L.hi - L.lo); return L.y1 - 30 - f * (L.y1 - L.y0 - 60); };
function pad(x, l, hand, ev, lt, act) {
  let c = -1; ev.forEach((e, j) => { if (e.h === hand && lt >= e.t - 1e-4) c = j; });
  const p = act && c >= 0 ? Math.exp(-(lt - ev[c].t) * 10) : 0;
  ctx.save(); ctx.globalAlpha = act ? 1 : 0.25; ctx.translate(x, 1330); ctx.scale(1 + 0.1 * p, 1 + 0.1 * p);
  rrect(-200, -85, 400, 170, 40, p > 0.3 ? (hand === "R" ? BLUE : TAN) : CARD, ctx.globalAlpha, "#6b5738");
  text(l, 0, 2, { size: 46, weight: 900, color: p > 0.3 ? "#14110E" : INK, alpha: act ? 1 : 0.25 }); ctx.restore();
}
window.render = (t) => {
  bg(); snow(t, 0.14, 30);
  const N = T.steps.length, peek = t < T.peek - 1e-6; let r = 0; while (r < N - 1 && t >= T.steps[r + 1].st - 1e-6) r++;
  if (peek) r = 2;
  const lv = peek ? 2 : t >= T.end ? 0 : r, abs = (peek ? 0 : T.steps[r].st);
  const S = T.steps[r], lt = peek ? t + 2 * T.steps[2].u : t - S.st, real = r === 3 && !peek, done = t >= T.end;
  const pay = real && lt > 1.5;
  const evs = peek ? [] : S.ev.map((e) => e.t + abs), downs = peek ? [] : S.ev.filter((e) => e.h === "L" && e.k % 6 === 0).map((e) => e.t + abs);
  fxBegin(t, lv, evs, downs);
  text(pay ? "left hand = 1-2-3, 1-2-3.\nthe melody floats over it 🌟" : "silent night 🌟\ntap it. can your hands do this?", W / 2, 260,
    { size: pay ? 46 : 64, weight: 900, color: pay ? BLUE : INK });
  const cp = !peek && lt < 0.25 ? back(lt / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 480); ctx.scale(cp, cp);
  rrect(-300, -50, 600, 100, 50, r === 2 ? RED : BLUE); text(peek ? "step 3 👀 wait for it" : S.lab, 0, 2, { size: 48, weight: 900, color: "#14110E" }); ctx.restore();
  // lanes
  rrect(60, 600, 960, 530, 30, "#1d1712", 1, "#4a3c2a");
  text("right", 80, 620, { size: 26, weight: 800, color: GREY, align: "left" }); text("left", 80, 1090, { size: 26, weight: 800, color: GREY, align: "left" });
  rect(80, 880, 920, 2, INK, 0.15);
  ctx.save(); ctx.beginPath(); ctx.rect(62, 602, 956, 526); ctx.clip();
  const pos = Math.min(lt, (S.b - S.a) * S.u) / S.u;  // slot position
  for (let k = 0; k <= 48; k += 6) { const x = PX + (k - S.a - pos) * SX; if (x > 0 && x < 1060) rect(x - 1, 604, 2, 522, BLUE, 0.35); }
  T.notes.forEach((n) => {
    const x = PX + (n.k - S.a - pos) * SX, w = Math.min(n.d, n.h === "L" ? 1.7 : 6) * SX - 10; if (n.k < S.a || n.k >= S.b || x + w < 0 || x > 1060) return;
    const on = S.hands.includes(n.h), hit = on && pos >= n.k - S.a && pos < n.k - S.a + n.d && !done;
    rrect(x, yOf(n.h, n.n) - 18, w, 36, 10, hit ? "#fff3d6" : n.h === "R" ? BLUE : TAN, on ? 1 : 0.16);
  });
  ctx.restore(); rect(PX - 2, 604, 4, 522, INK, 0.75);
  if (!real) {
    pad(300, "👈 left", "L", S.ev, lt, S.hands.includes("L")); pad(780, "right 👉", "R", S.ev, lt, S.hands.includes("R"));
    text("which step broke you? 1, 2 or 3 👇", W / 2, 1510, { size: 52, weight: 900 });
  } else {
    const a = ease((lt - 0.4) / 0.4), x = 110, y = 1170 + (1 - a) * 60; ctx.save(); ctx.globalAlpha = a;
    rrect(x, y, 860, 380, 34, CARD, a, "rgba(224,168,75,.5)");
    text("your plan · silent night", x + 40, y + 54, { size: 38, weight: 900, color: BLUE, align: "left", alpha: a });
    text("example", x + 820, y + 54, { size: 26, weight: 800, color: GREY, align: "right", alpha: a });
    ["warm-up", "main work: bars 1–4, hands separate", "run-through"].forEach((s, i) => { rrect(x + 40, y + 104 + i * 60, 26, 26, 7, i === 1 ? BLUE : "#4a3f33", a);
      text(s, x + 88, y + 118 + i * 60, { size: 35, weight: i === 1 ? 900 : 700, align: "left", alpha: a }); });
    rrect(x + 40, y + 306, 420, 34, 17, "#3a2f24", a); rrect(x + 40, y + 306, 420 * 0.4 * clamp((lt - 0.9) / 0.6, 0.12), 34, 17, BLUE, a);
    text("tempo 40%", x + 820, y + 323, { size: 40, weight: 900, align: "right", alpha: a }); ctx.restore();
  }
  if (!peek) sparks(t, lv, S.ev.filter((e) => e.t <= lt).slice(-5).map((e) => [e.t + abs, PX, yOf(e.h, e.n)]));
  fxEnd(t, lv, downs);
  endCTA(clamp((t - T.end) / 0.3), 1705);
  if (!done) brand();
};
window.__ready = true;
