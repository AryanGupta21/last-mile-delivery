"""Crossref bibliographic query for SIM track; prints top hits."""
import json, sys, urllib.request, urllib.parse
for q in sys.argv[1:]:
    url = "https://api.crossref.org/works?rows=4&query.bibliographic=" + urllib.parse.quote(q)
    req = urllib.request.Request(url, headers={"User-Agent": "research-verifier/1.0"})
    items = json.load(urllib.request.urlopen(req, timeout=30))['message']['items']
    print("Q:", q)
    for m in items:
        au = '; '.join(a.get('family','') for a in m.get('author', [])[:5])
        print("   ", m.get('DOI'), '|', (m.get('title') or [''])[0][:120], '|', au, '|', (m.get('container-title') or [''])[0], '|', m.get('issued',{}).get('date-parts'))
