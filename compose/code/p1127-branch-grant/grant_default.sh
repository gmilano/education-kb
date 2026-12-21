#!/usr/bin/env bash
probe() {
  slug="$1"; br="$2"
  for f in LICENSE LICENSE.md LICENSE.txt COPYING COPYING.txt; do
    tmp=$(mktemp); code=$(timeout 25 curl -s -o "$tmp" -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$br/$f" 2>/dev/null)
    if [ "$code" = "200" ]; then
      n=$(wc -c < "$tmp"); h=$(sha256sum "$tmp" | cut -c1-12)
      first=$(grep -m1 -oiE '(MIT License|Apache License|GNU GENERAL PUBLIC LICENSE|GNU LESSER|GNU AFFERO|BSD [0-9]-Clause|Mozilla Public License|Educational Community License|Creative Commons|The Unlicense)' "$tmp" | head -1)
      printf '%s\t%s\t%s\t%s B\t%s\t%s\n' "$slug" "$br" "$f" "$n" "$h" "${first:-SIN_CABECERA_RECONOCIDA}"
      rm -f "$tmp"; return
    fi; rm -f "$tmp"
  done
  printf '%s\t%s\t-\t0 B\t-\tSIN_FICHERO_DE_LICENCIA\n' "$slug" "$br"
}
export -f probe
awk -F'\t' '{print $1, $3}' "$1" | xargs -P 6 -n2 bash -c 'probe "$@"' _
