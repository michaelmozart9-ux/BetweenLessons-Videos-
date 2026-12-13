import { setup, bg, text, glyph, rect, rrect, wave, brand, planCard, endCTA, ctx, G, W, H, BLUE, INK, GREY, clamp, ease, back } from "../bl/bl.js";
const T = await (await fetch("timing.json")).json();
await setup();
const NAME = { pppppppp: "8 p's", pppppp: "6 p's", pppp: "4 p's", pp: "pianissimo", p: "piano (quiet)", mf: "mezzo forte", f: "forte (loud)", ff: "fortissimo", ffff: "4 f's", ffffff: "6 f's", ffffffff: "8 f's" };
function mark(s, cx, cy, sc) {
  const cs = [...s].map((c) => G[c]); ctx.save(); ctx.font = "200px Bravura";
  const ws = cs.map((c) => ctx.measureText(c).width * 0.9); const tot = ws.reduce((a, b) => a + b, 0);
  const size = Math.min(330, 200 * 900 / tot) * sc, k = size / 200; let x = cx - tot * k / 2; ctx.restore();
  cs.forEach((c, j) => { glyph(c, x, cy, size, { color: BLUE }); x += ws[j] * k; });
}
window.render = (t) => {
  bg();
  const L = T.marks.length, i = Math.min(L - 1, Math.floor(t / T.step)), lt = t - i * T.step, m = T.marks[i];
  const fin = t >= (L - 1) * T.step + 0.5, fa = ease((t - (L - 1) * T.step - 0.5) / 0.3);
  text("how quiet can a piano get?\n…and how loud?", W / 2, 330, { size: 70, weight: 800 });
  mark(m, W / 2, 970, 0.7 + 0.3 * back(lt / 0.25));
  text(NAME[m], W / 2, 1120, { size: 60, weight: 900, color: INK });
  // volume meter
  const lv = (i + 1) / L; rrect(190, 1205, 700, 34, 17, "#3a3029");
  rrect(190, 1205, 700 * (lv - (1 - ease(lt / 0.2)) * (1 / L)), 34, 17, BLUE);
  text("quiet", 190, 1275, { size: 32, weight: 700, color: GREY, align: "left" }); text("loud", 890, 1275, { size: 32, weight: 700, color: GREY, align: "right" });
  if (fin) text("ligeti wrote both.\nin his piano études.", W / 2, 1400, { size: 52, weight: 900, color: INK, alpha: fa });
  else wave(T.env, T.fps, t, W / 2, 1420, 760, 130, BLUE, 0.9);
  planCard(clamp((t - (L - 1) * T.step) / 0.4), 440, false);
  endCTA(clamp((t - (T.duration - 1.5)) / 0.3), 1660);
  if (t < T.duration - 1.5) brand();
};
window.__ready = true;
