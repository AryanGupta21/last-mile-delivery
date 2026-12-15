import { loadAll, DATA, SRC, srcBadge, recBadges, byId, fmt, esc, chartDefaults, vBadge } from "./util.js";
import { renderCost } from "./cost.js";
import { renderCharging, stationRows } from "./charging.js";
import { renderAdoption } from "./adoption.js";
import { renderContext } from "./context.js";
import { renderSimulator } from "./sim-ui.js";
import { renderSources } from "./sources.js";
import { renderFindings } from "./findings.js";
import { initPresentation } from "./present.js";
import { addChartExports } from "./exports.js";

function overview(el) {
  const pet = byId("cost", "TCO_cost_inputs-0001");
  const reg = DATA.charging.records.find(r => r.parameter === "ev_registrations_monthly" && /Bengaluru, all EVs/.test(r.entity));
  const dist = byId("adoption", "IND_rider_survey_findings-0027");
  const lost = byId("adoption", "IND_rider_survey_findings-0029");
  const fuelSpend = byId("adoption", "IND_rider_survey_findings-0023"), netP = byId("adoption", "IND_rider_survey_findings-0020");
  const st = stationRows().filter(r => r.geography === "Bengaluru" && r.value != null && !/functional|BESCOM|available/i.test(r.parameter + r.entity));
  const lo = st.reduce((a, b) => (a.value <= b.value ? a : b)), hi = st.reduce((a, b) => (a.value >= b.value ? a : b));
  const tile = (big, small, recs, derived) => `<div class="tile"><div class="big">${big}</div><div class="small">${small}</div><div class="badges">${[...new Set(recs.map(r => r.source_id))].map(srcBadge).join(" ")} ${recs.map(r => vBadge(r.verification)).filter((v, i, a) => a.indexOf(v) === i).join(" ")} ${derived ? vBadge("derived") : ""}</div></div>`;
  el.innerHTML = `
  <h1>EV-Based Last-Mile Delivery in Bengaluru: a secondary-data analysis</h1>
  <p class="course">Freight Transportation Systems and Logistics (CV375TGH): experiential-learning project. Data as of 15 December 2026.</p>
  <p class="lede">Delivery riders in a 2026 Bengaluru survey average about ${fmt(dist.value)} km a day; the petrol riders in that sample report spending INR ${fmt(fuelSpend.value)} a month on fuel against INR ${fmt(netP.value)} in net monthly earnings.
  Electric two- and three-wheelers can cut running cost and tailpipe emissions, but only if riders can charge or swap without losing delivery time, and the public evidence on charging access, costs and adoption is thin, dated or in conflict.
  This page assembles the published secondary data for Bengaluru, shows where it disagrees, and lets you test cost and charging scenarios. It contains <strong>no primary or synthetic data</strong>.</p>
  <div class="tiles">
    ${tile(`INR ${fmt(pet.value)}/L`, "Petrol price in Bengaluru, 15 Dec 2026", [pet])}
    ${tile(fmt(dist.value) + " km/day", "Mean daily distance of 350 surveyed Bengaluru delivery riders (2026 quota sample)", [dist])}
    ${tile(fmt(lost.value) + " min/day", "Time EV riders report losing to charging or swapping (same sample)", [lost])}
    ${tile(fmt(reg.value), "EVs registered in Bengaluru in August 2026 (17.5% of new registrations)", [reg])}
    ${tile(`${fmt(lo.value)} to ${fmt(hi.value)}+`, "Range of citywide Bengaluru public charging counts across sources (stations, chargers or points; 2023-2026)", [lo, hi], true)}
  </div>`;
}

async function boot() {
  try {
    await loadAll();
    chartDefaults(Chart);
    const lim = await fetch("data/limitations.json").then(r => r.json());
    const limHtml = Object.entries(lim.sections).map(([k, v]) => `<h4>${esc(k)}</h4><ul>${v.map(x => `<li>${esc(x).replace(/`([^`]+)`/g, "<code>$1</code>")}</li>`).join("")}</ul>`).join("") +
      `<h4>Issues to keep in mind</h4><ul><li>Station counts disagree because definitions and dates differ.</li><li>Rows flagged <em>derived</em> are midpoints or divisions, not observations.</li><li>Swiggy annual-distance figures conflict (24 vs 1.24 billion km) and are excluded.</li><li>The CEA grid factor for FY2025-26 is pending recheck; FY2024-25 (0.710 t/MWh) is used.</li><li>The simulator and calculator are scenario models, not predictions.</li></ul>`;
    overview(document.getElementById("overview"));
    renderFindings(document.getElementById("findings"));
    renderCost(document.getElementById("cost"));
    renderCharging(document.getElementById("charging"));
    renderAdoption(document.getElementById("adoption"));
    renderContext(document.getElementById("context"));
    renderSimulator(document.getElementById("simulator"));
    renderSources(document.getElementById("sources"), limHtml);
    addChartExports();
    initPresentation();
    document.body.dataset.ready = "1";
  } catch (e) {
    console.error(e);
    document.getElementById("overview").innerHTML = `<p class="warn">Could not load the data files (${esc(e.message)}). Serve this folder over HTTP: <code>cd dashboard/public &amp;&amp; python3 -m http.server</code>.</p>`;
  }
}
boot();
