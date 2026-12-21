#!/usr/bin/env bash
# p1129 stage B: resolve HEAD sha for each slug via git (NOT the API), group by sha.
# Output TSV: slug <TAB> exit <TAB> head_sha (NULL when unresolved)
set -u
: > head.tsv
while read -r slug; do
  out=$(git ls-remote "https://github.com/${slug}" HEAD 2>/dev/null | awk '{print $1}' | head -1)
  rc=$?
  if [ -n "$out" ]; then printf '%s\t0\t%s\n' "$slug" "$out" >> head.tsv
  else printf '%s\t%s\tNULL\n' "$slug" "$rc" >> head.tsv; fi
  sleep 0.15
done < slugs.txt
echo "DONE $(wc -l < head.tsv)" >> head.tsv
