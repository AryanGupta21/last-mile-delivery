"""ORS track: Semantic Scholar batch lookup (abstract, tldr, open-access PDF) for DOIs listed in argv[2:].
Usage: python3 -I ors_s2_batch.py <outfile.json> doi1 doi2 ..."""
import sys, json, urllib.request
ids = ["DOI:" + d for d in sys.argv[2:]]
req = urllib.request.Request("https://api.semanticscholar.org/graph/v1/paper/batch?fields=title,year,abstract,tldr,openAccessPdf,externalIds,citationCount",
    data=json.dumps({"ids": ids}).encode(), headers={"Content-Type": "application/json", "User-Agent": "research-script/0.1"})
d = json.loads(urllib.request.urlopen(req, timeout=60).read().decode())
json.dump(d, open(sys.argv[1], "w"))
for doi, p in zip(sys.argv[2:], d):
    if not p: print("NONE", doi); continue
    oa = (p.get("openAccessPdf") or {}).get("url")
    print(f"\n== {doi} | {p.get('title')} | OA={oa} | arXiv={p['externalIds'].get('ArXiv')}")
    print("TLDR:", (p.get("tldr") or {}).get("text"))
    print("ABS:", (p.get("abstract") or "")[:1500])
