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
  // exports: chart PNG and sources CSV
  const [dl] = await Promise.all([page.waitForEvent("download", { timeout: 5000 }), page.locator(".exportbar button").first().click()]);
  if (!/\.png$/.test(dl.suggestedFilename())) problems.push(`${name}: chart export filename ${dl.suggestedFilename()}`);
  const [dl2] = await Promise.all([page.waitForEvent("download", { timeout: 5000 }), page.click("#csvSrc")]);
  const csvPath = await dl2.path(); const csvText = fs.readFileSync(csvPath, "utf8");
  if (!/^source_id,title/.test(csvText) || csvText.split("\n").length < 100) problems.push(`${name}: sources CSV looks wrong`);
  await page.screenshot({ path: path.join(qa, `${name}_full.png`), fullPage: true });
  for (const id of ["overview", "findings", "cost", "charging", "adoption", "context", "sources"]) {
    await page.locator("#" + id).screenshot({ path: path.join(qa, `${name}_${id}.png`) });
  }
  // presentation mode: keyboard stepping, sources hidden, bigger font
  await page.click("#presentBtn");
  const f0 = await page.evaluate(() => ({ fs: getComputedStyle(document.body).fontSize, vis: [...document.querySelectorAll("main > section")].filter(s => !s.hidden).map(s => s.id) }));
  await page.keyboard.press("ArrowRight"); await page.waitForTimeout(500);
  const f1 = await page.evaluate(() => [...document.querySelectorAll("main > section")].filter(s => !s.hidden).map(s => s.id));
  await page.screenshot({ path: path.join(qa, `${name}_present.png`) });
  for (let i = 0; i < 8; i++) await page.keyboard.press("ArrowRight");
  const f2 = await page.evaluate(() => [...document.querySelectorAll("main > section")].filter(s => !s.hidden).map(s => s.id));
  await page.keyboard.press("Escape");
  const f3 = await page.evaluate(() => [...document.querySelectorAll("main > section")].filter(s => !s.hidden).length);
  console.log(name, "present:", JSON.stringify([f0, f1, f2, f3]));
  if (f0.vis.length !== 1 || f0.vis[0] !== "overview" || f1[0] !== "findings" || f2.includes("sources") || f3 !== 7) problems.push(`${name}: presentation mode stepping wrong`);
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
