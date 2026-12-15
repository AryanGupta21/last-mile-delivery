import { DATA, esc, fmt, srcBadge, recBadges, vBadge, chartBox, COL } from "./util.js";
import { breakEvenKmPerDay } from "./calc.js";
import { DEFAULTS } from "./sim.js";

export const BANNER = "Scenario model with literature parameters and user assumptions. Not calibrated to Bengaluru order data; results are illustrative.";
const rr = id => { for (const d of ["cost", "sim_params", "context", "adoption", "charging"]) { const r = DATA[d].records.find(x => x.id === id); if (r) return r; } throw new Error("record " + id + " missing"); };
const mid = r => (r.value != null ? r.value : (r.low + r.high) / 2);

// ---------- shared input builder ----------
function inputHtml(p, idp) {
  const tag = p.rec
    ? `${srcBadge(p.rec.source_id)} ${recBadges(p.rec)} ${p.derived ? vBadge("derived") : ""} <span class="geo">${esc(p.rec.geography)} ${esc(p.rec.year)}</span>`
    : `<span class="badge assume">assumption</span>`;
  return `<div class="field" data-key="${p.key}"><label for="${idp}${p.key}">${p.label} <span class="u">${p.unit}</span></label>
    <div class="row"><input type="range" id="${idp}r_${p.key}" min="${p.min}" max="${p.max}" step="${p.step}" value="${p.def}" aria-label="${p.label} slider"><input type="number" id="${idp}${p.key}" min="${p.min}" max="${p.max}" step="${p.step}" value="${p.def}"></div>
    <div class="meta">${tag} <span class="utag" data-tag="${p.key}"></span> ${p.note ? `<span class="note">${p.note}</span>` : ""}</div></div>`;
}
function wire(root, idp, params, state, onChange) {
  for (const p of params) {
    const n = root.querySelector(`#${idp}${p.key}`), r = root.querySelector(`#${idp}r_${p.key}`), t = root.querySelector(`[data-tag="${p.key}"]`);
    const set = v => {
      if (!Number.isFinite(v)) return;
      state[p.key] = v; n.value = v; r.value = v;
      t.innerHTML = v !== p.def ? `<span class="badge user">user assumption</span>` : "";
      onChange();
    };
    n.addEventListener("input", () => set(+n.value));
    r.addEventListener("input", () => set(+r.value));
    p.reset = () => { state[p.key] = p.def; n.value = p.def; r.value = p.def; t.innerHTML = ""; };
  }
}

