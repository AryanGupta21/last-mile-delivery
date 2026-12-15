// Shared helpers: data loading, formatting, provenance badges, chart defaults.
export const DATA = {};
export const SRC = new Map();

export async function loadAll() {
  const names = ["cost", "charging", "adoption", "context", "sim_params"];
  const res = await Promise.all([...names.map(n => fetch(`data/${n}.json`).then(r => { if (!r.ok) throw new Error(n); return r.json(); })),
    fetch("data/sources.json").then(r => r.json())]);
  names.forEach((n, i) => { DATA[n] = res[i]; });
  res[names.length].sources.forEach(s => SRC.set(s.source_id, s));
  DATA.credit = res[names.length].meta.credit;
  return DATA;
}

export const byId = (ds, id) => {
  const r = DATA[ds].records.find(x => x.id === id);
  if (!r) throw new Error(`record ${id} missing in ${ds}`);
  return r;
};
export const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

export function fmt(v, d) {
  if (v === null || v === undefined || v === "") return "n/a";
  if (typeof v !== "number") return String(v);
  const a = Math.abs(v);
  const dig = d ?? (a >= 1000 ? 0 : a >= 100 ? 1 : a >= 10 ? 1 : 2);
  return v.toLocaleString("en-IN", { maximumFractionDigits: dig, minimumFractionDigits: 0 });
}
export function valueText(r) {
  if (r.value !== null && r.value !== undefined && r.value !== "") {
    const rng = (r.low != null && r.high != null && r.low !== r.high) ? ` (range ${fmt(r.low)}-${fmt(r.high)})` : "";
    return `${fmt(r.value)}${rng}`;
  }
  if (r.low != null || r.high != null) return `${fmt(r.low)}-${fmt(r.high)}`;
  return "n/a";
}

const VLABEL = { checked: "checked", unverified: "unverified", "supplement-read": "supplement-read", derived: "derived" };
const VTIP = {
  checked: "The repo's review confirmed the cited value in a document. This does not verify the whole study.",
  unverified: "Not yet checked in the repo's review (claim status: pending).",
  "supplement-read": "Read from an opened page or PDF in this project's supplement round (Dec 2026). One reader, not independently checked.",
  derived: "A calculation or midpoint, not an observed value."
};
export function vBadge(kind) {
  return `<span class="badge v-${kind}" title="${esc(VTIP[kind])}">${esc(VLABEL[kind])}</span>`;
}
export function recBadges(r) {
  let h = vBadge(r.verification);
  if (r.flags && r.flags.includes("derived")) h += vBadge("derived");
  return h;
}
export function srcBadge(id) {
  const s = SRC.get(id);
  if (!s) return `<span class="badge src">${esc(id)}</span>`;
  const tier = s.origin === "supplement" ? `${s.quality_tier}, accessed ${s.access_date}` : `${s.quality_tier || "source"}${s.reliability ? ", reliability " + s.reliability : ""}`;
  const t = `${s.title} (${s.publisher || ""}, ${s.publication_date || "n.d."}; ${tier})`;
  const link = s.url ? `<a class="badge src" href="${esc(s.url)}" target="_blank" rel="noopener" title="${esc(t)}">${esc(id)}</a>` : `<span class="badge src" title="${esc(t)}">${esc(id)}</span>`;
  return link;
}
export function srcLine(records, label = "Sources") {
  const ids = [...new Set(records.map(r => r.source_id))].sort();
  const counts = {};
  records.forEach(r => { const k = r.flags && r.flags.includes("derived") ? "derived" : r.verification; counts[k] = (counts[k] || 0) + 1; });
  const vb = Object.entries(counts).map(([k, n]) => `${vBadge(k)}<span class="n">${n}</span>`).join(" ");
  return `<p class="srcline"><strong>${label}:</strong> ${ids.map(srcBadge).join(" ")} <span class="vsum">Verification of plotted values: ${vb}</span></p>`;
}

// Colour-blind-safe palette (Okabe-Ito)
export const COL = { petrol: "#D55E00", cng: "#E69F00", diesel: "#7A5195", ev: "#009E73", other: "#6B7280", blue: "#0072B2", sky: "#56B4E9", pink: "#CC79A7" };
export function fuelOf(entity) {
  const e = entity.toLowerCase();
  if (/(^|\W)(e-|electric|ev\b|e-scooter|e-auto|e-rickshaw)|retrofitted electric|battery swap|point charging/.test(e) && !/^petrol|^diesel|^cng/.test(e)) return "ev";
  if (/cng/.test(e)) return "cng";
  if (/diesel/.test(e)) return "diesel";
  if (/petrol|ice /.test(e)) return "petrol";
  return "other";
}
export const FUEL_LABEL = { petrol: "Petrol/ICE", cng: "CNG", diesel: "Diesel", ev: "Electric", other: "Other" };

export function chartDefaults(Chart) {
  Chart.defaults.font.family = 'system-ui, -apple-system, "Segoe UI", Roboto, sans-serif';
  Chart.defaults.font.size = 12;
  Chart.defaults.color = "#1f2937";
  Chart.defaults.plugins.legend.labels.boxWidth = 12;
  Chart.defaults.animation = false;
  Chart.defaults.maintainAspectRatio = false;
}
export function recTooltip(r) {
  return [`Value: ${valueText(r)} ${r.unit}`, `${r.geography}, ${r.year}`, `Source: ${r.source_id} · ${r.verification}${r.flags.includes("derived") ? " · derived" : ""}`];
}
export function card(title, unit, bodyHtml, footHtml, id) {
  return `<article class="card" ${id ? `id="${id}"` : ""}><h3>${title}</h3>${unit ? `<p class="unit">${unit}</p>` : ""}${bodyHtml}${footHtml || ""}</article>`;
}
export function chartBox(id, h = 360, label = "") {
  return `<div class="chartbox" style="height:${h}px"><canvas id="${id}" role="img" aria-label="${esc(label)}"></canvas></div>`;
}
// Download a canvas as PNG (used by export buttons in later steps)
export function downloadCanvas(canvas, name) {
  const a = document.createElement("a");
  const c = document.createElement("canvas");
  c.width = canvas.width; c.height = canvas.height;
  const x = c.getContext("2d"); x.fillStyle = "#fff"; x.fillRect(0, 0, c.width, c.height); x.drawImage(canvas, 0, 0);
  a.href = c.toDataURL("image/png"); a.download = name; a.click();
}
