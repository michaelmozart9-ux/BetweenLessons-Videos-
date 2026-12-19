// Landscape long-form: "How to learn Moonlight Sonata in 6 weeks" (bl clean-notation style, dark + gold, Bravura).
const T = await (await fetch("./timing.json")).json();
await Promise.all(["900 80px Inter", "800 40px Inter", "700 30px Inter", "40px Bravura"].map((f) => document.fonts.load(f)));
const cv = document.getElementById("c"), g = cv.getContext("2d"), W = 1920, H = 1080;
const GOLD = "#E0A84B", INK = "#F5EEDC", GREY = "#B9A78E", CARD = "#241c14", DIM = "#5a4d3f", TEAL = "#3CB8A3";
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), ease = (k) => 1 - Math.pow(1 - clamp(k), 3);
const back = (k) => { k = clamp(k); const c = 1.7; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); };
const GL = { g: "\uE050", f: "\uE062", black: "\uE0A4", half: "\uE0A3", whole: "\uE0A2", sharp: "\uE262", natural: "\uE261", cut: "\uE08B", pp: "\uE52B", ped: "\uE650", pedUp: "\uE655" };
function txt(s, x, y, size, col = INK, weight = 800, align = "center", a = 1) { if (a <= 0) return; g.globalAlpha = a; g.fillStyle = col; g.font = `${weight} ${size}px Inter, "Noto Color Emoji"`; g.textAlign = align; g.textBaseline = "alphabetic"; g.fillText(s, x, y); g.globalAlpha = 1; }
function gl(ch, x, y, size, col = INK, a = 1) { g.globalAlpha = a; g.fillStyle = col; g.font = `${size}px Bravura`; g.textAlign = "left"; g.textBaseline = "alphabetic"; g.fillText(ch, x, y); g.globalAlpha = 1; }
function rr(x, y, w, h, r, fill, stroke, lw = 3, a = 1) { g.globalAlpha = a; g.beginPath(); g.roundRect(x, y, w, h, r); if (fill) { g.fillStyle = fill; g.fill(); } if (stroke) { g.strokeStyle = stroke; g.lineWidth = lw; g.stroke(); } g.globalAlpha = 1; }
function line(x0, y0, x1, y1, col = INK, lw = 2.4, a = 1) { g.globalAlpha = a; g.strokeStyle = col; g.lineWidth = lw; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke(); g.globalAlpha = 1; }
const segAt = (t) => T.segs.filter((s) => t >= s.t).pop();
const segOf = (k, n) => T.segs.find((s) => s.k === k && (n === undefined || s.name === n || s.w === n));
const bpm = (p) => Math.round(T.full * p / 100);
// ---------- grand staff
const GAP = 22, TB = 430, BB = 640, X0 = 120, X1 = 1800, BX0 = 420; // treble bottom line y, bass bottom line y
const DIA = (n) => +n.slice(-1) * 7 + "CDEFGAB".indexOf(n[0]);
const yT = (n) => TB - (DIA(n) - 30) * GAP / 2, yB = (n) => BB - (DIA(n) - 18) * GAP / 2;
function staves(a = 1) {
  for (const yb of [TB, BB]) for (let i = 0; i < 5; i++) line(X0, yb - i * GAP, X1, yb - i * GAP, INK, 2, a * 0.85);
  line(X0, TB - 4 * GAP, X0, BB, INK, 3, a); line(X1, TB - 4 * GAP, X1, BB, INK, 4, a);
  gl(GL.g, X0 + 14, TB - GAP, GAP * 4, INK, a); gl(GL.f, X0 + 14, BB - 3 * GAP, GAP * 4, INK, a);
  // key signature: 4 sharps (F C G D)
  [["F#5", "F#3"], ["C#5", "C#3"], ["G#5", "G#3"], ["D#5", "D#3"]].forEach(([tn, bn], i) => { gl(GL.sharp, X0 + 110 + i * 26, yT(tn), GAP * 4, INK, a); gl(GL.sharp, X0 + 110 + i * 26, yB(bn), GAP * 4, INK, a); });
  gl(GL.cut, X0 + 230, TB - 2 * GAP, GAP * 4, INK, a); gl(GL.cut, X0 + 230, BB - 2 * GAP, GAP * 4, INK, a);
}
function ledgers(x, y, yb, w = 30) { // ledger lines below a staff whose bottom line is yb (or above top)
  for (let ly = yb + GAP; ly <= y + 1; ly += GAP) line(x - 8, ly, x + w + 8, ly, INK, 2);
  for (let ly = yb - 5 * GAP; ly >= y - 1; ly -= GAP) line(x - 8, ly, x + w + 8, ly, INK, 2);
}
const NW = GAP * 1.18; // notehead width
// draw bars [b0, b0+1], highlight by time. marks: list for this demo (tag filter)
function page(t, ms, b0, opts = {}) {
  const nb = opts.nb || 2, bw = (X1 - BX0) / nb, a = opts.a ?? 1;
  staves(a);
  for (let i = 1; i < nb; i++) line(BX0 + i * bw, TB - 4 * GAP, BX0 + i * bw, BB, INK, 3, a);
  txt("bar " + b0, BX0 + 10, TB - 4 * GAP - 22, 24, GREY, 800, "left", a); if (nb > 1) txt("bar " + (b0 + 1), BX0 + bw + 10, TB - 4 * GAP - 22, 24, GREY, 800, "left", a);
  const col = (m) => (t >= m.t && t < m.t + Math.max(0.18, m.d)) ? GOLD : t >= m.t ? INK : "#8d7f70";
  const seen = new Set();
  for (let bi = 0; bi < nb; bi++) {
    const b = b0 + bi, x0 = BX0 + bi * bw + 34, sp = (bw - 70) / 12;
    // RH triplets
    const rh = ms.filter((m) => m.h === "R" && m.bar === b).sort((p, q) => p.k - q.k);
    const ra = rh.length && rh[0].on ? 1 : 0.28;
    for (let grp = 0; grp < 4; grp++) {
      const tri = rh.slice(grp * 3, grp * 3 + 3); if (tri.length < 3) continue; const tops = [];
      tri.forEach((m, j) => {
        const x = x0 + (grp * 3 + j) * sp, y = yT(m.n), c = col(m);
        ledgers(x, y, TB, NW);
        const acc = m.n.includes("#") && m.n[0] === "B" ? GL.sharp : m.n === "D4" ? GL.natural : null;
        const key = b + m.n; if (acc && !seen.has(key)) { seen.add(key); gl(acc, x - 26, y, GAP * 4, c, a * ra); }
        gl(GL.black, x, y, GAP * 4, c, a * ra); tops.push([x + NW - 1.5, y]);
      });
      if (opts.down) { const L = tops.map(([x, y]) => [x - NW + 3, y]); const by = Math.max(...L.map((p) => p[1])) + GAP * 2.3;
        L.forEach(([x, y]) => line(x, y + 3, x, by, INK, 2.4, a * ra)); g.globalAlpha = a * ra; g.fillStyle = INK; g.fillRect(L[0][0] - 1, by - 7, L[2][0] - L[0][0] + 2, 7); g.globalAlpha = 1;
        if (b === 1 && grp === 0) txt("3", (L[0][0] + L[2][0]) / 2, by + 24, 20, INK, 800, "center", a * ra);
      } else {
      const by = Math.min(...tops.map((p) => p[1])) - GAP * 3.2;
      tops.forEach(([x, y]) => line(x, y - 3, x, by, INK, 2.4, a * ra));
      g.globalAlpha = a * ra; g.fillStyle = INK; g.fillRect(tops[0][0] - 1, by, tops[2][0] - tops[0][0] + 2, 7); g.globalAlpha = 1;
      if (b === 1 && grp === 0) txt("3", (tops[0][0] + tops[2][0]) / 2, by - 10, 24, INK, 800, "center", a * ra); }
    }
    // LH octaves
    for (const m of ms.filter((m) => m.h === "L" && m.bar === b)) {
      const ns = { 1: ["C#2", "C#3"], 2: ["B1", "B2"], 3: m.beat ? ["F#1", "F#2"] : ["A1", "A2"], 4: ["G#1", "G#2"] }[b];
      const x = x0 + m.beat * 3 * sp, c = col(m), la = m.on ? 1 : 0.28;
      for (const n of ns) { const y = yB(n); ledgers(x, y, BB, NW * 1.25); gl(b <= 2 ? GL.whole : GL.half, x, y, GAP * 4, c, a * la); }
      if (b > 2) line(x + NW - 1.5, yB(ns[1]) - 3, x + NW - 1.5, yB(ns[1]) - GAP * 3.4, INK, 2.4, a * la);
    }
    // melody (week 5): G#4, stems up; dotted 8th + 16th, then dotted half
    for (const m of ms.filter((m) => m.h === "M" && m.bar === b)) {
      const x = x0 + m.beat * 3 * sp + (m.beat % 1 ? 0 : 4), y = yT("G#4"), on = t >= m.t && t < m.t + m.d, c = on ? GOLD : t >= m.t ? "#F2C66B" : "#a08a6a";
      g.save(); g.shadowColor = GOLD; g.shadowBlur = on ? 26 : 0;
      gl(m.d > 2 * 60 / (T.full * 0.8) ? GL.half : GL.black, x, y, GAP * 4, c, a);
      line(x + NW - 1.5, y - 3, x + NW - 1.5, y - GAP * 3.6, c, 2.6, a);
      const dur = m.d * T.full * 0.8 / 60; // in beats
      if (Math.abs(dur - 0.75) < 0.05 || Math.abs(dur - 3) < 0.05) gl("\uE1E7", x + NW + 8, y - GAP / 2, GAP * 4, c, a);
      if (Math.abs(dur - 0.25) < 0.05) gl("\uE242", x + NW - 2, y - GAP * 3.6, GAP * 4, c, a);
      g.restore();
    }
  }
  // playhead
  const cur = ms.filter((m) => m.h === "R" && t >= m.t).pop();
  if (cur && t < cur.t + cur.d * 1.5 && cur.bar >= b0 && cur.bar < b0 + nb) {
    const x = BX0 + (cur.bar - b0) * bw + 34 + cur.k * (bw - 70) / 12 + NW / 2;
    g.globalAlpha = 0.18 * a; g.fillStyle = GOLD; g.fillRect(x - 22, TB - 4 * GAP - 40, 44, BB - TB + 4 * GAP + 120); g.globalAlpha = 1;
  }
}
function demoPage(t, tagFilter, opts = {}) {
  const ms = T.marks.filter((m) => tagFilter(m.tag)); if (!ms.length) return;
  // which bar is playing now -> page of 2 bars
  const playing = ms.filter((m) => t >= m.t).pop() || ms[0], firstBar = Math.min(...ms.map((m) => m.bar));
  const b0 = opts.fixed || (playing.bar % 2 === 1 ? playing.bar : playing.bar - 1);
  const show = ms.filter((m) => m.bar >= b0 && m.bar <= b0 + 1);
  // only the current pass (marks of the current tag)
  const tag = playing.tag; page(t, show.filter((m) => m.tag === tag || m.h === "M"), Math.max(b0, firstBar), opts);
}
// ---------- UI
function header(week) {
  g.fillStyle = "rgba(15,12,9,0.92)"; g.fillRect(0, 0, W, 104);
  txt("MOONLIGHT SONATA", 60, 66, 40, INK, 900, "left"); txt("IN 6 WEEKS", 505, 66, 40, GOLD, 900, "left");
  for (let i = 1; i <= 6; i++) { const x = 1180 + (i - 1) * 118, on = week === i, done = week > i; rr(x, 26, 100, 52, 26, on ? GOLD : done ? "#4A4038" : "#2A2420"); txt("W" + i, x + 50, 63, 28, on ? "#14110E" : done ? INK : "#7D6F60", 900); }
}
function badges(pct, hands, ped, extra) {
  rr(60, 760, 300, 150, 28, CARD, pct >= 100 ? "#F08A4B" : GOLD, 4); txt(pct + "%", 210, 850, 72, pct >= 100 ? "#F08A4B" : GOLD, 900); txt(bpm(pct) + " BPM", 210, 892, 26, GREY, 800);
  rr(390, 760, 360, 150, 28, CARD, "#3a3029"); txt("hands", 570, 806, 24, GREY, 800); txt(hands, 570, 872, 48, INK, 900);
  rr(780, 760, 300, 150, 28, CARD, "#3a3029"); txt("pedal", 930, 806, 24, GREY, 800); txt(ped ? "on" : "off", 930, 872, 48, ped ? TEAL : "#7D6F60", 900);
  if (extra) { rr(1110, 760, 750, 150, 28, CARD, "#3a3029"); txt(extra[0], 1485, 826, 40, INK, 900); txt(extra[1] || "", 1485, 878, 28, GREY, 800); }
}
function planCard(t, t0, w) {
  const a = ease((t - t0) / 0.4), x = 1110, y = 170 + (1 - a) * 40;
  g.globalAlpha = a; rr(x, y, 720, 700, 44, "#0B0908", "#3A3029", 4); g.globalAlpha = 1;
  txt("EXAMPLE PLAN · WEEK " + w.n + " · DAY 1", x + 360, y + 70, 28, GOLD, 900, "center", a);
  txt("Moonlight Sonata · 30 min", x + 360, y + 120, 34, INK, 800, "center", a);
  [["Warm-up", w.warm, GOLD], ["Main work", w.main, TEAL], ["Run-through", w.run, "#F08A4B"]].forEach(([h, s, c], i) => {
    const b = ease((t - t0 - 0.4 - i * 0.35) / 0.3) * a; rr(x + 40, y + 160 + i * 120, 640, 100, 20, "#2A2420", null, 3, b); g.globalAlpha = b; g.fillStyle = c; g.fillRect(x + 40, y + 160 + i * 120, 10, 100); g.globalAlpha = 1;
    txt(h, x + 74, y + 200 + i * 120, 26, c, 900, "left", b); txt(s, x + 74, y + 240 + i * 120, 30, INK, 800, "left", b);
  });
  const c = ease((t - t0 - 1.7) / 0.3) * a;
  txt("Tempo target", x + 200, y + 548, 26, GREY, 800, "center", c); txt(w.pct + "% · " + bpm(w.pct) + " BPM", x + 200, y + 600, 44, "#F2C66B", 900, "center", c);
  txt("Milestone", x + 520, y + 548, 26, GREY, 800, "center", c); txt("🏁", x + 520, y + 602, 40, INK, 900, "center", c);
  txt(w.ms, x + 360, y + 668, 28, INK, 800, "center", c);
}
function bigWeek(t, t0, w) {
  const k = back((t - t0) / 0.4); g.save(); g.translate(W / 2, 360); g.scale(k, k); rr(-170, -120, 340, 170, 44, GOLD); txt("WEEK " + w.n, 0, -10, 80, "#14110E", 900); g.restore();
  txt(w.title, W / 2, 560, 70, INK, 900, "center", ease((t - t0 - 0.25) / 0.3)); txt(w.sub, W / 2, 640, 42, GREY, 800, "center", ease((t - t0 - 0.5) / 0.3));
  txt("tempo target " + w.pct + "%  ·  " + bpm(w.pct) + " BPM", W / 2, 740, 44, GOLD, 900, "center", ease((t - t0 - 0.8) / 0.3));
}
// ---------- router
window.render = (t) => {
  const bg = g.createLinearGradient(0, 0, 0, H); bg.addColorStop(0, "#1c1712"); bg.addColorStop(1, "#0f0c09"); g.fillStyle = bg; g.fillRect(0, 0, W, H);
  const s = segAt(t), lt = t - s.t; let week = s.w || 0;
  if (s.k === "demo" && s.name === "open") {
    demoPage(t, (x) => x === "open", { nb: 1, a: 0.5 });
    const k = ease(lt / 0.5); g.fillStyle = "rgba(15,12,9,0.55)"; g.fillRect(0, 0, W, H);
    txt("How to learn", W / 2, 340, 64, GREY, 800, "center", k); txt("MOONLIGHT SONATA", W / 2, 490, 140, INK, 900, "center", k);
    txt("in 6 weeks", W / 2, 600, 80, GOLD, 900, "center", ease((lt - 0.6) / 0.5)); txt("Beethoven · 1st movement · notation + example plan", W / 2, 690, 36, GREY, 800, "center", ease((lt - 1.2) / 0.5));
  } else if (s.k === "overview") {
    txt("The 6-week plan at a glance", W / 2, 220, 60, INK, 900, "center", ease(lt / 0.3));
    T.weeks.forEach((w, i) => { const a = ease((lt - 0.5 - i * 0.6) / 0.3), x = 140 + (i % 3) * 560, y = 300 + Math.floor(i / 3) * 260;
      rr(x, y, 520, 220, 32, CARD, "#3a3029", 3, a); txt("WEEK " + w.n, x + 40, y + 62, 30, GOLD, 900, "left", a); txt(w.title, x + 40, y + 120, 34, INK, 900, "left", a); txt(w.pct + "% · " + bpm(w.pct) + " BPM", x + 40, y + 180, 30, GREY, 800, "left", a); });
    txt("Example plan: 5 days a week, 30 minutes. Your real plan fits your level and your days.", W / 2, 900, 32, GREY, 800, "center", ease((lt - 5) / 0.4));
    txt("Too easy → next session 5% faster · Too hard → 5% slower", W / 2, 960, 34, GOLD, 900, "center", ease((lt - 7) / 0.4));
  } else if (s.k === "week") { bigWeek(t, s.t, T.weeks[s.w - 1]); }
  else if (s.k === "demo" && s.w) {
    const w = T.weeks[s.w - 1];
    if (s.w === 1) { demoPage(t, (x) => x === "w1"); badges(40, "right only", false, ["Keep the triplets even", "thumb light on G♯, no accents"]); }
    if (s.w === 2) { const ht = T.marks.some((m) => m.tag === "w2" && t >= m.t - 0.3); demoPage(t, (x) => x === "w2l" || x === "w2"); badges(50, ht ? "together" : "left only", false, ht ? ["Now hands together, still slow", "bars 1–2"] : ["Left hand octaves", "count 4 slow beats each"]); }
    if (s.w === 3) { demoPage(t, (x) => x === "w3"); badges(60, "together", true, ["Pedal: change on each new bass note", "up and down together, no blur"]); }
    if (s.w === 4) { demoPage(t, (x) => x === "w4"); gl(GL.pp, 140, 300, 110, GOLD); badges(70, "together", true, ["Soft and even (pp)", "the triplets are a background"]); }
    if (s.w === 5) { const tog = T.marks.some((m) => m.tag === "w5" && t >= m.t - 0.3); demoPage(t, (x) => (tog ? x === "w5" : x === "w5m"), { fixed: 1, down: true }); badges(80, tog ? "together" : "melody only", true, ["Melody from bar 5: long · short · LONG", tog ? "shown over the opening chord, top note sings" : "on G♯, clap it first"]); }
    if (s.w === 6) { demoPage(t, (x) => x === "w6"); badges(90, "together", true, ["Join it up", "+5% each time it feels too easy → 100%"]); }
  } else if (s.k === "plan") { const w = T.weeks[s.w - 1];
    txt("Week " + w.n, 120, 260, 44, GOLD, 900, "left", ease(lt / 0.3)); txt(w.title, 120, 340, 54, INK, 900, "left", ease(lt / 0.3));
    txt("Goal this week:", 120, 460, 34, GREY, 800, "left", ease((lt - 0.6) / 0.3)); txt(w.ms, 120, 520, 44, INK, 900, "left", ease((lt - 0.8) / 0.3));
    txt("If a bar falls apart, slow it down,", 120, 660, 36, GREY, 800, "left", ease((lt - 1.6) / 0.3)); txt("don't play it faster.", 120, 710, 36, GREY, 800, "left", ease((lt - 1.6) / 0.3));
    planCard(t, s.t + 0.3, w);
  } else if (s.k === "rule") { week = 3;
    txt("How the tempo climbs", W / 2, 230, 64, INK, 900, "center", ease(lt / 0.3));
    [["😎", "Too easy?", "next session 5% faster", 0.6], ["😣", "Too hard?", "next session 5% slower", 2.2], ["📅", "Missed a day?", "your next session just waits", 4.0]].forEach(([e, h, sub, d], i) => {
      const a = ease((lt - d) / 0.3); rr(260, 320 + i * 190, 1400, 160, 34, CARD, "#3a3029", 3, a); txt(e, 360, 425 + i * 190, 70, INK, 900, "center", a); txt(h, 450, 395 + i * 190, 52, GOLD, 900, "left", a); txt(sub, 450, 450 + i * 190, 40, INK, 800, "left", a); });
  } else if (s.k === "full" || (s.k === "demo" && s.name === "full")) { week = 6;
    if (s.k === "demo") { demoPage(t, (x) => x === "full"); badges(100, "together", true, ["The opening at full speed", "bars 1–4 · " + T.full + " BPM"]); } else txt("Full speed", W / 2, 500, 100, "#F08A4B", 900);
  } else if (s.k === "end") { week = 6;
    txt("Which week are you on? 👇", W / 2, 300, 76, INK, 900, "center", ease(lt / 0.3));
    const a = ease((lt - 0.8) / 0.4); rr(360, 390, 1200, 330, 44, CARD, GOLD, 4, a);
    txt("Get your free Day 1 plan", W / 2, 490, 60, GOLD, 900, "center", a); txt("for Moonlight Sonata", W / 2, 570, 60, INK, 900, "center", a); txt("link in description · Day 1 free, no card", W / 2, 660, 36, GREY, 800, "center", a);
    txt("between lessons", W / 2, 900, 40, GREY, 800, "center", a);
  }
  header(week);
  if (t > T.duration - 0.5) { g.fillStyle = `rgba(0,0,0,${clamp((t - T.duration + 0.5) / 0.5)})`; g.fillRect(0, 0, W, H); }
};
window.__ready = true;