// ---------- analytic tab ----------
function analyticParams() {
  const c = id => rr(id);
  return {
    "2w": [
      { key: "fuel", label: "Petrol price", unit: "INR/L", min: 80, max: 140, step: 0.1, rec: c("TCO_cost_inputs-0001"), def: c("TCO_cost_inputs-0001").value },
      { key: "kmpl", label: "Petrol 2W fuel economy", unit: "km/L", min: 25, max: 70, step: 1, rec: c("MKT_vehicle_specs-0076"), def: c("MKT_vehicle_specs-0076").value, note: "owner-reported Activa" },
      { key: "baseMaint", label: "Petrol 2W maintenance", unit: "INR/km", min: 0, max: 2, step: 0.01, rec: c("TCO_cost_inputs-0031"), def: c("TCO_cost_inputs-0031").value },
      { key: "basePrice", label: "Petrol 2W purchase price", unit: "INR", min: 40000, max: 150000, step: 500, rec: c("TCO_cost_inputs-0067"), def: c("TCO_cost_inputs-0067").value, note: "Honda Activa 6G, India 2026" },
      { key: "tariff", label: "Electricity tariff", unit: "INR/kWh", min: 2, max: 25, step: 0.1, rec: c("TCO_cost_inputs-0007"), def: c("TCO_cost_inputs-0007").value, note: "BESCOM home tariff" },
      { key: "wh", label: "EV energy use", unit: "Wh/km", min: 15, max: 60, step: 0.1, rec: c("MKT_vehicle_specs-0049"), def: c("MKT_vehicle_specs-0049").value, note: "Chetak figure; delivery loads may differ" },
      { key: "evMaint", label: "e-2W maintenance", unit: "INR/km", min: 0, max: 2, step: 0.01, rec: c("TCO_cost_inputs-0030"), def: c("TCO_cost_inputs-0030").value },
      { key: "evPrice", label: "e-2W purchase price", unit: "INR", min: 50000, max: 250000, step: 500, rec: c("TCO_cost_inputs-0066"), def: c("TCO_cost_inputs-0066").value, note: "TVS iQube, India 2026" },
    ],
    "3w": [
      { key: "fuel", label: "CNG price", unit: "INR/kg", min: 70, max: 130, step: 0.5, rec: c("TCO_cost_inputs-0003"), def: c("TCO_cost_inputs-0003").value },
      { key: "kmpl", label: "CNG 3W fuel economy", unit: "km/kg", min: 20, max: 55, step: 1, rec: c("MKT_vehicle_specs-0085"), def: c("MKT_vehicle_specs-0085").value, note: "owner-reported Ape Xtra" },
      { key: "baseMaint", label: "CNG 3W maintenance", unit: "INR/km", min: 0, max: 2, step: 0.01, rec: c("TCO_cost_inputs-0033"), def: c("TCO_cost_inputs-0033").value },
      { key: "basePrice", label: "CNG 3W purchase price", unit: "INR", min: 150000, max: 450000, step: 1000, rec: c("TCO_cost_inputs-0065"), def: c("TCO_cost_inputs-0065").value },
      { key: "tariff", label: "Electricity tariff", unit: "INR/kWh", min: 2, max: 25, step: 0.1, rec: c("TCO_cost_inputs-0007"), def: c("TCO_cost_inputs-0007").value, note: "BESCOM home tariff" },
      { key: "wh", label: "e-3W energy use", unit: "Wh/km", min: 30, max: 120, step: 1, rec: c("TCO_cost_inputs-0073"), derived: true, def: mid(c("TCO_cost_inputs-0073")) * 10, note: "midpoint of 5.8-6.2 kWh/100 km" },
      { key: "evMaint", label: "e-3W maintenance", unit: "INR/km", min: 0, max: 2, step: 0.01, rec: c("TCO_cost_inputs-0032"), def: c("TCO_cost_inputs-0032").value },
      { key: "evPrice", label: "e-3W purchase price", unit: "INR", min: 200000, max: 500000, step: 1000, rec: c("TCO_cost_inputs-0062"), derived: true, def: mid(c("TCO_cost_inputs-0062")), note: "midpoint of the 3.43-3.49 lakh range" },
    ]
  };
}
const COMMON = [
  { key: "days", label: "Working days per month", unit: "days", min: 15, max: 30, step: 1, rec: null, def: 26, note: "26 is the platform schedule in the data (TCO-040) but is kept here as an assumption" },
  { key: "horizon", label: "Ownership horizon (no resale, no discounting)", unit: "years", min: 1, max: 8, step: 0.5, rec: null, def: 5, note: "spreads the purchase premium evenly" },
  { key: "incentive", label: "Purchase incentive on the EV", unit: "INR", min: 0, max: 60000, step: 500, rec: null, def: 0, note: "PM E-DRIVE for e-2W and L5 e-3W ended 31 Mar 2026 (SUP-012); later schemes not checked" },
  { key: "loss", label: "Charging loss on top of Wh/km", unit: "%", min: 0, max: 25, step: 1, rec: null, def: 0, note: "0 if Wh/km is measured at the wall" },
];
const SURVEY_KM = 98.9;

export function analytic(s) {
  const baseVar = s.fuel / s.kmpl + s.baseMaint;
  const evVar = s.wh / 1000 / (1 - s.loss / 100) * s.tariff + s.evMaint;
  const D = s.days * 12;
  const F = (s.evPrice - s.incentive - s.basePrice) / s.horizon;           // annual EV fixed premium, INR/yr
  const sv = baseVar - evVar;                                               // INR/km saving
  const be = breakEvenKmPerDay(F, D, sv);
  const monthly = (km, price, v) => price / (s.horizon * 12) + km * s.days * v;
  return { baseVar, evVar, F, D, sv, be, baseMonthly: km => monthly(km, s.basePrice, baseVar), evMonthly: km => monthly(km, s.evPrice - s.incentive, evVar) };
}

