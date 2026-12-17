import { setup, bg, text, rrect, brand, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", KW = 80, X0 = 60, Y0 = 800, KH = 330, LO = 48, isB = (m) => [1, 3, 6, 8, 10].includes(m % 12);
const cx = {}; { let w = 0; for (let m = LO; m <= 67; m++) { if (isB(m)) cx[m] = X0 + w * KW; else { cx[m] = X0 + (w + 0.5) * KW; w++; } } }
const pressed = (L, lt) => (m) => L.n.includes(m) && lt >= 0;
function kb(lit) {
  rrect(X0 - 16, Y0 - 22, 992, KH + 40, 20, "#3a2c1d");
  for (let m = LO; m <= 67; m++) if (!isB(m)) rrect(cx[m] - KW / 2 + 2, Y0, KW - 4, KH, 8, lit(m) ? "#FFB84A" : "#EFE6D4");
  for (let m = LO; m <= 67; m++) if (isB(m)) rrect(cx[m] - 24, Y0, 48, KH * 0.6, 6, lit(m) ? "#E5892B" : "#1b1510");
}
// stylised left hand: thick fingers from a palm below the keys; fingers: [{f, x, y, on}]
function hand(tips, shake, hot) {
  const a = tips[0], z = tips[tips.length - 1], mid = (a.x + z.x) / 2 + shake, span = z.x - a.x, PY = 1345, pw = 200 + span * 0.16;
  const skin = hot ? "#e08a6a" : "#e9bd92", edge = "#7a4c30";
  ctx.save(); ctx.lineCap = "round"; ctx.lineJoin = "round";
  for (const [c, dw] of [[edge, 10], [skin, 0]]) {
    ctx.strokeStyle = c; ctx.fillStyle = c;
    tips.forEach((p) => { const bx = mid + (3 - p.f) * (pw / 5.2), by = PY - 60 + (p.f === 1 ? 80 : 0) + (p.f === 5 ? 25 : 0), tx = p.on ? p.x : bx + (p.x - bx) * 0.4, ty = p.on ? p.y : 1185, kx = (bx + tx) / 2 + (tx - bx) * 0.12, ky = (by + ty) / 2 + (p.f === 1 ? 30 : -14);
      ctx.lineWidth = (p.f === 1 ? 66 : p.f === 5 ? 50 : 58) + dw; ctx.beginPath(); ctx.moveTo(bx, by); ctx.quadraticCurveTo(kx, ky, tx + shake, ty); ctx.stroke(); });
    ctx.beginPath(); ctx.roundRect(mid - pw / 2 - dw / 2, PY - 90 - dw / 2, pw + dw, 200 + dw, 80); ctx.fill();
  }
  ctx.restore();
  tips.forEach((p) => { if (p.on) text(`${p.f}`, p.x + shake, p.y + 2, { size: 34, weight: 900, color: "#5b3520" }); });
}
const tipsOf = (L) => { const r = []; for (let f = 5; f >= 1; f--) { const j = L.f.indexOf(f); if (j >= 0) r.push({ f, x: cx[L.n[j]], y: isB(L.n[j]) ? 960 : 1075, on: true }); else r.push({ f, x: null, y: 1165, on: false }); }
  r.forEach((p, i) => { if (p.x == null) { let a = i - 1, b = i + 1; while (r[a].x == null) a--; while (r[b].x == null || !r[b].on) b++; p.x = r[a].x + (r[b].x - r[a].x) * (i - a) / (b - a); } }); return r; };
const TIPS = T.levels.map(tipsOf);
window.render = (t) => {
  bg();
  const N = T.levels.length, peek = t < T.peek - 1e-6; let r = 0; while (r < N - 1 && t >= T.levels[r + 1].st - 1e-6) r++;
  if (peek) r = N - 1;
  const L = T.levels[r], lt = peek ? 9 : t - L.st, last = r === N - 1 && !peek, rev = last && t >= T.rev - 1e-6;
  if (rev) { text("rachmaninoff's\nleft hand could 💀", W / 2, 270, { size: 92, weight: 900, color: BLUE }); text("C–E♭–G–C–G, says pianist Cyril Smith".replace("♭", "b"), W / 2, 405, { size: 34, weight: 700, color: GREY }); }
  else text("can your hand\nreach this? 🖐️", W / 2, 285, { size: 96, weight: 900 });
  const cp = !peek && lt < 0.3 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 505); ctx.scale(cp, cp);
  rrect(-300, -50, 600, 100, 50, r === N - 1 ? RED : BLUE); text(peek ? "level 6 👀" : `${r + 1}/6 · ${L.lab}`, 0, 2, { size: 52, weight: 900, color: "#14110E" }); ctx.restore();
  // fingers glide from the previous shape
  const pv = peek ? TIPS[r] : TIPS[(r + N - 1) % N], g = peek ? 1 : ease(lt / 0.38), cur = TIPS[r].map((p, i) => ({ ...p, x: pv[i].x + (p.x - pv[i].x) * g, y: pv[i].y + (p.y - pv[i].y) * g }));
  // measuring line
  const xa = cur[0].x, xb = cur[4].x, yy = 700; ctx.save(); ctx.strokeStyle = r === N - 1 ? RED : BLUE; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(xa, yy); ctx.lineTo(xb, yy); ctx.moveTo(xa, yy - 26); ctx.lineTo(xa, yy + 50); ctx.moveTo(xb, yy - 26); ctx.lineTo(xb, yy + 50); ctx.stroke(); ctx.restore();
  text(`${(((xb - xa) / KW) * 16.5 / 7).toFixed(1)} cm`, (xa + xb) / 2, yy - 52, { size: 62, weight: 900, color: r === N - 1 ? RED : BLUE });
  const n = L.n.length, seq = last ? 0.25 : 0.25, hitOn = peek || lt >= L.hit;
  kb((m) => { const j = L.n.indexOf(m); return j >= 0 && (hitOn || lt >= j * seq); });
  hand(cur, r >= 4 ? Math.sin(t * 70) * (r === 5 ? 5 : 2.5) * (t < T.end ? 1 : 0) : 0, r === N - 1);
  const ps = last ? clamp((lt - 0.5) / 0.35) : 0;
  if (!ps) for (let j = 0; j < N; j++) rrect(W / 2 + (j - (N - 1) / 2) * 90 - 36, 1500, 72, 16, 8, !peek && (j < r || (j === r && hitOn)) ? BLUE : j === r && !peek ? "#8a6a38" : "#3a3029");
  if (t < T.end && !ps) text("how far do you get? 1–6 👇", W / 2, 1580, { size: 56, weight: 900 });
  if (t < T.end && !ps) text("don't force it · cm = key centre to key centre", W / 2, 1660, { size: 30, weight: 700, color: GREY });
  if (ps && t < T.end) { const a = ease(ps), x = 90 + (1 - a) * 300, y = 1480; ctx.save(); ctx.globalAlpha = a; rrect(x, y, 900, 210, 30, CARD, a, "rgba(224,168,75,.5)");
    text("big chord in your piece?", x + 36, y + 48, { size: 36, weight: 900, color: BLUE, align: "left", alpha: a }); text("your plan · example", x + 864, y + 48, { size: 26, weight: 800, color: GREY, align: "right", alpha: a });
    text("main work: left hand only", x + 36, y + 106, { size: 38, weight: 900, align: "left", alpha: a }); rrect(x + 36, y + 150, 480, 28, 14, "#3a2f24", a); rrect(x + 36, y + 150, 192 * clamp((lt - 0.7) / 0.5, 0.15), 28, 14, BLUE, a);
    text("tempo 40%", x + 864, y + 164, { size: 36, weight: 900, align: "right", alpha: a }); ctx.restore(); }
  endCTA(clamp((t - T.end) / 0.3), 1640);
  if (t < T.end) brand();
};
window.__ready = true;
