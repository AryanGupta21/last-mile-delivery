"""Verify INT-track DOIs against Crossref; save raw JSON to data/raw/INT/crossref_2026-12-15/.
Usage: python3 -I INT_crossref_verify.py <outdir>"""
import json, sys, urllib.request, urllib.parse, os
DOIS = [
 "10.3390/su152316227", "10.1145/3696410.3714503", "10.1038/s42949-024-00175-8",
 "10.14716/ijtech.v14i1.5454", "10.1016/j.esd.2024.101573", "10.1016/j.energy.2024.130252",
 "10.3390/su18063099", "10.1016/j.trpro.2025.03.146", "10.1177/03611981221086632",
 "10.3390/wevj17030160", "10.17159/sajs.2026/26442", "10.1155/2022/8351412",
]
out = sys.argv[1]
for d in DOIS:
    url = "https://api.crossref.org/works/" + urllib.parse.quote(d)
    req = urllib.request.Request(url, headers={"User-Agent": "research-script/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.load(r)
        m = data["message"]
        open(os.path.join(out, d.replace("/", "_") + ".json"), "w").write(json.dumps(m))
        yr = (m.get("issued", {}).get("date-parts") or [[None]])[0][0]
        auth = "; ".join(f"{a.get('family','')}, {a.get('given','')}" for a in m.get("author", []))
        print("OK", d, "|", (m.get("title") or [""])[0], "|", (m.get("container-title") or [""])[0], "|", yr, "|", m.get("volume"), m.get("issue"), m.get("page") or m.get("article-number"), "|", auth)
    except Exception as e:
        print("FAIL", d, e)
