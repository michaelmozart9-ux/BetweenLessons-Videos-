// Memory test: WATCH the finger numbers -> YOUR TURN (numbers hidden, tap it back on a table) -> REVEAL. 4 -> 8 -> 12 notes. No product in part 1; pitch after.
import { setup, text, rrect, ctx, W, H, clamp, ease, back } from "../bl/bl.js";
import { pitch } from "../pitch/pitch.js";
import { fxBegin, fxEnd, sparks, keyboard, pulses } from "../bl/fx.js";
const T = await (await fetch("timing.json")).json();
await setup();
const NAVY = "#12233f", OR = "#ff7a1a", BL = "#2f7bff", PINK = "#ff3d7f", GR = "#22a559", N = T.levels.length, COL = ["#22b866", BL, PINK];
const PADC = ["#ff5f6d", "#ff9b1a", "#ffd23f", "#2fc5ff", "#8a5cff"], LET = ["C", "D", "E", "F", "G"];
function stage(t, r) {
  const tops = ["#3fd3a0", "#ffb03a", "#ff4f8b"], mids = ["#4ab8ff", "#ff7ac8", "#7b4dff"];
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, tops[r]); g.addColorStop(0.5, mids[r]); g.addColorStop(1, "#5fd3ff"); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.translate(W / 2, 780); ctx.rotate(t * 0.08); ctx.fillStyle = "rgba(255,255,255,.12)";
  for (let i = 0; i < 12; i++) { ctx.rotate(Math.PI / 6); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(1500, -170); ctx.lineTo(1500, 170); ctx.fill(); } ctx.restore();
}
function out(s, x, y, size, fill = "#fff", stroke = NAVY, lw = 16) {
  ctx.save(); ctx.font = `900 ${size}px Inter, "Noto Color Emoji"`; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineJoin = "round";
  s.split("\n").forEach((l, i, a) => { const yy = y + (i - (a.length - 1) / 2) * size * 1.15; ctx.lineWidth = lw; ctx.strokeStyle = stroke; ctx.strokeText(l, x, yy); ctx.fillStyle = fill; ctx.fillText(l, x, yy); });
  ctx.restore();
}
window.render = (t) => {
  const peek = t < T.peek - 1e-6; let r = 0; while (r < N - 1 && t >= T.levels[r + 1].w0 - 1e-6) r++;
  if (peek) r = N - 1; const L = T.levels[r], sh = peek ? -L.w0 : 0, tt = t - sh;
  const ph = peek ? "watch" : tt < L.y0 ? "watch" : tt < L.r0 ? "turn" : "rev", fin = !peek && r === N - 1 && ph === "rev";
  const lvl = peek || fin ? 3 : r + (ph === "turn" ? 1 : 0);
  const notes = (fin ? T.fin : L.notes).map(([a, m, d]) => ({ t: a + (fin ? 0 : sh), m, d }));
  const cur = ph === "watch" ? Math.floor((tt - L.w0) / L.u) : ph === "turn" ? Math.floor((tt - L.y0) / L.u) : -1, fr = ph === "rev" ? 0 : ((tt - (ph === "watch" ? L.w0 : L.y0)) / L.u) % 1;
  const beatT = []; for (let i = 0; i < L.n; i++) beatT.push((ph === "turn" ? L.y0 : L.w0) + i * L.u + sh);
  stage(t, fin ? 2 : r); fxBegin(t, lvl, ph === "watch" ? beatT : [], beatT.filter((_, i) => i % 4 === 0));
  out("Can you remember this? 🧠\ntap it back from memory", W / 2, 205, 68);
  out("right hand on a table: thumb = 1 · pinky = 5", W / 2, 350, 38, "#fff", NAVY, 10);
  const pst = ph === "watch" ? L.w0 : ph === "turn" ? L.y0 : L.r0, lp = !peek && tt - pst < 0.22 ? back((tt - pst) / 0.22) : 1;
  ctx.save(); ctx.translate(W / 2, 462); ctx.scale(lp, lp);
  const pc = peek ? PINK : ph === "turn" ? NAVY : ph === "rev" ? "#ffc93c" : COL[r]; rrect(-450, -52, 900, 104, 52, pc); rrect(-450, -52, 900, 104, 52, null, 1, NAVY);
  const lab = peek ? "level 3 👀 wait for it" : ph === "watch" ? `level ${r + 1} · WATCH 👀 · ${L.lab}` : ph === "turn" ? "YOUR TURN ✋ tap it back!" : fin ? "12/12? that's a whole line 🏆" : "✅ check: did you get it?";
  text(lab, 0, 2, { size: 46, weight: 900, color: ph === "rev" ? NAVY : "#fff" }); ctx.restore();
  // finger pads
  const py = 560, phh = 340, pw = 172, gap = 17, x0 = (W - (5 * pw + 4 * gap)) / 2;
  const on = ph === "watch" && cur >= 0 && cur < L.n ? T.mel[cur] : 0, hit = Math.exp(-fr * L.u * 9);
  for (let f = 1; f <= 5; f++) { const x = x0 + (f - 1) * (pw + gap), lit = on === f, z = lit ? 1 + .08 * hit : 1, dim = ph === "turn";
    ctx.save(); ctx.translate(x + pw / 2, py + phh / 2); ctx.scale(z, z); ctx.translate(-x - pw / 2, -py - phh / 2);
    rrect(x, py, pw, phh, 36, lit ? PADC[f - 1] : dim ? "rgba(255,255,255,.35)" : "rgba(255,255,255,.75)"); rrect(x, py, pw, phh, 36, null, 1, NAVY);
    text(dim ? "?" : `${f}`, x + pw / 2, py + 140 + (lit ? 18 * hit : 0), { size: 130, weight: 900, color: lit ? "#fff" : dim ? "rgba(18,35,63,.45)" : NAVY });
    text(LET[f - 1], x + pw / 2, py + phh - 50, { size: 40, weight: 800, color: lit ? "#fff" : "#5b6676" }); ctx.restore(); }
  if (ph === "turn") { const y = py + phh / 2; text("✋", W / 2 + Math.sin(t * 20) * 8, y + 10, { size: 180 }); }
  // sequence slots
  const sy = 1060, n = L.n, sw = Math.min(150, 900 / n), sx = W / 2 - (n - 1) * sw / 2, rad = Math.min(56, sw * .46);
  rrect(60, sy - 100, 960, 230, 44, "rgba(255,255,255,.88)"); rrect(60, sy - 100, 960, 230, 44, null, 1, NAVY);
  for (let i = 0; i < n; i++) { const x = sx + i * sw, f = T.mel[i];
    let fill = "rgba(18,35,63,.12)", s = "", col = NAVY, z = 1;
    if (ph === "watch" && i <= cur) { fill = PADC[f - 1]; s = `${f}`; col = "#fff"; }
    if (ph === "turn") { if (i < cur) { fill = NAVY; s = "?"; col = "#fff"; } else if (i === cur) { fill = OR; s = "?"; col = "#fff"; z = 1 + .15 * hit; } }
    if (ph === "rev") { const k = back((tt - L.r0 - i * .025) / .25); z = k; fill = GR; s = `${f}`; col = "#fff"; }
    ctx.save(); ctx.translate(x, sy); ctx.scale(z, z); ctx.beginPath(); ctx.arc(0, 0, rad, 0, 7); ctx.fillStyle = fill; ctx.fill(); ctx.restore();
    if (s) text(s, x, sy + 3, { size: rad * 1.1 * z, weight: 900, color: col }); }
  if (ph === "turn") { const p = clamp((tt - L.y0) / (L.r0 - L.y0)); rrect(120, sy + 80, 840, 22, 11, "rgba(18,35,63,.15)"); rrect(120, sy + 80, 840 * p, 22, 11, OR); }
  out(fin ? "Ode to Joy · Beethoven, 1824" : "comment your score: how many levels? /3 👇", W / 2, 1360, fin ? 50 : 42, "#fff", NAVY, 12);
  const xOf = keyboard(t, notes, 1560, Math.min(3, lvl), { lo: 36, hi: 84, h: 170, x0: 40, x1: W - 40 });
  pulses(t, Math.min(3, lvl), notes.filter((q) => t - q.t >= 0 && t - q.t < 0.5), xOf, 1545);
  if (ph === "rev") sparks(t, fin ? 3 : 2, [[L.r0 + sh, 540, 1060]]);
  fxEnd(t, Math.min(3, lvl), []);
  pitch(ctx, t, T.pitch);
};
window.__ready = true;
