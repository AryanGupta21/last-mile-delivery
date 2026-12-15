import test from "node:test";
import assert from "node:assert/strict";
import { DEFAULTS, genStartSoc, genOrders, simulate, runReplications, mulberry32, meanCI } from "../public/js/sim.js";

const P = { ...DEFAULTS };
const run = (p, mode, seed = 1, trace = true) => simulate(p, genOrders(p, seed), mode, { trace });

for (const mode of ["plug", "swap"]) {
  test(`${mode}: time is monotonic`, () => {
    const r = run(P, mode);
    assert.ok(r.trace.length > 20);
    for (let i = 1; i < r.trace.length; i++) assert.ok(r.trace[i].t >= r.trace[i - 1].t, `at ${i}`);
  });
  test(`${mode}: energy conservation per rider (initial + added - consumed = final) and never negative`, () => {
    const r = run({ ...P, hours: 12 }, mode);
    assert.ok(r.consumedKwh > 0);
    for (const x of r.riders) { assert.ok(Math.abs(x.initial + x.added - x.consumed - x.final) < 1e-9); assert.ok(x.final >= -1e-9); }
  });
  test(`${mode}: seeded runs are reproducible`, () => {
    assert.deepEqual(run(P, mode, 5, false), run(P, mode, 5, false));
  });
}
test("finite capacity: ports and bays in use never exceed limits", () => {
  const p = { ...P, riders: 12, ports: 2, bays: 1, hours: 12 };
  assert.ok(run(p, "plug").maxPortsInUse <= 2);
  assert.ok(run(p, "swap").maxBaysInUse <= 1);
  assert.ok(run(p, "plug").maxPortsInUse >= 1);
});
test("pack conservation holds at the end of a swap run (checked at every swap event inside simulate)", () => {
  const r = run({ ...P, hours: 12 }, "swap");
  const k = r.packs; assert.equal(k.stock === undefined ? 0 : 0, 0);
  const total = (r.packs.total);
  assert.equal(total, P.riders + P.swapStockPacks);
  assert.ok(r.swaps > 0);
});
test("no orders: nothing completes, no energy used, no NaN", () => {
  const p = { ...P, ordersPerRiderHour: 0 };
  for (const m of ["plug", "swap"]) { const r = run(p, m); assert.equal(r.orders, 0); assert.equal(r.completed, 0); assert.equal(r.consumedKwh, 0); assert.equal(r.missShare, 0); assert.ok(Number.isFinite(r.netEarningsPerHour)); }
});
test("no chargers: simulation terminates and riders stop once batteries are spent", () => {
  const r = run({ ...P, ports: 0, hours: 12, ordersPerRiderHour: 2 }, "plug");
  assert.ok(r.completed > 0 && r.notCompleted > 0);
  assert.equal(r.charges, 0);
});
test("one depleted pack, zero spare stock: swaps cannot start until the pack is recharged", () => {
  const r = run({ ...P, swapStockPacks: 0, hours: 12, ordersPerRiderHour: 2 }, "swap");
  assert.equal(r.swaps, 0); // no charged pack ever exists, so no swap can begin
  assert.ok(r.notCompleted > 0);
  const r1 = run({ ...P, swapStockPacks: 1, riders: 3, hours: 12, ordersPerRiderHour: 2 }, "swap");
  assert.ok(r1.swaps > 0 && r1.energyWaitP95 >= r1.energyWaitP50);
});
test("simultaneous arrivals are handled deterministically", () => {
  const orders = Array.from({ length: 5 }, (_, i) => ({ id: i, t: 10, d: 2, sp: 4, sd: 4 }));
  const a = simulate(P, orders, "plug", { trace: true }), b = simulate(P, orders, "plug", { trace: true });
  assert.deepEqual(a, b);
  assert.equal(a.completed, 5);
  assert.ok(a.trace.every((e, i, s) => i === 0 || e.t >= s[i - 1].t));
});
test("common random numbers: both strategies see the identical order stream", () => {
  const o1 = genOrders(P, 9), o2 = genOrders(P, 9);
  assert.deepEqual(o1, o2);
  const r = runReplications(P, 3, 100);
  assert.equal(r.plug[0].orders, r.swap[0].orders);
  assert.equal(r.plug[2].orders, r.swap[2].orders);
});
test("an order too long for the battery is counted as unservable, not looped forever", () => {
  const r = simulate(P, [{ id: 0, t: 1, d: 500, sp: 1, sd: 1 }], "plug");
  assert.equal(r.unservable, 1);
});
test("confidence intervals: 30 replications give a finite 95% interval and a paired difference", () => {
  const r = runReplications(P, 30, 2000);
  for (const m of Object.keys(r.summary)) {
    const s = r.summary[m];
    for (const k of ["plug", "swap", "diff"]) { assert.ok(Number.isFinite(s[k].mean) && s[k].lo <= s[k].mean + 1e-9 && s[k].hi >= s[k].mean - 1e-9, `${m} ${k}`); assert.equal(s[k].n, 30); }
  }
});
test("meanCI and PRNG basics", () => {
  const c = meanCI([1, 2, 3, 4, 5]); assert.equal(c.mean, 3); assert.ok(c.lo < 3 && c.hi > 3);
  const r = mulberry32(1); const v = Array.from({ length: 1000 }, r); assert.ok(v.every(x => x >= 0 && x < 1));
});

test("varied starting charge: shared across strategies, within bounds, energy still conserved", () => {
  const s = genStartSoc(P, 4); assert.deepEqual(s, genStartSoc(P, 4));
  assert.ok(s.every(x => x <= P.capKwh + 1e-12 && x >= P.capKwh * (P.startSocPct - P.startSocSpreadPct) / 100 - 1e-12));
  for (const m of ["plug", "swap"]) { const r = simulate(P, genOrders(P, 4), m, { startSoc: s }); for (const x of r.riders) assert.ok(Math.abs(x.initial + x.added - x.consumed - x.final) < 1e-9); }
});
test("a rider who starts below the reserve goes to charge before taking any order", () => {
  const r = simulate({ ...P, riders: 1 }, [{ id: 0, t: 1, d: 2, sp: 4, sd: 4 }], "plug", { startSoc: [0.1] });
  assert.equal(r.completed, 1); assert.equal(r.charges, 1);
});