function buildAnalytic(root) {
  const P = analyticParams();
  let veh = "2w";
  const states = { "2w": {}, "3w": {} };
  for (const v of ["2w", "3w"]) [...P[v], ...COMMON].forEach(p => { states[v][p.key] = p.def; });
  let chart = null, chartVeh = null;
  root.innerHTML = `<div class="calcgrid"><div class="inputs">
    <div class="field"><label for="a_veh">Vehicle class</label><select id="a_veh"><option value="2w">Two-wheeler: petrol vs electric</option><option value="3w">Three-wheeler: CNG vs electric</option></select>
      <div class="meta"><span class="note">A petrol 3W line is not drawn: the data has no purchase price or sourced fuel economy for one.</span></div></div>
    <div id="a_inputs"></div></div>
    <div class="results" id="a_out"></div></div>
    <div class="cardrow"><div><h4>Monthly cost against daily distance</h4>${chartBox("aChart", 340, "Monthly cost against daily distance, fossil versus electric")}</div>
    <div><h4>Price sensitivity of the break-even distance</h4><div id="a_heat"></div></div></div>
    <details class="how"><summary>Equations and limits</summary><div id="a_how"></div></details>`;
  const q = s => root.querySelector(s);
  function mount() {
    const all = [...P[veh].map(x => ({ ...x })), ...COMMON.map(x => ({ ...x }))];
    q("#a_inputs").innerHTML = all.map(p => inputHtml(p, "a_")).join("") + `<button type="button" class="btn small-btn" id="a_reset">Reset to data defaults</button>`;
    wire(q("#a_inputs"), "a_", all, states[veh], render);
    q("#a_reset").addEventListener("click", () => { all.forEach(p => p.reset()); render(); });
    render();
  }
  function render() {
    const s = states[veh], a = analytic(s);
    const lab = veh === "2w" ? "petrol 2W" : "CNG 3W";
    const beTxt = a.be === null ? "none: the electric vehicle does not save per km at these inputs" : a.be === 0 ? "0 (the electric vehicle is cheaper at any distance)" : `${fmt(a.be, 1)} km/day`;
    q("#a_out").innerHTML = `<h4>Break-even distance <span class="badge assume">model result</span></h4>
      <dl class="kv"><dt>Per-km running cost, ${lab}</dt><dd>INR ${fmt(a.baseVar, 2)}</dd>
      <dt>Per-km running cost, electric</dt><dd>INR ${fmt(a.evVar, 2)}</dd>
      <dt>Per-km saving s</dt><dd>INR ${fmt(a.sv, 2)}</dd>
      <dt>Annual purchase premium F</dt><dd>INR ${fmt(a.F)} per year</dd>
      <dt>Working days per year D</dt><dd>${a.D}</dd>
      <dt>Break-even = F / (D x s)</dt><dd><strong>${beTxt}</strong></dd>
      <dt>Compared with survey mean</dt><dd>${a.be === null ? "n/a" : `${fmt(SURVEY_KM, 1)} km/day (Bengaluru riders, IND-072, two-wheelers): ${a.be <= SURVEY_KM ? "above break-even" : "below break-even"}`}</dd></dl>
      <p class="note">Model result under stated assumptions, not a measurement. Purchase price spread evenly over the horizon; no resale value, financing, battery replacement or downtime cost.</p>`;
    const xs = Array.from({ length: 41 }, (_, i) => i * 5);
    const col = veh === "2w" ? COL.petrol : COL.cng;
    const ds = [
      { label: lab, data: xs.map(x => ({ x, y: a.baseMonthly(x) })), borderColor: col, backgroundColor: col, pointRadius: 0, borderWidth: 2 },
      { label: "Electric", data: xs.map(x => ({ x, y: a.evMonthly(x) })), borderColor: COL.ev, backgroundColor: COL.ev, pointRadius: 0, borderWidth: 2 },
    ];
    if (a.be != null && a.be > 0 && a.be <= 200) ds.push({ label: "Break-even", type: "scatter", data: [{ x: a.be, y: a.evMonthly(a.be) }], pointRadius: 7, pointStyle: "rectRot", borderColor: "#000", backgroundColor: "#fff", borderWidth: 2 });
    if (chart && chartVeh === veh) { chart.data.datasets = ds; chart.update("none"); }
    else {
      if (chart) chart.destroy();
      chartVeh = veh;
      chart = new Chart(q("#aChart"), { type: "line", data: { datasets: ds },
        options: { maintainAspectRatio: false, parsing: false, interaction: { mode: "nearest", intersect: false, axis: "x" },
          scales: { x: { type: "linear", min: 0, max: 200, title: { display: true, text: "km per working day" } }, y: { beginAtZero: true, title: { display: true, text: "INR per month" } } },
          plugins: { legend: { position: "bottom" }, tooltip: { callbacks: { label: c => `${c.dataset.label}: INR ${fmt(c.parsed.y)} at ${fmt(c.parsed.x, 0)} km/day` } } } } });
    }
    const fm = [0.8, 0.9, 1, 1.1, 1.2, 1.4], tm = [0.5, 1, 1.5, 2, 3, 4];
    const cells = fm.map(f => tm.map(t => analytic({ ...s, fuel: s.fuel * f, tariff: s.tariff * t }).be));
    const finite = cells.flat().filter(x => x != null && x < 400);
    const maxv = Math.max(1, ...finite);
    const shade = v => v == null ? "#e5e7eb" : `rgba(0,114,178,${0.12 + 0.7 * Math.min(1, v / maxv)})`;
    q("#a_heat").innerHTML = `<table class="heat"><caption class="note">Break-even km/day. Rows: ${veh === "2w" ? "petrol" : "CNG"} price. Columns: electricity tariff. Bold outlined cells are at or below the 98.9 km/day survey mean (two-wheeler riders). "none" = the EV does not save per km.</caption>
      <thead><tr><th scope="col">${veh === "2w" ? "Petrol INR/L" : "CNG INR/kg"} \\ tariff INR/kWh</th>${tm.map(t => `<th scope="col">${fmt(s.tariff * t, 1)}</th>`).join("")}</tr></thead>
      <tbody>${fm.map((f, i) => `<tr><th scope="row">${fmt(s.fuel * f, 1)}${f === 1 ? " (default)" : ""}</th>${cells[i].map(v => `<td style="background:${shade(v)}" ${v != null && v <= SURVEY_KM ? 'class="le"' : ""}>${v == null ? "none" : v === 0 ? "0" : fmt(v, 0)}</td>`).join("")}</tr>`).join("")}</tbody></table>`;
    q("#a_how").innerHTML = `<p>Running cost per km = energy per km + maintenance per km, where energy = fuel price / fuel economy (fossil) or Wh/km / 1000 / (1 - loss) x tariff (EV).
      Annual fixed premium F = (EV price - incentive - fossil price) / horizon. Saving s = fossil cost per km - EV cost per km. Working days per year D = days per month x 12.
      Break-even km/day = F / (D x s) (reports/simulation_methods.md). If s &le; 0 there is no break-even; if F &le; 0 the EV is cheaper at any distance.</p>
      <p>Not modelled: financing, insurance, resale, battery replacement, downtime for charging, public-charger prices and the swap fee. Purchase prices are single list prices from one source; battery degradation and loaded energy use are not measured for Bengaluru delivery.</p>`;
  }
  q("#a_veh").addEventListener("change", e => { veh = e.target.value; mount(); });
  mount();
}

