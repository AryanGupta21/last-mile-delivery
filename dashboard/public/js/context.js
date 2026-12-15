import { DATA, esc, fmt, valueText, recBadges, srcBadge, srcLine, vBadge, COL, recTooltip, card, chartBox } from "./util.js";

export function hourly(kind, area) {
  const out = [];
  for (let h = 0; h < 24; h++) {
    const hh = String(h).padStart(2, "0");
    const r = DATA.context.records.find(x => x.parameter === `${kind}_h${hh}` && x.entity.includes(area));
    out.push(r);
  }
  return out;
}
export function renderContext(el) {
  const C = DATA.context.records;
  const cen = hourly("avg_speed_weekday", "central"), met = hourly("avg_speed_weekday", "metro");
  const cenE = hourly("avg_speed_weekend", "central");
  const free = hourly("freeflow_speed_weekday", "central");
  const dark = C.filter(r => r.parameter === "dark_store_count");
  const ops = ["BLR_delivery_operations-0024", "BLR_delivery_operations-0025", "BLR_delivery_operations-0026", "BLR_delivery_operations-0027", "BLR_delivery_operations-0033", "DEM_waiting-0002", "DEM_waiting-0001"].map(id => C.find(r => r.id === id));
  const darkRows = dark.map(r => `<tr><td>${esc(r.entity)}</td><td class="num">${fmt(r.value)}</td><td>${esc(r.year)}</td><td>${srcBadge(r.source_id)}</td><td>${recBadges(r)}</td><td>${esc(r.notes.length > 160 ? r.notes.slice(0, 157) + "..." : r.notes)}</td></tr>`).join("");
  const opsRows = ops.map(r => `<tr><td>${esc(r.entity)}</td><td>${esc(r.parameter.replace(/_/g, " "))}</td><td class="num">${valueText(r)}</td><td>${esc(r.unit)}</td><td>${esc(r.geography)} ${esc(r.year)}</td><td>${srcBadge(r.source_id)}</td><td>${recBadges(r)}</td></tr>`).join("");
  el.innerHTML = `
  <h2>4. Operating context <span class="unit-tag">freight characteristics and last-mile problems (Unit I, II)</span></h2>
  <p class="lede">Speed, congestion and working time set how many deliveries a rider can complete between charges. These are <strong>probe-vehicle means (mostly cars)</strong>, not two-wheeler courier speeds.</p>
  <div class="grid2">
  ${card("Bengaluru average speed by hour of day (2025)", "km/h, TomTom probe data, weekday and weekend means", chartBox("speed", 360, "Line chart of Bengaluru average speed by hour for weekday central, weekday metro, weekend central and free-flow"), srcLine([...cen, ...met, ...cenE, ...free]) + `<p class="caveat">Central area weekday speed falls from about 28 km/h at midnight to 13.3 km/h at 18:00 (BLR-001). Applying a further congestion multiplier on top of observed speeds would double-count delay.</p>`)}
  ${card("Delivery working-day context", "as labelled per row", `<div class="tablewrap"><table class="data"><thead><tr><th>Group</th><th>Measure</th><th>Value</th><th>Unit</th><th>Where, when</th><th>Source</th><th>Status</th></tr></thead><tbody>${opsRows}</tbody></table></div>`, srcLine(ops) + `<p class="caveat">The 2022 diary study (BLR-053) and the 2026 quota survey (IND-072) use different samples and definitions of work time; 22.3 min of waiting for a new order (MKT-018) is held out of calibration upstream because its denominators are unexplained.</p>`)}
  </div>
  ${card("Dark-store counts in Bengaluru: dated snapshots, not a growth series", "stores; platform coverage and date differ per row", `<div class="tablewrap"><table class="data"><thead><tr><th>Platforms counted</th><th>Stores</th><th>Year</th><th>Source</th><th>Status</th><th>Note</th></tr></thead><tbody>${darkRows}</tbody></table></div>`, srcLine(dark) + `<p class="caveat"><strong>Cannot support:</strong> store growth over time or store locations. The rows cover different platforms and dates, so differences between them (for example 735 vs 1,347) are not net openings. Implication for delivery windows: promised times of about 15 minutes and service radii of 2-3 km (BLR-038, 2024, India-wide, unverified) leave little slack for queueing at chargers or swap stations.</p>`)}`;
  const mk = (arr, label, color, dash) => ({ label, data: arr.map(r => r.value), borderColor: color, backgroundColor: color, borderDash: dash || [], pointRadius: 2, tension: .2, recs: arr });
  new Chart(document.getElementById("speed"), { type: "line",
    data: { labels: Array.from({ length: 24 }, (_, h) => String(h).padStart(2, "0") + ":00"), datasets: [mk(cen, "Weekday, central area", COL.petrol), mk(met, "Weekday, wider metro", COL.blue), mk(cenE, "Weekend, central area", COL.ev, [6, 4]), mk(free, "Free-flow speed, central", COL.other, [2, 3])] },
    options: { plugins: { tooltip: { callbacks: { label: c => `${c.dataset.label}: ${c.parsed.y} km/h · BLR-001 · 2025 · ${c.dataset.recs[c.dataIndex].verification}` } } },
      scales: { y: { beginAtZero: true, title: { display: true, text: "km/h" } }, x: { title: { display: true, text: "local hour starting (IST)" } } } } });
}
