"""CHG track: verify DOIs via Crossref API and resolve PII-based ScienceDirect articles by title query.
Usage: python3 -I scripts/collection/CHG_crossref_verify.py <outdir>
"""
import json, sys, urllib.request, urllib.parse, time
out = sys.argv[1]
UA = {"User-Agent": "research-script/1.0"}
dois = ["10.1149/1945-7111/abae37","10.1021/acs.est.1c07718","10.1177/03611981231171916",
        "10.1016/j.seta.2024.103826","10.1287/trsc.2020.1018","10.1016/j.tre.2024.103568",
        "10.1016/j.trb.2017.02.004","10.1093/ce/zkad094","10.1109/tte.2019.2897088",
        "10.1149/1945-7111/ad1450","10.1287/trsc.2021.1111"]
titles = ["Complete LCA of battery electric and conventional fuel vehicles for freight trips",
          "Evaluating the Greenhouse Gas (GHG) life cycle emissions and cost of electric two-wheelers: Policy implications for sustainable mobility in India",
          "Life cycle assessment of Lithium-ion battery manufacturing in India: Impact of electricity mix, location and source of raw materials"]
res = {}
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return json.load(r)
for d in dois:
    try:
        m = get("https://api.crossref.org/works/" + urllib.parse.quote(d))["message"]
        res[d] = m
        print("OK", d, "|", m.get("title",[""])[0][:100], "|", (m.get("container-title") or [""])[0], "|", m.get("issued",{}).get("date-parts"), "|", "; ".join(f"{a.get('given','')} {a.get('family','')}" for a in m.get("author",[])[:8]))
    except Exception as e:
        print("FAIL", d, e)
    time.sleep(0.5)
for t in titles:
    try:
        items = get("https://api.crossref.org/works?rows=2&query.bibliographic=" + urllib.parse.quote(t))["message"]["items"]
        for m in items[:1]:
            res["Q:"+t] = m
            print("Q", m.get("DOI"), "|", m.get("title",[""])[0][:110], "|", (m.get("container-title") or [""])[0], "|", m.get("issued",{}).get("date-parts"), "|", "; ".join(f"{a.get('given','')} {a.get('family','')}" for a in m.get("author",[])[:8]))
    except Exception as e:
        print("QFAIL", t, e)
json.dump(res, open(out + "/crossref_results.json","w"), indent=1)