// ---------- queue simulation tab ----------
function simGroups() {
  const c = rr;
  return [
    ["Demand and riders", [
      { key: "riders", label: "Riders served by this store", unit: "riders", min: 1, max: 20, step: 1, def: DEFAULTS.riders, note: "one dark-store zone" },
      { key: "hours", label: "Online hours per rider", unit: "h", min: 4, max: 14, step: 0.1, rec: c("BLR_delivery_operations-0025"), def: DEFAULTS.hours },
      { key: "ordersPerRiderHour", label: "Order arrival rate per rider", unit: "orders/h", min: 0.5, max: 4, step: 0.1, def: DEFAULTS.ordersPerRiderHour, note: "no Bengaluru order data: Poisson arrivals, flat in time" },
      { key: "distKm", label: "Mean one-way delivery distance", unit: "km", min: 0.5, max: 6, step: 0.1, def: DEFAULTS.distKm, note: "drawn from 0.5x to 1.5x of this; promised radius 2-3 km (BLR-038)" },
      { key: "speedKmh", label: "Rider speed", unit: "km/h", min: 8, max: 30, step: 1, def: DEFAULTS.speedKmh, note: "Bengaluru probe speeds 13-30 km/h by hour (BLR-001); constant here" },
      { key: "pickupMin", label: "Pickup service time", unit: "min", min: 1, max: 10, step: 0.5, rec: c("DEM_distribution_parameters-0016"), def: DEFAULTS.pickupMin, note: "USA food-delivery instances, not Bengaluru" },
      { key: "dropoffMin", label: "Drop-off service time", unit: "min", min: 1, max: 10, step: 0.5, rec: c("DEM_distribution_parameters-0017"), def: DEFAULTS.dropoffMin, note: "USA food-delivery instances, not Bengaluru" },
      { key: "deadlineMin", label: "Delivery deadline (order to door)", unit: "min", min: 10, max: 60, step: 1, def: DEFAULTS.deadlineMin, note: "assumption; USA instances use 40 min, Swiggy research 45 min" },
    ]],
    ["Vehicle and battery", [
      { key: "capKwh", label: "Battery capacity", unit: "kWh", min: 1, max: 5, step: 0.1, rec: c("MKT_vehicle_specs-0046"), def: DEFAULTS.capKwh, note: "Bajaj Chetak" },
      { key: "whPerKm", label: "Energy use", unit: "Wh/km", min: 15, max: 60, step: 0.1, rec: c("MKT_vehicle_specs-0049"), def: DEFAULTS.whPerKm, note: "a loaded delivery rider may use more" },
      { key: "reservePct", label: "Reserve a rider will not go below", unit: "%", min: 0, max: 40, step: 1, def: DEFAULTS.reservePct },
      { key: "startSocPct", label: "Highest starting charge", unit: "%", min: 20, max: 100, step: 1, def: DEFAULTS.startSocPct },
      { key: "startSocSpreadPct", label: "Spread of starting charge below that", unit: "%", min: 0, max: 80, step: 1, def: DEFAULTS.startSocSpreadPct, note: "each rider starts uniformly in this band" },
      { key: "chargeEff", label: "Charging efficiency", unit: "fraction", min: 0.7, max: 1, step: 0.01, def: DEFAULTS.chargeEff, note: "assumption" },
    ]],
    ["Plug-in charging", [
      { key: "ports", label: "Charging ports available", unit: "ports", min: 0, max: 12, step: 1, def: DEFAULTS.ports },
      { key: "portKw", label: "Power per port", unit: "kW", min: 0.3, max: 7, step: 0.1, rec: c("CHG_charging_params-0010"), def: DEFAULTS.portKw, note: "Ather portable charger" },
      { key: "plugDetourKm", label: "Distance to the charging point (each way)", unit: "km", min: 0, max: 8, step: 0.1, rec: c("BLR_delivery_operations-0027"), def: DEFAULTS.plugDetourKm },
      { key: "tariff", label: "Electricity tariff", unit: "INR/kWh", min: 2, max: 25, step: 0.1, rec: c("TCO_cost_inputs-0007"), def: DEFAULTS.tariff, note: "BESCOM home tariff" },
    ]],
    ["Battery swap", [
      { key: "bays", label: "Swap bays (one swap at a time each)", unit: "bays", min: 1, max: 6, step: 1, def: DEFAULTS.bays },
      { key: "swapMin", label: "Swap time", unit: "min", min: 0.5, max: 10, step: 0.5, rec: c("CHG_swapping_params-0014"), def: DEFAULTS.swapMin, note: "SUN Mobility, India" },
      { key: "swapStockPacks", label: "Spare packs at the station (charged at start)", unit: "packs", min: 0, max: 20, step: 1, rec: c("CHG_swapping_params-0031"), def: DEFAULTS.swapStockPacks, note: "Bounce swap pod holds 6 batteries" },
      { key: "rechargeSlots", label: "Pack recharge slots", unit: "slots", min: 1, max: 20, step: 1, def: DEFAULTS.rechargeSlots },
      { key: "rechargeKw", label: "Station charger power per pack", unit: "kW", min: 0.3, max: 7, step: 0.1, def: DEFAULTS.rechargeKw },
      { key: "swapDetourKm", label: "Distance to the swap station (each way)", unit: "km", min: 0, max: 8, step: 0.1, rec: c("BLR_delivery_operations-0027"), def: DEFAULTS.swapDetourKm, note: "same survey figure reused; not specific to swap stations" },
      { key: "swapFee", label: "Swap fee", unit: "INR/swap", min: 0, max: 150, step: 1, rec: c("CHG_swapping_params-0034"), def: DEFAULTS.swapFee, note: "Battery Smart e-2W" },
    ]],
    ["Rider economics", [
      { key: "payoutPerOrder", label: "Payout per delivery", unit: "INR", min: 10, max: 40, step: 0.5, rec: c("TCO_rider_economics-0015"), derived: true, def: DEFAULTS.payoutPerOrder, note: "midpoint of the INR 21-25 range" },
    ]],
  ];
}

