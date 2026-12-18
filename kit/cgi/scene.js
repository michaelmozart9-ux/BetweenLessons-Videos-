import { setup, bg, text, glyph, rect, rrect, brand, planCard, ctx, G, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f", g = 44, YB = 1150, X0 = 70, X1 = 1010;
const yOf = (s) => YB - s * g / 2;
const NOTES = [4, 3, 4, 2], XS = [560, 700, 780, 900];
const Q = {
  piano:    { opts: ["piano", "guitar", "violin", "flute"], ok: 0, emo: "🎹", name: "piano" },
  musicbox: { opts: ["harp", "music box", "trumpet", "cello"], ok: 1, emo: "🎁", name: "music box" },
  organ:    { opts: ["accordion", "choir", "organ", "strings"], ok: 2, emo: "⛪", name: "church organ" },
  bell:     { opts: ["gong", "steel drum", "glockenspiel", "church bells"], ok: 3, emo: "🔔", name: "church bells" },
  saw:      { opts: ["violin", "synth", "trumpet", "organ"], ok: 1, emo: "🎛️", name: "synth" },
  chip:     { opts: ["recorder", "kazoo", "8-bit video game", "harmonica"], ok: 2, emo: "👾", name: "8-bit video game" },
};
function cta(p, y) {
  if (p <= 0) return; const a = ease(p), yy = y + (1 - a) * 60; ctx.save(); ctx.globalAlpha = a;
  rrect(90, yy - 110, W - 180, 220, 36, BLUE);
  text("how many did you get? /6 👇", W / 2, yy - 42, { size: 50, weight: 900, color: "#14110E" });
  text("tap @betweenlessons1 👇 free Day 1 plan", W / 2, yy + 42, { size: 38, weight: 800, color: "#14110E" });
  ctx.restore();
}
window.render = (t) => {
  bg();
  const R = T.rounds, N = R.length, peek = t < T.peek + 0.15, done = t >= T.end;
  let i = 0; while (i < N - 1 && t >= R[i + 1].st) i++;
  const r = peek ? R[N - 1] : R[i], q = Q[r.inst], lt = peek ? t : t - r.st;
  const revealed = !peek && (t >= r.rev), ra = ease((t - r.rev) / 0.2);
  text("guess the instrument 🔔\ncarol of the bells", W / 2, 260, { size: 72, weight: 900 });
  // round chip
  const cp = lt < 0.3 && t > 0.2 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 470); ctx.scale(cp, cp);
  const chip = peek ? "round 6 👀 the hardest" : `round ${i + 1}/6`;
  rrect(-260, -44, 520, 88, 44, peek || i === N - 1 ? RED : BLUE); text(chip, 0, 2, { size: 42, weight: 900, color: "#14110E" }); ctx.restore();
  // big ? or reveal
  const pc = !peek && i === N - 1 ? clamp((t - R[N - 1].st) / 0.4) : 0, cx = W / 2 - 210 * ease(pc);
  if (!revealed) { const p = 0.5 + 0.5 * Math.cos(lt * 6); text("?", cx, 720, { size: 190 + 20 * p, weight: 900, color: BLUE }); }
  else { ctx.save(); ctx.translate(cx, 700); const s = 0.6 + 0.4 * back((t - r.rev) / 0.3); ctx.scale(s, s); text(q.emo, 0, 0, { size: 170 }); ctx.restore();
    text(q.name, cx, 860, { size: 60, weight: 900, color: BLUE, alpha: ra }); }
  // staff + motif
  ctx.save(); ctx.strokeStyle = INK; ctx.lineWidth = 3;
  for (let k = 0; k < 5; k++) { ctx.beginPath(); ctx.moveTo(X0, YB - k * g); ctx.lineTo(X1, YB - k * g); ctx.stroke(); } ctx.restore();
  glyph(G.gClef, X0 + 15, yOf(2), 4 * g);
  glyph(G.flat, X0 + 165, yOf(4), 4 * g); glyph(G.flat, X0 + 215, yOf(7), 4 * g);
  let cur = -1; if (!done) r.on.forEach((o) => {}); const ons = peek ? r.on.slice(0, 4) : r.on;
  if (!done) ons.forEach((o, j) => { if (lt >= o) cur = j % 4; });
  const top = yOf(11);
  NOTES.forEach((s, j) => { const x = XS[j], y = yOf(s), col = done || j === cur ? BLUE : INK;
    glyph(G.black, x - 0.59 * g, y, 4 * g, { color: col }); rect(x + 0.59 * g - 5, top, 5, y - top - 7, col); });
  rect(XS[1] + 0.59 * g - 5, top, XS[2] - XS[1] + 5, 22, INK);
  // options 2x2
  q.opts.forEach((o, j) => {
    const x = W / 2 + (j % 2 ? 1 : -1) * 240, y = 1300 + Math.floor(j / 2) * 150, ok = revealed && j === q.ok;
    rrect(x - 220, y - 60, 440, 120, 30, ok ? BLUE : "#2a2119", revealed && !ok ? 0.35 : 1, ok ? BLUE : "#6b5738");
    text(`${"ABCD"[j]}  ${o}`, x, y + 2, { size: o.length > 12 ? 36 : 44, weight: 900, color: ok ? "#14110E" : INK, alpha: revealed && !ok ? 0.4 : 1 });
  });
  if (peek) text("wait for this one…", W / 2, 1570, { size: 46, weight: 800, color: GREY });
  // dots for progress
  if (!peek) R.forEach((_, j) => rrect(W / 2 - 150 + j * 60 - 14, 1560, 28, 28, 14, j < i || (j === i && revealed) ? BLUE : "#3a3029"));
  planCard(pc, 560, false);
  cta(clamp((t - T.end) / 0.3), 1700);
  if (!done && !(i === N - 1 && !peek)) brand();
};
window.__ready = true;
