import { DATA, byId, esc, fmt, srcBadge, vBadge, recBadges } from "./util.js";
import { stationRows } from "./charging.js";

const badges = recs => [...new Set(recs.map(r => r.source_id))].map(srcBadge).join(" ") + " " + [...new Set(recs.map(r => r.verification))].map(vBadge).join(" ");

export function computeFindings() {
  const c = id => byId("cost", id), a = id => byId("adoption", id);
  // 1. EV vs petrol gap within each study (never across studies)
  const pairs = [
    { study: "CEEW, India 2024 (national average)", p: c("TCO_published_results-0014"), e: c("TCO_published_results-0013") },
    { study: "Karnataka 2024 business-as-usual", p: c("TCO_published_results-0040"), e: c("TCO_published_results-0041") },
    { study: "ICCT, Delhi 2021 delivery (115 km/day), point charging", p: c("TCO_published_results-0001"), e: c("TCO_published_results-0003") },
    { study: "ICCT, Delhi 2021 delivery, battery swapping", p: c("TCO_published_results-0001"), e: c("TCO_published_results-0002") },
  ].map(x => ({ ...x, gap: x.p.value - x.e.value }));
  const gaps = pairs.map(x => x.gap);
  // 2. station counts
  const st = stationRows().filter(r => r.geography === "Bengaluru" && r.value != null && !/functional|BESCOM|available/i.test(r.parameter + r.entity));
  const lo = st.reduce((x, y) => (x.value <= y.value ? x : y)), hi = st.reduce((x, y) => (x.value >= y.value ? x : y));
  // 3. rider sample
  const earn = ["0020", "0021", "0022"].map(k => a("IND_rider_survey_findings-" + k));
  const lost = a("IND_rider_survey_findings-0029"), range = a("IND_rider_survey_findings-0031"), adeq = a("IND_rider_survey_findings-0030");
  // 4. incentive
  const inc = DATA.cost.records.find(r => r.parameter === "pm_edrive_terminal_date" && r.source_id === "SUP-012");
  // 5. registrations
  const reg = DATA.charging.records.find(r => r.parameter === "ev_registrations_monthly" && /Bengaluru, all EVs/.test(r.entity));
  const share = DATA.charging.records.find(r => r.parameter === "new_vehicle_registrations_monthly");
  const goods = DATA.charging.records.find(r => /goods electric three-wheelers/.test(r.entity));
  // 6. speed
  const s0 = DATA.context.records.find(r => r.parameter === "avg_speed_weekday_h00" && /central/.test(r.entity));
  const s18 = DATA.context.records.find(r => r.parameter === "avg_speed_weekday_h18" && /central/.test(r.entity));
  return { pairs, gaps, st, lo, hi, earn, lost, range, adeq, inc, reg, share, goods, s0, s18 };
}

export function renderFindings(el) {
  const F = computeFindings();
  const gmin = Math.min(...F.gaps), gmax = Math.max(...F.gaps);
  el.innerHTML = `
  <h2>Key findings</h2>
  <p class="lede">Each statement below is limited to what the displayed records support. Badges show the sources and their verification status.</p>
  <ol class="findings">
    <li><strong>Within each published study that compares them, electric two-wheelers cost less per km than petrol ones, but the gap varies widely.</strong>
      The petrol-minus-electric gap is INR ${fmt(gmin, 2)} to ${fmt(gmax, 2)} per km across ${F.pairs.length} study comparisons
      (${F.pairs.map(x => `${esc(x.study)}: ${fmt(x.gap, 2)}`).join("; ")}). The studies differ in city, year, usage, lifetime and incentives, so the spread is not a Bengaluru estimate. ${badges(F.pairs.flatMap(x => [x.p, x.e]))} ${vBadge("derived")}</li>
    <li><strong>Public charging counts for Bengaluru disagree by roughly an order of magnitude.</strong>
      Citywide counts range from ${fmt(F.lo.value)} (${esc(F.lo.year)}) to ${fmt(F.hi.value)}+ (${esc(F.hi.year)}) depending on source, definition and date, so no single charger density can be stated. ${badges([F.lo, F.hi])}</li>
    <li><strong>In a 2026 Bengaluru rider sample, EV riders report higher net earnings and also report charging friction.</strong>
      Reported net earnings: petrol INR ${fmt(F.earn[0].value)}, owned EV ${fmt(F.earn[1].value)}, leased EV ${fmt(F.earn[2].value)} per month; EV riders report losing ${fmt(F.lost.value)} min/day to charging or swapping;
      ${fmt(F.range.value)}% agree they fear range problems at peak hours and ${fmt(F.adeq.value)}% agree charging is adequate. The sample over-represents EV riders and is not causal. ${badges([...F.earn, F.lost, F.range, F.adeq])}</li>
    <li><strong>The central purchase incentive for e-2W and L5 e-3W has ended, so payback figures here assume no subsidy.</strong>
      The August 2025 gazette sets the terminal date for registered e-2W and e-3W (L5) as ${esc(F.inc.value)}. Later amendments were not checked. ${badges([F.inc])}</li>
    <li><strong>EV registrations in Bengaluru are substantial, but nothing here identifies the delivery fleet.</strong>
      ${fmt(F.reg.value)} EVs were registered in August 2026 (${fmt(F.reg.value / F.share.value * 100, 1)}% of ${fmt(F.share.value)} new vehicles, computed); stock includes ${fmt(F.goods.value)} goods e-3W of all ages. ${badges([F.reg, F.share, F.goods])} ${vBadge("derived")}</li>
    <li><strong>Evening speeds are low.</strong>
      Central-area weekday probe speed averages ${fmt(F.s0.value)} km/h at midnight and ${fmt(F.s18.value)} km/h at 18:00 (2025, mostly cars); delivery-demand timing is not part of this comparison. ${badges([F.s0, F.s18])}</li>
  </ol>
  <div class="card cannot"><h3>What the data cannot tell us</h3><ul>
    <li>A like-for-like Bengaluru TCO for delivery two- and three-wheelers: the only Bengaluru TCO found (TERI, 2020) is for 4-wheelers, and the others are other cities, years or vehicle classes.</li>
    <li>The share of Bengaluru riders or orders that are electric: the rider sample is a quota sample, company shares are national or lower bounds.</li>
    <li>Whether higher EV rider earnings are caused by the vehicle, rather than hours, zone or selection.</li>
    <li>Real loaded energy use (Wh/km), charger queues, charged-pack stock, swap times or charger compatibility at Bengaluru sites (no logs; operator claims only).</li>
    <li>How many public chargers are usable by delivery riders right now: counts disagree and the OSM map is a partial extract.</li>
    <li>Dark-store locations or growth: only dated counts for different platform sets exist.</li>
    <li>Karnataka incentives and road-tax status for goods e-3W, and CNG prices from a distributor source.</li>
    <li>Service effects (late deliveries, lost orders): only the scenario simulator below, built on literature parameters and user assumptions, speaks to this, and it is not calibrated.</li></ul></div>`;
}
