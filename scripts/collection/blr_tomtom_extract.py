"""Decode TomTom Traffic Index Astro island props (saved HTML) for Bengaluru.
Astro serialises props as [type, value]; type 0 = plain value/object, type 1 = array.
Usage: python3 -I blr_tomtom_extract.py <html_file> <out_json>"""
import sys, re, html, json
def dec(x):
    if isinstance(x, list) and len(x) == 2 and isinstance(x[0], int):
        t, v = x
        if t == 1: return [dec(i) for i in v]
        if t == 0:
            if isinstance(v, dict): return {k: dec(val) for k, val in v.items()}
            return v
        return v
    if isinstance(x, dict): return {k: dec(v) for k, v in x.items()}
    return x
s = open(sys.argv[1], encoding="utf-8").read()
out = {}
for url, p in re.findall(r'<astro-island[^>]*?component-url="([^"]*)"[^>]*?props="([^"]*)"', s):
    name = url.split("/")[-1].split(".")[0]
    if name in ("CityBentoBox", "RushHours", "DrivingPatterns"):
        d = dec(json.loads(html.unescape(p)))
        d.pop("blok", None)
        out[name] = {k: v for k, v in d.items() if k in ("currentData", "previousData", "weekHourData", "cityName")}
json.dump(out, open(sys.argv[2], "w"), indent=1)
def show(o, pre="", depth=0):
    if depth > 4: return
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, (dict, list)): print(pre + k + ":", type(v).__name__, len(v)); show(v, pre + "  ", depth + 1)
            else: print(pre + k + ":", v)
    elif isinstance(o, list) and o:
        print(pre + "[0] ->", json.dumps(o[0])[:200])
show(out["CityBentoBox"])
