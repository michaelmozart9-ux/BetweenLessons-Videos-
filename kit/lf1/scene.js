// Long-form explainer (1920x1080). window.render(t) is a pure function of t.
import { planPhone } from "../plan.js";
await Promise.all(["900 80px Inter", "800 40px Inter", "700 30px Inter", "700 30px Cormorant"].map((f) => document.fonts.load(f)));
const T = window.__TIMING__, SEGS = T.segs, DUR = T.duration;
const $ = (id) => document.getElementById(id);
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), ease = (k) => 1 - Math.pow(1 - clamp(k), 3);
const back = (k) => { k = clamp(k); const c = 1.6; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); };
const S = Object.fromEntries(SEGS.map((s, i) => [s.id, Object.assign(s, { end: i + 1 < SEGS.length ? SEGS[i + 1].t0 - 0.15 : DUR })]));
const norm = (w) => w.toLowerCase().replace(/[^a-z0-9]/g, "");
const W = (id, word, n = 0) => { const ws = S[id].words; let c = 0; for (const [w, t] of ws) if (norm(w).startsWith(norm(word))) { if (c++ === n) return t; } return S[id].t0; };

// ---------- background: staff lines + drifting notes + keyboard
const bg = $("notes"); [300, 330, 360, 390, 420].forEach((y) => { const d = document.createElement("div"); d.className = "staff"; d.style.top = y + "px"; bg.appendChild(d); });
const GLY = ["♪", "♫", "♩", "♬"]; let seed = 7; const rnd = () => (seed = (seed * 9301 + 49297) % 233280) / 233280;
const notes = Array.from({ length: 18 }, () => { const s = document.createElement("span"); s.textContent = GLY[Math.floor(rnd() * 4)]; bg.appendChild(s); return { s, x: rnd() * 1920, y: rnd() * 1080, v: 8 + rnd() * 14, a: rnd() * 6.28 }; });
const kb = $("keys"); const keys = Array.from({ length: 52 }, () => { const i = document.createElement("i"); kb.appendChild(i); return i; });
[1, 3, 6, 8, 10].forEach(() => {}); for (let o = 0; o < 52; o++) { const n = o % 7; if (n === 0 || n === 1 || n === 3 || n === 4 || n === 5) { const b = document.createElement("b"); b.style.left = ((o + 1) / 52 * 100 - 0.7) + "%"; kb.appendChild(b); } }

