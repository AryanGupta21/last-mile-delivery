import { downloadCanvas, SRC } from "./util.js";

export function addChartExports() {
  document.querySelectorAll(".card canvas").forEach(cv => {
    const card = cv.closest(".card");
    const title = (card.querySelector("h3")?.textContent || cv.id).replace(/[^a-z0-9]+/gi, "_").toLowerCase().slice(0, 60);
    const box = cv.closest(".chartbox");
    if (!box || box.previousElementSibling?.classList.contains("exportbar")) return;
    const bar = document.createElement("div");
    bar.className = "exportbar no-present";
    bar.innerHTML = `<button type="button" class="btn small-btn ghost" aria-label="Download this chart as PNG">Download chart PNG</button>`;
    bar.firstChild.addEventListener("click", () => downloadCanvas(cv, `${title}.png`));
    box.parentNode.insertBefore(bar, box);
  });
}

export function sourcesCsv() {
  const cols = ["source_id", "title", "publisher", "url", "publication_date", "access_date", "quality_tier", "reliability", "origin", "geography"];
  const q = v => `"${String(v ?? "").replace(/"/g, '""')}"`;
  return [cols.join(","), ...[...SRC.values()].map(s => cols.map(c => q(s[c])).join(","))].join("\n");
}
export function downloadSourcesCsv() {
  const blob = new Blob([sourcesCsv()], { type: "text/csv" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob); a.download = "ev_last_mile_sources.csv"; a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}
