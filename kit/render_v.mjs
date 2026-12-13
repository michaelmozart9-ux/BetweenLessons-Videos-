// Landscape 2D-canvas renderer: node render_long.mjs <dir> <startFrame> <endFrame>  (writes <dir>/frames/%05d.jpg)
import { chromium } from "playwright"; import fs from "fs";
const [dir, s0, s1, ...test] = process.argv.slice(2); const T = JSON.parse(fs.readFileSync(`${dir}/timing.json`)); const fps = T.fps;
const b = await chromium.launch({ executablePath: process.env.CHROME_PATH }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
const errs = []; p.on("pageerror", (e) => errs.push(String(e)));
await p.goto(`http://127.0.0.1:${process.env.PORT || 8791}/${dir}/index.html`); await p.waitForFunction(() => window.__ready === true, null, { timeout: 30000 });
fs.mkdirSync(`${dir}/frames`, { recursive: true });
const grab = async (t, out) => { const d = await p.evaluate((t) => { window.render(t); return document.getElementById("c").toDataURL("image/jpeg", 0.9); }, t); fs.writeFileSync(out, Buffer.from(d.split(",")[1], "base64")); };
if (s0 === "test") { for (const t of [s1, ...test]) await grab(+t, `${dir}/test-${t}.jpg`); }
else for (let f = +s0; f < +s1; f++) await grab(f / fps, `${dir}/frames/${String(f).padStart(4, "0")}.jpg`);
console.log("errors", errs); await b.close();
