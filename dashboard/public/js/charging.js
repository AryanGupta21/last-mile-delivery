import { DATA, esc, fmt, valueText, recBadges, srcBadge, srcLine, vBadge, COL, recTooltip, card, chartBox } from "./util.js";

const stationParam = r => /charging_stations|charging_points|charging_guns|public_ev_chargers|public_ev_charging_points|bescom_charging|charging_stations_functional|osm_mapped/.test(r.parameter) && !/required|utilis|breakeven|nonfunctional|proposals/.test(r.parameter);
const evStock = r => /^ev_stock$/.test(r.parameter) && /all registered EVs/.test(r.entity);

export function stationRows() {
  return DATA.charging.records.filter(stationParam).filter(r => !/^osm_mapped/.test(r.parameter) && ["Bengaluru", "Karnataka", "India"].includes(r.geography));
}

export function ratioPairs() {
  const stocks = DATA.charging.records.filter(evStock);
  const st = stationRows().filter(r => r.value != null);
  const pairs = [];
  for (const s of stocks) for (const t of st) {
    const geoMatch = s.geography === t.geography || (s.geography === "Bengaluru" && t.geography === "Bengaluru");
    if (geoMatch && String(s.year) === String(t.year)) pairs.push({ stock: s, stations: t, ratio: s.value / t.value });
  }
  return pairs;
}

export function renderCharging(el) {
  const rows = stationRows();
  const geoOrder = ["Bengaluru", "Karnataka", "India"];
  const rowsSorted = [...rows].sort((a, b) => geoOrder.indexOf(a.geography) - geoOrder.indexOf(b.geography) || String(b.year).localeCompare(String(a.year)) || a.value - b.value);
  const bl = rowsSorted.filter(r => r.geography === "Bengaluru");
  const tableHtml = `<div class="tablewrap"><table class="data"><thead><tr><th>Geography</th><th>What is counted (entity)</th><th>Value</th><th>Unit / definition</th><th>Year</th><th>Source</th><th>Status</th></tr></thead><tbody>
  ${rowsSorted.map(r => `<tr><td>${esc(r.geography)}</td><td>${esc(r.entity)}</td><td class="num">${valueText(r)}</td><td>${esc(r.unit)}</td><td>${esc(r.year)}</td><td>${srcBadge(r.source_id)}</td><td>${recBadges(r)}</td></tr>`).join("")}
  </tbody></table></div>`;
  const pairs = ratioPairs();
  const ratioHtml = pairs.length ? `<div class="tablewrap"><table class="data"><thead><tr><th>Geography, year</th><th>EVs (all types)</th><th>Charging count</th><th>Count definition</th><th>EVs per count</th></tr></thead><tbody>
  ${pairs.map(p => `<tr><td>${esc(p.stock.geography)}, ${esc(p.stock.year)}</td><td class="num">${fmt(p.stock.value)}+ ${srcBadge(p.stock.source_id)}</td><td class="num">${fmt(p.stations.value)} ${srcBadge(p.stations.source_id)}</td><td>${esc(p.stations.unit)}; ${esc(p.stations.entity)}</td><td class="num"><strong>${fmt(p.ratio, 0)}</strong> ${vBadge("derived")}</td></tr>`).join("")}
  </tbody></table></div>` : `<p>No pair of figures shares both geography and year.</p>`;
  const regs = DATA.charging.records.filter(r => /ev_registrations|ev_stock|new_vehicle_registrations|e2w_stock|e2w_in_use|e2w_registrations_state|e2w_fleet_city|ev_registrations_district|ev_registrations_state/.test(r.parameter) && /Bengaluru|Karnataka/.test(r.geography));
  const regsSorted = [...regs].sort((a, b) => a.geography.localeCompare(b.geography) || String(b.year).localeCompare(String(a.year)));
  const osm = DATA.charging.osm_stations;
  const swap = osm.objects.filter(o => o.battery_swapping === "yes").length;

  el.innerHTML = `
  <h2>2. Charging infrastructure gap <span class="unit-tag">facility location and capacity (Unit IV)</span></h2>
  <p class="lede">How many public charging points does Bengaluru have, and how does that compare with the EV stock? <strong>Sources disagree</strong> because they count different things
  (stations, connectors or guns; installed or functional) on different dates. The table lists every figure; this page does not choose one.</p>
  <div class="warn" role="note"><strong>Known data issues:</strong> station counts disagree (definitions and dates differ); several figures are lower bounds ("more than"); the Deccan Herald originals could not be opened (HTTP 403), so some counts are secondary relays.</div>
  <div class="grid2">
  ${card("Public charging counts: Bengaluru", "number of units as defined by each source (not comparable across rows)", chartBox("stationBars", 340, "Bar chart of Bengaluru charging counts by source") + `<p class="legend"><span><i style="background:${COL.blue}"></i>Bengaluru, as reported</span><span><i style="background:${COL.sky}"></i>functional or available subset</span></p>`, srcLine(bl))}
  ${card("OpenStreetMap charging objects (partial extract)", `${osm.objects.length} objects, ${swap} tagged battery swapping; not a count of stations`, `<div id="map" class="map" role="application" aria-label="Map of OpenStreetMap charging station objects in Bengaluru"></div>`, `<p class="caveat">Map data &copy; OpenStreetMap contributors, ODbL 1.0. Retrieved ${esc(osm.objects[0].retrieved_date)} (OSM data timestamp ${esc(osm.objects[0].osm_data_timestamp)}) from a bounding box. Missing tags do not mean absence; one relation may duplicate node features, and many objects have no name, operator or capacity.</p>`)}
  </div>
  ${card("Every station count in the data, side by side", "geography, definition, year, source", tableHtml, srcLine(rows))}
  ${card("EVs per charging count: matching geography and year only", "EVs per count (derived)", `<div class="warn" role="note"><strong>Comparability warning:</strong> the EV stock counts all EV types (cars, buses, two- and three-wheelers) while the charging count may be stations, points or guns, installed or functional. Ratios are only computed where geography and year match exactly. Treat them as order-of-magnitude indicators, not a service level.</div>${ratioHtml}`, srcLine(pairs.flatMap(p => [p.stock, p.stations])))}
  ${card("Registrations and fleet figures: Bengaluru and Karnataka", "vehicles; registrations per month or per year versus stock, as labelled", chartBox("regBars", 420, "Bar chart of Bengaluru and Karnataka EV registrations and stock") , srcLine(regs) + `<p class="caveat">Stock figures include every EV ever registered and still on the register. Goods e-3W (Bengaluru 9,876, Aug 2026) is stock, not the active delivery fleet. The 2022 CUTS figures are from a different, older count.</p>`)}`;

  initBars("stationBars", bl);
  initRegBars(regsSorted);
  initMap(osm);
}

