import { createRequire } from "node:module";
import fs from "node:fs/promises";
import path from "node:path";

const require = createRequire(import.meta.url);
let chromium;
try {
  ({ chromium } = await import("playwright"));
} catch {
  ({ chromium } = require("/Users/sauravkanegaonkar/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright"));
}

const root = path.resolve(import.meta.dirname, "..");
const imageDir = path.join(root, "docs", "images");
const url = process.argv[2] || "http://127.0.0.1:5288/";

await fs.mkdir(imageDir, { recursive: true });

const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({
  viewport: { width: 1440, height: 1000 },
  deviceScaleFactor: 1,
});

await page.goto(url, { waitUntil: "load" });
await page.waitForSelector("#top-initiative");
await page.screenshot({ path: path.join(imageDir, "cockpit.png"), fullPage: false });

await page.locator("#roadmap").scrollIntoViewIfNeeded();
await page.screenshot({ path: path.join(imageDir, "roadmap.png"), fullPage: false });

await page.locator("#prd").scrollIntoViewIfNeeded();
await page.screenshot({ path: path.join(imageDir, "prd.png"), fullPage: false });

await page.locator("#controls").scrollIntoViewIfNeeded();
await page.screenshot({ path: path.join(imageDir, "controls.png"), fullPage: false });

await browser.close();
console.log("Captured portfolio artifact screenshots.");
