"""Explore Astro island props embedded in a saved TomTom Traffic Index city page.
Usage: python3 -I blr_tomtom_props_explore.py <html_file>"""
import sys, re, html, json
s = open(sys.argv[1], encoding="utf-8").read()
props = re.findall(r'<astro-island[^>]*?component-url="([^"]*)"[^>]*?props="([^"]*)"', s)
print("islands:", len(props))
for url, p in props:
    txt = html.unescape(p)
    if len(txt) > 2000 or any(k in txt for k in ("hourly", "freeFlow", "congestion")):
        keys = re.findall(r'"([A-Za-z_]+)":', txt)
        uniq = []
        [uniq.append(k) for k in keys if k not in uniq]
        print(url, len(txt), uniq[:80])