// ---------- scenes
const root = $("scenes");
const scenes = [];
function scene(id, chap, els) {
  const d = document.createElement("div"); d.className = "scn"; root.appendChild(d);
  const items = els.map((e) => { const x = document.createElement("div"); x.className = "el " + (e.cls || ""); x.innerHTML = e.html; Object.assign(x.style, e.style || {}); d.appendChild(x); return Object.assign(e, { x }); });
  scenes.push({ id, chap, d, items, t0: S[id].t0 - 0.25, t1: S[id].end });
}
const A = (o) => o; // readability
scene("s1", "The question", [
  A({ at: S.s1.t0, html: "Does <span class='hl'>longer</span> practice<br>= more progress?", cls: "big", style: { top: "40px" }, anim: "pop", out: W("s1", "Two") - 0.1 }),
  A({ at: W("s1", "Two"), html: "<div class='card' style='width:520px;text-align:center'><div style='font-size:90px'>🕑</div><div class='k'>2 HOURS</div><div class='lbl'>once, on Sunday</div></div>", style: { left: "330px", top: "120px" }, anim: "left" }),
  A({ at: W("s1", "or") , html: "<div class='vs'>VS</div>", style: { left: "915px", top: "300px" }, anim: "pop" }),
  A({ at: W("s1", "twenty"), html: "<div class='card' style='width:520px;text-align:center'><div style='font-size:90px'>⏱️</div><div class='k'>20 MIN</div><div class='lbl'>every day</div></div>", style: { left: "1070px", top: "120px" }, anim: "right" }),
  A({ at: W("s1", "Researchers"), html: "🔬 Researchers tested it.", style: { left: "0", right: "0", top: "600px", textAlign: "center", fontWeight: 900, fontSize: "54px", color: "#F2C66B" }, anim: "up" }),
]);
scene("s2", "How we measure practice", [
  A({ at: S.s2.t0, html: "<div class='card' style='width:560px'><div style='font-weight:900;font-size:44px;margin-bottom:18px'>📒 Practice log</div>" +
    ["Mon · 30 min", "Tue · 60 min", "Wed · 0 min", "Thu · 45 min", "Sun · 2 hours"].map((r) => `<div style='font-weight:800;font-size:38px;padding:10px 0;border-top:2px solid #2E261F'>${r}</div>`).join("") + "</div>", style: { left: "220px", top: "30px" }, anim: "left" }),
  A({ at: W("s2", "container"), html: "<div class='card' style='width:640px;text-align:center'><div class='k' style='font-size:64px'>⏳ TIME</div><div class='lbl'>is just the container</div></div>", style: { left: "1000px", top: "60px" }, anim: "right" }),
  A({ at: W("s2", "What"), html: "<div class='card' style='width:640px;text-align:center;border-color:#E0A84B'><div class='k hl' style='font-size:64px'>🎯 WHAT YOU DO</div><div class='lbl'>is what counts</div></div>", style: { left: "1000px", top: "330px" }, anim: "right" }),
]);
scene("s3", "The study", [
  A({ at: S.s3.t0, html: "<div class='src' style='font-size:30px'>Duke, Simmons &amp; Cash (2009)<br>Journal of Research in Music Education</div>", style: { left: "0", right: "0", top: "0", textAlign: "center" }, anim: "up" }),
  A({ at: W("s3", "seventeen"), html: "<div class='card row'><div class='ico'>🎓</div>17 advanced piano students</div>", style: { left: "420px", top: "120px" }, anim: "left" }),
  A({ at: W("s3", "three", 1), html: "<div class='card row'><div class='ico'>🎼</div>3 hard bars of a Shostakovich concerto</div>", style: { left: "420px", top: "290px" }, anim: "left" }),
  A({ at: W("s3", "practise"), html: "<div class='card row'><div class='ico'>🎥</div>Practised their own way → tested next day</div>", style: { left: "420px", top: "460px" }, anim: "left" }),
]);
scene("s4", "The result", [
  A({ at: S.s4.t0, html: "These did <span class='x'>NOT</span> predict<br>next-day performance:", cls: "big", style: { top: "20px", fontSize: "78px" }, anim: "pop" }),
  A({ at: W("s4", "How"), html: "<div class='card row' style='font-size:58px'><span class='x' style='font-size:70px'>✕</span> How long they practised</div>", style: { left: "470px", top: "270px" }, anim: "left" }),
  A({ at: W("s4", "neither"), html: "<div class='card row' style='font-size:58px'><span class='x' style='font-size:70px'>✕</span> How many times they repeated it</div>", style: { left: "470px", top: "450px" }, anim: "left" }),
]);
scene("s5", "What the best players did", [
  A({ at: S.s5.t0, html: "What the best players did 👇", style: { left: "0", right: "0", top: "0", textAlign: "center", fontWeight: 900, fontSize: "64px" }, anim: "up" }),
  A({ at: W("s5", "One"), html: "<div class='card' style='width:470px;height:330px;text-align:center'><div style='font-size:96px'>🎯</div><div class='k' style='font-size:46px'>Find the exact mistake</div><div class='lbl'>fix that one spot</div></div>", style: { left: "150px", top: "140px" }, anim: "pop" }),
  A({ at: W("s5", "Two"), html: "<div class='card' style='width:470px;height:330px;text-align:center'><div style='font-size:96px'>🐢</div><div class='k' style='font-size:46px'>Slow it down</div><div class='lbl'>until it's correct</div></div>", style: { left: "705px", top: "140px" }, anim: "pop" }),
  A({ at: W("s5", "Three", 1), html: "<div class='card' style='width:470px;height:330px;text-align:center'><div style='font-size:96px'>🔁</div><div class='k' style='font-size:46px'>Repeat it right</div><div class='lbl'>again and again</div></div>", style: { left: "1260px", top: "140px" }, anim: "pop" }),
  A({ at: W("s5", "Getting"), html: "Not just playing it. <span class='hl'>Getting it right.</span>", style: { left: "0", right: "0", top: "560px", textAlign: "center", fontWeight: 900, fontSize: "58px" }, anim: "up" }),
]);
scene("s6", "Does time matter?", [
  A({ at: S.s6.t0, html: "So does time matter?", cls: "big", style: { top: "0px", fontSize: "80px" }, anim: "pop" }),
  A({ at: W("s6", "It"), html: "<div class='card row'><span class='ok' style='font-size:64px'>✓</span> More practice over the years goes with higher skill</div>", style: { left: "220px", top: "160px" }, anim: "left" }),
  A({ at: W("s6", "researchers"), html: "<div class='card row'><span style='font-size:56px'>🤔</span> Researchers disagree on how much it explains</div>", style: { left: "220px", top: "320px" }, anim: "left" }),
  A({ at: W("s6", "researchers"), html: "Macnamara et al. (2014) · Platz et al. (2014)", cls: "src", style: { left: "0", right: "0", top: "470px", textAlign: "center" }, anim: "up" }),
  A({ at: W("s6", "How", 1), html: "Time matters. <span class='hl'>How</span> is what you control.", style: { left: "0", right: "0", top: "570px", textAlign: "center", fontWeight: 900, fontSize: "62px" }, anim: "up" }),
]);
scene("s7", "Sleep on it", [
  A({ at: S.s7.t0, html: "🎹 → 🌙 → 🎹", style: { left: "0", right: "0", top: "0", textAlign: "center", fontSize: "120px" }, anim: "pop" }),
  A({ at: W("s7", "In"), html: "<div class='card row'><span style='font-size:56px'>🛏️</span> A day + a night's sleep between sessions → fewer errors</div>", style: { left: "150px", top: "200px" }, anim: "left" }),
  A({ at: W("s7", "In"), html: "Simmons (2012)", cls: "src", style: { left: "200px", top: "355px" }, anim: "up" }),
  A({ at: W("s7", "Not"), html: "<div class='card row' style='font-size:42px;color:#B9A78E'><span style='font-size:50px'>⚠️</span> Not every study agrees, especially with beginners</div>", style: { left: "150px", top: "410px" }, anim: "left" }),
  A({ at: W("s7", "Not"), html: "Wiseheart et al. (2017)", cls: "src", style: { left: "200px", top: "545px" }, anim: "up" }),
  A({ at: W("s7", "little"), html: "A little <span class='hl'>every day</span> &gt; one huge Sunday", style: { left: "0", right: "0", top: "610px", textAlign: "center", fontWeight: 900, fontSize: "58px" }, anim: "up" }),
]);
const R0 = S.s8.t0;
scene("s8", "A smart 20-minute session", [
  A({ at: R0, html: "A smart <span class='hl'>20-minute</span> session", cls: "big", style: { top: "0", fontSize: "80px" }, anim: "pop" }),
  A({ at: W("s8", "Five"), html: "Warm-up<small>5 min</small>", cls: "bar", style: { left: "160px", top: "200px", width: "380px", background: "#E0A84B" }, anim: "grow" }),
  A({ at: W("s8", "Ten"), html: "Main work<small>10 min · one hard section, slow, set tempo</small>", cls: "bar", style: { left: "560px", top: "200px", width: "780px", background: "#6FCBA7" }, anim: "grow" }),
  A({ at: W("s8", "Then"), html: "Run-through<small>5 min</small>", cls: "bar", style: { left: "1360px", top: "200px", width: "400px", background: "#E58A6B" }, anim: "grow" }),
  A({ at: W("s8", "Stop"), html: "⏹ Stop &nbsp;·&nbsp; 🌙 Sleep &nbsp;·&nbsp; ⏩ Tomorrow, a little faster", style: { left: "0", right: "0", top: "450px", textAlign: "center", fontWeight: 900, fontSize: "56px" }, anim: "up" }),
]);
scene("s9", "Between Lessons", [
  A({ at: S.s9.t0, html: "<div style='font-weight:900;font-size:72px'>🎹 Between Lessons</div><div class='lbl' style='font-size:36px'>a day-by-day practice plan</div>", style: { left: "140px", top: "0" }, anim: "left" }),
  A({ at: W("s9", "piece"), html: "<div class='row' style='font-size:42px'><span class='ico' style='width:72px;height:72px;font-size:40px'>🎼</span>Your piece, grade &amp; real time</div>", style: { left: "140px", top: "170px" }, anim: "left" }),
  A({ at: W("s9", "plan"), html: "<div class='row' style='font-size:42px'><span class='ico' style='width:72px;height:72px;font-size:40px'>📅</span>6 weeks, day by day</div>", style: { left: "140px", top: "270px" }, anim: "left" }),
  A({ at: W("s9", "tempo"), html: "<div class='row' style='font-size:42px'><span class='ico' style='width:72px;height:72px;font-size:40px'>🎯</span>Tempo target every session</div>", style: { left: "140px", top: "370px" }, anim: "left" }),
  A({ at: W("s9", "easy"), html: "<div class='row' style='font-size:42px'><span class='ico' style='width:72px;height:72px;font-size:40px'>⚖️</span>Too easy +5% · Too hard −5%</div>", style: { left: "140px", top: "470px" }, anim: "left" }),
  A({ at: W("s9", "Miss"), html: "<div class='row' style='font-size:42px'><span class='ico' style='width:72px;height:72px;font-size:40px'>⏸️</span>Miss a day? It just waits</div>", style: { left: "140px", top: "570px" }, anim: "left" }),
]);
scene("s10", "Try it free", [
  A({ at: S.s10.t0, html: "Day 1 <span class='hl'>free</span> · no card", cls: "big", style: { top: "40px", left: "100px", right: "860px", fontSize: "86px", textAlign: "left" }, anim: "pop" }),
  A({ at: W("s10", "full"), html: "<div class='lbl' style='font-size:38px;color:#F5EEDC'>Full plan: one-time payment<br>🛡️ 7-day money-back guarantee</div>", style: { left: "100px", top: "240px" }, anim: "left" }),
  A({ at: W("s10", "link"), html: "<div class='pill'>betweenlessons.org</div><div class='lbl' style='margin-top:18px'>👇 link in the description</div>", style: { left: "100px", top: "430px" }, anim: "up" }),
]);
scene("s11", "So…", [
  A({ at: S.s11.t0, html: "Does longer practice = more progress?", cls: "big", style: { top: "20px", fontSize: "70px" }, anim: "pop" }),
  A({ at: W("s11", "Not"), html: "Not on its own.", cls: "big", style: { top: "190px", fontSize: "88px", color: "#B9A78E" }, anim: "up" }),
  A({ at: W("s11", "Better"), html: "<span class='hl'>Better</span> practice does.", cls: "big", style: { top: "320px", fontSize: "110px" }, anim: "pop" }),
  A({ at: W("s11", "Comment"), html: "💬 How long do you practise each day?", style: { left: "0", right: "0", top: "540px", textAlign: "center", fontWeight: 900, fontSize: "52px", color: "#F2C66B" }, anim: "up" }),
]);
// plan phone for the pitch (real product screen)
const plan = planPhone({ at: S.s9.t0 + 0.6, out: S.s10.end, top: 80, scale: 0.8, dx: 520, piece: "Clair de Lune", sub: "Debussy · Grade 6", day: "Week 1 · Day 1 · 30 min",
  chips: ["Opening theme", "Left hand"], mins: [5, 20, 5], tempo: 40, bpm: 36, milestone: "Opening theme hands together" });

