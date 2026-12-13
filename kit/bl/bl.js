// Shared "clean notation" style for 1080x1920 Shorts (light paper bg, bold lowercase text, blue accent, Bravura glyphs).
export const W = 1080, H = 1920, BLUE = "#E0A84B", INK = "#F5EEDC", GREY = "#B9A78E", BG = "#14110E", CARD = "#241c14";
export const G = { gClef: "", fClef: "", cClef: "", whole: "", half: "", black: "",
  p: "", m: "", f: "", sharp: "", flat: "" };
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const ease = (x) => { x = clamp(x); return 1 - Math.pow(1 - x, 3); };
export const back = (x) => { x = clamp(x); const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
export let ctx;
export async function setup() {
  const c = document.getElementById("c"); c.width = W; c.height = H; ctx = c.getContext("2d");
  await Promise.all([document.fonts.load('900 40px Inter'), document.fonts.load('800 40px Inter'), document.fonts.load('700 40px Inter'), document.fonts.load('40px Bravura')]);
  return ctx;
}
export function bg() {
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "#1c1712"); g.addColorStop(1, "#0f0c09");
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}
export function text(s, x, y, { size = 64, weight = 800, color = INK, align = "center", alpha = 1, lh = 1.18 } = {}) {
  if (alpha <= 0) return; ctx.save(); ctx.globalAlpha = alpha; ctx.fillStyle = color; ctx.textAlign = align; ctx.textBaseline = "middle";
  ctx.font = `${weight} ${size}px Inter, "Noto Color Emoji"`;
  s.split("\n").forEach((l, i, a) => ctx.fillText(l, x, y + (i - (a.length - 1) / 2) * size * lh)); ctx.restore();
}
export function glyph(ch, x, y, size, { color = INK, alpha = 1, align = "left" } = {}) {
  if (alpha <= 0) return; ctx.save(); ctx.globalAlpha = alpha; ctx.fillStyle = color; ctx.textAlign = align; ctx.textBaseline = "alphabetic";
  ctx.font = `${size}px Bravura`; ctx.fillText(ch, x, y); ctx.restore();
}
// staff: 5 lines, bottom line at yb, gap g
export function staff(x0, x1, yb, g, alpha = 1) {
  ctx.save(); ctx.globalAlpha = alpha; ctx.strokeStyle = INK; ctx.lineWidth = Math.max(2, g * 0.08);
  for (let i = 0; i < 5; i++) { ctx.beginPath(); ctx.moveTo(x0, yb - i * g); ctx.lineTo(x1, yb - i * g); ctx.stroke(); } ctx.restore();
}
export function rect(x, y, w, h, color, alpha = 1) { ctx.save(); ctx.globalAlpha = alpha; ctx.fillStyle = color; ctx.fillRect(x, y, w, h); ctx.restore(); }
export function rrect(x, y, w, h, r, fill, alpha = 1, stroke) {
  ctx.save(); ctx.globalAlpha = alpha; ctx.beginPath(); ctx.roundRect(x, y, w, h, r); if (fill) { ctx.fillStyle = fill; ctx.fill(); }
  if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = 3; ctx.stroke(); } ctx.restore();
}
// waveform strip from per-frame envelope array (0..1)
export function wave(env, fps, t, cx, cy, w, h, color = BLUE, alpha = 1) {
  const n = 90, f = Math.floor(t * fps); ctx.save(); ctx.globalAlpha = alpha; ctx.fillStyle = color;
  for (let i = 0; i < n; i++) {
    const k = f - (n - 1 - i) * 0.5; const e = k < 0 ? 0 : env[Math.min(env.length - 1, Math.floor(k))] || 0;
    const a = Math.max(3, e * h * (0.55 + 0.45 * Math.abs(Math.sin(i * 1.7 + k * 0.9))));
    ctx.fillRect(cx - w / 2 + i * (w / n), cy - a / 2, w / n * 0.55, a);
  } ctx.restore();
}
// small brand mark (bottom)
export function brand(alpha = 1) {
  text("between lessons", W / 2, H - 150, { size: 34, weight: 800, color: GREY, alpha: alpha * 0.9 });
}
// mini plan card (real product UI facts), slides in from right
export function planCard(p, y = 250, left = false) {
  if (p <= 0) return; const a = ease(p), x = left ? 40 - (1 - a) * 480 : W - 40 - 420 + (1 - a) * 480; ctx.save(); ctx.globalAlpha = a;
  ctx.shadowColor = "rgba(0,0,0,.5)"; ctx.shadowBlur = 30; rrect(x, y, 420, 250, 28, CARD, 1, "rgba(224,168,75,.45)"); ctx.shadowBlur = 0;
  text("your plan · week 1 · day 1", x + 30, y + 44, { size: 26, weight: 800, color: BLUE, align: "left" });
  ["warm-up", "main work", "run-through"].forEach((s, i) => {
    rrect(x + 30, y + 78 + i * 46, 20, 20, 6, i === 1 ? BLUE : "#4a3f33");
    text(s, x + 64, y + 88 + i * 46, { size: 28, weight: 700, align: "left" });
  });
  text("tempo 40% · 36 bpm", x + 30, y + 222, { size: 26, weight: 700, color: GREY, align: "left" });
  ctx.restore();
}
// end overlay (on the payoff, tail <= 1.5 s)
export function endCTA(p, y = 1500) {
  if (p <= 0) return; const a = ease(p); ctx.save(); ctx.globalAlpha = a; const yy = y + (1 - a) * 60;
  rrect(90, yy - 110, W - 180, 220, 36, BLUE);
  text("which grade are you? 👇", W / 2, yy - 42, { size: 50, weight: 900, color: "#14110E" });
  text("free day 1 plan → betweenlessons.org", W / 2, yy + 42, { size: 38, weight: 800, color: "#14110E" });
  ctx.restore();
}
