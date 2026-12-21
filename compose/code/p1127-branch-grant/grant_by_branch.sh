#!/usr/bin/env bash
# Concesion POR BYTES SERVIDOS, por (repo, RAMA). GET a raw.githubusercontent.com.
# NO se usa `curl -sI` (403 en esta sesion desde hace 6 pases; declarado, no reintentado).
# Se prueban los 4 nombres de fichero de licencia que esta KB ya ha visto servir.
probe() {
  slug="$1"; br="$2"
  for f in LICENSE LICENSE.md LICENSE.txt COPYING; do
    body=$(timeout 25 curl -s -w '\n%{http_code}' "https://raw.githubusercontent.com/$slug/$br/$f" 2>/dev/null)
    code=$(printf '%s' "$body" | tail -1)
    payload=$(printf '%s' "$body" | sed '$d')
    if [ "$code" = "200" ]; then
      n=$(printf '%s' "$payload" | wc -c)
      h=$(printf '%s' "$payload" | sha256sum | cut -c1-12)
      first=$(printf '%s' "$payload" | grep -m1 -oiE '(MIT License|Apache License|GNU GENERAL PUBLIC LICENSE|BSD [0-9]-Clause|Mozilla Public License|Educational Community License|GNU LESSER|GNU AFFERO|Creative Commons|The Unlicense)' | head -1)
      printf '%s\t%s\t%s\t200\t%s\t%s\t%s\n' "$slug" "$br" "$f" "$n" "$h" "${first:-UNKNOWN}"
      return
    fi
  done
  printf '%s\t%s\t-\t404\t0\t-\tNO_LICENSE_FILE\n' "$slug" "$br"
}
export -f probe
while IFS= read -r slug; do
  [ -z "$slug" ] && continue
  for br in main master; do echo "$slug $br"; done
done < "$1" | xargs -P 6 -n2 bash -c 'probe "$@"' _
