"""Verify DOIs for TCO track via Crossref API; saves raw JSON to data/raw/TCO/crossref_verify/."""
import json, sys, urllib.request, urllib.parse, pathlib
OUT = pathlib.Path(__file__).resolve().parents[2] / "data/raw/TCO/crossref_verify"
OUT.mkdir(parents=True, exist_ok=True)
for doi in sys.argv[1:]:
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "research-client/1.0"})
        data = json.load(urllib.request.urlopen(req, timeout=30))
        (OUT / (doi.replace('/', '_') + ".json")).write_text(json.dumps(data))
        m = data["message"]
        auth = "; ".join(f"{a.get('family','')}, {a.get('given','')}" for a in m.get("author", []))
        print(f"OK | {doi} | {m.get('title',[''])[0]} | {(m.get('container-title') or [''])[0]} | {m.get('issued',{}).get('date-parts',[[None]])[0]} | {auth}")
    except Exception as e:
        print(f"FAIL | {doi} | {e}")
