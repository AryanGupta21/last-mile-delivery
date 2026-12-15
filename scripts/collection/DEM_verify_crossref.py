"""DEM track: verify candidate DOIs and search titles via Crossref REST API.
Usage: python3 -I DEM_verify_crossref.py <outdir> doi:<doi> ... title:"<query>" ...
Saves raw JSON per item to outdir and prints a compact summary."""
import json, sys, urllib.request, urllib.parse, os, re
out = sys.argv[1]
UA = {"User-Agent": "research-script/1.0 (generic client)"}
def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)
for arg in sys.argv[2:]:
    kind, val = arg.split(":", 1)
    safe = re.sub(r"[^A-Za-z0-9]+", "_", val)[:80]
    try:
        if kind == "doi":
            d = get("https://api.crossref.org/works/" + urllib.parse.quote(val))
            items = [d["message"]]
        else:
            d = get("https://api.crossref.org/works?rows=3&query.bibliographic=" + urllib.parse.quote(val))
            items = d["message"]["items"]
        json.dump(d, open(os.path.join(out, f"{kind}_{safe}.json"), "w"))
        for m in items:
            au = "; ".join(f"{a.get('family','')} {a.get('given','')[:1]}" for a in m.get("author", []))
            yr = (m.get("issued", {}).get("date-parts", [[None]])[0][0])
            print(f"[{kind}] {val[:50]} -> {m.get('DOI')} | {yr} | {(m.get('title') or [''])[0][:110]} | {(m.get('container-title') or [''])[0]} | {au[:90]} | vol {m.get('volume')} p {m.get('page')}")
    except Exception as e:
        print(f"[{kind}] {val} ERROR {e}")
