// Canon in D: can you keep the beat when the music STOPS? Bright stage, beat dots, silent beats hidden until the music returns.
import { setup, text, rect, rrect, ctx, W, H, clamp, ease, back } from "../bl/bl.js";
import { pitch } from "../pitch/pitch.js";
import { fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const NAVY = "#12233f", PINK = "#ff4d8d", GREEN = "#14b86a", N = T.levels.length;
const nn = (a) => a.map(([t, m, d]) => ({ t, m, d }));
const rnd = (i) => { const x = Math.sin(i * 12.9898 + 78.233) * 43758.5453; return x - Math.floor(x); };
function stage(t, hot) {
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, hot ? "#7b5cff" : "#2fc4ff"); g.addColorStop(0.55, hot ? "#ff6fb1" : "#7de3c8"); g.addColorStop(1, "#ffe27a");
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.translate(W / 2, 760); ctx.rotate(t * 0.08); ctx.fillStyle = "rgba(255,255,255,.10)";
  for (let i = 0; i < 12; i++) { ctx.rotate(Math.PI / 6); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(1500, -170); ctx.lineTo(1500, 170); ctx.fill(); } ctx.restore();
  ctx.save(); ctx.fillStyle = "#fff"; for (let i = 0; i < 30; i++) { const y = ((rnd(i) * H + t * (30 + rnd(i + 9) * 50)) % H); ctx.globalAlpha = .25; ctx.beginPath(); ctx.arc(rnd(i + 3) * W, y, 2 + rnd(i + 5) * 3, 0, 7); ctx.fill(); } ctx.restore();
}
function out(s, x, y, size, fill = "#fff", stroke = NAVY, lw = 16) {
  ctx.save(); ctx.font = `900 ${size}px Inter, "Noto Color Emoji"`; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineJoin = "round";
  s.split("\n").forEach((l, i, a) => { const yy = y + (i - (a.length - 1) / 2) * size * 1.15; ctx.lineWidth = lw; ctx.strokeStyle = stroke; ctx.strokeText(l, x, yy); ctx.fillStyle = fill; ctx.fillText(l, x, yy); });
  ctx.restore();
}
window.render = (t) => {
  const peek = t < T.peek - 1e-6; let r = 0; while (r < N - 1 && t >= T.levels[r + 1].st - 1e-6) r++;
  if (peek) r = N - 1;
  const L = T.levels[r], done = t >= T.end, B = L.beat;
  const inPeek = peek, silent = !done && !peek && t >= L.silst && t < L.ret, back2 = !done && !peek && t >= L.ret, peekSil = peek && t > 2 * B * 0.98;
  const lvl = done ? 0 : peek ? 3 : r === 2 && back2 ? 3 : r;
  stage(t, r === 2 && !done);
  const notes = done ? nn(T.fin) : peek ? nn(T.peeknotes) : nn(L.notes);
  const playedBeats = peek ? [0, B] : L.beats.filter((b, j) => j < L.play || j >= L.play + L.sil);
  const downs = playedBeats.filter((b, j) => j % 2 === 0);
  fxBegin(t, lvl, playedBeats, downs);
  out("canon in d 🎻", W / 2, 175, 70);
  out("can you keep the beat\nwhen the music STOPS? 🤫", W / 2, 305, 58, "#fff", NAVY, 14);
  const cp = !peek && t - L.st < 0.25 ? back((t - L.st) / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 480); ctx.scale(cp, cp);
  rrect(-390, -52, 780, 104, 52, r === 2 ? PINK : NAVY);
  text(peek ? "level 3 👀 8 beats of silence" : done ? "were you ON it? 👇" : `${r + 1}/3 · ${L.lab}`, 0, 2, { size: 42, weight: 900, color: "#fff" }); ctx.restore();
  // beat dots
  const nb = peek ? 12 : L.beats.length, gap = Math.min(150, 900 / nb), x0 = W / 2 - gap * (nb - 1) / 2, y = 690;
  rrect(50, 590, W - 100, 210, 40, "rgba(255,255,255,.55)");
  for (let j = 0; j < nb; j++) {
    const x = x0 + j * gap, bt = peek ? j * B : L.beats[j], isSil = peek ? j >= 2 : j >= L.play && j < L.play + L.sil, past = t >= bt - 1e-3;
    const sz = Math.min(46, gap * 0.36);
    if (isSil && !back2 && !done) { ctx.save(); ctx.setLineDash([8, 8]); ctx.lineWidth = 5; ctx.strokeStyle = NAVY; ctx.globalAlpha = .55; ctx.beginPath(); ctx.arc(x, y, sz, 0, 7); ctx.stroke(); ctx.restore();
      text("?", x, y + 2, { size: sz * 1.1, weight: 900, color: NAVY, alpha: .6 }); }
    else if (isSil) { const a = ease((t - L.ret) / 0.3); ctx.save(); ctx.globalAlpha = .35 + .65 * a; ctx.fillStyle = GREEN; ctx.beginPath(); ctx.arc(x, y, sz * (0.6 + 0.4 * a), 0, 7); ctx.fill(); ctx.restore(); }
    else { const p = past ? Math.exp(-(t - bt) * 7) : 0; ctx.save(); ctx.fillStyle = past ? (r === 2 ? PINK : NAVY) : "rgba(18,35,63,.25)"; ctx.beginPath(); ctx.arc(x, y, sz * (1 + .35 * p), 0, 7); ctx.fill(); ctx.restore(); }
    text(`${(j % 4) + 1}`, x, y + 78, { size: 26, weight: 900, color: NAVY, alpha: .7 });
  }
  // centre message
  let msg = "👆 tap the beat", big = 0;
  const lastBeat = [...playedBeats].reverse().find((b) => t >= b - 1e-3);
  if (lastBeat !== undefined && !silent && !peekSil && !done) big = Math.exp(-(t - lastBeat) * 9);
  if (silent || peekSil) msg = "🤫 keep tapping…";
  if (back2) msg = "music's back: were you ON it?";
  if (done) msg = "comment ✅ or ❌ 👇";
  const plan = r === 2 && !peek && !done && t > L.silst + 0.3;
  ctx.save(); ctx.translate(W / 2, 1000); const s = 1 + 0.12 * big; ctx.scale(s, s);
  out(msg, 0, 0, back2 || done ? 58 : 76, back2 ? "#fff" : "#fff", back2 ? GREEN : NAVY, 16); ctx.restore();
  if (!done && !plan) out("can you hold it? 1, 2 or 3 👇", W / 2, 1170, 44, "#fff", NAVY, 12);
  const xOf = keyboard(t, notes, 1500, lvl, { lo: 36, hi: 84, h: 250, x0: 40, x1: W - 40 });
  pulses(t, lvl, notes.filter((n) => t - n.t >= 0 && t - n.t < 0.5), xOf, 1480);
  sparks(t, lvl, playedBeats.filter((c) => c <= t).slice(-3).map((c, j) => [c, x0 + L.beats.indexOf(c) * gap, y]));
  fxEnd(t, lvl, downs);
  const ap = plan ? ease((t - L.silst - 0.3) / 0.4) : 0;
  if (ap > 0) { const x = W - 40 - 560 + (1 - ap) * 600, yy = 1150; ctx.save(); ctx.globalAlpha = ap;
    rrect(x, yy, 560, 270, 30, "#fffdf6", ap); rrect(x, yy, 560, 270, 30, null, ap, NAVY);
    text("your plan · canon in d", x + 28, yy + 42, { size: 27, weight: 900, color: "#b07a1c", align: "left", alpha: ap });
    text("example", x + 532, yy + 42, { size: 21, weight: 800, color: "#98a0ad", align: "right", alpha: ap });
    ["warm-up · tap with the metronome", "main work · bars 1–4", "run-through"].forEach((q, i) => { rrect(x + 28, yy + 76 + i * 46, 22, 22, 7, i === 0 ? GREEN : "#cfd8e3", ap);
      text(q, x + 64, yy + 87 + i * 46, { size: 26, weight: i === 0 ? 900 : 700, color: NAVY, align: "left", alpha: ap }); });
    text("tempo target 40% · too easy = +5%", x + 28, yy + 238, { size: 24, weight: 800, color: "#5b6676", align: "left", alpha: ap }); ctx.restore(); }
  if (!done) text("between lessons", W / 2, H - 120, { size: 32, weight: 800, color: NAVY, alpha: .7 });
  pitch(ctx, t, T.pitch);
};
window.__ready = true;
