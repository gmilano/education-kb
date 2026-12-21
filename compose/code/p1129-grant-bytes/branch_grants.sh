#!/usr/bin/env bash
# p1129 / nomination 2: does the GRANT differ BY BRANCH? (88-L3 second-witness hunt)
# For each slug: list heads, read LICENSE on up to 4 branches, compare sha256.
set -u
: > branches.tsv
while read -r slug; do
  mapfile -t brs < <(git ls-remote --heads "https://github.com/${slug}" 2>/dev/null | sed -E 's#.*refs/heads/##' | head -6)
  [ "${#brs[@]}" -eq 0 ] && { printf '%s\t-\tUNRESOLVED\t-\t-\n' "$slug" >> branches.tsv; continue; }
  for br in "${brs[@]}"; do
    hit=""
    for p in LICENSE LICENSE.md LICENSE.txt COPYING; do
      code=$(curl -s -o b.tmp -w '%{http_code}' "https://raw.githubusercontent.com/${slug}/${br}/${p}")
      [ "$code" = "200" ] && { hit="$p"; break; }
    done
    if [ -n "$hit" ]; then
      printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$br" "$hit" "$(stat -c%s b.tmp)" "$(sha256sum b.tmp|cut -c1-12)" >> branches.tsv
    else
      printf '%s\t%s\tNONE\t0\tNULL\n' "$slug" "$br" >> branches.tsv
    fi
    rm -f b.tmp
  done
done < bslugs.txt
