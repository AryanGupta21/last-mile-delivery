import { DATA, esc, fmt, valueText, recBadges, srcBadge, srcLine, vBadge, COL, recTooltip, card, chartBox } from "./util.js";

export function renderAdoption(el) {
  const A = DATA.adoption.records;
  const R = id => A.find(r => r.id === id);
  // Bengaluru rider concerns (IND-072)
  const concern = ["IND_rider_survey_findings-0031", "IND_rider_survey_findings-0032", "IND_rider_survey_findings-0033", "IND_rider_survey_findings-0034", "IND_rider_survey_findings-0030"].map(R);
  const concernLabel = { "0031": "Range anxiety in peak hours", "0032": "Battery degradation concern", "0033": "Long swap wait concern", "0034": "High purchase/lease cost concern", "0030": "Charging is adequate (agree)" };
  // Delhi-NCR barriers (DCC) for contrast
  const dcc = ["0008", "0009", "0010", "0011"].map(k => R("IND_rider_survey_findings-" + k));
  const earn = ["0020", "0021", "0022"].map(k => R("IND_rider_survey_findings-" + k));
  const wtp = A.filter(r => r.id.startsWith("IND_customer_wtp") && /%/.test(r.unit) && /India|Indian|6 cities|convenience|Bengaluru/.test(r.entity + r.geography));
  const wtpAll = A.filter(r => r.id.startsWith("IND_customer_wtp"));
  const smn = A.filter(r => r.source_id === "SUP-002");
  const pl = A.filter(r => r.id.startsWith("IND_company_ev_pledges"));
  const targets = pl.filter(r => /target/.test(r.parameter));
  const counts = pl.filter(r => /fleet_count|active_delivery_partners|ev_delivery_partners|fleet_share|share_|ev_count|fleet_size/.test(r.parameter) && !/target/.test(r.parameter));
  const companyRows = ["Amazon India", "Flipkart", "Eternal/Zomato", "Zomato food", "Swiggy", "BigBasket", "Zepto", "Delhivery", "Shadowfax"];
  const tblRow = (r, kind) => `<tr class="${kind}"><td><span class="chip ${kind}">${kind === "target" ? "Target / pledge" : "Reported actual"}</span></td><td>${esc(r.entity)}</td><td>${esc(r.parameter.replace(/_/g, " "))}</td><td class="num">${valueText(r)}</td><td>${esc(r.unit)}</td><td>${esc(r.year)}</td><td>${srcBadge(r.source_id)}</td><td>${recBadges(r)}</td></tr>`;
  const pledgeRecs = [...targets, ...counts].filter(r => companyRows.some(c => r.entity.startsWith(c)) ).concat(A.filter(r => r.source_id === "SUP-009"));
  pledgeRecs.sort((a, b) => a.entity.localeCompare(b.entity) || String(a.year).localeCompare(String(b.year)));
  const pledgeTable = `<details class="how"><summary>Show the ${pledgeRecs.length} underlying rows</summary><div class="tablewrap tall"><table class="data"><thead><tr><th>Kind</th><th>Company</th><th>Measure</th><th>Value</th><th>Unit</th><th>As of</th><th>Source</th><th>Status</th></tr></thead><tbody>${pledgeRecs.map(r => tblRow(r, /target|pledge|deployment_target/.test(r.parameter) || /target/i.test(r.unit) ? "target" : "actual")).join("")}</tbody></table></div></details>`;

  // Chart: companies with both a fleet-size target and counts (vehicles)
  const amazon = pl.filter(r => r.entity === "Amazon India" && /fleet_(count|target)$/.test(r.parameter)).sort((a, b) => String(a.year).localeCompare(String(b.year)));
  const flip = pl.filter(r => r.entity === "Flipkart" && /fleet_count/.test(r.parameter));
  const pledgeChartRecs = [...amazon, ...flip];

  el.innerHTML = `
  <h2>3. Adoption and barriers <span class="unit-tag">logistics strategy and trends (Unit IV, V)</span></h2>
  <p class="lede">What do riders and customers say, and how do company pledges compare with what has actually been deployed? Surveys here are
  <strong>stated attitudes from different samples</strong>, many run by the organisations that benefit from EV adoption.</p>
  <div class="warn" role="note"><strong>Sample limits:</strong> the Bengaluru rider survey (n=350, IND-072) is a quota sample that deliberately over-represents EV riders at pickup hubs, so it
  cannot give the share of Bengaluru riders using EVs. Flipkart's survey covers its own delivery partners (self-selection acknowledged on the page). The SMN consumer survey gives no sample size.</div>
  <div class="grid2">
  ${card("Bengaluru riders: concerns and charging adequacy", "% of 350 surveyed Bengaluru delivery riders who agree (IND-072, 2026)", chartBox("concern", 300, "Bar chart of Bengaluru rider concern percentages"), srcLine(concern) + `<p class="caveat">Agreement with statements in a Likert-style survey. 38 minutes per day lost to charging or swapping (EV riders) is the same study.</p>`)}
  ${card("Delhi-NCR contrast: top barriers", "% of respondents (DCC survey n=3,755, Delhi-NCR, 2026). Not Bengaluru.", chartBox("dcc", 300, "Bar chart of Delhi-NCR barrier percentages"), srcLine(dcc) + `<p class="caveat">Shown only as context; geography differs from Bengaluru. Flipkart's barrier ranking (upfront affordability 26.6% top barrier, India, ${srcBadge("IND-011")}) is in the sources table; the percentages behind its chart images could not be read.</p>`)}
  </div>
  <div class="grid2">
  ${card("Reported net monthly earnings by rider group, Bengaluru", "INR per month (IND-072 Table 4, n=134 / 100 / 116)", chartBox("earn", 300, "Bar chart of net monthly earnings by rider group"), srcLine(earn) + `<p class="caveat">Differences reflect selection (hours, zone, ownership) as well as vehicle type; leased riders also pay INR 5,066 monthly rent, owners INR 3,069 in instalments. Not a causal EV effect.</p>`)}
  ${card("Customer willingness to pay for sustainable delivery", "% of respondents; samples and questions differ", chartBox("wtp", 300, "Bar chart of customer willingness percentages"), srcLine(wtpAll.concat(smn)) + `<p class="caveat">A stated willingness to pay <em>more</em> in a panel is not an EV fee accepted at checkout. SMN (Bengaluru + Hubballi-Dharwad, 2024) reports 96% support for EV delivery but gives no sample size or commissioner; its 96% is a two-city figure.</p>`)}
  </div>
  ${card("Company pledges versus reported deployment", "targets (hatched in the chart) are kept distinct from reported actual counts; units differ by row", chartBox("pledge", 320, "Chart of Amazon and Flipkart EV fleet counts and targets over time") + pledgeTable, srcLine(pledgeRecs) + `<p class="caveat">National counts cannot give the share of Bengaluru orders delivered electrically. Many "actual" figures are company statements and lower bounds ("more than"). Blinkit's ~80% EV claim is for Gurugram, not Bengaluru. Flipkart has 8 battery-swap stations at Bengaluru hubs (Nov 2026, ${srcBadge("IND-008")}).</p>`)}`;

  new Chart(document.getElementById("concern"), { type: "bar", data: { labels: concern.map(r => concernLabel[r.id.slice(-4)]), datasets: [{ data: concern.map(r => r.value), backgroundColor: concern.map(r => r.id.endsWith("0030") ? COL.ev : COL.petrol) }] },
    options: { indexAxis: "y", plugins: { legend: { display: false }, tooltip: { callbacks: { title: i => concern[i[0].dataIndex].parameter, label: c => recTooltip(concern[c.dataIndex]) } } }, scales: { x: { min: 0, max: 100, title: { display: true, text: "% agree" } } } } });
  new Chart(document.getElementById("dcc"), { type: "bar", data: { labels: dcc.map(r => r.parameter.replace("barrier_", "").replace(/_/g, " ")), datasets: [{ data: dcc.map(r => r.value), backgroundColor: COL.sky }] },
    options: { indexAxis: "y", plugins: { legend: { display: false }, tooltip: { callbacks: { label: c => recTooltip(dcc[c.dataIndex]) } } }, scales: { x: { min: 0, max: 100, title: { display: true, text: "% of respondents (Delhi-NCR)" } } } } });
  new Chart(document.getElementById("earn"), { type: "bar", data: { labels: ["Petrol (n=134)", "Owned EV (n=100)", "Leased EV (n=116)"], datasets: [{ data: earn.map(r => r.value), backgroundColor: [COL.petrol, COL.ev, COL.sky] }] },
    options: { plugins: { legend: { display: false }, tooltip: { callbacks: { label: c => recTooltip(earn[c.dataIndex]) } } }, scales: { y: { beginAtZero: true, title: { display: true, text: "INR per month, net (self-reported)" } } } } });
  const wtpPlot = wtpAll.filter(r => r.value != null && /%/.test(r.unit) && !/wtp_per|0\.20/.test(r.parameter)).concat(smn.filter(r => /support_ev|would_switch|crucial/.test(r.parameter)));
  new Chart(document.getElementById("wtp"), { type: "bar", data: { labels: wtpPlot.map(r => { const m = window.innerWidth < 600 ? 26 : 34; return `${r.entity.length > m ? r.entity.slice(0, m - 2) + "..." : r.entity} · ${r.year}`; }), datasets: [{ data: wtpPlot.map(r => r.value), backgroundColor: wtpPlot.map(r => /Bengaluru|India/.test(r.geography) ? COL.blue : COL.other) }] },
    options: { indexAxis: "y", plugins: { legend: { display: false }, tooltip: { callbacks: { title: i => wtpPlot[i[0].dataIndex].parameter, label: c => recTooltip(wtpPlot[c.dataIndex]) } } }, scales: { x: { min: 0, max: 100, title: { display: true, text: "% of respondents (blue: India or Bengaluru; grey: other regions)" } }, y: { ticks: { autoSkip: false, font: { size: 10 } } } } } });
  const pat = (() => { const c = document.createElement("canvas"); c.width = c.height = 8; const x = c.getContext("2d"); x.fillStyle = "#fff"; x.fillRect(0, 0, 8, 8); x.strokeStyle = COL.petrol; x.lineWidth = 2; x.beginPath(); x.moveTo(0, 8); x.lineTo(8, 0); x.stroke(); return x.createPattern(c, "repeat"); })();
  new Chart(document.getElementById("pledge"), { type: "bar", data: { labels: pledgeChartRecs.map(r => `${r.entity} ${r.year}`), datasets: [{ data: pledgeChartRecs.map(r => r.value), backgroundColor: pledgeChartRecs.map(r => /target/.test(r.parameter) ? pat : COL.ev), borderColor: pledgeChartRecs.map(r => /target/.test(r.parameter) ? COL.petrol : COL.ev), borderWidth: 1.5 }] },
    options: { plugins: { legend: { display: false }, tooltip: { callbacks: { title: i => (/target/.test(pledgeChartRecs[i[0].dataIndex].parameter) ? "TARGET: " : "Reported: ") + pledgeChartRecs[i[0].dataIndex].entity, label: c => recTooltip(pledgeChartRecs[c.dataIndex]) } } }, scales: { y: { beginAtZero: true, title: { display: true, text: "vehicles (solid green = reported; hatched = target)" } }, x: { ticks: { font: { size: 10 } } } } } });
}