const MROWS = [
  ["deliveryP50", "Order-to-door time, median", "min", 1], ["deliveryP95", "Order-to-door time, 95th percentile", "min", 1],
  ["missShare", "Orders late or undelivered", "%", 100], ["energyWaitP50", "Wait for a port or pack, median", "min", 1],
  ["energyWaitP95", "Wait for a port or pack, 95th percentile", "min", 1], ["utilisation", "Rider utilisation (busy share of online time)", "%", 100],
  ["ordersPerRiderHour", "Orders per rider-hour", "orders/h", 1], ["netEarningsPerHour", "Net earnings per online hour (payout minus energy cost)", "INR/h", 1],
  ["completed", "Orders completed per replication", "orders", 1],
];

function ciPlugin() {
  return { id: "ciBars", afterDatasetsDraw(chart) {
    const { ctx } = chart; ctx.save(); ctx.strokeStyle = "#111"; ctx.lineWidth = 1.5;
    chart.data.datasets.forEach((ds, di) => { chart.getDatasetMeta(di).data.forEach((bar, i) => { const c = ds.ci?.[i]; if (!c) return;
      const y = chart.scales.y, x = bar.x, w = 5; const y1 = y.getPixelForValue(c.lo), y2 = y.getPixelForValue(c.hi);
      ctx.beginPath(); ctx.moveTo(x, y1); ctx.lineTo(x, y2); ctx.moveTo(x - w, y1); ctx.lineTo(x + w, y1); ctx.moveTo(x - w, y2); ctx.lineTo(x + w, y2); ctx.stroke(); }); });
    ctx.restore(); } };
}

