import { setup, bg, text, rrect, brand, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
import { fxBegin, fxEnd, sparks, snow } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", LOK = 72, HIK = 101, X0 = 40, Y0 = 930, KH = 300, isB = (m) => [1, 3, 6, 8, 10].includes(m % 12);
let nw = 0; for (let m = LOK; m <= HIK; m++) if (!isB(m)) nw++;
const KW = (W - 2 * X0) / nw, cx = {}; { let w = 0; for (let m = LOK; m <= HIK; m++) { if (isB(m)) cx[m] = X0 + w * KW; else { cx[m] = X0 + (w + 0.5) * KW; w++; } } }
const ky = (m) => (isB(m) ? Y0 + KH * 0.45 : Y0 + KH * 0.8);
const N = T.levels.length;
function kb(lit, lvl) {
  rrect(X0 - 14, Y0 - 20, W - 2 * X0 + 28, KH + 36, 18, "#3a2c1d");
  for (const pass of [0, 1]) for (let m = LOK; m <= HIK; m++) if (isB(m) === !!pass) {
    const h = lit[m] || 0; if (h > 0.05 && lvl) { ctx.save(); ctx.shadowColor = BLUE; ctx.shadowBlur = 16 + 18 * lvl * h; }
    if (pass) rrect(cx[m] - KW * 0.32, Y0, KW * 0.64, KH * 0.6, 6, h > 0.05 ? "#FFB84A" : "#1b1510");
    else rrect(cx[m] - KW / 2 + 2, Y0, KW - 4, KH, 7, h > 0.05 ? "#FFB84A" : "#EFE6D4");
    if (h > 0.05 && lvl) ctx.restore(); }
}
// fingertip position at time lt within level L
function tip(L, lt) {
  const on = L.on, ns = on.map((_, k) => (k % 2 ? L.hi : L.lo)); let k = 0; while (k < on.length - 1 && lt >= on[k + 1]) k++;
  if (lt < on[0]) return { x: cx[L.lo], y: ky(L.lo), k: -1, down: 0 };
  if (k === on.length - 1) return { x: cx[ns[k]], y: ky(ns[k]), k, down: Math.exp(-(lt - on[k]) * 10) };
  const a = ns[k], b = ns[k + 1], d = on[k + 1] - on[k], p = clamp((lt - on[k]) / d), hold = 0.35, q = p < hold ? 0 : ease((p - hold) / (1 - hold));
  const x = cx[a] + (cx[b] - cx[a]) * q, h = Math.abs(cx[b] - cx[a]) * 0.35 + 40;
  return { x, y: ky(a) + (ky(b) - ky(a)) * q - Math.sin(q * Math.PI) * h, k, down: p < hold ? Math.exp(-(lt - on[k]) * 10) : 0, q, a, b };
}
window.render = (t) => {
  bg();
  const peek = t < T.peek - 1e-6, done = t >= T.end; let r = 0; while (r < N - 1 && t >= T.levels[r + 1].st - 1e-6) r++;
  if (peek) r = N - 1;
  const L = T.levels[r], lt = peek ? t : t - L.st, last = r === N - 1 && !peek, lvl = done ? 1 : peek ? 3 : [0, 1, 1, 2, 2, 3][r];
  const times = L.on.map((o) => (peek ? o : o + L.st)), downs = times.filter((_, k) => k % 4 === 0);
  fxBegin(t, lvl, times.filter((_, k) => k % 2), downs);
  snow(t, 0.12, 26);
  const rev = (last && lt > 0.6) || done;
  if (rev) { const p = back(clamp((t - (L.st + 0.6)) / 0.3)); ctx.save(); ctx.translate(W / 2, 270); ctx.scale(p, p);
    text("liszt's la campanella\njumps this far 💀", 0, 0, { size: 80, weight: 900, color: BLUE }); ctx.restore();
    text("up to 2 octaves inside one sixteenth note", W / 2, 410, { size: 36, weight: 800, color: GREY }); }
  else text("how far can your\nhand jump? 🖐️", W / 2, 265, { size: 96, weight: 900 });
  const cp = !peek && lt < 0.25 ? back(lt / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 520); ctx.scale(cp, cp);
  rrect(-360, -52, 720, 104, 52, r === N - 1 ? RED : BLUE);
  text(peek ? "level 6 👀 wait for it" : done ? "how far did you get? 👇" : `${r + 1}/6 · ${L.lab}`, 0, 2, { size: r === N - 1 && !peek ? 44 : 50, weight: 900, color: "#14110E" }); ctx.restore();
  // measuring line
  const xa = cx[L.lo], xb = cx[L.hi], yy = 760, col = r === N - 1 ? RED : BLUE, grow = peek ? 1 : ease(lt / 0.3);
  ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = 7; ctx.beginPath(); const xe = xa + (xb - xa) * grow;
  ctx.moveTo(xa, yy); ctx.lineTo(xe, yy); ctx.moveTo(xa, yy - 24); ctx.lineTo(xa, yy + 40); ctx.moveTo(xe, yy - 24); ctx.lineTo(xe, yy + 40); ctx.stroke(); ctx.restore();
  const cm = ((xb - xa) / KW) * 16.5 / 7; text(`${(cm * grow).toFixed(1)} cm`, Math.min(Math.max((xa + xe) / 2, 160), W - 160), yy - 52, { size: 60, weight: 900, color: col });
  // keys + fingertip
  const lit = {}; if (!done) L.on.forEach((o, k) => { const d = lt - o; if (d >= 0 && d < 0.3) { const m = k % 2 ? L.hi : L.lo; lit[m] = Math.max(lit[m] || 0, 1 - d / 0.3); } });
  else { [80, 83, 87, 99].forEach((m) => (lit[m] = 1)); }
  kb(lit, lvl);
  const p = done ? { x: cx[L.lo], y: ky(L.lo), down: 0 } : tip(L, lt);
  // trail
  if (!done && p.q !== undefined && p.q > 0 && p.q < 1) { ctx.save(); for (let j = 1; j <= 8; j++) { const pp = tip(L, lt - j * 0.012 * (L.u / 0.25)); ctx.globalAlpha = 0.28 * (1 - j / 9); ctx.fillStyle = BLUE; ctx.beginPath(); ctx.arc(pp.x, pp.y, 30 - j * 2, 0, 6.283); ctx.fill(); } ctx.restore(); }
  if (p.down > 0.1) { ctx.save(); ctx.globalAlpha = p.down; ctx.strokeStyle = BLUE; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(p.x, p.y, 36 + (1 - p.down) * 40, 0, 6.283); ctx.stroke(); ctx.restore(); }
  ctx.save(); ctx.beginPath(); ctx.arc(p.x, p.y, 32, 0, 6.283); ctx.fillStyle = "#f6dcc0"; ctx.fill(); ctx.lineWidth = 6; ctx.strokeStyle = "#7a4c30"; ctx.stroke(); ctx.restore();
  text("1", p.x, p.y + 2, { size: 34, weight: 900, color: "#3a2214" });
  sparks(t, lvl, times.filter((x, k) => k % 2 && x <= t).slice(-4).map((x) => [x, cx[L.hi], Y0 + 40]));
  // dots
  const pl = last ? clamp((lt - 0.7) / 0.35) : 0;
  if (!done && !pl) {
    for (let j = 0; j < N; j++) rrect(W / 2 + (j - (N - 1) / 2) * 90 - 36, 1330, 72, 16, 8, !peek && j <= r ? (j === N - 1 ? RED : BLUE) : "#3a3029");
    text("how far do you get? 1–6 👇", W / 2, 1450, { size: 58, weight: 900 });
    text("try it on a table: thumb down, jump, back", W / 2, 1535, { size: 36, weight: 800, color: GREY });
    text("one octave ≈ 16.5 cm, key centre to key centre", W / 2, 1590, { size: 30, weight: 700, color: GREY });
  }
  if (pl > 0 && !done) { const a = ease(pl), x = 90 + (1 - a) * 300, y = 1340; ctx.save(); ctx.globalAlpha = a; rrect(x, y, 900, 230, 30, CARD, a, "rgba(224,168,75,.5)");
    text("big jumps in your piece?", x + 36, y + 50, { size: 38, weight: 900, color: BLUE, align: "left", alpha: a }); text("your plan · example", x + 864, y + 50, { size: 26, weight: 800, color: GREY, align: "right", alpha: a });
    text("main work: right hand alone", x + 36, y + 115, { size: 40, weight: 900, align: "left", alpha: a }); rrect(x + 36, y + 165, 480, 28, 14, "#3a2f24", a); rrect(x + 36, y + 165, 192 * clamp((lt - 0.9) / 0.5, 0.15), 28, 14, BLUE, a);
    text("tempo 40%", x + 864, y + 180, { size: 38, weight: 900, align: "right", alpha: a }); ctx.restore(); }
  fxEnd(t, lvl, downs);
  endCTA(clamp((t - T.end) / 0.3), 1640);
  if (!done) brand();
};
window.__ready = true;
