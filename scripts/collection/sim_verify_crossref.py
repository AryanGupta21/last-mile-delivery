"""Verify candidate DOIs for track SIM against Crossref; save raw JSON."""
import json, sys, time, urllib.request, urllib.parse, os
out = sys.argv[1]
dois = sys.argv[2:]
for d in dois:
    url = "https://api.crossref.org/works/" + urllib.parse.quote(d)
    req = urllib.request.Request(url, headers={"User-Agent": "research-verifier/1.0"})
    try:
        data = json.load(urllib.request.urlopen(req, timeout=30))
        with open(os.path.join(out, d.replace('/', '_') + '.json'), 'w') as f:
            json.dump(data, f)
        m = data['message']
        au = '; '.join(f"{a.get('family','')}, {a.get('given','')}" for a in m.get('author', [])[:8])
        dp = m.get('issued', {}).get('date-parts', [[None]])[0]
        print(f"OK  {d} | {m.get('title',[''])[0]} | {au} | {(m.get('container-title') or [''])[0]} | {dp} | vol {m.get('volume','')} pp {m.get('page','')}")
    except Exception as e:
        print(f"ERR {d} {e}")
    time.sleep(0.3)
