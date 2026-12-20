import { setup, bg, text, rrect, brand, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
import { fxBegin, fxEnd, sparks } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", KW = 80, X0 = 60, Y0 = 820, KH = 330, LO = 55, HI = 74, isB = (m) => [1, 3, 6, 8, 10].includes(m % 12);
const cx = {}; { let w = 0; for (let m = LO; m <= HI; m++) { if (isB(m)) cx[m] = X0 + w * KW; else { cx[m] = X0 + (w + 0.5) * KW; w++; } } }
const POS = [60, 62, 64, 65, 67]; // finger 1..5 on C D E F G
const N = T.levels.length;
// strength of the most recent tap of finger f (1 at the tap, decays), and lift height between taps
function tapState(taps, t, f) {
  let last = -9, next = 9;
  for (const [tt, ff] of taps) { if (ff !== f) continue; if (tt <= t) last = Math.max(last, tt); else next = Math.min(next, tt); }
  const hit = Math.exp(-(t - last) * 9) * (t - last < 0.5 ? 1 : 0);
  const gap = next - last, ph = gap < 2 ? clamp((t - last) / gap) : 0, lift = gap < 2 ? Math.sin(ph * Math.PI) : 0;
  return { hit, lift };
}
function kb(level, held, hits) {
  rrect(X0 - 16, Y0 - 22, 992, KH + 40, 20, "#3a2c1d");
  for (let m = LO; m <= HI; m++) if (!isB(m)) {
    const j = POS.indexOf(m), h = j >= 0 ? hits[j] : 0;
    if (h > 0.05 && level >= 1) { ctx.save(); ctx.shadowColor = BLUE; ctx.shadowBlur = 20 + 30 * level * h; }
    rrect(cx[m] - KW / 2 + 2, Y0, KW - 4, KH, 8, h > 0.05 ? "#FFB84A" : j >= 0 && held[j] ? "#d8c49a" : "#EFE6D4");
    if (h > 0.05 && level >= 1) ctx.restore();
  }
  for (let m = LO; m <= HI; m++) if (isB(m)) rrect(cx[m] - 24, Y0, 48, KH * 0.6, 6, "#1b1510");
}
// stylised RIGHT hand, thumb left. tips: [{f, x, y, lift}]
function hand(tips, wob) {
  const mid = (tips[0].x + tips[4].x) / 2, PY = 1370, pw = 260, skin = "#e9bd92", edge = "#7a4c30";
  ctx.save(); ctx.lineCap = "round"; ctx.lineJoin = "round";
  for (const [c, dw] of [[edge, 10], [skin, 0]]) {
    ctx.strokeStyle = c; ctx.fillStyle = c;
    tips.forEach((p) => { const bx = mid + (p.f - 3) * (pw / 5.2), by = PY - 60 + (p.f === 1 ? 80 : 0) + (p.f === 5 ? 25 : 0);
      const tx = p.x + (wob[p.f] || 0), ty = p.y - p.lift * 120, kx = (bx + tx) / 2 + (tx - bx) * 0.12, ky = (by + ty) / 2 + (p.f === 1 ? 30 : -14) - p.lift * 40;
      ctx.lineWidth = (p.f === 1 ? 66 : p.f === 5 ? 50 : 58) + dw; ctx.beginPath(); ctx.moveTo(bx, by); ctx.quadraticCurveTo(kx, ky, tx, ty); ctx.stroke(); });
    ctx.beginPath(); ctx.roundRect(mid - pw / 2 - dw / 2, PY - 90 - dw / 2, pw + dw, 200 + dw, 80); ctx.fill();
  }
  ctx.restore();
  tips.forEach((p) => text(`${p.f}`, p.x + (wob[p.f] || 0), p.y - p.lift * 120 + 2, { size: 34, weight: 900, color: "#5b3520" }));
}
const FXL = [0, 0, 1, 2, 2, 3];
window.render = (t) => {
  bg();
  const peek = t < T.peek - 1e-6; let r = 0; while (r < N - 1 && t >= T.levels[r + 1].st - 1e-6) r++;
  if (peek) r = N - 1;
  const L = T.levels[r], lt = peek ? 9 : t - L.st, last = r === N - 1 && !peek, taps = peek ? T.peekTaps : L.taps;
  const lvl = peek ? 2 : FXL[r], downs = taps.filter((_, k) => k % 4 === 0).map((x) => x[0]), accents = taps.map((x) => x[0]);
  fxBegin(t, t < T.end ? lvl : 0, accents, downs);
  text("can your fingers\ndo this? 🖐️", W / 2, 255, { size: 96, weight: 900 });
  text("hold all 5 down · move ONLY one", W / 2, 400, { size: 40, weight: 800, color: GREY });
  const cp = !peek && lt < 0.3 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 520); ctx.scale(cp, cp);
  rrect(-330, -50, 660, 100, 50, r >= 4 ? RED : BLUE); text(peek ? "level 6 👀" : `${r + 1}/6 · ${L.lab}`, 0, 2, { size: 50, weight: 900, color: "#14110E" }); ctx.restore();
  const st = [1, 2, 3, 4, 5].map((f) => (L.fs.includes(f) ? tapState(taps, t, f) : { hit: 0, lift: 0 }));
  const held = [1, 2, 3, 4, 5].map((f) => !L.fs.includes(f));
  kb(t < T.end ? lvl : 0, held, st.map((s) => s.hit));
  // ring-finger levels: the neighbours twitch (the tendons are linked)
  const tw = r >= 4 && t < T.end ? 1 : 0, wob = { 3: Math.sin(t * 53) * 6 * tw, 5: Math.sin(t * 47 + 1) * 7 * tw };
  const tips = [1, 2, 3, 4, 5].map((f, i) => ({ f, x: cx[POS[i]], y: 1085, lift: st[i].lift * (t < T.end ? 1 : 0) }));
  hand(tips, wob);
  sparks(t, t < T.end ? lvl : 0, taps.filter((x) => x[0] <= t).slice(-6).map(([tt, f]) => [tt, cx[POS[f - 1]], 1000]));
  // progress dots
  const pl = last ? clamp((lt - 0.45) / 0.35) : 0;
  if (!pl) for (let j = 0; j < N; j++) rrect(W / 2 + (j - (N - 1) / 2) * 90 - 36, 640, 72, 16, 8, !peek && j <= r ? (j >= 4 ? RED : BLUE) : "#3a3029");
  if (t < T.end) text("which level breaks you? 1–6 👇", W / 2, 1560, { size: 54, weight: 900 });
  // fact on the ring-finger levels
  if (!peek && r >= 4 && t < T.end) { const a = ease((lt - 0.4) / 0.3); text("your ring finger is tied to its\nneighbours by tendon bands 🤯", W / 2, 1680, { size: 40, weight: 800, color: BLUE, alpha: a }); }
  else if (t < T.end) text("no piano? do it on a table", W / 2, 1660, { size: 36, weight: 700, color: GREY });
  fxEnd(t, t < T.end ? lvl : 0, downs);
  // small plan card during level 6 (top-right, under the title)
  if (pl > 0 && t < T.end) { const a = ease(pl), x = W - 40 - 430 + (1 - a) * 480, y = 600; ctx.save(); ctx.globalAlpha = a;
    rrect(x, y, 430, 196, 26, CARD, 1, "rgba(224,168,75,.5)");
    text("your plan · example", x + 28, y + 40, { size: 26, weight: 800, color: BLUE, align: "left" });
    text("1 · warm-up", x + 28, y + 88, { size: 32, weight: 900, align: "left" });
    text("2 · main work  3 · run-through", x + 28, y + 132, { size: 26, weight: 700, color: GREY, align: "left" });
    text("every session · tempo 40% first", x + 28, y + 172, { size: 24, weight: 700, color: GREY, align: "left" }); ctx.restore(); }
  endCTA(clamp((t - T.end) / 0.3), 1640);
  if (t < T.end) brand();
};
window.__ready = true;
