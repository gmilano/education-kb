#!/usr/bin/env bash
# p1129: byte-read each grant from raw.githubusercontent.com on the REAL default branch (88-L3 gate).
# TSV: slug <TAB> branch <TAB> path <TAB> http <TAB> bytes <TAB> sha256_12
set -u
: > grants2.tsv
while read -r slug; do
  br=$(git ls-remote --symref "https://github.com/${slug}" HEAD 2>/dev/null | awk '/^ref:/{sub("refs/heads/","",$2); print $2}' | head -1)
  [ -z "$br" ] && { printf '%s\tNULL\t-\t-\t-\tNULL\n' "$slug" >> grants2.tsv; continue; }
  found=0
  for p in LICENSE LICENSE.md LICENSE.txt COPYING LICENCE; do
    url="https://raw.githubusercontent.com/${slug}/${br}/${p}"
    code=$(curl -s -o body.tmp -w '%{http_code}' "$url")
    if [ "$code" = "200" ]; then
      printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$slug" "$br" "$p" "$code" "$(stat -c%s body.tmp)" "$(sha256sum body.tmp | cut -c1-12)" >> grants2.tsv
      found=1; break
    fi
  done
  [ "$found" = 0 ] && printf '%s\t%s\tNO-LICENCE-FILE\t404\t0\tNULL\n' "$slug" "$br" >> grants2.tsv
  rm -f body.tmp
done < slugs2.txt