function runInWorker(params, reps, seed, onProgress) {
  return new Promise((resolve, reject) => {
    const fallback = () => import("./sim.js").then(m => { const r = m.runReplications(params, reps, seed); resolve({ summary: r.summary, ordersMean: r.ordersMean, reps, viaWorker: false }); }).catch(reject);
    let w;
    try { w = new Worker("js/sim-worker.js", { type: "module" }); } catch (e) { fallback(); return; }
    w.onmessage = e => { if (e.data.progress != null) onProgress(e.data.progress); if (e.data.done) { w.terminate(); resolve({ ...e.data, viaWorker: true }); } };
    w.onerror = () => { w.terminate(); fallback(); };
    w.postMessage({ params, reps, seed });
  });
}

function buildQueue(root) {
  const groups = simGroups();
  const all = groups.flatMap(g => g[1]);
  const state = {}; all.forEach(p => { state[p.key] = p.def; });
  const missing = (DATA.sim_params.missing || DATA.sim_params.missing_parameters || []);
  root.innerHTML = `<p class="unit">Plug-in charging versus battery swapping for one dark-store zone, on <strong>identical order streams and starting charges</strong> (common random numbers). Each replication draws new random orders; results are means over replications with 95% t-intervals, and the difference is a paired comparison.</p>
    <div class="simgrid"><div class="inputs">${groups.map(([g, ps]) => `<fieldset><legend>${g}</legend>${ps.map(p => inputHtml(p, "q_")).join("")}</fieldset>`).join("")}
    <div class="field"><label for="q_reps">Replications <span class="u">30 to 200</span></label><input type="number" id="q_reps" min="30" max="200" step="1" value="30"> <span class="badge assume">setting</span></div>
    <div class="field"><label for="q_seed">Random seed <span class="u">integer</span></label><input type="number" id="q_seed" min="1" step="1" value="2026"> <span class="badge assume">setting</span><span class="note"> same seed and inputs reproduce the same numbers</span></div>
    <button type="button" class="btn" id="q_run">Run simulation</button> <button type="button" class="btn ghost" id="q_reset">Reset to defaults</button>
    <progress id="q_prog" value="0" max="1" hidden></progress> <span id="q_status" role="status" aria-live="polite"></span></div>
    <div class="results" id="q_out"><p class="note">Choose parameters and run. Nothing is run automatically on load.</p></div></div>
    <details class="how"><summary>Model description, equations and limits</summary><div id="q_how"></div></details>`;
  const q = s => root.querySelector(s);
  wire(root, "q_", all, state, () => {});
  q("#q_reset").addEventListener("click", () => all.forEach(p => p.reset()));
  let charts = [];
  q("#q_run").addEventListener("click", async () => {
    const reps = Math.max(30, Math.min(200, Math.round(+q("#q_reps").value) || 30)); q("#q_reps").value = reps;
    const seed = Math.max(1, Math.round(+q("#q_seed").value) || 1);
    const btn = q("#q_run"); btn.disabled = true; q("#q_prog").hidden = false; q("#q_status").textContent = "Running...";
    try {
      const res = await runInWorker({ ...DEFAULTS, ...state }, reps, seed, f => { q("#q_prog").value = f; });
      showResults(q("#q_out"), res, reps, seed);
      q("#q_status").textContent = `Done: ${reps} replications${res.viaWorker ? " in a Web Worker" : " (worker unavailable, ran on the main thread)"}.`;
      document.body.dataset.simDone = res.viaWorker ? "worker" : "main";
    } catch (e) { q("#q_status").textContent = "Simulation failed: " + e.message; }
    btn.disabled = false; q("#q_prog").hidden = true;
  });
  function showResults(out, res, reps, seed) {
    const S = res.summary;
    const ci = c => `${fmt(c.mean, 2)} <span class="ci">[${fmt(c.lo, 2)}, ${fmt(c.hi, 2)}]</span>`;
    const sc = (c, k) => ({ mean: c.mean * k, lo: c.lo * k, hi: c.hi * k });
    out.innerHTML = `<h4>Results <span class="badge assume">model result under stated assumptions</span></h4>
      <p class="note">${reps} replications, seed ${seed}, about ${fmt(res.ordersMean, 0)} orders per replication. Values are mean [95% interval]. "Plug minus swap" is the paired difference: if its interval excludes 0, the replications agree on the sign.</p>
      <div class="tablewrap"><table class="tbl"><thead><tr><th>Metric</th><th>Unit</th><th>Plug-in</th><th>Swap</th><th>Plug minus swap</th></tr></thead><tbody>
      ${MROWS.map(([m, l, u, k]) => { const s = S[m]; const d = sc(s.diff, k); const sig = d.lo > 0 || d.hi < 0; return `<tr><td>${l}</td><td>${u}</td><td>${ci(sc(s.plug, k))}</td><td>${ci(sc(s.swap, k))}</td><td>${ci(d)} ${sig ? '<span class="badge checked">excludes 0</span>' : '<span class="badge">includes 0</span>'}</td></tr>`; }).join("")}</tbody></table></div>
      <div class="cardrow"><div><h4>Wait for a port or pack (min)</h4>${chartBox("qChartW", 260, "Waiting time at charger or swap station, plug-in versus swap")}</div>
      <div><h4>Net earnings per online hour (INR)</h4>${chartBox("qChartE", 260, "Net earnings per online hour, plug-in versus swap")}</div></div>
      <p class="note">Whiskers are 95% intervals of the mean across replications. They reflect random-order variation only, not uncertainty in the parameters. Order-to-door time includes waiting in the order queue while riders are away charging.</p>`;
    charts.forEach(c => c.destroy()); charts = [];
    const mk = (id, labels, series) => new Chart(out.querySelector("#" + id), { type: "bar", plugins: [ciPlugin()], data: { labels, datasets: series }, options: { maintainAspectRatio: false, scales: { y: { beginAtZero: true } }, plugins: { legend: { position: "bottom" } } } });
    const ds = (label, color, key, ms) => ({ label, backgroundColor: color, data: ms.map(m => S[m][key].mean), ci: ms.map(m => S[m][key]) });
    charts.push(mk("qChartW", ["Median", "95th percentile"], [ds("Plug-in", COL.petrol, "plug", ["energyWaitP50", "energyWaitP95"]), ds("Swap", COL.blue, "swap", ["energyWaitP50", "energyWaitP95"])]));
    charts.push(mk("qChartE", ["Net earnings per online hour"], [ds("Plug-in", COL.petrol, "plug", ["netEarningsPerHour"]), ds("Swap", COL.blue, "swap", ["netEarningsPerHour"])]));
    import("./exports.js").then(m => m.addChartExports());
  }
  q("#q_how").innerHTML = `<h5>What is simulated</h5>
   <p>One zone with N riders. Orders arrive as a Poisson process (exponential gaps) and are served first-come first-served by any idle rider with enough charge. An order with one-way distance d uses 2 x d x Wh/km of energy (out and back), takes pickup + d/v + drop-off to deliver, and the rider is free again after riding back (d/v).
   A rider whose charge would fall below the reserve after the next order goes to charge. <strong>Plug-in:</strong> rides the stated detour to a charging point, queues for one of P ports, charges at port power x efficiency to the target, rides back. Grid energy = battery energy / efficiency, priced at the tariff.
   <strong>Swap:</strong> rides to the station, queues for a bay and a charged spare pack, swaps in S minutes, and the depleted pack is recharged in one of R slots; the swap fee is the energy cost. Packs are conserved: charged stock + packs in vehicles + in swap + recharging + waiting = riders + spare packs, checked at every swap event.</p>
   <h5>Method</h5><p>Event-driven (priority queue ordered by time, ties by creation order) with a seeded PRNG (mulberry32). Replication i uses the seed base+i for the order stream and the starting charges, and both strategies receive exactly those streams (common random numbers), so differences are paired. 95% intervals use Student t with n-1 degrees of freedom. Orders arriving up to the end of the shift are served; the run continues for a 240 min drain period so that no order is silently dropped, and orders still not completed count as undelivered. An order that exceeds the usable battery range cannot be served and is counted separately.</p>
   <h5>Not modelled</h5><p>Time-varying demand, traffic and weather; order batching; riders charging outside the reserve rule; other users queuing at public chargers; charger or pack failures; battery ageing; grid limits; the cost of rider time spent charging beyond lost orders; vehicle purchase cost; partial swaps. Packs are charged to full. All riders share one vehicle model. Parameters marked assumption have no Bengaluru data behind them, and sourced parameters mix India, Bengaluru and USA sources (see badges). Results are sensitive to the order rate, spare-pack stock and port count: try them.</p>
   <h5>Parameters still missing for calibration</h5><ul>${missing.map(m => `<li>${esc(typeof m === "string" ? m : m.parameter + (m.need ? ": " + m.need : ""))}</li>`).join("") || "<li>see DATA_NOTES.md</li>"}</ul>`;
}

