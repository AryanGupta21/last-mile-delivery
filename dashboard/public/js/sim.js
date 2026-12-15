// Discrete-event model of one dark-store zone: riders, Poisson orders, finite plug-in ports versus a swap station with finite packs.
// Pure module (no DOM) so it runs in a Web Worker and in node tests. Times are minutes. Seeded PRNG; common random numbers across strategies.
// "Scenario model with literature parameters and user assumptions. Not calibrated to Bengaluru order data; results are illustrative."

export function mulberry32(seed) {
  let a = seed >>> 0;
  return function () {
    a = (a + 0x6D2B79F5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export const DEFAULTS = {
  riders: 6, hours: 9.2, ordersPerRiderHour: 1.5, distKm: 2.5, speedKmh: 15, pickupMin: 4, dropoffMin: 4, deadlineMin: 30,
  capKwh: 2.5, whPerKm: 28.9, reservePct: 15, startSocPct: 100, startSocSpreadPct: 40, chargeToPct: 100, chargeEff: 0.9,
  ports: 3, portKw: 0.9, plugDetourKm: 2.6,
  bays: 1, swapMin: 2, swapStockPacks: 6, rechargeSlots: 6, rechargeKw: 1.5, swapDetourKm: 2.6,
  payoutPerOrder: 23, tariff: 4.5, swapFee: 50, drainMin: 240
};

// Pre-generate the order stream so both strategies see identical demand (common random numbers).
export function genOrders(p, seed) {
  const ra = mulberry32(seed * 7919 + 11), rd = mulberry32(seed * 104729 + 23), rs = mulberry32(seed * 1299709 + 37);
  const lambdaPerMin = p.riders * p.ordersPerRiderHour / 60;
  const end = p.hours * 60, orders = [];
  if (lambdaPerMin <= 0) return orders;
  let t = 0;
  for (;;) {
    t += -Math.log(1 - ra()) / lambdaPerMin;
    if (t > end) break;
    orders.push({ id: orders.length, t, d: p.distKm * (0.5 + rd()), sp: p.pickupMin * (0.5 + rs()), sd: p.dropoffMin * (0.5 + rs()) });
  }
  return orders;
}

class Heap {
  constructor() { this.a = []; this.n = 0; }
  push(t, ev) { const x = { t, s: this.n++, ev }; const a = this.a; a.push(x); let i = a.length - 1; while (i > 0) { const j = (i - 1) >> 1; if (less(a[i], a[j])) { [a[i], a[j]] = [a[j], a[i]]; i = j; } else break; } }
  pop() { const a = this.a; if (!a.length) return null; const top = a[0], last = a.pop(); if (a.length) { a[0] = last; let i = 0; for (;;) { let l = 2 * i + 1, r = l + 1, m = i; if (l < a.length && less(a[l], a[m])) m = l; if (r < a.length && less(a[r], a[m])) m = r; if (m === i) break; [a[i], a[m]] = [a[m], a[i]]; i = m; } } return top; }
  get size() { return this.a.length; }
}
const less = (x, y) => x.t < y.t || (x.t === y.t && x.s < y.s);

// Starting charge per rider: uniform between (start - spread)% and start%, drawn from the seed so both strategies share it.
export function genStartSoc(p, seed) {
  const r = mulberry32(seed * 15485863 + 5);
  return Array.from({ length: p.riders }, () => p.capKwh * (p.startSocPct - r() * p.startSocSpreadPct) / 100);
}

export function simulate(p, orders, mode, opts = {}) {
  const mean = p.distKm;
  const cap = p.capKwh, reserve = cap * p.reservePct / 100, chargeTo = cap * p.chargeToPct / 100;
  const vMin = p.speedKmh / 60, wh = p.whPerKm / 1000;
  const end = p.hours * 60, hardEnd = end + p.drainMin;
  const trace = opts.trace ? [] : null;
  const heap = new Heap();
  const riders = Array.from({ length: p.riders }, (_, i) => { const e0 = opts.startSoc ? opts.startSoc[i] : cap * p.startSocPct / 100; return { id: i, energy: e0, state: "idle", busy: 0, consumed: 0, added: 0, initial: e0 }; });
  const oq = []; // waiting orders (FIFO)
  const stats = { delivered: [], waits: [], energyWaits: [], failed: 0, gridKwh: 0, swaps: 0, charges: 0, maxPortsInUse: 0, maxBaysInUse: 0, maxQueue: 0, lastBusyEnd: 0, minQueueSeen: 0 };
  // plug-in state
  let portsBusy = 0; const plugQ = [];
  // swap state
  let stock = p.swapStockPacks, baysBusy = 0, inSwap = 0, rechargingN = 0; const swapQ = [], rechargeQ = [];
  const totalPacks = p.riders + p.swapStockPacks;
  const packCheck = () => { if (mode === "swap") { const tot = stock + p.riders + inSwap + rechargingN + rechargeQ.length; if (tot !== totalPacks) throw new Error("pack conservation violated"); } };
  let t = 0;
  const log = (type) => { if (trace) trace.push({ t, type }); };
  const orderEnergy = o => 2 * o.d * wh;
  const meanNeed = 2 * mean * wh;

  function toEnergy(r) {
    r.state = "toEnergy";
    const detour = (mode === "plug" ? p.plugDetourKm : p.swapDetourKm) / vMin;
    heap.push(t + detour, { k: mode === "plug" ? "arrivePlug" : "arriveSwap", r });
  }
  function dispatch() {
    for (;;) {
      if (!oq.length) break;
      const head = oq[0], need = orderEnergy(head);
      const r = riders.find(x => x.state === "idle" && x.energy - need >= reserve - 1e-12);
      if (!r) break;
      oq.shift();
      const wait = t - head.t;
      stats.waits.push(wait);
      r.state = "busy"; r.energy -= need; r.consumed += need;
      const travel = head.d / vMin;
      const delivered = t + head.sp + travel + head.sd;
      const free = delivered + travel;
      r.busy += free - t;
      stats.delivered.push({ id: head.id, arrive: head.t, done: delivered });
      heap.push(free, { k: "free", r });
      log("assign");
    }
    const needNow = oq.length ? orderEnergy(oq[0]) : meanNeed;
    for (const r of riders) if (r.state === "idle" && r.energy - needNow < reserve - 1e-12) toEnergy(r);
  }
  function startPlug() {
    while (plugQ.length && portsBusy < p.ports) {
      const { r, at } = plugQ.shift();
      portsBusy++; stats.maxPortsInUse = Math.max(stats.maxPortsInUse, portsBusy);
      stats.energyWaits.push(t - at);
      const add = Math.max(0, chargeTo - r.energy);
      const dur = add / (p.portKw * p.chargeEff) * 60;
      r.state = "charging";
      heap.push(t + dur, { k: "plugDone", r, add });
      log("plugStart");
    }
  }
  function startSwap() {
    while (swapQ.length && baysBusy < p.bays && stock > 0) {
      const { r, at } = swapQ.shift();
      stock--; baysBusy++; inSwap++; stats.maxBaysInUse = Math.max(stats.maxBaysInUse, baysBusy);
      stats.energyWaits.push(t - at);
      r.state = "swapping";
      heap.push(t + p.swapMin, { k: "swapDone", r });
      log("swapStart"); packCheck();
    }
  }
  function startRecharge() {
    while (rechargeQ.length && rechargingN < p.rechargeSlots) {
      const pk = rechargeQ.shift(); rechargingN++;
      const dur = (cap - pk.e) / (p.rechargeKw * p.chargeEff) * 60;
      stats.gridKwh += (cap - pk.e) / p.chargeEff;
      heap.push(t + dur, { k: "rechargeDone" });
    }
  }

  for (const o of orders) {
    if (orderEnergy(o) > cap - reserve) { stats.failed++; continue; } // can never be served with this battery
    heap.push(o.t, { k: "order", o });
  }
  let lastT = 0;
  for (;;) {
    const x = heap.pop(); if (!x) break;
    if (x.t > hardEnd) break;
    if (x.t < lastT - 1e-9) throw new Error("time went backwards");
    lastT = t = x.t;
    const e = x.ev;
    if (e.k === "order") { oq.push(e.o); stats.maxQueue = Math.max(stats.maxQueue, oq.length); log("order"); dispatch(); }
    else if (e.k === "free") { e.r.state = "idle"; stats.lastBusyEnd = Math.max(stats.lastBusyEnd, t); log("free"); dispatch(); }
    else if (e.k === "arrivePlug") { plugQ.push({ r: e.r, at: t }); e.r.state = "queued"; startPlug(); log("arrivePlug"); }
    else if (e.k === "plugDone") {
      portsBusy--; if (portsBusy < 0) throw new Error("negative ports");
      e.r.energy += e.add; e.r.added += e.add; stats.gridKwh += e.add / p.chargeEff; stats.charges++;
      heap.push(t + p.plugDetourKm / vMin, { k: "free", r: e.r }); e.r.state = "returning";
      startPlug(); log("plugDone");
    }
    else if (e.k === "arriveSwap") { swapQ.push({ r: e.r, at: t }); e.r.state = "queued"; startSwap(); log("arriveSwap"); }
    else if (e.k === "swapDone") {
      baysBusy--; inSwap--; if (baysBusy < 0 || inSwap < 0) throw new Error("negative swap counters");
      const rem = e.r.energy; e.r.added += cap - rem; e.r.energy = cap; stats.swaps++;
      rechargeQ.push({ e: rem });
      heap.push(t + p.swapDetourKm / vMin, { k: "free", r: e.r }); e.r.state = "returning";
      startRecharge(); startSwap(); log("swapDone"); packCheck();
    }
    else if (e.k === "rechargeDone") { rechargingN--; stock++; startRecharge(); startSwap(); log("rechargeDone"); packCheck(); }
    if (oq.length < 0 || plugQ.length < 0) throw new Error("negative queue");
  }
  // metrics
  const doneIds = new Set(stats.delivered.filter(d => d.done <= hardEnd).map(d => d.id));
  const times = stats.delivered.map(d => d.done - d.arrive).sort((a, b) => a - b);
  const totalOrders = orders.length;
  const late = stats.delivered.filter(d => d.done - d.arrive > p.deadlineMin).length;
  const notDone = totalOrders - stats.delivered.length;
  const tEnd = Math.max(end, stats.lastBusyEnd);
  const riderHours = p.riders * tEnd / 60;
  const completed = stats.delivered.length;
  const energyCost = mode === "plug" ? stats.gridKwh * p.tariff : stats.swaps * p.swapFee;
  const q = (a, f) => a.length ? a[Math.min(a.length - 1, Math.floor(f * (a.length - 1) + 0.5))] : 0;
  const ew = stats.energyWaits.slice().sort((a, b) => a - b);
  const consumed = riders.reduce((s, r) => s + r.consumed, 0);
  const out = {
    mode, orders: totalOrders, completed, notCompleted: notDone, unservable: stats.failed,
    deliveryP50: q(times, .5), deliveryP95: q(times, .95),
    missShare: totalOrders ? (late + notDone) / totalOrders : 0,
    energyWaitP50: q(ew, .5), energyWaitP95: q(ew, .95), energyServices: ew.length,
    utilisation: riderHours ? riders.reduce((s, r) => s + r.busy, 0) / 60 / riderHours : 0,
    ordersPerRiderHour: riderHours ? completed / riderHours : 0,
    netEarningsPerHour: riderHours ? (completed * p.payoutPerOrder - energyCost) / riderHours : 0,
    energyCost, consumedKwh: consumed, gridKwh: stats.gridKwh, swaps: stats.swaps, charges: stats.charges,
    maxPortsInUse: stats.maxPortsInUse, maxBaysInUse: stats.maxBaysInUse, maxQueue: stats.maxQueue,
    riders: riders.map(r => ({ initial: r.initial, added: r.added, consumed: r.consumed, final: r.energy })),
    packs: mode === "swap" ? { total: totalPacks, stock, inSwap, recharging: rechargingN, waiting: rechargeQ.length, inVehicles: p.riders } : null
  };
  if (trace) out.trace = trace;
  return out;
}

const T_TABLE = [[1, 12.706], [2, 4.303], [3, 3.182], [4, 2.776], [5, 2.571], [7, 2.365], [10, 2.228], [15, 2.131], [20, 2.086], [25, 2.06], [29, 2.045], [40, 2.021], [60, 2.0], [120, 1.98]];
export function tCrit(df) { if (df >= 120) return 1.96; for (let i = 0; i < T_TABLE.length; i++) if (df <= T_TABLE[i][0]) return T_TABLE[i][1]; return 1.96; }
export function meanCI(xs) {
  const n = xs.length; if (!n) return { mean: 0, lo: 0, hi: 0, n: 0 };
  const m = xs.reduce((s, x) => s + x, 0) / n;
  if (n < 2) return { mean: m, lo: m, hi: m, n };
  const v = xs.reduce((s, x) => s + (x - m) ** 2, 0) / (n - 1);
  const h = tCrit(n - 1) * Math.sqrt(v / n);
  return { mean: m, lo: m - h, hi: m + h, n };
}
export const METRICS = ["deliveryP50", "deliveryP95", "missShare", "energyWaitP50", "energyWaitP95", "utilisation", "ordersPerRiderHour", "netEarningsPerHour", "completed"];

// Replications with common random numbers: the same seed produces the same order stream for both strategies.
export function runReplications(p, reps, baseSeed, onProgress) {
  const res = { plug: [], swap: [], reps };
  for (let i = 0; i < reps; i++) {
    const orders = genOrders(p, baseSeed + i), startSoc = genStartSoc(p, baseSeed + i);
    res.plug.push(simulate(p, orders, "plug", { startSoc }));
    res.swap.push(simulate(p, orders, "swap", { startSoc }));
    if (onProgress) onProgress(i + 1, reps);
  }
  const summary = {};
  for (const m of METRICS) {
    const a = res.plug.map(r => r[m]), b = res.swap.map(r => r[m]);
    summary[m] = { plug: meanCI(a), swap: meanCI(b), diff: meanCI(a.map((x, k) => x - b[k])) };
  }
  res.summary = summary; res.ordersMean = meanCI(res.plug.map(r => r.orders)).mean;
  return res;
}
