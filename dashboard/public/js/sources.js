import { DATA, SRC, esc, valueText, recBadges, srcBadge } from "./util.js";
import { downloadSourcesCsv } from "./exports.js";

export function allRecords() {
  const seen = new Map();
  for (const ds of ["cost", "charging", "adoption", "context", "sim_params"]) for (const r of DATA[ds].records) if (!seen.has(r.id)) seen.set(r.id, { ...r, dataset: ds });
  return [...seen.values()];
}
export function renderSources(el, limitationsHtml) {
  const recs = allRecords();
  el.innerHTML = `
  <h2>6. Data and sources</h2>
  <p class="lede">Every record used on this page (${recs.length.toLocaleString("en-IN")} unique records, ${SRC.size} sources). Search, filter and follow the source link. Held rows are not included.</p>
  <div class="filters" role="search">
    <label>Search <input type="search" id="q" placeholder="parameter, entity, notes"></label>
    <label>Dataset <select id="fds"><option value="">all</option><option>cost</option><option>charging</option><option>adoption</option><option>context</option><option>sim_params</option></select></label>
    <label>Geography <select id="fgeo"><option value="">all</option></select></label>
    <label>Verification <select id="fver"><option value="">all</option><option>checked</option><option>unverified</option><option>supplement-read</option></select></label>
    <label>Value type <select id="fvt"><option value="">all</option></select></label>
    <button class="btn" id="csvSrc" type="button">Export sources as CSV</button>
    <span id="count" class="count" aria-live="polite"></span>
  </div>
  <div class="tablewrap tall"><table class="data" id="dtable"><thead><tr><th>Parameter</th><th>Entity</th><th>Value</th><th>Unit</th><th>Geography</th><th>Year</th><th>Value type</th><th>Status</th><th>Source</th></tr></thead><tbody></tbody></table></div>
  <div id="limits" class="card"><h3>Limitations</h3>${limitationsHtml}</div>
  <p class="credit" id="credit"></p>`;
  const geos = [...new Set(recs.map(r => r.geography))].sort();
  const vts = [...new Set(recs.map(r => r.value_type))].sort();
  el.querySelector("#fgeo").insertAdjacentHTML("beforeend", geos.map(g => `<option>${esc(g)}</option>`).join(""));
  el.querySelector("#fvt").insertAdjacentHTML("beforeend", vts.map(g => `<option>${esc(g)}</option>`).join(""));
  const tb = el.querySelector("tbody");
  const f = { q: "", ds: "", geo: "", ver: "", vt: "" };
  function draw() {
    const q = f.q.toLowerCase();
    const rows = recs.filter(r => (!f.ds || r.dataset === f.ds) && (!f.geo || r.geography === f.geo) && (!f.ver || r.verification === f.ver) && (!f.vt || r.value_type === f.vt)
      && (!q || (r.parameter + " " + r.entity + " " + r.notes + " " + r.source_id).toLowerCase().includes(q)));
    el.querySelector("#count").textContent = `${rows.length.toLocaleString("en-IN")} of ${recs.length.toLocaleString("en-IN")} records`;
    tb.innerHTML = rows.slice(0, 400).map(r => `<tr title="${esc(r.notes)}"><td>${esc(r.parameter)}</td><td>${esc(r.entity)}</td><td class="num">${valueText(r)}</td><td>${esc(r.unit)}</td><td>${esc(r.geography)}</td><td>${esc(r.year)}</td><td>${esc(r.value_type)}</td><td>${recBadges(r)}</td><td>${srcBadge(r.source_id)}</td></tr>`).join("") + (rows.length > 400 ? `<tr><td colspan="9">Showing the first 400 rows; narrow the filters to see the rest.</td></tr>` : "");
  }
  el.querySelector("#q").addEventListener("input", e => { f.q = e.target.value; draw(); });
  el.querySelector("#fds").addEventListener("change", e => { f.ds = e.target.value; draw(); });
  el.querySelector("#fgeo").addEventListener("change", e => { f.geo = e.target.value; draw(); });
  el.querySelector("#fver").addEventListener("change", e => { f.ver = e.target.value; draw(); });
  el.querySelector("#fvt").addEventListener("change", e => { f.vt = e.target.value; draw(); });
  el.querySelector("#csvSrc").addEventListener("click", downloadSourcesCsv);
  el.querySelector("#credit").textContent = `${DATA.credit}. Charging stations map: ODbL 1.0.`;
  draw();
}
