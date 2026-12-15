// Browser QA with Playwright. Usage: PW_DIR=<folder with node_modules/playwright> node dashboard/tests/qa.mjs [baseUrl]
import { createRequire } from "node:module";
import path from "node:path";
import fs from "node:fs";
import { fileURLToPath } from "node:url";
const require = createRequire(path.resolve(process.env.PW_DIR || ".") + "/");
const { chromium } = require("playwright");
const here = path.dirname(fileURLToPath(import.meta.url));
const qa = path.resolve(here, "..", "qa");
fs.mkdirSync(qa, { recursive: true });
const base = process.argv[2] || "http://127.0.0.1:8765/";
const problems = [];
const browser = await chromium.launch();
for (const [name, width, height] of [["desktop", 1280, 900], ["mobile", 390, 844]]) {
  const ctx = await browser.newContext({ viewport: { width, height }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const errors = [], failed = [];
  page.on("console", m => { if (m.type() === "error") errors.push(m.text()); });
  page.on("pageerror", e => errors.push("pageerror: " + e.message));
  page.on("requestfailed", r => failed.push(r.url() + " " + (r.failure()?.errorText || "")));
  page.on("response", r => { if (r.status() >= 400) failed.push(r.url() + " HTTP " + r.status()); });
  await page.goto(base, { waitUntil: "load" });
  await page.waitForSelector("body[data-ready='1']", { timeout: 20000 });
  await page.waitForTimeout(2500); // charts and map tiles
  const info = await page.evaluate(() => ({
    overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
    badText: /\bNaN\b|undefined|\[object/.test(document.body.innerText),
    canvases: document.querySelectorAll("canvas").length,
    sections: [...document.querySelectorAll("main > section")].map(s => s.id + ":" + Math.round(s.getBoundingClientRect().height)),
  }));
  // interact with the calculator
  await page.fill("#n_dailyKm", "120");
  await page.selectOption("#veh", "3w");
  await page.waitForTimeout(300);
  const calcText = await page.innerText("#results");
  await page.selectOption("#veh", "2w");
  if (/NaN|undefined|Infinity/.test(calcText)) problems.push(`${name}: calculator text has NaN/undefined`);
  await page.screenshot({ path: path.join(qa, `${name}_full.png`), fullPage: true });
  for (const id of ["overview", "cost", "charging", "adoption", "context", "sources"]) {
    await page.locator("#" + id).screenshot({ path: path.join(qa, `${name}_${id}.png`) });
  }
  const nonTile = failed.filter(u => !u.includes("tile.openstreetmap.org"));
  console.log(name, JSON.stringify(info), "console errors:", errors.length, "failed non-tile:", nonTile.length, "failed tile:", failed.length - nonTile.length);
  errors.forEach(e => console.log("  ERR", e.slice(0, 300)));
  nonTile.forEach(e => console.log("  FAIL", e.slice(0, 200)));
  if (errors.length) problems.push(`${name}: console errors`);
  if (nonTile.length) problems.push(`${name}: failed requests`);
  if (info.overflow > 1) problems.push(`${name}: horizontal overflow ${info.overflow}px`);
  if (info.badText) problems.push(`${name}: NaN/undefined text`);
  await ctx.close();
}
await browser.close();
console.log(problems.length ? "PROBLEMS:\n" + problems.join("\n") : "QA clean");
process.exit(problems.length ? 1 : 0);
