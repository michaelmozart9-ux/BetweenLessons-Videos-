import { setup, bg, text, rrect, rect, brand, endCTA, planCard, ctx, W, BLUE, INK, GREY, CARD, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const RED = "#d9573f";
function metro(cx, cy, bpm, ph, hot) {
  // wooden metronome: trapezoid body + swinging rod; ph = beats elapsed
  ctx.save(); ctx.fillStyle = "#3a2c1d"; ctx.strokeStyle = "#6b5738"; ctx.lineWidth = 4;
  ctx.beginPath(); ctx.moveTo(cx - 70, cy - 300); ctx.lineTo(cx + 70, cy - 300); ctx.lineTo(cx + 170, cy + 60); ctx.lineTo(cx - 170, cy + 60); ctx.closePath(); ctx.fill(); ctx.stroke();
  const ang = Math.sin(Math.PI * ph) * 0.42; ctx.translate(cx, cy + 10); ctx.rotate(ang);
  ctx.strokeStyle = INK; ctx.lineWidth = 10; ctx.lineCap = "round"; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -330); ctx.stroke();
  ctx.fillStyle = hot ? BLUE : GREY; ctx.fillRect(-26, -250, 52, 44); ctx.restore();
  const tick = Math.exp(-((ph % 1) * 60 / bpm) * 10); ctx.save(); ctx.globalAlpha = tick; ctx.fillStyle = BLUE; ctx.beginPath(); ctx.arc(cx, cy + 110, 22, 0, 7); ctx.fill(); ctx.restore();
}
window.render = (t) => {
  bg();
  const N = T.levels.length, peek = t < T.peek - 1e-6; let r = 0; while (r < N - 1 && t >= T.levels[r + 1].st - 1e-6) r++;
  if (peek) r = N - 1;
  const L = T.levels[r], lt = peek ? t : t - L.st, rev = !peek && t >= L.rev - 1e-6, last = r === N - 1 && !peek;
  text("guess the bpm 🎹\neasy → impossible", W / 2, 270, { size: 84, weight: 900 });
  const cp = !peek && lt < 0.3 ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 480); ctx.scale(cp, cp);
  rrect(-290, -50, 580, 100, 50, r === N - 1 ? RED : BLUE); text(peek ? "level 4 👀" : `${r + 1}/4 · ${L.lab}`, 0, 2, { size: 52, weight: 900, color: "#14110E" }); ctx.restore();
  text(L.pc, W / 2, 610, { size: 56, weight: 900, color: INK }); text(L.who, W / 2, 672, { size: 34, weight: 700, color: GREY });
  const pc = last ? ease((lt - 0.6) / 0.4) : 0, mx = W / 2 - 230 * pc, ph = Math.max(0, lt) * L.bpm / 60;
  metro(mx, 1070, L.bpm, rev ? Math.min(ph, (L.rev - L.st) * L.bpm / 60) : ph, rev);
  if (rev) { const a = back(clamp((t - L.rev) / 0.25)); ctx.save(); ctx.translate(mx, 990); ctx.scale(a, a); rrect(-200, -62, 400, 124, 40, BLUE); text(`${L.bpm} bpm`, 0, 2, { size: 76, weight: 900, color: "#14110E" }); ctx.restore(); }
  if (pc > 0) { planCard(pc, 820); text("every session has a\nbpm target", W - 250, 1135, { size: 30, weight: 800, color: GREY, alpha: pc }); }
  ["A", "B", "C", "D"].forEach((k, j) => {
    const x = W / 2 + (j % 2 ? 230 : -230), y = 1290 + Math.floor(j / 2) * 150, ok = rev && j === L.ans, dim = rev && j !== L.ans;
    rrect(x - 205, y - 58, 410, 116, 30, ok ? BLUE : CARD, dim ? 0.35 : 1, ok ? null : "#6b5738");
    text(`${k} · ${L.opts[j]} bpm${ok ? " ✓" : ""}`, x, y + 2, { size: 48, weight: 900, color: ok ? "#14110E" : INK, alpha: dim ? 0.35 : 1 });
  });
  if (t < T.end) text("comment your score /4 👇", W / 2, 1600, { size: 54, weight: 900 });
  endCTA(clamp((t - T.end) / 0.3), 1650);
  if (t < T.end) brand();
};
window.__ready = true;
