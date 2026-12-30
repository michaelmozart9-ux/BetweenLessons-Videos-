// Draws the pitch ending on a 2D canvas context (1080x1920). pitch(ctx, t, P) does nothing before P.at. For a 3D scene, draw it on an overlay canvas.
const C = (x) => Math.max(0, Math.min(1, x)), E = (x) => 1 - Math.pow(1 - C(x), 3), B = (x) => { x = C(x); return 1 + 2.7 * Math.pow(x - 1, 3) + 1.7 * Math.pow(x - 1, 2); };
export function pitch(ctx, t, P) {
  if (!P || t < P.at) return; const W = 1080, H = 1920, p = E((t - P.at) / .35);
  const tx = (s, x, y, z, c = "#12233f", w = 900, al = "center") => { ctx.fillStyle = c; ctx.font = `${w} ${z}px Inter, "Noto Color Emoji"`; ctx.textAlign = al; ctx.textBaseline = "middle"; ctx.fillText(s, x, y); };
  const rr = (x, y, w, h, r, f) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); ctx.fillStyle = f; ctx.fill(); };
  ctx.save(); ctx.beginPath(); ctx.arc(W / 2, H * .55, p * 1250, 0, 7); ctx.clip(); // colour wipes out from the middle
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "#37b6ff"); g.addColorStop(1, "#ffd76a"); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.translate(W / 2, 1000); ctx.rotate(t * .12); ctx.fillStyle = "rgba(255,255,255,.13)"; for (let i = 0; i < 12; i++) { ctx.rotate(Math.PI / 6); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(1700, -190); ctx.lineTo(1700, 190); ctx.fill(); } ctx.restore();
  let i = 0; P.lines.forEach((l, k) => { if (t >= l.st - .1) i = k; }); const L = P.lines[i], lt = t - L.st + .1, cta = L.view === "cta";
  // caption
  const cap = L.cap.split("|"), s = .8 + .2 * B(lt / .25); ctx.save(); ctx.translate(W / 2, 330); ctx.scale(s, s);
  cap.forEach((c, k) => { const y = (k - (cap.length - 1) / 2) * 98; ctx.font = '900 80px Inter, "Noto Color Emoji"'; ctx.lineJoin = "round"; ctx.lineWidth = 20; ctx.strokeStyle = "#12233f"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.strokeText(c, 0, y); tx(c, 0, y, 80, "#fff"); }); ctx.restore();
  // phone
  const up = E((t - P.at - .1) / .5), px = 200, pw = 680, ph = 1010, py = 500 + (1 - up) * 1500 + Math.sin(t * 2) * 6;
  ctx.save(); ctx.translate(W / 2, py + ph / 2); ctx.rotate(-.025 + .02 * Math.sin(t * 1.3)); ctx.translate(-W / 2, -py - ph / 2);
  ctx.shadowColor = "rgba(18,35,63,.45)"; ctx.shadowBlur = 60; ctx.shadowOffsetY = 26; rr(px, py, pw, ph, 78, "#12161f"); ctx.shadowColor = "transparent"; rr(px + 18, py + 18, pw - 36, ph - 36, 62, "#fffdf6"); rr(W / 2 - 80, py + 38, 160, 32, 16, "#12161f");
  const x = px + 62, r = px + pw - 62; tx("between lessons", x, py + 124, 34, "#b07a1c", 900, "left"); tx("example", r, py + 124, 24, "#98a0ad", 800, "right");
  tx("Today's session", x, py + 192, 50, "#12233f", 900, "left"); tx(P.today, x, py + 250, 32, "#5b6676", 800, "left");
  const t0 = P.lines[0].st; P.rows.forEach((q, k) => { const y = py + 300 + k * 118, on = E((t - t0 - .35 - k * .45) / .25), main = k === 1; rr(x - 12, y, pw - 100, 100, 26, main ? "#ffe9b8" : "#eef3f9");
    ctx.beginPath(); ctx.arc(x + 36, y + 50, 24, 0, 7); ctx.fillStyle = "#cfd8e3"; ctx.fill(); if (on > 0) { ctx.beginPath(); ctx.arc(x + 36, y + 50, 24 * on, 0, 7); ctx.fillStyle = "#22a559"; ctx.fill(); if (on > .5) tx("✓", x + 36, y + 52, 30, "#fff"); }
    tx(q[0], x + 80, y + 34, 32, "#12233f", 900, "left"); tx(q[1], x + 80, y + 70, 26, "#5b6676", 700, "left"); });
  const ty = py + 672, hot = L.view === "tempo", z = hot ? 1 + .04 * Math.sin(lt * 9) : 1; ctx.save(); ctx.translate(W / 2, ty + 60); ctx.scale(z, z); ctx.translate(-W / 2, -ty - 60);
  rr(x - 12, ty, pw - 100, 120, 26, hot ? "#22a559" : "#12233f"); tx("Tempo target", x + 18, ty + 60, 32, "#fff", 800, "left"); tx(P.tempo, r - 8, ty + 60, 54, "#fff", 900, "right"); ctx.restore();
  const by = py + 816, tap = hot && lt > .9, th = P.tap === "hard"; rr(x - 12, by, 280, 92, 46, tap && th ? "#ffb52e" : "#e6ebf2"); tx("too hard −5%", x + 128, by + 47, 28, tap && th ? "#12233f" : "#5b6676", 900); rr(x + 288, by, 280, 92, 46, tap && !th ? "#ffb52e" : "#e6ebf2"); tx("too easy +5%", x + 428, by + 47, 28, tap && !th ? "#12233f" : "#5b6676", 900);
  ctx.restore();
  // CTA
  const c = cta ? B(lt / .35) : 0; if (c > 0) { const b = 1 + .03 * Math.sin(t * 8); ctx.save(); ctx.translate(W / 2, 1585); ctx.scale(c * b, c * b); ctx.shadowColor = "rgba(18,35,63,.4)"; ctx.shadowBlur = 40; rr(-440, -105, 880, 210, 60, "#ff4d5e"); ctx.shadowColor = "transparent"; tx("FREE Day 1 · no card", 0, -42, 60, "#fff"); tx("tap our name 👇", 0, 42, 56, "#fff"); ctx.restore(); }
  ctx.restore();
}
