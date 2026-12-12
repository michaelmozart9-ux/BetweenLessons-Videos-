// Landscape long-form: "How to learn Für Elise in 6 weeks". 2D canvas, every scene shows what the voiceover says. Brand: dark #14110E, amber #E0A84B, teal #3CB8A3.
const T = await (await fetch("./timing.json")).json();
await Promise.all(["900 80px Inter", "800 40px Inter", "700 30px Inter"].map((f) => document.fonts.load(f)));
const cv = document.getElementById("c"), g = cv.getContext("2d"), W = 1920, H = 1080;
const AMB = "#E0A84B", TEAL = "#3CB8A3", CREAM = "#F5EEDC", MUTED = "#B9A78E", BG = "#14110E", CARD = "#221D19", ORANGE = "#F08A4B", PINK = "#C4508A";
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, k) => a + (b - a) * k, ease = (k) => 1 - Math.pow(1 - clamp(k), 3);
const back = (k) => { k = clamp(k); const c = 1.7; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); };
const V = T.vo, segOf = (n) => T.segs.find((s) => s.k === "demo" && s.name === n);
// ---------- keyboard geometry: C2 (36) .. C6 (84)
const LO = 36, HI = 84, isB = (m) => [1, 3, 6, 8, 10].includes(m % 12);
const whites = []; for (let m = LO; m <= HI; m++) if (!isB(m)) whites.push(m);
const KW = W / whites.length, KY = 815, KH = 175;
const keyX = (m) => { if (!isB(m)) return whites.indexOf(m) * KW; return whites.indexOf(m - 1) * KW + KW * 0.68; };
const keyW = (m) => (isB(m) ? KW * 0.64 : KW);
const NAME = ["C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "B♭", "B"];
function rr(x, y, w, h, r, fill, stroke, lw = 4) { g.beginPath(); g.roundRect(x, y, w, h, r); if (fill) { g.fillStyle = fill; g.fill(); } if (stroke) { g.strokeStyle = stroke; g.lineWidth = lw; g.stroke(); } }
function txt(s, x, y, size, col = CREAM, weight = 900, align = "center", a = 1) { g.globalAlpha = a; g.fillStyle = col; g.font = `${weight} ${size}px Inter, "Noto Color Emoji", "Apple Color Emoji", sans-serif`; g.textAlign = align; g.textBaseline = "alphabetic"; g.fillText(s, x, y); g.globalAlpha = 1; }
function keyboard(t, opts = {}) {
  const lit = new Map(); for (const f of T.falls) if (t >= f.t && t < f.t + Math.max(0.12, f.d * 0.9)) lit.set(f.m, f.h);
  for (const [m, c] of opts.extra || []) lit.set(m, c);
  g.fillStyle = "#0B0908"; g.fillRect(0, KY - 8, W, KH + 16);
  for (const m of whites) { const x = keyX(m), l = lit.get(m); rr(x + 2, KY, KW - 4, KH, 8, l ? (l === "R" ? AMB : l === "L" ? TEAL : l) : "#F7F3EA"); if (m % 12 === 0) txt("C" + (Math.floor(m / 12) - 1), x + KW / 2, KY + KH - 14, 20, "#9A8C7C", 800); }
  for (let m = LO; m <= HI; m++) if (isB(m)) { const l = lit.get(m); rr(keyX(m), KY - 2, keyW(m), KH * 0.6, 6, l ? (l === "R" ? AMB : l === "L" ? TEAL : l) : "#151110"); }
  for (const [m, lab, dy = 0] of opts.labels || []) { const x = keyX(m) + keyW(m) / 2, y = KY - 74 - dy; rr(x - 34, y, 68, 56, 14, BG, AMB, 3); txt(lab, x, y + 40, 30, AMB, 900); }
}
function roll(t, filter, speed = 320) {
  g.save(); g.beginPath(); g.rect(0, 120, W, KY - 120); g.clip();
  for (let i = 0; i < 12; i++) { g.fillStyle = "rgba(255,255,255,0.025)"; g.fillRect(i * W / 12, 120, 1, KY - 120); }
  for (const f of T.falls) { if (filter && !filter(f)) continue; const y1 = KY - (f.t - t) * speed, h = Math.max(14, f.d * speed - 4), y0 = y1 - h; if (y1 < 120 || y0 > KY) continue;
    const x = keyX(f.m) + 3, w = keyW(f.m) - 6, on = t >= f.t && t < f.t + f.d; g.shadowColor = f.h === "R" ? AMB : TEAL; g.shadowBlur = on ? 30 : 10; rr(x, y0, w, h, 8, f.h === "R" ? (on ? "#FFD98A" : AMB) : on ? "#7FE8D6" : TEAL); g.shadowBlur = 0; }
  g.restore();
}
function header(t, week) {
  g.fillStyle = "rgba(20,17,14,0.92)"; g.fillRect(0, 0, W, 104);
  txt("FÜR ELISE", 60, 66, 40, CREAM, 900, "left"); txt("IN 6 WEEKS", 300, 66, 40, AMB, 900, "left");
  for (let i = 1; i <= 6; i++) { const x = 1180 + (i - 1) * 118, on = week === i, done = week > i; rr(x, 26, 100, 52, 26, on ? AMB : done ? "#4A4038" : "#2A2420"); txt("W" + i, x + 50, 63, 28, on ? BG : done ? CREAM : "#7D6F60", 900); }
}
function caption(t) {
  const c = T.caps.filter((x) => t >= x.t && t < x.t + x.d + 0.4).pop(); if (!c) return;
  const words = c.text.split(" "), per = c.d / words.length, n = Math.min(words.length, Math.floor((t - c.t) / per) + 1);
  // show a window of up to 12 words around the current one
  const start = Math.max(0, Math.min(n - 1 - 5, words.length - 12)), shown = words.slice(Math.max(0, start), Math.max(0, start) + 12);
  g.fillStyle = "rgba(0,0,0,0.72)"; g.fillRect(0, 996, W, 84); g.font = "800 40px Inter"; g.textBaseline = "alphabetic";
  const full = shown.join(" "), tw = g.measureText(full).width; let x = W / 2 - tw / 2;
  shown.forEach((w, i) => { const gi = Math.max(0, start) + i; g.fillStyle = gi === n - 1 ? "#FFD45C" : gi < n ? "#FFFFFF" : "rgba(255,255,255,0.35)"; g.textAlign = "left"; g.fillText(w, x, 1052); x += g.measureText(w + " ").width; });
}
const card = (x, y, w, h, a = 1) => { g.globalAlpha = a; rr(x, y, w, h, 34, CARD, "#3A3029", 3); g.globalAlpha = 1; };
function bigWeek(t, t0, n, line1, line2, col = AMB) {
  const k = back((t - t0) / 0.35); g.save(); g.translate(W / 2, 330); g.scale(k, k); rr(-140, -110, 280, 150, 40, col); txt("WEEK " + n, 0, -10, 70, BG, 900); g.restore();
  txt(line1, W / 2, 520, 64, CREAM, 900, "center", ease((t - t0 - 0.2) / 0.3)); if (line2) txt(line2, W / 2, 600, 44, MUTED, 800, "center", ease((t - t0 - 0.4) / 0.3));
}
function tempoBadge(t, pct, x = 1660, y = 200) { rr(x, y, 200, 120, 30, BG, pct >= 100 ? ORANGE : TEAL, 5); txt(pct + "%", x + 100, y + 82, 64, pct >= 100 ? ORANGE : TEAL, 900); txt("TEMPO", x + 100, y + 150, 26, MUTED, 800); }
function sectionMap(t, hl, y = 300, h = 200, labels = true) {
  const S = [["A", AMB, "famous"], ["B", TEAL, "happy"], ["A", AMB, ""], ["C", PINK, "dramatic"], ["A", AMB, ""]], w = 300, gap = 24, x0 = W / 2 - (5 * w + 4 * gap) / 2;
  S.forEach(([s, c, l], i) => { const on = hl(i, s); const x = x0 + i * (w + gap); g.globalAlpha = on ? 1 : 0.28; rr(x, y, w, h, 30, c); txt(s, x + w / 2, y + h / 2 + 40, 120, BG, 900); g.globalAlpha = 1; if (labels && l && on) txt(l, x + w / 2, y + h + 64, 44, c, 900); });
}
function phone(t, x, y, w, h, draw) { rr(x - 14, y - 14, w + 28, h + 28, 60, "#0B0908", "#3A3029", 4); g.save(); g.beginPath(); g.roundRect(x, y, w, h, 46); g.clip(); g.fillStyle = BG; g.fillRect(x, y, w, h); draw(x, y, w, h); g.restore(); }
// ---------- scene router
const at = (i) => V[i];
window.render = (t) => {
  g.fillStyle = BG; g.fillRect(0, 0, W, H);
  const glow = g.createRadialGradient(W / 2, 760, 50, W / 2, 760, 1100); glow.addColorStop(0, "rgba(224,168,75,0.10)"); glow.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = glow; g.fillRect(0, 0, W, H);
  let week = 0, kbOpts = {};
  const intro = segOf("intro"), w1 = segOf("w1"), ed = segOf("ed"), w2 = segOf("w2"), w3 = segOf("w3"), w6 = segOf("w6");
  if (t < at(1)) { // title
    roll(t); const k = ease((t - 0.2) / 0.5); txt("How to learn", W / 2, 300, 60, MUTED, 800, "center", k); txt("FÜR ELISE", W / 2, 430, 150, CREAM, 900, "center", k); txt("in 6 weeks", W / 2, 520, 74, AMB, 900, "center", ease((t - 0.6) / 0.5));
    rr(W / 2 - 190, 570, 380, 64, 32, null, TEAL, 4); g.globalAlpha = ease((t - 1.0) / 0.5); txt("beginner-friendly", W / 2, 615, 36, TEAL, 800); g.globalAlpha = 1;
  } else if (t < at(2)) { // honest warning
    const t0 = at(1); txt("Honest warning ⚠️", W / 2, 230, 64, AMB, 900, "center", ease((t - t0) / 0.3));
    [["🎓", "Whole piece ≈ Grade 5", 0.3], ["⏱️", "20–30 min a day", 0.55], ["📅", "5 days a week", 0.72]].forEach(([e, s, f], i) => { const a = ease((t - t0 - f * at(1) * 0 - f * (at(2) - t0)) / 0.3); card(360, 300 + i * 150, 1200, 120, a); txt(e, 450, 382 + i * 150, 64, CREAM, 900, "center", a); txt(s, 540, 384 + i * 150, 54, CREAM, 900, "left", a); });
  } else if (t < at(3)) { // section map
    const f = (t - at(2)) / (at(3) - at(2)); txt("3 sections", W / 2, 230, 64, CREAM, 900);
    sectionMap(t, (i, s) => (f < 0.22 ? false : f < 0.42 ? s === "A" && i === 0 : f < 0.6 ? (s === "A" && i === 0) || s === "B" : f < 0.78 ? i < 2 || s === "C" : s === "A" || f > 0.95));
    if (f > 0.78) txt("A comes back 3 times → learn it first", W / 2, 640, 48, AMB, 900, "center", ease((f - 0.78) / 0.06));
  } else if (t < at(4)) { // week 1 RH 40%
    week = 1; if (t < w1.t - 0.1) bigWeek(t, at(3), 1, "Right hand only · Section A", "40% speed", AMB);
    else { roll(t, (f) => f.tag === "w1"); tempoBadge(t, 40); txt("Right hand only", 80, 220, 48, AMB, 900, "left"); }
  } else if (t < at(5)) { // E / D# rocking
    week = 1; roll(t, (f) => f.tag === "ed", 260); kbOpts = { labels: [[76, "5", 0], [75, "4", 70]] };
    card(560, 170, 800, 150); txt("E ↔ D♯", W / 2, 250, 70, CREAM, 900); txt("hand still · rock fingers 4 and 5", W / 2, 300, 34, MUTED, 800);
  } else if (t < at(6)) { // week 2 LH + HT
    week = 2; const f = (t - at(5)) / (w2.t - at(5));
    if (t < w2.t - 0.1) { bigWeek(t, at(5), 2, "Left hand · Section A", "", TEAL); const a1 = ease((f - 0.45) / 0.1), a2 = ease((f - 0.6) / 0.1); txt("A · E · A", W / 2 - 230, 640, 64, TEAL, 900, "center", a1); txt("E · E · G♯", W / 2 + 230, 640, 64, TEAL, 900, "center", a2); }
    else { const ht = T.falls.some((x) => x.tag === "w2" && t >= x.t - 2); roll(t, (x) => x.tag === "w2l" || x.tag === "w2"); txt(ht ? "Now hands together, still slow" : "Left hand alone", 80, 220, 48, ht ? AMB : TEAL, 900, "left"); tempoBadge(t, 50); }
  } else if (t < at(7)) { // week 3 HT 60% + pedal
    week = 3; if (t < w3.t - 0.1) bigWeek(t, at(6), 3, "Hands together · 60%", "+ pedal with each new bass note", ORANGE);
    else { roll(t, (f) => f.tag === "w3"); tempoBadge(t, 60); txt("Hands together + pedal", 80, 220, 48, AMB, 900, "left");
      const down = T.falls.some((f) => f.tag === "w3" && f.h === "L" && ["A2", "E2"].length && (f.m === 45 || f.m === 40) && t >= f.t + 0.06 && t < f.t + f.d * 2.4);
      rr(80, 640, 210, 120, 24, CARD, "#3A3029", 3); rr(120, down ? 700 : 680, 130, 34, 12, down ? AMB : "#5A4C40"); txt(down ? "PEDAL DOWN" : "pedal up", 185, 668, 24, down ? AMB : MUTED, 900); }
  } else if (t < at(10)) { // product tag (mid video)
    week = 3; const t7 = at(7), t8 = at(8), t9 = at(9);
    txt("Want all 6 weeks planned for you?", 560, 260, 54, CREAM, 900, "center", ease((t - t7) / 0.3)); txt("Between Lessons", 560, 340, 64, AMB, 900, "center", ease((t - t7 - 2.5) / 0.3));
    const pts = [["⌨️", "Type in Für Elise", t8 + 0.3], ["📅", "Pick your days + session length", t8 + 2.6], ["🧩", "Warm-up · Main work · Run-through", t8 + 5.0], ["🎯", "A tempo target every session", t8 + 7.8], ["🐢", "Too hard? Next session 5% slower", t9 + 0.2], ["🎁", "Day 1 free · link in description", t9 + 4.0]];
    pts.forEach(([e, s, a0], i) => { const a = ease((t - a0) / 0.3); txt(e, 140, 440 + i * 62, 40, CREAM, 900, "center", a); txt(s, 190, 452 + i * 62, 38, i === 5 ? AMB : CREAM, 800, "left", a); });
    const ph = ease((t - t7 - 1.0) / 0.4); g.globalAlpha = ph;
    phone(t, 1240, 140 + (1 - ph) * 60, 380, 760, (x, y, w, h) => {
      txt("Between Lessons", x + w / 2, y + 70, 26, AMB, 800);
      if (t < t8 + 4.6) { const n = clamp(Math.floor((t - t8 - 0.3) / 0.08), 0, 9); txt("What are you learning?", x + w / 2, y + 170, 30, CREAM, 900); rr(x + 30, y + 210, w - 60, 80, 20, "#2A2420", AMB, 3); txt("Für Elise".slice(0, n) + (Math.floor(t * 3) % 2 ? "|" : ""), x + 50, y + 262, 34, CREAM, 800, "left");
        if (t > t8 + 2.6) { txt("Days", x + w / 2, y + 360, 24, MUTED, 800); "MTWTFSS".split("").forEach((d, i) => { const on = [0, 1, 3, 4, 5].includes(i) && t > t8 + 2.8 + i * 0.1; rr(x + 26 + i * 47, y + 380, 40, 56, 10, on ? ORANGE : "#2A2420"); txt(d, x + 46 + i * 47, y + 418, 24, CREAM, 900); });
          txt("Session", x + w / 2, y + 490, 24, MUTED, 800); [20, 30, 45, 60].forEach((m, i) => { rr(x + 26 + i * 84, y + 510, 76, 56, 14, i === 1 && t > t8 + 3.6 ? TEAL : "#2A2420"); txt(m + "", x + 64 + i * 84, y + 548, 28, CREAM, 900); }); }
      } else if (t < t9 + 0.6 || t > t9 + 2.6) { txt("WEEK 1 · DAY 1", x + w / 2, y + 140, 24, AMB, 800); txt("Für Elise", x + w / 2, y + 200, 44, CREAM, 900);
        [["Warm-up", AMB], ["Main work", TEAL], ["Run-through", ORANGE]].forEach(([s, c], i) => { const a = ease((t - t8 - 5.0 - i * 0.5) / 0.3); g.globalAlpha = ph * a; rr(x + 24, y + 240 + i * 100, w - 48, 80, 18, "#2A2420"); g.fillStyle = c; g.fillRect(x + 24, y + 240 + i * 100, 10, 80); txt(s, x + 54, y + 292 + i * 100, 32, CREAM, 800, "left"); g.globalAlpha = ph; });
        if (t > t8 + 7.8) { txt("Tempo target", x + w / 2, y + 590, 26, MUTED, 800); txt(t > t9 + 2.6 ? "35%" : "40%", x + w / 2, y + 680, 90, t > t9 + 2.6 ? TEAL : "#F2C66B", 900); }
      } else { txt("How was it?", x + w / 2, y + 200, 40, CREAM, 900); rr(x + 30, y + 260, w - 60, 100, 24, "#2A2420"); txt("😎 Too easy", x + w / 2, y + 325, 34, CREAM, 900); const tap = t > t9 + 1.2; rr(x + 30, y + 390, w - 60, 100, 24, tap ? ORANGE : "#3A2E28", tap ? "#FFFFFF" : null, 5); txt("😣 Too hard", x + w / 2, y + 455, 34, CREAM, 900);
        if (tap) { txt("Next session", x + w / 2, y + 580, 28, MUTED, 800); txt("−5%", x + w / 2, y + 660, 72, TEAL, 900); } }
    }); g.globalAlpha = 1;
  } else if (t < at(11)) { // week 4 section B
    week = 4; bigWeek(t, at(10), 4, "Section B · the happy part", "hands separate first", TEAL); const f = ease((t - at(10) - 4.5) / 0.4);
    txt("F major → watch the B♭", W / 2, 690, 52, AMB, 900, "center", f); kbOpts = { extra: f > 0.5 ? [[58, AMB], [70, AMB]] : [], labels: f > 0.5 ? [[70, "B♭"]] : [] };
  } else if (t < at(12)) { // week 5 section C
    week = 5; bigWeek(t, at(11), 5, "Section C · the dramatic part", "left hand: one low A, over and over", PINK); const f = ease((t - at(11) - 5.5) / 0.4);
    txt("keep it light 🪶", W / 2, 690, 52, AMB, 900, "center", f); const pulse = Math.floor(t * 8) % 2 === 0 && t > at(11) + 3.5; kbOpts = { extra: pulse ? [[45, PINK]] : [], labels: t > at(11) + 3.5 ? [[45, "A"]] : [] };
  } else if (t < at(13)) { // week 6 join + tempo up
    week = 6; if (t < w6.t - 0.1) { bigWeek(t, at(12), 6, "Join it all: A · B · A · C · A", "80% → 100%", ORANGE); }
    else { const full = T.falls.some((f) => f.tag === "w6" && t >= f.t - 0.5); roll(t, (f) => f.tag === "w6a" || f.tag === "w6", full ? 360 : 330); tempoBadge(t, full ? 100 : 80); txt(full ? "Full speed 🔥" : "80% first", 80, 300, 48, full ? ORANGE : TEAL, 900, "left");
      sectionMap(t, () => true, 140, 80, false); }
  } else if (t < at(14)) { // rules
    week = 6; const t0 = at(13); txt("2 rules for all 6 weeks", W / 2, 240, 64, CREAM, 900, "center", ease((t - t0) / 0.3));
    [["1", "Never miss two days in a row", 1.2], ["2", "Falls apart? Slow it down, don't speed up", 4.6]].forEach(([n, s, d], i) => { const a = ease((t - t0 - d) / 0.3); card(300, 320 + i * 190, 1320, 150, a); g.globalAlpha = a; rr(340, 350 + i * 190, 90, 90, 45, AMB); g.globalAlpha = 1; txt(n, 385, 412 + i * 190, 56, BG, 900, "center", a); txt(s, 470, 414 + i * 190, 52, CREAM, 900, "left", a); });
  } else { // outro + end card
    week = 6; const t0 = at(14); txt("Which week are you on? 👇", W / 2, 300, 80, CREAM, 900, "center", ease((t - t0) / 0.3));
    const a = ease((t - t0 - 4.0) / 0.4); card(510, 400, 900, 230, a); txt("Day 1 free · no card", W / 2, 490, 48, AMB, 900, "center", a); txt("betweenlessons.org", W / 2, 580, 72, CREAM, 900, "center", a); roll(t);
  }
  keyboard(t, kbOpts); header(t, week); caption(t);
  if (t > T.duration - 0.4) { g.fillStyle = `rgba(0,0,0,${clamp((t - T.duration + 0.4) / 0.4)})`; g.fillRect(0, 0, W, H); }
};
window.__ready = true;
