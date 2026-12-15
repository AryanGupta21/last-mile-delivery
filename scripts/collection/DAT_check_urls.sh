#!/bin/bash
# DAT track: check HTTP status of candidate dataset URLs. Usage: DAT_check_urls.sh urls.txt
# Output: status<TAB>final_url<TAB>original_url
while read -r u; do
  [ -z "$u" ] && continue
  r=$(curl -s -o /dev/null -L --max-time 25 -A "Mozilla/5.0 (research-link-check)" -w "%{http_code}\t%{url_effective}" "$u")
  printf "%s\t%s\n" "$r" "$u"
done < "$1"
