import test from "node:test";
import assert from "node:assert/strict";
import { scenario, breakEvenKmPerDay, evEnergyKwh, petrolEnergyCost } from "../public/js/calc.js";

const base = { dailyKm: 100, daysPerMonth: 26, earningsMonthly: 27814, gridKgPerKwh: 0.71, incentive: 0,
  baseline: { type: "petrol", kmPer: 50, price: 100, maintPerKm: 0.3, kgCo2PerUnit: 2.27193, purchase: 80000 },
  ev: { whPerKm: 30, tariff: 6, loss: 0, maintPerKm: 0.2, purchase: 120000 } };

test("monthly arithmetic", () => {
  const s = scenario(base);
  assert.equal(s.km, 2600);
  assert.ok(Math.abs(s.baseEnergy - 5200) < 1e-9);       // 2600/50*100
  assert.ok(Math.abs(s.evEnergy - 468) < 1e-9);          // 2600*30/1000*6
  assert.ok(Math.abs(s.savingMonthly - ((5200 + 780) - (468 + 520))) < 1e-9);
  assert.ok(Math.abs(s.co2Base - 2600 / 50 * 2.27193) < 1e-9);
  assert.ok(Math.abs(s.co2Ev - 78 * 0.71) < 1e-9);
});
test("payback and premium", () => {
  const s = scenario(base);
  assert.equal(s.premium, 40000);
  assert.ok(Math.abs(s.payback - 40000 / s.savingMonthly) < 1e-9);
  assert.equal(scenario({ ...base, incentive: 50000 }).payback, 0); // EV not dearer
});
test("no saving means infinite payback", () => {
  const s = scenario({ ...base, ev: { ...base.ev, tariff: 1000 } });
  assert.equal(s.payback, Infinity);
});
test("missing purchase price omits payback", () => {
  const s = scenario({ ...base, baseline: { ...base.baseline, purchase: null } });
  assert.equal(s.payback, null);
});
test("charging loss raises energy", () => {
  assert.ok(Math.abs(evEnergyKwh(100, 30, 0.1) - 3 / 0.9) < 1e-9);
});
test("break-even parity F / (D s)", () => {
  assert.equal(breakEvenKmPerDay(30000, 300, 0.5), 200);
  assert.equal(breakEvenKmPerDay(30000, 300, 0), null);   // no positive crossing
  assert.equal(breakEvenKmPerDay(30000, 300, -1), null);
  assert.equal(breakEvenKmPerDay(0, 300, 1), 0);
  assert.equal(breakEvenKmPerDay(-5000, 300, 0), 0);
});
test("petrol cost helper", () => assert.equal(petrolEnergyCost(100, 50, 100), 200));