export function renderSimulator(el) {
  el.innerHTML = `<h2>5. Scenario simulator <span class="sub">break-even and charging-queue models</span></h2>
    <div class="banner" role="note"><strong>${esc(BANNER)}</strong></div>
    <p class="unit">Tools to explore trade-offs, not forecasts. Every input shows its source badge or an <span class="badge assume">assumption</span> tag; inputs you change are tagged <span class="badge user">user assumption</span>.
    The EV-share sweep (how a rising electric share changes fleet energy and chargers) was <strong>not built</strong>; see the build log.</p>
    <div class="tabs" role="tablist"><button type="button" role="tab" aria-selected="true" id="tab_a" class="tab">Break-even (analytic)</button><button type="button" role="tab" aria-selected="false" id="tab_q" class="tab">Charging queue (simulation)</button></div>
    <div id="pane_a" role="tabpanel"></div><div id="pane_q" role="tabpanel" hidden></div>`;
  buildAnalytic(el.querySelector("#pane_a"));
  buildQueue(el.querySelector("#pane_q"));
  const sel = which => { for (const k of ["a", "q"]) { el.querySelector("#pane_" + k).hidden = k !== which; el.querySelector("#tab_" + k).setAttribute("aria-selected", String(k === which)); } window.dispatchEvent(new Event("resize")); };
  el.querySelector("#tab_a").addEventListener("click", () => sel("a"));
  el.querySelector("#tab_q").addEventListener("click", () => sel("q"));
}