function initBars(id, recs) {
  const rs = recs.filter(r => r.value != null);
  new Chart(document.getElementById(id), {
    type: "bar",
    data: { labels: rs.map(r => `${r.entity.length > 34 ? r.entity.slice(0, 32) + "..." : r.entity}, ${r.unit.split(" ")[0]} (${r.year})`), datasets: [{ data: rs.map(r => r.value), backgroundColor: rs.map(r => /functional|available/.test(r.parameter) ? COL.sky : COL.blue) }] },
    options: { indexAxis: "y", plugins: { legend: { display: false }, tooltip: { callbacks: { title: i => rs[i[0].dataIndex].entity, label: c => recTooltip(rs[c.dataIndex]) } } },
      scales: { x: { type: "logarithmic", min: 100, title: { display: true, text: "count (log scale; units differ per row: see table)" } }, y: { ticks: { autoSkip: false, font: { size: 11 } } } } }
  });
}
function initRegBars(recs) {
  const rs = recs.filter(r => r.value != null);
  new Chart(document.getElementById("regBars"), {
    type: "bar",
    data: { labels: rs.map(r => `${r.entity.length > (window.innerWidth < 600 ? 24 : 44) ? r.entity.slice(0, (window.innerWidth < 600 ? 22 : 42)) + "..." : r.entity} · ${r.year}`), datasets: [{ data: rs.map(r => r.value), backgroundColor: rs.map(r => /stock|fleet|e2w_stock/.test(r.parameter) ? COL.blue : COL.ev) }] },
    options: { indexAxis: "y", plugins: { legend: { display: false }, tooltip: { callbacks: { title: i => rs[i[0].dataIndex].entity, label: c => recTooltip(rs[c.dataIndex]) } } },
      scales: { x: { type: "logarithmic", min: 1000, title: { display: true, text: "vehicles (log scale; green = registrations in a period, blue = stock or fleet)" } }, y: { ticks: { autoSkip: false, font: { size: 10 } } } } }
  });
}
function initMap(osm) {
  const map = L.map("map", { scrollWheelZoom: false }).setView([12.9716, 77.5946], 11);
  L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", { maxZoom: 18, attribution: "&copy; OpenStreetMap contributors, ODbL" }).addTo(map);
  const pts = [];
  osm.objects.forEach(o => {
    const swap = o.battery_swapping === "yes";
    const m = L.circleMarker([o.lat, o.lon], { radius: swap ? 7 : 6, color: swap ? "#8B5A00" : "#005B8E", fillColor: swap ? COL.cng : COL.blue, fillOpacity: .85, weight: 1.5 }).addTo(map);
    m.bindPopup(`<strong>${esc(o.name || "(unnamed)")}</strong><br>${o.operator ? "Operator: " + esc(o.operator) + "<br>" : ""}OSM ${esc(o.osm_type)} ${esc(o.osm_id)}<br>${swap ? "Tagged battery swapping<br>" : ""}${o.capacity ? "Capacity tag: " + esc(o.capacity) + "<br>" : ""}${o.access ? "Access: " + esc(o.access) + "<br>" : ""}<small>&copy; OpenStreetMap contributors (ODbL)</small>`);
    pts.push([o.lat, o.lon]);
  });
  if (pts.length) map.fitBounds(pts, { padding: [20, 20] });
}
