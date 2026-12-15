"""Verify DOIs / look up titles on Crossref for the IND track. Saves raw JSON to data/raw/IND/crossref_<date>/."""
import json, sys, time, urllib.parse, urllib.request, os, re
OUT = sys.argv[1]
UA = {"User-Agent": "research-verification-script/1.0 (generic academic client)"}
DOIS = ["10.63363/aijfr.2026.v07i05.8083","10.1016/j.trpro.2025.12.122","10.1016/j.retrec.2023.101335",
"10.46830/wriwp.23.00175","10.1177/03611981231176812","10.1109/iitcee67948.2026.11394677","10.28991/HEF-2025-06-04-06",
"10.1177/09711023241308416","10.1016/j.rtbm.2021.100730","10.1080/15568318.2021.1975326","10.3390/su151612161",
"10.1080/17482631.2026.2644577","10.62576/aeee2w","10.5281/zenodo.19367934","10.21203/rs.3.rs-11466877/v1"]
TITLES = ["Willingness to pay for sustainable delivery: Evidence from young consumers in Italy and Norway",
"An investigation into the major barriers to the adoption of electric vehicles in last-mile deliveries for sustainable transport",
"Musculoskeletal health and mental well-being of occupational two-wheeler delivery drivers from Mumbai metropolitan region"]
def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r: return json.load(r)
for d in DOIS:
    fn = os.path.join(OUT, re.sub(r'[^A-Za-z0-9]+','_',d)+".json")
    try:
        j = get("https://api.crossref.org/works/"+urllib.parse.quote(d))
        json.dump(j, open(fn,"w")); m=j["message"]
        print("OK |",d,"|",(m.get("title") or [""])[0][:90],"|",(m.get("container-title") or [""])[0][:50],"|",m.get("issued",{}).get("date-parts"),"|", "; ".join((a.get("family","")) for a in m.get("author",[])[:6]))
    except Exception as e:
        print("FAIL |",d,"|",e)
    time.sleep(0.5)
for t in TITLES:
    try:
        j = get("https://api.crossref.org/works?rows=2&query.bibliographic="+urllib.parse.quote(t))
        json.dump(j, open(os.path.join(OUT,"q_"+re.sub(r'[^A-Za-z0-9]+','_',t)[:60]+".json"),"w"))
        for m in j["message"]["items"]:
            print("Q |",t[:40],"=>",m.get("DOI"),"|",(m.get("title") or [""])[0][:90],"|",(m.get("container-title") or [""])[0][:40],"|",m.get("issued",{}).get("date-parts"),"|","; ".join(a.get("family","") for a in m.get("author",[])[:5]))
    except Exception as e: print("QFAIL",t,e)
    time.sleep(0.5)
