import { DATA, byId, esc, fmt, valueText, recBadges, srcBadge, srcLine, vBadge, COL, fuelOf, FUEL_LABEL, recTooltip, card, chartBox, downloadCanvas } from "./util.js";
import { scenario } from "./calc.js";

const isDelivery2w3w = r => r.parameter === "tco_per_km" && !/LCV|SCV|Kangoo|Tata Ace/i.test(r.entity) && r.geography !== "Germany";

function tcoGroups() {
  const all = DATA.cost.records.filter(isDelivery2w3w);
  const main = all.filter(r => /^Bengaluru$|^Karnataka$/.test(r.geography));
  const restAll = all.filter(r => !main.includes(r));
  // Condense comparators: one row per geography, year, fuel and vehicle class (prefer rows with a published range, then national averages).
  const cls = r => /3W|rickshaw|auto/i.test(r.entity) ? "3W" : /2W|scooter|motorcycle|bike|Activa|Ather|Okinawa/i.test(r.entity) ? "2W" : "other";
  const score = r => (r.low != null && r.high != null && r.low !== r.high ? 2 : 0) + (/average|national/i.test(r.entity) ? 1 : 0);
  const best = new Map();
  for (const r of restAll) { const k = [r.geography, r.year, fuelOf(r.entity), cls(r)].join("|"); if (!best.has(k) || score(r) > score(best.get(k))) best.set(k, r); }
  const rest = restAll.filter(r => [...best.values()].includes(r));
  return { main, rest, all, omitted: restAll.length - rest.length };
}
function label(r) {
  const cls = /4W/.test(r.entity) ? " [4-wheeler]" : "";
  const geo = r.geography.replace(/ \(blog about Delhi; scope not stated\)/, " (scope unclear)");
  return `${geo} ${r.year} · ${r.entity.replace(/ - last-mile delivery| \(ICCT estimate\)/, "")}${cls}`;
}
const whisker = {
  id: "whisker",
  afterDatasetsDraw(chart) {
    const { ctx, scales: { x } } = chart;
    const ds = chart.data.datasets[0];
    chart.getDatasetMeta(0).data.forEach((bar, i) => {
      const r = ds.recs[i];
      if (r.low == null || r.high == null || r.low === r.high) return;
      ctx.save(); ctx.strokeStyle = "#111"; ctx.lineWidth = 1.5;
      const y = bar.y, x1 = x.getPixelForValue(r.low), x2 = x.getPixelForValue(r.high);
      ctx.beginPath(); ctx.moveTo(x1, y); ctx.lineTo(x2, y); ctx.moveTo(x1, y - 5); ctx.lineTo(x1, y + 5); ctx.moveTo(x2, y - 5); ctx.lineTo(x2, y + 5); ctx.stroke(); ctx.restore();
    });
  }
};
function tcoChart(canvasId, recs) {
  const sorted = [...recs].sort((a, b) => (a.year === b.year ? a.value - b.value : String(a.year).localeCompare(String(b.year))) || a.entity.localeCompare(b.entity));
  return new Chart(document.getElementById(canvasId), {
    type: "bar",
    plugins: [whisker],
    data: {
      labels: sorted.map(label),
      datasets: [{ label: "TCO per km", data: sorted.map(r => r.value), recs: sorted, backgroundColor: sorted.map(r => COL[fuelOf(r.entity)]), borderWidth: 0 }]
    },
    options: {
      indexAxis: "y", responsive: true,
      plugins: {
        legend: { display: false },
        tooltip: { callbacks: { title: i => sorted[i[0].dataIndex].entity, label: c => recTooltip(sorted[c.dataIndex]) } }
      },
      scales: {
        x: { beginAtZero: true, title: { display: true, text: "INR per km (as published; each study has its own base year and assumptions)" } },
        y: { ticks: { autoSkip: false, font: { size: 11 }, callback(v) { const l = this.getLabelForValue(v); const m = window.innerWidth < 600 ? 32 : 46; return l.length > m ? l.slice(0, m - 2) + "..." : l; } } }
      }
    }
  });
}
function legendHtml() {
  return `<p class="legend">` + ["petrol", "cng", "diesel", "ev"].map(k => `<span><i style="background:${COL[k]}"></i>${FUEL_LABEL[k]}</span>`).join("") + `</p>`;
}

