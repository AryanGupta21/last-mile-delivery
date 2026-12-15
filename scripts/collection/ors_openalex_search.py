"""ORS track: OpenAlex keyword search; saves raw JSON and prints top hits (title, year, venue, doi, cites).
Usage: python3 -I ors_openalex_search.py <outdir> <from_year> "query1" "query2" ..."""
import sys, json, urllib.request, urllib.parse, time, re
UA = {"User-Agent": "research-script/0.1 (literature search)"}
out, fy = sys.argv[1], sys.argv[2]
for i, q in enumerate(sys.argv[3:]):
    url = ("https://api.openalex.org/works?search=" + urllib.parse.quote(q) +
           f"&filter=from_publication_date:{fy}-01-01&per-page=15&sort=relevance_score:desc")
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
        d = json.loads(r.read().decode())
    fn = re.sub(r"[^a-z0-9]+", "_", q.lower())[:60]
    json.dump(d, open(f"{out}/{fn}.json", "w"))
    print(f"\n### QUERY: {q} | total={d['meta']['count']}")
    for w in d["results"]:
        v = (w.get("primary_location") or {}).get("source") or {}
        print(f" - {w.get('publication_year')} | {w.get('title')} | {v.get('display_name')} | {w.get('doi')} | cites={w.get('cited_by_count')}")
    time.sleep(0.5)
