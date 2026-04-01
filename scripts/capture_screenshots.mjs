import { chromium } from "playwright";
import { pathToFileURL } from "node:url";
import path from "node:path";

const reportPath = path.resolve("report/index.html");
const reportUrl = pathToFileURL(reportPath).href;

const sections = [
  { id: "p1", file: "screenshots/p1.png" },
  { id: "p2", file: "screenshots/p2.png" },
  { id: "p3", file: "screenshots/p3.png" },
  { id: "p4", file: "screenshots/p4.png" },
  { id: "p5", file: "screenshots/p5.png" }
];

const browser = await chromium.launch({ headless: true });
const context = await browser.newContext({
  viewport: { width: 1600, height: 2000 },
  deviceScaleFactor: 1.5
});

const page = await context.newPage();
await page.goto(reportUrl, { waitUntil: "load" });

for (const section of sections) {
  const locator = page.locator(`#${section.id}`);
  await locator.scrollIntoViewIfNeeded();
  await locator.screenshot({ path: section.file });
}

await browser.close();