// ---------- calculator ----------
function mk() {
  const rec = id => byId("cost", id);
  const val = id => rec(id).value;
  return {
    petrolPrice: rec("TCO_cost_inputs-0001"),
    cngPrice: rec("TCO_cost_inputs-0003"),
    homeTariff: rec("TCO_cost_inputs-0007"),
    acTariff: rec("CHG_tariffs-0017"),
    dcTariff: rec("CHG_tariffs-0016"),
    swapTariff: rec("TCO_cost_inputs-0013"),
    whE2w: rec("MKT_vehicle_specs-0049"),
    kmplPetrol: rec("MKT_vehicle_specs-0076"),
    petrolCo2: rec("CHG_combustion-0001"),
    grid: rec("CHG_emission_factors-0001"),
    maintE2w: rec("TCO_cost_inputs-0030"), maintP2w: rec("TCO_cost_inputs-0031"),
    maintE3w: rec("TCO_cost_inputs-0032"), maintCng3w: rec("TCO_cost_inputs-0033"),
    priceIq: rec("TCO_cost_inputs-0066"), priceAct: rec("TCO_cost_inputs-0067"),
    price3wEv: rec("TCO_cost_inputs-0062"), price3wCng: rec("TCO_cost_inputs-0065"),
    earn: rec("TCO_rider_economics-0001"),
    km: rec("TCO_rider_economics-0009"),
    dist: byId("adoption", "IND_rider_survey_findings-0027"),
    wh3w: rec("TCO_cost_inputs-0073"),
    cngKmKg: rec("MKT_vehicle_specs-0085")
  };
}

export function renderCost(el) {
  const g = tcoGroups();
  const R = mk();
  const mainSrc = srcLine(g.main), restSrc = srcLine(g.rest);
  el.innerHTML = `
  <h2>1. Cost analysis <span class="unit-tag">operations and mode choice (Unit III)</span></h2>
  <p class="lede">What does it cost per km to run an electric versus a petrol, CNG or diesel delivery vehicle? Published studies answer this for different
  cities, years, vehicle classes and assumptions, so bars below are <strong>not like-for-like</strong>. The main comparison uses the only rows
  labelled Bengaluru or Karnataka. The Bengaluru study (TERI, 2020) covers <strong>4-wheeler</strong> goods vehicles, not two- or three-wheelers.</p>
  <div class="grid2">
  ${card("Published TCO per km: Bengaluru and Karnataka", "INR per km, total cost of ownership, as published", chartBox("tcoMain", 280, "Bar chart of published TCO per km for Bengaluru and Karnataka rows") + legendHtml(), mainSrc + `<p class="caveat">TERI 2020 is a net-present-value 7-year model of 4-wheeler goods vehicles (71 km/day), Karnataka 2024 is a business-as-usual 2W scenario (TCO-005). Different vehicle classes and years: compare the direction of the electric vs fossil gap within each study, not bar heights across studies.</p>`)}
  ${card("Comparator studies (not Bengaluru)", "INR per km, labelled by geography and year", chartBox("tcoRest", Math.max(260, g.rest.length * 24 + 90), "Bar chart of published TCO per km for comparator studies in Delhi, Hyderabad, India and other places") + legendHtml(), restSrc + `<p class="caveat">Delhi 2021 uses 115 km/day over five years (ICCT, TCO-010); CEEW national values are 2024 averages for passenger plus goods 3W; Hyderabad 2025 and Telangana rural 2025 are aggregator or rural scenarios. Whiskers show published low-high ranges where given. To keep the chart readable it shows one row per place, year, fuel and vehicle class (${g.omitted} further comparator rows are in the data table at the bottom of the page).</p>`)}
  </div>
  <div class="calc card" id="calc"></div>`;
  tcoChart("tcoMain", g.main);
  tcoChart("tcoRest", g.rest);
  buildCalc(el.querySelector("#calc"), R);
  el.querySelectorAll("canvas").forEach(c => c.dataset.exportName = c.id);
}

