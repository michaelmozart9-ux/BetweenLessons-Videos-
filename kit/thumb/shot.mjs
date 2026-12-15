import { chromium } from "playwright";
const b = await chromium.launch({ executablePath: process.env.CHROME_PATH }); const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
await p.goto("http://127.0.0.1:8791/thumb/fe.html"); await p.waitForTimeout(700); await p.screenshot({ path: "fur-elise-thumbnail.png" }); await b.close();
