import { chromium } from "playwright";
const b = await chromium.launch({ executablePath: process.env.CHROME_PATH }); const p = await b.newPage({ viewport: { width: 800, height: 800 } });
await p.goto("http://127.0.0.1:8791/thumb/pfp.html"); await p.waitForTimeout(600); await p.screenshot({ path: "/home/claude/betweenlessons-videos-/kit/thumb/practice-profile.png" }); await b.close();
