"""ORS track: verify DOIs via Crossref and pull abstracts/citation counts via OpenAlex.
Usage: python3 -I ors_verify_dois.py <outdir> doi1 doi2 ...
Writes raw JSON per DOI under <outdir>/crossref and <outdir>/openalex, prints a summary."""
import sys, json, os, time, urllib.request, urllib.parse
UA = {"User-Agent": "research-script/0.1 (literature verification)"}
def get(url):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception as e:
        return str(e), None
def inv(ab):
    if not ab: return ""
    pos = {}
    for w, ps in ab.items():
        for p in ps: pos[p] = w
    return " ".join(pos[k] for k in sorted(pos))
out = sys.argv[1]
for doi in sys.argv[2:]:
    safe = doi.replace("/", "_")
    st, cr = get("https://api.crossref.org/works/" + urllib.parse.quote(doi))
    if cr:
        json.dump(cr, open(f"{out}/crossref/{safe}.json", "w"))
        m = cr["message"]
        au = "; ".join(f"{a.get('family','')}, {a.get('given','')}" for a in m.get("author", []))
        dp = m.get("published", m.get("issued", {})).get("date-parts", [[None]])[0]
        print(f"OK {doi} | {(m.get('title') or [''])[0]} | {au} | {(m.get('container-title') or [m.get('publisher','')])[0]} | {dp} | vol {m.get('volume')} p {m.get('page')}")
    else:
        print(f"FAIL {doi} crossref status {st}")
    st2, oa = get("https://api.openalex.org/works/https://doi.org/" + doi)
    if oa:
        json.dump(oa, open(f"{out}/openalex/{safe}.json", "w"))
        ab = inv(oa.get('abstract_inverted_index'))
        if not ab and cr: ab = "[crossref] " + (cr["message"].get("abstract") or "")
        print(f"   OA cited_by={oa.get('cited_by_count')} ABS: {ab[:1800]}")
    time.sleep(1.0)
