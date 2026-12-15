"""HEAD only. Do not follow redirects or authenticate. One request per host at a time."""
import csv,urllib.parse,time,subprocess,collections,concurrent.futures,re
groups=collections.defaultdict(set)
for r in csv.DictReader(open('registry/source_registry.csv')):
 url=r['url']
 a=urllib.parse.urlsplit(url)
 if a.scheme=='https' and re.fullmatch('[a-zA-Z0-9.-]+[.][a-zA-Z]{2,}',a.netloc) and a.hostname not in ('doi.org','dx.doi.org') and not any(x in url.lower() for x in ('token=','password=','key=')):
  groups[a.hostname].add(url)
def probe(urls):
 for url in sorted(urls):
  p=subprocess.run(['curl','-q','--proto','=https','--head','--silent','--max-time','8','--output','/dev/null','--write-out','%{http_code}',url],capture_output=True,text=True)
  with lock:
   w.writerow(['2026-12-15',url,p.stdout,p.returncode]);f.flush()
  if p.stdout in ('429','403'):break
  time.sleep(1)
import threading
lock=threading.Lock()
with open('reports/url_checks.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['date','url','http_head','curl_result'])
 with concurrent.futures.ThreadPoolExecutor(8) as pool:list(pool.map(probe,sorted(groups.values(),key=len,reverse=True)))
