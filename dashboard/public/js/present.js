// Presentation mode: larger fonts, hides the data table section, steps through sections with arrow keys.
export function initPresentation() {
  const btn = document.getElementById("presentBtn");
  let idx = 0, on = false;
  const secs = () => [...document.querySelectorAll("main > section")].filter(s => s.id !== "sources");
  function show(i) {
    const list = secs(); idx = Math.max(0, Math.min(list.length - 1, i));
    list.forEach((s, k) => { s.hidden = k !== idx; });
    document.getElementById("sources").hidden = true; // data table is not shown in presentation mode
    window.scrollTo({ top: 0 });
    window.dispatchEvent(new Event("resize"));
    document.getElementById("pcount").textContent = `${idx + 1} / ${list.length}: ${list[idx].id}`;
  }
  function set(v) {
    on = v;
    document.body.classList.toggle("present", on);
    btn.setAttribute("aria-pressed", String(on));
    btn.textContent = on ? "Exit presentation (Esc)" : "Presentation mode";
    document.getElementById("pbar").hidden = !on;
    if (on) show(0);
    else { document.querySelectorAll("main > section").forEach(s => { s.hidden = false; }); window.dispatchEvent(new Event("resize")); }
  }
  btn.addEventListener("click", () => set(!on));
  document.getElementById("pprev").addEventListener("click", () => show(idx - 1));
  document.getElementById("pnext").addEventListener("click", () => show(idx + 1));
  document.addEventListener("keydown", e => {
    if (!on) return;
    if (/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName) && e.key.startsWith("Arrow")) return;
    if (["ArrowRight", "ArrowDown", "PageDown", " "].includes(e.key)) { e.preventDefault(); show(idx + 1); }
    else if (["ArrowLeft", "ArrowUp", "PageUp"].includes(e.key)) { e.preventDefault(); show(idx - 1); }
    else if (e.key === "Escape") set(false);
  });
  window.__present = { set, show };
}
