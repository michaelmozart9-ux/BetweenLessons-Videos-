// Thumb-under test: right hand finger pads 1-5, scrolling finger numbers, "thumb UNDER" / "3 OVER" flashes, keyboard, plan card in level 4.
import { setup, text, rrect, ctx, W, H, clamp, ease, back } from "../bl/bl.js";
import { pitch } from "../pitch/pitch.js";
import { fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const NAVY = "#12233f", GR = "#16b36b", BL = "#2f7bff", PINK = "#ff3d7f", N = T.levels.length;
function stage(t, hot) {
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, hot ? "#ff4fa0" : "#38d39f"); g.addColorStop(0.5, hot ? "#8b5cff" : "#7ee8ff"); g.addColorStop(1, "#ffe17a");
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.translate(W / 2, 800); ctx.rotate(t * 0.08); ctx.fillStyle = "rgba(255,255,255,.12)";
  for (let i = 0; i < 12; i++) { ctx.rotate(Math.PI / 6); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(1500, -170); ctx.lineTo(1500, 170); ctx.fill(); } ctx.restore();
}
function out(s, x, y, size, fill = "#fff", stroke = NAVY, lw = 16) {
  ctx.save(); ctx.font = `900 ${size}px Inter, "Noto Color Emoji"`; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineJoin = "round";
  s.split("\n").forEach((l, i, a) => { const yy = y + (i - (a.length - 1) / 2) * size * 1.15; ctx.lineWidth = lw; ctx.strokeStyle = stroke; ctx.strokeText(l, x, yy); ctx.fillStyle = fill; ctx.fillText(l, x, yy); });
  ctx.restore();
}
const padX = (f) => 190 + (f - 1) * 175;
const nm = (m) => ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][m % 12];
window.render = (t) => {
  const peek = t < T.peek - 1e-6; let r = 0; while (r < N - 1 && t >= T.levels[r + 1].st - 1e-6) r++;
  if (peek) r = N - 1;
  const L = T.levels[r], done = t >= T.end, lvl = done ? 0 : peek ? 3 : r;
  stage(t, r === 3 && !done);
  const ev = done ? T.fin : peek ? T.peekev : L.ev;
  const acc = ev.map((e) => e.t), downs = acc.filter((_, j) => j % 4 === 0);
  fxBegin(t, lvl, acc, downs);
  out("thumb-under test 👍", W / 2, 170, 74);
  out("can your fingers play a scale?", W / 2, 270, 54, "#fff", NAVY, 14);
  const cp = !peek && t - L.st < 0.25 ? back((t - L.st) / 0.25) : 1; ctx.save(); ctx.translate(W / 2, 400); ctx.scale(cp, cp);
  rrect(-470, -52, 940, 104, 52, r === 3 ? PINK : NAVY);
  text(peek ? "level 4 👀 wait for it" : done ? "which level broke you? 👇" : `${r + 1}/4 · ${L.lab}`, 0, 2, { size: 38, weight: 900, color: "#fff" }); ctx.restore();
  // finger pads (right hand)
  rrect(50, 500, W - 100, 300, 40, "rgba(255,255,255,.6)");
  text("right hand · 1 = thumb", W / 2, 540, { size: 30, weight: 900, color: BL });
  let cur = null; ev.forEach((e) => { if (t >= e.t - 1e-3) cur = e; });
  for (let f = 1; f <= 5; f++) {
    let p = 0; ev.forEach((e) => { if (e.f === f && t >= e.t - 1e-3) p = Math.max(p, Math.exp(-(t - e.t) * 7)); });
    const x = padX(f), y = 670, s = 1 + .25 * p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    ctx.fillStyle = p > .25 ? (f === 1 ? GR : BL) : "#fff"; ctx.strokeStyle = NAVY; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(-55, -80, 110, 150, 50); ctx.fill(); ctx.stroke();
    text(`${f}`, 0, -6, { size: 64, weight: 900, color: p > .25 ? "#fff" : NAVY }); ctx.restore();
  }
  // under / over flash
  if (cur && cur.x && !done) { const a = clamp(1 - (t - cur.t) / (Math.max(.3, L.dt * 2.2)), 0, 1);
    if (a > 0) { ctx.save(); ctx.globalAlpha = a; out(cur.x === "under" ? "thumb UNDER ⤵" : "3 crosses OVER ⤴", W / 2, 770, 44, "#fff", cur.x === "under" ? GR : PINK, 12); ctx.restore(); } }
  // scrolling finger numbers + note names
  if (!done) {
    rrect(50, 830, W - 100, 250, 40, "rgba(18,35,63,.82)");
    const st = peek ? 0 : L.st, k = Math.floor((t - st) / L.dt + 1e-3), fr = (t - st) / L.dt - k;
    text("finger", 120, 915, { size: 28, weight: 900, color: "#9fc3ff" }); text("note", 120, 1015, { size: 28, weight: 900, color: "#9fc3ff" });
    for (let j = -2; j <= 6; j++) { const n = k + j, x = 425 + (j - fr) * 130; if (x < 200 || x > 1000 || n < 0 || n >= L.N.length) continue;
      const [note, f] = L.N[n], c = j === 0, a = j < 0 ? .3 : 1, th = f === 1;
      text(`${f}`, x, 915, { size: c ? 84 : 60, weight: 900, color: c ? (th ? "#5dffb0" : "#7fb2ff") : th ? "#bfffe0" : "#fff", alpha: a });
      text(note.replace(/\d/, ""), x, 1015, { size: c ? 46 : 34, weight: 800, color: "#fff", alpha: a * .85 }); }
    ctx.save(); ctx.strokeStyle = "#fff"; ctx.lineWidth = 4; ctx.globalAlpha = .7; ctx.beginPath(); ctx.roundRect(365, 850, 120, 215, 24); ctx.stroke(); ctx.restore();
  }
  const last = r === 3 && !peek && !done;
  if (!done && !last) out("tap your fingers on a table 👆\nwhich level broke you? 1–4 👇", W / 2, 1200, 44, "#fff", NAVY, 12);
  if (last) out("level 4 = Mozart's runs\nSonata facile, K.545 (1788) 🤯", W / 2, 1180, 46, "#fff", PINK, 12);
  if (done) out("which level broke you? 1–4 👇", W / 2, 1180, 52, "#fff", NAVY, 14);
  const notes = ev.map((e) => ({ t: e.t, m: e.m, d: (L.dt || .5) * 1.15 }));
  const xOf = keyboard(t, notes, 1520, lvl, { lo: 48, hi: 84, h: 240, x0: 40, x1: W - 40 });
  pulses(t, lvl, notes.filter((n) => t - n.t >= 0 && t - n.t < 0.5), xOf, 1500);
  sparks(t, lvl, ev.filter((e) => e.t <= t && e.h !== "X").slice(-3).map((e) => [e.t, padX(e.f), 650]));
  fxEnd(t, lvl, downs);
  const ap = last ? ease((t - L.st - 0.4) / 0.4) : 0;
  if (ap > 0) { const x = W - 40 - 600 + (1 - ap) * 640, yy = 1270; ctx.save(); ctx.globalAlpha = ap;
    rrect(x, yy, 600, 230, 30, "#fffdf6", ap); rrect(x, yy, 600, 230, 30, null, ap, NAVY);
    text("your plan · C major scale", x + 28, yy + 40, { size: 26, weight: 900, color: "#b07a1c", align: "left", alpha: ap });
    text("example", x + 572, yy + 40, { size: 21, weight: 800, color: "#98a0ad", align: "right", alpha: ap });
    ["warm-up · scale, right hand", "main work · thumb under", "tempo target 40% · too easy = +5%"].forEach((q, i) => { rrect(x + 28, yy + 74 + i * 46, 22, 22, 7, i === 0 ? "#22a559" : "#cfd8e3", ap);
      text(q, x + 64, yy + 85 + i * 46, { size: 26, weight: i === 0 ? 900 : 700, color: NAVY, align: "left", alpha: ap }); }); ctx.restore(); }
  if (!done) text("between lessons", W / 2, H - 120, { size: 32, weight: 800, color: NAVY, alpha: .7 });
  pitch(ctx, t, T.pitch);
};
window.__ready = true;
