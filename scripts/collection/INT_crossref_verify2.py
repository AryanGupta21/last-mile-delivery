"""Second batch of INT DOI checks. Usage: python3 -I INT_crossref_verify2.py <outdir>"""
import json, sys, urllib.request, urllib.parse, os
DOIS = ["10.3390/su141911891", "10.1186/s12544-019-0349-5", "10.1186/s12544-021-00491-5", "10.3390/en15207817", "10.1007/s12544-017-0246-8"]
out = sys.argv[1]
for d in DOIS:
    req = urllib.request.Request("https://api.crossref.org/works/" + urllib.parse.quote(d), headers={"User-Agent": "research-script/1.0"})
    try:
        m = json.load(urllib.request.urlopen(req, timeout=30))["message"]
        open(os.path.join(out, d.replace("/", "_") + ".json"), "w").write(json.dumps(m))
        print("OK", d, "|", (m.get("title") or [""])[0], "|", (m.get("container-title") or [""])[0], "|", m["issued"]["date-parts"][0][0], "|", m.get("volume"), m.get("issue"), m.get("page") or m.get("article-number"), "|", "; ".join(a.get("family","") for a in m.get("author", [])))
    except Exception as e:
        print("FAIL", d, e)