// ---------- captions (word by word, ~8-word chunks)
const chunks = []; SEGS.forEach((s) => { for (let i = 0; i < s.words.length; i += 8) chunks.push({ ws: s.words.slice(i, i + 8), end: i + 8 < s.words.length ? s.words[i + 8][1] : s.t1 }); });
const cap = $("cap");

const ANIM = {
  up: (k) => `translateY(${((1 - ease(k)) * 40).toFixed(1)}px)`,
  left: (k) => `translateX(${((1 - ease(k)) * -60).toFixed(1)}px)`,
  right: (k) => `translateX(${((1 - ease(k)) * 60).toFixed(1)}px)`,
  pop: (k) => `scale(${(0.7 + 0.3 * back(k)).toFixed(3)})`,
  grow: (k) => `scaleX(${ease(k).toFixed(3)})`,
};
window.render = (t) => {
  notes.forEach((n) => { const y = (n.y - t * n.v) % 1080; n.s.style.transform = `translate(${(n.x + Math.sin(t * 0.3 + n.a) * 20).toFixed(1)}px, ${(y < -100 ? y + 1180 : y).toFixed(1)}px)`; });
  const lit = Math.floor(t * 66 / 60); keys.forEach((k, i) => k.classList.toggle("lit", i === (lit * 5 + 11) % 52 || i === (lit * 3 + 30) % 52));
  let chap = "";
  for (const s of scenes) {
    const on = t >= s.t0 && t < s.t1 + 0.3; const o = on ? Math.min(clamp((t - s.t0) / 0.3), clamp((s.t1 + 0.3 - t) / 0.3)) : 0;
    s.d.style.opacity = o.toFixed(3); if (t >= s.t0 && t < s.t1) chap = s.chap;
    if (!on) continue;
    for (const e of s.items) {
      const k = (t - e.at) / 0.45; const gone = e.out && t > e.out; const ko = gone ? clamp(1 - (t - e.out) / 0.25) : 1;
      e.x.style.opacity = (k < 0 ? 0 : clamp(k * 2) * ko).toFixed(3); if (e.anim === "grow") e.x.style.transformOrigin = "0 50%";
      e.x.style.transform = ANIM[e.anim || "up"](k);
    }
  }
  $("chap").textContent = chap; $("chap").style.opacity = chap ? 1 : 0;
  $("adtag").style.opacity = t >= S.s9.t0 && t < S.s10.end ? 1 : 0;
  plan(t);
  const ph = t >= S.s9.t0 + 0.6 && t < S.s10.end; cap.style.left = ph ? "80px" : "160px"; cap.style.right = ph ? "800px" : "160px";
  const c = chunks.find((c) => t >= c.ws[0][1] - 0.05 && t < c.end + 0.25);
  cap.innerHTML = c ? c.ws.map(([w, wt], i) => { const nt = i + 1 < c.ws.length ? c.ws[i + 1][1] : c.end; return `<span class="w ${t >= wt ? (t < nt ? "on" : "done") : ""}">${w}</span>`; }).join(" ") : "";
};
window.__ready = true;
