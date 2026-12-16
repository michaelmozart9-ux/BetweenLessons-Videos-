import { setup, bg, text, glyph, G, rrect, brand, planCard, endCTA, wave, ctx, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
import { melStaff, curIdx } from "../bl/mel.js";
const T = await (await fetch("timing.json")).json();
await setup();
const S = [
  { y: "1795", age: "age 24", f: "he hears everything", a: 1, hz: 1, n: ["F#4","F#4","G4","A4","A4","G4","F#4","E4"] },
  { y: "1801", age: "age 30", f: "“buzzing and ringing\nday and night”", a: .62, hz: .55, n: ["D4","D4","E4","F#4","F#4","E4","E4"] },
  { y: "1813", age: "age 42", f: "asks for a hearing trumpet", a: .3, hz: .24, n: ["F#4","F#4","G4","A4","A4","G4","F#4","E4"] },
  { y: "1824", age: "age 53", f: "on stage at the premiere\nof his 9th Symphony", a: .1, hz: .05, n: ["D4","D4","E4","F#4","E4","D4","D4"] },
  { y: "1824", age: "", f: "", a: 1, hz: 1, n: ["F#4","F#4","G4","A4","A4","G4","F#4","E4","D4","D4","E4","F#4","E4","D4","D4"] }];
window.render = (t) => {
  let r = 0; while (r < 4 && t >= T.st[r + 1] - 1e-6) r++;
  const s = S[r], lt = t - T.st[r], fin = r === 4, v = r === 0 ? 1 : fin ? 1 : s.a + (S[r - 1].a - s.a) * (1 - ease(lt / 0.5));
  bg();
  if (fin) { const g = ctx.createRadialGradient(W / 2, 900, 50, W / 2, 900, 1100); const k = 0.32 + 0.25 * Math.exp(-lt * 3); g.addColorStop(0, `rgba(224,168,75,${k})`); g.addColorStop(1, "rgba(224,168,75,0)"); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
  text("what did Beethoven hear\nas he went deaf?", W / 2, 285, { size: 78, weight: 900 });
  if (!fin) {
    const p = r ? back(lt / 0.3) : 1; ctx.save(); ctx.translate(W / 2, 560); ctx.scale(0.8 + 0.2 * p, 0.8 + 0.2 * p);
    text(s.y, 0, 0, { size: 210, weight: 900, color: BLUE }); ctx.restore();
    text(s.age, W / 2, 688, { size: 50, weight: 800, color: GREY }); text(s.f, W / 2, 812, { size: 54, weight: 900 });
  } else {
    const p = back(lt / 0.3); ctx.save(); ctx.translate(W / 2, 540); ctx.scale(0.7 + 0.3 * p, 0.7 + 0.3 * p);
    text("what the audience\nheard 👏", 0, 0, { size: 104, weight: 900, color: BLUE }); ctx.restore();
    text("a singer had to turn him around\nto see the applause", W / 2, 770, { size: 54, weight: 900, alpha: clamp((lt - 1.5) / 0.3) });
  }
  // key signature (F#, C#) replaces accidentals; the audience part shows two lines of 8 + 7 notes
  const c = curIdx(T.on[r], lt), off = fin && c >= 8 ? 8 : 0, al = fin ? 1 : Math.max(v, .1), g = 46, YB = 1140;
  const ns = (fin ? s.n.slice(off, off + (off ? 7 : 8)) : s.n).map((x) => x[0] + x.slice(-1));
  melStaff(["B4", ...ns], { YB, g, alpha: al, slot: 9, col: (j) => (j === 0 ? "hide" : (j - 1 + off === c && t < T.end) || t >= T.end ? BLUE : null) });
  glyph(G.sharp, 60 + 150, YB - 8 * g / 2, 3.6 * g, { alpha: al }); glyph(G.sharp, 60 + 200, YB - 5 * g / 2, 3.6 * g, { alpha: al });
  wave(T.env, T.fps, t, W / 2, 1340, 900, 130 * (fin ? 1 : 1), BLUE, fin ? 1 : Math.max(v, .25));
  if (!fin) {           // how much gets through
    const hz = r === 0 ? 1 : s.hz + (S[r - 1].hz - s.hz) * (1 - ease(lt / 0.5));
    text("what gets through 👂", W / 2, 1462, { size: 38, weight: 800, color: GREY }); rrect(160, 1500, 760, 34, 17, "#2f261c"); rrect(160, 1500, Math.max(34, 760 * hz), 34, 17, r === 3 ? "#d9573f" : BLUE);
    text("illustration, nobody knows exactly", W / 2, 1580, { size: 32, weight: 700, color: GREY });
  }
  planCard(fin ? clamp((lt - 0.3) / 0.4) * clamp(1 - (t - T.end) / 0.12) : 0, 1425, false);
  if (fin && t < T.end) { text("Ode to Joy\nweek 1 of 6", 300, 1550, { size: 56, weight: 900 }); }
  endCTA(clamp((t - T.end) / 0.3), 1560);
  if (t < T.end) brand();
};
window.__ready = true;
