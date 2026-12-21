import { setup, bg, text, rrect, brand, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
import { fxBegin, fxEnd, sparks } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const MIDI = (n) => { const m = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 }[n[0]]; const sh = n[1] === "#" ? 1 : 0; return 12 * (+n.slice(1 + sh) + 1) + m + sh; };
const isB = (m) => [1, 3, 6, 8, 10].includes(m % 12), KW = 110, Y0 = 1000, KH = 280, LO = 57, HI = 71;
const cx = {}; { let w = 0; for (let m = LO; m <= HI; m++) { if (isB(m)) cx[m] = 45 + w * KW; else { cx[m] = 45 + (w + 0.5) * KW; w++; } } }
const TX = [270, 400, 530, 660, 790]; // finger tips on the table
const N = T.rounds.length;
function tapState(taps, t, f) {
  let last = -9, next = 9; for (const [tt, ff] of taps) { if (ff !== f) continue; if (tt <= t) last = Math.max(last, tt); else next = Math.min(next, tt); }
  const gap = next - t, up = gap < 0.12 ? Math.sin(clamp(gap / 0.12) * Math.PI) : 0;
  return { hit: t - last < 0.4 ? Math.exp(-(t - last) * 9) : 0, lift: up };
}
function surface(piano, lit, lvl) {
  if (!piano) { rrect(60, Y0, 960, KH, 26, "#3a2c1d", 1, "#6b5738"); for (let i = 0; i < 4; i++) rrect(100, Y0 + 40 + i * 62, 880, 3, 2, "#4d3b27"); return; }
  ctx.save(); ctx.beginPath(); ctx.roundRect(30, Y0 - 18, 1020, KH + 34, 20); ctx.fillStyle = "#3a2c1d"; ctx.fill(); ctx.clip();
  for (const pass of [0, 1]) for (let m = LO; m <= HI; m++) if (isB(m) === !!pass) {
    const h = lit[m] || 0; if (h > 0.05 && lvl) { ctx.save(); ctx.shadowColor = BLUE; ctx.shadowBlur = 20 + 20 * lvl * h; }
    if (pass) rrect(cx[m] - 32, Y0, 64, KH * 0.6, 8, h > 0.05 ? "#FFB84A" : "#1b1510"); else rrect(cx[m] - KW / 2 + 2, Y0, KW - 4, KH, 8, h > 0.05 ? "#FFB84A" : "#EFE6D4");
    if (h > 0.05 && lvl) ctx.restore(); }
  ctx.restore();
}
function hand(tips) {
  const mid = (tips[0].x + tips[4].x) / 2, PY = 1470, pw = 270, skin = "#e9bd92", edge = "#7a4c30";
  ctx.save(); ctx.lineCap = "round"; ctx.lineJoin = "round";
  for (const [c, dw] of [[edge, 10], [skin, 0]]) { ctx.strokeStyle = c; ctx.fillStyle = c;
    tips.forEach((p) => { const bx = mid + (p.f - 3) * (pw / 5.2), by = PY - 60 + (p.f === 1 ? 70 : 0) + (p.f === 5 ? 25 : 0), ty = p.y - p.lift * 45;
      const kx = (bx + p.x) / 2 + (p.x - bx) * 0.12, ky = (by + ty) / 2 + (p.f === 1 ? 30 : -14) - p.lift * 20;
      ctx.lineWidth = (p.f === 1 ? 70 : p.f === 5 ? 56 : 64) + dw; ctx.beginPath(); ctx.moveTo(bx, by); ctx.quadraticCurveTo(kx, ky, p.x, ty); ctx.stroke(); });
    ctx.beginPath(); ctx.roundRect(mid - pw / 2 - dw / 2, PY - 90 - dw / 2, pw + dw, 170 + dw, 80); ctx.fill(); }
  ctx.restore();
  tips.forEach((p) => { const y = p.y - p.lift * 45; if (p.hit > 0.15) { ctx.save(); ctx.globalAlpha = p.hit; ctx.strokeStyle = BLUE; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(p.x, y, 38 + (1 - p.hit) * 40, 0, 6.283); ctx.stroke(); ctx.restore(); }
    ctx.save(); ctx.beginPath(); ctx.arc(p.x, y, 27, 0, 6.283); ctx.fillStyle = p.hit > 0.3 ? BLUE : "#f6dcc0"; ctx.fill(); ctx.restore(); text(`${p.f}`, p.x, y + 2, { size: 38, weight: 900, color: "#3a2214" }); });
}
function numbers(R, taps, t, showAll) {
  const long = Math.max(...R.rows.map((r) => r.length)), sz = long > 6 ? 118 : 132, gap = 14; let cur = -1; taps.forEach((x, j) => { if (t >= x[0] - 1e-4) cur = j; });
  R.rows.forEach((row, ri) => { const w = row.length * (sz + gap) - gap, y = 640 + ri * (sz + 22);
    row.forEach((k, j) => { const x = W / 2 - w / 2 + j * (sz + gap) + sz / 2, on = k === cur, past = k < cur, p = on ? Math.exp(-(t - taps[k][0]) * 8) : 0;
      ctx.save(); ctx.translate(x, y); ctx.scale(1 + 0.14 * p, 1 + 0.14 * p); rrect(-sz / 2, -sz / 2, sz, sz, 26, on ? BLUE : past ? "#5a4524" : CARD, 1, on ? "#fff3d6" : "#6b5738");
      text(`${R.fs[k]}`, 0, 4, { size: sz * 0.62, weight: 900, color: on ? "#14110E" : past ? "#E9C98A" : INK }); ctx.restore(); }); });
}
window.render = (t) => {
  bg();
  const peek = t < T.peek - 1e-6, done = t >= T.end; let r = 0; while (r < N - 1 && t >= T.rounds[r + 1].st - 1e-6) r++;
  if (peek) r = N - 1;
  const R = T.rounds[r], rev = !peek && t >= R.rv - 1e-6, lt = t - R.st, taps = peek ? T.peekTaps : rev ? R.rev : R.taps;
  const lvl = done ? 0 : peek ? 1 : r === 2 ? (rev ? 3 : 2) : r, times = taps.map((x) => x[0]), downs = times.filter((_, k) => k % 4 === 0);
  fxBegin(t, lvl, times, downs);
  text("tap these with your fingers", W / 2, 215, { size: 66, weight: 900 });
  text("which song is it? 🖐️", W / 2, 300, { size: 66, weight: 900, color: BLUE });
  if (!rev) {
    const cp = !peek && lt < 0.25 ? back(lt / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 440); ctx.scale(cp, cp);
    rrect(-330, -52, 660, 104, 52, r === 2 ? "#d9573f" : BLUE); text(peek ? "song 3 👀 wait for it" : `song ${r + 1}/3 · ${["easy", "medium", "fast!"][r]}`, 0, 2, { size: 50, weight: 900, color: "#14110E" }); ctx.restore();
  } else {
    const p = back((t - R.rv) / 0.25), two = R.name.includes("\n"); ctx.save(); ctx.translate(W / 2, 440); ctx.scale(p, p);
    text(R.name, 0, 0, { size: two ? 70 : 92, weight: 900, color: "#ffd98a" }); ctx.restore();
  }
  numbers(R, taps, t);
  const st = [1, 2, 3, 4, 5].map((f) => (done ? { hit: 0, lift: 0 } : tapState(taps, t, f)));
  const lit = {}; if (rev) { R.rev.forEach(([tt, f, n]) => { if (tt <= t && t - tt < 0.4) lit[MIDI(n)] = Math.max(lit[MIDI(n)] || 0, Math.exp(-(t - tt) * 7)); });
    if (done) [59, 62, 66, 71].forEach((m) => (lit[m] = 1)); }
  surface(rev, lit, lvl);
  // current pitch per finger during the reveal (Mountain King: finger 4 = E# then E, finger 2 = C# then C)
  const pos = R.pos.map(MIDI); if (rev) R.rev.forEach(([tt, f, n]) => { if (tt <= t + 0.06) pos[f - 1] = MIDI(n); });
  const tips = [1, 2, 3, 4, 5].map((f, i) => ({ f, x: rev ? cx[pos[i]] : TX[i], y: rev ? (isB(pos[i]) ? Y0 + 125 : Y0 + 225) : Y0 + (f === 1 ? 190 : f === 5 ? 130 : 90), ...st[i] }));
  hand(tips);
  sparks(t, lvl, taps.filter((x) => x[0] <= t).slice(-6).map(([tt, f]) => [tt, tips[f - 1].x, Y0 + 60]));
  if (!done) {
    const pl = r === 2 && rev ? clamp((t - R.rv - 0.25) / 0.3) : 0;
    if (pl > 0) { const a = ease(pl), y = 1590 + (1 - a) * 60; ctx.save(); ctx.globalAlpha = a; rrect(110, y, 860, 150, 28, CARD, a, "rgba(224,168,75,.5)");
      text("want to play it for real? your plan (example)", 150, y + 40, { size: 32, weight: 900, color: BLUE, align: "left", alpha: a });
      text("warm-up → main work, tempo 40% → run-through", 150, y + 100, { size: 30, weight: 800, align: "left", alpha: a }); ctx.restore(); }
    else { text("how many did you get? /3 👇", W / 2, 1630, { size: 58, weight: 900 }); text("right hand · thumb = 1 · pinky = 5 · any table", W / 2, 1710, { size: 38, weight: 800, color: GREY }); }
  }
  fxEnd(t, lvl, downs);
  endCTA(clamp((t - T.end) / 0.3), 1670);
  if (!done) brand();
};
window.__ready = true;
