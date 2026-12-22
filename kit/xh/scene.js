import { fxBegin, fxEnd, sparks, snow } from "../bl/fx.js";
import { setup, bg, text, rect, rrect, brand, endCTA, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const TAN = "#7fb3e6", RED = "#d9573f", PADX = [230, 540, 850], PADY = 1300, TOP = 600, FALL = 1.1;
const HOME = { normal: { L: 0, R: 2 }, crossed: { L: 2, R: 0 }, swap: { L: 0, R: 2 }, jump: { L: 1, R: 2 } };
function handX(ev, h, home, lt) {
  const mine = ev.filter((e) => e.h === h); let prev = { t: -9, pad: home }, next = null;
  for (const e of mine) { if (e.t <= lt + 1e-4) prev = e; else { next = e; break; } }
  if (!next || next.pad === prev.pad) return [PADX[prev.pad], 0, 0];
  const gap = next.t - Math.max(prev.t, -0.3), s = next.t - gap * 0.75, p = clamp((lt - s) / (next.t - s));
  const e2 = p < 0.5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2;
  return [PADX[prev.pad] + (PADX[next.pad] - PADX[prev.pad]) * e2, Math.sin(Math.PI * p) * 170, p];
}
function hand(h, x, lift, hitP) {
  const y = PADY - 150 - lift, s = 1 + 0.12 * hitP; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ctx.shadowColor = "rgba(0,0,0,.6)"; ctx.shadowBlur = lift > 5 ? 30 : 10;
  rrect(-62, -62, 124, 124, 62, h === "R" ? BLUE : TAN, 1, "#14110E"); ctx.shadowBlur = 0;
  text(h, 0, 4, { size: 62, weight: 900, color: "#14110E" }); ctx.restore();
}
window.render = (t) => {
  bg(); snow(t, 0.12, 26);
  const N = T.levels.length, peek = t < T.peek - 1e-6; let r = 0; while (r < N - 1 && t >= T.levels[r + 1].st - 1e-6) r++;
  if (peek) r = 3;
  const S = T.levels[r], ev = peek ? T.peekEv : S.ev, t0 = peek ? 0 : S.t0, lt = t - t0, done = t >= T.end;
  const lv = peek ? 3 : done ? 3 : r;
  const evs = ev.map((e) => e.t + t0), downs = ev.filter((e, i) => i === 0 || Math.abs((e.t / S.beat / 3) - Math.round(e.t / S.beat / 3)) < 0.01).map((e) => e.t + t0);
  fxBegin(t, lv, evs, downs);
  // title / payoff
  if (done) text("scarlatti wrote whole sonatas\nlike level 4 🤯", W / 2, 250, { size: 58, weight: 900, color: BLUE });
  else text("carol of the bells 🔔\ncan your hands do this?", W / 2, 250, { size: 64, weight: 900 });
  const cp = !peek && t - S.st < 0.25 ? back((t - S.st) / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 470); ctx.scale(cp, cp);
  rrect(-330, -52, 660, 104, 52, r === 3 ? RED : BLUE); text(peek ? "level 4 👀 wait for it" : S.lab, 0, 2, { size: 48, weight: 900, color: "#14110E" }); ctx.restore();
  // falling lane area
  rrect(70, TOP - 20, 940, PADY - TOP - 60, 30, "#1d1712", 1, "#4a3c2a");
  const usePads = S.mode === "jump" ? [0, 1, 2] : [0, 2];
  ctx.save(); ctx.beginPath(); ctx.rect(72, TOP - 18, 936, PADY - TOP - 64); ctx.clip();
  usePads.forEach((p) => rect(PADX[p] - 1, TOP - 18, 2, PADY - TOP, INK, 0.08));
  if (!done) ev.forEach((e) => {
    const d = e.t - lt; if (d < -0.12 || d > FALL) return; const y = PADY - 120 - (d / FALL) * (PADY - 120 - TOP + 40);
    const c = e.h === "R" ? BLUE : TAN; ctx.save(); ctx.globalAlpha = d < 0 ? 1 + d / 0.12 : 1;
    rrect(PADX[e.pad] - 46, y - 46, 92, 92, 46, c); text(e.h, PADX[e.pad], y + 3, { size: 46, weight: 900, color: "#14110E" }); ctx.restore();
  });
  ctx.restore();
  // pads
  usePads.forEach((p) => {
    let hp = 0; ev.forEach((e) => { if (e.pad === p) { const d = lt - e.t; if (d >= 0 && d < 0.25) hp = Math.max(hp, 1 - d / 0.25); } });
    rrect(PADX[p] - 135, PADY - 60, 270, 120, 36, hp > 0.2 ? "#fff3d6" : CARD, 1, "#6b5738");
    text(["left pad", "middle", "right pad"][p], PADX[p], PADY + 2, { size: 34, weight: 900, color: hp > 0.2 ? "#14110E" : GREY });
  });
  // hands (moving one drawn on top)
  const home = HOME[S.mode];
  const hs = ["L", "R"].map((h) => { const [x, lift, p] = done ? [PADX[home[h]], 0, 0] : handX(ev, h, home[h], lt);
    let hit = 0; ev.forEach((e) => { if (e.h === h) { const d = lt - e.t; if (d >= 0 && d < 0.2) hit = Math.max(hit, 1 - d / 0.2); } }); return { h, x, lift, hit }; });
  hs.sort((a, b) => a.lift - b.lift).forEach((o) => hand(o.h, o.x, o.lift, o.hit));
  const L = hs.find((o) => o.h === "L"), R = hs.find((o) => o.h === "R");
  if (R.x < L.x - 20 && !done) text("❌ crossed", W / 2, PADY + 110, { size: 40, weight: 900, color: RED });
  text("gold = right hand · blue = left hand", W / 2, PADY + 170, { size: 30, weight: 800, color: GREY });
  if (!done) text("which level broke you? 1–4 👇", W / 2, 1560, { size: 52, weight: 900 });
  // plan card (level 4)
  if (r === 3 && !peek && !done) {
    const a = ease((t - S.st - 0.6) / 0.4); if (a > 0) { const x = 320 + (1 - a) * 700, y = 1790; ctx.save(); ctx.globalAlpha = a;
      rrect(x, y - 150, 440, 130, 24, CARD, a, "rgba(224,168,75,.5)");
      text("your plan · example", x + 24, y - 120, { size: 26, weight: 900, color: BLUE, align: "left", alpha: a });
      text("main work: hands separate", x + 24, y - 80, { size: 27, weight: 700, align: "left", alpha: a });
      text("tempo 40% → 100%", x + 24, y - 44, { size: 27, weight: 700, color: GREY, align: "left", alpha: a }); ctx.restore(); }
  }
  if (!peek && !done) sparks(t, lv, ev.filter((e) => e.t <= lt).slice(-4).map((e) => [e.t + t0, PADX[e.pad], PADY - 60]));
  fxEnd(t, lv, downs);
  endCTA(clamp((t - T.end) / 0.3), 1705);
  if (!done && r !== 3) brand();
};
window.__ready = true;