function buildCalc(root, R) {
  const tariffOpts = [
    ["home", "Home charging, BESCOM domestic tariff", R.homeTariff.value, R.homeTariff],
    ["ac", "Public AC point, Bengaluru median", R.acTariff.value, R.acTariff],
    ["dc", "Public DC charger, Bengaluru median", R.dcTariff.value, R.dcTariff],
    ["swap", "Battery swap (SUN Mobility, India 2024, incl. GST)", R.swapTariff.value, R.swapTariff],
  ];
  const state = {
    veh: "2w", dailyKm: Math.round(R.dist.value), days: 26, petrol: R.petrolPrice.value, tariffKey: "home", tariff: R.homeTariff.value,
    wh: R.whE2w.value, kmpl: R.kmplPetrol.value, cng: R.cngPrice.value, cngKmKg: R.cngKmKg.value, petrol3wKmpl: 20, wh3w: 60, loss: 0, earn: R.earn.value, incentive: 0, baseline3: "cng"
  };
  const defaults = JSON.parse(JSON.stringify(state));
  const defRec = {
    dailyKm: R.dist, days: R.km, petrol: R.petrolPrice, wh: R.whE2w, kmpl: R.kmplPetrol, cng: R.cngPrice, earn: R.earn
  };
  const f = (key, label, unit, min, max, step, rec, note) => `
    <div class="field" data-key="${key}">
      <label for="in_${key}">${label} <span class="u">${unit}</span></label>
      <div class="row"><input type="range" id="in_${key}" min="${min}" max="${max}" step="${step}" value="${state[key]}"><input type="number" id="n_${key}" min="${min}" max="${max}" step="${step}" value="${state[key]}" aria-label="${label} value"></div>
      <div class="meta">${rec ? `Default from data: ${srcBadge(rec.source_id)} ${recBadges(rec)} <span class="geo">${esc(rec.geography)} ${esc(rec.year)}</span>` : `<span class="badge assume">assumption</span>`} <span class="utag" data-tag="${key}"></span> ${note ? `<span class="note">${note}</span>` : ""}</div>
    </div>`;
  root.innerHTML = `
  <h3>Cost calculator</h3>
  <p class="unit">Monthly running cost, annual saving, CO2, share of earnings and payback. <strong>Model result under stated assumptions, not a measurement.</strong></p>
  <div class="calcgrid">
    <div class="inputs">
      <div class="field"><label for="veh">Vehicle type</label>
        <select id="veh"><option value="2w">Two-wheeler delivery: e-2W vs petrol 2W</option><option value="3w">Three-wheeler goods: e-3W vs CNG or petrol 3W</option></select></div>
      ${f("dailyKm", "Daily distance", "km/day", 20, 160, 1, R.dist, "mean of 350 Bengaluru riders (IND-072)")}
      ${f("days", "Working days per month", "days", 15, 30, 1, R.km, "platform-stated schedule, 26 days")}
      ${f("petrol", "Petrol price", "INR/L", 80, 140, 0.1, R.petrolPrice, "Bengaluru, 15 Dec 2026")}
      <div class="field"><label for="tariff">Electricity or swap tariff source</label><select id="tariff">${tariffOpts.map(o => `<option value="${o[0]}">${o[1]}: INR ${o[2]}/kWh</option>`).join("")}</select>
        <div class="row"><input type="number" id="n_tariff" min="2" max="60" step="0.1" value="${state.tariff}" aria-label="tariff INR per kWh"></div>
        <div class="meta"><span id="tariffMeta"></span> <span class="utag" data-tag="tariff"></span></div></div>
      ${f("wh", "EV energy use", "Wh/km", 15, 90, 0.5, R.whE2w, "e-2W: Bajaj Chetak figure; delivery loads may differ")}
      ${f("kmpl", "Petrol 2W fuel economy", "km/L", 25, 70, 1, R.kmplPetrol, "owner-reported Activa; claim is 59.5")}
      <div id="only3w">
      ${f("cng", "CNG price", "INR/kg", 70, 120, 0.5, R.cngPrice, "two Bengaluru rows conflict (99 and 88.95); 99 used")}
      ${f("cngKmKg", "CNG 3W fuel economy", "km/kg", 15, 50, 1, R.cngKmKg, "owner-reported 38 km/kg in Rajasthan (MKT-070); claims 22-45")}
      ${f("petrol3wKmpl", "Petrol 3W fuel economy", "km/L", 10, 35, 1, null, "no sourced value in the data: user assumption")}
      ${f("wh3w", "e-3W energy use", "Wh/km", 40, 120, 1, null, "range 58-62 for passenger e-3W (TCO-007); not goods, not Bengaluru")}
      </div>
      ${f("loss", "Charging loss on top of Wh/km", "%", 0, 25, 1, null, "converter efficiency above 90% (CHG-077): set 0 if Wh/km is at the wall")}
      ${f("earn", "Monthly gross rider earnings", "INR/month", 10000, 50000, 100, R.earn, "India full-time riders 2024; Bengaluru net by group in IND-072")}
      ${f("incentive", "Purchase incentive applied", "INR", 0, 60000, 500, null, "PM E-DRIVE e-2W/e-3W(L5) ended 31 Mar 2026 (SUP-012): default 0")}
      <button type="button" id="reset" class="btn">Reset to data defaults</button>
    </div>
    <div class="outputs" aria-live="polite">
      <div id="results"></div>
      <details class="how"><summary>How this is calculated</summary><div id="how"></div></details>
    </div>
  </div>`;

  const $ = id => root.querySelector("#" + id);
  const tagFor = (key) => {
    const el = root.querySelector(`[data-tag="${key}"]`); if (!el) return;
    el.innerHTML = state[key] !== defaults[key] ? `<span class="badge user">user assumption</span>` : "";
  };
  function sync(key, v) { state[key] = +v; $("in_" + key).value = v; $("n_" + key).value = v; tagFor(key); update(); }
  Object.keys(state).forEach(k => {
    const r = $("in_" + k), n = $("n_" + k);
    if (!r) return;
    r.addEventListener("input", () => sync(k, r.value));
    n.addEventListener("input", () => { if (n.value !== "") sync(k, n.value); });
  });
  $("veh").addEventListener("change", () => { state.veh = $("veh").value; update(); });
  $("tariff").addEventListener("change", () => {
    state.tariffKey = $("tariff").value;
    const o = tariffOpts.find(x => x[0] === state.tariffKey);
    state.tariff = o[2]; $("n_tariff").value = o[2]; defaults.tariff = o[2]; tagFor("tariff"); update();
  });
  $("n_tariff").addEventListener("input", () => { state.tariff = +$("n_tariff").value; const o = tariffOpts.find(x => x[0] === state.tariffKey); const el = root.querySelector('[data-tag="tariff"]'); el.innerHTML = state.tariff !== o[2] ? `<span class="badge user">user assumption</span>` : ""; update(); });
  $("reset").addEventListener("click", () => { Object.assign(state, JSON.parse(JSON.stringify(defaults))); state.tariffKey = "home"; state.tariff = R.homeTariff.value; Object.keys(state).forEach(k => { const r = $("in_" + k); if (r) { r.value = state[k]; $("n_" + k).value = state[k]; tagFor(k); } }); $("tariff").value = "home"; $("n_tariff").value = state.tariff; root.querySelector('[data-tag="tariff"]').innerHTML = ""; update(); });

  function update() {
    const is3 = state.veh === "3w";
    $("only3w").style.display = is3 ? "" : "none";
    const fieldKmpl = root.querySelector('[data-key="kmpl"]'); fieldKmpl.style.display = is3 ? "none" : "";
    const o = tariffOpts.find(x => x[0] === state.tariffKey);
    $("tariffMeta").innerHTML = `Default: ${srcBadge(o[3].source_id)} ${recBadges(o[3])} <span class="geo">${esc(o[3].geography)} ${esc(o[3].year)}</span>`;
    const gridKg = R.grid.value; // t/MWh == kg/kWh
    const common = { dailyKm: state.dailyKm, daysPerMonth: state.days, earningsMonthly: state.earn, gridKgPerKwh: gridKg, incentive: state.incentive };
    const res = [];
    if (!is3) {
      res.push({ name: "e-2W vs petrol 2W", s: scenario({ ...common,
        baseline: { type: "petrol", kmPer: state.kmpl, price: state.petrol, maintPerKm: R.maintP2w.value, kgCo2PerUnit: R.petrolCo2.value, purchase: R.priceAct.value },
        ev: { whPerKm: state.wh, tariff: state.tariff, loss: state.loss / 100, maintPerKm: R.maintE2w.value, purchase: R.priceIq.value } }),
        notes: `Purchase prices: TVS iQube INR ${fmt(R.priceIq.value)} vs Honda Activa 6G INR ${fmt(R.priceAct.value)} (India 2026, ${srcBadge(R.priceIq.source_id)} ${vBadge(R.priceIq.verification)}).` });
    } else {
      const ev3 = { whPerKm: state.wh3w, tariff: state.tariff, loss: state.loss / 100, maintPerKm: R.maintE3w.value };
      res.push({ name: "e-3W vs CNG 3W", s: scenario({ ...common,
        baseline: { type: "cng", kmPer: state.cngKmKg, price: state.cng, maintPerKm: R.maintCng3w.value, kgCo2PerUnit: null, purchase: R.price3wCng.value },
        ev: { ...ev3, purchase: R.price3wEv.low } }),
        notes: `Purchase prices: e-3W cargo INR ${fmt(R.price3wEv.low)}-${fmt(R.price3wEv.high)} (Piaggio Ape E-Xtra FX Max, India 2026; low end used) vs CNG Ape Xtra INR ${fmt(R.price3wCng.value)} (Bengaluru 2026); ${srcBadge(R.price3wCng.source_id)}. No CO2 factor for CNG is sourced in the data, so CNG CO2 is not shown.` });
      res.push({ name: "e-3W vs petrol 3W", s: scenario({ ...common,
        baseline: { type: "petrol", kmPer: state.petrol3wKmpl, price: state.petrol, maintPerKm: R.maintCng3w.value, kgCo2PerUnit: R.petrolCo2.value, purchase: null },
        ev: { ...ev3, purchase: null } }),
        notes: `Petrol 3W fuel economy is a user assumption (no sourced value) and its maintenance cost reuses the CNG 3W figure (assumption). No petrol 3W purchase price is in the data, so payback is omitted.` });
    }
    $("results").innerHTML = res.map(r => {
      const s = r.s;
      return `<section class="resblock"><h4>${r.name}</h4>
      <table class="res"><tbody>
      <tr><th>Monthly distance</th><td>${fmt(s.km)} km</td></tr>
      <tr><th>Running cost per month: fossil</th><td>INR ${fmt(s.baseMonthly, 0)} <small>(energy ${fmt(s.baseEnergy, 0)} + maintenance ${fmt(s.baseMaint, 0)})</small></td></tr>
      <tr><th>Running cost per month: electric</th><td>INR ${fmt(s.evMonthly, 0)} <small>(energy ${fmt(s.evEnergy, 0)} + maintenance ${fmt(s.evMaint, 0)})</small></td></tr>
      <tr class="hl"><th>Annual EV saving</th><td>INR ${fmt(s.savingAnnual, 0)} ${s.savingAnnual < 0 ? "<small>(EV costs more to run under these inputs)</small>" : ""}</td></tr>
      <tr><th>Running cost as share of gross earnings</th><td>fossil ${fmt(s.baseShare * 100, 1)}% &rarr; electric ${fmt(s.evShare * 100, 1)}%</td></tr>
      <tr><th>Monthly CO2 (tailpipe vs grid-average electricity)</th><td>${s.co2Base != null ? `petrol ${fmt(s.co2Base, 0)} kg &rarr; EV ${fmt(s.co2Ev, 0)} kg (saving ${fmt(s.co2Saving, 0)} kg)` : `EV ${fmt(s.co2Ev, 0)} kg; fossil CO2 not shown (no sourced factor)`}</td></tr>
      <tr><th>Simple payback on purchase premium</th><td>${s.payback == null ? "omitted: no sourced purchase price for this baseline" : (s.premium <= 0 ? "EV is not dearer to buy under these inputs" : (isFinite(s.payback) ? `${fmt(s.payback, 1)} months (premium INR ${fmt(s.premium, 0)})` : "never: no running-cost saving"))}</td></tr>
      </tbody></table><p class="small">${r.notes}</p></section>`;
    }).join("");
    $("how").innerHTML = `<ul>
    <li>Distance per month = daily km x working days.</li>
    <li>Petrol or CNG energy cost = km / (km per litre or kg) x price. EV energy cost = km x Wh/km / 1000 / (1 - charging loss) x tariff.</li>
    <li>Maintenance per km: e-2W 0.22, petrol 2W 0.31, e-3W 0.42, CNG 3W 0.64 INR/km (CEEW national averages, India 2024, ${srcBadge("TCO-009")}). Insurance, financing, battery replacement and resale are <strong>not</strong> included, so this is running cost, not TCO.</li>
    <li>CO2: petrol 2.27193 kg per litre (${srcBadge("CHG-076")}, a 2015 value) and Indian grid average 0.710 kg per kWh (CEA FY2024-25, ${srcBadge("CHG-002")}). A grid average is not a marginal factor and excludes vehicle manufacture.</li>
    <li>Payback = (EV price - baseline price - incentive) / monthly running saving. Ignores financing, battery replacement and resale. Prices are India-wide ex-showroom unless stated.</li>
    <li>Earnings share uses gross monthly earnings (input) as the denominator.</li>
    <li>Values you change are tagged <em>user assumption</em>. Defaults trace to the badges beside each input.</li></ul>`;
  }
  update();
}
